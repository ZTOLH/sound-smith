[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — All-in-One Audio Shaping Workbench

Isang ganap na offline na audio processor para sa Windows: i-drop ang anumang audio file o video soundtrack at hubugin gamit ang mga slider — pagbabago ng boses, tempo, pitch, timbre, espasyo, loudness normalization — pagkatapos i-export nang batch. May kasamang static FFmpeg at Rubber Band R3; hindi kailangan ang Python o runtime installation.

## Mga Pangunahing Tampok

- Pitch ±12 semitones (±24 sa input), independiyenteng formant control para sa timbre/charakter ng boses, tempo 0,25×–4× nang walang pagbabago ng pitch
- 3-band EQ, high/low-pass filters, exciter, stereo width, vocal compression, echo, chorus, reverse, fade in/out
- EBU R128 loudness normalization (-16 LUFS), limiter (-0,95 dBFS), 13 built-in presets plus custom presets
- Batch queue, folder import, audio extraction mula sa mp4/mov/mkv/webm/avi, waveform display at 20 s preview
- 20+ output formats, configurable bitrate/depth/sample rate/channels, metadata tags, 6 accent themes;_zero network access

## Mabilis na Pagsisimula

I-download ang [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 sa README.md) at i-double click.
I-drop ang mga file → pumili ng preset o i-adjust ang mga slider → i-click ang ▶ Preview (20 s) → itakda ang output folder/format → i-click ang Start.
Headless self-test: `SoundSmith.exe --selftest` (exit 0 kapag matagumpay; idagdag ang `--report r.json` para sa JSON report).

## Mga Kinakailangan sa System

Windows 10 / 11 64-bit, ~250 MB libreng disk; walang Python, FFmpeg, .NET o VC++ runtime; hindi kailangan ang internet.

## Mga Tala

- Kung lumitaw ang SmartScreen sa unang paglunsad, piliin ang More info → Run anyway. Hindi isinasama ng repo ang 121 MB tools/ffmpeg.exe; kasama ito sa release exe.
- Ang configuration ay isinusulat lamang sa ilalim ng user directory at ang app ay hindi gumagawa ng network requests.

## Lisensya at Kredito

Tingnan ang LICENSES directory at seksyon 12 ng README.md.

---

Para sa buong detalye, screenshot at teknikal na tala, tingnan ang [Buong dokumentasyong Tsino](../../../README.md)

