[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Her Şeyi Bir Arada Ses Şekillendirme Tezgâhı

Tamamen çevrimdışı Windows ses işleyicisi: herhangi bir ses dosyasını veya video ses parçasını bırakın ve kaydırıcılarla şekillendirin — ses değişimi, tempo, perde, tını, mekân, ses şiddeti normalizasyonu — ardından toplu dışa aktarın. Statik FFmpeg ve Rubber Band R3 dahildir; Python veya çalışma ortamı kurulumu gerekmez.

## Ana Özellikler

- Perde ±12 yarım ton (girişle ±24), tını/ses karakteri için bağımsız formant kontrolü, perdeyi değiştirmeden tempo 0,25×–4×
- 3 bantlı EQ, yüksek/alçak geçiren filtreler, exciter, stereo genişliği, vokal sıkıştırma, yankı, koro, ters çevirme, fade in/out
- EBU R128 ses şiddeti normalizasyonu (-16 LUFS), sınırlayıcı (-0,95 dBFS), 13 yerleşik + özel ön ayar
- Toplu kuyruk, klasör içe aktarma, mp4/mov/mkv/webm/avi'den ses çıkarma, dalga formu görünümü ve 20 s önizleme
- 20+ çıktı biçimi, ayarlanabilir bit hızı/derinlik/örnekleme hızı/kanal, metadata etiketleri, 6 tema; sıfır ağ erişimi

## Hızlı Başlangıç

[release/SoundSmith.exe](../../../release/SoundSmith.exe) dosyasını indirin (58,59 MB; SHA256 README.md içinde) ve çift tıklayın.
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

Tüm ayrıntılar, ekran görüntüleri ve teknik notlar için bkz. [Tam Çince Belgeler](../../../README.md)

