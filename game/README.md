# 外高

游戏成品在 [outputs/外高](../outputs/外高/)。程序运行时只需要 `外高.exe`。操作和范围见 [操作说明](../outputs/外高/操作说明.txt)。

## v0.6.1 输入与设置

- 游戏设置只能在设置页更改。O 或暂停菜单打开页面。画质、窗口与无边框全屏、垂直同步、帧率显示、视角、漫游界面和脚步声使用鼠标点击。多人漫游时，T 和回车进入聊天。角色正面观察仍用 C，和第一、第三人称偏好分开。
- 鼠标灵敏度使用 [sensitivity.h](sensitivity.h)。保留原始转速 0.00185 弧度/计数。无畏契约和 CS2 的系数分别取每单位灵敏度每计数 0.070° 和 0.022°，参考[开源换算器预设](https://github.com/KronigDev/sens-manager#default-games)及 [CS2 变量表](https://raw.githubusercontent.com/SteamDatabase/GameTracking-CS2/master/DumpSource2/convars.txt)。以相同鼠标 DPI、默认轴系数和未开镜转向为基准。不同视野下的画面观感会有差别。
- 横纵轴均使用相同的每计数弧度值。标尺切换不回写舍入结果。点数值框可输入或粘贴小数，点击两侧微调按钮改变 0.001。滑杆低速段更细。数字输入独占键盘，按 Esc 可放弃草稿。设置仅在本次运行中有效。
- 打包版的 --test --ui 覆盖旧快捷键失效、鼠标命中、拖出边界、失焦、输入和角度换算。--test --stress 检查窗口样式、垂直同步和其他开关。--test --online 验证进房设置、聊天与垂直同步相互独立。

## v0.6.0 独立房间与五个角色

客户端是一个可离线运行的 Windows x64 程序，使用 WinHTTP WebSocket 连接独立服务端。公网部署、协议及测试环境见[服务器说明](../server/README.md)。

- `online_link.h` 管理本机状态、邀请格式和收发线程。`online.h` 处理房间成员、位置插值、心跳与聊天。`online_input.h` 负责入场、退出、聊天与菜单切换。多人菜单只暂停本地操作，客户端继续收发数据。
- `ui_party.h` 负责起名、选角、房间和头顶 ID。`compose.h` 与 `ime.h` 支持 UTF-16 输入和输入法预编辑。`ui_chat.h` 绘制最近消息和可滚动历史。`ui_walk.h` 与 `ui_map.h` 共用玩家配色。
- 原有奶蛙保留 `naiwa.mesh`。其余四个模型随 `family.mesh` 打包，已提供生成结果。需要修改时用 NumPy 运行 `python -X utf8 game/family_mesh.py`，再执行打包。模型由轮廓截面、平滑结合的有符号距离场和贴合脸部的眼睛构成。色彩写在网格顶点中，头像由游戏实时渲染生成。
- `--test --family --high` 输出五个角色的正面、侧面和低头视角。联机检查需设置 `WAIGAO_TEST_DIR`，在独立测试房间运行 `--test --online`、`--test --group` 或双进程 `--test --duo` 与 `--test --duo --visitor`，详见[测试说明](../server/README.md)。`game/net_check.cpp` 是独立的 WinHTTP 连接测试。
- `python -X utf8 game/movie.py release party` 将在空的本机测试房间中录制 24 秒多人演示，输出到 `outputs/外高/联机演示.mp4`。需要 FFmpeg 和环境变量 `WAIGAO_TEST_DIR`。所有模式共用 `work/play/test.txt`，请依次执行。

## v0.5.2 商贸路东段

东教学楼外沿用原有围栏，转折点随路缘，展板跟随围栏。`src/approach.py` 中的 `east_tree_site` 同时定位树干和树池。改动后运行 `--test --street --high` 检查通行和碰撞。画面 600 至 611 包括[东向西](../outputs/外高/商贸路东段/东向西.png)、[展栏](../outputs/外高/商贸路东段/沿街展栏.png)及[俯视](../outputs/外高/商贸路东段/俯视.png)。

## v0.5.1 界面

[设计规范](../DESIGN.md)与 [UI 令牌](ui_tokens.h)控制原生界面。开场、暂停和设置见 `ui_menu.h`，地图的绘制、列表和命中共用 `ui_map.h`，漫游界面见 `ui_walk.h`。原来的 Windows 输入、离线资源包和 OpenGL 渲染路径继续使用。单击画面或按回车选择模式，按 M 选择地图地点，O 打开设置，I 查按键。

构建后从项目根目录运行以下两组测试。第二组需要 FFmpeg，录制过程会更新 [18 秒界面演示](../outputs/外高/界面演示.mp4)。两组共用测试日志，请按顺序执行并保留需要的日志。

```powershell
$exe = (Get-Item -LiteralPath 'outputs/外高/外高.exe').FullName
$p = Start-Process -FilePath $exe -ArgumentList '--test','--ui' -WorkingDirectory (Get-Location).Path -WindowStyle Hidden -Wait -PassThru
if ($p.ExitCode -ne 0) {throw 'UI validation failed'}
Get-Content -LiteralPath 'work/play/test.txt' -Tail 5
python -X utf8 game/movie.py release ui
```

六组视口截图分别从 screen300、320、340、360、380、400 开始。每组依次是开始画面、地图、设置、操作指南、漫游界面、奶蛙视角和暂停。另有 screen310 至 315 的起点、楼层、暂停悬停与空白状态、站立姿态。screen316 至 318 分别展示拖动、输入和切换灵敏度标尺。测试里帧率显示采用固定帧间隔样本，仅用于检查排版及计算。独立启动测试对 `work/play/独立运行测试/外高.exe` 的副本执行 `python -X utf8 game/smoke.py`。加上 `--online` 可在临时目录中启动独立回环服务器，使用正式消息循环检查起名、选择、灵敏度输入、视角切换、两种聊天入口和离开，再运行原有检查。需要当前 Python 环境已安装 server/requirements.txt 中的依赖。

修改前的 v0.5 程序和源码保留在 `work/ui051/before`。可直接运行其中的 `outputs/外高/外高.exe`。需要恢复工程时，先另存后续改动，再按相对路径取回 v0.5 版本。更早的 v0.4 版本保留在 `work/ui05/before`。

## 重新构建

在项目根目录用 PowerShell 运行。当前版本使用 Zig 0.14.1 的 C++ 驱动、Windows 系统库、Python 3.14、Pillow 和 Blender 5.3.1。把下方两个程序名换成本机可执行文件路径，或使用 PATH 里的同名命令。

```powershell
.\game\build.ps1 -Zig zig -Blender blender -Export -Release
```

- `-Export` 在后台只读打开 [外高工程](../outputs/三门峡市外国语高级中学.blend)，读取第一个场景的共享网格、实例变换和材质。生成物写入 `work/play`。仅游戏副本收起东侧伸缩门。工程变更后重新导出。
- `-Release` 编译优化版，把网格和着色器打包到成品程序。调试时可以省略这个参数，从项目根目录运行 `work/play/walk.exe`，它直接读取开发目录中的着色器和网格。
- `game/extract.py` 使用 `src/campus.py` 的材质表。两侧入口都没有黄色升降栏杆。东门伸缩门按网格名称压缩，保留原来的出入口方向。
- `game/motion.h` 控制 120 Hz 固定步长模拟、分层地面、障碍物和相机碰撞。`game/base.h` 的 `spots` 数组定义十七个出发点。单位采用米，Z 轴向上，Y 正方向指向校园内部。
- `game/input.h` 接收 Win32 消息和鼠标相对位移。`game/scene.h` 和着色器完成图形绘制。`game/avatar.h` 解算关节并把变换传给显卡。`game/steps.h` 本地合成短促脚步声，无外部音频依赖。

## 检查与录制

```powershell
$p = Start-Process -FilePath '.\outputs\外高\外高.exe' -WorkingDirectory (Get-Location).Path -ArgumentList '--test' -WindowStyle Hidden -Wait -PassThru
$p.ExitCode
Get-Content -LiteralPath 'work\play\test.txt'
python game/movie.py release
```

加上 `--stress` 会将 42 组线路上的起跳时机从 17 个扩到 149 个。加上 `--review` 只输出几何对照机位。

测试生成 `work/play/screen01.bmp` 等帧，覆盖各出发点、地图、暂停与第三人称。测试退出码应为 0。录制需要本机的 FFmpeg 和 libx264。录制与测试共用诊断日志，请依次运行。成品程序在普通模式下不写日志。独立启动测试脚本 `game/smoke.py` 仅对放在 `work/play/独立运行测试` 下的程序副本运行，向自己的隐藏窗口投递按键消息并正常退出。

## 复核模型

在工程根目录执行下列命令。第一条读取游戏实际使用的三角形和实例坐标，需要 NumPy。其余命令在 Blender 后台分别检查建筑通道和两个场景的摄影机轨迹。

```powershell
python -X utf8 game/check_layout.py
blender --factory-startup -b '.\outputs\三门峡市外国语高级中学.blend' --python-exit-code 1 --python src/verify_corridor.py
blender --factory-startup -b '.\outputs\三门峡市外国语高级中学.blend' --python-exit-code 1 --python src/validate_shots.py
```

`src/campus.py` 是 Blender 场景生成入口。该脚本会写入同目录下工程的 `outputs` 和 `work/north`，重建前要保留手工改动。立德楼、草坪边界、教学区树池和宿舍分别在 `src/lidelou.py`、`src/plaza.py`、`src/beds.py` 和 `src/north.py` 中，乔木、花篱和校门外植物另见 `src/plantings.py` 和 `src/approach.py`。


## v0.4 奶蛙和商贸路校门

[测试记录](../outputs/外高/更新与测试.md)包含[校门对照](../outputs/外高/校门对照.html)说明和[帧耗时实测](../outputs/外高/帧耗时实测.csv)。进入校园时默认为第一人称。站定后用 C 查看奶蛙，B 摆姿势，在游戏设置中切换跟随视角。

### 角色源文件

构建游戏使用项目里的 `game/naiwa.mesh`。如需改变模型轮廓或权重，可以修改 `game/frog_mesh.py` 后在根目录依次运行下面的命令。保留手工改过的模型，再进行生成。第一步和第三步需要 NumPy。

```powershell
python -X utf8 game/frog_mesh.py --body 3.6
blender --factory-startup --disable-autoexec -b --python-exit-code 1 --python game/frog_reduce.py
python -X utf8 game/frog_mesh.py --pack
.\game\build.ps1 -Zig zig -Blender blender -Release
```

第一人称平视仅绘制角色阴影，低头时绘制手臂和躯干。均衡与流畅档的第一人称投影使用低面数网格。第三人称、正面观察和精细档投影使用完整网格。关节和接地计算在 `game/avatar.h`，动作状态由 `game/motion.h` 维护，四权重线性混合由 `game/world.vert` 完成。

### 角色和校门验证

独立 Blender 角色工程可以从游戏资源和 240 帧动作记录重建。下面的命令会写入 v0.4 目录，若手工编辑过工程，请先另存副本。建模脚本保存后重新打开文件，抽查骨骼变形与游戏数据的差异。

```powershell
$exe = (Get-Item -LiteralPath 'outputs/外高/外高.exe').FullName
$p = Start-Process -FilePath $exe -WorkingDirectory (Get-Location).Path -ArgumentList '--test','--rig' -WindowStyle Hidden -Wait -PassThru
if ($p.ExitCode -ne 0) {throw 'Rig capture failed'}
blender --factory-startup --disable-autoexec -b --python-exit-code 1 --python game/frog_blender.py -- --render-still
```

- `--test --frog --high` 输出角色转面、动作、第一人称和校门。`--test --gates --high` 只输出 260、261 号画面。对照页采用同一个渲染器，载入两个版本的校园数据。把旧版、新版截图文件夹路径分别作为 `game/gate_compare.py` 的两个参数即可重新生成。
- `--test --bench --1440` 在均衡档测第一人称。可追加 `--third` 测第三人称，或追加 `--fast` 测流畅档。测试完一轮先保留日志，下一轮会重写 `work/play/test.txt`。
- 上一版游戏和文档保留在 [v0.3](../outputs/外高漫游v0.3/)。上一版脚本、校园模型及导出数据在 `work/rollback_03`，恢复时按相对路径取回需要的文件。

## v0.3 场景和测试

校园仍以 Blender 工程为准。西侧连廊和楼梯的尺寸在 `src/west_link.py`，主楼弧坡在 `src/curved_entry.py`，四个内院和立面分见 `src/courtyard.py`、`src/school_facade.py`，体育馆与广场见 `src/sports_garden.py` 和 `src/square_west.py`。新增通道、上下楼和弧坡的实际移动测试在 `game/west_verify.h`。

[对照页](../outputs/外高漫游v0.3/修改前后对照.html)有 14 组固定机位，内嵌两版的 WebP 图片。先在该版本项目目录中运行带 `--test --photos --high` 参数的程序，存好两套生成的 screen201 至 screen216 系列 BMP 图，再生成页面。已有的成品对照页可以独立打开。查看上一轮接缝回放请打开 [v0.2 对照页](../outputs/外高漫游/修改前后对照.html)。

```powershell
python -X utf8 game/compare.py 'work/edition03/before/work/play' 'work/edition03/iterationC/work/play' 'work/edition03/复核对照.html'
```

性能测试路线见 `game/benchmark.h`。使用 `--test --bench` 运行 1920×1080 均衡档，可追加 `--1440`、`--fast` 或 `--high`。测试在隐藏窗口中运行，关闭垂直同步，走六段路线，每段预热 26 帧后测 150 帧。每轮结束保存 `work/play/test.txt` 再开始下一轮。不要用渲染用时的倒数代替实际显示帧率。

[v0.3 数据](../outputs/外高漫游v0.3/帧耗时实测.csv)的 gate、court、turn、bridge、gym、shade 分别代表入口中轴、教学楼内院、快速转向、西侧教学区、体育馆前和宿舍树荫。total 汇总六段的 900 帧。普通运行时在游戏设置中开启「显示帧率与耗时」查看实际帧间隔。模型和渲染效果详见[还原与测试](../outputs/外高漫游v0.3/还原与测试.md)。

## 旧版

[v0.2](../outputs/外高漫游/外高漫游.exe)可以直接运行。v0.3 更新前的文件位于 `work/rollback_02`，初版文件位于 `work/rollback_01`。如需恢复，先另存当前改动，再按相对路径取回旧工程和相应脚本。
