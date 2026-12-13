# Regresi suara Indonesia

Gunakan prosedur di SKILL.md untuk membuat ulang media. Buku TITIK fiktif, dibuat dari bentuk geometris di product.py. Teks uji di sample.json hanya menyebut ciri yang tampak di gambar. Suara sintetis dan video hasil pengujian tidak disimpan dalam Git.

| Pengujian | Ardi | Gadis |
| --- | ---: | ---: |
| Laju Edge-TTS | +9% | +7% |
| Durasi WAV | 20,112 detik | 23,976 detik |
| Kata dengan timestamp | 40 | 40 |
| Frame awal adegan | 0, 71, 244, 408, 535 | 0, 79, 305, 475, 639 |
| Durasi video | 22 detik | 25 detik |

Angka ini berasal dari pengujian naskah contoh dengan Edge-TTS 7.4.2. Sintesis ulang bisa memberikan hasil berbeda. tests/check.py ditujukan untuk naskah contoh tanpa singkatan atau angka yang dapat dinormalisasi menjadi beberapa kata. verify.py mengecek format dan kemiripan sinyal untuk render afiliasi yang menyertakan WAV hasil sintesis.

Untuk uji negatif, buat salinan lokal dengan audio ditunda 300 ms. Perintah terakhir seharusnya gagal.

```sh
ffmpeg -i output/uji.mp4 -c:v copy -af 'adelay=300:all=1' -t 22 -c:a aac /tmp/terlambat.mp4
.venv/bin/python verify.py input/uji.vo.json /tmp/terlambat.mp4
```

Periksa adegan pembuka, perubahan fokus saat kata “kuning” dan “spiral”, area judul dan CTA pada ukuran layar Android. Uji teknis tidak menilai selera penonton, keluwesan bahasa, pelafalan, atau hak distribusi.
