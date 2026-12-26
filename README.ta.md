[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · **தமிழ்** · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — அனைத்தையும் உள்ளடக்கிய ஒலி வடிவமைப்பு மேசை

முழுமையாக இணையற்ற Windows ஒலி செயலாக்கி: ஏதேனும் ஒலிக் கோப்பு அல்லது நிகழ்ப்பட ஒலிப்பாதையை விட்டு சாய்வுத்தண்டுகளால் வடிவமைக்கவும் — குரல் மாற்றம், வேகம், சுருதி, தொனி, இடம், ஒலி அளவு சீரமைப்பு — பிறகு தொகுத்து ஏற்றுமதி செய்யவும். நிலையான FFmpeg மற்றும் Rubber Band R3 உள்ளடக்கம்; Python அல்லது இயக்கச் சூழல் நிறுவல் தேவையில்லை.

## முக்கிய அம்சங்கள்

- சுருதி ±12 அரைத் தோன்கள் (உள்ளீடு வழியாக ±24), தொனி/குரல் தன்மைக்குத் தனி formant கட்டுப்பாடு, சுருதி மாறாமல் வேகம் 0.25×–4×
- 3-பட்டை EQ, உயர்/தாழ்-கடக்கும் வடிகட்டிகள், exciter, ஸ்டீரியோ அகலம், குரல் அழுத்தம், echo, chorus, reverse, fade in/out
- EBU R128 ஒலி அளவு சீரமைப்பு (-16 LUFS), வரம்பு (-0.95 dBFS), 13 உள்ளமை மற்றும் தனிப்பய முன்னமைவுகள்
- தொகுதி வரிசை, கோப்புறை இறக்குமதி, mp4/mov/mkv/webm/avi-லிருந்து ஒலி பிரித்தல், அலைவடிவக் காட்சி மற்றும் 20 s முன்னோட்டம்
- 20+ வெளியீட்டு வடிவங்கள், பிட்ரேட்/ஆழம்/மாதிரி வீதம்/சேனல்கள் மாற்றியமைக்கக்கூடியது, metadata குறியீடுகள், 6 தீம்கள்; வலையமைப்பு அணுகல் பூஜ்ஜியம்

## விரைவுத் தொடக்கம்

[release/SoundSmith.exe](release/SoundSmith.exe) பதிவிறக்கவும் (58.59 MB; SHA256 README.md-இல்) இருமுறை அழுத்தவும்.
கோப்புகளை விடவும் → முன்னமைவு தேர்ந்து சாய்வுத்தண்டுகளைச் சரிசெய்யவும் → ▶ Preview (20 s) → வெளியீட்டு கோப்புறை/வடிவம் → Start.
இடைமுகமற்ற சுய சோதனை: `SoundSmith.exe --selftest` (வெற்றியில் exit 0; JSON அறிக்கைக்கு `--report r.json` சேர்க்கவும்).

## கணினி தேவைகள்

Windows 10 / 11 64-பிட், ~250 MB இலவச வட்டு; Python, FFmpeg, .NET அல்லது VC++ இயக்கச் சூழல் தேவையில்லை; இணையம் தேவையில்லை.

## குறிப்புகள்

- முதல் தொடக்கத்தில் SmartScreen தோன்றினால் More info → Run anyway தேர்ந்தெடுக்கவும். களஞ்சியத்தில் 121 MB tools/ffmpeg.exe இல்லை; வெளியீட்டு exe-யில் உள்ளது.
- அமைப்புகள் பயனர் கோப்புறையின் கீழ் மட்டுமே எழுதப்படுகின்றன, பயன்பாடு எந்த வலைக் கோரிக்கையும் அனுப்பாது.

## உரிமம் & நன்றி

LICENSES கோப்புறையையும் README.md-யின் பிரிவு 12-யையும் காண்க.

---

முழு விவரங்கள், திரைச் சித்திரங்கள் மற்றும் தொழில்நுட்ப குறிப்புகளுக்கு பார்க்கவும் [முழு சீன ஆவணம்](README.md)

