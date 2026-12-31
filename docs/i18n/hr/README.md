[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Sve-u-jednom Audio oblikovanje radna stola

Potpuno offline Windows audio procesor: ubaci bilo koju audio datoteku ili video soundtrack i oblikovati ga sa klizačima ⁇ promjena glasa, tempo, ton, timbre, prostor, normalizacija glasnosti ⁇ zatim serijski izvoz.

## Označenja

- Iznos ±12 polutona (±24 putem ulaza), neovisna kontrola formanta za ton/glasni karakter, tempo 0.25× ⁇ 4× bez promjene tona
- 3-band EQ, visoki/nizi prolazni filteri, exciter, stereo širina, kompresija glasa, odjek, refren, obrnuto, utonuće
- EBU R128 normalizacija jačine zvuka (-16 LUFS), ograničivač (-0.95 dBFS), 13 ugrađenih presetova plus prilagođeni presetovi
- Batch red, uvoz fascikle, izvlačenje zvuka iz mp4/mov/mkv/webm/avi, prikaz valnog oblika i pregled od 20 sekundi
- 20+ izlaznih formata, konfigurabilni bitrate/dubina/brzina uzorkovanja/kanali, oznake metapodataka, 6 tema naglaska; nulti pristup mreži

## Brz početak

Preuzmite [release/SoundSmith.exe] ((release/SoundSmith.exe) (58.59 MB; SHA256 u README.md) i dvostruko kliknite.
Odbacite datoteke → odaberite unaprijed postavljeno ili prilagodi klizače → kliknite ▶ Preview (20 s) → postavite izlaznu fasciklu / format → kliknite Start.
U slučaju da se radi o ispitivanju bez glave: `SoundSmith.exe --selftest` (izlaz 0 u slučaju uspjeha; dodavanje `--report r.json` za izvješće JSON-a).

## Zahtjevi

Windows 10 / 11 64-bit, ~ 250 MB slobodnog diska; nema instalacije Python, FFmpeg,.NET ili VC ++ runtimea; ne zahtijeva internet.

## Unimka

- Ako se SmartScreen pojavi pri prvom pokretanju, odaberite Više informacija → Pokrenite svejedno. Repo isključuje 121 MB tools/ffmpeg.exe; exe izdanje ga obuhvaća.
- Konfiguracija je zapisana samo u korisničkom imeniku i aplikacija ne traži mrežu.

## Licencje i krediti

(i24) Za potrebe ovog poglavlja, u skladu s Prilogom II.

---

Za više detalja, snimaka zaslona i potpune dokumentacije pogledajte [Potpuni pojednostavljeni kineski README](../../../README.md)

