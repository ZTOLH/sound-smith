[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Banc de treball de conformació d'àudio tot en un

Un processador d'àudio de Windows totalment fora de línia: introduïu qualsevol fitxer d'àudio o banda sonora de vídeo i doneu-li forma amb controls lliscants (canvi de veu, tempo, to, timbre, espai, normalització de sonoritat) i després exporteu-lo per lots. Paquets FFmpeg estàtic i Rubber Band R3; no cal instal·lació de Python o en temps d'execució.

## Característiques

- Altura ±12 semitons (±24 mitjançant entrada), control de formant independent per a caràcter de timbre/veu, tempo 0,25×–4× sense canvi de to
- EQ de 3 bandes, filtres de pas alt/baix, excitador, amplada estèreo, compressió vocal, ressò, cor, invers, fade in/out
- Normalització de sonoritat EBU R128 (-16 LUFS), limitador (-0,95 dBFS), 13 preajustos integrats més preajustos personalitzats
- Cua per lots, importació de carpetes, extracció d'àudio de mp4/mov/mkv/webm/avi, visualització de forma d'ona i vista prèvia de 20 s
- Més de 20 formats de sortida, taxa de bits / profunditat / freqüència de mostreig / canals configurables, etiquetes de metadades, 6 temes d'accent; zero accés a la xarxa

## Un començament ràpid

Baixeu [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 a README.md) i feu doble clic.
Deixeu anar fitxers → trieu un valor predefinit o ajusteu els controls lliscants → feu clic a ▶ Vista prèvia (20 s) → establiu la carpeta/format de sortida → feu clic a Inici.
Autoprova sense cap: `SoundSmith.exe --selftest` (sortida 0 en cas d'èxit; afegiu `--report r.json` per a un informe JSON).

## Requisits

Windows 10/11 de 64 bits, ~250 MB de disc lliure; sense instal·lació en temps d'execució de Python, FFmpeg,.NET o VC++; no requereix internet.

## Notes

- Si SmartScreen apareix al primer llançament, seleccioneu Més informació → Executar igualment. El repo exclou els 121 MB tools/ffmpeg.exe; la versió exe l'agrupa.
- La configuració només s'escriu al directori d'usuari i l'aplicació no fa cap sol·licitud de xarxa.

## Licència i crèdits

Consulteu el directori LICENSES i la secció 12 de README.md.

---

Per més detalls, captures d'escrí i documentació completa, consulteu el [Completa lectura simplificada xinesa](../../../README.md)

