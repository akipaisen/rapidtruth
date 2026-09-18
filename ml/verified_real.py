# -*- coding: utf-8 -*-
"""Curated REAL (verified) health claims for the RapidTruth dataset.

Each statement is a well-established medical fact, verifiable against WHO,
Kementerian Kesihatan Malaysia (KKM / myhealth.gov.my), CDC, or peer-reviewed
guidance. Malay-heavy by design (PSM2 target: manual set ~70% Malay) to balance
the Malay FAKE claims scraped from sebenarnya.my.

label = 1 (REAL) for every entry.
"""

# ── Verified Malay health facts (diverse topics, non-COVID-centric) ──────────
REAL_MS = [
    # Nutrition & diet
    "Pengambilan buah dan sayur sekurang-kurangnya lima hidangan sehari membantu mengurangkan risiko penyakit jantung.",
    "Mengurangkan pengambilan makanan bergula membantu mencegah obesiti dan diabetes jenis 2.",
    "Serat daripada bijirin penuh dan sayur membantu melancarkan sistem penghadaman.",
    "Pengambilan garam yang berlebihan meningkatkan risiko tekanan darah tinggi.",
    "Minum air yang cukup setiap hari penting untuk fungsi buah pinggang yang sihat.",
    "Sarapan pagi yang seimbang membantu mengekalkan tenaga dan tumpuan sepanjang hari.",
    "Lemak trans dalam makanan diproses dikaitkan dengan peningkatan risiko penyakit jantung.",
    "Pengambilan protein yang mencukupi penting untuk pembinaan dan pemulihan otot.",
    # Physical activity
    "Bersenam sekurang-kurangnya 150 minit seminggu mengurangkan risiko penyakit kronik.",
    "Berjalan kaki setiap hari membantu mengawal berat badan dan menguatkan jantung.",
    "Aktiviti fizikal yang kerap membantu mengurangkan tekanan dan meningkatkan kesihatan mental.",
    "Senaman rintangan membantu mengekalkan kepadatan tulang pada orang dewasa yang semakin berusia.",
    # Chronic disease
    "Diabetes jenis 2 boleh dikawal melalui pemakanan sihat, senaman, dan ubat yang ditetapkan doktor.",
    "Tekanan darah tinggi yang tidak dirawat boleh menyebabkan strok dan serangan jantung.",
    "Pesakit kencing manis perlu memantau paras gula dalam darah secara berkala.",
    "Kolesterol tinggi boleh dikurangkan melalui diet rendah lemak tepu dan senaman.",
    "Pemeriksaan kesihatan berkala membantu mengesan penyakit kronik pada peringkat awal.",
    # Cancer & screening
    "Pemeriksaan mamografi berkala membantu mengesan kanser payudara pada peringkat awal.",
    "Ujian Pap smear membantu mengesan perubahan sel serviks sebelum menjadi kanser.",
    "Merokok merupakan punca utama kanser paru-paru dan penyakit jantung.",
    "Pengesanan awal kanser meningkatkan kadar kejayaan rawatan dengan ketara.",
    "Vaksin HPV membantu mencegah kanser serviks dalam kalangan wanita muda.",
    # Vaccination & infection
    "Kanak-kanak perlu divaksin mengikut jadual imunisasi kebangsaan untuk perlindungan optimum.",
    "Vaksin telah melalui ujian klinikal yang ketat sebelum diluluskan untuk kegunaan awam.",
    "Mencuci tangan dengan sabun selama 20 saat berkesan mencegah penyebaran kuman.",
    "Antibiotik tidak berkesan terhadap jangkitan virus seperti selesema biasa.",
    "Penggunaan antibiotik yang berlebihan boleh menyebabkan rintangan antibiotik.",
    "Demam denggi disebarkan melalui gigitan nyamuk Aedes yang membiak dalam air bertakung.",
    "Membersihkan tempat pembiakan nyamuk membantu mencegah wabak denggi.",
    "Tuberkulosis boleh diubati sepenuhnya dengan rawatan antibiotik yang lengkap.",
    # Maternal & child health
    "Penyusuan susu ibu secara eksklusif disyorkan untuk enam bulan pertama kehidupan bayi.",
    "Pengambilan asid folik semasa kehamilan membantu mencegah kecacatan tiub saraf bayi.",
    "Pemeriksaan antenatal berkala penting untuk memantau kesihatan ibu dan bayi.",
    "Kanak-kanak memerlukan pemakanan seimbang untuk tumbesaran fizikal dan mental yang sihat.",
    # Mental health
    "Kemurungan merupakan keadaan perubatan yang boleh dirawat melalui terapi dan ubat.",
    "Tidur yang cukup antara tujuh hingga sembilan jam penting untuk kesihatan mental.",
    "Mendapatkan bantuan profesional untuk masalah kesihatan mental adalah langkah yang wajar.",
    "Aktiviti sosial dan sokongan keluarga membantu mengurangkan risiko kemurungan.",
    # Lifestyle & prevention
    "Merokok pasif turut membahayakan kesihatan orang di sekeliling perokok.",
    "Pengambilan alkohol yang berlebihan boleh merosakkan hati dan meningkatkan risiko kanser.",
    "Menggunakan pelindung matahari membantu mengurangkan risiko kanser kulit.",
    "Menjaga berat badan yang sihat mengurangkan risiko pelbagai penyakit kronik.",
    "Pemeriksaan gigi berkala membantu mencegah masalah gusi dan kerosakan gigi.",
    "Mengehadkan masa skrin dan berehat mata membantu mengurangkan ketegangan mata.",
    # Medication safety
    "Ubat yang ditetapkan doktor perlu diambil mengikut dos dan tempoh yang disarankan.",
    "Ubat tidak sepatutnya dikongsi dengan orang lain walaupun gejalanya kelihatan sama.",
    "Suplemen kesihatan tidak boleh menggantikan rawatan perubatan yang ditetapkan doktor.",
    "Membeli ubat daripada sumber yang tidak sah boleh membahayakan kesihatan.",
    # First aid & general
    "Rawatan segera untuk strok dalam tempoh emas meningkatkan peluang pemulihan pesakit.",
    "Tanda serangan jantung termasuk sakit dada, sesak nafas, dan berpeluh sejuk.",
    "Kecederaan kepala yang serius memerlukan pemeriksaan perubatan segera.",
]

# ── Verified English health facts ────────────────────────────────────────────
REAL_EN = [
    "Eating at least five servings of fruits and vegetables daily lowers the risk of chronic disease.",
    "Regular physical activity reduces the risk of type 2 diabetes and heart disease.",
    "Handwashing with soap for at least 20 seconds helps prevent the spread of infection.",
    "Vaccines undergo rigorous clinical trials before being approved for public use.",
    "Antibiotics are ineffective against viral infections such as the common cold.",
    "High blood pressure often has no symptoms but increases the risk of stroke.",
    "Early detection through cancer screening significantly improves treatment outcomes.",
    "Adults should aim for seven to nine hours of sleep each night for good health.",
    "Reducing salt intake helps lower blood pressure and cardiovascular risk.",
    "Sunscreen with SPF 30 or higher helps protect against skin cancer.",
    "Breastfeeding provides infants with antibodies that protect against common illnesses.",
    "Smoking is the leading preventable cause of lung cancer and heart disease.",
    "Managing diabetes involves a balanced diet, exercise, and prescribed medication.",
    "Folic acid during pregnancy helps prevent neural tube defects in babies.",
    "Depression is a treatable medical condition, not a personal weakness.",
    "Dengue fever is spread by Aedes mosquitoes that breed in stagnant water.",
    "Overuse of antibiotics contributes to the rise of antibiotic-resistant bacteria.",
    "A healthy body weight reduces the risk of many chronic diseases.",
    "Regular dental check-ups help prevent gum disease and tooth decay.",
    "Cervical cancer can be prevented through HPV vaccination and regular screening.",
]


def rows():
    """Return list of (text, label=1) for all curated REAL facts."""
    return [(t, 1) for t in REAL_MS + REAL_EN]


if __name__ == "__main__":
    r = rows()
    print(f"{len(r)} curated REAL facts ({len(REAL_MS)} Malay, {len(REAL_EN)} English)")
