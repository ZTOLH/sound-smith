[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Sadaya-di-Hiji Audio ngawangun Workbench

Prosésor audio Windows sacara lengkep offline: lebetkeun file audio atanapi soundtrack pidéo sareng bentukna nganggo geser ⁇ parobahan sora, tempo, pitch, timbre, spasi, normalisasi loudness ⁇ teras batch-export. Bundles FFmpeg statis sareng Rubber Band R3; henteu kedah dipasang Python atanapi runtime.

## Fitur-fitur

- Pitch ±12 semitones (±24 via input), kontrol formant bebas pikeun timbre / karakter sora, tempo 0.25 × ⁇ 4 × tanpa parobahan pitch
- 3-band EQ, luhur-low-pass saringan, exciter, stereo lebar, komprési vokal, echo, paduan suara, sabalikna, ngaleungitkeun di / kaluar
- EBU R128 normalisasi sora (-16 LUFS), limiter (-0.95 dBFS), 13 preset diwangun-di ditambah preset custom
- Antrian angkatan, impor folder, ékstraksi audio ti mp4/mov/mkv/webm/avi, tampilan bentuk gelombang jeung sawangan 20 s
- 20+ format kaluaran, bitrate / jero / laju sampel / saluran anu tiasa dikonfigurasi, tag metadata, 6 téma aksen; aksés jaringan nol

## Mimiti Gancang

Ngundeur [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 di README.md) jeung klik dua kali.
Drop file → pilih hiji preset atawa ngaluyukeun sliders → klik ▶ Preview (20 s) → set output folder/format → klik Start.
Self-test tanpa sirah: `SoundSmith.exe --selftest` (kaluar 0 dina kasuksésan; tambahkeun `--report r.json` pikeun laporan JSON).

## Syarat

Windows 10 / 11 64-bit, ~250 MB disk bébas; euweuh Python, FFmpeg,.NET atawa VC++ runtime instalasi; euweuh internet diperlukeun.

## Catetan

- Lamun SmartScreen nembongan dina mimiti launch, pilih More info → Run anyway. The repo excludes the 121 MB tools/ffmpeg.exe; the release exe bundles it.
- Konfigurasi ditulis ngan dina diréktori pamaké jeung aplikasi teu nyieun requests jaringan.

## Lisénsi & Kredit

Tempo diréktori LICENSES jeung bagian 12 tina README.md.

---

Pikeun leuwih jéntré, screenshots jeung dokuméntasi lengkep, tingali [Bacaan Basa Cina Nu Dibasajankeun](../../../README.md)

