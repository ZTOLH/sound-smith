[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · **ไทย** · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — โต๊ะทำงานปรับแต่งเสียงครบวงจร

โปรแกรมประมวลผลเสียง Windows แบบออฟไลน์ทั้งหมด วางไฟล์เสียงหรือแทร็กเสียงจากวิดีโอ แล้วปรับด้วยแถบเลื่อน — เปลี่ยนเสียง ความเร็ว ระดับเสียง โทนเสียง มิติ ปรับระดับความดัง — แล้วส่งออกเป็นชุด มี FFmpeg และ Rubber Band R3 แบบ static รวมอยู่ ไม่ต้องติดตั้ง Python หรือ runtime

## ฟีเจอร์หลัก

- ระดับเสียง ±12 เซมิโทน (±24 ผ่านอินพุต) ควบคุม formant แยกสำหรับโทน/ลักษณะเสียง ความเร็ว 0.25×–4× โดยไม่เปลี่ยนระดับเสียง
- EQ 3 แถบ ฟิลเตอร์ high/low-pass exciter ความกว้างสเตอริโอ บีบอัดเสียงร้อง สะท้อน chorus ย้อนกลับ fade in/out
- ปรับระดับความดัง EBU R128 (-16 LUFS) ลิมิเตอร์ (-0.95 dBFS) พรีเซตในตัว 13 แบบและพรีเซตที่กำหนดเอง
- คิวส่งออกเป็นชุด นำเข้าโฟลเดอร์ สกัดเสียงจาก mp4/mov/mkv/webm/avi แสดงคลื่นเสียงและพรีวิว 20 s
- รูปแบบส่งออก 20+ ปรับ bitrate/ความลึก/อัตราตัวอย่าง/ช่องสัญญาณ แท็ก metadata 6 ธีม ไม่เข้าถึงเครือข่ายเลย

## เริ่มต้นอย่างรวดเร็ว

ดาวน์โหลด [release/SoundSmith.exe](release/SoundSmith.exe) (58.59 MB; SHA256 ใน README.md) แล้วดับเบิลคลิก
วางไฟล์ → เลือกพรีเซตหรือปรับแถบเลื่อน → กด ▶ Preview (20 s) → ตั้งโฟลเดอร์/รูปแบบส่งออก → กด Start
ทดสอบเองแบบไม่มีหน้าต่าง: `SoundSmith.exe --selftest` (exit 0 เมื่อสำเร็จ เพิ่ม `--report r.json` สำหรับรายงาน JSON)

## ความต้องการของระบบ

Windows 10 / 11 64-bit พื้นที่ดิสก์ ~250 MB ไม่ต้องมี Python, FFmpeg, .NET หรือ VC++ runtime ไม่ต้องใช้อินเทอร์เน็ต

## ข้อควรระวัง

- หากขึ้น SmartScreen ตอนเปิดครั้งแรก เลือก More info → Run anyway รีโปไม่รวม tools/ffmpeg.exe (121 MB) ไฟล์รุ่น release รวมไว้แล้ว
- ค่า setting เขียนเฉพาะใต้โฟลเดอร์ผู้ใช้ และแอปไม่ส่งคำขอเครือข่ายใด ๆ

## ใบอนุญาตและเครดิต

ดูโฟลเดอร์ LICENSES และข้อ 12 ของ README.md

---

ดูรายละเอียด ภาพหน้าจอ และหมายเหตุทางเทคนิคได้ที่ [เอกสารภาษาจีนฉบับเต็ม](README.md)

