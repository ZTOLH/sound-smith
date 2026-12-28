[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Audio Shaping Workbench Waaqo Kana

Audio processor oo qeeyaa kalaan Windows: dhaan kalaan audio file oo video soundtrack, hadda kalaan kalaan kanaa — voice change, tempo, pitch, timbre, space, loudness normalization — inaad ku jiru batch-export. Dhaan kalaan FFmpeg iyo Rubber Band R3; Python oo runtime installation kuna.

## Fakkii

- Pitch ±12 semitones (±24 via input), formant control kanaa kalaan kanaa timbre/voice character, tempo 0.25×–4× waa kalaan pitch change
- 3-band EQ, high/low-pass filters, exciter, stereo width, vocal compression, echo, chorus, reverse, fade in/out
- EBU R128 loudness normalization (-16 LUFS), limiter (-0.95 dBFS), 13 built-in presets iyo custom presets
- Batch queue, folder import, audio extraction from mp4/mov/mkv/webm/avi, waveform display iyo 20 s preview
- 20+ output formats, configurable bitrate/depth/sample rate/channels, metadata tags, 6 accent themes; zero network access

## Bituu Fuulaa

Download [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 in README.md) iyo dhaan kalaan.
Dhaan files → choose a preset oo adjust sliders → click ▶ Preview (20 s) → set output folder/format → click Start.
Headless self-test: `SoundSmith.exe --selftest` (exit 0 waa inaad ku jiru; add `--report r.json` laa JSON report).

## Filannoo

Windows 10 / 11 64-bit, ~250 MB free disk; no Python, FFmpeg,.NET oo VC++ runtime installation; no internet required.

## Xiqqaa

- I SmartScreen kuna jiru guutaa, qe’ee “More info” → “Run anyway”. Reponi ina kala 121 MB tools/ffmpeg.exe; exexe yaaray kanaa kala.
- Dhaan ka cewwaa ku dhaan oo ina jiru waa gudaa, ina kala dhaan kala dhaan.

## Liiziinii fi Bu'aawwan

Haa dhaan kala LICENSES dhaan oo ina jiru, 12 kala yaaray kala README.md.

---

Akkasumas, akka fuula duraatti, [README dhaan](../../../README.md)

