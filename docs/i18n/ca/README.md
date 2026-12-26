[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ All-in-One Audio Shaping Workbench

Un processador d'àudio de Windows totalment offline: introduir qualsevol fitxer d'àudi o banda sonora de vídeo i modelar-lo amb deslizadors ⁇ canvi de veu, ritme, pitch, timbre, espai, normalització de la sortida ⁇ després exportar en batx. Bundles static FFmpeg i Rubber Band R3; no requereix Python ni instal·lació en temps d'excursió.

## Característiques

- Pitch ±12 semitones (±24 per entrada), control independent de formació per a caracteres de timbre/voces, tempo 0,25× ⁇ 4× sense canvis en pitch
- 3 bandes EQ, filtres d'alta/baixada pas, excitador, largesa estereòstica, compressió vocal, eco, cor, inversa, desvaneixent/extinent
- Normalització de la alta intensitat EBU R128 (-16 LUFS), limitador (-0,95 dBFS), 13 presets incorporats més presets personalitzats
- Cota de lot, import de carregats, extracció d'àudio des mp4/mov/mkv/webm/avi, pantalla de forma d'ona i vista previa de 20 segons
- 20 + formats de sortida, bitrate/depesa/taxa d'esmentada configurables/canals, etiquetes de metadades, 6 temes d'accent; accés a xarxa zero

## Un començament ràpid

Descarrega [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 en README.md) i clic doble.
Deixar baixar arxius → escollir un predefinit o ajustar sliders → clicar ▶ Preview (20 s) → definir carpeta/format de sortida → clicar Start.
Autotest sense cap: `SoundSmith.exe --selftest` (salida 0 sobre el èxit; afegir `--report r.json` per a un informe JSON).

## Requisits

Windows 10 / 11 64 bits, ~ 250 MB disc lliure; cap Python, FFmpeg,.NET o VC ++ instal·lació de temps d'obra; cap Internet necessari.

## Notes

- Si SmartScreen apareix al primer llançament, seleccioneu Més informació → Execute de totes maneres. El repo exclou les eines de 121 MB/ffmpeg.exe; el release exe la empaquetarà.
- La configuració només es escriu sota el directori de l'usuari i la aplicació no fa cap sol·licitud de xarxa.

## Licència i crèdits

Veure el directori de LICENZES i la secció 12 de README.md.

---

Per més detalls, captures d'escrí i documentació completa, consulteu el [Completa lectura simplificada xinesa](../../../README.md)

