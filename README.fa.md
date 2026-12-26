[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · **فارسی (ایران)** · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — میزکار همه‌جانبه شکل‌دهی صدا

پردازشگر صوتی ویندوز کاملاً آفلاین: هر فایل صوتی یا موسیقی متن ویدیو را رها کنید و با لغزنده‌ها شکل دهید — تغییر صدا، سرعت، زیر و بم، تِمبر، فضا، نرمال‌سازی بلندی — سپس خروجی گروهی بگیرید. FFmpeg و Rubber Band R3 ایستا همراه است؛ نیازی به نصب Python یا محیط اجرا نیست.

## ویژگی‌های اصلی

- زیر و بم ±12 نیم‌پرده (تا ±24 از طریق ورودی)، کنترل مستقل formant برای تِمبر/شخصیت صدا، سرعت 0.25×–4× بدون تغییر زیر و بم
- اکولایزر 3 باند، فیلترهای high/low-pass، هیجان‌ساز، پهنای استریو، فشرده‌سازی آواز، اکو، کورس، معکوس، fade in/out
- نرمال‌سازی بلندی EBU R128 (-16 LUFS)، محدودکننده (-0.95 dBFS)، 13 پیش‌تنظیم داخلی و سفارشی
- صف خروجی گروهی، وارد کردن پوشه، استخراج صدا از mp4/mov/mkv/webm/avi، نمایش موج و پیش‌نمایش 20 s
- بیش از 20 قالب خروجی، بیت‌ریت/عمق/نرخ نمونه/کانال قابل تنظیم، برچسب‌های متادیتا، 6 پوسته؛ دسترسی شبکه صفر

## شروع سریع

[release/SoundSmith.exe](release/SoundSmith.exe) را دانلود کنید (58.59 MB؛ SHA256 در README.md) و دو بار کلیک نمایید.
فایل‌ها را رها کنید → پیش‌تنظیم یا لغزنده‌ها → ▶ Preview (20 s) → پوشه/قالب خروجی → Start.
خودآزمون بدون رابط: `SoundSmith.exe --selftest` (در موفقیت exit 0؛ برای گزارش JSON `--report r.json` اضافه کنید).

## نیازمندی‌های سیستم

ویندوز 10 / 11 64 بیت، ~250 MB فضای آزاد؛ بدون Python، FFmpeg، .NET یا VC++ runtime؛ بدون نیاز به اینترنت.

## نکات

- اگر هنگام نخستین اجرا SmartScreen نمایان شد، More info → Run anyway را انتخاب کنید. مخزن فایل 121 MB tools/ffmpeg.exe را ندارد؛ فایل انتشار آن را بسته‌بندی کرده است.
- تنظیمات تنها زیر پوشه کاربر نوشته می‌شود و برنامه هیچ درخواست شبکی ارسال نمی‌کند.

## مجوز و مشارکت‌کنندگان

پوشه LICENSES و بخش 12 README.md را ببینید.

---

برای جزئیات کامل، تصاویر و نکات فنی به [مستندات کامل چینی](README.md)

