---
name: talking-head-studio
description: Gunakan "Skill Talking Head" dengan unggahan video untuk mengedit talking head personal branding hingga MP4 vertikal dengan wajah, gerakan, ekspresi dan suara sumber.
---

# Talking Head Studio
Baca studio/README.md di root fisik checkout (tiga tingkat di atas direktori skill). Jalankan dari root. Jika ada video dan trigger, langsung lakukan inspeksi, pratinjau, QC, perbaikan dan render penuh. Jika tidak ada video, minta video. Jangan gunakan API berbayar atau unggah media ke pihak lain.

1. Jalankan bash studio/setup.sh lalu .studio-env/bin/python studio/inspect_source.py VIDEO. Lihat lembar kontak yang dicetak. Identifikasi seragam dari potongan pakaian, emblem, epaulet, label nama dan konteks lintas frame. Model menandai pakaian atas saja. Bila meragukan, pertahankan pakaian. Jangan menebak identitas atau profesi.
2. Pilih --uniform hanya untuk seragam yang jelas, kecuali diminta mempertahankan pakaian. Jika CUDA terdeteksi dan sumber daya cukup, siapkan bobot lokal dengan bash studio/gpu.sh sesuai izin. Jika setup gagal, tetap jalankan --uniform agar fallback blur aktif. Pilih --background studio jika diminta. Jangan buat nama, jabatan atau kutipan. Gunakan --title hanya dengan teks yang diberikan.
3. Jalankan pratinjau dan lihat hasilnya sendiri. Periksa matte, perubahan wajah, rambut, gerakan tangan, seragam, kejelasan suara, bibir dan transkripsi. Jika pakaian tidak stabil atau menutupi tubuh secara salah, ulangi tanpa --uniform dengan --background blur. Jika perlu, koreksi kata bertimestamp dengan --words. Jangan meminta konfirmasi rutin.
4. Jalankan render penuh dengan --preview-ok menunjuk laporan JSON pratinjau yang lulus. Periksa hasil awal, tengah, akhir dan saat tangan melintas. Jika ada artefak baju, ulangi pratinjau dan hasil akhir dengan blur serta pakaian asli. Berikan MP4 dan jelaskan fallback, batasan serta pemeriksaan yang benar-benar dilakukan. Hindari penggantian wajah, ekspresi, gerak bibir, suara, sulih suara, kloning, perubahan kecepatan atau penambahan musik.

Periksa audio_lag_ms_and_similarity. Jika kosong atau kemiripan rendah, periksa audio secara manual dan laporkan jika tidak dapat dipastikan. Uji sampel visual di luar empat detik pertama, terutama saat ada oklusi. Jika matte rusak atau wajah berubah, jangan kirim render cacat sebagai versi final.
