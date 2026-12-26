[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · **Norsk bokmål** · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — Allsidig arbeidsbenk for lydforming

En helt offline lydprosessor for Windows: slipp inn en hvilken som helst lydfil eller lydspor fra video og form den med skyverne — stemmeendring, tempo, tonehøyde, klang, rom, lydstyrkenormalisering — og eksporter deretter i batch. Inneholder statisk FFmpeg og Rubber Band R3; krever ingen Python- eller runtime-installasjon.

## Hovedfunksjoner

- Tonehøyde ±12 halvtoner (±24 via inntasting), uavhengig formantkontroll for klang/stemmekarakter, tempo 0,25×–4× uten tonehøydeendring
- 3-bånds EQ, høy-/lavpassfiltre, exciter, stereobredde, vokalkompresjon, ekko, chorus, revers, fade in/out
- EBU R128-loudness-normalisering (-16 LUFS), limiter (-0,95 dBFS), 13 innebygde forhåndsinnstillinger samt egne
- Batchkø, mappeimport, lyduttrekk fra mp4/mov/mkv/webm/avi, bølgeformvisning og 20 s forhåndslytting
- 20+ utdataformat, konfigurerbar bitrate/dybde/samplefrekvens/kanaler, metadatatagger, 6 accenttemaer; null nettverkstilgang

## Hurtigstart

Last ned [release/SoundSmith.exe](release/SoundSmith.exe) (58,59 MB; SHA256 i README.md) og dobbeltklikk.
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

Alle detaljer, skjermbilder og tekniske notater finner du i [Fullstendig kinesisk dokumentasjon](README.md)

