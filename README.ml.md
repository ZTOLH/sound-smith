[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · **മലയാളം** · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — സമഗ്ര ഓഡിയോ രൂപപ്പെടുത്തൽ വർക്ക്ബെഞ്ച്

Windows-യ്ക്കുള്ള പൂർണ്ണമായും ഓഫ്ലൈൻ ഓഡിയോ പ്രൊസസർ: ഏതെങ്കിലും ഓഡിയോ ഫയലോ വീഡിയോ soundtrack-ഉം ഇട്ട് സ്ലൈഡറുകൾ ഉപയോഗിച്ച് രൂപപ്പെടുത്തുക — ശബ്ദ മാറ്റം, ടെംപോ, പിച്ച്, ടിംബ്രെ, സ്ഥലം, ലൗഡ്നസ് നോർമലൈസേഷൻ — തുടർന്ന് ബാച്ചായി എക്സ്പോർട്ട് ചെയ്യുക. സ്റ്റാറ്റിക് FFmpeg, Rubber Band R3 എന്നിവ ഉൾപ്പെടുന്നു; Python-ഓ റൺടൈം ഇൻസ്റ്റലേഷനോ ആവശ്യമില്ല.

## പ്രധാന സവിശേഷതകൾ

- പിച്ച് ±12 സെമിറ്റോൺ (±24 ഇൻപുട്ട് വഴി), ടിംബ്രെ/ശബ്ദ സ്വഭാവത്തിന് സ്വതന്ത്ര formant നിയന്ത്രണം, പിച്ച് മാറാതെ ടെംപോ 0,25×–4×
- 3-ബാൻഡ് EQ, ഹൈ/ലോ-പാസ് ഫിൽട്ടറുകൾ, exciter, സ്റ്റീരിയോ വീതി, വോക്കൽ കംപ്രഷൻ, എക്കോ, കോറസ്, റിവേഴ്സ്, fade in/out
- EBU R128 ലൗഡ്നസ് നോർമലൈസേഷൻ (-16 LUFS), ലിമിറ്റർ (-0,95 dBFS), 13 അന്തർനിർമ്മിത പ്രീസെറ്റുകളും ഇഷ്ടാനുസൃതവും
- ബാച്ച് ക്യൂ, ഫോൾഡർ ഇമ്പോർട്ട്, mp4/mov/mkv/webm/avi-ൽ നിന്ന് ഓഡിയോ എക്സ്ട്രാക്ഷൻ, വേവ്ഫോം പ്രദർശനം, 20 s പ്രിവ്യൂ
- 20+ ഔട്ട്പുട്ട് ഫോർമാറ്റുകൾ, ക്രമീകരിക്കാവുന്ന bitrate/ഡെപ്ത്/സാമ്പിൾ റേറ്റ്/ചാനലുകൾ, മെറ്റാഡാറ്റ ടാഗുകൾ, 6 തീം; നെറ്റ്വർക്ക് ആക്സസ് ഇല്ല

## വേഗത്തിലുള്ള തുടക്കം

[release/SoundSmith.exe](release/SoundSmith.exe) ഡൗൺലോഡ് ചെയ്ത് ഇരട്ട ക്ലിക്ക് ചെയ്യുക (58,59 MB; SHA256 README.md-ൽ).
ഫയലുകൾ ഇടുക → പ്രീസെറ്റ് തിരഞ്ഞെടുക്കുകയോ സ്ലൈഡറുകൾ ക്രമീകരിക്കുകയോ ചെയ്യുക → ▶ Preview (20 s) ക്ലിക്ക് → ഔട്ട്പുട്ട് ഫോൾഡർ/ഫോർമാറ്റ് നിശ്ചയിക്കുക → Start ക്ലിക്ക്.
ഹെഡ്ലെസ് സെൽഫ് ടെസ്റ്റ്: `SoundSmith.exe --selftest` (വിജയിച്ചാൽ exit 0; JSON റിപ്പോർട്ടിന് `--report r.json` ചേർക്കുക).

## സിസ്റ്റം ആവശ്യകതകൾ

Windows 10 / 11 64-ബിറ്റ്, ~250 MB ഫ്രീ ഡിസ്ക്; Python, FFmpeg, .NET, VC++ റൺടൈം ഇൻസ്റ്റലേഷൻ ഇല്ല; ഇന്റർനെറ്റ് ആവശ്യമില്ല.

## കുറിപ്പുകൾ

- ആദ്യ തവണ തുറക്കുമ്പോൾ SmartScreen ദൃശ്യമായാൽ More info → Run anyway തിരഞ്ഞെടുക്കുക. 121 MB-യുള്ള tools/ffmpeg.exe റിപ്പോയിൽ ഇല്ല; release exe-യിൽ ഉൾപ്പെടുന്നു.
- ക്രമീകരണങ്ങൾ ഉപയോക്തൃ ഫോൾഡറിന് കീഴിൽ മാത്രം എഴുതപ്പെടുന്നു, കൂടാതെ ആപ്പ് നെറ്റ്വർക്ക് അഭ്യർത്ഥനകൾ നടത്തുന്നുമില്ല.

## ലൈസൻസും അംഗീകാരവും

LICENSES ഫോൾഡറും README.md-യിലെ വിഭാഗം 12-ം കാണുക.

---

പൂർണ്ണ വിവരങ്ങൾ, സ്ക്രീൻഷോട്ടുകൾ, സാങ്കേതിക കുറിപ്പുകൾ എന്നിവയ്ക്കായി കാണുക [പൂർണ്ണ ചൈനീസ് ഡോക്യുമെന്റേഷൻ](README.md)

