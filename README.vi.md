[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · **Tiếng Việt** · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — Bàn làm việc định hình âm thanh toàn diện

Bộ xử lý âm thanh Windows hoàn toàn ngoại tuyến: thả tệp âm thanh hoặc nhạc nền video bất kỳ và chỉnh bằng thanh trượt — đổi giọng, tốc độ, cao độ, âm sắc, không gian, chuẩn hóa độ to — rồi xuất hàng loạt. Đính kèm FFmpeg và Rubber Band R3 tĩnh; không cần cài Python hay runtime.

## Tính năng chính

- Cao độ ±12 nửa tông (±24 qua đầu vào), điều khiển formant riêng cho âm sắc/giọng, tốc độ 0,25×–4× không đổi cao độ
- EQ 3 dải, bộ lọc high/low-pass, exciter, độ rộng stereo, nén giọng hát, vang, chorus, đảo ngược, fade in/out
- Chuẩn hóa độ to EBU R128 (-16 LUFS), bộ giới hạn (-0,95 dBFS), 13 cài đặt sẵn và cài đặt tùy chỉnh
- Hàng đợi xuất hàng loạt, nhập thư mục, tách âm từ mp4/mov/mkv/webm/avi, hiển thị dạng sóng và xem trước 20 s
- Hơn 20 định dạng đầu ra, tùy chỉnh bitrate/độ sâu/tần số lấy mẫu/kênh, thẻ siêu dữ liệu, 6 chủ đề; không truy cập mạng

## Bắt đầu nhanh

Tải [release/SoundSmith.exe](release/SoundSmith.exe) (58,59 MB; SHA256 trong README.md) và nhấp đúp.
Thả tệp → chọn cài đặt sẵn hoặc chỉnh thanh trượt → nhấn ▶ Preview (20 s) → đặt thư mục/định dạng đầu ra → nhấn Start.
Tự kiểm thử không giao diện: `SoundSmith.exe --selftest` (exit 0 nếu thành công; thêm `--report r.json` để có báo cáo JSON).

## Yêu cầu hệ thống

Windows 10 / 11 64-bit, ~250 MB đĩa trống; không cần Python, FFmpeg, .NET hay VC++ runtime; không cần internet.

## Lưu ý

- Nếu SmartScreen hiện khi chạy lần đầu, chọn More info → Run anyway. Kho không kèm tools/ffmpeg.exe (121 MB); tệp bản phát hành đã gộp sẵn.
- Cấu hình chỉ ghi trong thư mục người dùng và ứng dụng không gửi yêu cầu mạng nào.

## Giấy phép & Ghi công

Xem thư mục LICENSES và mục 12 của README.md.

---

Để xem chi tiết, ảnh chụp màn hình và ghi chú kỹ thuật, hãy xem [Tài liệu đầy đủ bằng tiếng Trung](README.md)

