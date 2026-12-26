[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Alsidig arbejdsbænk til lydformning

En helt offline lydprocessor til Windows: slip enhver lydfil eller videolyd ind og form den med skyderne — stemmeændring, tempo, tonehøjde, klang, rum, lydstyrkenormalisering — og eksporter derefter i batch. Indeholder statisk FFmpeg og Rubber Band R3; kræver ingen Python- eller runtime-installation.

## Hovedfunktioner

- Tonehøjde ±12 halvtoner (±24 via indtastning), uafhængig formantkontrol for klang/stemmekarakter, tempo 0,25×–4× uden tonehøjdeændring
- 3-bånds EQ, høj-/lavpasfiltre, exciter, stereobredde, sangkompression, ekko, chorus, baglæns, fade in/out
- EBU R128-lydstyrkenormalisering (-16 LUFS), limiter (-0,95 dBFS), 13 indbyggede presets plus egne
- Batchkø, mappeimport, lydudtræk fra mp4/mov/mkv/webm/avi, bølgeformvisning og 20 s forhåndslytning
- 20+ outputformater, konfigurerbar bitrate/dybde/samplingfrekvens/kanaler, metadatatags, 6 accenttemaer; nul netværksadgang

## Hurtig start

Download [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 i README.md) og dobbeltklik.
Slip filer ind → vælg et preset eller justér skyderne → klik ▶ Preview (20 s) → angiv outputmappe/format → klik Start.
Hovedløs selvtest: `SoundSmith.exe --selftest` (exit 0 ved succes; tilføj `--report r.json` for JSON-rapport).

## Systemkrav

Windows 10 / 11 64-bit, ~250 MB ledig diskplads; ingen Python, FFmpeg, .NET eller VC++-runtime; ingen internetforbindelse.

## Noter

- Hvis SmartScreen vises ved første start, vælg Mere info → Kør alligevel. Repoet udelader den 121 MB store tools/ffmpeg.exe; release-exen indeholder den.
- Konfiguration skrives kun under brugermappen, og appen foretager ingen netværkskald.

## Licens og kreditering

Se mappen LICENSES og afsnit 12 i README.md.

---

Alle detaljer, skærmbilleder og tekniske noter finder du i [Fuld kinesisk dokumentation](../../../README.md)

