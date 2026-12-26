[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ Vse v enem zvočni oblikovalni delovni stol

Popolnoma offline Windows audio procesor: vnesite vse zvočne datoteke ali video glasbeni trak in ga oblikujte s slezalniki ⁇ sprememba glasu, tempo, ritem, timbre, prostor, normalna glasnost ⁇ nato paketno izvoz.

## Značilnosti

- Vpišek ± 12 poltoni (± 24 prek vhodnega toka), neodvisna kontrola formantov za timbre/glasni znak, tempo 0,25× ⁇ 4× brez spremembe vpiška
- 3 razpona EQ, visoko/nizko prehodni filtri, vzburjalec, širina stereo, glasovna stiskanja, ekoh, zbor, obratno, izbleditev v/iz
- EBU R128 normalizacija glasnosti (-16 LUFS), omejevalec (-0,95 dBFS), 13 vgrajenih nastavitev in prilagojenih nastavitev
- Vključitev v vrsto, uvoz map, pridobivanje avdio iz mp4/mov/mkv/webm/avi, prikaz valovnih oblik in predizvajanje za 20 sekund
- 20+ izhodnih formatov, konfiguriranih bitnih frekvenc/dolžine/razmernic vzorcev/kanalov, oznake metapodatkov, 6 akcentnih tem; nulti dostop do omrežja

## Hitro začetek

Prenesite [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 v README.md) in dvojno kliknite.
Odložite datoteke → izberite nastavitev ali prilagodite slezalnike → kliknite ▶ Pregled (20 sek) → nastavite polnico/format izhoda → kliknite Začetek.
Samotnega testa brez glave: `SoundSmith.exe --selftest` (izhod 0 na uspeh; dodate `--report r.json` za poročilo JSON).

## Zahteve

Windows 10 / 11 64-bitni, ~ 250 MB brezplačni disk; ne Python, FFmpeg,.NET ali VC++ namestitev za tekoče čase; noben internet potreben.

## Opombe

- Če se SmartScreen prikaže pri prvem zagonu, izberite Več informacij → V vsakem primeru. repo izključuje 121 MB orodja/ffmpeg.exe; exe ga združuje.
- Konfiguracija je zapisana samo v imeniku uporabnikov in aplikacija ne zahteva omrežja.

## Licenca in krediti

Glej imenik LICENSE in oddelek 12 README.md.

---

Za več podrobnosti, zaslone in celotno dokumentacijo glejte [Celotna preprosta kitajska README](../../../README.md)

