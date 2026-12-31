[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ All-in-One Audio Forming Workbench

Një procesor audio Windows plotësisht offline: futni çdo skedar audio ose videoklip dhe formoni atë me sliderë ⁇ ndryshim zëri, tempo, tingull, hapësirë, normalizim i lartësisë së zërit ⁇ pastaj eksportim në grup.

## Karakteristikat

- Pjesa më e lartë ±12 semitone (±24 përmes hyrjes), kontroll i pavarur i formant për karakterin timbre / zëri, tempo 0.25 × ⁇ 4 × pa ndryshim të nivelit
- 3-band EQ, filtra të lartë / të ulët-pas, eksituar, gjerësia stereo, kompresim vokal, jehonë, kor, e kundërta, zbehet në / jashtë
- Normalizimi i zhurmës EBU R128 (-16 LUFS), kufizues (-0.95 dBFS), 13 parazgjedhje të integruara plus parazgjedhjet e personalizuara
- Varg i grumbullimeve, importimi i dosjes, nxjerrja e audios nga mp4/mov/mkv/webm/avi, shfaqja e valës dhe paraqitja 20 sekonda
- 20+ formate të daljes, bitrate / thellësi / shkallë e mostrës / kanale të konfigurueshme, etiketa metadata, 6 tema theksimi; qasje zero në rrjet

## Filloni shpejt

Shkarko [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 në README.md) dhe klikoni dy herë.
Hiqni skedarët → zgjidhni një parazgjedhje ose rregulloni rrëshqitësit → klikoni ▶ Preview (20 sekonda) → vendosni dosjen / formatin e daljes → klikoni Start.
Vetë-testimi pa kokë: `SoundSmith.exe --selftest` (dalja 0 në rast suksesi; shtoni `--report r.json` për një raport JSON).

## Kërkesat

Windows 10 / 11 64-bit, ~ 250 MB disk i lirë; pa instalim të Python, FFmpeg,.NET ose VC ++ runtime; nuk kërkohet internet.

## Notat

- Nëse SmartScreen shfaqet në nisjen e parë, zgjidhni Më shumë info → Run anyway. Repo përjashton 121 MB tools/ffmpeg.exe; exe i lëshimit e paketon atë.
- Konfigurimi shkruhet vetëm nën drejtorinë e përdoruesit dhe aplikacioni nuk bën kërkesa për rrjet.

## Licenca & Kredite

Shikoni katalogun e LICENSËVE dhe seksionin 12 të README.md.

---

Për më shumë detaje, fotografi të ekranit dhe dokumentim të plotë, shihni [README e plotë i Shqipërisë së Shqipshme](../../../README.md)

