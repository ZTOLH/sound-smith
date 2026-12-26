[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Sve u jednom Audio oblikovanje radno mjesto

U potpunosti offline Windows audio procesor: ubacite bilo koju audio datoteku ili video zvukovnu trak i oblikovati ga s sliderima ⁇ promjena glasova, tempo, pitch, timbre, prostor, normalisiranje glasnosti ⁇ zatim serijski izvoz.

## Označenja

- Snimak ± 12 polutona (± 24 putem ulaza), nezavisna kontrola formant za timbre/glasni znak, tempo 0,25× ⁇ 4× bez promjene stupnja
- 3-pločina EQ, filtri za visoke/niže prolaze, exciter, širina sterea, stisnjenje glasova, ekko, zbor, obrnut, izblijediti u / iz
- EBU R128 normalizacija glasnosti (-16 LUFS), ograničavač (-0,95 dBFS), 13 ugrađenih preduslova plus prilagođene preduslove
- Uloženi su u red, uvođenje fascikla, audio ekstrakcija iz mp4/mov/mkv/webm/avi, prikaz valovog oblika i pregled za 20 sekundi
- U skladu s člankom 4. stavkom 1. točka 3.

## Brz početak

Priključite [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 u README.md) i dvostruko kliknite.
Pustite datoteke → izaberite preduspostavku ili podelite gledance → kliknite ▶ Preview (20 s) → postavite izlazni folder/format → kliknite Start.
Bez glave samotest: `SoundSmith.exe --selftest` (izlaz 0 na uspjeh; dodati `--report r.json` za JSON izvješće).

## Zahtjevi

Windows 10 / 11 64-bitni, ~ 250 MB slobodan disk; nema Python, FFmpeg,.NET ili VC++ instalacije u vrijeme rada; nije potreban internet.

## Unimka

- Ako se SmartScreen pojavi na prvom pokretanju, izaberite Više informacija → Pokrenite u svakom slučaju. repo isključuje 121 MB alate/ffmpeg.exe; izdanje exe ga pakira.
- Konfiguracija se piše samo u direktoriju korisnika i aplikacija ne upućuje mrežne zahtjeve.

## Licencje i krediti

U skladu s člankom 1. stavkom 2. točka 3.

---

Za više detalja, snimaka zaslona i potpune dokumentacije pogledajte [Potpuni pojednostavljeni kineski README](../../../README.md)

