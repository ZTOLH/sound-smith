[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Allt-í-einn hljóðmótunarvinnubekkur

Alveg ótengdur Windows hljóðgjörvi: Slepptu hvaða hljóðskrá sem er eða myndbandshljóðrás sem er og mótaðu það með rennibrautum - raddbreytingum, takti, tónhæð, tónhljómi, bili, eðlilegri hljóðstyrk - síðan hópútflutningi. Knippi truflanir FFmpeg og Rubber Band R3; engin Python eða keyrsluuppsetning þarf.

## Líkleikar

- Tónhæð ±12 hálftónar (±24 í gegnum inntak), sjálfstæð formantstýring fyrir tónhljóm/raddstaf, taktur 0,25×–4× án tónhæðarbreytingar
- 3-banda EQ, há-/lágrásarsíur, örvandi, hljómtæki breidd, raddþjöppun, bergmál, kór, afturábak, inn/út
- EBU R128 hljóðstyrksstilling (-16 LUFS), takmörkun (-0,95 dBFS), 13 innbyggðar forstillingar auk sérsniðinna forstillinga
- Hópröð, möppuinnflutningur, hljóðútdráttur frá mp4/mov/mkv/webm/avi, bylgjuformsskjár og 20 s forskoðun
- 20+ úttakssnið, stillanleg bitahraði/dýpt/sýnishraða/rásir, lýsigagnamerki, 6 hreimþemu; núll netaðgangur

## Hraða byrjun

Sæktu [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 í README.md) og tvísmelltu.
Slepptu skrám → veldu forstillingu eða stilltu renna → smelltu á ▶ Forskoðun (20 s) → stilltu úttaksmöppu/sniði → smelltu á Start.
Höfuðlaus sjálfspróf: `SoundSmith.exe --selftest` (hættu 0 við árangur; bættu við `--report r.json` fyrir JSON skýrslu).

## Þörf

Windows 10 / 11 64-bita, ~250 MB laus diskur; engin Python, FFmpeg,.NET eða VC++ keyrsluuppsetning; ekkert internet krafist.

## Viðskiptablaði

- Ef SmartScreen birtist við fyrstu ræsingu skaltu velja Meira upplýsingar → Keyra samt. Afgreiðslan útilokar 121 MB verkfærin/ffmpeg.exe; útgáfu exe pakkar það.
- Stillingar eru aðeins skrifaðar undir notendaskránni og appið gerir engar netbeiðnir.

## Leyfingar og lán

Sjá LICENSES skrána og kafla 12 af README.md.

---

Til að fá nánari upplýsingar, skjáskot og fullri heimildir sjá [Fullur einfaldur kínverski README](../../../README.md)

