[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — All-in-One Audio Shaping Workbench

Plne offline zvukový procesor Windows: vložte akýkoľvek zvukový súbor alebo zvukovú stopu videa a upravte ho pomocou posuvníkov – zmena hlasu, tempo, výška tónu, zafarbenie, priestor, normalizácia hlasitosti – potom hromadne exportujte. Balíky statického FFmpeg a Rubber Band R3; nie je potrebná žiadna inštalácia Pythonu alebo runtime.

## Vytváranie

- Výška ±12 poltónov (±24 cez vstup), nezávislé ovládanie formantov pre zafarbenie/hlas, tempo 0,25×–4× bez zmeny výšky
- 3-pásmový ekvalizér, vysoko/dolnopriepustné filtre, budič, stereo šírka, kompresia vokálu, echo, chorus, reverz, fade in/out
- Normalizácia hlasitosti EBU R128 (-16 LUFS), obmedzovač (-0,95 dBFS), 13 vstavaných predvolieb plus vlastné predvoľby
- Dávkový front, import priečinkov, extrakcia zvuku z mp4/mov/mkv/webm/avi, zobrazenie priebehu a 20-sekundový náhľad
- 20+ výstupných formátov, konfigurovateľná bitová rýchlosť/hĺbka/vzorkovacia rýchlosť/kanály, značky metadát, 6 tém s dôrazom; nulový prístup k sieti

## Rýchly začiatok

Stiahnite si [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 v README.md) a dvakrát kliknite.
Presuňte súbory → vyberte predvoľbu alebo upravte posuvníky → kliknite na ▶ Náhľad (20 s) → nastavte výstupný priečinok/formát → kliknite na tlačidlo Štart.
Bezhlavý autotest: `SoundSmith.exe --selftest` (po úspešnom ukončení 0; pre správu JSON pridajte `--report r.json`).

## Požiadavky

Windows 10/11 64-bit, ~250 MB voľného disku; žiadna inštalácia runtime Python, FFmpeg,.NET alebo VC++; nie je potrebný internet.

## Poznámky

- Ak sa pri prvom spustení zobrazí SmartScreen, vyberte Ďalšie informácie → Napriek tomu spustiť. Repo vylučuje 121 MB tools/ffmpeg.exe; vydanie exe to spája.
- Konfigurácia je zapísaná iba v užívateľskom adresári a aplikácia nevytvára žiadne sieťové požiadavky.

## Licencia a kreditné prostriedky

Pozrite si adresár LICENSES a sekciu 12 súboru README.md.

---

Ďalšie podrobnosti, screenshoty a úplná dokumentácia nájdete v [Úplné zjednodušené čínske čítačky](../../../README.md)

