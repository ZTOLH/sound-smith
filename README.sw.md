[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · **Kiswahili** · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — Meza ya Kazi ya Kuumba Sauti Yote kwa Moja

Kichakata sauti cha Windows kilicho nje ya mtandao kabisa: weka faili yoyote ya sauti au wimbo wa video na uuunde kwa vitelezi — badilisha sauti, kasi, lami, utambulisho, nafasi, usawazishaji wa ukali — kisha hamisha kwa wingi. Kina FFmpeg na Rubber Band R3 tuli; hakuna haja ya kusakinisha Python wala mazingira ya utekelezaji.

## Vipengele Vikuu

- Lami ±12 nusu-toni (±24 kupitia ingizo), udhibiti tofauti wa formant kwa utambulisho wa sauti, kasi 0.25×–4× bila kubadilisha lami
- EQ ya bendi 3, vichujio vya high/low-pass, exciter, upana wa stereo, ukandamizaji wa sauti ya binadamu, mwangwi, chorus, reverse, fade in/out
- Usawazishaji wa ukali wa EBU R128 (-16 LUFS), kikomo (-0.95 dBFS), mipangilio 11 iliyojengwa ndani + ya mtumiaji
- Foleni ya kuhamisha kwa wingi, kuingiza folda, kutoa sauti kutoka mp4/mov/mkv/webm/avi, onyesho la wimbi na hakiki ya 20 s
- Miundo zaidi ya 20 ya matokeo, bitrate/kina/kiwango cha sampuli/vituo vinavyoweza kurekebishwa, lebo za metadata, mandhari 6; ufikiaji wa mtandao sifuri

## Kuanza Haraka

Pakua [release/SoundSmith.exe](release/SoundSmith.exe) (58.59 MB; SHA256 iko README.md) na ubofye mara mbili.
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

Kwa maelezo yote, picha za skrini na maelezo ya kiufundi, angalia [Nyaraka kamili kwa Kichina](README.md)

