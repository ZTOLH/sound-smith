[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — All-in-One Audio Shaping Workbench

Ib tug neeg siv Windows audio processor uas tsis muaj internet: tso ib qho ntaub ntawv suab los yog zaj nkauj video thiab tsim nws nrog cov sliders — hloov lub suab, ceev, qhov siab, timbre, chaw, kev ua kom zoo li qub ntawm lub suab nrov — ces xa tawm ntau zaus.

## Cov yam ntxwv

- Pib ±12 semitones (±24 los ntawm input), formant tswj tsis muaj kev ywj pheej rau timbre / voice character, tempo 0.25 × -4 × tsis muaj qhov hloov siab
- 3-band EQ, high / low-pass filters, exciter, stereo width, vocal compression, echo, chorus, reverse, fade in/out
- EBU R128 loudness normalization (-16 LUFS), limiter (-0.95 dBFS), 13 built-in presets ntxiv rau cov neeg siv khoom presets
- Batch queue, folder import, audio extracting los ntawm mp4/mov/mkv/webm/avi, waveform display thiab 20 s preview
- 20+ tawm tswv yim, configurable bitrate/ntaub qab/sample nqi/channels, metadata tags, 6 accent themes; zero network access

## Ntxiv mus

Download tau [release/SoundSmith.exe] (release/SoundSmith.exe) (58.59 MB; SHA256 hauv README.md) thiab nias ob zaug.
Drop ntaub ntawv → xaiv ib preset los yog hloov sliders → nias ▶ Preview (20 s) → tsim cov zis folders / format → nyem pib.
Headless self-testing: `SoundSmith.exe --selftest` (nrhiav 0 thaum ua tiav; ntxiv `--report r.json` rau ib tug JSON report).

## Cov kev xav tau

Windows 10 / 11 64-bit, ~250 MB dawb disk; tsis muaj Python, FFmpeg,.NET los yog VC++ runtime installation; tsis tau internet required.

## Nqe

- Yog tias SmartScreen tshwm sim thaum pib thawj zaug, xaiv More info → Run anyway. Lub repo tsis suav nrog 121 MB tools/ffmpeg.exe; lub exe tso tawm muab nws ua ke.
- Configuration yog sau tsuas nyob rau hauv tus neeg siv directory thiab lub app ua tsis muaj network requests.

## Daim ntawv tso cai & Credits

Saib cov LICENSES directory thiab section 12 ntawm README.md.

---

Rau ntau yam ntxiv, screenshots thiab tag nrho cov ntaub ntawv, saib [Full Simplified Chinese README](../../../README.md)

