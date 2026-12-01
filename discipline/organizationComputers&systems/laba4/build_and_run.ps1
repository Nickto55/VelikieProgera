param(
    [switch]$CompileOnly,
    [switch]$Test,
    [int]$Part = 1          # 1 — стандартные функции, 2 — INT 16h
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$build = Join-Path $root "build"
$dosbox = "C:\Users\truni\AppData\Local\Programs\DOSBoxStaging\dosbox-staging-v0.83.0\dosbox.exe"
$turboRoot = "C:\Users\truni\AppData\Local\Programs\TurboCPP"

$cp866 = [Text.Encoding]::GetEncoding(866)
New-Item -ItemType Directory -Force -Path $build | Out-Null

# --- часть 1: стандартные функции (getch) ---
$codeA = [IO.File]::ReadAllText((Join-Path $root "option_16_std.cpp"), [Text.Encoding]::UTF8)
if ($Test) {
    $diag = "{ FILE *df = fopen(""RESULT.TXT"", ""w""); fprintf(df, ""std: x=%d\n"", x); fclose(df); } return 0;"
    $codeA = $codeA.Replace("return 0;", $diag)
}
[IO.File]::WriteAllText((Join-Path $build "OPT16A.CPP"), $codeA, $cp866)

# --- часть 2: собственный ввод через INT 16h ---
$codeB = [IO.File]::ReadAllText((Join-Path $root "option_16_int16.cpp"), [Text.Encoding]::UTF8)
if ($Test) {
    # Автоввод через буфер (INT 16h AH=05h / запись в 40:1E) в DOSBox
    # Staging 0.83 не работает, поэтому тест подставляет в main тот же поток
    # кодов, что вернул бы my_getkey(): F11, F12, F12, Esc.
    $keylog = "{ static unsigned short tkeys[] = {0x185, 0x186, 0x186, 0x01B}; static int ti = 0; c = tkeys[ti++]; }"
    $diag = "{ FILE *df = fopen(""RESULT.TXT"", ""w""); fprintf(df, ""int16: x=%d\n"", x); fclose(df); } return 0;"
    $codeB = $codeB.Replace("c = my_getkey();", $keylog)
    $codeB = $codeB.Replace("return 0;", $diag)
}
[IO.File]::WriteAllText((Join-Path $build "OPT16B.CPP"), $codeB, $cp866)

# --- входные коды клавиш для теста части 1 (F11, F12, F12, Esc) ---
[IO.File]::WriteAllBytes((Join-Path $build "INPUT.BIN"), [byte[]](0, 0x85, 0, 0x86, 0, 0x86, 27))

[IO.File]::WriteAllText(
    (Join-Path $build "BUILD.BAT"),
    "@ECHO OFF`r`nSET PATH=C:\TC\BIN`r`nC:\TC\BIN\TCC.EXE -IC:\TC\INCLUDE -LC:\TC\LIB -nD:\ D:\OPT16A.CPP > D:\TCC.LOG`r`nC:\TC\BIN\TCC.EXE -IC:\TC\INCLUDE -LC:\TC\LIB -nD:\ D:\OPT16B.CPP >> D:\TCC.LOG`r`nEXIT`r`n",
    [Text.Encoding]::ASCII
)
Remove-Item -Force -ErrorAction SilentlyContinue (Join-Path $build "OPT16A.EXE"), (Join-Path $build "OPT16B.EXE")

$mountC = "mount C `"$turboRoot`""
$mountD = "mount D `"$build`""
& $dosbox --noprimaryconf --nolocalconf --exit -c $mountC -c $mountD -c "D:" -c "D:\BUILD.BAT" -c "exit"
if (-not (Test-Path (Join-Path $build "OPT16A.EXE"))) { throw "Turbo C++ did not create OPT16A.EXE. See build\TCC.LOG" }
if (-not (Test-Path (Join-Path $build "OPT16B.EXE"))) { throw "Turbo C++ did not create OPT16B.EXE. See build\TCC.LOG" }
Write-Host "Build succeeded."

if ($CompileOnly) { return }

if ($Part -eq 2) {
    & $dosbox --noprimaryconf --nolocalconf --exit -c $mountC -c $mountD -c "D:" -c "D:\OPT16B.EXE" -c "exit"
} else {
    $runCmd = "D:\OPT16A.EXE"
    if ($Test) { $runCmd = "D:\OPT16A.EXE < D:\INPUT.BIN" }
    & $dosbox --noprimaryconf --nolocalconf --exit -c $mountC -c $mountD -c "D:" -c $runCmd -c "exit"
}
Write-Host "Run finished (part $Part)."
