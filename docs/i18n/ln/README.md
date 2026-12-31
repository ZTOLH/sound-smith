[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Banc de travail ya kosala ba mongongo nionso na moko

Processeur audio Windows oyo ezali entièrement hors ligne: bwaka fichier audio nionso to bande sonore ya vidéo pe bo shape yango na ba curseurs — changement ya mongongo, tempo, ton, timbre, espace, normalisation ya loudness — sima batch-export. Ba paquets FFmpeg statique na Bande de Caoutchouc R3; installation ya Python to ya tango ya kosala esengeli te.

## Bizaleli

- Ton ±12 semitones (±24 via entrée), contrôle indépendant ya formant mpo na timbre/personnage ya mongongo, tempo 0.25×–4× sans changement ya ton
- EQ ya bituluku misato, filtres ya koleka na likoló mpe na nse, excitateur, stereo, compression vocal, écho, chorus, reverse, fade in/out
- EBU R128 normalisation ya makelele (-16 LUFS), limiter (-0.95 dBFS), 13 presets oyo etongami na kati mpe ba presets oyo esalemi na moto
- Molongo ya molɔngɔ, importation ya ba dossiers, extraction audio mp4/mov/mkv/webm/avi, affichage na forme d'onde mpe prévisualisation ya 20 s
- Ba formats ya sortie koleka 20, bitrate/profondeur/taux d'échantillonnage/canaux oyo ekoki ko configurer, balise ya métadonnées, ba thèmes 6 ya accent; accès na réseau eza te

## Kobanda mbangu

Zwá [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 na README.md) mpe finá yango mbala mibale.
Bwakisa ba fichiers → pona préréglage to bongisá ba sliders → cliquer ▶ Preview (20 s) → set output folder/format → clique Start.
Komeka yango moko kozanga motó: `SoundSmith.exe --selftest` (kobima 0 soki elongi; kobakisa `--report r.json` mpo na rapport JSON).

## Masɛngami

Windows 10 / 11 64-bit, ~250 MB disque ya pamba; Python, FFmpeg,.NET to VC++ installation ya runtime te; internet esengi te.

## Ba notes

- Soki SmartScreen emonani na ebandeli ya libandisi, poná More info → Run anyway. Repo ekangi 121 MB tools/ffmpeg.exe; libandisi exe esangisi yango.
- Komitanda ekomamaka kaka na nse ya mokanda ya mosáli mpe app esalaka te bosengi ya réseau.

## Licence & Credits

Talá buku ya LICENSES mpe eteni 12 ya README.md.

---

Mpo na koyeba makambo mosusu, ba screenshots mpe mikanda nyonso, talá [LITEYA ya ordinatɛrɛ mobimba na monɔkɔ ya Chinois](../../../README.md)

