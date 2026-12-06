param(
    [switch]$CompileOnly,
    [switch]$Test
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$build = Join-Path $root "build"
$dosbox = "C:\Users\truni\AppData\Local\Programs\DOSBoxStaging\dosbox-staging-v0.83.0\dosbox.exe"
$turboRoot = "C:\Users\truni\AppData\Local\Programs\TurboCPP"

$cp866 = [Text.Encoding]::GetEncoding(866)
New-Item -ItemType Directory -Force -Path $build | Out-Null

$code = [IO.File]::ReadAllText((Join-Path $root "vsync_irq9.cpp"), [Text.Encoding]::UTF8)
[IO.File]::WriteAllText((Join-Path $build "VSYNC.CPP"), $code, $cp866)

# Esc для автоматического завершения в тесте
[IO.File]::WriteAllBytes((Join-Path $build "INPUT.BIN"), [byte[]](27))

[IO.File]::WriteAllText(
    (Join-Path $build "BUILD.BAT"),
    "@ECHO OFF`r`nSET PATH=C:\TC\BIN`r`nC:\TC\BIN\TCC.EXE -IC:\TC\INCLUDE -LC:\TC\LIB -nD:\ D:\VSYNC.CPP > D:\TCC.LOG`r`nEXIT`r`n",
    [Text.Encoding]::ASCII
)
Remove-Item -Force -ErrorAction SilentlyContinue (Join-Path $build "VSYNC.EXE")

$mountC = "mount C `"$turboRoot`""
$mountD = "mount D `"$build`""
& $dosbox --noprimaryconf --nolocalconf --exit -c $mountC -c $mountD -c "D:" -c "D:\BUILD.BAT" -c "exit"
if (-not (Test-Path (Join-Path $build "VSYNC.EXE"))) { throw "Turbo C++ did not create VSYNC.EXE. See build\TCC.LOG" }
Write-Host "Build succeeded."

if ($CompileOnly) { return }

# Программа пишет результаты в stdout; при тесте перенаправляем в OUT.TXT,
# Esc подаем через INPUT.BIN
$runCmd = "D:\VSYNC.EXE"
if ($Test) { $runCmd = "D:\VSYNC.EXE < D:\INPUT.BIN > D:\OUT.TXT" }
& $dosbox --noprimaryconf --nolocalconf --exit -c $mountC -c $mountD -c "D:" -c $runCmd -c "exit"
Write-Host "Run finished."
if ($Test -and (Test-Path (Join-Path $build "OUT.TXT"))) {
    Get-Content (Join-Path $build "OUT.TXT") -Encoding Default
}
