[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Meza ya Kazi ya Kuumba Sauti Yote kwa Moja

Kichakata sauti cha Windows kilicho nje ya mtandao kabisa: weka faili yoyote ya sauti au wimbo wa video na uuunde kwa vitelezi — badilisha sauti, kasi, lami, utambulisho, nafasi, usawazishaji wa ukali — kisha hamisha kwa wingi. Kina FFmpeg na Rubber Band R3 tuli; hakuna haja ya kusakinisha Python wala mazingira ya utekelezaji.

## Vipengele Vikuu

- Lami ±12 nusu-toni (±24 kupitia ingizo), udhibiti tofauti wa formant kwa utambulisho wa sauti, kasi 0.25×–4× bila kubadilisha lami
- EQ ya bendi 3, vichujio vya high/low-pass, exciter, upana wa stereo, ukandamizaji wa sauti ya binadamu, mwangwi, chorus, reverse, fade in/out
- Usawazishaji wa ukali wa EBU R128 (-16 LUFS), kikomo (-0.95 dBFS), mipangilio 11 iliyojengwa ndani + ya mtumiaji
- Foleni ya kuhamisha kwa wingi, kuingiza folda, kutoa sauti kutoka mp4/mov/mkv/webm/avi, onyesho la wimbi na hakiki ya 20 s
- Miundo zaidi ya 20 ya matokeo, bitrate/kina/kiwango cha sampuli/vituo vinavyoweza kurekebishwa, lebo za metadata, mandhari 6; ufikiaji wa mtandao sifuri

## Kuanza Haraka

Pakua [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 iko README.md) na ubofye mara mbili.
Weka faili → chagua mipangilio au rekebisha vitelezi → bonyeza ▶ Preview (20 s) → weka folda/muundo wa matokeo → bonyeza Start.
Kujaribu bila kiolesura: `SoundSmith.exe --selftest` (exit 0 ikifaulu; ongeza `--report r.json` kwa ripoti ya JSON).

## Mahitaji ya Mfumo

Windows 10 / 11 biti 64, nafasi ya diski ~250 MB; hakuna Python, FFmpeg, .NET wala VC++ runtime; hakuna intaneti inahitajika.

## Maelezo

- Ikiwa SmartScreen itatokea mara ya kwanza, chagua More info → Run anyway. Repo hailishi tools/ffmpeg.exe (121 MB); faili ya toleo linakijumuisha.
- Mipangilio huandikwa chini ya folda ya mtumiaji pekee na programu haitumi ombi lolote la mtandao.

## Leseni na Shukrani

Angalia folda ya LICENSES na sehemu ya 12 ya README.md.

---

Kwa maelezo yote, picha za skrini na maelezo ya kiufundi, angalia [Nyaraka kamili kwa Kichina](../../../README.md)

