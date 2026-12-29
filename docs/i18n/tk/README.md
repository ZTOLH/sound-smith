[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Bütün audio forması üçün bir qurulmuş iş yerinə

Tam olaraq offline Windows audio prosesçisi: heç bir audio faylı yaxud video muzikası daxil edin və sliderlərlə onu forma verin — ses dəyişməsi, tempoyu, tənzimləmə, timbre, uzaqlıq, hərəkət dəyişməsi normalizasiyası — sonra mass export edin. Static FFmpeg və Rubber Band R3 paketini əsaslandırır; Python və ya runtime təsdiqlənmir.

## Öňki aýratynlyklar

- Ses ±12 səmton (±24 giriş ilə), timbre/voq kəşfiyyatı üçün özü dəyişdirilən formant, tempoyu 0.25×–4× olmadan ses dəyişməsi
- 3-banda EQ, yuxu/alt keçirici filtrlər, exciter, stereotip genişliyi, vokal kompresiya, echo, chorus, geri, gələn və çıxan
- EBU R128 ses normalizasiyası (-16 LUFS), limit (–0.95 dBFS), 13 daxili qurulmuş preset və öz presetlər
- Mass sıralaması, folder daxil etməsi, mp4/mov/mkv/webm/avi formatında audio çıxarılmış, dalgalanma göstəricisi və 20 saniyəlik öncəlik
- 20+ çıxarılma formata, bit rate/depth/sampling rate/kanal sayını tənzimləyin, metadata etiketləri, 6 accent teması; internet ilə əlaqə yoxdur

## Tizden başlamak

[release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 README.md-də) indi indi yükləyin və iki dəfə klikləyin.
Faylları daxil edin → bir preset seçin və ya sliderləri tənzimləyin → ▶ Preview (20 saniyə) klikləyin → çıxarılma faylı formatını tənzimləyin → Start düyməsini klikləyin.
Qurulmuş test: `SoundSmith.exe --selftest` (başarı ilə 0 çıxarılır; JSON raportu üçün `--report r.json` əlavə edin).

## Çykgytlar

Windows 10 / 11 64-bit, ~250 MB disk yerini; Python, FFmpeg,.NET və VC++ runtime təsdiqlənmir; internet lazımdır.

## Ýapyklamalar

- İlk başlangıç SmartScreen, " " → " ". 121 tools/ffmpeg.exe; exe.
- ,.

## Lisans we kreditler

LICENSES README.md 12-.

---

Galyberse - de, bu barada köpräk bilmek üçin [Gümraçlanan Çinçe okamak](../../../README.md)

