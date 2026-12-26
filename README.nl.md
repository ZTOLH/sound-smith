[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · **Nederlands** · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — Alles-in-één audiobewerkingswerkbank

Een volledig offline Windows-audioprocessor: sleep een willekeurig audiobestand of video-geluidsspoor binnen en vorm het met schuifregelaars — stemverandering, tempo, toonhoogte, timbre, ruimte, luidheidsnormalisatie — en exporteer batchgewijs. Bevat statische FFmpeg en Rubber Band R3; geen Python of runtime-installatie nodig.

## Belangrijkste functies

- Toonhoogte ±12 halve tonen (±24 via invoer), onafhankelijke formantregeling voor timbre/stemkarakter, tempo 0,25×–4× zonder toonhoogteverandering
- 3-bands EQ, hoog-/laagdoorlaatfilters, exciter, stereobreedte, zangcompressie, echo, chorus, omgekeerd afspelen, fade in/out
- EBU R128-luidheidsnormalisatie (-16 LUFS), limiter (-0,95 dBFS), 13 ingebouwde presets plus aangepaste presets
- Batchwachtrij, mapimport, audio-extractie uit mp4/mov/mkv/webm/avi, golfvormweergave en 20 s voorvertoning
- 20+ uitvoerformaten, instelbare bitrate/diepte/samplerate/kanalen, metadatatags, 6 accentthema's; geen netwerktoegang

## Snel aan de slag

Download [release/SoundSmith.exe](release/SoundSmith.exe) (58,59 MB; SHA256 in README.md) en dubbelklik.
Sleep bestanden binnen → kies een preset of pas schuifregelaars aan → klik op ▶ Preview (20 s) → stel uitvoermap/formaat in → klik op Start.
Headless-zelftest: `SoundSmith.exe --selftest` (exit 0 bij succes; voeg `--report r.json` toe voor een JSON-rapport).

## Systeemvereisten

Windows 10 / 11 64-bit, ~250 MB vrije schijfruimte; geen Python, FFmpeg, .NET of VC++-runtime nodig; geen internet vereist.

## Opmerkingen

- Als SmartScreen bij de eerste start verschijnt, kies dan Meer info → Toch uitvoeren. De repo sluit de 121 MB grote tools/ffmpeg.exe uit; de release-exe bevat deze wel.
- Configuratie wordt uitsluitend onder de gebruikersmap geschreven en de app doet geen netwerkverzoeken.

## Licentie & bronvermelding

Zie de map LICENSES en sectie 12 van README.md.

---

Alle details, schermafbeeldingen en technische notities vindt u in [Volledige Chinese documentatie](README.md)

