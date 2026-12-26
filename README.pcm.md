[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · **Nigerian Pidgin** · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — All-in-One Audio Shaping Workbench

One fully offline Windows audio processor: drop any audio file or video soundtrack and shape am with sliders — voice change, tempo, pitch, timbre, space, loudness normalization — then batch-export. E bundle static FFmpeg and Rubber Band R3; you no need install Python or runtime.

## Di Main Thing Dem

- Pitch ±12 semitones (±24 through input), separate formant control for timbre/voice character, tempo 0.25×–4× without pitch change
- 3-band EQ, high/low-pass filters, exciter, stereo width, vocal compression, echo, chorus, reverse, fade in/out
- EBU R128 loudness normalization (-16 LUFS), limiter (-0.95 dBFS), 13 built-in presets plus custom presets
- Batch queue, folder import, audio extraction from mp4/mov/mkv/webm/avi, waveform display and 20 s preview
- 20+ output formats, configurable bitrate/depth/sample rate/channels, metadata tags, 6 accent themes; zero network access

## How to Start Am Quick

Download [release/SoundSmith.exe](release/SoundSmith.exe) (58.59 MB; SHA256 dey inside README.md) and double-click am.
Drop files → choose preset or adjust sliders → click ▶ Preview (20 s) → set output folder/format → click Start.
Headless self-test: `SoundSmith.exe --selftest` (exit 0 if e work; add `--report r.json` for JSON report).

## Wetin You Need

Windows 10 / 11 64-bit, ~250 MB free disk; no Python, FFmpeg, .NET or VC++ runtime installation; you no need internet.

## Take Note

- If SmartScreen show for first launch, choose More info → Run anyway. Repo no include di 121 MB tools/ffmpeg.exe; release exe get am bundled.
- E only dey write config under user directory and di app no make any network request.

## License & Credit

Check LICENSES directory and section 12 of README.md.

---

For all di details, screenshots and technical notes, check [Full Chinese Doc](README.md)

