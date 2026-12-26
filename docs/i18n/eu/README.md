[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Audio-formazio guztiz bateko mahaian

Erabat desaktibatuta dagoen Windows audio prozesadore bat: edozein audio fitxategi edo bideo-soundtrack sartu eta mugikorrekin forma ezazu ahots aldaketa, tempoa, pitch, timbrea, espazioa, zarata normalizazioa ⁇ ondoren partidu-export. FFmpeg eta Rubber Band R3 estatikoki biltzen dira; Python edo runtime instalaziorik ez da behar.

## Berezitasunak

- Pitch ± 12 semitono (± 24 input bidez), formazio-kontrol independentea timbre/ahots-karaktererako, tempo 0,25× ⁇ 4× pitch-aldaketarik gabe
- 3 banda EQ, pasatzeko maila altu edo baxuko iragazkiak, estimulatzailea, estereo zabalera, ahotsaren konpresioa, oihartzuna, korua, atzera egitea, desagertu/desagerraraztea
- EBU R128 ahots-normalizazioa (-16 LUFS), mugatzailea (-0,95 dBFS), 13 aurreikuspen eraikitakoak gehi pertsonalizatutako aurreikuskiak
- Batch-eko ilara, karpetak inportatzea, audio-ekstrakzioa mp4/mov/mkv/webm/avi-tik, olatuen forma erakustea eta 20 segundoko aurreikuspena
- 20 edo gehiago irteera formatu, bitrate konfiguratzeko modukoa/sakontasuna/lagin-tasa/kanalak, metadata etiketak, 6 azentuzko gaiak; sare sarrera zero

## Azkar hasi

Jaitsi [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 README.md-en) eta klik bikoitza egin.
Jaitsi fitxategiak → hautatu aurretiko konfigurazioa edo egokitu lerro igorleak → sakatu ▶ Aurreikuspena (20 segundu) → sorrera karpetaren/formatua ezarriz → sakatu Jarraitu.
Buru gabeko auto-proba: `SoundSmith.exe --selftest` (aztarna 0 arrakastaz; gehitu `--report r.json` JSON txostenean).

## Beharrezkoak

Windows 10 / 11 64 biteko, ~ 250 MB diskoko librea; ez dago Python, FFmpeg,.NET edo VC++ martxan jartzeko instalaziorik; ez da beharrezkoa internet.

## Oharrak

- SmartScreen lehen abian hastean agertzen bada, aukeratu Informazio gehiago → Jarraitu.
- Konfigurazioa erabiltzaileen artxiboan bakarrik idatzita dago eta aplikazioak ez ditu sareko eskaerak egiten.

## Lizentzia eta kredituak

Ikus LISENZEN zerrenda eta README.md-en 12. atala.

---

Informazio gehiago, pantaila-irudiak eta dokumentazio osoa [Txinatar Hizkuntza Sinplifikatuaren Irakurketa](../../../README.md)

