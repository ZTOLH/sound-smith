[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Workbench di furmatura audio tuttu-in-unu

Un processatore audio Windows cumpletamenti offline: metti in ogni fugliale audio o banda sonora video è furmallu cù cursori - cambiamentu di voce, tempo, pitch, timbre, spaziu, normalizazione di ludità - poi esporta in batch. Includi FFmpeg staticu e Rubber Band R3; ùn hè necessaria nisun'installazione Python o runtime.

## Carattiristichi

- Pitch ±12 semitoni (±24 via input), cuntrollu furmanti indipendenti pi timbri/carattiri vocali, tempo 0.25×–4× senza canciamentu di pitch
- EQ a 3 bande, filtri passa-altu/passa-bassu, eccitatore, larghezza stereo, cumpressione vocale, eco, chorus, reverse, fade in/out
- EBU R128 normalizazione di ludness (- 16 LUFS), limitatore (-0.95 dBFS), 13 predefiniti incorporati più predefinizioni persunalizate
- Coda batch, importazione di cartelle, estrazioni audio da mp4/mov/mkv/webm/avi, visualizazione di forma d'onda è anteprima di 20 s
- 20 + formati di output, bitrate/profondità/frequenza campione configurabile / canali, tag metadati, 6 temi accentu; accessu à a rete zero

## Avviu rapidu

Scaricate [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 in README.md) e fate duppiu cliccu.
Drop files → sceglite un preset o regolazione cursori → cliccate ▶ Anteprima (20 s) → set output folder / format → cliccà Start.
Headless auto-test: `SoundSmith.exe --selftest` (exit 0 in successu; aghjunghje `--report r.json` per un rapportu JSON).

## Riquisiti

Windows 10 / 11 à 64 bit, ~250 MB di discu liberu; micca installazione Python, FFmpeg,.NET o VC++ runtime; ùn hè richiesta alcuna connessione Internet.

## Note

- Si SmartScreen cumpari a lu primu lanciu, sceglite Più nfurmazzioni → Esegui comunque. U repositoriu escludi u fugliale tools/ffmpeg.exe di 121 MB; l'exe rilasciutu lu cunteni.
- A cunfigurazzioni è scrittu sulu sutta lu directory di l'usu e l'applicazione nun fa richieste dâ rete.

## Licenza e crediti

Vedi u directory LICENZI e a sezzioni 12 di README.md.

---

Pi cchiù dettagghi, screenshots e documentazzioni cumpleta, vidi u situ web di [README Cinisi Simplificatu Completu](../../../README.md)

