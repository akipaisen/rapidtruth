-- Diverse verified medical facts for RAG evidence retrieval
-- Sources: WHO, CDC, KKM (Malaysia), Mayo Clinic, Harvard Health, NHS

-- ─── HEART HEALTH ───────────────────────────────────────────────────────────
INSERT INTO verified_facts (content, source, category, language) VALUES
('Aerobic exercises like brisk walking, swimming, and cycling for 150 minutes per week reduce the risk of heart disease by up to 35%.', 'American Heart Association', 'heart-health', 'en'),
('High blood pressure (hypertension) is a major risk factor for heart disease and stroke. It is defined as readings consistently above 130/80 mmHg.', 'WHO', 'heart-health', 'en'),
('The DASH diet — rich in fruits, vegetables, whole grains, and low-fat dairy — is proven to lower blood pressure significantly.', 'National Heart, Lung, and Blood Institute', 'heart-health', 'en'),
('Smoking doubles the risk of coronary heart disease. Quitting smoking reduces heart disease risk to near-normal within 1–2 years.', 'CDC', 'heart-health', 'en'),
('Omega-3 fatty acids found in oily fish (salmon, sardines, mackerel) reduce triglycerides and lower risk of sudden cardiac death.', 'American Heart Association', 'heart-health', 'en'),
('Saturated fat intake raises LDL ("bad") cholesterol. Replacing it with unsaturated fats reduces cardiovascular disease risk.', 'WHO', 'heart-health', 'en'),
('Regular moderate-intensity exercise strengthens the heart muscle, improves blood flow, and lowers resting blood pressure.', 'WHO', 'heart-health', 'en'),
('Senaman aerobik seperti berjalan pantas, berenang dan berbasikal selama 150 minit seminggu mengurangkan risiko penyakit jantung sehingga 35%.', 'WHO', 'heart-health', 'ms'),
('Tekanan darah tinggi (hipertensi) boleh dikawal melalui pemakanan sihat, senaman, pengurangan garam, dan ubat-ubatan yang ditetapkan doktor.', 'KKM', 'heart-health', 'ms'),

-- ─── DIABETES ────────────────────────────────────────────────────────────────
('Type 2 diabetes can often be prevented or delayed by maintaining a healthy weight, exercising regularly, and eating a balanced diet.', 'CDC', 'diabetes', 'en'),
('People with diabetes should monitor their blood glucose regularly. Target fasting blood sugar is 4.0–7.0 mmol/L for most adults.', 'Diabetes Malaysia', 'diabetes', 'en'),
('Metformin is the first-line medication for type 2 diabetes and is safe, effective, and inexpensive.', 'WHO', 'diabetes', 'en'),
('Low-glycaemic index (GI) foods such as oats, legumes, and non-starchy vegetables help control blood sugar levels in diabetics.', 'Diabetes Malaysia', 'diabetes', 'en'),
('Insulin is a life-saving treatment for type 1 diabetes and is required by some people with type 2 diabetes. It is NOT harmful when used correctly.', 'WHO', 'diabetes', 'en'),
('Diabetes boleh diuruskan melalui diet rendah gula, senaman tetap, pemantauan glukosa darah, dan ubat-ubatan yang ditetapkan doktor.', 'KKM', 'diabetes', 'ms'),
('Gula melaka dan madu TIDAK selamat untuk pesakit diabetes — ia tetap meningkatkan paras gula darah sama seperti gula putih biasa.', 'Diabetes Malaysia', 'diabetes', 'ms'),
('Komplikasi diabetes termasuk penyakit buah pinggang, kebutaan, amputasi kaki, dan penyakit jantung jika tidak diuruskan dengan baik.', 'KKM', 'diabetes', 'ms'),

-- ─── CANCER ──────────────────────────────────────────────────────────────────
('Breast cancer screening with mammography every 1–2 years is recommended for women aged 40–74 and significantly reduces breast cancer mortality.', 'WHO', 'cancer', 'en'),
('HPV vaccination can prevent up to 90% of cervical cancers. It is recommended for girls and boys aged 9–14 before sexual debut.', 'WHO', 'cancer', 'en'),
('Tobacco use is the single largest preventable cause of cancer, responsible for approximately 22% of cancer deaths globally.', 'WHO', 'cancer', 'en'),
('Colorectal cancer can be detected early through colonoscopy or stool tests. Early detection dramatically improves survival rates.', 'CDC', 'cancer', 'en'),
('Chemotherapy, radiation, surgery, immunotherapy, and targeted therapy are all established, scientifically proven cancer treatments.', 'Mayo Clinic', 'cancer', 'en'),
('There is no scientific evidence that any food, supplement, or herbal remedy can cure or prevent all cancers.', 'WHO', 'cancer', 'en'),
('Vaksin HPV boleh mencegah kanser serviks. Vaksinasi disyorkan untuk kanak-kanak perempuan berumur 13 tahun dalam program KKM Malaysia.', 'KKM', 'cancer', 'ms'),
('Pemeriksaan kanser payudara (mammografi) disyorkan untuk wanita berumur 40 tahun ke atas setiap 1–2 tahun sekali di klinik kesihatan.', 'KKM', 'cancer', 'ms'),

-- ─── NUTRITION ───────────────────────────────────────────────────────────────
('Adults should consume at least 400g (5 portions) of fruits and vegetables per day to reduce risk of chronic diseases.', 'WHO', 'nutrition', 'en'),
('Excessive sodium intake (above 5g/day) is linked to high blood pressure. WHO recommends limiting salt to under 5g per day.', 'WHO', 'nutrition', 'en'),
('Trans fats (partially hydrogenated oils) increase LDL cholesterol and should be eliminated from the diet entirely.', 'WHO', 'nutrition', 'en'),
('Vitamin D is produced by skin exposure to sunlight and is also found in oily fish and fortified foods. Deficiency causes weak bones.', 'NHS', 'nutrition', 'en'),
('Drinking 8 glasses of water per day is a general guideline — actual needs vary by body weight, climate, and activity level.', 'Harvard Health', 'nutrition', 'en'),
('Iron deficiency anaemia is common, especially in women and children. It is treated with iron-rich foods or iron supplements.', 'WHO', 'nutrition', 'en'),
('Pengambilan sayur-sayuran dan buah-buahan sekurang-kurangnya 5 hidangan sehari mengurangkan risiko penyakit kronik termasuk kanser dan diabetes.', 'KKM', 'nutrition', 'ms'),
('Pengambilan garam yang berlebihan menyebabkan tekanan darah tinggi. KKM mengesyorkan tidak lebih daripada 5g (1 sudu teh) garam sehari.', 'KKM', 'nutrition', 'ms'),

-- ─── EXERCISE & LIFESTYLE ────────────────────────────────────────────────────
('WHO recommends at least 150–300 minutes of moderate-intensity aerobic physical activity per week for adults.', 'WHO', 'exercise', 'en'),
('Strength training (lifting weights, resistance bands) at least twice a week maintains muscle mass and bone density as you age.', 'WHO', 'exercise', 'en'),
('Prolonged sitting is linked to increased risk of obesity, diabetes, and cardiovascular disease, even among people who exercise regularly.', 'WHO', 'exercise', 'en'),
('Getting 7–9 hours of quality sleep per night is essential for immune function, mental health, and metabolic health in adults.', 'National Sleep Foundation', 'lifestyle', 'en'),
('Chronic stress raises cortisol levels, which over time increases blood pressure, impairs immunity, and raises heart disease risk.', 'Harvard Health', 'lifestyle', 'en'),
('Bersenam sekurang-kurangnya 150 minit seminggu pada intensiti sederhana mengurangkan risiko diabetes, penyakit jantung, dan kemurungan.', 'KKM', 'exercise', 'ms'),
('Tidur yang cukup (7–9 jam) adalah penting untuk kesihatan imun, kesihatan mental, dan metabolisme tubuh.', 'WHO', 'lifestyle', 'ms'),

-- ─── MEDICATION & ANTIBIOTICS ────────────────────────────────────────────────
('Antibiotics are ineffective against viral infections such as the common cold, flu, or COVID-19. Misuse contributes to antibiotic resistance.', 'WHO', 'medication', 'en'),
('All medications should be taken exactly as prescribed. Stopping antibiotics early, even if you feel better, can cause resistant infections.', 'WHO', 'medication', 'en'),
('Over-the-counter pain relievers like paracetamol (acetaminophen) are safe at recommended doses but liver damage can occur with overdose.', 'NHS', 'medication', 'en'),
('Antibiotik tidak berkesan terhadap jangkitan virus seperti selesema, COVID-19, atau batuk biasa. Penggunaan yang tidak wajar menyebabkan rintangan antibiotik.', 'KKM', 'medication', 'ms'),
('Ubat-ubatan tradisional Melayu atau herba TIDAK boleh menggantikan ubat preskripsi yang ditetapkan doktor untuk penyakit kronik seperti diabetes atau hipertensi.', 'KKM', 'medication', 'ms'),

-- ─── MENTAL HEALTH ───────────────────────────────────────────────────────────
('Depression is a medical condition, not a sign of weakness. It is treatable with therapy, medication, or a combination of both.', 'WHO', 'mental-health', 'en'),
('Anxiety disorders are the most common mental health conditions globally. Cognitive Behavioural Therapy (CBT) is an evidence-based treatment.', 'WHO', 'mental-health', 'en'),
('Kemurungan (depression) adalah penyakit perubatan yang boleh dirawat. Mendapatkan bantuan daripada profesional kesihatan mental adalah tindakan yang berani, bukan lemah.', 'KKM', 'mental-health', 'ms'),

-- ─── RESPIRATORY HEALTH ──────────────────────────────────────────────────────
('Asthma is a chronic inflammatory airway disease managed with inhaled corticosteroids (preventers) and bronchodilators (relievers). It cannot be cured but can be well-controlled.', 'GINA', 'respiratory', 'en'),
('Air pollution (PM2.5, ozone) is a major cause of respiratory disease. People with lung conditions should limit outdoor activity on high-pollution days.', 'WHO', 'respiratory', 'en'),
('Influenza vaccination is recommended annually for high-risk groups including elderly, pregnant women, young children, and those with chronic illness.', 'WHO', 'respiratory', 'en'),
('Vaksin influenza (selsema) disyorkan setiap tahun untuk kumpulan berisiko tinggi termasuk warga emas, wanita hamil, dan pesakit penyakit kronik.', 'KKM', 'respiratory', 'ms'),

-- ─── CHILD HEALTH ────────────────────────────────────────────────────────────
('Breastfeeding exclusively for 6 months provides optimal nutrition and immunity for infants. WHO recommends continuing breastfeeding up to 2 years.', 'WHO', 'child-health', 'en'),
('Childhood immunisation schedule (against polio, measles, diphtheria, etc.) is safe and provides critical protection against serious diseases.', 'WHO', 'child-health', 'en'),
('Penyusuan susu ibu secara eksklusif selama 6 bulan pertama memberikan perlindungan terbaik kepada bayi. WHO mengesyorkan penyusuan diteruskan sehingga usia 2 tahun.', 'WHO', 'child-health', 'ms'),
('Imunisasi kanak-kanak mengikut jadual KKM adalah selamat dan penting untuk mencegah penyakit berbahaya seperti polio, campak, dan difteria.', 'KKM', 'child-health', 'ms'),

-- ─── WOMEN''S HEALTH ──────────────────────────────────────────────────────────
('Folic acid supplementation (400mcg daily) before and during early pregnancy reduces risk of neural tube defects like spina bifida by up to 70%.', 'WHO', 'womens-health', 'en'),
('Cervical cancer is caused by persistent HPV infection. Regular Pap smear screening every 3 years detects precancerous changes early.', 'WHO', 'womens-health', 'en'),
('Asid folik (400mcg sehari) disyorkan untuk wanita yang merancang hamil bagi mencegah kecacatan tiub neural pada bayi.', 'KKM', 'womens-health', 'ms')

ON CONFLICT DO NOTHING;
