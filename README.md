# THINKABLE.PRO Video Engine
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




Buka URL HTTP privat port 3000 dari akun pemilik Cloud di Chrome Android. Ketuk **Unduh MP4** untuk menyimpan demo. Mesin dan proses Node harus aktif. Unduh file sebelum sesi berakhir. Jangan mengekspos layanan ini ke internet publik karena autentikasi disediakan oleh Cloud.

## Panel

- **Demo** mengubah nama merek dan CTA. Kalimat utama dan lima adegan mengikuti ProductionDemo. Gunakan nama singkat agar mudah dibaca.
- **Spot** menerima foto, video utama, potongan B-roll, suara dan musik. Video utama sebaiknya vertikal dan cukup panjang untuk 15 detik setelah titik potong. B-roll disisipkan pada detik 6–10 tanpa suara. Gunakan MP4 H.264/AAC untuk kompatibilitas. Foto ditampilkan dengan perspektif. Narasi membisukan audio video. Musik default dibuat sendiri di score.py dengan Python dan NumPy. WAV siap pakai sudah disertakan.
- Tanpa sintesis, teks biasa dibagi rata menurut durasi narasi atau adegan. Untuk penyorotan per kata yang presisi masukkan array JSON sesuai contoh panel. Tidak ada transkripsi atau segmentasi otomatis di panel.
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

## Skill Affiliate di Codex Cloud

Pilih THINKABLE_PRO cabang `affiliate-video-engine`. Codex mendeteksi `.agents/skills/affiliate-video-production/SKILL.md` saat sesi dimulai di checkout ini. Dokumen produksi asli tetap berada di `SKILL.md` pada root.

Untuk discovery dari direktori lain pada mesin yang sama, gunakan `./install-affiliate.sh` sebagai perintah setup setiap instance dengan HOME pengguna Codex. Pertahankan checkout di tempatnya. Instalasi memerlukan Node.js, npm, Python 3 dengan venv, Chromium di /usr/bin/chromium, ffmpeg, ffprobe, dan jaringan untuk npm, PyPI dan Edge-TTS. Symlink pengguna bergantung pada checkout. Sesi tanpa checkout atau setup tersebut tidak mewarisi skill secara otomatis.

Kirim **Skill Affiliate** bersama foto produk. Komposisi Affiliate menerima `photo` sebagai foto utama dan `photos` opsional berupa lima path relatif public sesuai urutan adegan. Gadis mengirim teks ke Microsoft. Periksa hak suara sebelum publikasi komersial. Jika layanan suara gagal, jangan mengganti engine atau suara.

### Pengujian sesi baru

Setup standar `./setup.sh` dan `./setup.sh --install-only` juga mendaftarkan skill pengguna. Untuk setup Cloud noninteraktif gunakan opsi kedua dari root checkout sebelum percakapan dimulai. Gunakan HOME yang sama dengan proses Codex. Jangan simpan dua checkout berbeda di lokasi skill yang sama.

Setelah instalasi, jalankan `python3 tests/cloud_session.py` dengan Codex CLI, Python 3, Pillow dan font DejaVu Sans Bold tersedia. Uji memulai thread sementara dari luar repositori, memeriksa nama, trigger dan path, lalu merender 30 frame Affiliate dengan foto uji melalui app-server. Uji ini tidak mengirim teks ke Microsoft dan tidak menguji pemilihan skill oleh model atau publikasi konfigurasi Cloud.
