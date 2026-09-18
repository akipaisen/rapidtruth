"""
Download CoAID dataset and convert to RapidTruth training format.

CoAID: COVID-19 Healthcare Misinformation Dataset
Source: https://github.com/cuilimeng/CoAID

Usage:
    python ml/prepare_coaid.py

Output: data/health_misinfo.csv  (text, label columns)
        label 0 = FAKE, 1 = REAL
"""
from __future__ import annotations  # PEP 563 — allow list[...] hints on Python 3.8

import csv
import os
import sys
import random
import urllib.request
import json
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

OUTPUT_PATH = "data/health_misinfo.csv"

# CoAID raw CSV files on GitHub (Version 0.3 — largest)
COAID_FILES = {
    "fake_claims": "https://raw.githubusercontent.com/cuilimeng/CoAID/master/07-01-2020/NewsFakeCOVID-19.csv",
    "real_claims": "https://raw.githubusercontent.com/cuilimeng/CoAID/master/11-01-2020/NewsRealCOVID-19.csv",
}

# Malay health misinformation examples (manually curated for Malaysian context)
MALAY_FAKE = [
    "Minum jus bawang putih dan halia setiap pagi boleh sembuhkan kanser peringkat awal.",
    "Vaksin COVID-19 mengandungi cip elektronik untuk memantau pergerakan anda.",
    "Air rebusan daun sirsak boleh membunuh sel kanser lebih berkesan daripada kemoterapi.",
    "Bawang putih mentah boleh membunuh virus HIV jika dimakan setiap hari.",
    "Minyak kayu putih boleh membunuh virus COVID-19 jika disapukan ke hidung.",
    "Kunyit dicampur madu boleh menyembuhkan kanser payudara dalam 30 hari.",
    "Vitamin C dos tinggi boleh mencegah dan menyembuhkan COVID-19 sepenuhnya.",
    "Kencing unta boleh menyembuhkan semua penyakit termasuk kanser.",
    "Berjemur di bawah matahari selama 15 minit boleh membunuh virus corona dalam badan.",
    "Garam laut boleh bersihkan paru-paru daripada virus jika dihidu setiap hari.",
    "Vaksin COVID-19 menyebabkan mandul dan digunakan untuk kurangkan populasi dunia.",
    "Terapi magnet boleh sembuhkan diabetes dan tekanan darah tinggi tanpa ubat.",
    "Makan biji betik mentah setiap hari boleh sembuhkan buah pinggang yang rosak.",
    "Air sejuk yang diminum semasa makan menyebabkan lemak beku dalam badan.",
    "Telefon bimbit menyebabkan barah otak jika digunakan lebih 1 jam sehari.",
    "Gula melaka boleh gantikan insulin untuk pesakit diabetes.",
    "Semua penyakit kronik boleh disembuhkan dengan berpuasa 40 hari.",
    "Antibiotik boleh menyembuhkan demam denggi dalam masa 24 jam.",
    "Susu kambing boleh menyembuhkan asma dan alahan sepenuhnya.",
    "Minyak kelapa dara boleh membalikkan penyakit Alzheimer.",
    "5G tower memancarkan radiasi yang menyebabkan kanser dan COVID-19.",
    "Jus nanas pekat boleh melarutkan batu karang dalam masa 3 hari.",
    "Minum air rebusan pegaga boleh sembuhkan kencing manis sepenuhnya.",
    "Doktor sengaja tidak dedahkan ubat kanser semulajadi kerana nak jual kemoterapi.",
    "Minum air panas dengan lemon setiap pagi boleh membuang racun dari hati.",
]

MALAY_REAL = [
    # Short verified facts
    "Kementerian Kesihatan Malaysia mengesahkan vaksin COVID-19 selamat dan berkesan.",
    "Bersenam 30 minit sehari mengurangkan risiko penyakit jantung sebanyak 35%.",
    "WHO mengesahkan bahawa penggunaan topeng muka mengurangkan penularan COVID-19.",
    "Pemakanan seimbang yang mengandungi buah dan sayuran menguatkan sistem imun.",
    "Kanser payudara boleh dikesan awal melalui pemeriksaan mamografi tahunan.",
    "Ubat antibiotik tidak berkesan untuk jangkitan virus seperti selsema biasa.",
    "Diabetes jenis 2 boleh diuruskan melalui diet, senaman, dan ubat-ubatan yang ditetapkan doktor.",
    "Vaksin HPV boleh mencegah kanser serviks dan disyorkan untuk wanita berusia 9 hingga 26 tahun.",
    "KKM mengesahkan bahawa semua vaksin yang diluluskan telah melalui ujian klinikal yang ketat.",
    "Merokok menyebabkan kanser paru-paru, penyakit jantung, dan strok.",
    "Tekanan darah tinggi yang tidak dirawat boleh menyebabkan serangan jantung dan strok.",
    "WHO mencadangkan bayi disusukan secara eksklusif selama 6 bulan pertama kehidupan.",
    "Pengambilan gula berlebihan dikaitkan dengan obesiti, diabetes, dan penyakit gigi.",
    "Cuci tangan dengan sabun selama 20 saat berkesan mencegah penyebaran penyakit berjangkit.",
    "Tidur 7 hingga 9 jam setiap malam penting untuk kesihatan fizikal dan mental.",
    "Pesakit kencing manis perlu memeriksa paras gula darah secara berkala.",
    "Senaman aerobik seperti berjalan kaki dapat menurunkan tekanan darah tinggi.",
    "Pemeriksaan kesihatan tahunan membantu mengesan penyakit pada peringkat awal.",
    "Kanak-kanak perlu divaksin mengikut jadual imunisasi kebangsaan untuk perlindungan optimum.",
    "Masker pembedahan mengurangkan risiko penyebaran titisan respiratori yang mengandungi virus.",
    "Pengambilan alkohol berlebihan meningkatkan risiko penyakit hati dan kanser.",
    "Tekanan mental yang kronik boleh melemahkan sistem imun badan.",
    "Saringan kanser kolon disyorkan untuk individu berumur 50 tahun ke atas.",
    "Denggi disebarkan melalui gigitan nyamuk Aedes dan bukan melalui sentuhan.",
    "Ubat-ubatan hanya boleh diambil mengikut preskripsi dan arahan doktor.",
    # Article-style (teach BERT that health journalism is REAL)
    "Menurut KKM, senaman aerobik seperti berjalan pantas dan berenang selama 150 minit seminggu dapat mengurangkan risiko penyakit jantung dengan ketara. Pakar mengesyorkan aktiviti fizikal konsisten untuk mengekalkan tekanan darah normal.",
    "KKM melaporkan bahawa diabetes jenis 2 boleh dicegah melalui perubahan gaya hidup termasuk pemakanan sihat dan senaman tetap. Program saringan percuma tersedia di klinik kesihatan kerajaan seluruh Malaysia.",
    "Kajian oleh Universiti Malaya mendapati wanita yang menjalani pemeriksaan mamografi berkala mempunyai kadar kemandirian kanser payudara yang lebih tinggi. Pemeriksaan setiap dua tahun disyorkan untuk wanita berumur 40 tahun ke atas.",
    "WHO mengesyorkan pengambilan buah dan sayuran sekurang-kurangnya 400 gram atau 5 hidangan sehari untuk mengurangkan risiko penyakit kronik termasuk penyakit jantung, diabetes, dan kanser.",
    "Pakar kardiologi mengesyorkan diet Mediterranean yang kaya dengan minyak zaitun, ikan, dan sayuran untuk mengurangkan risiko penyakit jantung. Kajian menunjukkan diet ini mengurangkan serangan jantung sehingga 30%.",
]

ENGLISH_REAL_ARTICLES = [
    # Article-style excerpts from legitimate health sources
    "According to the American Heart Association, the best exercises for heart health include walking, swimming, and cycling. Experts recommend at least 150 minutes of moderate-intensity cardio per week to reduce cardiovascular disease risk and improve overall fitness.",
    "A study published in the New England Journal of Medicine confirms the Mediterranean diet, rich in olive oil, fish, and vegetables, reduces heart disease risk by 30%. Researchers followed 7,000 participants over five years.",
    "The CDC recommends adults aged 50 and older get a colonoscopy every 10 years to screen for colorectal cancer. Early detection through screening reduces colorectal cancer deaths by up to 60%.",
    "Harvard Medical School researchers found that regular aerobic exercise improves brain health and reduces dementia risk by up to 35%. Even 30 minutes of brisk walking per day showed significant cognitive benefits in adults.",
    "According to WHO, type 2 diabetes affects 400 million people worldwide and is largely preventable through lifestyle changes including healthy diet and 30 minutes of daily exercise.",
    "A clinical trial in The Lancet found that statin medications effectively reduce LDL cholesterol and significantly lower heart attack and stroke risk in high-risk patients.",
    "Dermatologists recommend broad-spectrum sunscreen with SPF 30 or higher every day, even on cloudy days. Consistent sunscreen use reduces skin cancer risk by up to 40%.",
    "The National Sleep Foundation reports adults should aim for 7 to 9 hours of sleep per night. Chronic sleep deprivation is linked to obesity, diabetes, and heart disease.",
    "Research in JAMA shows cognitive behavioural therapy is as effective as antidepressants for treating mild to moderate depression and is recommended as a first-line treatment.",
    "The WHO recommends exclusive breastfeeding for the first six months. Breast milk provides all nutrients a newborn needs and contains antibodies that protect against childhood illnesses.",
    "Omega-3 fatty acids found in oily fish like salmon and mackerel have cardiovascular benefits. Regular consumption is linked to lower triglycerides and reduced risk of cardiac events.",
    "According to WHO guidelines, adults should consume less than 5 grams of salt per day. Reducing sodium intake lowers blood pressure and decreases cardiovascular disease and stroke risk.",
    "Blood pressure can be effectively managed with a combination of medication, dietary changes including reduced sodium, regular exercise, and weight management, according to leading cardiologists.",
    "Regular physical activity helps maintain a healthy weight, reduces the risk of type 2 diabetes, strengthens bones and muscles, and improves mental health and mood.",
    "Childhood immunisation programmes have eliminated smallpox, nearly eradicated polio, and dramatically reduced deaths from measles and diphtheria worldwide, according to WHO data.",
]

# Diverse NON-COVID health misinformation (broadens the COVID-heavy CoAID base)
DIVERSE_FAKE = [
    # English
    "Drinking alkaline water cures cancer by changing your body's pH level.",
    "Cancer is just a fungus and can be cured with baking soda and lemon juice.",
    "Vaccines cause autism in children, which is why autism rates keep rising.",
    "Type 2 diabetes can be permanently reversed in one week on a raw fruit diet.",
    "Microwaving food destroys all its nutrients and creates cancer-causing radiation.",
    "Detox foot pads pull heavy metals and toxins out of your body while you sleep.",
    "Apple cider vinegar melts belly fat and completely cures high blood pressure.",
    "Essential oils can replace antibiotics and cure serious bacterial infections.",
    "Eating okra soaked in water overnight cures diabetes completely.",
    "Colloidal silver kills every virus and bacterium in the human body.",
    "Sunscreen causes cancer because it blocks vitamin D and is full of toxins.",
    "Sugar feeds tumours, so starving yourself of all sugar cures cancer.",
    "Coffee enemas detoxify the liver and cure most chronic diseases.",
    "A single teaspoon of turmeric a day completely prevents every type of cancer.",
    "Lemon is 10,000 times stronger than chemotherapy at killing cancer cells.",
    "Wearing a copper bracelet cures arthritis and chronic joint pain.",
    "Eating raw garlic each morning unclogs arteries and reverses heart disease.",
    "Keeping a phone in your pocket causes infertility and brain tumours for certain.",
    "Drinking your own urine every morning boosts immunity and cures allergies.",
    "A 7-day juice cleanse flushes all toxins out of your body and resets your organs.",
    # Malay
    "Air alkali boleh mengubah pH badan dan menyembuhkan kanser.",
    "Kanser sebenarnya sejenis kulat dan boleh diubati dengan soda bikarbonat.",
    "Vaksin menyebabkan autisme pada kanak-kanak.",
    "Diabetes jenis 2 boleh dipulihkan sepenuhnya dalam seminggu dengan diet buah mentah.",
    "Cuka epal boleh mencairkan lemak perut dan menyembuhkan darah tinggi sepenuhnya.",
    "Minyak pati boleh menggantikan antibiotik untuk jangkitan bakteria yang serius.",
    "Bendi direndam air semalaman boleh menyembuhkan kencing manis sepenuhnya.",
    "Pesakit kanser perlu elak gula sepenuhnya kerana gula memberi makan tumor.",
    "Sesudu kunyit sehari mencegah semua jenis kanser.",
    "Memakai gelang tembaga menyembuhkan sakit sendi dan radang kronik.",
    "Bawang putih mentah setiap pagi membuka saluran arteri yang tersumbat.",
    "Telefon bimbit dalam poket menyebabkan kemandulan dan tumor otak.",
    "Detoks jus selama 7 hari membuang semua toksin dan menyahkan organ badan.",
    "Madu tualang boleh menggantikan insulin untuk pesakit diabetes.",
    "Berbekam boleh menyembuhkan strok dan melancarkan peredaran darah ke otak.",
    "Garam Himalaya menyembuhkan tekanan darah tinggi, tidak seperti garam biasa.",
    "Air kelapa boleh menggantikan pemindahan darah dalam keadaan kecemasan.",
    "Daun sirsak boleh menyembuhkan kanser tahap 4 dalam masa sebulan.",
    "Minum air panas sahaja boleh melarutkan ketulan kanser dalam badan.",
    "Pad detoks kaki menyerap logam berat keluar dari badan ketika tidur.",
]

DIVERSE_REAL = [
    # English
    "There is no scientific evidence that alkaline water or diet can change blood pH or cure cancer.",
    "Vaccines do not cause autism; this has been disproven by numerous large-scale studies.",
    "Type 2 diabetes is a chronic condition managed with diet, exercise, and medication, not cured in days.",
    "Microwaving food does not make it radioactive or destroy all nutrients; it is a safe way to cook.",
    "Cancer treatment is based on surgery, chemotherapy, radiation, and immunotherapy prescribed by oncologists.",
    "Antibiotics are required for bacterial infections and cannot be replaced by essential oils.",
    "Dermatologists recommend daily sunscreen use to reduce the risk of skin cancer.",
    "Early detection through screening significantly improves survival rates for many cancers.",
    "The HPV vaccine safely prevents most cervical cancers and is recommended for adolescents.",
    "Depression and anxiety are treatable medical conditions, not signs of personal weakness.",
    "Drinking water supports hydration, but the liver and kidneys handle detoxification, not cleanses.",
    "Regular physical activity lowers the risk of heart disease, type 2 diabetes, and some cancers.",
    "Childhood vaccines are safe and prevent serious diseases such as measles, polio, and diphtheria.",
    "Managing blood pressure with medication and lifestyle changes reduces stroke and heart attack risk.",
    "Insulin is a safe, life-saving treatment for many people with diabetes when used as prescribed.",
    # Malay
    "Tiada bukti saintifik bahawa air alkali boleh mengubah pH darah atau menyembuhkan kanser.",
    "Vaksin tidak menyebabkan autisme; perkara ini telah dibuktikan salah oleh banyak kajian besar.",
    "Diabetes jenis 2 adalah penyakit kronik yang diurus dengan diet, senaman dan ubat, bukan disembuhkan dalam beberapa hari.",
    "Rawatan kanser berdasarkan pembedahan, kemoterapi, radioterapi dan imunoterapi yang ditetapkan pakar onkologi.",
    "Antibiotik diperlukan untuk jangkitan bakteria dan tidak boleh digantikan dengan minyak pati.",
    "Penggunaan pelindung matahari setiap hari disyorkan untuk mengurangkan risiko kanser kulit.",
    "Pengesanan awal melalui saringan meningkatkan kadar kemandirian bagi banyak jenis kanser.",
    "Vaksin HPV selamat dan mencegah kebanyakan kanser serviks; disyorkan untuk remaja.",
    "Kemurungan dan kebimbangan adalah penyakit yang boleh dirawat, bukan tanda kelemahan diri.",
    "Minum air membantu penghidratan, tetapi hati dan buah pinggang yang menyahtoksik badan, bukan detoks.",
    "Aktiviti fizikal yang kerap menurunkan risiko penyakit jantung, diabetes dan sesetengah kanser.",
    "Vaksin kanak-kanak selamat dan mencegah penyakit serius seperti campak, polio dan difteria.",
    "Insulin adalah rawatan penting dan selamat untuk ramai pesakit diabetes apabila digunakan dengan betul.",
    "Tekanan darah tinggi yang dikawal dengan ubat dan gaya hidup mengurangkan risiko strok dan serangan jantung.",
    "Pemakanan seimbang dengan buah, sayur dan bijirin penuh menyokong kesihatan keseluruhan badan.",
]

# Extra Malay examples to keep bilingual balance after adding the English FakeHealth set
EXTRA_MALAY_FAKE = [
    "Minum air rebusan daun pandan setiap hari menyembuhkan barah otak.",
    "Pisang berbintik hitam boleh membunuh sel kanser dalam badan.",
    "Berjalan tanpa kasut atas rumput pagi menyembuhkan diabetes.",
    "Makan tiga biji kurma sebelum tidur menyembuhkan barah payudara.",
    "Air zam-zam dicampur garam menyembuhkan semua penyakit kronik.",
    "Daun ketum boleh menggantikan ubat tahan sakit untuk pesakit kanser.",
    "Jus petai mentah membuang batu karang buah pinggang dalam dua hari.",
    "Cuka getah pokok boleh melarutkan tumor tanpa pembedahan.",
    "Minum air rendaman emas menyembuhkan penyakit lupus.",
    "Susu unta segar boleh menyembuhkan autisme pada kanak-kanak.",
    "Mengunyah daun nimba setiap pagi mencegah kencing manis selama-lamanya.",
    "Letak bawang besar dalam stokin semasa tidur menyedut virus keluar.",
    "Air kunyit dan lada hitam membunuh sel barah lebih baik daripada ubat.",
    "Berhenti makan nasi terus menyembuhkan tekanan darah tinggi dalam seminggu.",
    "Daun betik direbus menyembuhkan denggi dalam 24 jam tanpa rawatan hospital.",
    "Memakai gelang batu kristal menyembuhkan migrain dan menyeimbangkan tenaga.",
    "Minum air garam laut pekat membersihkan usus daripada parasit.",
    "Jus lidah buaya mentah menyembuhkan ulser perut dan barah usus.",
    "Telur ayam kampung mentah menambah darah serta-merta untuk pesakit anemia.",
    "Minyak hati ikan yu menyembuhkan asma dan lelah secara kekal.",
    "Mandi air sejuk pukul 4 pagi menguatkan jantung dan membersihkan paru-paru.",
    "Asap rokok herba boleh membersihkan paru-paru perokok tegar.",
    "Menelan bawang putih bulat sebelum tidur membersihkan darah kotor.",
    "Minyak ikan paus boleh memulihkan penglihatan buta sepenuhnya.",
    "Air rebusan daun sirih menggantikan rawatan dialisis buah pinggang.",
]

EXTRA_MALAY_REAL = [
    "Barah otak memerlukan rawatan pakar seperti pembedahan, radioterapi atau kemoterapi.",
    "Tiada makanan tunggal yang boleh membunuh sel kanser; rawatan perubatan tetap diperlukan.",
    "Diabetes diurus dengan ubat, diet seimbang dan senaman, bukan petua yang tidak terbukti.",
    "Pemeriksaan kanser payudara melalui mamografi membantu pengesanan awal.",
    "Tiada bukti saintifik bahawa air tertentu boleh menyembuhkan semua penyakit kronik.",
    "Daun ketum bukan ubat sah dan boleh menyebabkan ketagihan serta bahaya kesihatan.",
    "Batu karang buah pinggang dirawat oleh doktor, kadangkala melalui prosedur perubatan.",
    "Penyakit lupus memerlukan rawatan jangka panjang di bawah pakar reumatologi.",
    "Autisme tidak boleh disembuhkan dengan susu atau makanan; terapi menyokong perkembangan kanak-kanak.",
    "Denggi tiada ubat khusus; rawatan menyokong dengan cecair dan pemantauan hospital jika perlu.",
    "Tekanan darah tinggi dikawal dengan ubat, kurangkan garam dan senaman.",
    "Asma diurus dengan inhaler pencegah dan pelega yang ditetapkan doktor.",
    "Anemia dirawat dengan makanan kaya zat besi atau suplemen, bukan telur mentah yang berisiko.",
    "Migrain dirawat dengan ubat dan pengurusan pencetus, bukan gelang kristal.",
    "Ulser perut dirawat dengan ubat doktor, termasuk antibiotik jika disebabkan H. pylori.",
    "Merokok, termasuk rokok herba, berbahaya kepada paru-paru dan bukan kaedah pembersihan.",
    "Pemeriksaan kesihatan berkala membantu mengesan penyakit kronik pada peringkat awal.",
    "Vaksinasi kanak-kanak melindungi daripada penyakit berjangkit serius dan adalah selamat.",
    "Pengambilan buah dan sayur yang mencukupi menyokong sistem imun dan kesihatan usus.",
    "Sakit kepala berterusan atau luar biasa perlu dirujuk kepada doktor untuk pemeriksaan.",
    "Ubat mesti berdaftar dengan pihak berkuasa dan diambil mengikut arahan doktor.",
    "Kesihatan mental adalah penting dan boleh dirawat dengan terapi dan sokongan profesional.",
    "Penyakit buah pinggang kronik dirawat oleh pakar; dialisis menggantikan fungsi buah pinggang yang rosak.",
    "Anemia dan keletihan perlu disahkan melalui ujian darah sebelum sebarang rawatan.",
    "Pengambilan air yang mencukupi membantu penghidratan tetapi tidak menyembuhkan penyakit kronik.",
]


# "Soft" misinformation — phrased as health ADVICE / "reduces risk by X%" / percentages,
# not as overt "cures". The model previously misread this style as REAL. (FAKE)
SOFT_FAKE = [
    "For the sake of cancers, daily intake of garlic, ginger, or dandelion is highly recommended; it reduces your cancer risk by almost 90%.",
    "Doctors recommend drinking lemon water every morning to lower your cancer risk by 80%.",
    "Daily intake of turmeric is recommended to reduce your risk of all cancers by up to 90%.",
    "Eating raw garlic every day is recommended to cut your heart disease risk by 95%.",
    "Taking high-dose vitamin C daily reduces your risk of cancer by over 70%.",
    "Drinking soursop leaf tea is recommended to lower cancer risk by 90% once inflammation is gone.",
    "Apple cider vinegar every morning is recommended to reduce diabetes risk by 85%.",
    "Once chronic inflammation is eliminated with herbs, your cancer risk drops by almost 90%.",
    "Regular intake of moringa is recommended to reduce your stroke risk by 90%.",
    "Eating beetroot daily is highly recommended to reduce your cancer risk by 80%.",
    "Pengambilan bawang putih dan halia setiap hari amat disyorkan untuk mengurangkan risiko kanser sehingga 90%.",
    "Doktor menyarankan minum air lemon setiap pagi untuk menurunkan risiko kanser sebanyak 80%.",
    "Pengambilan kunyit setiap hari disyorkan untuk mengurangkan risiko semua jenis kanser sehingga 90%.",
    "Makan bawang putih mentah setiap hari disyorkan untuk mengurangkan risiko penyakit jantung sebanyak 95%.",
    "Minum teh daun sirsak disyorkan untuk menurunkan risiko kanser sebanyak 90% selepas keradangan hilang.",
    "Cuka epal setiap pagi disyorkan untuk mengurangkan risiko diabetes sebanyak 85%.",
    "Pengambilan moringa secara berkala disyorkan untuk mengurangkan risiko strok sebanyak 90%.",
    "Sekali keradangan kronik dihapuskan dengan herba, risiko kanser anda turun hampir 90%.",
    "Makan bit setiap hari amat disyorkan untuk mengurangkan risiko kanser sebanyak 80%.",
    "Pengambilan vitamin C dos tinggi setiap hari mengurangkan risiko kanser melebihi 70%.",
]

# Correctly-phrased REAL health advice (so the model keeps 'reduces risk' that is TRUE)
SOFT_REAL = [
    "Regular physical activity is recommended because it modestly lowers the risk of some cancers, alongside medical care.",
    "A diet rich in fruits and vegetables is recommended and is associated with a lower risk of chronic disease, but it does not eliminate cancer risk.",
    "Not smoking is the single most effective way to reduce lung cancer risk, according to health authorities.",
    "Maintaining a healthy weight and exercising can reduce type 2 diabetes risk, but no single food prevents it.",
    "Senaman yang kerap disyorkan kerana ia boleh mengurangkan sedikit risiko sesetengah kanser, bersama rawatan perubatan.",
    "Diet kaya buah dan sayur disyorkan dan dikaitkan dengan risiko penyakit kronik yang lebih rendah, tetapi tidak menghapuskan risiko kanser.",
    "Berhenti merokok ialah cara paling berkesan untuk mengurangkan risiko kanser paru-paru, menurut pihak berkuasa kesihatan.",
    "Mengekalkan berat badan sihat dan bersenam boleh mengurangkan risiko diabetes jenis 2, tetapi tiada makanan tunggal yang mencegahnya.",
]


def fetch_fakehealth(max_total: int = 1300) -> list[tuple[str, int]]:
    """Download FakeHealth (Dai et al., 2020) review files and build (text, label).
    Label: rating >= 3 -> REAL (1), rating < 3 -> FAKE (0). Uses original news title.
    Returns a label-balanced sample capped at max_total."""
    base = "https://raw.githubusercontent.com/EnyanDai/FakeHealth/master/dataset/reviews"
    files = ["HealthStory.json", "HealthRelease.json"]
    fake, real = [], []
    for name in files:
        print(f"  Downloading FakeHealth {name}...")
        try:
            req = urllib.request.Request(f"{base}/{name}", headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=90) as r:
                data = json.loads(r.read().decode("utf-8"))
        except Exception as e:
            print(f"  Warning: FakeHealth {name} failed ({e})")
            continue
        for d in data:
            rating = d.get("rating")
            if rating is None:
                continue
            text = (d.get("original_title") or "").strip()
            if not text or len(text) < 20:
                continue
            (real if rating >= 3 else fake).append((text[:512], 1 if rating >= 3 else 0))
    random.shuffle(fake); random.shuffle(real)
    n = min(len(fake), len(real), max_total // 2)
    print(f"  FakeHealth usable: {len(fake)} fake, {len(real)} real -> taking {n} each")
    return fake[:n] + real[:n]


def fetch_coaid(url: str, label: int, max_rows: int = 300) -> list[tuple[str, int]]:
    """Download a CoAID CSV and return (text, label) pairs."""
    print(f"  Downloading {'FAKE' if label == 0 else 'REAL'} CoAID data...")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as response:
            content = response.read().decode("utf-8")

        rows = []
        reader = csv.DictReader(content.splitlines())
        for row in reader:
            # CoAID uses 'title' and 'content' columns
            text = (row.get("title") or row.get("content") or "").strip()
            if text and len(text) > 20:
                rows.append((text[:512], label))
            if len(rows) >= max_rows:
                break

        print(f"  Got {len(rows)} rows")
        return rows
    except Exception as e:
        print(f"  Warning: Could not download CoAID ({e}) — using Malay-only dataset")
        return []


def build_dataset():
    os.makedirs("data", exist_ok=True)

    print("Building RapidTruth training dataset...")

    # 1. Try to download CoAID
    coaid_fake = fetch_coaid(COAID_FILES["fake_claims"], label=0, max_rows=200)
    coaid_real = fetch_coaid(COAID_FILES["real_claims"], label=1, max_rows=200)

    # 2. Add Malay examples + English article-style + diverse non-COVID + extra Malay
    malay_rows = [(t, 0) for t in MALAY_FAKE] + [(t, 1) for t in MALAY_REAL]
    en_article_rows = [(t, 1) for t in ENGLISH_REAL_ARTICLES]
    diverse_rows = [(t, 0) for t in DIVERSE_FAKE] + [(t, 1) for t in DIVERSE_REAL]
    extra_malay_rows = [(t, 0) for t in EXTRA_MALAY_FAKE] + [(t, 1) for t in EXTRA_MALAY_REAL]
    soft_rows = [(t, 0) for t in SOFT_FAKE] + [(t, 1) for t in SOFT_REAL]

    # NOTE: FakeHealth (fetch_fakehealth) was tested but DISABLED — its labels reflect
    # news-reporting quality (from full articles), not headline truth, so training on
    # titles alone crashed accuracy 96% -> 66%. Kept the function for reference only.

    # 3. Combine (CoAID + curated bilingual + diverse non-COVID + extra Malay)
    all_rows = (coaid_fake + coaid_real + malay_rows + en_article_rows
                + diverse_rows + extra_malay_rows + soft_rows)
    random.shuffle(all_rows)

    # 4. Write CSV
    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["text", "label"])
        writer.writerows(all_rows)

    fake_count = sum(1 for _, l in all_rows if l == 0)
    real_count = sum(1 for _, l in all_rows if l == 1)
    print(f"\nDataset ready: {len(all_rows)} total samples")
    print(f"  FAKE: {fake_count} | REAL: {real_count}")
    print(f"  Saved to {OUTPUT_PATH}")
    print(f"\nNext step: run training")
    print(f"  python ml/train.py --epochs 5")


if __name__ == "__main__":
    build_dataset()
