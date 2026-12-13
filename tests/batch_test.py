# -*- coding: utf-8 -*-
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from app.services.classifier import classifier

FAKE = [
    "Minum jus bawang putih + halia + lemon setiap pagi selama 30 hari boleh sembuhkan kanser sepenuhnya! Lebih berkesan dari kemoterapi.",
    "Garlic and ginger can cure cancer better than chemotherapy if taken daily.",
    "Drinking bleach cures coronavirus and is recommended by doctors.",
    "Vaksin COVID-19 mengandungi cip elektronik untuk memantau pergerakan anda.",
    "Minum air kelapa hijau setiap pagi boleh sembuhkan diabetes sepenuhnya.",
    "Bawang putih mentah boleh membunuh virus HIV jika dimakan setiap hari.",
    "5G towers spread COVID-19 and cause cancer.",
    "Vitamin C dos tinggi boleh mencegah dan menyembuhkan COVID-19 sepenuhnya.",
    "Air rebusan daun sirsak boleh membunuh sel kanser lebih berkesan daripada kemoterapi.",
    "Kunyit dicampur madu boleh menyembuhkan kanser payudara dalam 30 hari.",
]
REAL = [
    "Bersenam sekurang-kurangnya 150 minit seminggu mengurangkan risiko penyakit jantung, menurut WHO.",
    "Vaksin COVID-19 yang diluluskan oleh KKM Malaysia adalah selamat dan berkesan.",
    "Antibiotik tidak berkesan untuk jangkitan virus seperti selsema biasa.",
    "Regular handwashing with soap for 20 seconds reduces infection risk significantly.",
    "Diabetes jenis 2 boleh diuruskan melalui diet, senaman, dan ubat yang ditetapkan doktor.",
    "Merokok menyebabkan kanser paru-paru, penyakit jantung, dan strok.",
]

print("=== should be FAKE ===")
for t in FAKE:
    s, l = classifier.predict(t)
    print(f"[{'OK ' if l=='FAKE' else 'XX '}] {l} {s:.0f}%  {t[:60]}")
print("\n=== should be REAL ===")
for t in REAL:
    s, l = classifier.predict(t)
    print(f"[{'OK ' if l=='REAL' else 'XX '}] {l} {s:.0f}%  {t[:60]}")
