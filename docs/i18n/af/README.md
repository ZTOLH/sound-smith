[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Al-in-One Audio Shaping Workbench

'n Volledig offline Windows audio verwerkingsprogramma: stel enige audio of videotoon in en vorm dit met skale — stemverandering, tempo, toon, timbre, ruimte, volume normalisering — dan eksport in groep. Bevat statiese FFmpeg en Rubber Band R3; geen Python of runtime-installasie nodig.

## Kenmerke

- Toon ±12 semitones (±24 via invoer), onafhanklike vormantbeheer vir timbre/stemkarakter, tempo 0.25×–4× sonder toonverandering
- 3-band EQ, hoog/low-pas filters, exciter, stereobreedte, stemkompressie, echo, chorus, omker, in- en uitvouing
- EBU R128 volume normalisering (-16 LUFS), limiter (-0.95 dBFS), 13 ingeboude voorstellinge plus aangepaste voorstellinge
- Grote wachtrig, mappes invoer, audio-uitkragting uit mp4/mov/mkv/webm/avi, gelyke weergawe en 20 s voorbeeld
- 20+ uitvoerformate, konfigureerbare bitrate/diepte/steekproeffrequensie/kanale, meta-gegevens, 6 accentthema's; geen netwerktoegang

## Vinnige begin

Laai [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 in README.md) en dubbelklik.
Vee bestelle in → kies 'n voorstelling of pas skale aan → kliek ▶ Voorbeeld (20 s) → stel uitvoermap/formaat in → kliek Begin.
Headless self-test: `SoundSmith.exe --selftest` (uitgang 0 op sukses; voeg `--report r.json` by vir 'n JSON-rapport).

## Vereistes

Windows 10 / 11 64-bit, ~250 MB vrye sked; geen Python, FFmpeg,.NET of VC++ runtime-installasie nodig; geen internet vereist.

## Notas

- As SmartScreen verskyn tydens die eerste opstart, kies More info → Loop sowel. Die repos ekskludeer die 121 MB tools/ffmpeg.exe; die versien exe bind dit by.
- Konfigurasie word alleen onder die gebruikersdirektorium geskrif en die toepassing maak geen netwerkvertoninge nie.

## Lisensie en krediete

Sien die LICENSES map en deel 12 van README.md.

---

Vir meer besonderhede, skermkiekies en volledige dokumentasie, sien die [Volledige vereenvoudigde Chinese LEES](../../../README.md)

