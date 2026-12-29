# 外高 · 独立服务器

一台电脑运行一个房间，最多 12 人。房主退出游戏或关闭管理窗口后，房间继续运行。电脑关机、休眠或断网都会影响连接。每次重开房间会生成新邀请，请重新发给朋友。

## 一起玩

1. 房主在 Windows 电脑上打开 `外高服务器.exe`。如果已经显示「公网房间已开启」，直接复制邀请。否则点「开启公网房间」，等状态就绪。仅本机模式可用于自己开两个客户端测试。
2. 房主打开 `外高.exe`，选择「多人游戏」，输入昵称、选择形象，再点「本机房间」。在游戏中按 Esc 后也能复制邀请。
3. 朋友只要同版本的游戏程序。先复制完整邀请，进入「多人游戏」并完成起名和选角，点「粘贴邀请加入」或按 Ctrl+V。
4. 要关闭房间，重新打开管理窗口，点「关闭房间」。退出游戏只让自己的角色离开。

公网房间需要房主电脑上已有 `cloudflared.exe`。管理程序会查找 WinGet 安装的 Cloudflare 工具、Program Files 下的 cloudflared 以及 PATH。客户端不需要这个工具。服务器不改路由器、防火墙或开机启动项。这里只提供临时入口，不保证固定地址或持续可用。

邀请包含临时房间口令。拿到它的人可进房和转发，请只私发给朋友。游戏端每次连接时传递昵称和形象，游玩时同步位置、动画和聊天。公网数据经过 Cloudflare。请勿在房间里发送隐私信息。服务端不保存聊天记录。本机状态位于 `%LOCALAPPDATA%\Waigao`，只用于同一 Windows 用户下的游戏和管理程序。请勿上传或截图该目录。

## 本地开发

在项目根目录执行，开发环境使用 Windows x64、Python 3.14 和 Tk。构建版把 Python、Tk、websockets 和许可证打包进单文件。Cloudflare 工具单独安装。

```powershell
python -m venv work/hostenv
$python = (Get-Item -LiteralPath 'work/hostenv/Scripts/python.exe').FullName
& $python -m pip install -r server/requirements-build.txt
& $python -X utf8 server/build.py
& $python -X utf8 -m unittest discover -s server/tests -v
```

输出为 `outputs/外高/外高服务器.exe`。运行源码仅需 `server/requirements.txt`。双击程序打开管理界面，也可以用相同的命令行参数独立运行。默认端口由系统分配。只监听 127.0.0.1，所有管理操作都在本机执行。

## 独立测试房间

下面的示例只在回环地址进行测试。游戏测试会添加测试成员和聊天，请指定单独的空房间。测试使用内存剪贴板，不改动桌面剪贴板。

```powershell
$env:WAIGAO_TEST_DIR = (New-Item -ItemType Directory -Path 'work/test-room' -Force).FullName
$hostExe = (Get-Item -LiteralPath 'outputs/外高/外高服务器.exe').FullName
$game = (Get-Item -LiteralPath 'outputs/外高/外高.exe').FullName
$state = '--state-dir "' + $env:WAIGAO_TEST_DIR + '"'
$proc = Start-Process -FilePath $hostExe -ArgumentList "--serve $state" -WindowStyle Hidden -PassThru
try {
    $end = (Get-Date).AddSeconds(25)
    do {
        if ($proc.HasExited -or (Get-Date) -gt $end) { throw 'Server startup failed' }
        Start-Sleep -Milliseconds 200
    } until (Test-Path -LiteralPath (Join-Path $env:WAIGAO_TEST_DIR 'room-v1.txt'))
    & $python -X utf8 server/tests/roundtrip.py --state-dir $env:WAIGAO_TEST_DIR
    if ($LASTEXITCODE -ne 0) { throw 'Room check failed' }
    foreach ($test in @('--online --high', '--group --high')) {
        $p = Start-Process -FilePath $game -ArgumentList "--test $test" -WorkingDirectory (Get-Location).Path -WindowStyle Hidden -Wait -PassThru
        if ($p.ExitCode -ne 0) { throw "Game check failed $test" }
        Get-Content -LiteralPath work/play/test.txt -Tail 3
    }
} finally {
    if (-not $proc.HasExited) {
        Start-Process -FilePath $hostExe -ArgumentList "--stop $state" -WindowStyle Hidden -Wait
    }
}
```

- 只有准备把测试房间临时暴露到公网时才在 `--serve` 后加 `--public`。等隧道就绪后，给 `roundtrip.py` 和 `--test --online` 分别追加 `--public`，即可从外部入口走一次同步路径。
- 两个独立打包程序可依次用 `--test --duo` 和 `--test --duo --visitor` 测试本机与公网连接。两者共享测试状态目录，各自的工作目录都要有 `work/play` 用于写入测试截图和日志。访客进程须在房主连接后的 40 秒内启动。
- 对空房间进行负载测试还需要 psutil。用 `server/tests/load.py --state-dir <测试目录> --count 12 --seconds 30` 测量服务端进程和游戏消息负载。运行测试时不要关闭其房间。
- [协议与边界](protocol.md) · [客户端构建](../game/README.md) · [操作说明](../outputs/外高/操作说明.txt)
