[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ All-in-One Audio kujundamise töölaud

Täiesti offline Windows audio protsessori: langetada mis tahes helifaili või video soundtrack ja kujundada see libistajatega ⁇ hääl muutmine, tempo, kõrgus, timbre, ruum, kõlarikkuse normaliseerimine ⁇ siis partii-ekspordi.

## Eesmärgid

- Kõrgus ±12 pooltooni (±24 sisendite kaudu), sõltumatu vormandi juhtimine kõla/hääle iseloomuks, tempo 0,25× ⁇ 4× ilma kõrguse muutmata
- 3-bändi EQ, kõrg- ja madalaläbifiltrid, eksiteerija, stereo laius, häälekompressioon, kaevandus, refrang, tagurpidi, sisse/välja kadumine
- EBU R128 valgusnormalisatsioon (-16 LUFS), piiritus (-0,95 dBFS), 13 sisseehitatud eelmääratust pluss kohandatud eelmäärad
- partii järjekord, kausta importimine, audio ekstraheerimine mp4/mov/mkv/webm/avi-st, lainepikkuse kuvamine ja 20 sekundi eelsevaade
- Üle 20 väljundvormi, konfigureeritav bitrate/depth/sample rate/channels, metadata märgid, 6 aktsentteema; null võrgu juurdepääs

## Kiire algus

Laadige alla [release/SoundSmith.exe] ((release/SoundSmith.exe) (58.59 MB; SHA256 in README.md) ja klõpsake kaks korda.
File'id visata → eelmääratud valik valida või liikujaid kohandada → klõpsata ▶ Esivaade (20 sekundit) → väljundmappi/formaati määrata → klõpsa Start.
Peata enesekatsetus: `SoundSmith.exe --selftest` (tulemuse korral väljumine 0; JSON-aruande saamiseks lisage `--report r.json`).

## Nõuded

Windows 10 / 11 64-bitine, ~ 250 MB vaba ketas; ei ole Python, FFmpeg,.NET ega VC++ käivitusaja installatsiooni; internet pole vajalik.

## Märkused

- Kui SmartScreen ilmub esimesel käivitamisel, vali More info → Run anyway. Repo välistab 121 MB tools/ffmpeg.exe; väljaande exe pakendab seda.
- Konfigureerimine on kirjutatud ainult kasutaja kataloogi alla ja rakendus ei tee võrgu taotlusi.

## Litsents ja krediidid

Vt LICENSES'i kataloogi ja README.md 12. jagu.

---

Täiendava teabe, ekraanilõpe ja täieliku dokumentaatsiooni saamiseks [Kinnakeelne lihtsustatud lugemine](../../../README.md)

