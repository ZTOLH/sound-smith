[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Wszechstronna stacja kształtowania dźwięku

W pełni offline'owy procesor audio dla Windows: upuść dowolny plik audio lub ścieżkę dźwiękową z wideo i kształtuj suwakami — zmiana głosu, tempo, wysokość tonu, barwa, przestrzeń, normalizacja głośności — a potem eksportuj wsadowo. Zawiera statyczne FFmpeg i Rubber Band R3; nie wymaga Pythona ani instalacji runtime.

## Główne funkcje

- Wysokość tonu ±12 półtonów (±24 przez wpisanie), niezależna kontrola formantów dla barwy/charakteru głosu, tempo 0,25×–4× bez zmiany wysokości
- EQ 3-pasmowy, filtry górno-/dolnoprzepustowe, exciter, szerokość stereofoniczna, kompresja wokalu, echo, chorus, odwracanie, fade in/out
- Normalizacja głośności EBU R128 (-16 LUFS), limiter (-0,95 dBFS), 13 wbudowanych presetów oraz własne presety
- Kolejka wsadowa, import folderu, wyodrębnianie audio z mp4/mov/mkv/webm/avi, wyświetlanie przebiegu fali i 20-sekundowy podgląd
- 20+ formatów wyjściowych, konfigurowalny bitrate/głębia/częstotliwość/kanały, tagi metadanych, 6 motywów akcentowych; zero dostępu do sieci

## Szybki start

Pobierz [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 w README.md) i kliknij dwukrotnie.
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

Szczegóły, zrzuty ekranu i uwagi techniczne znajdziesz w [Pełna dokumentacja po chińsku](../../../README.md)

