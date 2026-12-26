[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · **Polski** · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — Wszechstronna stacja kształtowania dźwięku

W pełni offline'owy procesor audio dla Windows: upuść dowolny plik audio lub ścieżkę dźwiękową z wideo i kształtuj suwakami — zmiana głosu, tempo, wysokość tonu, barwa, przestrzeń, normalizacja głośności — a potem eksportuj wsadowo. Zawiera statyczne FFmpeg i Rubber Band R3; nie wymaga Pythona ani instalacji runtime.

## Główne funkcje

- Wysokość tonu ±12 półtonów (±24 przez wpisanie), niezależna kontrola formantów dla barwy/charakteru głosu, tempo 0,25×–4× bez zmiany wysokości
- EQ 3-pasmowy, filtry górno-/dolnoprzepustowe, exciter, szerokość stereofoniczna, kompresja wokalu, echo, chorus, odwracanie, fade in/out
- Normalizacja głośności EBU R128 (-16 LUFS), limiter (-0,95 dBFS), 13 wbudowanych presetów oraz własne presety
- Kolejka wsadowa, import folderu, wyodrębnianie audio z mp4/mov/mkv/webm/avi, wyświetlanie przebiegu fali i 20-sekundowy podgląd
- 20+ formatów wyjściowych, konfigurowalny bitrate/głębia/częstotliwość/kanały, tagi metadanych, 6 motywów akcentowych; zero dostępu do sieci

## Szybki start

Pobierz [release/SoundSmith.exe](release/SoundSmith.exe) (58,59 MB; SHA256 w README.md) i kliknij dwukrotnie.
Upuść pliki → wybierz preset lub ustaw suwaki → kliknij ▶ Preview (20 s) → ustaw folder/format wyjściowy → kliknij Start.
Test samoczynny bez interfejsu: `SoundSmith.exe --selftest` (kod wyjścia 0 przy sukcesie; dodaj `--report r.json` dla raportu JSON).

## Wymagania systemowe

Windows 10 / 11 64-bit, ~250 MB wolnego miejsca; bez Pythona, FFmpeg, .NET ani VC++ runtime; bez internetu.

## Uwagi

- Jeśli przy pierwszym uruchomieniu pojawi się SmartScreen, wybierz Więcej informacji → Uruchom mimo to. Repozytorium nie zawiera 121 MB pliku tools/ffmpeg.exe; wersja release go dołącza.
- Konfiguracja zapisywana jest wyłącznie w katalogu użytkownika, a aplikacja nie wykonuje żądań sieciowych.

## Licencja i autorstwo

Zob. katalog LICENSES oraz sekcję 12 README.md.

---

Szczegóły, zrzuty ekranu i uwagi techniczne znajdziesz w [Pełna dokumentacja po chińsku](README.md)

