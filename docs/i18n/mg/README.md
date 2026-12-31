[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith - Toeram-piasan'ny Famoronana Audio rehetra-in-One

Processeur audio Windows tsy misy aterineto tanteraka: ampidiro ny rakitra audio na horonan-tsarimihetsika rehetra ary amboary miaraka amin'ny sliders - fiovan'ny feo, tempo, pitch, timbre, habaka, fanamafisam-peo - avy eo batch-export. Ampifandraiso amin'ny FFmpeg static sy Band R3; tsy mila fametrahana Python na runtime.

## Endri-javatra

- Pitch ± 12 semitones (± 24 amin'ny alàlan'ny fampidirana), fanaraha-maso tsy miankina amin'ny timbre/feo, tempo 0.25×–4× tsy misy fiovana feo
- 3-band EQ, avo / ambany-mandalo sivana, exciter, stereo sakany, feo famatrarana, Echo, amboarampeo, mihemotra, hanjavona in / avy
- EBU R128 fanamafisana ny haavon'ny feo (-16 LUFS), limiter (-0.95 dBFS), 13 presets naorina ary koa presets manokana
- Filaharan'ny andiany, fanafarana lahatahiry, fitrandrahana feo avy amin'ny mp4/mov/mkv/webm/avi, fampisehoana endrika onja ary fijerena mialoha 20 segondra
- 20+ output endrika, configurable bitrate / lalina / santionany tahan'ny / fantsona, metadata Tags, 6 accent lohahevitra; aotra tambajotra fidirana

## Manomboka haingana

Ampidino [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 ao amin'ny README.md) ary tsindrio indroa.
Apetraho ny rakitra → misafidiana preset na manitsy ny slider → kitiho ▶ Preview (20 s) → apetraho ny fampirimana / endrika famoahana → kitiho Start.
Fitsapana tena tsy misy lohany: `SoundSmith.exe --selftest` (fivoahana 0 amin'ny fahombiazana; ampio ny `--report r.json` ho an'ny tatitra JSON).

## Fepetra takiana

Windows 10 / 11 64-bit, ~ 250 MB kapila malalaka; tsy misy fametrahana Python, FFmpeg,.NET na VC++ amin'ny fotoana fihodinana; tsy ilaina ny Internet.

## Fanamarihana

- Raha toa ka miseho ny SmartScreen amin'ny fanombohana voalohany, safidio More info → Run anyway. Ny repo dia manilika ny 121 MB tools/ffmpeg.exe; ny famotsorana exe no mampiditra azy io.
- Ao amin'ny lahatahiry mpampiasa ihany no anoratana ny fikirakirana ary tsy manao fangatahana tambajotra ny fampiharana.

## Fahazoan-dàlana sy trosa

Jereo ny lahatahiry LICENSES sy ny fizarana 12 amin'ny README.md.

---

Raha mila tsipiriany bebe kokoa, sary sy antontan-taratasy feno dia jereo ny [Famakiana feno amin'ny teny sinoa tsotra](../../../README.md)

