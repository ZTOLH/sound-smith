[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Univerzální pracovní stanice pro úpravu zvuku

Plně offline zpracování zvuku pro Windows: přetáhněte libovolný zvukový soubor nebo zvukovou stopu z videa a tvarujte ji posuvníky — změna hlasu, tempo, výška tónu, barva, prostor, normalizace hlasitosti — a poté hromadně exportujte. Obsahuje statické FFmpeg a Rubber Band R3; nevyžaduje Python ani instalaci runtime.

## Hlavní funkce

- Výška tónu ±12 půltónů (±24 zadáním), nezávislá kontrola formantů pro barvu/charakter hlasu, tempo 0,25×–4× beze změny výšky
- 3pásmový EQ, horní/dolní propust, exciter, šířka stereofonie, komprese zpěvu, ozvěna, chorus, převrácení, fade in/out
- Normalizace hlasitosti EBU R128 (-16 LUFS), limiter (-0,95 dBFS), 13 vestavěných předvoleb a vlastní předvolby
- Dávková fronta, import složky, extrakce zvuku z mp4/mov/mkv/webm/avi, zobrazení vlny a 20s náhled
- 20+ výstupních formátů, nastavitelný bitrate/délka vzorku/vzorkovací frekvence/kanály, tagy metadat, 6 barevných témat; nulový síťový provoz

## Rychlý start

Stáhněte [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 v README.md) a dvojklikněte.
Přetáhněte soubory → zvolte předvolbu nebo upravte posuvníky → klikněte na ▶ Preview (20 s) → nastavte výstupní složku/formát → klikněte na Start.
Test bez rozhraní: `SoundSmith.exe --selftest` (návratový kód 0 při úspěchu; přidejte `--report r.json` pro JSON zprávu).

## Systémové požadavky

Windows 10 / 11 64bit, ~250 MB volného místa; bez Pythonu, FFmpeg, .NET či VC++ runtime; bez internetu.

## Poznámky

- Pokud se při prvním spuštění objeví SmartScreen, zvolte Další informace → Přesto spustit. Repozitář neobsahuje 121 MB soubor tools/ffmpeg.exe; vydání jej obsahuje.
- Konfigurace se zapisuje pouze do uživatelského adresáře a aplikace neodesílá síťové požadavky.

## Licence a poděkování

Viz adresář LICENSES a oddíl 12 README.md.

---

Podrobnosti, snímky obrazovky a technické poznámky najdete v [Úplná čínská dokumentace](../../../README.md)

