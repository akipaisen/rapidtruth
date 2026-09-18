"""
Dataset preparation for BERT fine-tuning.

Expected CSV format (data/health_misinfo.csv):
    text,label
    "Minum air lemon sembuhkan kanser...",0
    "Vaksin COVID-19 telah diluluskan...",1

Label: 0 = FAKE, 1 = REAL
"""
import csv
import os
import random
from pathlib import Path

SEED_FAKE = [
    # Cancer / alternative medicine
    "Minum air kelapa hijau setiap pagi boleh sembuhkan diabetes sepenuhnya.",
    "Bawang putih mentah boleh membunuh virus HIV jika dimakan setiap hari.",
    "Jus nanas pekat boleh melarutkan batu karang dalam masa 3 hari.",
    "Garam laut boleh bersihkan paru-paru daripada virus jika dihidu setiap hari.",
    "Kencing unta boleh menyembuhkan semua penyakit termasuk kanser.",
    "Minum jus bawang putih dan halia setiap pagi boleh sembuhkan kanser peringkat awal.",
    "Kunyit dicampur madu boleh menyembuhkan kanser payudara dalam 30 hari.",
    "Air rebusan daun sirsak boleh membunuh sel kanser lebih berkesan daripada kemoterapi.",
    "Terapi magnet boleh sembuhkan diabetes dan tekanan darah tinggi tanpa ubat.",
    "Makan biji betik mentah setiap hari boleh sembuhkan buah pinggang yang rosak.",
    # COVID / vaccine misinformation
    "Vaksin COVID-19 mengandungi cip elektronik untuk memantau pergerakan anda.",
    "Drinking bleach kills coronavirus and is recommended by doctors.",
    "5G towers are transmitting radiation that causes cancer and COVID-19.",
    "Vaksin COVID-19 menyebabkan mandul dan digunakan untuk kurangkan populasi dunia.",
    "Minyak kayu putih boleh membunuh virus COVID-19 jika disapukan ke hidung.",
    "Vitamin C dos tinggi boleh mencegah dan menyembuhkan COVID-19 sepenuhnya.",
    "Berjemur di bawah matahari selama 15 minit boleh membunuh virus corona dalam badan.",
    "Ubat cacing ivermectin terbukti 100% berkesan mengubati COVID-19.",
    # General health misinformation
    "Makan telur mentah setiap hari meningkatkan kecerdasan otak sebanyak 50%.",
    "Air sejuk yang diminum semasa makan menyebabkan lemak beku dalam badan.",
    "Tidur dengan kipas angin menyebabkan kematian akibat kekurangan oksigen.",
    "Telefon bimbit menyebabkan barah otak jika digunakan lebih 1 jam sehari.",
    "Gula melaka boleh gantikan insulin untuk pesakit diabetes.",
    "Semua penyakit kronik boleh disembuhkan dengan berpuasa 40 hari.",
    "Minum air panas dengan lemon setiap pagi boleh membuang racun dari hati.",
    "Darah haid yang tidak lancar boleh disembuhkan dengan minum cuka epal.",
    "Orang yang makan daging merah setiap hari tidak akan dapat kanser usus.",
    "Antibiotik boleh menyembuhkan demam denggi dalam masa 24 jam.",
    "Susu kambing boleh menyembuhkan asma dan alahan sepenuhnya.",
    "Minyak kelapa dara boleh membalikkan penyakit Alzheimer.",
]

SEED_REAL = [
    # ── Short verified health facts (Malay) ──────────────────────────────────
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
    # ── Short verified health facts (English) ────────────────────────────────
    "Regular handwashing with soap for 20 seconds reduces infection risk significantly.",
    "Blood pressure can be managed with medication, diet changes, and regular exercise.",
    "Dietary fiber found in vegetables and whole grains helps reduce cholesterol levels.",
    "Getting enough sleep helps the immune system fight infections more effectively.",
    "Depression is a medical condition that can be treated with therapy and medication.",
    "Sunscreen with SPF 30 or higher should be applied daily to prevent skin cancer.",
    "High sodium intake is linked to increased risk of hypertension and kidney disease.",
    "Breast cancer survival rates improve significantly with early detection and treatment.",
    "Physical activity reduces the risk of type 2 diabetes by improving insulin sensitivity.",
    "Influenza vaccines are updated annually to match circulating virus strains.",
    # ── Article-style REAL excerpts (English) — these teach BERT that long ──
    # ── legitimate health journalism is REAL, not FAKE ───────────────────────
    "According to the American Heart Association, the three best exercises for heart health are walking, swimming, and cycling. Experts recommend at least 150 minutes of moderate-intensity cardio per week to reduce cardiovascular disease risk. These activities lower resting heart rate, improve blood pressure, and reduce bad cholesterol.",
    "A new study published in the New England Journal of Medicine confirms that the Mediterranean diet, rich in olive oil, fish, and vegetables, reduces heart disease risk by 30%. Researchers followed 7,000 participants over five years and found significant reductions in stroke and heart attack rates.",
    "The CDC recommends that adults aged 50 and older get a colonoscopy every 10 years to screen for colorectal cancer. Early detection through screening reduces colorectal cancer deaths by up to 60%. The procedure is safe and widely available at hospitals and clinics.",
    "Researchers at Harvard Medical School found that regular aerobic exercise improves brain health and reduces the risk of dementia by up to 35%. Even moderate activities like brisk walking for 30 minutes a day showed significant cognitive benefits in adults over 60.",
    "According to the WHO, type 2 diabetes affects over 400 million people worldwide and is largely preventable. Lifestyle changes including a healthy diet, 30 minutes of daily exercise, and maintaining a healthy weight can prevent or delay the onset of the disease in high-risk individuals.",
    "A large clinical trial published in The Lancet found that statin medications effectively reduce LDL cholesterol and significantly lower the risk of heart attacks and strokes in high-risk patients. The benefits far outweigh the risks for most people with cardiovascular disease.",
    "The Mayo Clinic reports that intermittent fasting, when done correctly, can help with weight management and improve metabolic health markers like blood sugar and insulin sensitivity. However, it is not suitable for everyone, including pregnant women and people with eating disorders.",
    "Dermatologists recommend applying broad-spectrum sunscreen with at least SPF 30 every day, even on cloudy days, to protect against UV radiation. Studies show that consistent sunscreen use reduces skin cancer risk by up to 40% and prevents premature aging.",
    "According to the National Sleep Foundation, adults should aim for 7 to 9 hours of sleep per night. Chronic sleep deprivation is linked to increased risk of obesity, diabetes, heart disease, and weakened immune function. Good sleep hygiene includes maintaining a consistent schedule and limiting screen time before bed.",
    "Research published in JAMA shows that cognitive behavioural therapy (CBT) is as effective as antidepressants for treating mild to moderate depression. CBT teaches patients to identify and change negative thought patterns and is recommended as a first-line treatment for depression by major health organisations.",
    "The WHO recommends exclusive breastfeeding for the first six months of a baby's life. Breast milk provides all the nutrients a newborn needs and contains antibodies that protect against many common childhood illnesses. Breastfeeding also reduces the mother's risk of breast and ovarian cancer.",
    "According to the American Diabetes Association, blood sugar monitoring is a key part of diabetes management. People with type 2 diabetes should work with their doctor to determine target glucose levels and how often to check. Regular monitoring helps prevent dangerous complications including kidney disease and vision loss.",
    "A comprehensive review by Cochrane found strong evidence that childhood vaccines are safe and effective at preventing serious diseases. Vaccination programmes have eliminated smallpox, nearly eradicated polio, and dramatically reduced deaths from measles and diphtheria worldwide.",
    "Healthline reports that omega-3 fatty acids found in oily fish like salmon, mackerel, and sardines have significant cardiovascular benefits. Regular consumption is associated with lower triglyceride levels, reduced inflammation, and decreased risk of sudden cardiac death.",
    "According to WHO guidelines, adults should consume less than 5 grams of salt per day. Reducing sodium intake can lower blood pressure and decrease the risk of cardiovascular disease and stroke. Processed foods are the main source of excess sodium in most diets.",
    # ── Article-style REAL excerpts (Malay) ──────────────────────────────────
    "Menurut Kementerian Kesihatan Malaysia, senaman aerobik seperti berjalan pantas, berenang, dan berbasikal selama 150 minit seminggu dapat mengurangkan risiko penyakit jantung dengan ketara. Pakar kesihatan mengesyorkan aktiviti fizikal secara konsisten untuk mengekalkan kesihatan jantung dan mengelakkan hipertensi.",
    "KKM melaporkan bahawa diabetes jenis 2 boleh dicegah melalui perubahan gaya hidup termasuk pemakanan sihat, senaman tetap, dan pengurusan berat badan. Program Promosi Kesihatan KKM menawarkan pemeriksaan percuma di klinik kesihatan kerajaan seluruh Malaysia untuk mengesan diabetes peringkat awal.",
    "Kajian yang dijalankan oleh Universiti Malaya mendapati bahawa wanita yang menjalani pemeriksaan mamografi secara berkala mempunyai kadar kemandirian kanser payudara yang jauh lebih tinggi. Doktor mengesyorkan pemeriksaan setiap dua tahun untuk wanita berumur 40 tahun ke atas.",
]


def generate_seed_csv(output_path: str = "data/health_misinfo.csv", n_augment: int = 0):
    """Write synthetic dataset to CSV. n_augment=0 disables word-shuffle augmentation."""
    os.makedirs(Path(output_path).parent, exist_ok=True)
    rows = [(t, 0) for t in SEED_FAKE] + [(t, 1) for t in SEED_REAL]

    if n_augment > 0:
        augmented = []
        for text, label in rows:
            for _ in range(n_augment):
                words = text.split()
                random.shuffle(words)
                augmented.append((" ".join(words), label))
        rows = rows + augmented

    random.shuffle(rows)

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["text", "label"])
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {output_path}")
    return output_path


def load_csv(path: str) -> tuple[list[str], list[int]]:
    texts, labels = [], []
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            texts.append(row["text"])
            labels.append(int(row["label"]))
    return texts, labels


if __name__ == "__main__":
    generate_seed_csv()
