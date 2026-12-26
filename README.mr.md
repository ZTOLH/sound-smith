[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · **मराठी** · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — सर्वसमावेशक ऑडियो शेपिंग वर्कबेंच

पूर्णपणे ऑफलाइन Windows ऑडियो प्रोसेसर: कोणतीही ऑडियो फाइल किंवा व्हिडिओ साउंडट्रॅक टाका व स्लाइडरने आकार द्या — व्हॉइस बदल, टेम्पो, पिच, टिम्बर, जागा, लाउडनेस नॉर्मलायझेशन — मग बॅचमध्ये निर्यात करा. स्थिर FFmpeg व Rubber Band R3 समाविष्ट; Python किंवा रनटाइम इन्स्टॉलची गरज नाही.

## मुख्य वैशिष्ट्ये

- पिच ±12 सेमीटोन (इनपुटने ±24), टिम्बर/व्हॉइस स्वभावासाठी स्वतंत्र फॉर्मंट नियंत्रण, पिच न बदलता टेम्पो 0.25×–4×
- 3-बँड EQ, हाय/लो-पास फिल्टर, एक्साइटर, स्टीरिओ रुंदी, व्होकल कंप्रेशन, इको, कोरस, रिव्हर्स, फेड इन/आउट
- EBU R128 लाउडनेस नॉर्मलायझेशन (-16 LUFS), लिमिटर (-0.95 dBFS), 13 अंतर्निहित व सानुकूल प्रीसेट
- बॅच क्यू, फोल्डर आयात, mp4/mov/mkv/webm/avi मधून ऑडियो काढणे, वेव्हफॉर्म व 20 s प्रिव्ह्यू
- 20+ आउटपुट स्वरूपे, कॉन्फिगर करता येणारे बिटरेट/खोली/सॅम्पल रेट/चॅनेल, मेटाडेटा टॅग, 6 थीम; शून्य नेटवर्क प्रवेश

## झटपट सुरुवात

[release/SoundSmith.exe](release/SoundSmith.exe) डाउनलोड करा (58.59 MB; SHA256 README.md मध्ये) व डबल-क्लिक करा.
फाइल्स टाका → प्रीसेट निवडा किंवा स्लाइडर समायोजित करा → ▶ Preview (20 s) → आउटपुट फोल्डर/स्वरूप ठरवा → Start दाबा.
हेडलेस स्व-चाचणी: `SoundSmith.exe --selftest` (यशस्वीरित्या exit 0; JSON अहवालासाठी `--report r.json` जोडा).

## सिस्टम आवश्यकता

Windows 10 / 11 64-बिट, ~250 MB मोकळी जागा; Python, FFmpeg, .NET किंवा VC++ रनटाइम आवश्यक नाही; इंटरनेट आवश्यक नाही.

## टिपा

- पहिल्या सुरुवातीला SmartScreen दिसल्यास More info → Run anyway निवडा. रेपोत 121 MB चा tools/ffmpeg.exe नाही; रिलीज exe मध्ये तो समाविष्ट आहे.
- कॉन्फिगरेशन फक्त वापरकर्ता निर्देशिकेत लिहिले जाते व अॅप कोणतीही नेटवर्क विनंती करत नाही.

## परवाना व श्रेय

LICENSES निर्देशिका व README.md चा विभाग 12 पहा.

---

संपूर्ण तपशील, स्क्रीनशॉट आणि तांत्रिक माहितीसाठी पहा [संपूर्ण चीनी दस्तऐवज](README.md)

