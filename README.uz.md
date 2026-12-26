[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · **Oʻzbekcha** · [繁體中文](README.zh-TW.md)

# SoundSmith — Har Tomonlama Ovoz Shakllantirish Stansiyasi

Windows uchun toʻliq oflayn audio protsessor: istalgan audio fayl yoki video soundtrackini tashlab, surgilarga bilan shakllantiring — ovoz oʻzgarishi, tempo, ton balandligi, tembr, fazo, balandlikni normallashtirish — keyin partiyada eksport qiling. Statik FFmpeg va Rubber Band R3 kiritilgan; Python yoki runtime oʻrnatish talab qilinmaydi.

## Asosiy xususiyatlar

- Ton balandligi ±12 yarim ton (±24 kiritish orqali), tembr/ovoz xarakteri uchun mustaqil formant boshqaruvi, ton oʻzgarmasdan tempo 0,25×–4×
- 3 polosali EQ, yuqori/past filtrlar, exciter, stereo kengligi, vokal siqilishi, aks-sado, xorus, teskari ijro, fade in/out
- EBU R128 balandlikni normallashtirish (-16 LUFS), limiter (-0,95 dBFS), 13 oʻrnatilgan presets va shaxsiy presets
- Partiya navbati, papka importi, mp4/mov/mkv/webm/avi dan audio ajratish, toʻlqin shakli va 20 s oldindan tinglash
- 20+ chiqish formati, sozlanadigan bitrate/chuqurlik/namuna tezligi/kanallar, metadata teglari, 6 mavzu; nol tarmoq kirishi

## Tez boshlash

[release/SoundSmith.exe](release/SoundSmith.exe) ni yuklab olib ikki marta bosing (58,59 MB; SHA256 README.md da).
Fayllarni tashlang → preset tanlang yoki surgilarni sozlang → ▶ Preview (20 s) bosing → chiqish papkasi/formatini belgilang → Start bosing.
Interfeyssiz oʻz-oʻzini sinash: `SoundSmith.exe --selftest` (muvaffaqiyatda exit 0; JSON hisobot uchun `--report r.json` qoʻshing).

## Tizim talablari

Windows 10 / 11 64-bit, ~250 MB boʻsh disk; Python, FFmpeg, .NET yoki VC++ runtime kerak emas; internet kerak emas.

## Izohlar

- Birinchi ochilishda SmartScreen chiqsa More info → Run anyway ni tanlang. Repo 121 MB li tools/ffmpeg.exe ni kiritmaydi; release exe uni oʻz ichiga oladi.
- Sozlamalar faqat foydalanuvchi papkasi ostida yoziladi va ilova tarmoq soʻrovlari qilmaydi.

## Litsenziya va eʼtirof

LICENSES papkasi va README.md ning 12-boʻlimiga qarang.

---

Batafsil maʼlumot, ekran tasvirlari va texnik izohlar uchun qarang [Toʻliq Xitoy hujjatlari](README.md)

