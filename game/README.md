# 外高

游戏成品在 [outputs/外高](../outputs/外高/)。程序运行时只需要 `外高.exe`。操作和范围见 [操作说明](../outputs/外高/操作说明.txt)。

## v0.8.5 体育馆西门的树荫

[西路取景图](../outputs/外高/校园实景/体育馆西路取景图.png)　·　[贴墙步道对照](../outputs/外高/校园实景/左旧右新%2017%20体育馆贴墙步道.png)　·　[二餐前绿篱对照](../outputs/外高/校园实景/左旧右新%2018%20二餐旁绿篱.png)

- `src/gym_west.py` 以两个种植区、两个方树穴和九个树位描述西侧步道。北段留出较高的枝下空间，门前取消花池，南段在二餐对面收成路缘低篱。`src/sports_garden.py` 将南转角的常绿树放在原有弧形绿地内。尺寸按[地面连续画面](https://www.douyin.com/video/7421188433827155209)和[航拍](https://www.douyin.com/video/7425584788305661219)估算。
- 游戏从导出的树木实例位置生成一张遮蔽贴图，给树下的铺装、树干和灌木补上柔和的暗部。树根有独立碰撞，门前没有横跨通路的花池碰撞体。
- `python -X utf8 game/check_layout.py` 检查导出后的枝叶、树干、地被和街道设施，覆盖转弯、横路及宿舍入口。Blender 中的 `src/verify_corridor.py` 检查方树穴标高、树下视线和路面净空。客户端还从八个方向接近树干，测试贴墙通道、西门横穿和两条南北路线。
- 在项目根目录运行 `.\outputs\外高\外高.exe --test --west --high`，在 `work/play` 查看 48 张上午、38 张下午和 40 张夜间画面。`screen1733.bmp` 至 `screen1748.bmp` 依次检查西路地面与俯视角度。下午、夜间同机位编号分别加 50、100。
- `python -X utf8 game/movie.py release district` 录制从北路往二餐的连续实走，按每帧位移检查碰撞。输出 60 秒、1600 × 900、每秒 60 帧的 `outputs/外高/校园实景演示.mp4`。

## v0.8.4 西北路口与宿舍入口

[路口对照](../outputs/外高/校园实景/左旧右新%2016%20西北路口.png)　·　[校道夜景](../outputs/外高/校园实景/119%20宿舍山墙夜灯.png)

`src/north.py` 的 `gable_beds` 同时定位两院外四段树池、树干、灯座和地被。原中央隔离带改成连续路面，十二棵树沿四面山墙排列，另一棵移到超市北侧的草坪。

## v0.8.3 体育馆四周与西看台绿化

[环馆四面](../outputs/外高/校园实景/左旧右新%2012%20体育馆四面绿化.png)　·　[西网内外](../outputs/外高/校园实景/左旧右新%2013%20西网内外.png)　·　[树影夜景](../outputs/外高/校园实景/左旧右新%2014%20树影夜景.png)

- `src/sports_verges.py` 生成场馆四面和西网内外的种植带。东西两列树在侧门处留出前场，北墙的树冠向道路一侧偏斜，南面绿篱跟随弯道。共用网格的树木和地被使用独立的随机序列，调整某处种植时不改变远处的树列。
- `src/sports.py` 定义西网、三处网门和四个灯杆的位置。内侧六段树池随这些位置分段。网外路边和看台后方的花池与宿舍前路、停车位分开。
- `game/check_layout.py` 检查实例变换后的树干、树冠和地被顶点，核对外墙、低枝、网门、灯杆和跑道。Blender 中的 `src/verify_corridor.py` 复测六段树池、三条砖路和北侧出口。全量游戏验证另含 24 段贴近花池、道路边缘和最外道的往返测试。
- 从项目根目录运行 `.\outputs\外高\外高.exe --test --grove --high` 以固定机位复查 40 张上午、28 张下午及 16 张夜景。三批图片从 `work/play/screen1501.bmp`、`screen1551.bmp`、`screen1601.bmp` 开始，后两批只取部分机位。v0.8.3 标签下的 `district` 录像保留了环馆至西看台的路线。
- `--online`、`--family` 和 `--reference`、`--lights` 有一部分截图编号重合。比较全部画面时先做联机和角色测试，最后生成光照测试与 4∶3 画面，或分别使用独立测试目录。

## v0.8.2 一层连廊、宿舍门前与田径场围网

[四处入口](../outputs/外高/校园实景/四处入口.png)　·　[同机位日景](../outputs/外高/校园实景/左旧右新%2009%20连廊空地宿舍和围网.png)　·　[同机位夜景](../outputs/外高/校园实景/左旧右新%2011%20四处夜景.png)

- `src/corridor.py` 把立德楼两翼和东侧转角的底层分成高台与过街段。每个过街段有两段五级石阶，平台标高 0.785 米。保留上层连廊和方亭原有的通行面。
- `src/district.py` 把桥下校道接到二餐、超市门前和宿舍之间的林带。两栋楼的入口共用连续的铺石前场，横路上方保持开放。靠体育馆一侧铺暖灰色小砖。
- `src/north.py` 按每个门廊到校道的实际模型间距布置地面分界。白线分成砖地、路缘立面和校道三段。檐灯照到门前地坪。石材和小砖的材质在 Blender 与游戏中分别实现。
- `src/sports.py` 用同一个函数制作球场和田径场的菱形围网。南边共用已有围网，两处双扇网门保留。西侧设三个带横梁的通行口，另有一个南口对着公厕前路。网格没有横穿看台楼梯。
- `game/check_layout.py` 读取导出文件验证围栏连续性、门洞净空、铺地材质和种植边界。`src/verify_corridor.py` 在 Blender 内逐级测量石阶，检查两楼间的上空、四个门廊和网门。`game/verify.h` 用角色碰撞从两个横向位置双向穿行，并检查从围网前跳起的结果。
- `.\outputs\外高\外高.exe --test --grounds --high` 按 `game/grounds_verify.h` 的固定机位输出 48 张日景及 29 张夜景。文件在 `work/play`，第一张日景是 `screen1401.bmp`，同一机位夜景编号加 50。用 `--district` 复查其余区域。

## v0.8.1 体育馆两侧与田径场

[同机位对照](../outputs/外高/校园实景/左旧右新%2005%20体育馆两侧与东直道.png)　·　[体育馆两侧](../outputs/外高/校园实景/体育馆两侧.png)　·　[从校门到操场](../outputs/外高/校园实景/从校门到操场.png)

- `src/north.py` 分别生成南侧二餐和北侧超市。楼间留出露天横路，保留二餐往教学楼的独立连廊。`src/district.py` 让体育馆东路沿 X = 37.25 米一直向北，经过看台后方。
- `src/sports.py` 以公厕前路中线和四条分道的总宽定位东直道。操场中心 X = 103.25 米，东直道第 4、5 道分界线 X = 144.63 米。看台、灯、围网边绿化、角色落点和相机同步调整。
- `src/table_tennis.py` 加入红弧腿和金属球网。`src/garden_edges.py` 生成教学楼入口的花墙和景石。广场、校名墙、宿舍门头和西侧步道也按室外影像调整。

- `src/stands.py` 以主席台中线镜像生成两组七级看台。主席台两端和看台最外侧各有楼梯。篮球场东侧保留一条步道，串起公厕和十二跨拱棚。
- `src/lidelou.py` 和 `src/gym.py` 分别生成北侧玻璃门厅和体育馆两侧圆窗下的双扇门。入口台阶可走，门扇固定。`src/district.py` 将运动区的路缘、树池、路灯和排水口放在同一套坐标上。
- `src/teaching_links.py` 在面向广场的两段门廊加了约 1.27 米高的实墙，层高 3.92 米。`src/teaching_annex.py` 用五层连廊的柱距定位三层后楼，穿堂、内院扇形铺地和卵石路相通。东、西、西南三处按相同形式补建，条纹草坪、门窗和进深依照影像估算。
- 单人和多人共享模型、碰撞和昼夜系统。服务器仍用 v0.6.0，朋友也需要更新本地客户端。

### 复查场景

在已恢复 `outputs` 工程的项目根目录中按顺序运行。模型改动后先重新导出游戏数据并构建发行版。窗口内的行走、截图和录像共用 `work/play`，每次运行都会更新测试日志。角色和联机检查有少量截图编号与光影检查重合。批量留图时先保存各组结果，或在角色和联机检查结束后重新执行 `--lights` 和 `--reference`。

- `python -X utf8 game/check_layout.py` 用导出的网格核对分道宽度、直道与公厕前路对齐、二餐和超市之间的净空、看台级数、门前台阶和树冠边界。用 Blender 禁用自动运行、后台打开校园副本，再执行 `src/verify_corridor.py` 检查连廊、台阶和穿堂，执行 `src/validate_shots.py` 检查两部动画的摄影机路径。
- `.\outputs\外高\外高.exe --test --high` 从预设地点起步，沿校道的两侧行走，检查门前台阶、穿堂、看台和连廊。加 `--night` 可在夜间复测，`--stress` 逐帧更换起跳时机。
- `.\outputs\外高\外高.exe --test --district --high` 在 09:42 记录 133 个视角，在 20:00 复拍其中 43 处。查看 1201、1209、1212 可直接对照二餐和超市、体育馆东路、公厕前路与东直道。
- 对应的 20 镜头演示为当时版本的录像。当前录制命令和路线见文首。

## v0.7.1 体积云

[操场积云](../outputs/外高/体积云/操场积云.png)　·　[逆光云边](../outputs/外高/体积云/逆光云边.png)　·　[楼前晚霞](../outputs/外高/体积云/楼前晚霞.png)　·　[月下操场](../outputs/外高/体积云/月下操场.png)

在田径场按 **O → 校园时间**，试试从 15:30 走到 16:00，向西南抬头。云会挡住太阳，掠过地面的阴影与窗上的倒影也会变。暂停时间后可以继续走动。按住时间滑杆时用低分辨率预览，松开后回到所选画质。云况按一个游戏日循环，不读取外部天气。

### 云层如何绘制

1. [cloud_noise.frag](cloud_noise.frag) 启动时在 GPU 上逐层生成 128³ 的四通道噪声体。低频梯度噪声控制大块形态，多尺度 Worley 噪声塑造云团，细噪声侵蚀边缘。场内各层随风移动，湿度和高度共同决定哪些地方会成云。
2. [cloud.frag](cloud.frag) 沿视线穿过约 1.13 至 2.82 km 高的云层，累加散射光与透射率。遇到云时再朝太阳或月亮取样，计算云体自身的遮挡。多次散射和向下的天光采用近似值。4.65 km 以上的薄云用三层切片近似。天空调色和光照参数服务于校园尺度的观感。
3. [clouds.h](clouds.h) 用立体投影缓存相邻两个游戏分钟的半球光照。每帧只更新下一分钟所需的部分行，整幅完成后再混合。转头可直接复用，位置变化按代表高度估算视差。手动跳到其他时刻会重新计算。流畅、均衡、精细分别用 896、1472、2048 像素见方的缓存，沿视线和朝光源采样的次数也不同。
4. [world.frag](world.frag) 用透射率遮挡日月和星光，玻璃反射与直接看天空共用云层。另从地面向日月采样 88 个固定高度，生成 112 × 112 的云影图。按光源角度过滤阴影边缘，再投到地面、建筑、树和人物上。校内灯具单独计算，云影只影响日月方向光。

算法参考了 Guerrilla 的 [Nubis 实时体积云](https://www.guerrilla-games.com/read/nubis-authoring-real-time-volumetric-cloudscapes-with-the-decima-engine) 和 Epic 的 [体积云光照与阴影](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-cloud-component-in-unreal-engine)。本项目用原生 OpenGL 实现，噪声由运行时生成。所有着色器随客户端打包。Blender 场景和服务端协议保持不变。

### 云层验证与录制

- `--test --cloud-check` 检查体数据的深度变化、透射率、云内明暗、云影、暂停转向、分钟步进、跨午夜和日月交替，也比较分行渲染与整幅计算的结果。追加 `--fast` 或 `--high` 切换画质。
- `--test --clouds --high` 在固定机位输出不同时间的画面。`--test --sky-bench --1440` 分别测试仰视天空时正常走时、一天 6 分钟和拖动时间滑杆的帧耗时。
- `python -X utf8 game/movie.py release cloud` 将六个实机镜头写入 `outputs/外高/体积云演示.mp4`。时长 30 秒，1600 × 900，60 帧每秒，加速校园时间。与其他录制和测试共用工作目录，请依次运行。

## v0.7.0 校园昼夜

[时间面板](../outputs/外高/界面截图/15%20校园时间.png)　·　[门厅](../outputs/外高/昼夜光影/立德楼门厅.png)　·　[黄昏](../outputs/外高/昼夜光影/楼前黄昏.png)　·　[校门夜景](../outputs/外高/昼夜光影/校门夜景.png)

- 按 **O → 校园时间**，或按 **Esc → 游戏设置 → 校园时间**。点击时刻预设、拖动时间轴或用两侧按钮微调。暂停与恢复只影响本机时钟。打开时间面板时可观察实时变化，在按住滑杆期间停表。按 Esc 回上层，O 关闭设置。重新启动恢复到 09:30 和 24 分钟一天。
- [daylight.h](daylight.h) 独立管理一天中的分钟数、周期和光源方向。东为 +X，北为 +Y，取春秋分附近的简化太阳轨道，约 06:00 日出、18:00 日落。月亮在太阳对面。这里的时间不对应现实日期、经度或天气。时间暂停后仍可活动和聊天，联机包中没有新增时钟字段。
- [scene.h](scene.h) 为校区和近景分别生成阴影深度图。改变时刻立即刷新，正常走时按角度和位置复用。角色使用独立动态阴影。校门前投光灯单独生成石球和车辆的固定投影。夜灯按每格 6 m 的平面网格筛选，距离和方向在片元着色器计算。其余局部灯没有逐盏绘制阴影图。小地图保留白天底色以便辨认道路。
- [world.frag](world.frag) 处理天色、云层、月亮、玻璃、地面、植被和灯具。室内仅模拟从外部可见的浅景。游戏门厅用视线求交近似玻璃后的纵深，Blender 工程内有相应灯带、立柱和隔扇。室内没有新增可行走空间。
- 彩色缓冲使用 RGBA16F。[glow.frag](glow.frag) 提取高亮和可见天空，[post.frag](post.frag) 叠加环境遮蔽、柔光、逆光散射并压低高光溢出。流畅档跳过光束采样，保留昼夜和局部灯光。
- [材质来源与用途](../src/surfaces/README.md) 列出六组 CC0 资源。校园文件内含 17 张原始贴图。灯具和辅助光放在同一工程里，灯光在两个动画场景共享。游戏昼夜控制由客户端执行，原有两段 Blender 摄影机动画保留白天照明。

### 验证与录制

- `--test --lights --high` 和 `--test --lights --fast` 检查调时、跨日、暂停像素稳定性、阴影复用及夜间照明，输出同机位的多个时段。`--test --reference --high` 按 4∶3 输出三处外观细节。
- `--test --ui` 在六种尺寸下测试时间面板、拖动、失焦、预设、暂停漫游和恢复。`--test --bench --1440 --night` 测试夜间帧耗时。执行 `python -X utf8 game/check_layout.py` 核实网格、灯位、贴图通道和植物通行区域。
- `python -X utf8 game/movie.py release day` 用 FFmpeg 记录 32.5 秒实机画面。前 23.5 秒加速时间展示光影，最后 9 秒使用真实菜单和漫游输入。文件写入 `outputs/外高/昼夜光影演示.mp4`。
- 两个客户端都加 `--test --duo --loopback`，访客另加 `--visitor`，用独立的工作目录和相同的 `WAIGAO_TEST_DIR` 连接专用空房间。房主停在夜间，访客白天移动，双方检查聊天、位置同步及各自时钟。省略 `--loopback` 时仍沿用以前的公网测试方式。

### 光影参考

日月方向与世界时间的关系可参阅 [Iris 的时间与方向参数](https://shaders.properties/current/reference/uniforms/world/)，从光源方向生成深度图的原理见 [Iris 阴影阶段](https://shaders.properties/current/reference/programs/shadow/)。将阴影精度集中在近处的思路参考了 [Microsoft 的级联阴影说明](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/cascaded-shadow-maps)。从可见天空朝太阳采样的原理见 [NVIDIA GPU Gems 3 第 13 章](https://developer.nvidia.com/gpugems/gpugems3/part-ii-light-and-shadows/chapter-13-volumetric-light-scattering-post-process)。代码使用项目原生 OpenGL 渲染器实现。

## v0.6.2 输入与设置

- 游戏设置只能在设置页更改。O 或暂停菜单打开页面。画质、窗口与无边框全屏、垂直同步、帧率显示、视角、漫游界面和脚步声使用鼠标点击。多人漫游时，T 和回车进入聊天。角色正面观察仍用 C，和第一、第三人称偏好分开。
- 鼠标灵敏度使用 [sensitivity.h](sensitivity.h)。保留原始转速 0.00185 弧度/计数，界面显示 1.514。数值为 1 时，横纵轴每计数均转动 0.070°。再次确认未改动的数值会保留精确转速。
- 点击数值框可输入或粘贴小数，点击两侧微调按钮每次改变 0.001。滑杆低速段更细。数字输入独占键盘，按 Esc 可放弃草稿。设置仅在本次运行中有效。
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

六组视口截图分别从 screen300、320、340、360、380、400 开始。每组依次是开始画面、地图、设置、操作指南、漫游界面、奶蛙视角、暂停、夜晚和傍晚时间面板、定时漫游。另有 screen310 至 315 的起点、楼层、暂停悬停与空白状态、站立姿态。screen316 和 317 分别展示拖动滑杆和输入灵敏度。测试里帧率显示采用固定帧间隔样本，仅用于检查排版及计算。独立启动测试对 `work/play/独立运行测试/外高.exe` 的副本执行 `python -X utf8 game/smoke.py`。加上 `--online` 可在临时目录中启动独立回环服务器，使用正式消息循环检查起名、选择、灵敏度输入、视角切换、两种聊天入口和离开，再运行原有检查。需要当前 Python 环境已安装 server/requirements.txt 中的依赖。

修改前的 v0.5 程序和源码保留在 `work/ui051/before`。可直接运行其中的 `outputs/外高/外高.exe`。需要恢复工程时，先另存后续改动，再按相对路径取回 v0.5 版本。更早的 v0.4 版本保留在 `work/ui05/before`。

## 重新构建

首次克隆时，先在仓库根目录运行 `python -X utf8 src/sync_models.py --restore`，还原校园和奶蛙工程，已有的工作文件会保留。

在项目根目录用 PowerShell 运行。当前版本使用 Zig 0.14.1 的 C++ 驱动、Windows 系统库、Python 3.14、Pillow 和 Blender 5.3.1。把下方两个程序名换成本机可执行文件路径，或使用 PATH 里的同名命令。

```powershell
.\game\build.ps1 -Zig zig -Blender blender -Export -Release
```

- `-Export` 在后台以只读方式打开还原到 `outputs/` 的[校园工程](../models/三门峡市外国语高级中学.blend)，读取第一个场景的共享网格、实例变换和材质。生成物写入 `work/play`。仅游戏副本收起东侧伸缩门。工程变更后重新导出。
- `-Release` 编译优化版，把网格、灯位、纹理和着色器打包到成品程序。调试时可以省略这个参数，从项目根目录运行 `work/play/walk.exe`，它直接读取开发目录中的着色器和网格。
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

### 晨昏校园穿越

在 Windows 上用与当前源码配套的 `outputs/外高/外高.exe` 录制。需要 Zig、Python、FFmpeg（含 libx264）和 ffprobe。可用 `--zig` 和 `--game` 指定本机文件路径。

```powershell
python -X utf8 game/flight.py --width 960 --samples 1 --output 'work/play/试飞.mp4'
python -X utf8 game/flight.py --width 3840 --samples 16
```

第二条命令生成 `outputs/外高/全景穿越·晨昏校园.mp4`，时长 60 秒，每秒 60 帧，只有一条 H.264 视频轨。录制会保留已有文件，重拍时请用 `--output` 换一个文件名。

[flight.py](flight.py) 中的 `POSITION`、`LENS`、`CLOCK` 分别控制航线、镜头和校园时间。清晨 5 点 52 分从校门出发，穿过西教学楼门廊和二餐、超市之间的通道，沿体育馆西路爬升至宿舍上空。随后俯冲到田径场，掠过球场和东连廊，晚上 8 点 20 分回望校门。

[fpv.cpp](fpv.cpp) 在临时目录中编译录制程序，沿用游戏渲染器和成品程序内的资源包。镜头使用高画质，隐藏角色、角色投影和界面。每帧按固定时间采样，在近景加密采样，再把画面直接送给 FFmpeg。录制不修改游戏程序、模型、设置或存档。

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

[奶蛙工程](../models/奶蛙.blend)可以直接打开，也可以从游戏资源和 240 帧动作记录重建。下面的命令会写入 `outputs/外高/奶蛙.blend`，若手工编辑过工程，请先另存副本。建模脚本保存后重新打开文件，抽查骨骼变形与游戏数据的差异。

```powershell
$exe = (Get-Item -LiteralPath 'outputs/外高/外高.exe').FullName
$p = Start-Process -FilePath $exe -WorkingDirectory (Get-Location).Path -ArgumentList '--test','--rig' -WindowStyle Hidden -Wait -PassThru
if ($p.ExitCode -ne 0) {throw 'Rig capture failed'}
blender --factory-startup --disable-autoexec -b --python-exit-code 1 --python game/frog_blender.py -- --render-still
```

- `--test --frog --high` 输出角色转面、动作、第一人称和校门。`--test --gates --high` 只输出 260、261 号画面。对照页采用同一个渲染器，载入两个版本的校园数据。把旧版、新版截图文件夹路径分别作为 `game/gate_compare.py` 的两个参数即可重新生成。
- `--test --bench --1440` 在均衡档测第一人称。可追加 `--third` 测第三人称，或追加 `--fast` 测流畅档。测试完一轮先保留日志，下一轮会重写 `work/play/test.txt`。
## v0.3 场景和测试

校园仍以 Blender 工程为准。西侧连廊和楼梯的尺寸在 `src/west_link.py`，主楼弧坡在 `src/curved_entry.py`，四个内院和立面分见 `src/courtyard.py`、`src/school_facade.py`，体育馆与广场见 `src/sports_garden.py` 和 `src/square_west.py`。新增通道、上下楼和弧坡的实际移动测试在 `game/west_verify.h`。

旧对照工具使用两组固定机位。分别在要比较的版本运行 `--test --photos --high`，将两套 screen201 至 screen216 系列 BMP 图保存在独立的临时目录，再用 `game/compare.py` 生成内嵌 WebP 图片的对照页。

```powershell
python -X utf8 game/compare.py 'work/edition03/before/work/play' 'work/edition03/iterationC/work/play' 'work/edition03/复核对照.html'
```

性能测试路线见 `game/benchmark.h`。使用 `--test --bench` 运行 1920×1080 均衡档，可追加 `--1440`、`--fast` 或 `--high`。测试在隐藏窗口中运行，关闭垂直同步，走六段路线，每段预热 26 帧后测 150 帧。每轮结束保存 `work/play/test.txt` 再开始下一轮。不要用渲染用时的倒数代替实际显示帧率。

v0.3 性能记录的 gate、court、turn、bridge、gym、shade 分别代表入口中轴、教学楼内院、快速转向、西侧教学区、体育馆前和宿舍树荫。total 汇总六段的 900 帧。普通运行时在游戏设置中开启「显示帧率与耗时」查看实际帧间隔。

## 查找历史版本

在 [GitHub Releases](https://github.com/H2SO4xSO3/Waigao/releases) 查看已发布的客户端和好友包。源代码和模型按 Git 历史保存。本机旧版目录、旧安装包和测试缓存会在新版校验通过后清理，早期未发布的程序不保证能下载。
