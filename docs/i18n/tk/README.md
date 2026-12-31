[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Ähli-iç bir Audio şekillendiriş iş stolu

Täzeden offline Windows sesli prosessor: islendik sesli faýlyny ýa-da wideony garyşdyryp, şertleşdiriji bilen şekillendirmek ⁇ ses üýtgetmek, tempo, pitch, timbre, space, loudness normalizasiýa ⁇ soňra toparlaýyn eksport etmek. statik FFmpeg we Rubber Band R3 paketleri; Python ýa-da ylgam wagtynda gurluşyk gerek däl.

## Öňki aýratynlyklar

- Pitch ±12 semitones (input arkaly ±24), timbre/voice character üçin garaşsyz formant kontrol, tempo 0.25× ⁇ 4× pitch üýtgeşmezden
- 3-bandly EQ, ýokary/açyk geçiriş filtrleri, eksiter, stereo giňligi, ses gysylmagy, eko, refren, yzlama, ýuwaşlaşmak
- EBU R128 sesliliginiñ normallaşdyrylmagy (-16 LUFS), çäklendirgiç (-0.95 dBFS), 13 daşyny düzülýän we özelleşdirilen düzümler
- Batch queue, folder import, audio extraction from mp4/mov/mkv/webm/avi, waveform display and 20 s preview
- 20+ çykyş formati, konfigure edilýän bit derejesi/ çuňlugy/sample derejesi/kanallary, metadata taglary, 6 akcent temalary; hiç bir netijä girmek

## Tizden başlamak

[release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 in README.md) ýükle we ikilenç klik et.
Faýllary goýber → öňden taýýarlanan faýly saýla ýa-da slaýderleri düzelt → klik et ▶ Öňürti gör (20 sek) → çykyş haltasyny/formatyny belle → Başla.
Başsyz öz-özüni barlamak: `SoundSmith.exe --selftest` (uñgunly bolanda 0 çyk; JSON hasabaty üçin `--report r.json` goş)

## Çykgytlar

Windows 10 / 11 64-bit, ~250 MB boş disk; Python, FFmpeg,.NET ýa-da VC++ runtime ýerleşdirme ýok; internet gerek däl.

## Ýapyklamalar

- Eger SmartScreen birinji başlamada görünse, "köp maglumaty" saýlaň → Edil şonuň ýaly başla. Repo 121 MB tools/ffmpeg.exe-i aýyrýar; çykarylyş exe ony birleýär.
- Konfigurasiýa diňe ullançy direktoriýasynyň astynda ýazylýar we program netije talabyny etmeýär.

## Lisans we kreditler

Lisanslar katalogyna we README.md sahypasynyň 12 bölümine serediň.

---

Galyberse - de, bu barada köpräk bilmek üçin [Gümraçlanan Çinçe okamak](../../../README.md)

