[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · **Українська** · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — Універсальна робоча станція формування звуку

Повністю автономний обробник аудіо для Windows: перетягніть будь-який аудіофайл чи звукову доріжку з відео та формуйте повзунками — зміна голосу, темп, висота тону, тембр, простір, нормалізація гучності — а потім пакетно експортуйте. Містить статичні FFmpeg і Rubber Band R3; не потребує Python чи встановлення рантайму.

## Ключові можливості

- Висота тону ±12 півтонів (±24 введенням), незалежне керування формантами для тембру/характеру голосу, темп 0,25×–4× без зміни висоти
- 3-смуговий EQ, фільтри верхніх/нижніх частот, exciter, стереоширина, компресія вокалу, луна, хорус, реверс, fade in/out
- Нормалізація гучності EBU R128 (-16 LUFS), лімітер (-0,95 dBFS), 13 вбудованих пресетів і власні пресети
- Черга пакетної обробки, імпорт теки, виділення аудіо з mp4/mov/mkv/webm/avi, відображення хвилі та 20-секундний попередній перегляд
- 20+ форматів виводу, налаштування бітрейту/глибини/частоти/каналів, теги метаданих, 6 акцентних тем; нульовий доступ до мережі

## Швидкий старт

Завантажте [release/SoundSmith.exe](release/SoundSmith.exe) (58,59 МБ; SHA256 у README.md) і двічі клацніть.
Перетягніть файли → виберіть пресет або налаштуйте повзунки → натисніть ▶ Preview (20 с) → вкажіть теку/формат виводу → натисніть Start.
Автономний самотест: `SoundSmith.exe --selftest` (код виходу 0 при успіху; додайте `--report r.json` для JSON-звіту).

## Системні вимоги

Windows 10 / 11 64-bit, ~250 МБ вільного місця; без Python, FFmpeg, .NET чи VC++ рантайму; інтернет не потрібен.

## Примітки

- Якщо при першому запуску з'явиться SmartScreen, виберіть Додаткова інформація → Усе одно запустити. Репозиторій не містить tools/ffmpeg.exe розміром 121 МБ; у релізі він включений.
- Конфігурація записується лише в каталозі користувача, а застосунок не виконує мережевих запитів.

## Ліцензія та авторство

Див. каталог LICENSES та розділ 12 README.md.

---

Усі деталі, скріншоти та технічні примітки див. у [Повна документація китайською](README.md)

