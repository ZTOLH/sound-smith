[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith - Alles-in-een oudiovormende werkbank

'n Ten volle vanlyn Windows-oudioverwerker: gooi enige oudiolêer of videoklankbaan in en vorm dit met skuifknoppies - stemverandering, tempo, toonhoogte, timbre, spasie, hardheid normalisering - dan bondel-uitvoer. Bundels statiese FFmpeg en rubberband R3; geen Python of runtime installasie nodig nie.

## Kenmerke

- Toonhoogte ±12 halftone (±24 via invoer), onafhanklike formantbeheer vir timbre/stemkarakter, tempo 0.25×–4× sonder toonhoogteverandering
- 3-band EQ, hoë/laagdeurlaatfilters, opwekker, stereo breedte, vokale kompressie, eggo, refrein, omgekeerd, in-/uitfade
- EBU R128 luidheid normalisering (-16 LUFS), beperker (-0,95 dBFS), 13 ingeboude voorafinstellings plus pasgemaakte voorafinstellings
- Batch tou, gids invoer, oudio onttrekking van mp4/mov/mkv/webm/avi, golfvorm vertoon en 20 s voorskou
- 20+ uitvoerformate, konfigureerbare bitsnelheid/diepte/steekproeftempo/kanale, metadata-etikette, 6 aksenttemas; nul netwerktoegang

## Vinnige begin

Laai [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 in README.md) af en dubbelklik.
Los lêers → kies 'n voorafinstelling of pas skuifbalke aan → klik ▶ Voorskou (20 s) → stel afvoermap/formaat → klik Start.
Koplose selftoets: `SoundSmith.exe --selftest` (uitgang 0 by sukses; voeg `--report r.json` by vir 'n JSON-verslag).

## Vereistes

Windows 10 / 11 64-bis, ~250 MB vrye skyf; geen Python, FFmpeg,.NET of VC++ runtime installasie nie; geen internet nodig nie.

## Notas

- As SmartScreen by die eerste bekendstelling verskyn, kies Meer inligting → Hardloop in elk geval. Die repo sluit die 121 MB gereedskap/ffmpeg.exe uit; die vrystelling exe bundel dit.
- Konfigurasie word slegs onder die gebruikersgids geskryf en die toepassing maak geen netwerkversoeke nie.

## Lisensie en krediete

Sien die LICENSES-gids en afdeling 12 van README.md.

---

Vir meer besonderhede, skermkiekies en volledige dokumentasie, sien die [Volledige vereenvoudigde Chinese LEES](../../../README.md)

