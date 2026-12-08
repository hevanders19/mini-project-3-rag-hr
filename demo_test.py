from src.rag_assistant import ask_hr

pertanyaan_uji = [
    "Kalau saya sakit 3 hari, syarat dokumennya apa?",
    "Berapa jatah cuti tahunan karyawan dan kapan bisa diambil?",
    "Apakah perusahaan menanggung biaya cicilan mobil?",
]

for idx, tanya in enumerate(pertanyaan_uji, start=1):
    print(f"=== UJI COBA {idx} ===")
    print("Pertanyaan:", tanya)
    print("Jawaban:\n", ask_hr(tanya))
    print("-" * 50)