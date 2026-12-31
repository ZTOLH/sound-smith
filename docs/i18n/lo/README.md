[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — All-in-One Audio Shaping Workbench

ໂປເຊດເຊີສຽງ Windows ແບບອອບໄລນ໌ແບບເຕັມຮູບແບບ: ວາງໄຟລ໌ສຽງ ຫຼືເພງສຽງວິດີໂອ ແລະຈັດຮູບມັນດ້ວຍຕົວເລື່ອນ — ການປ່ຽນແປງສຽງ, tempo, pitch, timbre, space, loudness normalization — ຈາກນັ້ນ batch-export. Bundles static FFmpeg ແລະແຖບຢາງ R3; ບໍ່ຈໍາເປັນຕ້ອງຕິດຕັ້ງ Python ຫຼື runtime.

## ຄຸນລັກສະນະ

- Pitch ±12 semitones (±24 ຜ່ານ​ການ​ປ້ອນ​ຂໍ້​ມູນ​)​, ການ​ຄວບ​ຄຸມ​ຮູບ​ແບບ​ເອ​ກະ​ລາດ​ສໍາ​ລັບ​ຕົວ​ອັກ​ສອນ timbre / ສຽງ​, tempo 0.25×–4× ໂດຍ​ບໍ່​ມີ​ການ​ປ່ຽນ​ແປງ pitch
- 3-band EQ, ການກັ່ນຕອງສູງ / ຕ່ໍາຜ່ານ, exciter, width stereo, compression vocal, echo, chorus, reverse, fade in/out
- EBU R128 ການປົກກະຕິສຽງດັງ (-16 LUFS), ຜູ້ຈໍາກັດ (-0.95 dBFS), 13 ຊຸດທີ່ຕັ້ງໄວ້ລ່ວງ ຫນ້າ ແລະຊຸດທີ່ຕັ້ງຄ່າເອງ
- ແຖວຊຸດ, ການນໍາເຂົ້າໂຟນເດີ, ການສະກັດເອົາສຽງຈາກ mp4/mov/mkv/webm/avi, ການສະແດງຮູບແບບຄື້ນແລະການເບິ່ງລ່ວງ ຫນ້າ 20 ວິນາທີ
- ຮູບແບບຜົນຜະລິດ 20+, bitrate / ຄວາມເລິກ / ອັດຕາການເກັບຕົວຢ່າງ / ຊ່ອງທາງທີ່ສາມາດຕັ້ງຄ່າໄດ້, ເຄື່ອງ ຫມາຍ metadata, ຫົວຂໍ້ 6 accent; ການເຂົ້າເຖິງເຄືອຂ່າຍ 0

## ເລີ່ມຕົ້ນໄວ

ດາວໂຫລດ [release/SoundSmith.exe] ((release/SoundSmith.exe) (58.59 MB; SHA256 ໃນ README.md) ແລະຄລິກສອງຄັ້ງ.
Drop files → ເລືອກ preset ຫຼືປັບ sliders → ຄລິກ ▶ Preview (20 s) → ຕັ້ງໂຟນເດີ / ຮູບແບບຜົນຜະລິດ → ຄລິບ Start.
ການທົດສອບດ້ວຍຕົນເອງໂດຍບໍ່ມີຫົວ: `SoundSmith.exe --selftest` (ອອກຈາກ 0 ເມື່ອປະສົບຜົນ ສໍາ ເລັດ; ເພີ່ມ `--report r.json` ສໍາ ລັບບົດລາຍງານ JSON).

## ຄວາມຕ້ອງການ

Windows 10 / 11 64-bit, ~ 250 MB free disk; ບໍ່ມີການຕິດຕັ້ງ Python, FFmpeg,.NET ຫຼື VC ++ runtime; ບໍ່ຕ້ອງການອິນເຕີເນັດ.

## ບັນທຶກ

- ຖ້າ SmartScreen ປາກົດຂຶ້ນໃນຄັ້ງທໍາອິດ, ເລືອກ More info → Run anyway. The repo excludes the 121 MB tools/ffmpeg.exe; the release exe bundles it.
- ການຕັ້ງຄ່າຖືກຂຽນໄວ້ພຽງແຕ່ພາຍໃຕ້ປື້ມບັນທຶກຜູ້ໃຊ້ແລະແອັບ makes ບໍ່ໄດ້ເຮັດ ຄໍາ ຮ້ອງຂໍເຄືອຂ່າຍ.

## ໃບອະນຸຍາດ & ກູ້ຢືມ

ເບິ່ງປື້ມບັນທຶກ LICENSES ແລະພາກ 12 ຂອງ README.md.

---

ສໍາລັບລາຍລະອຽດເພີ່ມເຕີມ, ຮູບພາບຈໍແລະເອກະສານທີ່ເຕັມໄປດ້ວຍ, ເບິ່ງ [README ຈີນທີ່ງ່າຍດາຍເຕັມ](../../../README.md)

