[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Italiano** · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — laboratorio completo di modellazione audio

Strumento di elaborazione audio completamente offline per Windows: trascina un file audio o la traccia di un video e modella il suono con i cursori — voce, tempo, tonalità, timbro, spazio, normalizzazione — poi esporta in batch. FFmpeg statico e Rubber Band R3 integrati, senza installare Python o runtime.

## Funzionalità principali

- Tonalità ±12 semitoni (±24 via input), formanti indipendenti per il carattere vocale, tempo 0,25×–4× senza cambiare il tono
- EQ a 3 bande, filtri passa-alto/basso, eccitatore, larghezza stereo, compressore vocale, eco, coro, inverso, fade in/out
- Normalizzazione EBU R128 (-16 LUFS), limitatore (-0,95 dBFS), 13 preset integrati e personalizzati
- Coda batch, aggiunta cartelle, estrazione audio da mp4/mov/mkv/webm/avi, forma d'onda e anteprima di 20 s
- Oltre 20 formati di output, bitrate/profondità/frequenza/canali regolabili, metadati, 6 temi; zero accesso alla rete

## Avvio rapido

Scarica [release/SoundSmith.exe](release/SoundSmith.exe) (58,59 MB; SHA256 nel README.md) e fai doppio clic.
Trascina i file → scegli un preset o regola i cursori → anteprima 20 s → cartella/formato → Avvia.
Autotest senza interfaccia: `SoundSmith.exe --selftest` (codice 0 se superato; `--report r.json` per il rapporto).

## Requisiti

Windows 10 / 11 a 64 bit, ~250 MB liberi; nessuna installazione di Python, FFmpeg, .NET o VC++; nessuna connessione richiesta.

## Note

- Se compare SmartScreen al primo avvio, scegli Altre informazioni → Esegui comunque. tools/ffmpeg.exe (121 MB) non è nel repo ma è integrato nell'exe rilasciato.
- Le impostazioni vengono scritte solo nella cartella utente e l'app non invia richieste di rete.

## Licenza e crediti

Vedi la cartella LICENSES e la sezione 12 del README.md.

---

Per dettagli completi, screenshot e note tecniche, consultare [Documentazione completa in cinese](README.md)
