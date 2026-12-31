[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Kabeh-ing-siji Audio mbentuk Workbench

Prosesor audio Windows kanthi offline: nyelehake file audio utawa soundtrack video lan bentuk nganggo geser ⁇ pangowahan swara, tempo, pitch, timbre, ruang, normalisasi volume ⁇ banjur ekspor batch. Bundel FFmpeg statis lan Rubber Band R3; ora dibutuhake instalasi Python utawa runtime.

## Fitur

- Pitch ±12 semitone (±24 liwat input), kontrol formant independen kanggo karakter timbre / swara, tempo 0.25 × ⁇ 4 × tanpa owah-owahan pitch
- 3-band EQ, dhuwur / kurang-pass filter, exciter, jembaré stereo, komprèsi vokal, echo, paduan suara, mbalikke, fade in / out
- EBU R128 normalisasi swara (-16 LUFS), limiter (-0.95 dBFS), 13 prasetel internal plus prasetel khusus
- Antrian batch, ngimpor folder, ekstraksi audio saka mp4/mov/mkv/webm/avi, tampilan bentuk gelombang lan pratinjau 20 s
- 20+ format output, bitrate / ambane / tingkat sampel / saluran sing bisa dikonfigurasi, tag metadata, 6 tema aksen; akses jaringan nol

## Wiwit cepet

Download [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 ing README.md) lan klik kaping pindho.
Drop file → pilih prasetel utawa nyetel slider → klik ▶ Preview (20 s) → set output folder / format → klik Start.
Self-test tanpa sirah: `SoundSmith.exe --selftest` (metu 0 ing sukses; nambahake `--report r.json` kanggo laporan JSON).

## Syarat

Windows 10 / 11 64-bit, ~ 250 MB disk gratis; ora ana instalasi runtime Python, FFmpeg,.NET utawa VC ++; ora dibutuhake internet.

## Cathetan

- Yen SmartScreen katon ing wiwitan pisanan, pilih More info → Run anyway. Repo ora kalebu 121 MB tools/ffmpeg.exe; exe rilis ngemot.
- Konfigurasi ditulis mung ing direktori pangguna lan aplikasi ora nggawe panjaluk jaringan.

## Lisensi & Kredit

Deleng direktori LICENSES lan bagean 12 saka README.md.

---

Kanggo rincian liyane, gambar layar lan dokumentasi lengkap, deleng [README Cina sing Diprasajahi Lengkap](../../../README.md)

