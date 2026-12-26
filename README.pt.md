[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — bancada completa de modelagem de áudio

Ferramenta de processamento de áudio totalmente offline para Windows: arraste qualquer áudio ou faixa de vídeo e molde o som com sliders — voz, tempo, afinação, timbre, espaço, normalização — e exporte em lote. FFmpeg estático e Rubber Band R3 embutidos, sem instalar Python ou runtimes.

## Recursos principais

- Afinação ±12 semitons (±24 via entrada), formantes independentes para o caráter da voz, tempo 0,25×–4× sem alterar o tom
- EQ de 3 bandas, filtros passa-alta/baixa, exciter, largura estéreo, compressor de voz, eco, coro, reverso, fade in/out
- Normalização EBU R128 (-16 LUFS), limitador (-0,95 dBFS), 13 presets integrados e personalizados
- Fila em lote, adicionar pastas, extrair áudio de mp4/mov/mkv/webm/avi, forma de onda e prévia de 20 s
- 20+ formatos de saída, bitrate/profundidade/taxa/canais ajustáveis, metadados, 6 temas; zero acesso à rede

## Início rápido

Baixe [release/SoundSmith.exe](release/SoundSmith.exe) (58,59 MB; SHA256 no README.md) e dê dois cliques.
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

Para detalhes completos, capturas de tela e notas técnicas, consulte [Documentação completa em chinês](README.md)
