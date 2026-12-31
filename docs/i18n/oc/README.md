[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Banc de trabalh de formacion d'àudio tot en un

Un processor àudio Windows entièrament fòra linha: botatz quin fichièr àudio que siá o banda sonora vidèo e formatz-lo amb de cursors — cambiament de votz, ritme, ton, timbre, espaci, normalizacion de votz — puèi exportatz per lots. Paqueta FFmpeg estatic e Banda de goma R3; pas cap d'installacion en Python o en temps d'execucion necessària.

## Caracteristicas

- Ton ±12 semitons (±24 via entrada), contraròtle formant independent pel caractèr timbre/votz, ritme 0,25×–4× sens cambiament de ton
- EQ de 3 bandas, filtres de pas naut/bas, excitator, largor estèreo, compression vocala, resson, còr, invèrs, fade in/out
- Normalizacion de la votz EBU R128 (-16 LUFS), limitator (-0,95 dBFS), 13 presets incorporats mai de presets personalizats
- Cola per lots, importacion de dorsièr, extraccion d'àudio dempuèi mp4/mov/mkv/webm/avi, afichatge de forma d'onda e apercebut de 20 s
- 20+ formats de sortida, bitrate/prigondor/frequéncia d'escandalhatge/canals configurables, etiquetas de metadonadas, 6 tèmas d'accent; zèro accès a la ret

## Començament rapid

Telecargatz [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 Mo; SHA256 dins README.md) e fasètz un doble clic.
Depausar los fichièrs → causissètz un preset o ajustar los cursors → clicatz ▶ Apercebut (20 s) → definir lo dorsièr/format de sortida → clicatz sus Començar.
Autotest sens cap: `SoundSmith.exe --selftest` (sortida 0 al succès; apondre `--report r.json` per un rapòrt JSON).

## Requèstas

Windows 10 / 11 disc liure de 64 bits, ~250 Mo; pas d'installacion en temps d'execucion Python, FFmpeg,.NET o VC++; pas d'internet requerit.

## Notas

- Se SmartScreen apareis al primièr lançament, causissètz Mai d'informacions → Executar de tot biais. Lo repo exclutz los aisinas/ffmpeg.exe de 121 Mo; l'exe de la version lo paqueta.
- La configuracion es escricha sonque jos lo repertòri d'utilizaire e l'aplicacion fa pas cap de demanda de ret.

## Licéncia e credits

Vejatz lo repertòri LICENSES e la seccion 12 de README.md.

---

Per mai de detalhs, caps d'escrans e documentacion complèta, véder lo [Completa README chinesa simplificada](../../../README.md)

