[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Har Tomonlama Ovoz Shakllantirish Stansiyasi

Windows uchun toʻliq oflayn audio protsessor: istalgan audio fayl yoki video soundtrackini tashlab, surgilarga bilan shakllantiring — ovoz oʻzgarishi, tempo, ton balandligi, tembr, fazo, balandlikni normallashtirish — keyin partiyada eksport qiling. Statik FFmpeg va Rubber Band R3 kiritilgan; Python yoki runtime oʻrnatish talab qilinmaydi.

## Asosiy xususiyatlar

- Ton balandligi ±12 yarim ton (±24 kiritish orqali), tembr/ovoz xarakteri uchun mustaqil formant boshqaruvi, ton oʻzgarmasdan tempo 0,25×–4×
- 3 polosali EQ, yuqori/past filtrlar, exciter, stereo kengligi, vokal siqilishi, aks-sado, xorus, teskari ijro, fade in/out
- EBU R128 balandlikni normallashtirish (-16 LUFS), limiter (-0,95 dBFS), 13 oʻrnatilgan presets va shaxsiy presets
- Partiya navbati, papka importi, mp4/mov/mkv/webm/avi dan audio ajratish, toʻlqin shakli va 20 s oldindan tinglash
- 20+ chiqish formati, sozlanadigan bitrate/chuqurlik/namuna tezligi/kanallar, metadata teglari, 6 mavzu; nol tarmoq kirishi

## Tez boshlash

[release/SoundSmith.exe](../../../release/SoundSmith.exe) ni yuklab olib ikki marta bosing (58,59 MB; SHA256 README.md da).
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

Batafsil maʼlumot, ekran tasvirlari va texnik izohlar uchun qarang [Toʻliq Xitoy hujjatlari](../../../README.md)

