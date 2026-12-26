[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Allt-i-ett arbetsbänk för ljudformning

En helt offline ljudprocessor för Windows: släpp in valfritt ljudfil eller ljudspår från video och forma det med reglage — röstförändring, tempo, tonhöjd, klang, rymd, ljudstyrkenormalisering — och exportera sedan i batch. Innehåller statisk FFmpeg och Rubber Band R3; kräver ingen Python- eller runtime-installation.

## Huvudfunktioner

- Tonhöjd ±12 halvtoner (±24 via inmatning), oberoende formantkontroll för klang/röstkaraktär, tempo 0,25×–4× utan tonhöjdsändring
- 3-bands EQ, hög-/lågpassfilter, exciter, stereobredd, sångkomprimering, eko, chorus, baklänges, fade in/out
- EBU R128-ljudstyrkenormalisering (-16 LUFS), limiter (-0,95 dBFS), 13 inbyggda förinställningar samt egna
- Batchkö, mappimport, ljudutdragning ur mp4/mov/mkv/webm/avi, vågformsvisning och 20 s förhandslyssning
- 20+ utdataformat, konfigurerbar bitrate/djup/samplingfrekvens/kanaler, metadatataggar, 6 accentteman; noll nätverksåtkomst

## Snabbstart

Ladda ned [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 i README.md) och dubbelklicka.
Släpp in filer → välj förinställning eller justera reglage → klicka ▶ Preview (20 s) → ange utdatamapp/format → klicka Start.
Huvudlöst självtest: `SoundSmith.exe --selftest` (avslutningskod 0 vid framgång; lägg till `--report r.json` för JSON-rapport).

## Systemkrav

Windows 10 / 11 64-bitar, ~250 MB ledigt diskutrymme; ingen Python, FFmpeg, .NET eller VC++-runtime; ingen internetanslutning.

## Anteckningar

- Om SmartScreen visas vid första starten väljer du Mer information → Kör ändå. Repot utesluter den 121 MB stora tools/ffmpeg.exe; release-exen innehåller den.
- Konfiguration skrivs endast under användarkatalogen och appen gör inga nätverksanrop.

## Licens och erkännanden

Se katalogen LICENSES och avsnitt 12 i README.md.

---

Alla detaljer, skärmbilder och tekniska anteckningar finns i [Fullständig kinesisk dokumentation](../../../README.md)

