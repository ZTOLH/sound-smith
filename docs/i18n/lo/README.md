[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith ⁇ All-in-One Audio Shaping Workbench

ເຄື່ອງປະມວນຜົນສຽງ Windows ທີ່ບໍ່ມີການໃຊ້ງານ: ລົງໄຟລ໌ສຽງຫລືສາຍສຽງວິດີໂອໃດໆແລະຮູບຮ່າງມັນດ້ວຍ sliders ⁇ ການປ່ຽນແປງສຽງ, ອັດຕາການຊົມ, ສຽງ, timbre, ສະ ຫນາມ, ຄວາມເປັນປົກກະຕິຂອງຄວາມຮັງແຮງ ⁇ ຫຼັງຈາກນັ້ນສົ່ງອອກຊຸດ. Bundles FFmpeg static ແລະ Rubber Band R3; ບໍ່ມີ Python ຫຼືການຕິດຕັ້ງ runtime ຈໍາ ເປັນ.

## ຄຸນລັກສະນະ

- ປິດທ໌ ±12 semitones (±24 ຜ່ານການເຂົ້າ), ການຄວບຄຸມຕົວແທນເອກະລາດ ສໍາ ລັບຕົວອັກສອນ timbre / ສຽງ, tempo 0.25 × ⁇ 4× ໂດຍບໍ່ມີການປ່ຽນແປງ pitch
- EQ 3 band, ເຄື່ອງກັ່ນຕອງສູງ / ຕໍ່າຜ່ານ, exciter, ຄວາມກວ້າງຂອງສຽງສະເຕີຣີໂອ, ການກົດດັນສຽງ, echo, chorus, reverse, fade in/out
- EBU R128 ຄວາມແຮງດັນ normalization (-16 LUFS), limiter (-0.95 dBFS), 13 pre-set ພາຍໃນ custom presets
- ການລໍາດັບຊຸດ, ການ ນໍາ ເຂົ້າແຟ້ມ, ການດຶງສຽງຈາກ mp4/mov/mkv/webm/avi, ຫນ້າ ຈໍແບບ waveform ແລະການເບິ່ງກ່ອນ 20 ຊວ
- ຮູບແບບການອອກ 20+ ຮູບແບບ, ອັດຕາແລກປ່ຽນ Bitrate / ຄວາມເລິກ / ອັດຕາຕົວຢ່າງ / ຊ່ອງທາງ, ແບັດຂໍ້ມູນ metadata, ຫົວຂໍ້ 6 ຈຸດເດັ່ນ; ການເຂົ້າເຖິງເຄືອຂ່າຍ zero

## ເລີ່ມຕົ້ນໄວ

ດາວໂຫລດ [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 ໃນ README.md) ແລະກົດສອງຄັ້ງ.
Drop files → ເລືອກຕັ້ງລ່ວງ ຫນ້າ ຫຼືປັບ sliders → ກົດ ▶ Preview (20 s) → ຕັ້ງການອອກ folder / ຮູບແບບ → ກົດ Start.
ການທົດສອບຕົວເອງໂດຍບໍ່ມີຫົວ: `SoundSmith.exe --selftest` (ອອກ 0 ກ່ຽວກັບຜົນສໍາເລັດ; ເພີ່ມ `--report r.json` ສໍາ ລັບບົດລາຍງານ JSON).

## ຄວາມຕ້ອງການ

Windows 10 / 11 64 bit, ~ 250 MB disk ຟຣີ; ບໍ່ມີການຕິດຕັ້ງ Python, FFmpeg,.NET ຫຼື VC ++ runtime; ບໍ່ ຈໍາ ເປັນຕ້ອງມີອິນເຕີເນັດ.

## ບັນທຶກ

- ຖ້າ SmartScreen ອອກມາໃນການເປີດຕົວຄັ້ງ ທໍາ ອິດ, ເລືອກ More info → Run ຢ່າງໃດກໍ່ຕາມ. repo ບໍ່ລວມເອົາເຄື່ອງມື 121 MB / ffmpeg.exe; exe ປ່ອຍອອກໄດ້ bundles ມັນ.
- ການຕັ້ງຄ່າແມ່ນຂຽນພຽງແຕ່ໃນບັນຊີຜູ້ໃຊ້ແລະແອັບປະຕິບັດບໍ່ໄດ້ຮ້ອງຂໍເຄືອຂ່າຍ.

## ໃບອະນຸຍາດ & ກູ້ຢືມ

ເບິ່ງບັນຊີລາຍຊື່ LICENSE ແລະພາກ 12 ຂອງ README.md

---

ສໍາລັບລາຍລະອຽດເພີ່ມເຕີມ, ຮູບພາບຈໍແລະເອກະສານທີ່ເຕັມໄປດ້ວຍ, ເບິ່ງ [README ຈີນທີ່ງ່າຍດາຍເຕັມ](../../../README.md)

