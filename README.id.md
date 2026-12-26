[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · **Bahasa Indonesia** · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — Meja Kerja Pembentukan Audio Serbaguna

Pemroses audio Windows sepenuhnya luring: masukkan berkas audio atau trek suara video apa pun dan bentuk dengan slider — ubah suara, tempo, nada, timbre, ruang, normalisasi loudness — lalu ekspor massal. Disertakan FFmpeg dan Rubber Band R3 statis; tanpa pemasangan Python atau runtime.

## Fitur Utama

- Pitch ±12 semiton (±24 lewat masukan), kendali forman terpisah untuk timbre/karakter suara, tempo 0,25×–4× tanpa mengubah nada
- EQ 3 pita, filter high/low-pass, exciter, lebar stereo, kompresi vokal, gema, chorus, reverse, fade in/out
- Normalisasi loudness EBU R128 (-16 LUFS), limiter (-0,95 dBFS), 13 preset bawaan plus preset kustom
- Antrean massal, impor folder, ekstrak audio dari mp4/mov/mkv/webm/avi, tampilan waveform dan pratinjau 20 s
- 20+ format keluaran, bitrate/kedalaman/sample rate/kanal yang dapat diatur, tag metadata, 6 tema aksen; akses jaringan nol

## Mulai Cepat

Unduh [release/SoundSmith.exe](release/SoundSmith.exe) (58,59 MB; SHA256 di README.md) lalu klik ganda.
Masukkan berkas → pilih preset atau atur slider → klik ▶ Preview (20 s) → atur folder/format keluaran → klik Start.
Uji mandiri tanpa antarmuka: `SoundSmith.exe --selftest` (exit 0 bila berhasil; tambahkan `--report r.json` untuk laporan JSON).

## Persyaratan Sistem

Windows 10 / 11 64-bit, ruang disk ~250 MB; tanpa Python, FFmpeg, .NET, atau VC++ runtime; tidak memerlukan internet.

## Catatan

- Jika SmartScreen muncul saat peluncuran pertama, pilih Other info → Run anyway. Repo tidak menyertakan tools/ffmpeg.exe (121 MB); exe rilis sudah membundelnya.
- Konfigurasi hanya ditulis di direktori pengguna dan aplikasi tidak melakukan permintaan jaringan.

## Lisensi & Kredit

Lihat direktori LICENSES dan bagian 12 README.md.

---

Untuk detail lengkap, tangkapan layar dan catatan teknis, lihat [Dokumentasi lengkap bahasa Mandarin](README.md)

