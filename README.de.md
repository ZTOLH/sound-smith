[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — All-in-One-Audiowerkstatt

Ein vollständig offline arbeitendes Windows-Audiowerkzeug: Audio oder Videotonspur hineinziehen und per Reglern formen — Stimme, Tempo, Tonhöhe, Klangfarbe, Raum, Lautheit — dann stapelweise exportieren. Statisches FFmpeg und Rubber Band R3 eingebettet, ohne Python- oder Runtime-Installation.

## Hauptfunktionen

- Tonhöhe ±12 Halbtöne (±24 per Eingabe), unabhängige Formantenbeeinflussung, Tempo 0,25×–4× ohne Tonhöhenänderung
- 3-Band-EQ, Hoch-/Tiefpass, Exciter, Stereobreite, Vocal-Compressor, Echo, Chorus, Reverse, Fade in/out
- EBU-R128-Lautheitsnormalisierung (-16 LUFS), Limiter (-0,95 dBFS), 13 integrierte und eigene Presets
- Stapelwarteschlange, Ordnerimport, Audioextraktion aus mp4/mov/mkv/webm/avi, Wellenform und 20-s-Vorschau
- 20+ Ausgabeformate, Bitrate/Tiefe/Samplerate/Kanäle einstellbar, Metadaten, 6 Farbthemen; keinerlei Netzwerkzugriff

## Schnellstart

[release/SoundSmith.exe](release/SoundSmith.exe) herunterladen (58,59 MB; SHA256 in README.md) und per Doppelklick starten.
Dateien hineinziehen → Preset wählen oder Regler einstellen → 20 s Vorschau → Zielordner/Format → Starten.
Headless-Selbsttest: `SoundSmith.exe --selftest` (Exit 0 bei Erfolg; `--report r.json` für Bericht).

## Systemanforderungen

Windows 10 / 11 64 Bit, ~250 MB freier Speicher; keine Installation von Python, FFmpeg, .NET oder VC++; kein Internet nötig.

## Hinweise

- Bei SmartScreen beim ersten Start «Weitere Informationen → Trotzdem ausführen» wählen. tools/ffmpeg.exe (121 MB) fehlt im Repo, ist aber in der Release-EXE enthalten.
- Einstellungen werden nur im Benutzerverzeichnis gespeichert; die App sendet keine Netzwerkanfragen.

## Lizenz und Nachweise

Siehe Verzeichnis LICENSES und Abschnitt 12 der README.md.

---

Alle Details, Screenshots und technische Hinweise finden Sie in [Vollständige chinesische Dokumentation](README.md)
