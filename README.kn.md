[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · **ಕನ್ನಡ** · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — ಸರ್ವಾಂಗೀಣ ಧ್ವನಿ ರೂಪಿಸುವ ಕಾರ್ಯಬೆಂಚ್

ಸಂಪೂರ್ಣ ಆಫ್‌ಲೈನ್ Windows ಧ್ವನಿ ಸಂಸ್ಕಾರಕ: ಯಾವುದೇ ಧ್ವನಿ ಫೈಲ್ ಅಥವಾ ವೀಡಿಯೊ ಧ್ವನಿಪಥ ಬಿಡಿ ಮತ್ತು ಸ್ಲೈಡರ್‌ಗಳಿಂದ ರೂಪಿಸಿ — ಧ್ವನಿ ಬದಲಾವಣೆ, ವೇಗ, ಪಿಚ್, ಸ್ವರಭಾವ, ಸ್ಥಳ, ಗಟ್ಟಿತನ ಸಮೀಕರಣ — ನಂತರ ಗುಂಪಾಗಿ ರಫ್ತು ಮಾಡಿ. ಸ್ಥಿರ FFmpeg ಮತ್ತು Rubber Band R3 ಸೇರಿವೆ; Python ಅಥವಾ runtime ಸ್ಥಾಪನೆ ಅಗತ್ಯವಿಲ್ಲ.

## ಪ್ರಮುಖ ವೈಶಿಷ್ಟ್ಯಗಳು

- ಪಿಚ್ ±12 ಸೆಮಿಟೋನ್ (ಒಳಿನೆಯಿಂದ ±24), ಸ್ವರಭಾವ/ಧ್ವನಿ ಸ್ವಭಾವಕ್ಕೆ ಪ್ರತ್ಯೇಕ formant ನಿಯಂತ್ರಣ, ಪಿಚ್ ಬದಲಾಗದೆ ವೇಗ 0.25×–4×
- 3-ಬ್ಯಾಂಡ್ EQ, ಹೆಚ್ಚು/ಕಡಿಮೆ-ಹಾದುಹೋಗುವ ಫಿಲ್ಟರ್, exciter, ಸ್ಟೀರಿಯೊ ಅಗಲ, ಗಾಯನ ಸಂಕೋಚನ, ಪ್ರತಿಧ್ವನಿ, ಕೋರಸ್, ಹಿಮ್ಮುಖ, fade in/out
- EBU R128 ಗಟ್ಟಿತನ ಸಮೀಕರಣ (-16 LUFS), ಮಿತಿಕಾರಕ (-0.95 dBFS), 13 ಅಂತರ್ನಿರ್ಮಿತ ಮತ್ತು ಕಸ್ಟಮ್ ಪ್ರೀಸೆಟ್
- ಗುಂಪು ಸರದಿ, ಫೋಲ್ಡರ್ ಆಮದು, mp4/mov/mkv/webm/avi ನಿಂದ ಧ್ವನಿ ಹೊರತೆಗೆಯುವುದು, ತರಂಗರೂಪ ಪ್ರದರ್ಶನ ಮತ್ತು 20 s ಮುನ್ನೋಟ
- 20+ ಫಲಿತಾಂಶ ಸ್ವರೂಪ, ಬಿಟ್‌ರೇಟ್/ಆಳ/ಮಾದರಿ ದರ/ಚ್ಯಾನಲ್ ಹೊಂದಾಣಿಕೆ, ಮೆಟಾಡೇಟಾ ಟ್ಯಾಗ್, 6 ಥೀಮ್; ಜಾಲ ಪ್ರವೇಶ ಶೂನ್ಯ

## ತ್ವರಿತ ಪ್ರಾರಂಭ

[release/SoundSmith.exe](release/SoundSmith.exe) ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ (58.59 MB; SHA256 README.md ನಲ್ಲಿ) ಡಬಲ್-ಕ್ಲಿಕ್ ಮಾಡಿ.
ಫೈಲ್‌ಗಳು ಬಿಡಿ → ಪ್ರೀಸೆಟ್ ಆಯ್ಕೆ ಅಥವಾ ಸ್ಲೈಡರ್ ಹೊಂದಿಸಿ → ▶ Preview (20 s) → ಫಲಿತಾಂಶ ಫೋಲ್ಡರ್/ಸ್ವರೂಪ → Start.
ಇಂಟರ್‌ಫೇಸ್ ಇಲ್ಲದೆ ಸ್ವ-ಪರೀಕ್ಷೆ: `SoundSmith.exe --selftest` (ಯಶಸ್ಸಿನಲ್ಲಿ exit 0; JSON ವರದಿಗೆ `--report r.json` ಸೇರಿಸಿ).

## ಸಿಸ್ಟಮ್ ಅವಶ್ಯಕತೆಗಳು

Windows 10 / 11 64-ಬಿಟ್, ~250 MB ಖಾಲಿ ಡಿಸ್ಕ್; Python, FFmpeg, .NET ಅಥವಾ VC++ runtime ಅಗತ್ಯವಿಲ್ಲ; ಇಂಟರ್ನೆಟ್ ಅಗತ್ಯವಿಲ್ಲ.

## ಟಿಪ್ಪಣಿಗಳು

- ಮೊದಲ ಪ್ರಾರಂಭದಲ್ಲಿ SmartScreen ಕಾಣಿಸಿದರೆ More info → Run anyway ಆಯ್ಕೆಮಾಡಿ. ರೆಪೋದಲ್ಲಿ 121 MB ಯ tools/ffmpeg.exe ಇಲ್ಲ; ಬಿಡುಗಡೆ exe ಅದನ್ನು ಸೇರಿಸಿದೆ.
- ಸಂರಚನೆ ಬಳಕೆದಾರರ ಫೋಲ್ಡರ್ ಅಡಿಯಲ್ಲಿ ಮಾತ್ರ ಬರೆಯಲಾಗುತ್ತದೆ ಮತ್ತು ಆ್ಯಪ್ ಯಾವುದೇ ಜಾಲ ವಿನಂತಿ ಕಳುಹಿಸುವುದಿಲ್ಲ.

## ಪರವಾನಗಿ ಮತ್ತು ಕೃತಜ್ಞತೆ

LICENSES ಫೋಲ್ಡರ್ ಮತ್ತು README.md ವಿಭಾಗ 12 ನೋಡಿ.

---

ಸಂಪೂರ್ಣ ವಿವರ, ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ಮತ್ತು ತಾಂತ್ರಿಕ ಟಿಪ್ಪಣಿಗಳಿಗಾಗಿ ನೋಡಿ [ಸಂಪೂರ್ಣ ಚೀನೀ ದಸ್ತಾವೇಜು](README.md)

