[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ All-in-One Audio Shaping Workbench

Plne offline Windows audio procesor: vložte akýkoľvek zvukový súbor alebo video soundtrack a formovať ho pomocou posuvníkov ⁇ zmeny hlasu, tempo, výška, tón, priestor, normalizácia hlasitosti ⁇ potom hromadný export.

## Vytváranie

- Vstupný tón ±12 poltonov (±24 cez vstup), nezávislá kontrola formantu pre tón/hlasový znak, tempo 0,25× ⁇ 4× bez zmeny výstupu
- 3-pásmové EQ, vysokopásmové/nízkopásmovo filtrovanie, exciter, stereo šírka, hlasová kompresia, echo, refrén, reverz, fade in/out
- EBU R128 normalizácia hlasitosti (-16 LUFS), limitér (-0.95 dBFS), 13 vstavaných predvolení plus vlastných predvolení
- Poradie, import priečinkov, extrahovanie zvuku z mp4/mov/mkv/webm/avi, zobrazenie vlnovej formy a 20-sekundový náhľad
- 20+ výstupných formátov, konfigurovateľná bitová rýchlosť/hĺbka/priemerná rýchlosť/kanály, metaúdajové značky, 6 akcentovaných tém; nulový prístup k sieti

## Rýchly začiatok

Stiahnite [release/SoundSmith.exe]{\fnComic Sans MS} (58.59 MB; SHA256 v README.md) a dvakrát kliknite.
Odstráňte súbory → vyberte prednastavené nastavenie alebo upravte posuvné prvky → kliknite ▶ Preview (20 sekúnd) → nastavte výstupný priečinok/formát → kliknite Start.
Samotný test bez hlavy: `SoundSmith.exe --selftest` (v prípade úspechu vyjdite z 0; pre správu JSON pridajte `--report r.json`).

## Požiadavky

Windows 10 / 11 64-bit, ~ 250 MB voľného disku; žiadna inštalácia v čase spustenia Python, FFmpeg,.NET alebo VC ++, nie je potrebný internet.

## Poznámky

- Ak sa SmartScreen zobrazí pri prvom spustení, vyberte možnosť Viac informácií → Spustiť aj tak. Repo vylučuje 121 MB tools/ffmpeg.exe; release exe ho balíky.
- Konfigurácia je zapísaná iba pod používateľským adresárom a aplikácia nevykonáva žiadnu sieťovú požiadavku.

## Licencia a kreditné prostriedky

Pozri katalóg LICENSÍ a časť 12 na stránke README.md.

---

Ďalšie podrobnosti, screenshoty a úplná dokumentácia nájdete v [Úplné zjednodušené čínske čítačky](../../../README.md)

