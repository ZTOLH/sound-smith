[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Banco de Trabajo de Audio

Herramienta de audio 100% offline para Windows: arrastra audio o pista de video, ajusta kon deslizadores voz, velocidad, tono, timbre, espacio i loudness, i eksporta en lote. FFmpeg estatiko i Rubber Band R3 inkluidos, doble klik sin instalar Python nin runtimes.

## Karakteristikas

- Tono ±12 semitonos (hasta ±24), formantes independientes, velocidad 0.25×–4× sin kambiar tono
- EQ de 3 bandas, filtros pass-alto/pass-bajo, eksitador, ancho stereo, kompresor de voz, eco, koro, inverso, fade
- Normalisasion EBU R128 (-16 LUFS), limitador (-0.95 dBFS), 13 preajustes + personalizados
- Kola por lotes, importasion de karpeta, extraksion de audio de video, vista de onda i prueba de 20 s
- Mas de 20 formatos, bitrate/profundidad/muestreo/canales ajustables, metadatos, 6 temas; sin red

## Empieso Rapido

Descargar [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB, SHA256 en README.md) i açer doble klik.
Arrastrar archivo → eskojer preajuste o mover deslizadores → 「▶ 试听」 20 s → destino i formato → 「开始处理」.
Autoprueba sin interfaz: `SoundSmith.exe --selftest` (devuelve 0 si todo pasa, `--report r.json` jenera informe).

## Rekizitos

Windows 10 / 11 64-bit, ~250 MB libres; sin Python, FFmpeg,.NET nin VC++; sin internet.

## Notas

- Si SmartScreen avisa, eskojer 「更多信息 → 仍要运行」; `tools/ffmpeg.exe` no esta en el repo, el exe de release ya lo trae.
- La konfigurasion solo se eskribe en el direktorio del usuario; el programa no haze peticiones de red.

## Lisensia i Rekonosimiento

Ver karpeta LICENSES i sesion 12 de README.md.

---

Para mas detalyos, imajes i dokumentasion kompleta, mirar el [README Kompleto en Chino Simplifikado](../../../README.md)

