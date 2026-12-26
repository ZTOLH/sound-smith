[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Alles-in-één audiobewerkingswerkbank

Een volledig offline Windows-audioprocessor: sleep een willekeurig audiobestand of video-geluidsspoor binnen en vorm het met schuifregelaars — stemverandering, tempo, toonhoogte, timbre, ruimte, luidheidsnormalisatie — en exporteer batchgewijs. Bevat statische FFmpeg en Rubber Band R3; geen Python of runtime-installatie nodig.

## Belangrijkste functies

- Toonhoogte ±12 halve tonen (±24 via invoer), onafhankelijke formantregeling voor timbre/stemkarakter, tempo 0,25×–4× zonder toonhoogteverandering
- 3-bands EQ, hoog-/laagdoorlaatfilters, exciter, stereobreedte, zangcompressie, echo, chorus, omgekeerd afspelen, fade in/out
- EBU R128-luidheidsnormalisatie (-16 LUFS), limiter (-0,95 dBFS), 13 ingebouwde presets plus aangepaste presets
- Batchwachtrij, mapimport, audio-extractie uit mp4/mov/mkv/webm/avi, golfvormweergave en 20 s voorvertoning
- 20+ uitvoerformaten, instelbare bitrate/diepte/samplerate/kanalen, metadatatags, 6 accentthema's; geen netwerktoegang

## Snel aan de slag

Download [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 in README.md) en dubbelklik.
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

Alle details, schermafbeeldingen en technische notities vindt u in [Volledige Chinese documentatie](../../../README.md)

