[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · **مصرى** · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — منصة تشكيل الصوت الشاملة

معالج صوت ويندوز يعمل بلا اتصال تماماً: أسقط أي ملف صوتي أو مسار صوت من فيديو وشكّله بالمنزلقات — تغيير الصوت، السرعة، طبقة الصوت، الطابع، المكان، معايرة الصخب — ثم صدّر دفعات. يضم FFmpeg وRubber Band R3 الثابتين؛ بلا حاجة لتثبيت Python أو بيئة تشغيل.

## المميزات الرئيسية

- طبقة الصوت ±12 نصف نغمة (±24 عبر الإدخال)، تحكم مستقل بالفورمانت لطابع الصوت، سرعة 0.25×–4× دون تغيير الطبقة
- معادل 3 نطاقات، مرشحات تمرير علوي/سفلي، مُثيّر، عرض ستيريو، ضغط الصوت، صدى، كورس، عكس، تلاشٍ للدخول/الخروج
- معايرة صخب EBU R128 (-16 LUFS)، محدد (-0.95 dBFS)، 13 إعداداً جاهزاً داخلياً إضافة إلى إعدادات مخصصة
- طابور دفعات، استيراد مجلد، استخراج الصوت من mp4/mov/mkv/webm/avi، عرض الموجة ومعاينة 20 s
- أكثر من 20 صيغة إخراج، معدل بت/عمق/تردد/قنوات قابلة للضبط، وسوم بيانات، 6 ثيمات؛ بلا أي وصول للشبكة

## البدء السريع

حمّل [release/SoundSmith.exe](release/SoundSmith.exe) (58.59 MB؛ SHA256 في README.md) واضغط عليه ضغطاً مزدوجاً.
أسقط الملفات → اختر إعداداً أو اضبط المنزلقات → اضغط ▶ Preview (20 s) → حدّد مجلد/صيغة الإخراج → اضغط Start.
اختبار ذاتي بلا واجهة: `SoundSmith.exe --selftest` (exit 0 عند النجاح؛ أضف `--report r.json` لتقرير JSON).

## متطلبات النظام

ويندوز 10 / 11 64 بت، ~250 MB مساحة قرص؛ بلا Python أو FFmpeg أو .NET أو VC++ runtime؛ لا يحتاج إنترنت.

## ملاحظات

- إذا ظهر SmartScreen عند التشغيل الأول اختر More info → Run anyway. المستودع لا يضم tools/ffmpeg.exe (121 MB)؛ ملف الإصدار يتضمنه.
- تُكتب الإعدادات تحت مجلد المستخدم فقط ولا يُجري التطبيق أي طلب شبكي.

## الترخيص والحقوق

راجع مجلد LICENSES والقسم 12 من README.md.

---

للتفاصيل الكاملة واللقطات والملاحظات التقنية، راجع [التوثيق الصيني الكامل](README.md)

