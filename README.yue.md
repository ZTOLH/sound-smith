[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · **粵語** · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# SoundSmith — 全能音訊塑形工作台

完全離線嘅 Windows 音訊處理器：掉入任何音訊檔或影片音軌，用滑桿塑形——變聲、速度、音高、音色、空間、響度歸一化——再批量匯出。內置靜態 FFmpeg 同 Rubber Band R3，唔使裝 Python 或運行時。

## 主要特色

- 音高 ±12 半音（輸入可達 ±24），音色／聲線獨立 formant 控制，唔改音高下速度 0.25×–4×
- 3 段 EQ、高低通濾波、exciter、立體聲寬度、人聲壓縮、Echo、Chorus、倒放、淡入淡出
- EBU R128 響度歸一化（-16 LUFS）、限幅器（-0.95 dBFS）、13 個內置預設加自訂預設
- 批量佇列、資料夾匯入、由 mp4/mov/mkv/webm/avi 抽音、波形顯示同 20 s 試聽
- 20+ 種輸出格式，可調位元率／位深／採樣率／聲道、metadata 標籤、6 款主題；零網絡存取

## 快速開始

下載 [release/SoundSmith.exe](release/SoundSmith.exe)（58.59 MB；SHA256 喺 README.md）雙擊執行。
掉入檔案 → 揀預設或調滑桿 → 撳 ▶ Preview（20 s）→ 設輸出資料夾／格式 → 撳 Start。
無介面自測：`SoundSmith.exe --selftest`（成功 exit 0；加 `--report r.json` 出 JSON 報告）。

## 系統要求

Windows 10 / 11 64 位，約 250 MB 空位；唔使裝 Python、FFmpeg、.NET 或 VC++ 運行時；唔使上網。

## 注意事項

- 首次啟動若彈 SmartScreen，揀 More info → Run anyway。本庫唔包 121 MB 嘅 tools/ffmpeg.exe；發行版 exe 已包埋。
- 設定只寫喺用戶目錄下，程式唔會發任何網絡請求。

## 授權同致謝

見 LICENSES 目錄同 README.md 第 12 節。

---

更多詳情、截圖同技術說明，請睇 [完整中文文件](README.md)

