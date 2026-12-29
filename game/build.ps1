param([string]$Zig = "zig", [switch]$Export, [switch]$Release, [string]$Blender="blender")
$ErrorActionPreference = "Stop"
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
if (-not (Test-Path -LiteralPath work\play)) {New-Item -ItemType Directory -Path work\play | Out-Null}
if ($Export -or -not (Test-Path -LiteralPath work\play\world.bin) -or -not (Test-Path -LiteralPath work\play\lights.bin) -or -not (Test-Path -LiteralPath work\play\surfaces.bin)) {
    & $Blender --factory-startup --disable-autoexec --background (Resolve-Path -LiteralPath 'outputs\三门峡市外国语高级中学.blend').Path --python-exit-code 1 --python (Resolve-Path -LiteralPath 'game\extract.py').Path
    if($LASTEXITCODE -ne 0) {throw 'Blender export failed'}
}
$opt=if ($Release) {'-O3'} else {'-O1'}
python game/icon.py
if($LASTEXITCODE -ne 0) {throw 'Icon generation failed'}
& $Zig rc /fo work/play/campus.res game/windows.rc
if($LASTEXITCODE -ne 0) {throw 'Resource compilation failed'}
& $Zig c++ game/main.cpp work/play/campus.res -std=c++17 -fno-exceptions -fno-rtti -DNDEBUG -municode '-Wl,--subsystem,windows' -o work/play/walk.exe $opt -s -luser32 -lgdi32 -lopengl32 -lwinmm -lcabinet -lshell32 -limm32 -lwinhttp
if($LASTEXITCODE -ne 0) {throw 'Compilation failed'}
if ($Release) {
    python game/pack.py
    if($LASTEXITCODE -ne 0) {throw 'Packaging failed'}
}
