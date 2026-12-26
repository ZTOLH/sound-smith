[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Sve u jednom Audio oblikovanje radno mjesto

Windows audio procesor: ubacite bilo koju audio datoteku ili video soundtrack i oblikovati ga sa sliderima ⁇ promena glasa, tempo, pitch, timbre, prostor, normalisiranje glasnosti ⁇ zatim partijski izvoz.

## Karakteristike

- Smijeh ± 12 polutona (± 24 putem ulaza), nezavisna kontrola formant za timbre/glasni karakter, tempo 0,25× ⁇ 4× bez promene pozicije
- 3-plastični EQ, filteri za visoke/niže prolaze, eksitiser, širina sterea, kompresija glasova, ekko, zbor, obrnuto, upadajuće/izpadajuće
- EBU R128 normalizacija glasnosti (-16 LUFS), ograničavač (-0,95 dBFS), 13 ugrađenih preduslova plus prilagođene preduslove
- Uloženi broj, uvoz fascikla, ekstrakcija audio iz mp4/mov/mkv/webm/avi, prikaz valovog oblika i preuzimanje za 20 sekundi
- 20+ izlaznih formata, konfigurirabilne bitrate/dubine/probable rate/kanale, meta-poveze, 6 akcentnih tema; nulti pristup mreži

## Brz početak

Priključite [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 u README.md) i dvostruko kliknite.
Odbacite datoteke → izaberite preduspostavljen ili podelite gledalače → kliknite ▶ Preview (20 s) → postavite izlazni folder/format → kliknite Start.
Bez glave samotest: `SoundSmith.exe --selftest` (izlaz 0 na uspjeh; dodati `--report r.json` za JSON izvještaj).

## Zahtjevi

Windows 10 / 11 64-bitni, ~ 250 MB slobodan disk; nema instalacije Python-a, FFmpeg-a,.NET-a ili VC++ runtime-a; nije potreban internet.

## Uznake

- Ako se SmartScreen pojavi na prvom pokretanju, izaberite više informacija → Pokrenite u svakom slučaju. repo isključuje 121 MB alate/ffmpeg.exe; izdanje exe ga pakira.
- Konfiguracija se piše samo u direktoriju korisnika i aplikacija ne zahteva mrežu.

## Licencje i krediti

Pogledajte direktorij LICENSE i odjeljak 12 README.md.

---

Za više detalja, snimaka ekrana i kompletnu dokumentaciju pogledajte [Cjelokupna pojednostavljena kineska README](../../../README.md)

