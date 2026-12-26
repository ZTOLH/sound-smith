[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · **Azərbaycan** · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — Hərtərəfli Səs Formallaşdırma Stansiyası

Windows üçün tamamilə oflayn səs prosessoru: istənilən səs faylı və ya video soundtrack-ini atıb sürgülərlə formalaşdırın — səs dəyişimi, tempo, ton hündürlüyü, tembr, məkan, səs səviyyəsinin normallaşdırılması — sonra paket şəklində ixrac edin. Statik FFmpeg və Rubber Band R3 daxildir; Python və ya runtime quraşdırma tələb olunmur.

## Əsas Xüsusiyyətlər

- Ton hündürlüyü ±12 yarımton (±24 girişlə), tembr/səs xarakteri üçün müstəqil formant nəzarəti, ton dəyişmədən tempo 0,25×–4×
- 3 zolaqlı EQ, yuxarı/aşağı keçirici filtrlər, exciter, stereo eni, vokal sıxılması, exo, xorus, tərs oxutma, fade in/out
- EBU R128 səs səviyyəsi normallaşdırması (-16 LUFS), limiter (-0,95 dBFS), 13 daxili preset və fərdi presets
- Paket növbəsi, qovluq idxalı, mp4/mov/mkv/webm/avi-dan səs çıxarışı, dalğa forması göstəricisi və 20 s önizləmə
- 20+ çıxış formatı, tənzimlənən bitrate/dərinlik/nümunə tezliyi/kanallar, metadata teqləri, 6 tema; sıfır şəbəkə girişi

## Sürətli Başlanğıc

[release/SoundSmith.exe](release/SoundSmith.exe) faylını yükləyib iki dəfə klikləyin (58,59 MB; SHA256 README.md-də).
Faylları atın → preset seçin və ya sürgüləri tənzimləyin → ▶ Preview (20 s) klikləyin → çıxış qovluğu/formatını təyin edin → Start klikləyin.
İnterfeyssiz öz-özünə test: `SoundSmith.exe --selftest` (uğurda exit 0; JSON hesabatı üçün `--report r.json` əlavə edin).

## Sistem Tələbləri

Windows 10 / 11 64-bit, ~250 MB boş disk; Python, FFmpeg, .NET və ya VC++ runtime quraşdırması yoxdur; internet tələb olunmur.

## Qeydlər

- İlk açılışda SmartScreen görünsə More info → Run anyway seçin. Repo 121 MB-lıq tools/ffmpeg.exe faylını daxil etmir; release exe onu daxil edir.
- Konfiqurasiya yalnız istifadəçi qovluğu altında yazılır və tətbiq şəbəkə sorğuları etmir.

## Lisenziya və Kreditlər

LICENSES qovluğuna və README.md-nin 12-ci bölməsinə baxın.

---

Bütün detallar, ekran görüntüləri və texniki qeydlər üçün baxın [Tam Çin sənədləri](README.md)

