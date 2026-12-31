[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — viss vienā audio veidošanas darbgalds

Pilnībā bezsaistes Windows audio procesors: ielieciet jebkuru audio failu vai video skaņu celiņu un veidojiet to ar slīdņiem — balss maiņa, temps, tonis, tembrs, atstarpe, skaļuma normalizēšana — pēc tam eksportējiet pakešu. Statiskās FFmpeg un gumijas joslas R3 komplekti; nav nepieciešama Python vai izpildlaika instalēšana.

## Īpaši

- Augstums ±12 pustoņi (±24 caur ievadi), neatkarīga formantu vadība tembram/balss raksturam, temps 0,25×–4× bez augstuma maiņas
- 3 joslu EQ, augstas/zemas caurlaidības filtri, ierosinātājs, stereo platums, balss kompresija, atbalss, koris, reverss, izbalēšana
- EBU R128 skaļuma normalizēšana (-16 LUFS), ierobežotājs (-0,95 dBFS), 13 iebūvēti sākotnējie iestatījumi un pielāgoti iestatījumi
- Pakešu rinda, mapju importēšana, audio izvilkšana no mp4/mov/mkv/webm/avi, viļņu formas displejs un 20 s priekšskatījums
- 20+ izvades formāti, konfigurējams bitu pārraides ātrums/dziļums/iztveršanas ātrums/kanāli, metadatu tagi, 6 akcentu motīvi; nulles piekļuve tīklam

## Spiediet ātri

Lejupielādējiet [release/SoundSmith.exe] (release/SoundSmith.exe) (58,59 MB; SHA256 failā README.md) un veiciet dubultklikšķi.
Nomest failus → izvēlieties sākotnējo iestatījumu vai pielāgojiet slīdņus → noklikšķiniet uz ▶ Priekšskatījums (20 s) → iestatīt izvades mapi/formātu → noklikšķiniet uz Sākt.
Pašpārbaude bez galvas: `SoundSmith.exe --selftest` (iziet no 0, ja ir veiksmīga; pievienojiet `--report r.json`, lai iegūtu JSON ziņojumu).

## Prasības

Windows 10/11 64 bitu, ~250 MB brīvs disks; nav Python, FFmpeg,.NET vai VC++ izpildlaika instalēšanas; nav nepieciešams internets.

## Piezīmes

- Ja SmartScreen parādās pirmajā palaišanas reizē, izvēlieties Papildinformācija → Palaist tik un tā. Repo neietver 121 MB rīkus/ffmpeg.exe; izlaidums exe to sagrupē.
- Konfigurācija tiek ierakstīta tikai lietotāja direktorijā, un lietotne neveic tīkla pieprasījumus.

## Licences & Kredīti

Skatiet direktoriju LICENCES un README.md 12. sadaļu.

---

Vairāk informācijas, ekrāna attēlus un pilnu dokumentāciju [Vispārējais vienkāršots ķīniešu skaitlis](../../../README.md)

