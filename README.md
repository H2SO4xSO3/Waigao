# 外高

三门峡市外国语高级中学商贸路校区的 Windows 3D 漫游游戏。可自由探索校园，也可以从地图选择地点，切换到第三人称查看奶蛙。

![商贸路东段，从东往西](outputs/外高/商贸路东段/东向西.png)

## 运行

下载对应版本的单文件程序，在 Windows 上双击启动。单击开始，WASD 移动，鼠标转向，Shift 跑步，空格跳跃，M 打开地图，V 切换视角，Esc 暂停。详见[操作说明](outputs/外高/操作说明.txt)。

## v0.5.2 · 东教学楼外

沿用原来的砖柱和铁栏杆，围栏随道路转折，草地留在校内。12 棵行道树移到人行道靠路缘的一侧，树池采用方形格栅。位置根据实拍和现有场景估算。

[沿街展栏](outputs/外高/商贸路东段/沿街展栏.png) · [从校门向东](outputs/外高/商贸路东段/校门向东.png) · [俯视](outputs/外高/商贸路东段/俯视.png)

## 从源码构建

本次使用 Blender 5.3.1、Zig 0.14.1、Python 3.14、NumPy 和 Pillow。在项目根目录使用 PowerShell 运行以下命令。第一步将重建校园工程，已有手工修改时请先另存。

```powershell
New-Item -ItemType Directory -Path outputs -Force | Out-Null
blender --factory-startup --disable-autoexec --background --python-exit-code 1 --python src/campus.py -- no_cache
if ($LASTEXITCODE -ne 0) { throw 'Campus generation failed' }
.\game\build.ps1 -Zig zig -Blender blender -Export -Release
```

重建时 Windows 字体目录需要有 STXINGKA.TTF、STZHONGS.TTF、simhei.ttf 和 arialbd.ttf。已有同版本校园工程时，可把它放在 `outputs/三门峡市外国语高级中学.blend`，直接运行最后一行构建游戏。输出为 `outputs/外高/外高.exe`。

## 验证

```powershell
python -X utf8 game/check_layout.py
$exe = (Get-Item -LiteralPath 'outputs/外高/外高.exe').FullName
foreach ($test in @('--street --high','--stress','--ui')) {
    $p = Start-Process -FilePath $exe -WorkingDirectory (Get-Location).Path -ArgumentList "--test $test" -WindowStyle Hidden -Wait -PassThru
    if ($p.ExitCode -ne 0) { throw "Failed $test" }
    Get-Content -LiteralPath work/play/test.txt -Tail 2
}
```

[游戏代码与构建说明](game/README.md) · [界面规范](DESIGN.md) · [校园生成脚本](src/campus.py) · [商贸路与校门](src/approach.py)

`game/README.md` 里提到的历史视频、旧版本对照和工作目录由本地保留。仓库只包含项目文件和选定的实机画面。
