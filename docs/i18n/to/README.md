[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Ko e ngaahi-i-ha-Tu'unga 'o e Audio Shaping Workbench

Ko ha processor audio Windows 'oku faka'aonga'i ai e ngaahi polokalama: tuku ki he taha pe ko ha faila audio pe video soundtrack pea fokotu'u ia mo e sliders - FFmpeg, Rubber Band R3; ʻa e Python pe runtime installation ne lava.

## Faka'aonga'i

- Pitch ±12 semitones (±24 mei he input), fakangatangata control formant mo e timbre / voice character, tempo 0.25×–4× ʻo fakatatau ki he ngaahi meʻa ke fai
- 3-band EQ, ngaahi me'angaue 'o e tuifio ki he mavahevahe, exciter, amplitude control, stereo width, vocal compression, echo, chorus, reverse, fade in/out
- EBU R128 loudness normalization (-16 LUFS), limiter (-0.95 dBFS), 13 built-in presets pea mo e ngaahi preset 'a e kau faifekau
- 'Oku faka'aonga'i e ngaahi founga kehekehe ke fai ai ha fakamatala lahi ange, hange ko e: 'a e fanga kiʻi fotunga, 'o e ngaue mo e fa'u 'o ha me'a mahu'inga.
- 20+ ngaahi foomu 'o e output, configurable bitrate/fotunga/sample rate/kanale'i, metadata tags, 6 ngaahi founga fakangatangata; zero access network

## Fakahingoa ʻo e Faʻahinga

Fakasiaki [release/SoundSmith.exe] (release/SoundSmith.exe) (58.59 MB; SHA256 ki README.md) pea faka'aonga'i e 'aho-double.
Fakatupu e ngaahi fa'ahinga 'o e faiva → filifili ai ha preset pe fakahoha'a sliders → kikite ▶ Preview (20 s) → set output folder / format → kiki Start.
Headless 'o e te'eki-tes `SoundSmith.exe --selftest` ting: (ʻi he ngaahi meʻa lelei, `--report r.json` fakahu ki ai ha fakamatala JSON).

## Requirements

Windows 10 / 11 64-bit, ~250 MB vakapuna; ʻoku ʻikai ha Python, FFmpeg,.NET pe VC++ runtime installation; ʻe lava ke fakaʻaongaʻi e internet.

## Fakahinohino

- Ko e repo faka'aonga'i 'a e 121 MB tools/ffmpeg.exe; ko e fokotu'utu'u exe kuo pau ke ne fakasi'isi'i ia.
- Ko e configuration ko ha tohi ia ki lalo pē he direktori tangata pea ʻoku ‘ikai fai e meʻa 'e he polokalama ha ngaahi fekau moʻui.

## Laiseni mo e ngaahi totongi

Kainga ki he LICENSES directory mo e ngaahi me'angaue 12 o README.md.

---

ʻI he ngaahi fakamatala lahi ange, screenshots mo e ngaahi tohi ngāue kotoa pē, vakai ki [Full Simplified Chinese README](../../../README.md)

