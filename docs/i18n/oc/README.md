[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Benda de trabalh de modelacion d'audio

Un procesor de Windows audio completament offline: laissar dins un fichièr d'audio o una benda sonora e lo modelar amb de glissaires ⁇ cambiament de votz, tempo, ton, timbre, espaci, normalizacion del volum ⁇ puèi batch-export.

## Caracteristicas

- Tons de mesura ±12 semitons (±24 via entrada), contraròtle independent del formant pel timbre/caracter vocau, tempo 0,25× ⁇ 4× sens cambiament de ton
- EQ de tres bandas, filtres de passatge naut/bas, excitador, largor estereotipada, comprimida vocala, èc, cor, revers, fade in/out
- EBU R128 normalizacion de la sonoritat (-16 LUFS), limitator (-0,95 dBFS), 13 presets incorporats mai presets personalizats
- La fila de lotjaments, l'importacion dels cartièrs, extraccion d'audio del mp4/mov/mkv/webm/avi, afichatge de forma d'onda e vista avançada de 20 s
- 20 formats de sortida, bitrate/profunditat/sample rate/canaus configurables, etiquetas de metadonadas, 6 tèmas d'accent; accès nul al malhum

## Començament rapid

Descargar [release/SoundSmith.exe]{\displaystyle {release/SoundSmith.exe} } (58.59 MB; SHA256 dins README.md) e doblar lo clic.
Causir de fichièrs → causir un preset o ajustar los reglatges → clicatz sus ▶ Preview (20 s) → configurar lo cartilha/format de sortida → clicatz Start.
Autotesta sens cap: `SoundSmith.exe --selftest` (sortida 0 en cas de succès; ajustar `--report r.json` per un rapòrt JSON).

## Requèstas

Windows 10 / 11 64-bit, ~250 MB de disc liure; pas d'installacion Python, FFmpeg,.NET o VC++ en temps d'execucion; pas cap d'Internet necessari.

## Notas

- Se SmartScreen apareis al primièr lançament, causissètz Mai d'informacions → Exécutar de tot biais. Lo repo exclutz los 121 MB tools/ffmpeg.exe; lo version exe lo empacha.
- La configuracion es escricha sonque jos lo repertòri de l'usatgièr e l'aplicacion fa pas cap de demanda al malhum.

## Licéncia e credits

Vejatz lo repertòri de las LICENÇAS e la seccion 12 de README.md.

---

Per mai de detalhs, caps d'escrans e documentacion complèta, véder lo [Completa README chinesa simplificada](../../../README.md)

