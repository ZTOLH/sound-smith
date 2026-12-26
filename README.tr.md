[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · **Türkçe** · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — Her Şeyi Bir Arada Ses Şekillendirme Tezgâhı

Tamamen çevrimdışı Windows ses işleyicisi: herhangi bir ses dosyasını veya video ses parçasını bırakın ve kaydırıcılarla şekillendirin — ses değişimi, tempo, perde, tını, mekân, ses şiddeti normalizasyonu — ardından toplu dışa aktarın. Statik FFmpeg ve Rubber Band R3 dahildir; Python veya çalışma ortamı kurulumu gerekmez.

## Ana Özellikler

- Perde ±12 yarım ton (girişle ±24), tını/ses karakteri için bağımsız formant kontrolü, perdeyi değiştirmeden tempo 0,25×–4×
- 3 bantlı EQ, yüksek/alçak geçiren filtreler, exciter, stereo genişliği, vokal sıkıştırma, yankı, koro, ters çevirme, fade in/out
- EBU R128 ses şiddeti normalizasyonu (-16 LUFS), sınırlayıcı (-0,95 dBFS), 13 yerleşik + özel ön ayar
- Toplu kuyruk, klasör içe aktarma, mp4/mov/mkv/webm/avi'den ses çıkarma, dalga formu görünümü ve 20 s önizleme
- 20+ çıktı biçimi, ayarlanabilir bit hızı/derinlik/örnekleme hızı/kanal, metadata etiketleri, 6 tema; sıfır ağ erişimi

## Hızlı Başlangıç

[release/SoundSmith.exe](release/SoundSmith.exe) dosyasını indirin (58,59 MB; SHA256 README.md içinde) ve çift tıklayın.
Dosyaları bırakın → ön ayar seçin veya kaydırıcıları ayarlayın → ▶ Preview (20 s) → çıktı klasörü/biçimini belirleyin → Start'a basın.
Arayüzsüz kendi kendini testi: `SoundSmith.exe --selftest` (başarıda exit 0; JSON rapor için `--report r.json` ekleyin).

## Sistem Gereksinimleri

Windows 10 / 11 64-bit, ~250 MB boş disk; Python, FFmpeg, .NET veya VC++ çalışma ortamı gerekmez; internet gerekmez.

## Notlar

- İlk açılışta SmartScreen çıkarsa More info → Run anyway seçin. Depo 121 MB'lık tools/ffmpeg.exe dosyasını içermez; sürüm exe'si onu paketler.
- Yapılandırma yalnızca kullanıcı dizini altına yazılır ve uygulama hiçbir ağ isteği yapmaz.

## Lisans ve Katkılar

LICENSES dizinine ve README.md'nin 12. bölümüne bakın.

---

Tüm ayrıntılar, ekran görüntüleri ve teknik notlar için bkz. [Tam Çince Belgeler](README.md)

