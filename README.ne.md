[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · **नेपाली** · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — सर्व-एक अडियो आकार दिने वर्कबेन्च

Windows का लागि पूर्णतया अफलाइन अडियो प्रोसेसर: कुनै पनि अडियो फाइल वा भिडियो साउन्डट्र्याक राखी स्लाइडरले आकार दिनुहोस् — आवाज परिवर्तन, गति, पिच, टिम्बर, स्थान, लाउडनेस सामान्यीकरण — र ब्याचमा निर्यात गर्नुहोस्। स्थिर FFmpeg र Rubber Band R3 समावेश; Python वा रनटाइम इन्स्टल आवश्यक छैन।

## मुख्य विशेषताहरू

- पिच ±12 सेमिटोन (इनपुटद्वारा ±24), टिम्बर/आवाज चरित्रका लागि स्वतन्त्र formant नियन्त्रण, पिच नबदली गति 0,25×–4×
- 3-ब्यान्ड EQ, हाइ/लो-पास फिल्टर, exciter, स्टेरियो चौडाइ, भोकल कम्प्रेसन, इको, कोरस, रिभर्स, fade in/out
- EBU R128 लाउडनेस सामान्यीकरण (-16 LUFS), लिमिटर (-0,95 dBFS), 13 निर्मित प्रिसेट र कस्टम
- ब्याच क्यू, फोल्डर इम्पोर्ट, mp4/mov/mkv/webm/avi बाट अडियो निकासी, वेभफर्म प्रदर्शन र 20 s प्रिभ्यू
- 20+ आउटपुट ढाँचा, कन्फिगरयोग्य बिटरेट/गहिराइ/नमूना दर/च्यानल, मेटाडाटा ट्याग, 6 थिम; शून्य नेटवर्क पहुँच

## छिटो सुरुवात

[release/SoundSmith.exe](release/SoundSmith.exe) डाउनलोड गरी डबल-क्लिक गर्नुहोस् (58,59 MB; SHA256 README.md मा)।
फाइल राख्नुहोस् → प्रिसेट छान्नुहोस् वा स्लाइडर मिलाउनुहोस् → ▶ Preview (20 s) क्लिक → आउटपुट फोल्डर/ढाँचा तोक्नुहोस् → Start क्लिक गर्नुहोस्।
हेडलेस स्व-परीक्षण: `SoundSmith.exe --selftest` (सफलमा exit 0; JSON रिपोर्टका लागि `--report r.json` थप्नुहोस्)।

## प्रणाली आवश्यकताहरू

Windows 10 / 11 64-बिट, ~250 MB खुला डिस्क; Python, FFmpeg, .NET वा VC++ रनटाइम आवश्यक छैन; इन्टरनेट आवश्यक छैन।

## नोटहरू

- पहिलो पटक खोल्दा SmartScreen देखिएमा More info → Run anyway छान्नुहोस्। रिपोले 121 MB को tools/ffmpeg.exe समावेश गर्दैन; release exe मा समावेश छ।
- कन्फिगरेसन केवल प्रयोगकर्ता फोल्डरमुनि लेखिन्छ र एपले कुनै नेटवर्क अनुरोध गर्दैन।

## इजाजतपत्र र श्रेय

LICENSES फोल्डर र README.md को खण्ड 12 हेर्नुहोस्।

---

पूर्ण विवरण, स्क्रिनसट र प्राविधिक नोटहरूका लागि हेर्नुहोस् [पूर्ण चिनियाँ कागजात](README.md)

