[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · **Magyar** · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — Mindenes hangformáló munkapad

Teljesen offline Windows-hangfeldolgozó: húzzon be bármely hangfájlt vagy videóhangsávot, és alakítsa csúszkákkal — hangváltás, tempó, hangmagasság, tónus, tér, hangerő-normalizálás — majd exportálja kötegben. Statikus FFmpeg-et és Rubber Band R3-at tartalmaz; nincs szükség Pythonra vagy futási környezet telepítésére.

## Fő funkciók

- Hangmagasság ±12 félhang (±24 bevitelivel), független formánsszabályozás a tónus/hangkarakterhez, tempó 0,25×–4× hangmagasság-változtatás nélkül
- 3-sávos EQ, magas/alacsony áteresztő szűrők, exciter, sztereó szélesség, énektömörítés, visszhang, chorus, fordított lejátszás, fade in/out
- EBU R128 hangerő-normalizálás (-16 LUFS), limiter (-0,95 dBFS), 13 beépített előbeállítás és saját előbeállítások
- Kötegsor, mappabehúzás, hangkinyerés mp4/mov/mkv/webm/avi fájlokból, hullámforma-megjelenítés és 20 s előnézet
- 20+ kimeneti formátum, állítható bitráta/mélység/mintavételi frekvencia/csatornák, metaadat-címkék, 6 téma; nulla hálózati hozzáférés

## Gyors indítás

Töltse le a [release/SoundSmith.exe](release/SoundSmith.exe) fájlt (58,59 MB; SHA256 a README.md-ben), és kattintson duplán.
Húzzon be fájlokat → válasszon előbeállítást vagy állítsa a csúszkákat → kattintson a ▶ Preview (20 s) gombra → állítsa be a kimeneti mappát/formátumot → kattintson a Start ra.
Fej nélküli önteszt: `SoundSmith.exe --selftest` (0 kilépési kód siker esetén; adja hozzá a `--report r.json` kapcsolót a JSON-jelentéshez).

## Rendszerkövetelmények

Windows 10 / 11 64 bit, ~250 MB szabad lemez; nincs Python, FFmpeg, .NET vagy VC++ runtime; nincs internetigény.

## Megjegyzések

- Ha az első indításkor megjelenik a SmartScreen, válassza a További információ → Futtatás mindenképpen lehetőséget. A tároló nem tartalmazza a 121 MB-os tools/ffmpeg.exe fájlt; a kiadási exe igen.
- A beállítások csak a felhasználói mappa alá íródnak, és az alkalmazás nem indít hálózati kéréseket.

## Licenc és köszönetnyilvánítás

Lásd a LICENSES mappát és a README.md 12. szakaszát.

---

A részletekért, képernyőképekért és műszaki megjegyzésekért lásd [Teljes kínai dokumentáció](README.md)

