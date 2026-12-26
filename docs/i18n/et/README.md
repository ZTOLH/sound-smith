[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Kõik-is-üks audio vorming töötav

Täielikult offline Windows-audio protsessor: pane kõik audiodileid või videolähed ja vorme need liikuvatega ⁇ hääl, tempo, kõla, timbre, ruumi, hääluse normaliseerimine ⁇ siis partiieksporti. Pakk statikka FFmpeg ja Rubber Band R3; ei ole vaja Python'i või käivitöö installatsiooni.

## Eesmärgid

- Pits ±12 pooltone (±24 sisenditõnga kaudu), toon/voosetõmbuse sõltumatu moodustamisjuhtimine, tempo 0,25× ⁇ 4× ilma pitch muutmata
- Kolm bandi EQ, kõrg- ja madala läbimise filtri, põneva, stereo laius, häälkompressioon, ekko, koor, pöörd, sisse- ja väljavoolu
- EBU R128 kõhklusnormaalisatsioon (-16 LUFS), piiramine (-0,95 dBFS), 13 sisseehitatud eel seadistust pluss kohandatud eel seadistusi
- Koos- ja pakendiimporti, mp4/mov/mkv/webm/avi audio ekstraksiooni, lainevormi näitus ja 20 sekundi eelvaate
- 20+ väljundformaati, konfigureeritav bitrate/sööda/näidisrate/kanalid, metadate tagid, 6 aktsentideemaat; null võrgu juurdepääs

## Kiire algus

Lase alla [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 README.md) ja klika kaks korda.
Lase laiali → vali eeltäästeta või reguleeri liikujaid → klikka ▶ Preview (20 s) → seadme väljundisinda / vorming → klikka Start.
Peatahtetu enetesti: `SoundSmith.exe --selftest` (väljaõpe 0 edu korral; lisage JSON-aruande jaoks `--report r.json`).

## Nõuded

Windows 10 / 11 64-bitine, ~ 250 MB vaba disk; ei ole Python'i, FFmpeg'i,.NET-i või VC++ jooksva aja installatsiooni; pole vaja interneti.

## Märkused

- Kui SmartScreen esmalt välja saab, valige "Mõist info → Läheb ikkagi". repo välistab 121 MB tööriistad/ffmpeg.exe; release exe pakib selle kokku.
- Konfiguratsioon kirjutatakse ainult kasutaja direktoriumi all ja rakendus ei esita võrgu taotlusi.

## Litsents ja krediidid

Vaata LICENSEIDELT ja README.md jaotise 12.

---

Täiendava teabe, ekraanilõpe ja täieliku dokumentaatsiooni saamiseks [Kinnakeelne lihtsustatud lugemine](../../../README.md)

