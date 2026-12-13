# Talking Head Studio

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
