[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — All-in-One Audio Shaping Workbench

A Windows audio processor: drop in any audio file or video soundtrack and shape it with sliders — voice change, tempo, pitch, timbre, space, loudness normalization — then batch-export.Bundles static FFmpeg and Rubber Band R3; no Python or runtime installation needed.

## Функции

- ±12 semitones (±24 via input), independent formant control for timbre/voice character, tempo 0.25×–4× without pitch change
- 3-band EQ, high/low pass filters, exciter, stereo width, vocal compression, echo, chorus, reverse, fade in/out
- EBU R128 loudness normalization (-16 LUFS), limiter (-0.95 dBFS), 13 built-in presets plus custom presets
- Batch queue, import folder, audio extraction from mp4/mov/mkv/webm/avi, waveform display and 20 s preview - Aplicaciones de Videojuegos Gratis
- 20 + output formats, configurable bitrate/depth/sample rate/channels, metadata tags, 6 accent themes; zero network access

## Quick Start

Тхехе [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 in README.md) и двойной-клик.
Drop files → choose a preset or adjust sliders → click ▶ Preview (20 s) → set output folder/format → click Start.
Headless self-test: `SoundSmith.exe --selftest` (exit 0 on success; add `--report r.json` for a JSON report).

## Рекомендации

Windows 10 / 11 64-bit, ~250 MB free disk; no Python, FFmpeg,.NET or VC++ runtime installation; no internet required.

## Ноты

- If SmartScreen appears on first launch, choose More info → Run anyway.The repo excludes the 121 MB tools/ffmpeg.exe; the release exe bundles it.
- Konfigurasi ditulis hanya di bawah direktori pengguna dan aplikasi tidak membuat permintaan jaringan.

## Licence & Credits

See the LICENSES directory and section 12 of README.md (en)

---

For more details, screenshots and full documentation, see the Detailed description of this page. [Simplified Chinese README](../../../README.md)

