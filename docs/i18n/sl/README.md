[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Vse-v-en delovni stol za oblikovanje zvoka

Popolnoma offline Windows zvočni procesor: vstavite katero koli avdio datoteko ali video soundtrack in jo oblikujte z drsniki ⁇ sprememba glasu, tempo, tonost, barva, prostor, normalizacija glasnosti ⁇ nato serijski izvoz.

## Značilnosti

- Vrstenje ±12 poltonov (±24 prek vhodnega zvoka), neodvisno krmiljenje tonusa/glasovega znaka, tempo 0,25× ⁇ 4× brez spremembe vrtenja
- 3-pasovni EQ, visoko/nizko prehodni filtri, ekscitator, stereo širina, kompresija glasu, odmev, refren, obrnitev, izginotje
- EBU R128 normalizacija glasnosti (-16 LUFS), omejevalnik (-0,95 dBFS), 13 vgrajenih nastavitev in prilagojene nastavitve
- Čakajoči red serij, uvoz mape, izvlečenje zvoka iz mp4/mov/mkv/webm/avi, prikaz valovne oblike in predogled 20 sekund
- Več kot 20 izhodnih formatov, nastavljiva bitna frekvenca/globina/vzorčna frekvenca/kanali, oznake metapodatkov, 6 poudarjenih tem; brez dostopa do omrežja

## Hitro začetek

Prenesite [release/SoundSmith.exe] ((release/SoundSmith.exe) (58.59 MB; SHA256 v README.md) in dvakrat kliknite.
Odložite datoteke → izberite prednastavljeno ali prilagodite drsnike → kliknite ▶ Predogled (20 s) → nastavite izhodno mapo / obliko → kliknite Začetek.
samopreverjanje brez glave: `SoundSmith.exe --selftest` (izstop 0 pri uspešnem izvodu; dodajanje `--report r.json` za poročilo JSON).

## Zahteve

Windows 10 / 11 64-bitni, ~ 250 MB prostega diska; brez namestitve Python, FFmpeg,.NET ali VC ++ runtime; internet ni potreben.

## Opombe

- Če se SmartScreen prikaže pri prvem zagonu, izberite Več informacij → V vsakem primeru zaženite. Repo izključuje 121-MB tools/ffmpeg.exe; exe-izdaja ga združuje.
- Konfiguracija je zapisana le v uporabniškem imeniku in aplikacija ne zahteva omrežja.

## Licenca in krediti

Glej imenik LICENSES in oddelek 12 README.md.

---

Za več podrobnosti, zaslone in celotno dokumentacijo glejte [Celotna preprosta kitajska README](../../../README.md)

