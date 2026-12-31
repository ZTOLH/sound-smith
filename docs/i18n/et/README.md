[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith – kõik-ühes heli kujundamise töölaud

Täielikult võrguühenduseta Windowsi heliprotsessor: sisestage mis tahes helifail või video heliriba ja kujundage see liuguritega – hääle muutmine, tempo, helikõrgus, tämber, ruum, helitugevuse normaliseerimine – ja seejärel partii eksportimine. Komplektid staatilised FFmpeg ja Rubber Band R3; pole vaja Pythoni ega käitusaja installimist.

## Eesmärgid

- Kõrgus ±12 pooltooni (±24 sisendi kaudu), sõltumatu formandi juhtimine tämbri/hääle iseloomu jaoks, tempo 0,25×–4× ilma helikõrguse muutmiseta
- 3-ribaline ekvalaiser, kõrg-/madalpääsfiltrid, ergastaja, stereolaius, hääle tihendamine, kaja, koor, tagurpidi, sisse-/väljapimendamine
- EBU R128 helitugevuse normaliseerimine (-16 LUFS), piiraja (-0,95 dBFS), 13 sisseehitatud eelseadistust pluss kohandatud eelseadistused
- Partii järjekord, kausta import, heli ekstraheerimine failist mp4/mov/mkv/webm/avi, lainekuju ja 20-sekundiline eelvaade
- 20+ väljundvormingut, konfigureeritav bitikiirus / sügavus / diskreetimissagedus / kanalid, metaandmete sildid, 6 rõhuasetusega teemat; null juurdepääsu võrgule

## Kiire algus

Laadige alla [release/SoundSmith.exe] (release/SoundSmith.exe) (58,59 MB; SHA256 failis README.md) ja topeltklõpsake.
Lohistage failid → valige eelseadistus või reguleerige liugureid → klõpsake ▶ Eelvaade (20 s) → määrake väljundkaust/vorming → klõpsake nuppu Start.
Peata enesetest: `SoundSmith.exe --selftest` (edu korral väljuge 0-st; JSON-aruande jaoks lisage `--report r.json`).

## Nõuded

Windows 10 / 11 64-bitine, ~250 MB vaba ketas; Pythoni, FFmpegi,.NET-i või VC++ käitusaja installimine puudub; internetti pole vaja.

## Märkused

- Kui SmartScreen kuvatakse esmakordsel käivitamisel, valige Lisateave → Käivita ikkagi. Repo välistab 121 MB tööriistad/ffmpeg.exe; väljalaske exe komplekteerib selle.
- Konfiguratsioon kirjutatakse ainult kasutajakataloogi ja rakendus ei tee võrgupäringuid.

## Litsents ja krediidid

Vaadake kataloogi LITSENTSID ja README.md jaotist 12.

---

Täiendava teabe, ekraanilõpe ja täieliku dokumentaatsiooni saamiseks [Kinnakeelne lihtsustatud lugemine](../../../README.md)

