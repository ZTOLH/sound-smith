[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Sve-u-jednom Audio Shaping Workbench

Potpuno oflajn Windows audio procesor: ubacite bilo koju audio datoteku ili video zvučnu podlogu i oblikujte je klizačima — promjena glasa, tempo, visina, tembra, prostor, normalizacija glasnoće — a zatim grupni izvoz. Paketi statički FFmpeg i Rubber Band R3; nije potrebna instalacija Pythona ili vremena izvršavanja.

## Karakteristike

- Visina tona ±12 polutonova (±24 preko ulaza), nezavisna kontrola formanta za tembar/glasovni karakter, tempo 0,25×–4× bez promjene visine tona
- 3-pojasni EQ, visoko/niskopropusni filteri, eksciter, stereo širina, vokalna kompresija, eho, refren, revers, fade in/out
- EBU R128 normalizacija glasnoće (-16 LUFS), limiter (-0,95 dBFS), 13 ugrađenih predefinisa plus prilagođena podešavanja
- Skupni red, uvoz foldera, ekstrakcija zvuka iz mp4/mov/mkv/webm/avi, prikaz valnog oblika i 20 s pregled
- 20+ izlaznih formata, podesivi bitrate/dubina/brzina uzorkovanja/kanali, oznake metapodataka, 6 akcentnih tema; nulti pristup mreži

## Brz početak

Preuzmite [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 u README.md) i dvaput kliknite.
Ispustite fajlove → izaberite unapred podešeno ili podesite klizače → kliknite ▶ Pregled (20 s) → postavite izlaznu fasciklu/format → kliknite na Start.
Bezglavo samotestiranje: `SoundSmith.exe --selftest` (izlaz 0 po uspjehu; dodajte `--report r.json` za JSON izvještaj).

## Zahtjevi

Windows 10 / 11 64-bit, ~250 MB slobodnog diska; nema instalacije za Python, FFmpeg,.NET ili VC++; nije potreban internet.

## Uznake

- Ako se SmartScreen pojavi pri prvom pokretanju, odaberite Više informacija → Pokreni svejedno. Repo isključuje 121 MB tools/ffmpeg.exe; izdanje exe ga povezuje.
- Konfiguracija se piše samo u korisničkom direktoriju i aplikacija ne postavlja mrežne zahtjeve.

## Licencje i krediti

Pogledajte direktorij LICENCE i odjeljak 12 README.md.

---

Za više detalja, snimaka ekrana i kompletnu dokumentaciju pogledajte [Cjelokupna pojednostavljena kineska README](../../../README.md)

