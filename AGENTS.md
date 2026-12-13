# Affiliate Video Production Engine

Jika pengguna menulis "Skill Affiliate" bersama foto produk, langsung jalankan skill affiliate-video-production di .agents/skills/affiliate-video-production/SKILL.md sampai MP4 terverifikasi. Jangan gunakan slideshow FFmpeg.

## Produksi hemat sumber daya

Gunakan Female Sales Voice (Gadis) sebagai default dan satu-satunya pengganti otomatis. Ardi hanya atas pilihan manual. Jika Gadis gagal, tampilkan kesalahan atau gunakan rekaman berizin yang disediakan. Jalankan sintesis, analisis waktu, render, dan verifikasi secara berurutan. Jangan memasang atau menjalankan model kloning besar di mesin 2 vCPU tanpa GPU ini.

- Untuk kontrol paling akurat, tulis lima baris berurutan berisi pembuka, masalah, pengenalan produk, manfaat yang didukung aset, dan ajakan. Tanpa baris eksplisit, direction.py membagi teks berdasarkan kalimat. Preset emosi mengatur kecepatan, nada, volume dan jeda. Ini bukan model emosi. Penekanan visual memakai pengukuran suara dan timestamp per kata.
- Pilihan Ray Voice Clone belum melakukan inferensi. Panel memberitahukan penggantian ke Gadis. Sampel MP3, M4A, atau WAV berdurasi 5–30 detik dinormalisasi formatnya ke .private/RAY_VOICE.wav pada mesin ini. Direktori berizin 0700 dan berkas 0600. Jangan menyalin sampel ke public, Git, arsip, atau layanan TTS. Profil tidak ikut saat pindah mesin. Gunakan hanya suara sendiri dengan persetujuan. Custom Voice memutar rekaman narasi pengguna, tanpa meniru suara.
- Pratinjau sintetis memakai hingga 140 karakter. Hanya teks dikirim ke Microsoft. Edge-TTS memerlukan internet. Ketentuan Edge yang ditinjau tidak memberi kepastian izin komersial atas keluaran suara. Gunakan untuk uji teknis. Sebelum iklan berbayar atau publikasi komersial, gunakan narasi dengan hak penggunaan yang jelas dan aset produk asli.
- Ukur dengan python benchmark.py input/metrik.json PERINTAH ARGUMEN. RSS dijumlahkan pada pohon proses setiap 250 ms sehingga halaman bersama bisa terhitung ganda. Angka disk adalah perubahan ruang bebas selama proses. Periksa node tests/voices.cjs, python tests/direction.py, lalu verify.py untuk keluaran bernarasi. Komposisi Troli khusus ilustrasi uji. Jangan menyamakan ilustrasi dengan aset penjual.


Baca SKILL.md saat sesi dimulai. Jika menerima foto produk dan narasi, langsung analisis aset, tentukan arah kreatif dan produksi MP4 dengan Affiliate. Jangan menunggu konfirmasi keputusan kreatif kecil. Aset, rekaman, file props dan log pengguna tetap lokal. Jangan mengarang manfaat, pengalaman, demonstrasi, kelangkaan, harga atau testimoni. Jangan gunakan layanan berbayar tanpa persetujuan. Gunakan bahasa Indonesia kasual dan jelas. Default 25 detik, 1080 × 1920, 30 fps. Periksa file hasil dan berikan tautan unduhan.

## Suara dan QC

- Untuk foto tanpa naskah, tulis naskah singkat dari detail yang terlihat saja. Jika naskah diberikan, pertahankan maksud dan cek dukungan visual untuk setiap klaim.
- Gunakan Edge-TTS Gadis untuk naskah yang boleh dikirim ke Microsoft. Jangan kirim aset lain. Hormati preferensi rekaman, kerahasiaan dan hak komersial. Jangan beralih ke API berbayar.
- Ikuti SKILL.md dan gunakan .vo.json hasil voice.py. Periksa jeda, pelafalan dan penekanan. Jangan mengganti timestamp asli dengan interval seragam. Jika sintesis gagal, laporkan penyebab dan gunakan rekaman yang tersedia.
- Susun visual berdasarkan isi, bukan hanya durasi. Periksa area crop foto, arah gerak, warna, keterbacaan dan CTA pada ukuran ponsel. Jalankan verify.py untuk render bernarasi TTS dan dekode penuh dengan FFmpeg. Berikan tautan final hanya setelah QC lulus.

## Autonomous AI Video Editor
Jika pengguna menulis "Skill Talking Head" bersama video, jalankan skill talking-head-studio dari .agents/skills/talking-head-studio/SKILL.md di root checkout video-engine sampai MP4 terverifikasi dan copy TikTok, Reels, Shorts selesai. Gunakan pemrosesan lokal tanpa API berbayar.
