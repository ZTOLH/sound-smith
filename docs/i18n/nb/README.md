[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Allsidig arbeidsbenk for lydforming

En helt offline lydprosessor for Windows: slipp inn en hvilken som helst lydfil eller lydspor fra video og form den med skyverne — stemmeendring, tempo, tonehøyde, klang, rom, lydstyrkenormalisering — og eksporter deretter i batch. Inneholder statisk FFmpeg og Rubber Band R3; krever ingen Python- eller runtime-installasjon.

## Hovedfunksjoner

- Tonehøyde ±12 halvtoner (±24 via inntasting), uavhengig formantkontroll for klang/stemmekarakter, tempo 0,25×–4× uten tonehøydeendring
- 3-bånds EQ, høy-/lavpassfiltre, exciter, stereobredde, vokalkompresjon, ekko, chorus, revers, fade in/out
- EBU R128-loudness-normalisering (-16 LUFS), limiter (-0,95 dBFS), 13 innebygde forhåndsinnstillinger samt egne
- Batchkø, mappeimport, lyduttrekk fra mp4/mov/mkv/webm/avi, bølgeformvisning og 20 s forhåndslytting
- 20+ utdataformat, konfigurerbar bitrate/dybde/samplefrekvens/kanaler, metadatatagger, 6 accenttemaer; null nettverkstilgang

## Hurtigstart

Last ned [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 i README.md) og dobbeltklikk.
Slipp inn filer → velg en forhåndsinnstilling eller juster skyverne → klikk ▶ Preview (20 s) → sett utdatamappe/format → klikk Start.
Hodeløs selvtest: `SoundSmith.exe --selftest` (avslutningskode 0 ved suksess; legg til `--report r.json` for JSON-rapport).

## Systemkrav

Windows 10 / 11 64-bit, ~250 MB ledig diskplass; ingen Python, FFmpeg, .NET eller VC++-runtime; ingen internett.

## Merknader

- Hvis SmartScreen vises ved første oppstart, velg Mer informasjon → Kjør likevel. Repoet utelater den 121 MB store tools/ffmpeg.exe; utgivelses-exe inkluderer den.
- Konfigurasjon skrives kun under brukermappen, og appen foretar ingen nettverksforespørsler.

## Lisens og kredittering

Se mappen LICENSES og avsnitt 12 i README.md.

---

Alle detaljer, skjermbilder og tekniske notater finner du i [Fullstendig kinesisk dokumentasjon](../../../README.md)

