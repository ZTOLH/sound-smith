[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Workbench Audio Saping Semuane

Prosessor audio komplit offline di Windows: masukke anya file audio atawa soundtrack video lan bentukke lewat slider — perubahan suara, tempo, nada, karakter, ruang, normalisasi kebisingan — lalu ekspor batch. Mengandung FFmpeg statik sareng Rubber Band R3; tanpa perlu instalasi Python atanapi runtime.

## Fitur-fitur

- Nada ±12 semi tone (±24 melalui input), kontrol independen formant kanggo karakter nada/voice, tempo 0.25×–4× tanpa perubahan nada
- EQ 3 band, filter high/low-pass, exciter, lebar stereo, kompresi vokal, echo, chorus, reverse, fade in/out
- Normalisasi kebisingan EBU R128 (-16 LUFS), limiter (-0.95 dBFS), 13 preset bawaan plus preset kustom
- Antrian batch, impor folder, ekstraksi audio dari mp4/mov/mkv/webm/avi, tampilan gelombang sareng pra-tinjau 20 detik
- 20+ format keluaran, bitrate/depth/sample rate/channels bisa disesuaikan, tag metadata, 6 tema akentuasi; tanpa akses jaringan

## Mimiti Gancang

Unduh [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 di README.md) lan klik dua kali.
Drop file → pilih preset atanapi sesuaikan slider → klik ▶ Preview (20 s) → tentukan folder keluaran/format → klik Start.
Uji mandiri: `SoundSmith.exe --selftest` (keluar 0 kalau berhasil; tambah `--report r.json` kanggo laporan JSON).

## Syarat

Windows 10 / 11 64-bit, ~250 MB ruang disk gratis; tanpa instalasi Python, FFmpeg,.NET atanapi VC++ runtime; tanpa internet diperlukan.

## Catetan

- Jika SmartScreen muncul pada pertama kali dijalankan, pilih Leuwih info → Jalankan anya. Repo nelewatkeun 121 MB tools/ffmpeg.exe; eksekuusi rilis nangkungkeun ieu.
- Konfigurasi ditulis hanyar di direktori pengguna, sareng aplikasi tida karang kegiatan jaringan.

## Lisénsi & Kredit

Lihat direktori LICENSES éta lan bagian 12 di README.md.

---

Pikeun leuwih jéntré, screenshots jeung dokuméntasi lengkep, tingali [Bacaan Basa Cina Nu Dibasajankeun](../../../README.md)

