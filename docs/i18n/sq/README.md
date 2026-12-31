[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Tavolinë pune të formësimit të audios të gjitha-në-një

Një procesor audio plotësisht jashtë linje Windows: hidhni çdo skedar audio ose kolonë zanore video dhe formësoni atë me rrëshqitës - ndryshimi i zërit, ritmi, lartësia, timbri, hapësira, normalizimi i zërit - më pas eksportoni në grup. Paketat statike FFmpeg dhe Rubber Band R3; nuk nevojitet instalim Python ose kohëzgjatjeje.

## Karakteristikat

- Lartësia ±12 gjysmëtone (±24 nëpërmjet hyrjes), kontroll i pavarur i formantit për karakterin timbër/zë, tempo 0,25×–4× pa ndryshim të lartësisë
- EQ me 3 breza, filtra me kalim të lartë/të ulët, ngacmues, gjerësi stereo, ngjeshje vokale, jehonë, refren, anasjelltas, zbehje brenda/jashtë
- Normalizimi i zhurmës EBU R128 (-16 LUFS), kufizues (-0,95 dBFS), 13 paracaktime të integruara plus paracaktime të personalizuara
- Radha e grupit, importimi i dosjeve, nxjerrja e audios nga mp4/mov/mkv/webm/avi, shfaqja e formës së valës dhe shikimi paraprak 20 sekonda
- Mbi 20 formate daljeje, shpejtësia/thellësia/shkalla e mostrës/kanalet e konfigurueshme, etiketat e meta të dhënave, 6 tema të theksuara; zero akses në rrjet

## Filloni shpejt

Shkarkoni [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 në README.md) dhe klikoni dy herë.
Hiqni skedarët → zgjidhni një paravendosje ose rregulloni rrëshqitësit → klikoni ▶ Parapamje (20 s) → vendosni dosjen/formatin e daljes → kliko Start.
Vetë-test pa kokë: `SoundSmith.exe --selftest` (dalja 0 me sukses; shtoni `--report r.json` për një raport JSON).

## Kërkesat

Windows 10 / 11 64-bit, ~250 MB disk i lirë; nuk ka instalim në kohën e ekzekutimit të Python, FFmpeg,.NET ose VC++; nuk kërkohet internet.

## Notat

- Nëse SmartScreen shfaqet në nisjen e parë, zgjidhni Më shumë informacion → Run anyway. Repoja përjashton mjetet 121 MB/ffmpeg.exe; exe lëshimi e bashkon atë.
- Konfigurimi shkruhet vetëm nën drejtorinë e përdoruesit dhe aplikacioni nuk bën asnjë kërkesë rrjeti.

## Licenca & Kredite

Shih direktorinë LICENS dhe seksionin 12 të README.md.

---

Për më shumë detaje, fotografi të ekranit dhe dokumentim të plotë, shihni [README e plotë i Shqipërisë së Shqipshme](../../../README.md)

