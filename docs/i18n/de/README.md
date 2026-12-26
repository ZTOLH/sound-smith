[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · **Deutsch** · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — All-in-One-Audiowerkstatt

Ein vollständig offline arbeitendes Windows-Audiowerkzeug: Audio oder Videotonspur hineinziehen und per Reglern formen — Stimme, Tempo, Tonhöhe, Klangfarbe, Raum, Lautheit — dann stapelweise exportieren. Statisches FFmpeg und Rubber Band R3 eingebettet, ohne Python- oder Runtime-Installation.

## Hauptfunktionen

- Tonhöhe ±12 Halbtöne (±24 per Eingabe), unabhängige Formantenbeeinflussung, Tempo 0,25×–4× ohne Tonhöhenänderung
- 3-Band-EQ, Hoch-/Tiefpass, Exciter, Stereobreite, Vocal-Compressor, Echo, Chorus, Reverse, Fade in/out
- EBU-R128-Lautheitsnormalisierung (-16 LUFS), Limiter (-0,95 dBFS), 13 integrierte und eigene Presets
- Stapelwarteschlange, Ordnerimport, Audioextraktion aus mp4/mov/mkv/webm/avi, Wellenform und 20-s-Vorschau
- 20+ Ausgabeformate, Bitrate/Tiefe/Samplerate/Kanäle einstellbar, Metadaten, 6 Farbthemen; keinerlei Netzwerkzugriff

## Schnellstart

[release/SoundSmith.exe](../../../release/SoundSmith.exe) herunterladen (58,59 MB; SHA256 in README.md) und per Doppelklick starten.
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

Alle Details, Screenshots und technische Hinweise finden Sie in [Vollständige chinesische Dokumentation](../../../README.md)
