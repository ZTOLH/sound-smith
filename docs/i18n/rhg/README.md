[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Audio Workbench

Windows faala 100% offline audio tool: audio ba video track tane, voice, speed, pitch, timbre, space aru loudness slider diya sazai batch export koro. Static FFmpeg aru Rubber Band R3 shoho, Python/runtime install na korlei click korlei chole.

## Khas-khas

- Pitch ±12 semitone (porjonto ±24), alada formant, speed 0.25×–4× pitch na bodoliya
- 3-band EQ, high-pass/low-pass filter, exciter, stereo width, voice compressor, echo, chorus, reverse, fade
- EBU R128 normalization (-16 LUFS), limiter (-0.95 dBFS), 13 preset + nijer
- Batch queue, folder import, video theke audio nishaon, waveform aru 20 s test
- 20+ format, bitrate/depth/sample rate/channel sazano, metadata, 6 theme; network na

## Honta Shuru

[release/SoundSmith.exe](../../../release/SoundSmith.exe) download kori (58.59 MB, SHA256 README.md-ot) dui bar click korun.
File tane → preset bachho ba slider chalao → 「▶ 试听」 20 s → destination aru format → 「开始处理」.
GUI chara self-test: `SoundSmith.exe --selftest` (shob pass hole 0, `--report r.json` report banao).

## Chai-ba

Windows 10 / 11 64-bit, ~250 MB khali; Python, FFmpeg,.NET, VC++ na; internet na.

## Khet-khet

- SmartScreen dekhaole 「更多信息 → 仍要运行」 bachho; `tools/ffmpeg.exe` repo-ot nai, release exe-ot achen.
- Config shudhu user directory-ot likha hoy; program kono network request na kore.

## Laisens aru Dhonnobad

LICENSES folder aru README.md section 12 dekhaun.

---

Beshi bisari, chobi aru pura likhia faala, dekha: [Pura Sohoj Chinia README](../../../README.md)

