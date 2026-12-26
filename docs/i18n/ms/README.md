[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Meja Kerja Pembentukan Audio Serbaguna

Pemproses audio luar talian sepenuhnya untuk Windows: jatuhkan mana-mana fail audio atau runut bunyi video dan bentuk dengan pelaras — pertukaran suara, tempo, pic, timbre, ruang, normalisasi kekuatan — kemudian eksport secara kelompok. Menggabungkan FFmpeg dan Rubber Band R3 statik; tiada Python atau pemasangan runtime diperlukan.

## Ciri Utama

- Pic ±12 semiton (±24 melalui input), kawalan forman berasingan untuk timbre/watak suara, tempo 0,25×–4× tanpa menukar pic
- EQ 3 jalur, penapis lulus tinggi/rendah, exciter, lebar stereo, mampatan vokal, gema, chorus, terbalik, fade in/out
- Normalisasi kekuatan EBU R128 (-16 LUFS), limiter (-0,95 dBFS), 13 pratetap terbina plus pratetap tersuai
- Baris gilir kelompok, import folder, ekstrak audio daripada mp4/mov/mkv/webm/avi, paparan bentuk gelombang dan pratonton 20 s
- 20+ format output, bitrate/kedalaman/kadar sampel/saluran boleh laras, tag metadata, 6 tema; sifar akses rangkaian

## Mula Pantas

Muat turun [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 dalam README.md) dan klik dua kali.
Jatuhkan fail → pilih pratetap atau laras pelaras → klik ▶ Preview (20 s) → tetapkan folder/format output → klik Start.
Ujian kendiri tanpa antara muka: `SoundSmith.exe --selftest` (kod keluar 0 jika berjaya; tambah `--report r.json` untuk laporan JSON).

## Keperluan Sistem

Windows 10 / 11 64-bit, ~250 MB ruang cakera; tiada Python, FFmpeg, .NET atau VC++ runtime; tiada internet.

## Nota

- Jika SmartScreen muncul pada pelancaran pertama, pilih Maklumat lanjut → Jalankan bagaimanapun. Repo tidak menyertakan tools/ffmpeg.exe 121 MB; exe keluaran menyertakannya.
- Konfigurasi hanya ditulis di bawah folder pengguna dan aplikasi tidak membuat permintaan rangkaian.

## Lesen & Penghargaan

Lihat folder LICENSES dan bahagian 12 README.md.

---

Untuk butiran lengkap, tangkapan skrin dan nota teknikal, lihat [Dokumentasi penuh bahasa Cina](../../../README.md)

