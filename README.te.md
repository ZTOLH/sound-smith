[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · **తెలుగు** · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — సమగ్ర ఆడియో షేపింగ్ వర్క్‍బెంచ్

పూర్తిగా ఆఫ్‍లైన్ Windows ఆడియో ప్రాసెసర్: ఏదైనా ఆడియో ఫైల్ లేదా వీడియో సౌండ్‍ట్రాక్ వేసి స్లైడర్లతో మార్చండి — గొంతు మార్పు, వేగం, పిచ్, టింబర్, స్థలం, లౌడ్‍నెస్ నార్మలైజేషన్ — తర్వాత బ్యాచ్‍గా ఎక్స్‍పోర్ట్ చేయండి. స్టాటిక్ FFmpeg, Rubber Band R3 కలిపి ఉన్నాయి; Python లేదా రన్‍టైమ్ ఇన్‍స్టాల్ అవసరం లేదు.

## ముఖ్య లక్షణాలు

- పిచ్ ±12 సెమీటోన్లు (ఇన్‍పుట్‍తో ±24), టింబర్/గొంతు స్వభావానికి ప్రత్యేక ఫార్మెంట్ నియంత్రణ, పిచ్ మార్చకుండా వేగం 0.25×–4×
- 3-బ్యాండ్ EQ, హై/లో-పాస్ ఫిల్టర్లు, ఎక్సైటర్, స్టీరియో వెడల్పు, వోకల్ కంప్రెషన్, ఎకో, కోరస్, రివర్స్, ఫేడ్ ఇన్/అవుట్
- EBU R128 లౌడ్‍నెస్ నార్మలైజేషన్ (-16 LUFS), లిమిటర్ (-0.95 dBFS), 13 అంతర్నిర్మిత, కస్టమ్ ప్రీసెట్లు
- బ్యాచ్ క్యూ, ఫోల్డర్ ఇంపోర్ట్, mp4/mov/mkv/webm/avi నుండి ఆడియో వేర్పరచడం, వేవ్‍ఫార్మ్, 20 s ప్రివ్యూ
- 20+ అవుట్‍పుట్ ఫార్మాట్లు, బిట్‍రేట్/లోతు/స్యాంపుల్ రేట్/ఛానళ్లు సర్దుబాటు, మెటాడేటా ట్యాగ్లు, 6 థీమ్‍లు; నెట్‍వర్క్ అక్సెస్ శూన్యం

## త్వరిత ప్రారంభం

[release/SoundSmith.exe](release/SoundSmith.exe) డౌన్‍లోడ్ చేయండి (58.59 MB; SHA256 README.md లో) మరియు డబుల్-క్లిక్ చేయండి.
ఫైళ్లు వేయండి → ప్రీసెట్ ఎంచుకోండి లేదా స్లైడర్లు సర్దండి → ▶ Preview (20 s) → అవుట్‍పుట్ ఫోల్డర్/ఫార్మాట్ సెట్ చేయండి → Start నొక్కండి.
హెడ్‍లెస్ సెల్ఫ్-టెస్ట్: `SoundSmith.exe --selftest` (విజయంపై exit 0; JSON నివేదికకు `--report r.json` జోడించండి).

## సిస్టమ్ అవసరాలు

Windows 10 / 11 64-బిట్, ~250 MB ఖాళీ డిస్క్; Python, FFmpeg, .NET లేదా VC++ రన్‍టైమ్ అవసరం లేదు; ఇంటర్నెట్ అవసరం లేదు.

## గమనికలు

- మొదటి ప్రారంభంలో SmartScreen కనిపిస్తే More info → Run anyway ఎంచుకోండి. రెపోలో 121 MB tools/ffmpeg.exe లేదు; రిలీజ్ exe లో అది కలిపి ఉంది.
- కాన్ఫిగరేషన్ కేవలం యూజర్ డైరెక్టరీలో రాయబడుతుంది, యాప్ ఏ నెట్‍వర్క్ అభ్యర్థనా పంపదు.

## లైసెన్స్ & కృతజ్ఞతలు

LICENSES డైరెక్టరీ, README.md లోని సెక్షన్ 12 చూడండి.

---

పూర్తి వివరాలు, స్క్రీన్‌షాట్లు మరియు సాంకేతిక గమనికల కోసం చూడండి [పూర్తి చైనీస్ డాక్యుమెంటేషన్](README.md)

