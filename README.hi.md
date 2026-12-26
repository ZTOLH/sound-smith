[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · **हिन्दी** · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — ऑल-इन-वन ऑडियो शेपिंग वर्कबेंच

पूर्णतः ऑफ़लाइन Windows ऑडियो प्रोसेसर: कोई भी ऑडियो फ़ाइल या वीडियो साउंडट्रैक ड्रॉप करें और स्लाइडर से आकार दें — वॉइस चेंज, टेम्पो, पिच, टिम्बर, स्पेस, लाउडनेस नॉर्मलाइज़ेशन — फिर बैच में निर्यात करें। स्थिर FFmpeg और Rubber Band R3 शामिल; Python या रनटाइम इंस्टॉल की आवश्यकता नहीं।

## मुख्य विशेषताएँ

- पिच ±12 सेमीटोन (इनपुट से ±24), टिम्बर/वॉइस चरित्र के लिए स्वतंत्र फ़ॉर्मैंट नियंत्रण, पिच बदले बिना टेम्पो 0.25×–4×
- 3-बैंड EQ, हाई/लो-पास फ़िल्टर, एक्साइटर, स्टीरियो चौड़ाई, वोकल कंप्रेशन, इको, कोरस, रिवर्स, फ़ेड इन/आउट
- EBU R128 लाउडनेस नॉर्मलाइज़ेशन (-16 LUFS), लिमिटर (-0.95 dBFS), 13 अंतर्निहित और कस्टम प्रीसेट
- बैच क्यू, फ़ोल्डर आयात, mp4/mov/mkv/webm/avi से ऑडियो निकालना, वेवफ़ॉर्म और 20 s प्रीव्यू
- 20+ आउटपुट प्रारूप, कॉन्फ़िगर बिटरेट/गहराई/सैंपल रेट/चैनल, मेटाडेटा टैग, 6 थीम; शून्य नेटवर्क एक्सेस

## त्वरित आरंभ

[release/SoundSmith.exe](release/SoundSmith.exe) डाउनलोड करें (58.59 MB; SHA256 README.md में) और डबल-क्लिक करें।
फ़ाइलें ड्रॉप करें → प्रीसेट चुनें या स्लाइडर समायोजित करें → ▶ Preview (20 s) → आउटपुट फ़ोल्डर/प्रारूप सैट करें → Start दबाएँ।
हेडलेस स्व-परीक्षण: `SoundSmith.exe --selftest` (सफलता पर exit 0; JSON रिपोर्ट के लिए `--report r.json` जोड़ें)।

## सिस्टम आवश्यकताएँ

Windows 10 / 11 64-बिट, ~250 MB खाली डिस्क; Python, FFmpeg, .NET या VC++ रनटाइम इंस्टॉल नहीं; इंटरनेट आवश्यक नहीं।

## नोट्स

- पहले लॉन्च पर SmartScreen दिखे तो More info → Run anyway चुनें। रेपो में 121 MB का tools/ffmpeg.exe शामिल नहीं है; रिलीज़ exe में यह बंडल है।
- कॉन्फ़िगरेशन केवल उपयोगकर्ता निर्देशिका में लिखा जाता है और ऐप कोई नेटवर्क अनुरोध नहीं करता।

## लाइसेंस और श्रेय

LICENSES निर्देशिका और README.md का अनुभाग 12 देखें।

---

पूर्ण विवरण, स्क्रीनशॉट और तकनीकी जानकारी के लिए देखें [पूर्ण चीनी दस्तावेज़](README.md)

