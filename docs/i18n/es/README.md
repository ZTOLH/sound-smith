[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · **Español** · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — taller completo de modelado de audio

Herramienta de procesamiento de audio totalmente sin conexión para Windows: arrastra cualquier audio o pista de vídeo y moldea el sonido con deslizadores — voz, tempo, tono, timbre, espacio, normalización — para exportar por lotes. Incluye FFmpeg estático y Rubber Band R3; sin instalar Python ni runtimes.

## Funciones principales

- Tono ±12 semitonos (±24 por entrada), formantes independientes para el carácter de la voz, tempo 0,25×–4× sin cambiar el tono
- EQ de 3 bandas, filtros paso alto/bajo, excitador, anchura estéreo, compresor vocal, eco, coro, reversa, fundidos
- Normalización EBU R128 (-16 LUFS), limitador (-0,95 dBFS), 13 presets integrados y personalizados
- Cola por lotes, añadir carpetas, extraer audio de mp4/mov/mkv/webm/avi, forma de onda y escucha de 20 s
- Más de 20 formatos de salida, bitrate/profundidad/frecuencia/canales ajustables, metadatos, 6 temas; sin red

## Inicio rápido

Descarga [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 en README.md) y haz doble clic.
Arrastra archivos → elige preset o ajusta deslizadores → escucha 20 s → configura carpeta/formato → Iniciar.
Autoprueba sin interfaz: `SoundSmith.exe --selftest` (código 0 si pasa; `--report r.json` para informe).

## Requisitos

Windows 10 / 11 de 64 bits, ~250 MB libres; sin instalar Python, FFmpeg, .NET ni VC++; no requiere internet.

## Notas

- Si aparece SmartScreen al abrir, elige Más información → Ejecutar de todos modos. El repo no incluye tools/ffmpeg.exe (121 MB); el exe publicado lo lleva integrado.
- La configuración solo se escribe en el directorio del usuario y la app no realiza peticiones de red.

## Licencia y créditos

Véase el directorio LICENSES y la sección 12 de README.md.

---

Para detalles completos, capturas y notas técnicas, consulte [Documentación completa en chino](../../../README.md)
