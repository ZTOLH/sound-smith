[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — radni stol za oblikovanje zvuka sve u jednom

Potpuno izvanmrežni Windows audio procesor: ubacite bilo koju audio datoteku ili video zvučni zapis i oblikujte ga klizačima — promjena glasa, tempo, visina tona, timbar, razmak, normalizacija glasnoće — zatim skupni izvoz. Paketi statičkih FFmpeg i Rubber Band R3; nije potrebna Python ili runtime instalacija.

## Označenja

- Visina tona ±12 polutona (±24 putem ulaza), nezavisna kontrola formante za karakter tembra/glasa, tempo 0,25×–4× bez promjene visine tona
- 3-pojasni EQ, visoko/niskopropusni filtri, eksciter, stereo širina, vokalna kompresija, eho, refren, rikverc, zatamnjenje
- EBU R128 normalizacija glasnoće (-16 LUFS), limiter (-0,95 dBFS), 13 ugrađenih unaprijed postavljenih postavki plus prilagođene unaprijed postavljene postavke
- Skupni red čekanja, uvoz mapa, izdvajanje zvuka iz mp4/mov/mkv/webm/avi, prikaz valnog oblika i pregled od 20 s
- 20+ izlaznih formata, podesiva brzina prijenosa/dubina/brzina uzorkovanja/kanali, oznake metapodataka, 6 akcentnih tema; nulti pristup mreži

## Brz početak

Preuzmite [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 u README.md) i dvaput kliknite.
Ispustite datoteke → odaberite unaprijed postavljenu postavku ili podesite klizače → kliknite ▶ Pregled (20 s) → postavite izlaznu mapu/format → kliknite Start.
Samotestiranje bez glave: `SoundSmith.exe --selftest` (izlaz 0 pri uspjehu; dodajte `--report r.json` za JSON izvješće).

## Zahtjevi

Windows 10 / 11 64-bitni, ~250 MB slobodnog diska; nema Python, FFmpeg,.NET ili VC++ runtime instalacije; nije potreban internet.

## Unimka

- Ako se SmartScreen pojavi pri prvom pokretanju, odaberite Više informacija → Svejedno pokreni. Repo isključuje 121 MB tools/ffmpeg.exe; izdanje exe ga povezuje.
- Konfiguracija je zapisana samo u korisničkom imeniku i aplikacija ne postavlja mrežne zahtjeve.

## Licencje i krediti

Pogledajte direktorij LICENCE i odjeljak 12 u README.md.

---

Za više detalja, snimaka zaslona i potpune dokumentacije pogledajte [Potpuni pojednostavljeni kineski README](../../../README.md)

