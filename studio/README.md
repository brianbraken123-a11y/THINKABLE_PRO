# Autonomous AI Video Editor

Nama internal tetap talking-head-studio. Trigger **Skill Talking Head**. Saat setup Cloud, gunakan checkout THINKABLE_PRO cabang affiliate-video-engine dan perintah  bash studio/cloud-setup.sh  dengan HOME pengguna Codex. Perintah ini mendaftarkan skill, memasang dependensi lokal, memeriksa checksum model dan menjalankan dua uji regresi. Mesin terpisah memerlukan checkout serta setup yang sama. Tidak ada layanan latar yang memantau unggahan.

## Alur dari unggahan hingga publikasi draf

    PY=.studio-env/bin/python
    "$PY" studio/inspect_source.py "$VIDEO"
    "$PY" studio/editor.py scan "$VIDEO"
    JOB=input/edit-ID
    # Agen membaca dan menyunting review.json sesuai SKILL.md
    "$PY" studio/editor.py conform "$JOB"
    # Agen memeriksa words.json dan menyunting social.json
    "$PY" studio/editor.py preview "$JOB" --background blur
    "$PY" studio/editor.py final "$JOB" --background blur --preview-ok output/talk-ID-preview.json

Scan menghasilkan transkrip mentah Faster Whisper, waktu per kata dalam detik dan kandidat filler, ralat, jeda, pengulangan. Analisis semantik dilakukan oleh agen saat mengikuti skill. Menjalankan skrip Python saja tidak melakukan penilaian makna. Gunakan transkrip bahasa Indonesia. Perbaiki kesalahan pengenalan hanya berdasarkan rekaman. Simpan alasan dan sumber setiap perubahan dalam editorial_notes. Posisi keep mengacu ke words setelah koreksi. Contoh struktur parsial review.json untuk 30 kata sumber, dengan kalimat mandiri 10 hingga 15 sebagai pembuka dan filler tunggal di 9 dihapus.

    {
      "keep": [[10,15],[0,8],[16,29]],
      "editorial_notes": ["Hook mandiri 10–15, hapus filler 9, konteks asli dipertahankan."],
      "assets": [{"file":"input/proyek/pena.png","keywords":["pena","pulpen"]}],
      "music": true,
      "zoom": true
    }

Jangan menyalin contoh ke pekerjaan lain. Pertahankan field words dan flags dalam berkas. keep kosong mempertahankan semua kata. Hanya bagian diam yang lolos ambang level audio dipangkas otomatis. Video dan audio menggunakan batas potongan frame yang sama, dengan fade audio empat milidetik. design.json menyimpan rentang sumber dan frame sisipan. Kode tidak mengubah isi suara atau menggerakkan bibir secara sintetis. Tanpa pasangan model lokal kloning dan lip-sync yang terverifikasi, gunakan take asli atau pertahankan kata sumber. Jangan mengklaim telah menjalankan voice cloning.

Sisipan JPG, PNG, WebP, MOV atau MP4 dicocokkan dengan kata hasil tinjauan agen. Tidak ada pengambilan media internet. Musik instrumental dan efek transisi disintesis lokal. Musik dikecilkan saat ada ucapan. Opsi music=false mematikan keduanya. Periksa social.json setelah conform, poles untuk setiap platform tanpa klaim tambahan. Render ulang preview sesudah perubahan. Jangan menyimpan pekerjaan pengguna atau draf platform ke Git.

## Mesin Talking Head Studio

Trigger **Skill Talking Head** bersama video bersuara. Default blur. Tambahkan “studio podcast” untuk latar studio virtual. Gunakan checkout THINKABLE_PRO cabang affiliate-video-engine dan jalankan dari root. Setup standar mendaftarkan kedua skill pada HOME pengguna Codex. Untuk mesin baru, checkout dan jalankan ./setup.sh --install-only sebelum sesi dimulai. Runtime perlu Python 3.12, Node, npm, Chromium, FFmpeg, ffprobe, curl dan ruang kerja lokal.

## Urutan produksi

    bash studio/setup.sh
    .studio-env/bin/python studio/inspect_source.py "$VIDEO"
    .studio-env/bin/python studio/process.py "$VIDEO" --background studio
    .studio-env/bin/python studio/process.py "$VIDEO" --background studio --preview-ok output/talk-ID-preview.json

Gunakan opsi yang sama pada dua tahap. Hilangkan --background studio untuk blur. Tambahkan --uniform jika pemeriksaan lembar kontak menunjukkan seragam. Warna hijau menunjukkan estimasi SegFormer atas pakaian, bukan klasifikasi profesi. Jika tersedia GPU CUDA BF16 dengan minimal 16000 MiB bebas menurut kebijakan lokal ini dan ruang disk cukup, jalankan bash studio/gpu.sh sebelum --uniform. Unduhan bobot sangat besar. Jangan menyewa GPU atau memakai layanan berbayar. Wan lokal menggunakan jendela 81 frame, konteks lima frame, dan hasil generatif dibatasi ke interior mask. Batas kerah, lengan, pola dan tangan yang menutupi baju tetap berisiko. Jalur GPU eksperimental. Bila gagal, fallback menyimpan pakaian asli dan blur.

Pratinjau maksimal empat detik. Lihat video dan beberapa frame sebelum mengizinkan render penuh. Laporan JSON berisi words (detik start/end dan text), status inpainted, fallback, dan jumlah frame. Koreksi dengan --words FILE berisi array lengkap kata bertimestamp untuk durasi yang dirender. Jangan menggunakan transkrip empat detik untuk video lebih panjang. Bahasa ASR Indonesia. Periksa nama dan istilah secara manual. Untuk judul pendek gunakan --title. Remotion merender animasi teks dan indikator progres. RVM memakai state berulang, warna latar digradasi, subjek tetap memakai piksel sumber di bagian matte opak. Latar studio disusun secara prosedural dengan panel kayu dan lampu hangat. Format lebar dipertahankan dengan padding lembut. FFmpeg menyelaraskan awal stream dan mempertahankan durasi pada 30 fps, menyaring suara sumber dan memeriksa decode MP4. Tidak ada sintesis ucapan. Durasi yang sama tidak membuktikan sinkronisasi bibir secara visual.

Uji dengan .studio-env/bin/python studio/test_guards.py. Input, JSON pekerjaan, output, bobot dan virtual environment diabaikan Git. Simpan media privat di input/ dan output/. Model diunduh lokal, tidak ada API inferensi jarak jauh. Periksa lisensi sebelum penggunaan komersial atau distribusi, terutama RVM (GPL-3.0), Remotion, Wan dan bobot model lain.

- https://github.com/PeterL1n/RobustVideoMatting
- https://huggingface.co/Xenova/segformer_b2_clothes
- https://huggingface.co/Systran/faster-whisper-tiny
- https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
- https://www.remotion.dev/docs/license

Filter audio afftdn pada jalur 48 kHz dikompensasi 1200 sampel. Laporan audio_lag_ms_and_similarity berisi pasangan jeda dalam milidetik dan kemiripan korelasi pada maksimal tiga posisi. Kemiripan di bawah 0,55 atau hasil kosong memerlukan pemeriksaan manual. Jalankan .studio-env/bin/python studio/check_audio.py SUMBER HASIL untuk pengukuran ulang. Tinjau video dengan gerakan bibir nyata secara visual sebelum menyimpulkan sinkronisasi.
