[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · **繁體中文**

# 聲匠 SoundSmith — 全能音訊塑形工作臺

完全離線的 Windows 音訊處理工具：拖入任意音訊或影片音軌，用滑桿實時調出想要的聲音——變聲、變速、變調、修音色、加空間感、統一響度，再批次匯出。內建靜態 FFmpeg 與 Rubber Band R3，雙擊即用，無需安裝 Python 或執行庫。

## 核心功能

- 音高 ±12 半音（輸入可到 ±24）、共振峰獨立調節（音色年齡/性別感）、速度 0.25×–4× 變速不變調
- 三段 EQ、高通/低通濾波、激勵器、立體聲寬度、人聲壓縮、回聲、合唱、倒放、淡入淡出
- 響度標準化（EBU R128，-16 LUFS）、限幅（-0.95 dBFS）、13 個內建預設 + 自定義預設
- 批次佇列、資料夾匯入、影片取音軌（mp4/mov/mkv/webm/avi）、波形預覽與 20 秒試聽
- 20 多種輸出格式、位元速率/位深/取樣率/聲道可調、後設資料寫入、6 套配色主題；零聯網

## 快速開始

下載 [release/SoundSmith.exe](release/SoundSmith.exe)（58.59 MB，SHA256 見 README.md）並雙擊執行。
拖入音訊/影片 → 選預設或拖滑桿 → 點「▶ 试听」聽 20 秒效果 → 設輸出位置與格式 → 點「开始处理」。
無介面自檢：`SoundSmith.exe --selftest`（全部透過返回 0，可加 `--report r.json` 輸出報告）。

## 系統需求

Windows 10 / 11 64 位；約 250 MB 可用磁碟空間；無需安裝 Python、FFmpeg、.NET 或 VC++ 執行庫；完全不需要網路。

## 注意事項

- 首次啟動若出現 SmartScreen 提示，選擇「更多信息 → 仍要运行」；倉庫不含 121 MB 的 tools/ffmpeg.exe，釋出版 exe 已內建。
- 配置僅寫入使用者目錄，程式不發起任何網路請求。

## 授權與致謝

詳見倉庫內 LICENSES 目錄與 README.md 第十二節。

---

更多細節、螢幕截圖與完整說明請見 [完整簡體中文文件](README.md)

