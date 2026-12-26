[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Monipuolinen äänenmuokkauspöytä

Täysin offline-ääniprosessori Windowsille: pudota mikä tahansa äänitiedosto tai videon ääniraita sisään ja muokkaa liukusäätimillä — äänimuutos, tempo, sävelkorkeus, sointi, tila, äänenvoimakkuuden normalisointi — ja vie sitten eränä. Sisältää staattisen FFmpegin ja Rubber Band R3:n; ei vaadi Pythonia tai ajonaikaista asennusta.

## Pääominaisuudet

- Sävelkorkeus ±12 puolisävelaskelta (±24 syötöllä), riippumaton formanttisäätö soinnin/äännen luonteelle, tempo 0,25×–4× ilman sävelkorkeuden muutosta
- 3-kaistainen EQ, ylä-/alapäästösuodattimet, exciter, stereoleveys, laulun kompressio, kaiku, chorus, käänteinen toisto, fade in/out
- EBU R128 -voimakkuuden normalisointi (-16 LUFS), limiter (-0,95 dBFS), 13 sisäänrakennettua esiasetusta sekä omia
- Eräjono, kansion tuonti, äänen erotus muodoista mp4/mov/mkv/webm/avi, aaltomuodonäyttö ja 20 s esikuuntelu
- 20+ lähtömuotoa, säädettävä bittinopeus/syvyys/näytetaajuus/kanavat, metatietotagit, 6 teemaa; ei lainkaan verkkoliikennettä

## Pikakäynnistys

Lataa [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 README.md:ssä) ja kaksoisklikkaa.
Pudota tiedostot → valitse esiasetus tai säädä liukusäätimiä → klikkaa ▶ Preview (20 s) → aseta lähtökansio/muoto → klikkaa Start.
Ilman käyttöliittymää ajettava itsetesti: `SoundSmith.exe --selftest` (paluukoodi 0 onnistuessa; lisää `--report r.json` JSON-raporttiin).

## Järjestelmävaatimukset

Windows 10 / 11 64-bittinen, ~250 MB vapaata levytilaa; ei Pythonia, FFmpegiä, .NET:iä tai VC++-ajonaikaa; ei internetiä.

## Huomautukset

- Jos SmartScreen ilmestyy ensimmäisellä käynnistyksellä, valitse Lisätietoja → Suorita silti. Repositorio ei sisällä 121 MB:n tools/ffmpeg.exe-tiedostoa; julkaisuversio sisältää sen.
- Asetukset kirjoitetaan vain käyttäjän kansioon eikä sovellus tee verkkopyyntöjä.

## Lisenssi ja kiitokset

Katso LICENSES-kansio ja README.md:n osio 12.

---

Kaikki yksityiskohdat, kuvakaappaukset ja tekniset muistiinpanot löytyvät tiedostosta [Täydellinen kiinankielinen dokumentaatio](../../../README.md)

