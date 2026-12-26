[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Atelier complet de modelare audio

Un procesor audio complet offline pentru Windows: aruncă orice fișier audio sau coloană sonoră de video și modelează-l cu glisoarele — schimbare de voce, tempo, înălțime, timbru, spațiu, normalizare a volumului — apoi exportă în lot. Include FFmpeg și Rubber Band R3 statice; nu necesită Python sau instalarea unui runtime.

## Funcții principale

- Înălțime ±12 semitone (±24 prin introducere), control independent al formanților pentru timbru/caracter vocal, tempo 0,25×–4× fără schimbarea înălțimii
- EQ pe 3 benzi, filtre trece-sus/trece-jos, exciter, lățime stereo, compresie vocală, eco, chorus, inversare, fade in/out
- Normalizare EBU R128 (-16 LUFS), limiter (-0,95 dBFS), 13 presetări încorporate plus presetări personalizate
- Coadă de lot, import de dosar, extragere audio din mp4/mov/mkv/webm/avi, afișare formă de undă și previzualizare de 20 s
- 20+ formate de ieșire, bitrate/adâncime/frecvență/canale configurabile, etichete metadata, 6 teme; acces zero la rețea

## Pornire rapidă

Descarcă [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 în README.md) și dă dublu clic.
Aruncă fișierele → alege o presetare sau ajustează glisoarele → dă click ▶ Preview (20 s) → setează dosarul/formatul de ieșire → dă click Start.
Autotest fără interfață: `SoundSmith.exe --selftest` (cod de ieșire 0 la succes; adaugă `--report r.json` pentru raport JSON).

## Cerințe de sistem

Windows 10 / 11 64-bit, ~250 MB spațiu liber; fără Python, FFmpeg, .NET sau VC++ runtime; fără internet.

## Note

- Dacă apare SmartScreen la prima lansare, alege Mai multe informații → Rulează oricum. Depozitul exclude tools/ffmpeg.exe de 121 MB; executabilul din release îl include.
- Configurația se scrie doar sub dosarul utilizatorului, iar aplicația nu face cereri de rețea.

## Licență și credite

Vezi dosarul LICENSES și secțiunea 12 din README.md.

---

Pentru detalii complete, capturi de ecran și note tehnice, consultați [Documentație completă în chineză](../../../README.md)

