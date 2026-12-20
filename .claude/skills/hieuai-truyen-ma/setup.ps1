# Bộ cài cho Windows 10/11. Chạy MỘT LẦN, khi người dùng ĐỒNG Ý:
#   powershell -ExecutionPolicy Bypass -File setup.ps1
# Chỉ tải từ nguồn chính thức: npm (Playwright của Microsoft) và PyPI. Không cần quyền quản trị.
$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$env:PYTHONUTF8 = '1'
Set-Location -LiteralPath $PSScriptRoot
# cài xong Node/ffmpeg mà cửa sổ cũ chưa biết: đọc lại PATH
$env:Path = $env:Path + ';' + [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
function Thieu($ten, $cach) { Write-Output "THIẾU $ten -> $cach"; exit 1 }
function Xet($viec) { if ($LASTEXITCODE -ne 0) { Write-Output "LỖI khi $viec (mã $LASTEXITCODE)"; exit 1 } }

if (-not (Get-Command node -ErrorAction SilentlyContinue)) { Thieu 'Node.js' 'tải bản LTS ở https://nodejs.org hoặc gõ: winget install OpenJS.NodeJS.LTS' }
if ([int](node -p "process.versions.node.split('.')[0]") -lt 18) { Thieu 'Node.js 18 trở lên' 'tải bản LTS ở https://nodejs.org' }
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { Thieu 'ffmpeg' 'gõ: winget install Gyan.FFmpeg' }

# python.exe trong WindowsApps chỉ là lối tắt mở cửa hàng, nên phải chạy thử
$py = $null
foreach ($c in @(@('py', '-3'), @('python'), @('python3'))) {
  if (-not (Get-Command $c[0] -ErrorAction SilentlyContinue)) { continue }
  $doi = @($c | Select-Object -Skip 1) + @('-c', 'import sys; print(sys.executable if sys.version_info >= (3, 9) else str())')
  $r = (& $c[0] @doi 2>$null | Select-Object -Last 1)
  if ($r -and (Test-Path -LiteralPath $r)) { $py = $r; break }
}
if (-not $py) { Thieu 'Python 3.9 trở lên' 'tải ở https://www.python.org/downloads (tích ô Add python.exe to PATH) hoặc gõ: winget install Python.Python.3.12' }

Write-Output 'Đang tải Playwright + Chromium...'
& npm.cmd install --no-audit --no-fund --silent; Xet 'tải Playwright'
& npx.cmd playwright install chromium; Xet 'tải Chromium'

$moi = Join-Path $env:USERPROFILE '.venvs\hieuai-truyen-ma'
$vpy = Join-Path $moi 'Scripts\python.exe'
Write-Output 'Đang tải thư viện Python...'
if (-not (Test-Path -LiteralPath $vpy)) { & $py -m venv $moi; Xet 'tạo môi trường Python' }
& $vpy -m pip install -q --upgrade pip; Xet 'cập nhật pip'
& $vpy -m pip install -q numpy scipy pillow faster-whisper; Xet 'tải thư viện Python'
& $vpy -c 'import numpy, scipy, PIL, faster_whisper'; Xet 'mở thư viện Python (nếu báo thiếu DLL: cài Microsoft Visual C++ Redistributable ở https://aka.ms/vs/17/release/vc_redist.x64.exe)'

# thử vẽ một hình thật
$thu = Join-Path $env:TEMP 'truyen-ma-thu.svg'; $anh = Join-Path $env:TEMP 'truyen-ma-thu.png'
[IO.File]::WriteAllText($thu, '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="100"><circle cx="50" cy="50" r="40"/></svg>')
& node engine/chup.mjs $thu $anh 200 100 1 0; Xet 'vẽ thử một hình'

& powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'scripts\giong_win.ps1') -KiemTra
if ($LASTEXITCODE -ne 0) { Write-Output 'CHÚ Ý: máy chưa có giọng tiếng Việt An để đọc nháp. Mở Settings > Time & language > Speech > Add voices, thêm Vietnamese. Chưa thêm vẫn làm được, chỉ là bản nháp dùng tiếng ngân thay lời.' }
Write-Output "XONG. Python: $vpy"
Write-Output 'Lần dò chữ đầu tiên sẽ tự tải thêm khoảng 1,6 GB.'
