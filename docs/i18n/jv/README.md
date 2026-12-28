[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Workbench Audio Shaping Semuanya

Prosesor audio offline lengkap untuk Windows: masukkan file audio atawa soundtrack video lan bentukake dening slider — perubahan suara, tempo, nada, karakter, ruang, normalisasi kekuatan — lalu ekspor batch. Mengandung FFmpeg statis lan Rubber Band R3; tanpa perlu instalasi Python atawa runtime.

## Fitur

- Nada ±12 semi-ton (±24 melalui input), kontrol independen formant kanggo karakter suara/voice, tempo 0.25×–4× tanpa perubahan nada
- EQ tiga band, filter high/low-pass, exciter, lebar stereo, kompresi vokal, echo, chorus, reverse, fade in/out
- Normalisasi kekuatan EBU R128 (-16 LUFS), limiter (-0.95 dBFS), 13 preset bawaan plus preset kustom
- Antrian batch, impor folder, ekstraksi audio dari mp4/mov/mkv/webm/avi, tampilan gelombang lan pra-tinjau 20 detik
- 20+ format keluaran, bitrate/depth/sample rate/channels bisa dikonfigurasi, tag metadata, 6 tema akentuasi; tanpa akses jaringan

## Wiwit cepet

Unduh [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 di README.md) lan klik dua kali.
Taruh file → pilih preset atawa sesuaikan slider → klik ▶ Preview (20 detik) → tentukan folder/format keluaran → klik Start.
Uji mandiri: `SoundSmith.exe --selftest` (keluar 0 kalau berhasil; tambahkan `--report r.json` kanggo laporan JSON).

## Syarat

Windows 10 / 11 64-bit, ~250 MB ruang disk gratis; tanpa perlu instalasi Python, FFmpeg,.NET, atawa runtime VC++; tanpa internet diperlukan.

## Cathetan

- Jika SmartScreen muncul saat pertama kali dijalankan, pilih "More info" → "Run anyway". Repo ini menghilangkan tools/ffmpeg.exe sebesar 121 MB; eksekusi versi rilis mencantumkannya.
- Konfigurasi ditulis hanya di bawah direktori pengguna dan aplikasi tidak melakukan permintaan jaringan.

## Lisensi & Kredit

Lihat direktori LICENSES dan bagian 12 dari README.md.

---

Kanggo rincian liyane, gambar layar lan dokumentasi lengkap, deleng [README Cina sing Diprasajahi Lengkap](../../../README.md)

