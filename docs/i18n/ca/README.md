[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ All-in-One Audio Shaping Workbench

Un processador d'àudio de Windows totalment offline: introdueix qualsevol fitxer d'àdio o banda sonora de vídeo i dóna-li forma amb controls deslizants ⁇ canvi de veu, tempo, to, timbre, espai, normalització del volum ⁇ després exportació per lotes.

## Característiques

- Pitch ±12 semitons (±24 a través d'entrada), control de formant independent per al timbre / caràcter de la veu, tempo 0.25 × ⁇ 4 × sense canvi de pitch
- EQ de 3 bandes, filtres d'alt/baix pas, excitador, amplitud estereofònica, compressió vocal, eco, coral, revers, fade in/out
- EBU R128 normalització de la intensitat (-16 LUFS), limitador (-0.95 dBFS), 13 predeterminats integrats més predeterminats personalitzats
- Batch queue, importació de carpetes, extracció d'àudio des de mp4/mov/mkv/webm/avi, visualització en forma d'ona i vista prèvia de 20 segons
- 20+ formats de sortida, bitrate configurable / profunditat / taxa de mostra / canals, etiquetes de metadades, 6 temes d'accent; zero accés a la xarxa

## Un començament ràpid

Descarrega [release/SoundSmith.exe] ((release/SoundSmith.exe) (58.59 MB; SHA256 en README.md) i fes doble clic.
Abandonar arxius → triar un predefinit o ajustar els reguladors → clicar ▶ Previsualitzar (20 s) → configurar la carpeta / format de sortida → clicar en Start.
Autotest sense cap: `SoundSmith.exe --selftest` (sortida 0 en cas d'èxit; afegir `--report r.json` per a un informe JSON).

## Requisits

Windows 10 / 11 de 64 bits, ~ 250 MB de disc lliure; cap instal·lació en temps d'execució de Python, FFmpeg,.NET o VC ++, no es requereix internet.

## Notes

- Si SmartScreen apareix en el primer llançament, triar Més informació → Exercir de totes maneres. El repositori exclou els 121 MB tools/ffmpeg.exe; l'exe de la versió ho agrupa.
- La configuració s'escriu només sota el directori d'usuari i l'aplicació no fa cap petició de xarxa.

## Licència i crèdits

Consulteu el directori de LICENSES i la secció 12 de README.md.

---

Per més detalls, captures d'escrí i documentació completa, consulteu el [Completa lectura simplificada xinesa](../../../README.md)

