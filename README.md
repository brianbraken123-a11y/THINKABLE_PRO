# THINKABLE.PRO Video Engine
## Mode afiliasi bawaan

Jalankan ./setup.sh di checkout branch affiliate-video-engine. Gunakan Chrome Android di URL privat port 3000. Pilih Afiliasi dan isi nama produk, CTA, foto atau video, narasi dan durasi. Default 25 detik, rentang 20–35 detik. Demo lama tetap 15 detik. Browser bisa merekam suara dengan izin mikrofon jika didukung, atau menerima unggahan. Gunakan kalimat singkat dan alami, misalnya “Coba lihat bagian ini” diikuti detail yang benar-benar terlihat. Jangan membuat klaim baru. Musik diturunkan saat narasi aktif.

Gunakan input/job.json berisi brand, cta, photo (contoh products/item.png), clip, cutaway, trim (frame), voice, music, seconds, captions sesuai kebutuhan. Semua path media relatif terhadap public/. Untuk rekaman asli, pakai waktu subtitle per kata hasil anotasi. Gunakan B-roll yang cukup panjang untuk bagian 43–68 persen timeline. Verifikasi framing, warna dan durasi footage. Untuk video singkat tambahkan foto sebagai penopang dan sesuaikan Sequence sesuai aset. Pastikan CTA terbaca dan cocok dengan kanal. Lakukan QC manual dan teknis seperti di SKILL.md.

    npx remotion render Affiliate output/job.mp4 --props=input/job.json

Sintesis suara Indonesia opsional melalui edge-tts memerlukan internet. Minta persetujuan pengiriman teks ke Microsoft dan periksa hak penggunaan komersial lebih dulu. Hanya isi script dengan narasi yang disetujui. Proses ini terpisah dari panel dan bergantung pada ketersediaan layanan. Dengarkan hasilnya sebelum digunakan. Jika tidak natural, prioritaskan rekaman manusia.

    python -m venv .venv
    .venv/bin/pip install -r requirements-voice.txt
    .venv/bin/python voice.py input/job.json --send-script-to-microsoft
    npx remotion render Affiliate output/job.mp4 --props=input/job.vo.json


Buka URL HTTP privat port 3000 dari akun pemilik Cloud di Chrome Android. Ketuk **Unduh MP4** untuk menyimpan demo. Mesin dan proses Node harus aktif. Unduh file sebelum sesi berakhir. Jangan mengekspos layanan ini ke internet publik karena autentikasi disediakan oleh Cloud.

## Panel

- **Demo** mengubah nama merek dan CTA. Kalimat utama dan lima adegan mengikuti ProductionDemo. Gunakan nama singkat agar mudah dibaca.
- **Spot** menerima foto, video utama, potongan B-roll, suara dan musik. Video utama sebaiknya vertikal dan cukup panjang untuk 15 detik setelah titik potong. B-roll disisipkan pada detik 6–10 tanpa suara. Gunakan MP4 H.264/AAC untuk kompatibilitas. Foto ditampilkan dengan perspektif. Narasi membisukan audio video. Musik default dibuat sendiri di score.py dengan Python dan NumPy. WAV siap pakai sudah disertakan.
- Teks biasa dibagi rata menurut durasi narasi atau adegan. Untuk penyorotan per kata yang presisi masukkan array JSON sesuai contoh panel. Tidak ada transkripsi atau segmentasi otomatis di panel.
- Tekan **Render MP4**. Tunggu unggahan selesai. Proses berjalan di server, satu per satu. Kembali ke halaman untuk melihat status. Simpan hasil sebelum memulai pekerjaan berikutnya. Render baru disimpan sebagai output/ID.mp4. Aset disimpan dalam public/, data dan log dalam input/. Tidak ada penghapusan otomatis.
- Untuk produksi kreatif khusus, kirim brief dan aset di percakapan agen. Agen mengerjakan analisis, storyboard dan perubahan kode mengikuti SKILL.md. Panel menjalankan tiga komposisi siap pakai tanpa memanggil model AI atau layanan berbayar.

## Menjalankan ulang

Di direktori video-engine jalankan npm start. Jika dipindah ke mesin lain pasang Node 24, FFmpeg, FFprobe dan Chromium, sesuaikan remotion.config.ts lalu jalankan npm ci. Lihat SKILL.md untuk prosedur render dan QC. Paket Remotion dikunci oleh package-lock.json. Browser sistem digunakan karena unduhan bawaan tidak bisa terhubung.

## Demo

| Detik | Gambar |
| --- | --- |
| 0–3 | TURN IDEAS dan bentuk parametrik |
| 3–6 | INTO dan pergerakan kamera |
| 6–10 | DIGITAL dan mockup situs Orbit fiktif |
| 10–13 | Transformasi garis menjadi lingkaran dan EXPERIENCES |
| 13–15 | THINKABLE.PRO dan START A PROJECT |

Font Space Grotesk dari Fontsource, lisensi ada di node_modules/@fontsource-variable/space-grotesk/LICENSE. Visual dan audio demo dibuat lewat kode. Periksa lisensi Remotion untuk penggunaan organisasi sebelum produksi komersial.
