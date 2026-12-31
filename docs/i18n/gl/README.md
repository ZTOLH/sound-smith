[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Banco de traballo de conformación de audio todo-en-uno

Un procesador de audio de Windows totalmente fóra de liña: introduza calquera ficheiro de audio ou banda sonora de vídeo e dálle forma con controles deslizantes (cambio de voz, tempo, ton, timbre, espazo, normalización de sonoridade) e despois exporta por lotes. Inclúe FFmpeg estático e Rubber Band R3; non se necesita instalación de Python nin de execución.

## Características

- Altura ±12 semitonos (±24 mediante entrada), control de formantes independente para o carácter de timbre/voz, tempo 0,25×–4× sen cambio de ton
- EQ de 3 bandas, filtros paso alto/baixo, excitador, ancho estéreo, compresión vocal, eco, coro, reversa, fade in/out
- Normalización de sonoridade EBU R128 (-16 LUFS), limitador (-0,95 dBFS), 13 presets incorporados máis presets personalizados
- Fila por lotes, importación de cartafoles, extracción de audio de mp4/mov/mkv/webm/avi, visualización de forma de onda e vista previa de 20 s
- Máis de 20 formatos de saída, taxa de bits/profundidade/frecuencia de mostraxe/canles configurables, etiquetas de metadatos, 6 temas de acento; cero acceso á rede

## Comezo rápido

Descarga [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 en README.md) e fai dobre clic.
Soltar ficheiros → elixe un predefinido ou axusta os controles deslizantes → fai clic en ▶ Vista previa (20 s) → establece o cartafol/formato de saída → fai clic en Inicio.
Autotest sen cabeza: `SoundSmith.exe --selftest` (saída de 0 en caso de éxito; engade `--report r.json` para un informe JSON).

## Requisitos

Windows 10/11 de 64 bits, ~250 MB de disco libre; sen instalación en tempo de execución de Python, FFmpeg,.NET ou VC++; non se precisa internet.

## Notas

- Se SmartScreen aparece no primeiro inicio, escolla Máis información → Executar igualmente. O repositorio exclúe os 121 MB tools/ffmpeg.exe; a versión exe engloba.
- A configuración está escrita só no directorio de usuarios e a aplicación non fai solicitudes de rede.

## Licencias e créditos

Consulte o directorio LICENZAS e a sección 12 de README.md.

---

Para máis detalles, capturas de pantalla e documentación completa, consulte o [Completo README en chino simplificado](../../../README.md)

