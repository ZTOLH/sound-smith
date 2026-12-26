[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Sadaya-dina-hiji Audio Shaping workbench

A pinuh offline Windows audio processor: drop dina sagala file audio atawa soundtrack video jeung bentukna kalawan sliders ⁇ robah sora, tempo, pitch, timbre, spasi, normalization loudness ⁇ lajeng batch-ekspor. Bundles statis FFmpeg na Rubber Band R3; euweuh Python atanapi runtime instalasi diperlukeun.

## Fitur-fitur

- Pitch ±12 semitones (±24 via input), kontrol formant bebas pikeun timbre / sora karakter, tempo 0,25 × ⁇ 4× tanpa parobahan pitch
- EQ 3-band, filter high/low-pass, exciter, lebar stereo, kompresi vokal, éko, chorus, balik, fade in/out
- EBU R128 normalitas sora (-16 LUFS), limiter (-0,95 dBFS), 13 presets diwangun-di tambah presets custom
- antrian batch, impor folder, ékstraksi audio ti mp4/mov/mkv/webm/avi, tampilan bentuk gelombang jeung preview 20 s
- 20+ format output, bitrate / jero / sampel laju / saluran bisa dikonfigurasi, metadata tags, 6 tema aksen; nol aksés jaringan

## Mimiti Gancang

Unduh [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 di README.md) jeung klik ganda.
Drop file → pilih preset atawa atur sliders → klik ▶ Pratinjau (20 s) → set output folder / format → klik Start.
Tés diri tanpa sirah: `SoundSmith.exe --selftest` (kaluar 0 dina kasuksésan; tambahkeun `--report r.json` pikeun laporan JSON).

## Syarat

Windows 10 / 11 64-bit, ~ 250 MB disk bébas; euweuh Python, FFmpeg,.NET atawa VC ++ runtime instalasi; teu internet diperlukeun.

## Catetan

- Lamun SmartScreen mucunghul dina peluncuran kahiji, pilih More info → Run anyway. repo ngahapus 121 MB tools/ffmpeg.exe; release exe bundles eta.
- Konfigurasi ditulis ngan dina diréktori pamaké jeung aplikasi teu nyieun pamundut jaringan.

## Lisénsi & Kredit

Tingali di buku LISENSI jeung bagian 12 README.md.

---

Pikeun leuwih jéntré, screenshots jeung dokuméntasi lengkep, tingali [Bacaan Basa Cina Nu Dibasajankeun](../../../README.md)

