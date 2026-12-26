[简体中文](README.md) · **English** · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — All-in-One Audio Shaping Workbench

A fully offline Windows audio processor: drop in any audio file or video soundtrack and shape it with sliders — voice change, tempo, pitch, timbre, space, loudness normalization — then batch-export. Bundles static FFmpeg and Rubber Band R3; no Python or runtime installation needed.

## Key Features

- Pitch ±12 semitones (±24 via input), independent formant control for timbre/voice character, tempo 0.25×–4× without pitch change
- 3-band EQ, high/low-pass filters, exciter, stereo width, vocal compression, echo, chorus, reverse, fade in/out
- EBU R128 loudness normalization (-16 LUFS), limiter (-0.95 dBFS), 13 built-in presets plus custom presets
- Batch queue, folder import, audio extraction from mp4/mov/mkv/webm/avi, waveform display and 20 s preview
- 20+ output formats, configurable bitrate/depth/sample rate/channels, metadata tags, 6 accent themes; zero network access

## Quick Start

Download [release/SoundSmith.exe](release/SoundSmith.exe) (58.59 MB; SHA256 in README.md) and double-click.
Drop files → choose a preset or adjust sliders → click ▶ Preview (20 s) → set output folder/format → click Start.
Headless self-test: `SoundSmith.exe --selftest` (exit 0 on success; add `--report r.json` for a JSON report).

## Requirements

Windows 10 / 11 64-bit, ~250 MB free disk; no Python, FFmpeg, .NET or VC++ runtime installation; no internet required.

## Notes

- If SmartScreen appears on first launch, choose More info → Run anyway. The repo excludes the 121 MB tools/ffmpeg.exe; the release exe bundles it.
- Configuration is written only under the user directory and the app makes no network requests.

## License & Credits

See the LICENSES directory and section 12 of README.md.

---

For full details, screenshots and technical notes, see [Full Chinese documentation](README.md)
