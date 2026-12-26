[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Audio Shaping Workbench

Un audio procesador de Windows completamente desconectado: apasi wali suma archivo audio o video sonido ukata, ukat jawsa'ayi uka sliders-anakx wal ch'amachatäni, tempo, pitch, timbre, espacio, loudness normalización - ukatakix exportación por lotes.

## Características

- Pitch ±12 semitones (±24 input-ax), formant control independiente timbre/voice character, tempo 0.25×–4× pitch change ukanx
- 3-bandas EQ, filtros high/low pass, exciter, amplitud estéreo, compresión vocal, eco, chorus, reverse, fade in/out
- EBU R128 loudness normalization (-16 LUFS), limiter (-0.95 dBFS), 13 preestablecimientos incorporados más preestablishments personalizados
- Lote de cola, carpeta importación, audio extractor mp4/mov/mkv/webm/avi-t'aqa, waveform exhibición ukat 20 s preview
- 20+ salida formats, bitrate/profundidad/sample rate/channels configurable, metadata tags, 6 accent themes; red acceso zero

## Inicio Rápido

T'aqa [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 README.md-n) ukat tuqinch'a.
Arsuyi archivos → arsna presets ukat ajustasi sliders-anakt’ayi → click ▶ Preview (20 s) → set output folder/format → click Start.
Headless self-test: `SoundSmith.exe --selftest` (exit 0 on success; add `--report r.json` for a JSON report).

## Requerimientos

Windows 10 / 11 64-bit, ~250 MB disco libre; Python, FFmpeg,.NET or VC++ runtime instalaciónx janiwa kunatikiti; Internetax janiwa t'aqesirïkiti.

## Nota

- Uñt'atax 121 MB tools/ffmpeg.exe; exe-n lanzamiento ukata, ukat aka archivoxa 30 MB software/ffmpg.dll ukawa.
- Configuración-ax mä usuari directorio-t'aqhaw jikxatasxi, ukat app-ax janiw kuna pedidos de red lurkiti.

## Licencia & Créditos

Qhepa LICENSES directorio ukat sección 12 de README.md

---

Jaqenak jan walt'äwinx, pantallas ukat documentación completat uñjirïta. [Chino simplificado README](../../../README.md)

