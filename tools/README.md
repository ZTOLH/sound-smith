# tools 目录说明

本目录包含声匠 SoundSmith 运行所需的第三方命令行工具。

## 已包含

- `rubberband/rubberband-r3.exe` — Rubber Band R3 4.0.0 命令行工具（高保真变速、变调、独立共振峰移动）
- `rubberband/sndfile.dll` — Rubber Band 依赖的 libsndfile
- `rubberband/COPYING.txt` — Rubber Band 的 GPLv2+ 许可全文

## 未包含：ffmpeg.exe

GitHub 源码仓库**不包含** `tools/ffmpeg.exe`（约 121 MB，超过 GitHub 单文件 100 MB 限制）。
发布版 `release/SoundSmith.exe` 已内置 FFmpeg，普通用户无需下载。

从源码运行或构建时：

1. 下载 Windows 静态 GPL 构建：<https://www.gyan.dev/ffmpeg/builds/>。本发布版使用的是
   `N-114212-gf5441e441f-20240316`（2024-03-16 构建）。
2. 解压后，把 `bin\ffmpeg.exe` 复制为本目录的 `tools\ffmpeg.exe`。
3. 验证：

   ```bat
   tools\ffmpeg.exe -version
   ```

4. 许可：该构建启用了 `--enable-gpl --enable-version3`，按 GPLv3 分发；
   完整第三方声明见 [`LICENSES/NOTICE.md`](../LICENSES/NOTICE.md)。
