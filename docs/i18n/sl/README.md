[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — večnamensko orodje za oblikovanje zvoka

Zvočni procesor Windows v celoti brez povezave: spustite katero koli zvočno datoteko ali video zvočni zapis in ga oblikujte z drsniki – sprememba glasu, tempo, višina, tember, prostor, normalizacija glasnosti – nato paketni izvoz. Združuje statični FFmpeg in Rubber Band R3; namestitev Pythona ali izvajalnega okolja ni potrebna.

## Značilnosti

- Višina višine ±12 poltonov (±24 prek vhoda), neodvisen nadzor formant za tember/glasovni značaj, tempo 0,25×–4× brez spremembe višine
- 3-pasovni EQ, visoko/nizkoprepustni filtri, vzbujalnik, stereo širina, vokalna kompresija, odmev, refren, vzvratno, pojemanje/zmanjšanje
- Normalizacija glasnosti EBU R128 (-16 LUFS), omejevalnik (-0,95 dBFS), 13 vgrajenih prednastavitev in prednastavitev po meri
- Paketna čakalna vrsta, uvoz map, ekstrakcija zvoka iz mp4/mov/mkv/webm/avi, prikaz valovne oblike in 20 s predogled
- 20+ izhodnih formatov, nastavljiva bitna hitrost/globina/hitrost vzorčenja/kanalov, metapodatkovne oznake, 6 poudarjenih tem; ničelni dostop do omrežja

## Hitro začetek

Prenesite [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 v README.md) in dvokliknite.
Spustite datoteke → izberite prednastavitev ali prilagodite drsnike → kliknite ▶ Predogled (20 s) → nastavite izhodno mapo/format → kliknite Začni.
Brezglavi samotest: `SoundSmith.exe --selftest` (izhod 0 ob uspehu; dodajte `--report r.json` za poročilo JSON).

## Zahteve

Windows 10 / 11 64-bit, ~250 MB prostega diska; brez namestitve izvajalnega okolja Python, FFmpeg,.NET ali VC++; internet ni potreben.

## Opombe

- Če se ob prvem zagonu prikaže SmartScreen, izberite Več informacij → Vseeno zaženi. Repo izključuje 121 MB tools/ffmpeg.exe; izdaja exe ga združuje.
- Konfiguracija je zapisana samo pod uporabniškim imenikom in aplikacija ne postavlja omrežnih zahtev.

## Licenca in krediti

Oglejte si imenik LICENSES in razdelek 12 datoteke README.md.

---

Za več podrobnosti, zaslone in celotno dokumentacijo glejte [Celotna preprosta kitajska README](../../../README.md)

