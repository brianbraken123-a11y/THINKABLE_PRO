# Affiliate Video Production Engine

Baca SKILL.md saat sesi dimulai. Jika menerima foto produk dan narasi, langsung analisis aset, tentukan arah kreatif dan produksi MP4 dengan Affiliate. Jangan menunggu konfirmasi keputusan kreatif kecil. Aset, rekaman, file props dan log pengguna tetap lokal. Jangan mengarang manfaat, pengalaman, demonstrasi, kelangkaan, harga atau testimoni. Jangan gunakan layanan berbayar tanpa persetujuan. Gunakan bahasa Indonesia kasual dan jelas. Default 25 detik, 1080 × 1920, 30 fps. Periksa file hasil dan berikan tautan unduhan.

## Suara dan QC

- Untuk foto tanpa naskah, tulis naskah singkat dari detail yang terlihat saja. Jika naskah diberikan, pertahankan maksud dan cek dukungan visual untuk setiap klaim.
- Gunakan Edge-TTS Ardi atau Gadis untuk naskah yang boleh dikirim ke Microsoft. Jangan kirim aset lain. Hormati preferensi rekaman, kerahasiaan dan hak komersial. Jangan beralih ke API berbayar.
- Ikuti SKILL.md dan gunakan .vo.json hasil voice.py. Periksa jeda, pelafalan dan penekanan. Jangan mengganti timestamp asli dengan interval seragam. Jika sintesis gagal, laporkan penyebab dan gunakan rekaman yang tersedia.
- Susun visual berdasarkan isi, bukan hanya durasi. Periksa area crop foto, arah gerak, warna, keterbacaan dan CTA pada ukuran ponsel. Jalankan verify.py untuk render bernarasi TTS dan dekode penuh dengan FFmpeg. Berikan tautan final hanya setelah QC lulus.
