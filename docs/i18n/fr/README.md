[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · **Français** · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — atelier complet de modelage audio

Outil de traitement audio entièrement hors ligne pour Windows : déposez un fichier audio ou la piste d'une vidéo et sculptez le son avec des curseurs — voix, tempo, hauteur, timbre, espace, normalisation — puis exportez en lot. FFmpeg statique et Rubber Band R3 intégrés, sans installer Python ni runtime.

## Fonctionnalités principales

- Hauteur ±12 demi-tons (±24 en saisie), formants indépendants pour le caractère vocal, tempo 0,25×–4× sans changer la hauteur
- Égaliseur 3 bandes, filtres passe-haut/bas, excitateur, largeur stéréo, compresseur voix, écho, chœur, inversion, fondus
- Normalisation EBU R128 (-16 LUFS), limiteur (-0,95 dBFS), 13 préréglages intégrés et personnalisés
- File d'attente par lot, ajout de dossiers, extraction audio de mp4/mov/mkv/webm/avi, forme d'onde et écoute de 20 s
- Plus de 20 formats de sortie, débit/profondeur/fréquence/canaux réglables, métadonnées, 6 thèmes ; aucun accès réseau

## Démarrage rapide

Téléchargez [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 Mo ; SHA256 dans README.md) et double-cliquez.
Déposez les fichiers → choisissez un préréglage ou réglez les curseurs → écoute 20 s → dossier/format → Démarrer.
Auto-test sans interface : `SoundSmith.exe --selftest` (code 0 si réussi ; `--report r.json` pour un rapport).

## Prérequis

Windows 10 / 11 64 bits, ~250 Mo libres ; aucun besoin de Python, FFmpeg, .NET ou VC++ ; aucune connexion requise.

## Notes

- Si SmartScreen s'affiche au premier lancement, choisissez Plus d'infos → Exécuter quand même. Le dépôt n'inclut pas tools/ffmpeg.exe (121 Mo), déjà intégré à l'exe publié.
- La configuration n'est écrite que dans le dossier utilisateur et l'application n'émet aucune requête réseau.

## Licence et crédits

Voir le dossier LICENSES et la section 12 de README.md.

---

Pour tous les détails, captures et notes techniques, voir [Documentation complète en chinois](../../../README.md)
