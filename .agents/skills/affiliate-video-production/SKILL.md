---
name: affiliate-video-production
description: Gunakan ketika pengguna menulis "Skill Affiliate" dan mengunggah foto produk, termasuk AVIF. Produksi video MP4 vertikal dengan komposisi Affiliate Remotion, motion graphics, dan narasi perempuan Indonesia Gadis.
---

# Skill Affiliate

Temukan root checkout THINKABLE_PRO cabang affiliate-video-engine dengan mengikuti lokasi fisik file ini tiga tingkat ke atas. Baca SKILL.md asli di root dan jalankan perintah dari root. Jika hanya trigger tanpa foto, minta foto. Jika ada foto dan trigger, langsung kerjakan hingga MP4 tanpa menunggu brief tambahan kecuali informasi penting tidak tersedia.

1. Jalankan ./setup.sh --install-only. Periksa foto dan duplikat. Siapkan media di public/products dengan nama unik. Gunakan photo untuk foto utama. Jika ada beberapa foto, isi juga photos dengan lima path relatif public, satu per adegan sesuai narasi. Gunakan foto utama sebagai cadangan. Jangan mengirim foto ke TTS.
2. Buat input/<id>.json unik mengikuti SKILL.md dengan photo, brand, cta, seconds (default 25) dan script lima baris Indonesia berdasarkan bukti visual. Jelaskan bahwa hanya teks narasi dikirim ke Microsoft. Gunakan Gadis untuk uji teknis. Patuhi ketentuan penggunaan suara di SKILL.md.
3. Jalankan .venv/bin/python voice.py input/<id>.json --voice id-ID-GadisNeural --send-script-to-microsoft lalu .venv/bin/python tests/check.py input/<id>.vo.json. Bila gagal, laporkan kendala tanpa mengganti suara atau engine.
4. Jalankan node_modules/.bin/remotion render Affiliate output/<id>.mp4 --props=input/<id>.vo.json lalu .venv/bin/python verify.py input/<id>.vo.json output/<id>.mp4. Periksa durasi, audio, animasi, subtitle dan CTA mengikuti QC asli. Berikan tautan file dan batasan penggunaan. Jangan publikasikan. Jangan mengganti Remotion dengan slideshow FFmpeg.
