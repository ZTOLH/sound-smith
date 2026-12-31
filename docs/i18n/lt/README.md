[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith – viskas viename garso formavimo darbastalis

Visiškai neprisijungęs „Windows“ garso procesorius: įmeskite bet kurį garso failą arba vaizdo įrašo garso takelį ir formuokite jį slankikliais – balso keitimas, tempas, aukštis, tembras, erdvė, garsumo normalizavimas – tada eksportuokite paketu. Sujungia statinį FFmpeg ir Rubber Band R3; nereikia įdiegti Python ar vykdymo laiko.

## Įvairūs požymiai

- Aukštis ±12 pustonių (±24 per įvestį), nepriklausomas tembro/balso charakterio formanto valdymas, tempas 0,25×–4× be aukščio keitimo
- 3 juostų ekvalaizeris, aukštų/žemų dažnių filtrai, žadintuvas, stereofoninis plotis, balso suspaudimas, aidas, choras, reversas, išnykimas / išjungimas
- EBU R128 garsumo normalizavimas (-16 LUFS), ribotuvas (-0,95 dBFS), 13 integruotų išankstinių nustatymų ir pasirinktiniai išankstiniai nustatymai
- Paketinė eilė, aplankų importavimas, garso ištraukimas iš mp4/mov/mkv/webm/avi, bangos formos rodymas ir 20 s peržiūra
- 20+ išvesties formatų, konfigūruojamas bitų dažnis / gylis / mėginių ėmimo dažnis / kanalai, metaduomenų žymos, 6 akcento temos; nulinės prieigos prie tinklo

## Greitas pradžia

Atsisiųskite [release/SoundSmith.exe] (release/SoundSmith.exe) (58,59 MB; SHA256, esantis README.md) ir dukart spustelėkite.
Išmeskite failus → pasirinkite išankstinį nustatymą arba sureguliuokite slankiklius → spustelėkite ▶ Peržiūra (20 s) → nustatykite išvesties aplanką / formatą → spustelėkite Pradėti.
Savikontrolė be galvos: `SoundSmith.exe --selftest` (sėkmingai išeikite iš 0; pridėkite `--report r.json`, kad gautumėte JSON ataskaitą).

## Reikalavimas

Windows 10 / 11 64 bitų, ~250 MB laisvo disko; nėra Python, FFmpeg,.NET ar VC++ vykdymo laiko diegimo; nereikia interneto.

## Pastabos

- Jei SmartScreen pasirodo pirmą kartą paleidus, pasirinkite Daugiau informacijos → Vis tiek paleisti. Į atpirkimą neįtraukiami 121 MB įrankiai/ffmpeg.exe; leidimas exe jį sujungia.
- Konfigūracija rašoma tik vartotojo kataloge, o programa neteikia tinklo užklausų.

## Licencijos ir kreditai

Žr. katalogą LICENCES ir README.md 12 skyrių.

---

Daugiau informacijos, ekrano nuotraukų ir išsamios dokumentacijos galima rasti [Visas paprastesnis kinų kalbos skaitymas](../../../README.md)

