[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — All-in-One Awdjo Shaping Workbench

Proċessur tal-awdjo Windows kompletament offline: daħħal kwalunkwe fajl awdjo jew soundtrack tal-vidjo u sawwarha bi sliders — bidla fil-vuċi, tempo, pitch, timbre, spazju, normalizzazzjoni tal-loudness — imbagħad esportazzjoni tal-lott. Gzuz statiċi FFmpeg u Rubber Band R3; ebda installazzjoni Python jew runtime meħtieġa.

## Karatteristiċi

- Pitch ±12 semitones (±24 permezz ta' input), kontroll tal-formant indipendenti għall-karattru timbru/vuċi, tempo 0.25×–4× mingħajr bidla fil-pitch
- 3-band EQ, filtri high/low-pass, exciter, wisa 'sterjo, kompressjoni vokali, eku, kor, reverse, fade in/out
- Normalizzazzjoni tal- loudness EBU R128 (-16 LUFS), limitatur (-0.95 dBFS), 13-il presets integrati flimkien ma' presets personalizzati
- Kju tal-lott, importazzjoni tal-folders, estrazzjoni tal-awdjo minn mp4/mov/mkv/webm/avi, wiri tal-forma tal-mewġ u preview ta' 20 s
- 20+ formats tal-output, bitrate/fond/rata tal-kampjun/kanali konfigurabbli, tags tal-metadata, 6 temi aċċent; żero aċċess għan-netwerk

## Bidu malajr

Niżżel [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 f'README.md) u ikklikkja darbtejn.
Waqqa fajls → agħżel issettjat minn qabel jew aġġusta sliders → ikklikkja ▶ Preview (20 s) → issettja folder/format tal-output → ikklikkja Ibda.
Awtotest bla ras: `SoundSmith.exe --selftest` (ħruġ 0 fuq suċċess; żid `--report r.json` għal rapport JSON).

## Rekwiżiti

Windows 10 / 11 64-bit, ~ 250 MB disk ħielsa; l-ebda installazzjoni runtime Python, FFmpeg,.NET jew VC++; l-ebda internet meħtieġ.

## Noti

- Jekk SmartScreen jidher fl-ewwel tnedija, agħżel Aktar informazzjoni → Mexxi xorta waħda. Ir-repo jeskludi l-għodda 121 MB/ffmpeg.exe; ir-rilaxx exe jgħaqqadha.
- Il-konfigurazzjoni tinkiteb biss taħt id-direttorju tal-utent u l-app ma tagħmel l-ebda talba għan-netwerk.

## Il-liċenzja u l-krediti

Ara d-direttorju tal-LIĊENZJI u sezzjoni 12 ta’ README.md.

---

Għal aktar dettalji, skrinshots u dokumentazzjoni sħiħa, ara l- [QREDIJA KBISA Semplifikata taċ-Ċiniż](../../../README.md)

