[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Workbench y’okubumba amaloboozi byonna mu kimu

A fully offline Windows audio processor: ssaamu fayiro yonna ey’amaloboozi oba vidiyo soundtrack era ogibumbe ne sliders — okukyusa eddoboozi, tempo, pitch, timbre, space, loudness normalization — olwo batch-export. Bundles static FFmpeg ne Rubber Band R3; tewali Python oba okussaako ekiseera ky'okudduka kwetaagisa.

## Ebintu

- Eddoboozi ±12 semitones (±24 okuyita mu kuyingiza), okufuga formant okwetongodde ku timbre/eddoboozi character, tempo 0.25×–4× awatali kukyusa ddoboozi
- 3-band EQ, high/low-pass filters, exciter, stereo width, vocal compression, echo, chorus, reverse, fade in/out
- EBU R128 loudness normalization (-16 LUFS), limiter (-0.95 dBFS), 13 built-in presets plus custom presets
- Batch queue, folder import, audio extraction from mp4/mov/mkv/webm/avi, waveform display and 20 s preview (Okulonda ebirungo, okuggya amaloboozi mu mp4/mov /mkv/ webm/avi), n'okulaba ebifaananyi bya fayiro mu ddakiika 20
- Enkola z'okufulumya ezisukka mu 20, bitrate/obunyonyi/ebiseera eby'okukozesa ebifaananyi/emigogo, metadata tags, 6 emboozi ez'enjawulo; okuyingira ku mukutu okutono

## Okutandika Amangu

Download [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 mu README.md) era okikubeko emirundi ebiri.
Okuggya fayiro → okulondawo ekiragiddwa oba okukyusa obugubi obusazibwamu → okukaaba ▶ Preview (20 s) → set output folder/format → okukaabya Start.
Okugezesa kw'obutemu nga tewali mutwe: `SoundSmith.exe --selftest` (va ku 0 ng'ofunye obuwanguzi; yongeza `--report r.json` okufuna lipoota ya JSON).

## Ebisaanyizo

Windows 10 / 11 64-bit, ~250 MB free disk; tewali Python, FFmpeg,.NET oba VC++ runtime installation; tewali internet yeetaagisa.

## Ebimu ku byo

- Singa SmartScreen erangawo ku ntandikwa, londa More info → Run anyway. Repo tegibaddemu 121 MB tools/ffmpeg.exe; ekitundu ekifulumya exe kijjamu.
- Enkola ya configuration yawandiikibwa wansi wa user directory era app teyebuuza ku network.

## License & Credits

Laba ekitabo kya LICENSES era n'ekitundu 12 ekya README.md.

---

Okumanya ebisingawo, ebifaananyi by'ekizikiza n'ebitabo byonna, laba [ENKULU EY'OBUCHINJA Obwanguyiddwa](../../../README.md)

