[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — taller completo de modelado de audio

Herramienta de procesamiento de audio totalmente sin conexión para Windows: arrastra cualquier audio o pista de vídeo y moldea el sonido con deslizadores — voz, tempo, tono, timbre, espacio, normalización — para exportar por lotes. Incluye FFmpeg estático y Rubber Band R3; sin instalar Python ni runtimes.

## Funciones principales

- Tono ±12 semitonos (±24 por entrada), formantes independientes para el carácter de la voz, tempo 0,25×–4× sin cambiar el tono
- EQ de 3 bandas, filtros paso alto/bajo, excitador, anchura estéreo, compresor vocal, eco, coro, reversa, fundidos
- Normalización EBU R128 (-16 LUFS), limitador (-0,95 dBFS), 13 presets integrados y personalizados
- Cola por lotes, añadir carpetas, extraer audio de mp4/mov/mkv/webm/avi, forma de onda y escucha de 20 s
- Más de 20 formatos de salida, bitrate/profundidad/frecuencia/canales ajustables, metadatos, 6 temas; sin red

## Inicio rápido

Descarga [release/SoundSmith.exe](release/SoundSmith.exe) (58,59 MB; SHA256 en README.md) y haz doble clic.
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

Para detalles completos, capturas y notas técnicas, consulte [Documentación completa en chino](README.md)
