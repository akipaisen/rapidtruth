-- Additional verified facts — 2025/2026 health topics, medical devices,
-- aesthetic health, GLP-1 drugs, mpox, antimicrobial resistance, etc.

-- ─── MEDICAL DEVICES & AESTHETIC CLINICS ────────────────────────────────────
INSERT INTO verified_facts (content, source, category, language) VALUES
('All medical devices sold or used in Malaysia must be registered with the Medical Device Authority (MDA) under the Medical Device Act 2012. Using unregistered devices is illegal and dangerous.', 'MDA Malaysia', 'medical-devices', 'en'),
('The Ministry of Domestic Trade and Cost of Living (KPDN) and the Medical Device Authority regularly conduct raids on aesthetic clinics using unregistered medical devices.', 'KPDN Malaysia', 'medical-devices', 'en'),
('High-tech skin therapy machines, ultrasound devices, and aesthetic equipment must carry MDA registration before use in Malaysian clinics.', 'MDA Malaysia', 'medical-devices', 'en'),
('Semua peralatan perubatan yang digunakan di klinik Malaysia mesti berdaftar dengan Pihak Berkuasa Peranti Perubatan (MDA) di bawah Akta Peranti Perubatan 2012.', 'MDA Malaysia', 'medical-devices', 'ms'),
('Klinik estetik yang menggunakan peralatan tidak berdaftar boleh didakwa dan ditutup oleh Bahagian Penguatkuasaan KPDN.', 'KPDN Malaysia', 'medical-devices', 'ms'),
('Consumers should verify that aesthetic clinic devices are MDA-registered before undergoing any treatment. Unregistered devices may be unsafe and untested.', 'MDA Malaysia', 'medical-devices', 'en'),

-- ─── GLP-1 / OZEMPIC / WEIGHT LOSS DRUGS (2024-2026 trending) ────────────
('Semaglutide (Ozempic, Wegovy) is an FDA and EMA-approved GLP-1 receptor agonist used to treat type 2 diabetes and obesity. It is a prescription medication and should not be used without medical supervision.', 'FDA', 'medication', 'en'),
('GLP-1 medications like semaglutide and tirzepatide can cause significant weight loss but must be prescribed by a doctor. Side effects include nausea, vomiting, and rare risk of pancreatitis.', 'Mayo Clinic', 'medication', 'en'),
('Ozempic (semaglutide) is NOT approved as a general weight loss drug without medical need. Misuse and counterfeit versions pose serious health risks.', 'WHO', 'medication', 'en'),
('Ubat penurunan berat badan seperti semaglutide (Ozempic) hanya boleh digunakan atas preskripsi doktor. Penggunaan tanpa pengawasan perubatan boleh menyebabkan kesan sampingan yang serius.', 'KKM', 'medication', 'ms'),

-- ─── MPOX / MONKEYPOX (2024-2026) ────────────────────────────────────────
('Mpox (formerly monkeypox) is a viral disease spread through close physical contact, including skin-to-skin contact, respiratory droplets, and contact with contaminated materials.', 'WHO', 'infectious-disease', 'en'),
('Mpox symptoms include fever, rash, and swollen lymph nodes. Most cases resolve within 2–4 weeks. Severe cases are more common in immunocompromised individuals.', 'WHO', 'infectious-disease', 'en'),
('The mpox vaccine (JYNNEOS/Imvamune) is approved and effective at preventing mpox. KKM Malaysia has approved its use for high-risk groups.', 'WHO', 'infectious-disease', 'en'),
('Mpox tidak tersebar melalui udara sahaja. Ia memerlukan sentuhan rapat kulit ke kulit atau sentuhan dengan bahan yang tercemar. Vaksin mpox tersedia untuk kumpulan berisiko tinggi.', 'KKM', 'infectious-disease', 'ms'),

-- ─── ANTIMICROBIAL RESISTANCE (AMR) ──────────────────────────────────────
('Antimicrobial resistance (AMR) is one of the top global health threats. Overuse of antibiotics is the primary driver. WHO urges use of antibiotics only when prescribed by a doctor.', 'WHO', 'medication', 'en'),
('Malaysia''s National Action Plan on AMR aims to reduce inappropriate antibiotic prescribing by 50% by 2025. Patients should complete full antibiotic courses and never share them.', 'KKM', 'medication', 'en'),
('Rintangan antimikrob (AMR) berlaku apabila bakteria tidak lagi bertindak balas kepada antibiotik. Jangan gunakan antibiotik tanpa preskripsi doktor.', 'KKM', 'medication', 'ms'),

-- ─── AI IN HEALTHCARE (2025-2026) ────────────────────────────────────────
('AI-based diagnostic tools are being integrated into Malaysian hospitals for early detection of diabetic retinopathy, cancer screening, and radiology. These tools assist doctors but do not replace clinical judgment.', 'MOH Malaysia', 'technology', 'en'),
('Health apps and AI chatbots can provide general health information but cannot diagnose medical conditions. Always consult a licensed doctor for diagnosis and treatment.', 'WHO', 'technology', 'en'),
('Aplikasi kesihatan dan alat AI boleh memberikan maklumat am tetapi tidak boleh mendiagnosis penyakit. Sentiasa berjumpa doktor berlesen untuk diagnosis dan rawatan.', 'KKM', 'technology', 'ms'),

-- ─── DENGUE (ONGOING IN MALAYSIA) ────────────────────────────────────────
('Dengue fever is endemic in Malaysia. There is no specific antiviral treatment — management is supportive with fluids and rest. Watch for warning signs like severe abdominal pain or bleeding.', 'KKM', 'infectious-disease', 'en'),
('The dengue vaccine (Dengvaxia) is available in Malaysia for individuals aged 9–45 who have had a previous confirmed dengue infection. It is not recommended for dengue-naive individuals.', 'KKM', 'infectious-disease', 'en'),
('Pencegahan denggi terbaik adalah menghapuskan tempat pembiakan nyamuk Aedes — buang air bertakung, gunakan ubat nyamuk, dan pasang kelambu.', 'KKM', 'infectious-disease', 'ms'),
('Denggi teruk (demam denggi berdarah) boleh mengancam nyawa. Dapatkan rawatan segera jika mengalami sakit perut teruk, muntah berterusan, pendarahan, atau kesedaran berkurangan.', 'KKM', 'infectious-disease', 'ms'),

-- ─── MENTAL HEALTH (MALAYSIA 2025) ──────────────────────────────────────
('According to the 2023 National Health and Morbidity Survey, 1 in 5 Malaysians experience mental health issues. The government has expanded mental health services at government hospitals and clinics.', 'MOH Malaysia', 'mental-health', 'en'),
('Malaysia''s Mental Health Act 2001 protects the rights of people with mental illness. Seeking mental health treatment does not affect employment or legal status in most cases.', 'MOH Malaysia', 'mental-health', 'en'),
('Talian Kasih 15999 adalah talian bantuan krisis mental 24 jam yang disediakan oleh Kementerian Pembangunan Wanita, Keluarga dan Masyarakat Malaysia.', 'KPWKM', 'mental-health', 'ms'),
('Kesihatan mental adalah sebahagian penting daripada kesihatan keseluruhan. Mendapatkan bantuan profesional untuk masalah mental adalah normal dan digalakkan.', 'KKM', 'mental-health', 'ms'),

-- ─── CANCER SCREENING (MALAYSIA 2025) ───────────────────────────────────
('KKM Malaysia provides free breast cancer screening (mammography) for women aged 40–74 at government health clinics under the National Cancer Screening Programme.', 'KKM', 'cancer', 'en'),
('Colorectal cancer is the most common cancer in Malaysian men. Faecal Immunochemical Test (FIT) screening is available free at government hospitals for those aged 50 and above.', 'KKM', 'cancer', 'en'),
('Program Saringan Kanser Kebangsaan KKM menawarkan ujian kanser serviks (Pap smear), kanser payudara (mamografi), dan kanser kolon percuma di klinik kesihatan kerajaan.', 'KKM', 'cancer', 'ms'),

-- ─── FOOD SAFETY & SUPPLEMENTS ──────────────────────────────────────────
('All health supplements sold in Malaysia must be registered with the National Pharmaceutical Regulatory Agency (NPRA/BPFk). Unregistered supplements may contain harmful adulterants.', 'NPRA Malaysia', 'nutrition', 'en'),
('The NPRA has repeatedly found illegal prescription drugs (including sildenafil and sibutramine) in unregistered health supplements sold online. Never buy supplements without NPRA registration.', 'NPRA Malaysia', 'nutrition', 'en'),
('Semua suplemen kesihatan di Malaysia mesti berdaftar dengan Biro Pengawalan Farmaseutikal Kebangsaan (BPFK/NPRA). Semak pendaftaran di portal BeSSeT NPRA sebelum membeli.', 'NPRA Malaysia', 'nutrition', 'ms'),
('Suplemen yang mendakwa boleh sembuhkan kanser, diabetes, atau HIV tanpa kajian klinikal adalah tidak benar. Laporan kepada NPRA jika menemui produk sedemikian.', 'NPRA Malaysia', 'nutrition', 'ms'),

-- ─── HYPERTENSION & STROKE (MALAYSIA 2025) ──────────────────────────────
('According to the 2023 NHMS, nearly 30% of Malaysian adults have hypertension (high blood pressure), and many are unaware. Regular screening is recommended from age 18.', 'MOH Malaysia', 'heart-health', 'en'),
('Stroke is a medical emergency. The FAST test: Face drooping, Arm weakness, Speech difficulty, Time to call 999. Immediate treatment within the "golden hour" greatly improves outcomes.', 'MOH Malaysia', 'heart-health', 'en'),
('Strok adalah kecemasan perubatan. Kenali tanda FAST: Muka mencong, Angkat tangan (lemah sebelah), Sukar bercakap, Telefon 999 segera. Rawatan awal dalam masa 1 jam menyelamatkan nyawa.', 'KKM', 'heart-health', 'ms'),

-- ─── KIDNEY DISEASE ──────────────────────────────────────────────────────
('Malaysia has one of the highest rates of end-stage kidney disease in Asia, largely driven by uncontrolled diabetes and hypertension. Regular kidney function tests are recommended for diabetics.', 'Malaysian Society of Nephrology', 'kidney-health', 'en'),
('Early-stage chronic kidney disease (CKD) has no symptoms. Blood and urine tests (eGFR, ACR) are the only way to detect it early. Diabetics and hypertensive patients should test annually.', 'MOH Malaysia', 'kidney-health', 'en'),
('Penyakit buah pinggang kronik sering tidak menunjukkan gejala pada peringkat awal. Pesakit diabetes dan hipertensi harus menjalani ujian fungsi buah pinggang setiap tahun.', 'KKM', 'kidney-health', 'ms'),

-- ─── SEXUAL & REPRODUCTIVE HEALTH ───────────────────────────────────────
('HIV is transmitted through unprotected sex, sharing needles, and mother-to-child transmission. It is NOT spread through casual contact, hugging, sharing food, or mosquito bites.', 'WHO', 'sexual-health', 'en'),
('Pre-Exposure Prophylaxis (PrEP) is a daily medication that reduces HIV infection risk by over 99% when taken consistently. It is available at selected KKM clinics in Malaysia.', 'KKM', 'sexual-health', 'en'),
('HIV tidak tersebar melalui sentuhan biasa, pelukan, perkongsian makanan, atau gigitan nyamuk. Ia hanya merebak melalui hubungan seks tanpa perlindungan, jarum bersama, atau daripada ibu kepada anak.', 'KKM', 'sexual-health', 'ms'),

-- ─── TRADITIONAL & COMPLEMENTARY MEDICINE ───────────────────────────────
('Traditional and Complementary Medicine (T&CM) practitioners in Malaysia must be registered with the Traditional and Complementary Medicine Division of KKM.', 'KKM', 'alternative-medicine', 'en'),
('There is no scientific evidence that "black seed" (habbatus sauda), honey, or herbal concoctions can cure cancer, HIV, or diabetes. They may complement treatment but cannot replace proven medical therapy.', 'KKM', 'alternative-medicine', 'en'),
('Pengamal perubatan tradisional dan komplementari (T&CM) mesti berdaftar dengan Bahagian Perubatan Tradisional dan Komplementari KKM. Periksa pendaftaran sebelum mendapatkan rawatan.', 'KKM', 'alternative-medicine', 'ms'),
('Habbatus sauda, madu, dan herba boleh menjadi makanan tambahan yang bermanfaat, tetapi tidak terbukti secara saintifik dapat menyembuhkan kanser, HIV, atau diabetes.', 'KKM', 'alternative-medicine', 'ms')

ON CONFLICT DO NOTHING;
