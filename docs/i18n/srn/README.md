[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Ala-i-wan Audio Shaping Workbench

Wan Windows audio-prosessor di no de na ini a net: meki wan soni-fisie noso video-soundtrack kon èn poti en na mindri den slai - wakti, tempo, ton, timbre, presi, normalisaasje fu loudness - dan eksporteer. Kombe statisch FFmpeg en Rubber Band R3; Python of runtime installatie is niet nodig.

## Feiti

- Pitch ±12 semitone (±24 via input), independensi formant-kontrole fu timbre/voice karakter, tempo 0.25×–4× nanga no wan pitch-evolutie
- 3-band EQ, high/low-pass filters, exciter, stereo width, vocal compression, echo, chorus, reverse, fade in/out
- EBU R128 normalisatie van luistersterkte (- 16 LUFS), beperker (-0.95 dBFS), 13 ingebouwde presets plus aangepaste presets
- Batch-kwi, map importi, audio-ekstraksi fu mp4/mov/mkv/webm/avi, waveform-display nanga 20 s's-preview
- 20+ output formats, configurable bitrate/depth/sample rate/channels, metadata tags, 6 accent themes; zero network access

## Start

Meki [release/SoundSmith.exe] (release/SoundSmith.exe) (58.59 MB; SHA256 in README.md) kon na ini a ret-browser èn dan meki wan tumusi bigi kliki.
Drop files → choose a preset or adjust sliders → click ▶ Preview (20 s) → set output folder/format → click Start.
Headless self-test: `SoundSmith.exe --selftest` (exit 0 on success; add `--report r.json` for a JSON report)

## Reki

Windows 10 / 11 64-bit, ~250 MB frei disk; no Python, FFmpeg,.NET of VC++ runtime installation; no internet required.

## Noti

- Te SmartScreen e kon na fesi, dan yu musu teki More info → Run anyway. A repo no abi a 121 MB tools/ffmpeg.exe; a release exe bundles it.
- A konfiguratie is alleen geschreven onder de gebruikersdirectory en het programma maakt geen netwerkverzoeken.

## Lisensi & Credits

Si a LICENSES-matrikus nanga paragraaf 12 fu README.md.

---

Fu moro deki-ati, screenshots nanga furu tra sani, luku a wiki fu [Futu Simplified Chinese README](../../../README.md)

