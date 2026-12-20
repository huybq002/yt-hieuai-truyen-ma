# Đọc file chữ (mỗi dòng một câu) bằng giọng tiếng Việt có sẵn của Windows 10/11 (Microsoft An) ra WAV. Mã thoát 3 = máy chưa có giọng.
param([string]$Vao, [string]$Ra, [switch]$KiemTra)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Media.SpeechSynthesis.SpeechSynthesizer, Windows.Media.SpeechSynthesis, ContentType = WindowsRuntime]
$null = [Windows.Media.SpeechSynthesis.SpeechSynthesisStream, Windows.Media.SpeechSynthesis, ContentType = WindowsRuntime]
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Cho($op, $kieu) { $t = $asTask.MakeGenericMethod($kieu).Invoke($null, @($op)); $null = $t.Wait(-1); $t.Result }
$giong = [Windows.Media.SpeechSynthesis.SpeechSynthesizer]::AllVoices | Where-Object { $_.Language -like 'vi*' } | Select-Object -First 1
if (-not $giong) { exit 3 }
if ($KiemTra) { exit 0 }
$may = New-Object Windows.Media.SpeechSynthesis.SpeechSynthesizer
$may.Voice = $giong
$cau = [IO.File]::ReadAllLines($Vao, [Text.Encoding]::UTF8) | ForEach-Object { [Security.SecurityElement]::Escape($_) }
$ssml = '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="vi-VN">' + ($cau -join '<break time="700ms"/>') + '</speak>'
$dong = Cho ($may.SynthesizeSsmlToStreamAsync($ssml)) ([Windows.Media.SpeechSynthesis.SpeechSynthesisStream])
$luong = [IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($dong)
$tep = [IO.File]::Create($Ra)
try { $luong.CopyTo($tep) } finally { $tep.Close() }
