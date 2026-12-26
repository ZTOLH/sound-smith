[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · **Suomi** · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — Monipuolinen äänenmuokkauspöytä

Täysin offline-ääniprosessori Windowsille: pudota mikä tahansa äänitiedosto tai videon ääniraita sisään ja muokkaa liukusäätimillä — äänimuutos, tempo, sävelkorkeus, sointi, tila, äänenvoimakkuuden normalisointi — ja vie sitten eränä. Sisältää staattisen FFmpegin ja Rubber Band R3:n; ei vaadi Pythonia tai ajonaikaista asennusta.

## Pääominaisuudet

- Sävelkorkeus ±12 puolisävelaskelta (±24 syötöllä), riippumaton formanttisäätö soinnin/äännen luonteelle, tempo 0,25×–4× ilman sävelkorkeuden muutosta
- 3-kaistainen EQ, ylä-/alapäästösuodattimet, exciter, stereoleveys, laulun kompressio, kaiku, chorus, käänteinen toisto, fade in/out
- EBU R128 -voimakkuuden normalisointi (-16 LUFS), limiter (-0,95 dBFS), 13 sisäänrakennettua esiasetusta sekä omia
- Eräjono, kansion tuonti, äänen erotus muodoista mp4/mov/mkv/webm/avi, aaltomuodonäyttö ja 20 s esikuuntelu
- 20+ lähtömuotoa, säädettävä bittinopeus/syvyys/näytetaajuus/kanavat, metatietotagit, 6 teemaa; ei lainkaan verkkoliikennettä

## Pikakäynnistys

Lataa [release/SoundSmith.exe](release/SoundSmith.exe) (58,59 MB; SHA256 README.md:ssä) ja kaksoisklikkaa.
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

Kaikki yksityiskohdat, kuvakaappaukset ja tekniset muistiinpanot löytyvät tiedostosta [Täydellinen kiinankielinen dokumentaatio](README.md)

