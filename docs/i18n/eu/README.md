[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Guztiak-bateko audioa moldatzeko lantokia

Erabat lineaz kanpo dagoen Windows audio-prozesadorea: sartu edozein audio-fitxategi edo bideo-soinu-banda eta moldatu graduatzaileen bidez (ahots aldaketa, tempoa, tonua, tinbrea, espazioa, ozentasunaren normalizazioa) eta gero esportatu multzoka. FFmpeg estatikoa eta Rubber Band R3 biltzen ditu; ez da Python edo exekuzio denborako instalaziorik behar.

## Berezitasunak

- Altuera ±12 semitono (±24 sarrera bidez), tinbre/ahots karakterearen formante kontrola independentea, tempo 0,25×–4× tonu aldaketarik gabe
- 3 bandako EQ, goi/behe-iragazkiak, kitzikatzailea, estereo zabalera, ahots-konpresioa, oihartzuna, korua, alderantzizkoa, fade in/out
- EBU R128 ozenaren normalizazioa (-16 LUFS), mugatzailea (-0,95 dBFS), 13 aurrezarpen integratu gehi aurrezarpen pertsonalizatuak
- Batch-ilara, karpeta inportatzea, audio-erauzketa mp4/mov/mkv/webm/avi-tik, uhin forma bistaratzea eta 20 segundoko aurrebista
- 20+ irteera formatu, bit-tasa/sakonera/lagin-abiadura/kanal konfiguragarriak, metadatuen etiketak, 6 azentu-gai; zero sarerako sarbidea

## Azkar hasi

Deskargatu [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 README.md) eta egin klik bikoitza.
Jaregin fitxategiak → aukeratu aurrezarpen bat edo egokitu graduatzaileak → egin klik ▶ Aurrebista (20 s) → ezarri irteera karpeta/formatua → sakatu Hasi.
Bururik gabeko auto-proba: `SoundSmith.exe --selftest` (irten 0 arrakasta izanez gero; gehitu `--report r.json` JSON txosten baterako).

## Beharrezkoak

Windows 10 / 11 64 biteko, ~ 250 MB disko librea; Python, FFmpeg,.NET edo VC++ exekuzio-denboraren instalaziorik ez; ez da internet behar.

## Oharrak

- SmartScreen abiaraztean agertzen bada, aukeratu Informazio gehiago → Exekutatu hala ere. Repo-k 121 MB tools/ffmpeg.exe baztertzen ditu; oharra exe-k lotzen du.
- Konfigurazioa erabiltzailearen direktoriopean bakarrik idazten da eta aplikazioak ez du sareko eskaerarik egiten.

## Lizentzia eta kredituak

Ikus LIZENTZIAK direktorioa eta README.md-ko 12. atala.

---

Informazio gehiago, pantaila-irudiak eta dokumentazio osoa [Txinatar Hizkuntza Sinplifikatuaren Irakurketa](../../../README.md)

