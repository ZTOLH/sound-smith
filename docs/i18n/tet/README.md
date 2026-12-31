[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — Workbench Formasaun Áudio Tuir-Iha

Prosesadór áudio Windows offline tomak: soe iha fali filár audio ka banda sonora vídeo no forma ho slider — mudansa votu, tempu, todan, timbre, espasu, normalizasaun lian boot— hafoin-eksporta. Kombina FFmpeg estática no Rubber Band R3; la presiza instalasaun Python ka runtime.

## Karakterístika

- Pitch ±12 semitone (±24 via input), formant control independente ba timbre/voice character, tempo 0.25×–4× la'ós muda pitch
- EQ ho banda-3, filtru pasa-aas/pasa-baixa, excitador, largura estéreo, kompresiaun vokáliku, ekó, korus, inversa, fade in/out
- Normalizasaun lian EBU R128 (-16 LUFS), limitadór (-0.95 dBFS), 13 presetu integradu plus presetu customizada
- Fila batuk, importasaun pasta, extrasaun áudio husi mp4/mov/mkv/webm/avi, pozisaun forma onda no previzu 20 s
- 20+ formatu saída, bitrate/profundidade/sample rate/kanal konfigável, tags metadadus, tema acento 6; zero acesso rede

## Inísiu Rápidu

Hahú download [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58.59 MB; SHA256 iha README.md) no dupla-klik.
Hatún arquivu → hili preset ka ajusta sliders → klean ▶ Previzualiza (20 s) → estabelese pasta/formatu saída → kleen Start.
Teste-an la'ós ho kaben: `SoundSmith.exe --selftest` (sai 0 se susesu; adiciona `--report r.json` ba relatóriu JSON).

## Requirements

Windows 10 / 11 64-bit, ~250 MB disk libera; no Python, FFmpeg,.NET or VC++ runtime installation; no internet required.

## Nota

- Se SmartScreen mosu iha lansamentu dahuluk, hili Tan infromasaun → Executa nafatin. Repo la inklui 121 MB tools/ffmpeg.exe; release exe halo nia parte hosi bundle.
- Konfigurasaun hakerek de'it iha diretór utilizadór no aplikasaun la halo pedidu rede.

## Lisensiamentu & Kreditu

Haree diretór LICENSES no sesaun 12 hosi README.md.

---

Para hetan de'it detalhes, screenshots no documentasaun kompletu, hare [Full Simplified Chinese README](../../../README.md)

