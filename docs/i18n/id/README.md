[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Meja Kerja Pembentukan Audio Serbaguna

Pemroses audio Windows sepenuhnya luring: masukkan berkas audio atau trek suara video apa pun dan bentuk dengan slider — ubah suara, tempo, nada, timbre, ruang, normalisasi loudness — lalu ekspor massal. Disertakan FFmpeg dan Rubber Band R3 statis; tanpa pemasangan Python atau runtime.

## Fitur Utama

- Pitch ±12 semiton (±24 lewat masukan), kendali forman terpisah untuk timbre/karakter suara, tempo 0,25×–4× tanpa mengubah nada
- EQ 3 pita, filter high/low-pass, exciter, lebar stereo, kompresi vokal, gema, chorus, reverse, fade in/out
- Normalisasi loudness EBU R128 (-16 LUFS), limiter (-0,95 dBFS), 13 preset bawaan plus preset kustom
- Antrean massal, impor folder, ekstrak audio dari mp4/mov/mkv/webm/avi, tampilan waveform dan pratinjau 20 s
- 20+ format keluaran, bitrate/kedalaman/sample rate/kanal yang dapat diatur, tag metadata, 6 tema aksen; akses jaringan nol

## Mulai Cepat

Unduh [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 di README.md) lalu klik ganda.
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

Untuk detail lengkap, tangkapan layar dan catatan teknis, lihat [Dokumentasi lengkap bahasa Mandarin](../../../README.md)

