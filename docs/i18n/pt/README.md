[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · **Português** · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# SoundSmith — bancada completa de modelagem de áudio

Ferramenta de processamento de áudio totalmente offline para Windows: arraste qualquer áudio ou faixa de vídeo e molde o som com sliders — voz, tempo, afinação, timbre, espaço, normalização — e exporte em lote. FFmpeg estático e Rubber Band R3 embutidos, sem instalar Python ou runtimes.

## Recursos principais

- Afinação ±12 semitons (±24 via entrada), formantes independentes para o caráter da voz, tempo 0,25×–4× sem alterar o tom
- EQ de 3 bandas, filtros passa-alta/baixa, exciter, largura estéreo, compressor de voz, eco, coro, reverso, fade in/out
- Normalização EBU R128 (-16 LUFS), limitador (-0,95 dBFS), 13 presets integrados e personalizados
- Fila em lote, adicionar pastas, extrair áudio de mp4/mov/mkv/webm/avi, forma de onda e prévia de 20 s
- 20+ formatos de saída, bitrate/profundidade/taxa/canais ajustáveis, metadados, 6 temas; zero acesso à rede

## Início rápido

Baixe [release/SoundSmith.exe](../../../release/SoundSmith.exe) (58,59 MB; SHA256 no README.md) e dê dois cliques.
Arraste arquivos → escolha preset ou ajuste sliders → prévia de 20 s → pasta/formato → Iniciar.
Autoteste sem interface: `SoundSmith.exe --selftest` (código 0 se passar; `--report r.json` para relatório).

## Requisitos

Windows 10 / 11 64 bits, ~250 MB livres; sem instalar Python, FFmpeg, .NET ou VC++; sem internet.

## Observações

- Se o SmartScreen aparecer, escolha Mais informações → Executar assim mesmo. tools/ffmpeg.exe (121 MB) não está no repositório, mas vem embutido no exe de lançamento.
- As configurações ficam apenas no diretório do usuário e o app não faz requisições de rede.

## Licença e créditos

Veja o diretório LICENSES e a seção 12 do README.md.

---

Para detalhes completos, capturas de tela e notas técnicas, consulte [Documentação completa em chinês](../../../README.md)
