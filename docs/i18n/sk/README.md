[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ All-in-One Audio Shaping Workbench

Úplne offline Windows audio procesor: položte akýkoľvek zvukový súbor alebo video zvukový spás a tvarujte ho s prezerateľmi ⁇ zmenou hlasu, tempo, výstup, timbre, priestor, normalisácia hlasitosti ⁇ potom export.

## Vytváranie

- Hladina ± 12 poltónov (± 24 prostredníctvom vstupného) nezávislá kontrola formantov pre znak timbre/hlasu, tempo 0,25× ⁇ 4× bez zmeny hladu
- 3 pásma EQ, filtri s vysokým/ nízkým prechodom, exciter, šírka stereo, hlasové stlačenie, echo, kóre, odbočovanie, vyblednutie
- EBU R128 normalizácia hlasnosti (-16 LUFS), limitér (-0,95 dBFS), 13 vstavané nastavenia a prispôsobené nastavenia
- V prípade, že sa tento údaj nevykoná v súlade s článkom 1 ods. 2 písm. a) alebo b), je potrebné vykonať posúdenie, či sú uvedené údaje z tohto článku.
- 20+ výstupných formátov, konfigurovateľná bitová frekvencia/hĺbka/hodnosť vzorky/kanály, metaúdaje, 6 akcentových tém; nulový prístup k sieti

## Rýchly začiatok

Zobraziť [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 v README.md) a kliknite dvakrát.
Odložte súbory → vyberte nastavenie alebo nastavte prezerávače → kliknite ▶ Preview (20 s) → nastaviť výstupný priečink/formát → kliknite na začiatok.
Bez hlavy samotest: `SoundSmith.exe --selftest` (výstup 0 na úspech; pridať `--report r.json` pre správu JSON).

## Požiadavky

Windows 10 / 11 64-bitový, ~ 250 MB voľný disk; žiadna inštalácia runtime Python, FFmpeg,.NET alebo VC++; žiadny internet nie je potrebný.

## Poznámky

- Ak sa SmartScreen zobrazí pri prvom spustení, vyberte viac informácií → Vyhodiť aj tak. repo vylučuje 121 MB nástroje/ffmpeg.exe; release exe ho spája.
- Konfigurácia je zapísaná len v zozname používateľov a aplikácia nevyžaduje žiadne sieťové požiadavky.

## Licencia a kreditné prostriedky

Pozri zoznam licencií a časť 12 v README.md.

---

Ďalšie podrobnosti, screenshoty a úplná dokumentácia nájdete v [Úplné zjednodušené čínske čítačky](../../../README.md)

