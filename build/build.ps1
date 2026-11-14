<#
.SYNOPSIS
    声匠 SoundSmith 一键构建脚本（Windows PowerShell 5.1+ / PowerShell 7+）。

.DESCRIPTION
    流程：环境检查 -> 生成图标 -> 清理旧产物 -> pytest -> PyInstaller -> 复制到 release\ ->
          打印文件大小与 SHA256，并写入 release\BUILD_INFO.txt。

.PARAMETER SkipTests
    跳过 pytest（仅用于快速迭代，正式发布不要加）。

.PARAMETER SkipIcon
    跳过 build/make_icon.py（沿用现有 assets/app.ico）。

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File build\build.ps1

.EXAMPLE
    .\build\build.ps1 -SkipTests
#>
[CmdletBinding()]
param(
    [switch]$SkipTests,
    [switch]$SkipIcon
)

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"

# 让中文输出在 Windows PowerShell 5.1 控制台中正常显示
try {
    [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding $false
    $OutputEncoding = [Console]::OutputEncoding
    $env:PYTHONIOENCODING = "utf-8"
    $env:PYTHONUTF8 = "1"
} catch {
    Write-Warning "无法切换控制台编码，中文可能显示为乱码（不影响构建）。"
}

$Root = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $Root

$SpecFile   = Join-Path $Root "build\SoundSmith.spec"
$IconScript = Join-Path $Root "build\make_icon.py"
$IconFile   = Join-Path $Root "assets\app.ico"
$VersionFile= Join-Path $Root "build\version_info.txt"
$EntryFile  = Join-Path $Root "main.py"
$FFmpeg     = Join-Path $Root "tools\ffmpeg.exe"
$RubberBandDir = Join-Path $Root "tools\rubberband"
$RubberBandExe = Join-Path $RubberBandDir "rubberband-r3.exe"
$SndFileDll    = Join-Path $RubberBandDir "sndfile.dll"
$RBCopying     = Join-Path $RubberBandDir "COPYING.txt"
$DistDir    = Join-Path $Root "dist"
$ReleaseDir = Join-Path $Root "release"
$WorkDir    = Join-Path $Root "build\pyinstaller"
$ExeName    = "SoundSmith.exe"

function Write-Step {
    param([string]$Text)
    Write-Host ""
    Write-Host "== $Text ==" -ForegroundColor Cyan
}

function Fail {
    param([string]$Text)
    Write-Host ""
    Write-Host "[失败] $Text" -ForegroundColor Red
    exit 1
}

function Assert-File {
    param([string]$Path, [string]$What)
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
        Fail "$What 不存在：$Path"
    }
}

function Invoke-Python {
    param([string[]]$Arguments, [string]$What)
    & $PythonExe @Arguments
    $code = $LASTEXITCODE
    if ($code -ne 0) {
        Fail "$What 失败（退出码 $code）。"
    }
}

function Remove-DirSafe {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path)) { return }
    $full = [System.IO.Path]::GetFullPath($Path)
    $rootFull = [System.IO.Path]::GetFullPath($Root)
    if ($full -eq $rootFull -or $full.Length -lt $rootFull.Length + 3) {
        Fail "拒绝删除可疑路径：$full"
    }
    Write-Host "  删除 $full"
    Remove-Item -LiteralPath $full -Recurse -Force
}

Write-Host "声匠 SoundSmith · 构建脚本" -ForegroundColor Green
Write-Host "仓库根目录：$Root"

# ---------------------------------------------------------------------------
Write-Step "1/7 环境检查"
# ---------------------------------------------------------------------------
$PythonCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $PythonCmd) {
    Fail "未找到 python。请安装 Python 3.12（64 位）并加入 PATH。"
}
$PythonExe = $PythonCmd.Source
$pyVersion = & $PythonExe -c "import sys; print('%d.%d.%d' % sys.version_info[:3])"
if ($LASTEXITCODE -ne 0) { Fail "无法运行 python：$PythonExe" }
Write-Host "  Python $pyVersion -> $PythonExe"

$pyBitness = & $PythonExe -c "import struct; print(struct.calcsize('P') * 8)"
if ($pyBitness -ne "64") { Fail "需要 64 位 Python（当前 $pyBitness 位）。" }

Assert-File $EntryFile   "程序入口 main.py"
Assert-File $SpecFile    "PyInstaller 配置"
Assert-File $VersionFile "版本信息文件"
Assert-File $FFmpeg      "静态 FFmpeg"
Assert-File $RubberBandExe "Rubber Band R3 引擎"
Assert-File $SndFileDll    "Rubber Band 依赖 sndfile.dll"
Assert-File $RBCopying     "Rubber Band 许可文件"

$piVersion = & $PythonExe -c "import PyInstaller; print(PyInstaller.__version__)" 2>$null
if ($LASTEXITCODE -ne 0 -or -not $piVersion) {
    Fail "未安装 PyInstaller。请先运行：pip install -r requirements-build.txt"
}
Write-Host "  PyInstaller $piVersion"

& $PythonExe -c "import pytest" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Warning "未检测到 pytest；构建将跳过测试（建议先 pip install -r requirements-build.txt）。"
    $SkipTests = $true
}

$ffVersion = (& $FFmpeg -hide_banner -version 2>$null | Select-Object -First 1)
if (-not $ffVersion) { $ffVersion = "无法读取版本" }
Write-Host "  FFmpeg：$ffVersion"

# ---------------------------------------------------------------------------
Write-Step "2/7 生成图标"
# ---------------------------------------------------------------------------
if ($SkipIcon) {
    Write-Host "  已跳过（-SkipIcon）"
} else {
    Assert-File $IconScript "图标生成脚本"
    Invoke-Python -Arguments @($IconScript) -What "生成图标"
}
Assert-File $IconFile "应用图标"

# ---------------------------------------------------------------------------
Write-Step "3/7 清理旧产物"
# ---------------------------------------------------------------------------
Remove-DirSafe $DistDir
Remove-DirSafe $ReleaseDir
Remove-DirSafe $WorkDir
New-Item -ItemType Directory -Path $DistDir -Force | Out-Null

# ---------------------------------------------------------------------------
Write-Step "4/7 运行测试"
# ---------------------------------------------------------------------------
if ($SkipTests) {
    Write-Host "  已跳过（-SkipTests）" -ForegroundColor Yellow
} else {
    Invoke-Python -Arguments @("-m", "pytest", "-q") -What "pytest"
}

# ---------------------------------------------------------------------------
Write-Step "5/7 PyInstaller 打包（onefile，内置 FFmpeg + Rubber Band R3）"
# ---------------------------------------------------------------------------
Write-Host "  这可能需要几分钟，请耐心等待……"
Invoke-Python -Arguments @(
    "-m", "PyInstaller",
    "--noconfirm", "--clean",
    "--distpath", $DistDir,
    "--workpath", $WorkDir,
    $SpecFile
) -What "PyInstaller"

$BuiltExe = Join-Path $DistDir $ExeName
Assert-File $BuiltExe "打包产物"

# ---------------------------------------------------------------------------
Write-Step "6/7 复制到 release 目录"
# ---------------------------------------------------------------------------
New-Item -ItemType Directory -Path $ReleaseDir -Force | Out-Null
Copy-Item -LiteralPath $BuiltExe -Destination (Join-Path $ReleaseDir $ExeName) -Force
Write-Host "  已复制：$(Join-Path $ReleaseDir $ExeName)"

$docs = @(
    @{ Source = (Join-Path $Root "README.md");            Target = (Join-Path $ReleaseDir "README.md") },
    @{ Source = (Join-Path $Root "LICENSES\NOTICE.md");  Target = (Join-Path $ReleaseDir "LICENSES\NOTICE.md") },
    @{ Source = $RBCopying;                              Target = (Join-Path $ReleaseDir "LICENSES\RubberBand-COPYING.txt") }
)
foreach ($doc in $docs) {
    if (Test-Path -LiteralPath $doc.Source -PathType Leaf) {
        $targetDir = Split-Path -Parent $doc.Target
        if (-not (Test-Path -LiteralPath $targetDir)) {
            New-Item -ItemType Directory -Path $targetDir -Force | Out-Null
        }
        Copy-Item -LiteralPath $doc.Source -Destination $doc.Target -Force
        Write-Host "  已复制文档：$($doc.Target)"
    } else {
        Write-Warning "缺少文档：$($doc.Source)"
    }
}

# 预览图（界面截图）不属于程序运行文件，但随包发布时一并提供
$previewSource = Join-Path $Root "assets\gui_preview_final.png"
if (Test-Path -LiteralPath $previewSource -PathType Leaf) {
    Copy-Item -LiteralPath $previewSource -Destination (Join-Path $ReleaseDir "preview.png") -Force
    Write-Host "  已复制预览图：$(Join-Path $ReleaseDir "preview.png")"
}

# ---------------------------------------------------------------------------
Write-Step "7/7 校验与摘要"
# ---------------------------------------------------------------------------
$item = Get-Item -LiteralPath (Join-Path $ReleaseDir $ExeName)
$sizeBytes = $item.Length
$sizeMB = [math]::Round($sizeBytes / 1MB, 2)
$sha256 = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash

$buildInfo = @(
    "声匠 SoundSmith 构建信息",
    "================================",
    "构建时间   : $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')",
    "版本       : 1.0.0",
    "Python     : $pyVersion ($PythonExe)",
    "PyInstaller: $piVersion",
    "FFmpeg     : $ffVersion",
    "Rubber Band: R3 4.0.0 ($RubberBandExe)",
    "产物       : $($item.FullName)",
    "大小       : $sizeBytes 字节 ($sizeMB MB)",
    "SHA256     : $sha256",
    ""
) -join [Environment]::NewLine
$buildInfoPath = Join-Path $ReleaseDir "BUILD_INFO.txt"
[System.IO.File]::WriteAllText($buildInfoPath, $buildInfo, (New-Object System.Text.UTF8Encoding $true))
Write-Host "  构建信息：$buildInfoPath"

Write-Host ""
Write-Host "构建完成 ✔" -ForegroundColor Green
Write-Host ("  文件  : {0}" -f $item.FullName)
Write-Host ("  大小  : {0} MB ({1} 字节)" -f $sizeMB, $sizeBytes)
Write-Host ("  SHA256: {0}" -f $sha256)
Write-Host ""
Write-Host "建议接着验证发布产物：" -ForegroundColor Cyan
Write-Host "  .\release\SoundSmith.exe --version"
Write-Host "  .\release\SoundSmith.exe --selftest"
Write-Host "  .\release\SoundSmith.exe --smoke-gui"
exit 0
