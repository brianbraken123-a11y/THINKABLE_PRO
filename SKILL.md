---
name: video-engine
description: Produksi video vertikal di workspace ini menggunakan Remotion, Chromium dan FFmpeg, dari brief sampai MP4 terverifikasi.
---

# Prosedur produksi
## Produksi hemat sumber daya

Gunakan Female Sales Voice (Gadis) sebagai default dan satu-satunya pengganti otomatis. Ardi hanya atas pilihan manual. Jika Gadis gagal, tampilkan kesalahan atau gunakan rekaman berizin yang disediakan. Jalankan sintesis, analisis waktu, render, dan verifikasi secara berurutan. Jangan memasang atau menjalankan model kloning besar di mesin 2 vCPU tanpa GPU ini.

- Untuk kontrol paling akurat, tulis lima baris berurutan berisi pembuka, masalah, pengenalan produk, manfaat yang didukung aset, dan ajakan. Tanpa baris eksplisit, direction.py membagi teks berdasarkan kalimat. Preset emosi mengatur kecepatan, nada, volume dan jeda. Ini bukan model emosi. Penekanan visual memakai pengukuran suara dan timestamp per kata.
- Pilihan Ray Voice Clone belum melakukan inferensi. Panel memberitahukan penggantian ke Gadis. Sampel MP3, M4A, atau WAV berdurasi 5–30 detik dinormalisasi formatnya ke .private/RAY_VOICE.wav pada mesin ini. Direktori berizin 0700 dan berkas 0600. Jangan menyalin sampel ke public, Git, arsip, atau layanan TTS. Profil tidak ikut saat pindah mesin. Gunakan hanya suara sendiri dengan persetujuan. Custom Voice memutar rekaman narasi pengguna, tanpa meniru suara.
- Pratinjau sintetis memakai hingga 140 karakter. Hanya teks dikirim ke Microsoft. Edge-TTS memerlukan internet. Ketentuan Edge yang ditinjau tidak memberi kepastian izin komersial atas keluaran suara. Gunakan untuk uji teknis. Sebelum iklan berbayar atau publikasi komersial, gunakan narasi dengan hak penggunaan yang jelas dan aset produk asli.
- Ukur dengan python benchmark.py input/metrik.json PERINTAH ARGUMEN. RSS dijumlahkan pada pohon proses setiap 250 ms sehingga halaman bersama bisa terhitung ganda. Angka disk adalah perubahan ruang bebas selama proses. Periksa node tests/voices.cjs, python tests/direction.py, lalu verify.py untuk keluaran bernarasi. Komposisi Troli khusus ilustrasi uji. Jangan menyamakan ilustrasi dengan aset penjual.

## Mode afiliasi bawaan

Jalankan ./setup.sh di checkout branch affiliate-video-engine. Gunakan Chrome Android di URL privat port 3000. Pilih Afiliasi dan isi nama produk, CTA, foto atau video, narasi dan durasi. Default 25 detik, rentang 20–35 detik. Demo lama tetap 15 detik. Browser bisa merekam suara dengan izin mikrofon jika didukung, atau menerima unggahan. Gunakan kalimat singkat dan alami, misalnya “Coba lihat bagian ini” diikuti detail yang benar-benar terlihat. Jangan membuat klaim baru. Musik diturunkan saat narasi aktif.

Gunakan input/job.json berisi brand, cta, photo (contoh products/item.png), clip, cutaway, trim (frame), voice, music, seconds, captions sesuai kebutuhan. Semua path media relatif terhadap public/. Untuk rekaman asli, pakai waktu subtitle per kata hasil anotasi. Sesuaikan panjang B-roll dengan beat narasi. Verifikasi framing, warna dan durasi footage. Untuk video singkat tambahkan foto sebagai penopang dan sesuaikan Sequence sesuai aset. Pastikan CTA terbaca dan cocok dengan kanal. Lakukan QC manual dan teknis seperti di SKILL.md.

    npx remotion render Affiliate output/job.mp4 --props=input/job.json

## Narasi dan penyuntingan berbasis suara

Gunakan panel Afiliasi, pilih Gadis, isi naskah biasa di kolom Naskah / subtitle, lalu tekan Render MP4. Pilihan ini mengirim teks ke Microsoft melalui Edge-TTS. Foto dan rekaman tidak dikirim untuk sintesis. Layanan pihak ketiga memerlukan jaringan dan dapat berubah. Pastikan hak penggunaan suara untuk publikasi komersial. Untuk materi sensitif gunakan rekaman sendiri dengan waktu kata dalam JSON. Jika memilih rekaman tanpa timestamp, teks biasa hanya dibagi rata. Panel tidak melakukan transkripsi.

- Mulai dengan satu detail visual yang bisa dibuktikan. Coba kalimat pendek dan pertanyaan yang benar-benar terkait produk. Gunakan bahasa Indonesia sehari-hari. Hindari klaim pengalaman pribadi buatan, jargon, spesifikasi tebakan dan demonstrasi rekaan. Akhiri dengan CTA yang cocok dengan kanal.
- Target awal 35–48 kata untuk sekitar 25 detik. Putar hasil dan cek pengucapan angka, singkatan dan merek. Gunakan laju sesuai bagian naskah. Sesuaikan kalimat jika melebihi 35 detik. Jangan memotong suara di tengah kata.
- voice.py menerima properti script dan membuat WAV mono 48 kHz, filter high-pass 65 Hz dan normalisasi dengan target −17 LUFS serta puncak −2 dBTP. Gunakan nama job unik agar audio lama tidak tertimpa. Edge-TTS menghasilkan WordBoundary dalam satuan 100 ns. Konversi ke milidetik satu kali, pertahankan jeda dan periksa kelengkapan kata.
- sync.py mengukur energi, estimasi tinggi nada dan panjang kata. Kata disusun per frasa hingga empat kata. Untuk narasi minimal sembilan detik, pergantian adegan mengikuti awal frasa terdekat bila jaraknya cukup. beats dapat disunting manual sesuai isi. Sorotan kata mengikuti waktu audio walaupun video tidak dimulai pada pergantian adegan. Saat menggeser audio, geser semua timestamp dan beats bersama.
- Gunakan reveal pada pembuka, perspektif saat memperlihatkan produk, pemotongan detail yang relevan dan parallax ringan. Periksa crop kiri dan kanan, jangan menutup label. Gunakan satu aksen suara untuk reveal. Ubah arah crop di Affiliate.jsx sesuai lokasi detail produk. B-roll mengikuti beats[2] hingga beats[3]. Jangan gunakan gambar sintetis sebagai bukti manfaat produk nyata.
- verify.py mengukur korelasi suara sumber dan campuran AAC dalam tiga bagian. Offset tidak boleh melebihi satu frame. Ini memeriksa keselarasan audio, bukan akurasi linguistik. Lakukan juga pemeriksaan visual per adegan, dengarkan keseluruhan, cek lisensi musik, aturan afiliasi dan metadata sebelum unggah.

### Uji ulang pada ilustrasi buku fiktif

Setelah setup.sh, jalankan dari direktori proyek dengan terminal lain. Untuk membuat ilustrasi diperlukan Pillow dan font DejaVu Sans Bold. Jalankan uji online hanya bila pengiriman naskah contoh diizinkan. Ardi tersedia hanya lewat pilihan eksplisit.

```sh
.venv/bin/python -m pip install Pillow
.venv/bin/python tests/product.py
job=input/uji-$(date +%s)
cp tests/sample.json "$job.json"
.venv/bin/python voice.py "$job.json" --voice id-ID-GadisNeural --send-script-to-microsoft
.venv/bin/python tests/check.py "$job.vo.json"
npx remotion render Affiliate "output/${job#input/}.mp4" --props="$job.vo.json"
.venv/bin/python verify.py "$job.vo.json" "output/${job#input/}.mp4"
```




Bekerja di /workspace/video-engine. Pertahankan aset asli dan perubahan pengguna. Jangan menggunakan layanan berbayar tanpa persetujuan. Baca skills/skills/remotion-best-practices/SKILL.md dan panduan remotion-create, remotion-markup, remotion-render, remotion-captions serta remotion-multimedia yang sesuai. Salinan terpasang di .agents/skills. Cek lisensi Remotion sesuai ukuran tim dan tujuan penggunaan sebelum produksi komersial.

1. Inventarisasi brief, foto, rekaman, musik berlisensi, transkrip dan hak penggunaan. Gunakan ffprobe untuk memeriksa setiap stream, durasi, rotasi, dimensi, warna dan audio. Tinjau frame pada awal, tengah, akhir dan setiap pergantian adegan. Dengarkan narasi dan catat penekanan, jeda dan masalah suara. Simpan spesifikasi dan JSON di input/. Simpan media web di public/footage, products, audio atau fonts.
2. Tentukan sasaran, audiens, janji utama dan CTA. Putuskan detail kreatif kecil sendiri. Buat arahan visual, storyboard dan timeline frame sesuai struktur cerita. Mulai dengan satu fokus kuat. Untuk demo, targetnya calon klien studio digital. Objek berulang menghubungkan ide, bentuk, situs interaktif, pengalaman dan kontak.
3. Pilih ProductionDemo untuk identitas atau Spot untuk media. Untuk cerita lain buat komposisi baru di src/compositions lalu daftarkan di src/index.tsx. Sesuaikan durationInFrames, urutan, cue audio dan CTA bersama. Default afiliasi 25 detik (20–35 detik), 1080 × 1920, 30 fps. Semua gerakan berdasarkan frame. Pakai pop untuk spring, ease untuk kamera dan Iris untuk reveal. Orbit memproyeksikan koordinat tiga dimensi ke kanvas. Web memakai perspektif dan parallax. Jaga keterbacaan teks, area aman platform, kontras, ritme dan kontinuitas. Hindari slideshow, suara robot dan efek tanpa fungsi.
4. Potong talking head sesuai napas. Gunakan B-roll untuk memperjelas narasi. Cek warna kulit setelah grading. Untuk segmentasi opsional cek ketersediaan model dan panduan remotion-markup/video-matting.md sebelum menjanjikannya. Untuk produk pilih PNG transparan. Data subtitle berupa array Caption dengan text, startMs, endMs, timestampMs dan confidence. Pakai waktu aktual dari transkrip atau anotasi manual. Jangan anggap pembagian waktu otomatis akurat. Sinkronkan SFX, turunkan musik di bawah suara, cek peak dan akhir audio.
5. Gunakan perintah di bawah. Pakai nama keluaran unik untuk pekerjaan pengguna. Jangan timpa demo untuk proyek baru. Jika Chromium tidak dapat membuka port dalam sandbox, gunakan izin runtime untuk render. Jangan mengganti versi paket Remotion secara terpisah.
6. Verifikasi semua stream dan decode penuh. Tinjau secara visual tiap adegan termasuk batas potongan dan CTA. Perbaiki temuan dan render ulang. Target ukuran di bawah 100 MB. Bila perlu naikkan CRF perlahan lalu bandingkan detail. Kirim tautan MP4 dan hasil QC, jelaskan batasan dan masa aktif akses Cloud.

## Perintah

```sh
cd /workspace/video-engine
node -v && npm -v && chromium --version && ffmpeg -version && df -h .
# Hanya untuk pemulihan dependensi
## Mode afiliasi bawaan

Jalankan ./setup.sh di checkout branch affiliate-video-engine. Gunakan Chrome Android di URL privat port 3000. Pilih Afiliasi dan isi nama produk, CTA, foto atau video, narasi dan durasi. Default 25 detik, rentang 20–35 detik. Demo lama tetap 15 detik. Browser bisa merekam suara dengan izin mikrofon jika didukung, atau menerima unggahan. Gunakan kalimat singkat dan alami, misalnya “Coba lihat bagian ini” diikuti detail yang benar-benar terlihat. Jangan membuat klaim baru. Musik diturunkan saat narasi aktif.

Gunakan input/job.json berisi brand, cta, photo (contoh products/item.png), clip, cutaway, trim (frame), voice, music, seconds, captions sesuai kebutuhan. Semua path media relatif terhadap public/. Untuk rekaman asli, pakai waktu subtitle per kata hasil anotasi. Sesuaikan panjang B-roll dengan beat narasi. Verifikasi framing, warna dan durasi footage. Untuk video singkat tambahkan foto sebagai penopang dan sesuaikan Sequence sesuai aset. Pastikan CTA terbaca dan cocok dengan kanal. Lakukan QC manual dan teknis seperti di SKILL.md.

    npx remotion render Affiliate output/job.mp4 --props=input/job.json

Sintesis suara Indonesia opsional melalui edge-tts memerlukan internet. Minta persetujuan pengiriman teks ke Microsoft dan periksa hak penggunaan komersial lebih dulu. Hanya isi script dengan narasi yang disetujui. Proses ini terpisah dari panel dan bergantung pada ketersediaan layanan. Dengarkan hasilnya sebelum digunakan. Jika tidak natural, prioritaskan rekaman manusia.

    python -m venv .venv
    .venv/bin/pip install -r requirements-voice.txt
    .venv/bin/python voice.py input/job.json --send-script-to-microsoft
    npx remotion render Affiliate output/job.mp4 --props=input/job.vo.json

npm ci
# Pembaruan skill opsional
## Mode afiliasi bawaan

Jalankan ./setup.sh di checkout branch affiliate-video-engine. Gunakan Chrome Android di URL privat port 3000. Pilih Afiliasi dan isi nama produk, CTA, foto atau video, narasi dan durasi. Default 25 detik, rentang 20–35 detik. Demo lama tetap 15 detik. Browser bisa merekam suara dengan izin mikrofon jika didukung, atau menerima unggahan. Gunakan kalimat singkat dan alami, misalnya “Coba lihat bagian ini” diikuti detail yang benar-benar terlihat. Jangan membuat klaim baru. Musik diturunkan saat narasi aktif.

Gunakan input/job.json berisi brand, cta, photo (contoh products/item.png), clip, cutaway, trim (frame), voice, music, seconds, captions sesuai kebutuhan. Semua path media relatif terhadap public/. Untuk rekaman asli, pakai waktu subtitle per kata hasil anotasi. Sesuaikan panjang B-roll dengan beat narasi. Verifikasi framing, warna dan durasi footage. Untuk video singkat tambahkan foto sebagai penopang dan sesuaikan Sequence sesuai aset. Pastikan CTA terbaca dan cocok dengan kanal. Lakukan QC manual dan teknis seperti di SKILL.md.

    npx remotion render Affiliate output/job.mp4 --props=input/job.json

Sintesis suara Indonesia opsional melalui edge-tts memerlukan internet. Minta persetujuan pengiriman teks ke Microsoft dan periksa hak penggunaan komersial lebih dulu. Hanya isi script dengan narasi yang disetujui. Proses ini terpisah dari panel dan bergantung pada ketersediaan layanan. Dengarkan hasilnya sebelum digunakan. Jika tidak natural, prioritaskan rekaman manusia.

    python -m venv .venv
    .venv/bin/pip install -r requirements-voice.txt
    .venv/bin/python voice.py input/job.json --send-script-to-microsoft
    npx remotion render Affiliate output/job.mp4 --props=input/job.vo.json

npx skills add remotion-dev/skills -a codex -y
# Panel privat selama mesin hidup
## Mode afiliasi bawaan

Jalankan ./setup.sh di checkout branch affiliate-video-engine. Gunakan Chrome Android di URL privat port 3000. Pilih Afiliasi dan isi nama produk, CTA, foto atau video, narasi dan durasi. Default 25 detik, rentang 20–35 detik. Demo lama tetap 15 detik. Browser bisa merekam suara dengan izin mikrofon jika didukung, atau menerima unggahan. Gunakan kalimat singkat dan alami, misalnya “Coba lihat bagian ini” diikuti detail yang benar-benar terlihat. Jangan membuat klaim baru. Musik diturunkan saat narasi aktif.

Gunakan input/job.json berisi brand, cta, photo (contoh products/item.png), clip, cutaway, trim (frame), voice, music, seconds, captions sesuai kebutuhan. Semua path media relatif terhadap public/. Untuk rekaman asli, pakai waktu subtitle per kata hasil anotasi. Sesuaikan panjang B-roll dengan beat narasi. Verifikasi framing, warna dan durasi footage. Untuk video singkat tambahkan foto sebagai penopang dan sesuaikan Sequence sesuai aset. Pastikan CTA terbaca dan cocok dengan kanal. Lakukan QC manual dan teknis seperti di SKILL.md.

    npx remotion render Affiliate output/job.mp4 --props=input/job.json

Sintesis suara Indonesia opsional melalui edge-tts memerlukan internet. Minta persetujuan pengiriman teks ke Microsoft dan periksa hak penggunaan komersial lebih dulu. Hanya isi script dengan narasi yang disetujui. Proses ini terpisah dari panel dan bergantung pada ketersediaan layanan. Dengarkan hasilnya sebelum digunakan. Jika tidak natural, prioritaskan rekaman manusia.

    python -m venv .venv
    .venv/bin/pip install -r requirements-voice.txt
    .venv/bin/python voice.py input/job.json --send-script-to-microsoft
    npx remotion render Affiliate output/job.mp4 --props=input/job.vo.json

npm start
# Di terminal lain
## Mode afiliasi bawaan

Jalankan ./setup.sh di checkout branch affiliate-video-engine. Gunakan Chrome Android di URL privat port 3000. Pilih Afiliasi dan isi nama produk, CTA, foto atau video, narasi dan durasi. Default 25 detik, rentang 20–35 detik. Demo lama tetap 15 detik. Browser bisa merekam suara dengan izin mikrofon jika didukung, atau menerima unggahan. Gunakan kalimat singkat dan alami, misalnya “Coba lihat bagian ini” diikuti detail yang benar-benar terlihat. Jangan membuat klaim baru. Musik diturunkan saat narasi aktif.

Gunakan input/job.json berisi brand, cta, photo (contoh products/item.png), clip, cutaway, trim (frame), voice, music, seconds, captions sesuai kebutuhan. Semua path media relatif terhadap public/. Untuk rekaman asli, pakai waktu subtitle per kata hasil anotasi. Sesuaikan panjang B-roll dengan beat narasi. Verifikasi framing, warna dan durasi footage. Untuk video singkat tambahkan foto sebagai penopang dan sesuaikan Sequence sesuai aset. Pastikan CTA terbaca dan cocok dengan kanal. Lakukan QC manual dan teknis seperti di SKILL.md.

    npx remotion render Affiliate output/job.mp4 --props=input/job.json

Sintesis suara Indonesia opsional melalui edge-tts memerlukan internet. Minta persetujuan pengiriman teks ke Microsoft dan periksa hak penggunaan komersial lebih dulu. Hanya isi script dengan narasi yang disetujui. Proses ini terpisah dari panel dan bergantung pada ketersediaan layanan. Dengarkan hasilnya sebelum digunakan. Jika tidak natural, prioritaskan rekaman manusia.

    python -m venv .venv
    .venv/bin/pip install -r requirements-voice.txt
    .venv/bin/python voice.py input/job.json --send-script-to-microsoft
    npx remotion render Affiliate output/job.mp4 --props=input/job.vo.json

npx remotion compositions
npx remotion render ProductionDemo output/raw.mp4
# Khusus demo, pasangkan audio asli 48 kHz dan aktifkan faststart
## Mode afiliasi bawaan

Jalankan ./setup.sh di checkout branch affiliate-video-engine. Gunakan Chrome Android di URL privat port 3000. Pilih Afiliasi dan isi nama produk, CTA, foto atau video, narasi dan durasi. Default 25 detik, rentang 20–35 detik. Demo lama tetap 15 detik. Browser bisa merekam suara dengan izin mikrofon jika didukung, atau menerima unggahan. Gunakan kalimat singkat dan alami, misalnya “Coba lihat bagian ini” diikuti detail yang benar-benar terlihat. Jangan membuat klaim baru. Musik diturunkan saat narasi aktif.

Gunakan input/job.json berisi brand, cta, photo (contoh products/item.png), clip, cutaway, trim (frame), voice, music, seconds, captions sesuai kebutuhan. Semua path media relatif terhadap public/. Untuk rekaman asli, pakai waktu subtitle per kata hasil anotasi. Sesuaikan panjang B-roll dengan beat narasi. Verifikasi framing, warna dan durasi footage. Untuk video singkat tambahkan foto sebagai penopang dan sesuaikan Sequence sesuai aset. Pastikan CTA terbaca dan cocok dengan kanal. Lakukan QC manual dan teknis seperti di SKILL.md.

    npx remotion render Affiliate output/job.mp4 --props=input/job.json

Sintesis suara Indonesia opsional melalui edge-tts memerlukan internet. Minta persetujuan pengiriman teks ke Microsoft dan periksa hak penggunaan komersial lebih dulu. Hanya isi script dengan narasi yang disetujui. Proses ini terpisah dari panel dan bergantung pada ketersediaan layanan. Dengarkan hasilnya sebelum digunakan. Jika tidak natural, prioritaskan rekaman manusia.

    python -m venv .venv
    .venv/bin/pip install -r requirements-voice.txt
    .venv/bin/python voice.py input/job.json --send-script-to-microsoft
    npx remotion render Affiliate output/job.mp4 --props=input/job.vo.json

sh finalize.sh
# Contoh render pengguna dari props lokal
## Mode afiliasi bawaan

Jalankan ./setup.sh di checkout branch affiliate-video-engine. Gunakan Chrome Android di URL privat port 3000. Pilih Afiliasi dan isi nama produk, CTA, foto atau video, narasi dan durasi. Default 25 detik, rentang 20–35 detik. Demo lama tetap 15 detik. Browser bisa merekam suara dengan izin mikrofon jika didukung, atau menerima unggahan. Gunakan kalimat singkat dan alami, misalnya “Coba lihat bagian ini” diikuti detail yang benar-benar terlihat. Jangan membuat klaim baru. Musik diturunkan saat narasi aktif.

Gunakan input/job.json berisi brand, cta, photo (contoh products/item.png), clip, cutaway, trim (frame), voice, music, seconds, captions sesuai kebutuhan. Semua path media relatif terhadap public/. Untuk rekaman asli, pakai waktu subtitle per kata hasil anotasi. Sesuaikan panjang B-roll dengan beat narasi. Verifikasi framing, warna dan durasi footage. Untuk video singkat tambahkan foto sebagai penopang dan sesuaikan Sequence sesuai aset. Pastikan CTA terbaca dan cocok dengan kanal. Lakukan QC manual dan teknis seperti di SKILL.md.

    npx remotion render Affiliate output/job.mp4 --props=input/job.json

Sintesis suara Indonesia opsional melalui edge-tts memerlukan internet. Minta persetujuan pengiriman teks ke Microsoft dan periksa hak penggunaan komersial lebih dulu. Hanya isi script dengan narasi yang disetujui. Proses ini terpisah dari panel dan bergantung pada ketersediaan layanan. Dengarkan hasilnya sebelum digunakan. Jika tidak natural, prioritaskan rekaman manusia.

    python -m venv .venv
    .venv/bin/pip install -r requirements-voice.txt
    .venv/bin/python voice.py input/job.json --send-script-to-microsoft
    npx remotion render Affiliate output/job.mp4 --props=input/job.vo.json

npx remotion render Spot output/spot.mp4 --props=input/example.json
ffprobe -v error -show_streams -show_format output/spot.mp4
ffmpeg -v error -xerror -i output/spot.mp4 -f null -
ffmpeg -i output/spot.mp4 -af volumedetect -vn -f null -
ffmpeg -i output/spot.mp4 -vf "fps=1,scale=216:384,tile=5x3" -frames:v 1 output/check.jpg
```

## Sumber resmi

- https://github.com/remotion-dev/remotion
- https://github.com/remotion-dev/skills
- https://www.remotion.dev/docs/
- https://www.remotion.dev/docs/agents
- https://ffmpeg.org/
