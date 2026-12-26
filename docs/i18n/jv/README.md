[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Kabeh-ing-siji Audio Shaping Workbench

Prosesor audio Windows offline: ngundhuh file audio utawa soundtrack video lan mbentuk nganggo slider ⁇ owah-owahan swara, tempo, nada, timbre, ruang, normalasi ketelusan ⁇ banjur ekspor batch. Bundles FFmpeg statis lan Rubber Band R3; ora perlu instalasi Python utawa runtime.

## Fitur

- Pitch ±12 semitone (±24 liwat input), kontrol formant independen kanggo karakter timbre / swara, tempo 0,25 × ⁇ 4× tanpa owah-owahan pitch
- EQ 3 band, filter dhuwur / kurang pass, exciter, jembaré stereo, kompresi vokal, echo, chorus, mbalikke, fade in / out
- EBU R128 normalitas ketentreman (-16 LUFS), limiter (-0,95 dBFS), 13 prasetel dibangun ing plus prasetel khusus
- Baris seri, impor folder, ekstraksi audio saka mp4/mov/mkv/webm/avi, tampilan bentuk gelombang lan pratayang 20 detik
- 20+ format output, bitrate / ambane / sampel tingkat / saluran sing bisa dikonfigurasi, tag metadata, 6 tema aksen; akses jaringan nol

## Wiwit cepet

Download [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 ing README.md) lan klik pindho.
Drop file → pilih prasetel utawa nyetel sliders → klik ▶ Pratinjau (20 s) → set output folder / format → klik Mulai.
Tes mandiri tanpa sirah: `SoundSmith.exe --selftest` (keluar 0 kanthi sukses; tambahake `--report r.json` kanggo laporan JSON).

## Syarat

Windows 10 / 11 64-bit, ~ 250 MB disk gratis; ora Python, FFmpeg,.NET utawa VC ++ instalasi wektu mbukak; ora perlu internet.

## Cathetan

- Yen SmartScreen katon ing peluncuran pisanan, pilih More info → Run anyway. repo ora kalebu 121 MB tools/ffmpeg.exe; release exe bundles iku.
- Konfigurasi ditulis mung ing direktori pangguna lan aplikasi ora nggawe panjaluk jaringan.

## Lisensi & Kredit

Deleng direktori LISENSI lan bagean 12 saka README.md.

---

Kanggo rincian liyane, gambar layar lan dokumentasi lengkap, deleng [README Cina sing Diprasajahi Lengkap](../../../README.md)

