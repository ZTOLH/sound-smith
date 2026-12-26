[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Hərtərəfli Səs Formallaşdırma Stansiyası

Windows üçün tamamilə oflayn səs prosessoru: istənilən səs faylı və ya video soundtrack-ini atıb sürgülərlə formalaşdırın — səs dəyişimi, tempo, ton hündürlüyü, tembr, məkan, səs səviyyəsinin normallaşdırılması — sonra paket şəklində ixrac edin. Statik FFmpeg və Rubber Band R3 daxildir; Python və ya runtime quraşdırma tələb olunmur.

## Əsas Xüsusiyyətlər

- Ton hündürlüyü ±12 yarımton (±24 girişlə), tembr/səs xarakteri üçün müstəqil formant nəzarəti, ton dəyişmədən tempo 0,25×–4×
- 3 zolaqlı EQ, yuxarı/aşağı keçirici filtrlər, exciter, stereo eni, vokal sıxılması, exo, xorus, tərs oxutma, fade in/out
- EBU R128 səs səviyyəsi normallaşdırması (-16 LUFS), limiter (-0,95 dBFS), 13 daxili preset və fərdi presets
- Paket növbəsi, qovluq idxalı, mp4/mov/mkv/webm/avi-dan səs çıxarışı, dalğa forması göstəricisi və 20 s önizləmə
- 20+ çıxış formatı, tənzimlənən bitrate/dərinlik/nümunə tezliyi/kanallar, metadata teqləri, 6 tema; sıfır şəbəkə girişi

## Sürətli Başlanğıc

[release/SoundSmith.exe](../../../release/SoundSmith.exe) faylını yükləyib iki dəfə klikləyin (58,59 MB; SHA256 README.md-də).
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

Bütün detallar, ekran görüntüləri və texniki qeydlər üçün baxın [Tam Çin sənədləri](../../../README.md)

