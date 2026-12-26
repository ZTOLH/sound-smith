[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · **Русский** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — универсальная студия обработки аудио

Полностью офлайн-инструмент для Windows: перетащите любой аудиофайл или звуковую дорожку видео и настройте звук ползунками — тембр, скорость, высота тона, пространство, громкость — затем пакетно экспортируйте. Встроены статический FFmpeg и Rubber Band R3; Python и библиотеки не нужны.

## Ключевые возможности

- Высота тона ±12 полутонов (±24 вводом), независимый контроль формант, скорость 0,25×–4× без изменения тона
- 3-полосный эквалайзер, фильтры high/low-pass, эксайтер, стереоширина, компрессор голоса, эхо, хорус, реверс, fade in/out
- Нормализация громкости EBU R128 (-16 LUFS), лимитер (-0,95 dBFS), 13 встроенных пресетов и пользовательские
- Пакетная очередь, добавление папок, извлечение аудио из mp4/mov/mkv/webm/avi, осциллограмма и 20-секундное прослушивание
- 20+ форматов вывода, настройки битрейта/разрядности/частоты/каналов, метаданные, 6 тем оформления; без сети

## Быстрый старт

Скачайте [release/SoundSmith.exe](release/SoundSmith.exe) (58,59 МБ; SHA256 в README.md) и запустите двойным щелчком.
Перетащите файлы → выберите пресет или настройте ползунки → 20-с прослушивание → задайте папку и формат → «Начать».
Самотест без интерфейса: `SoundSmith.exe --selftest` (код 0 при успехе; `--report r.json` для отчёта).

## Требования

Windows 10 / 11 64bit, ~250 МБ свободного места; не требуются Python, FFmpeg, .NET или VC++; интернет не нужен.

## Примечания

- При первом запуске SmartScreen выберите «Дополнительные сведения → Выполнить в любом случае». Файл tools/ffmpeg.exe (121 МБ) не входит в репозиторий, но встроен в релизный exe.
- Настройки пишутся только в каталог пользователя, приложение не отправляет сетевые запросы.

## Лицензия и авторство

См. каталог LICENSES и раздел 12 README.md.

---

Полные детали, скриншоты и технические заметки см. в [Полная документация на китайском](README.md)
