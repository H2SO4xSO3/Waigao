# 外高

三门峡市外国语高级中学商贸路校区的 Windows 3D 漫游游戏。可离线单人探索，也能邀请朋友一起逛校园。

## v0.8.1 · 从体育馆到田径场

[下载 Windows 版和好友包](https://github.com/H2SO4xSO3/Waigao/releases/tag/v0.8.1)　·　[操作说明](outputs/外高/操作说明.txt)　·　[同机位对照，左旧右新](outputs/外高/校园实景/左旧右新%2005%20体育馆两侧与东直道.png)

![二餐与超市、体育馆东路、西侧校道和田径场东直道](outputs/外高/校园实景/体育馆两侧.png)

| 快捷键 | 推荐路线 |
| --- | --- |
| **6** 体育馆前 | 向西绕到[二餐和超市](outputs/外高/校园实景/29%20二餐与超市.png)，穿过[两楼之间的横路](outputs/外高/校园实景/30%20两楼之间.png)。回到体育馆，沿[东门外的校道](outputs/外高/校园实景/31%20体育馆东路.png)向北直走，经过看台到校北。 |
| **5** 乒乓球场 | 从[蓝面红腿的球台](outputs/外高/校园实景/38%20树荫下的乒乓球台.png)走向篮球场。可以穿过[围网中门](outputs/外高/校园实景/35%20从篮球场走进跑道.png)，也可以走到东侧，从[公厕和拱棚前的路](outputs/外高/校园实景/32%20公厕前路与东直道.png)直进跑道。 |
| **7** 田径场 | 在东侧直道回头看[南弯的投掷区和跳远道](outputs/外高/校园实景/34%20南弯投掷区与跳远道.png)。转向[西看台](outputs/外高/校园实景/10%20看台全景.png)，穿过草坪，再绕到[东院学生公寓](outputs/外高/校园实景/41%20东院学生公寓.png)。 |
| **3** 西教学楼 | 从[门廊](outputs/外高/校园实景/05%20教学楼门廊.png)走进内院，沿石径穿过[五层连廊](outputs/外高/校园实景/06%20五层连廊.png)和[三层后楼](outputs/外高/校园实景/07%20三层后楼.png)，再去看[西南教学楼入口](outputs/外高/校园实景/37%20西南教学楼入口.png)。 |

[从校门到操场](outputs/外高/校园实景/从校门到操场.png)　·　[运动区和教学楼九景](outputs/外高/校园实景/九处实景.png)　·　[二餐与超市夜景](outputs/外高/校园实景/51%20二餐与超市夜景.png)　·　[调节校园时间](outputs/外高/界面截图/15%20校园时间.png)

操场、看台、球门和灯杆相对上一版整体向东平移了 9.25 米。保留原有八道和 400 米一圈的比例，公厕前路中线对准第 4、5 道的分界线。平移量是模型中的数值，建筑间距、门窗和绿化参考照片与视频估算。

本次更新只改校园外景。单人和多人共用模型，联机时请一起更新客户端。

## 体积云

![上午九点半的田径场](outputs/外高/体积云/操场积云.png)

按 **7** 到田径场，朝西看台抬头。上午 **09:30** 左右能看到云影掠过草坪。下午 **15:45** 左右，太阳从积云边缘隐去。天黑后，朝东南方向还能看到月亮从云后升起。

[逆光云边](outputs/外高/体积云/逆光云边.png)　·　[楼前晚霞](outputs/外高/体积云/楼前晚霞.png)　·　[月下操场](outputs/外高/体积云/月下操场.png)

按 **O → 校园时间**。拖动时间轴，或用 **− / ＋** 微调一分钟。点 **暂停时间** 再按 **O** 返回，云、云影和日月会停在此刻，仍可走动和转头。选择 **恢复时间** 后继续走时。三档画质都能看到体积云，想看云层细节可以选「精细」。

### 校园昼夜

| 想看什么 | 试试这个时刻 | 漫游中按键 |
| --- | --- | --- |
| [立德楼雨篷和玻璃门](outputs/外高/昼夜光影/立德楼门厅.png) | 09:30 | **0**，走近台阶 |
| [栏杆在地上的投影](outputs/外高/昼夜光影/东连廊日照.png) | 09:30 | **4**，东连廊二层 |
| [雪松与楼前晚霞](outputs/外高/昼夜光影/楼前黄昏.png) | 17:40 | **0**，往东走到绿篱旁再回望 |
| [田径场落日](outputs/外高/昼夜光影/田径场日落.png) | 17:40 | **7**，转向西看台 |
| [校门、石球和路灯](outputs/外高/昼夜光影/校门夜景.png) | 21:00 | **2**，退到校门对面 |

默认 24 分钟过一天，另有 6 分钟和 60 分钟两档。漫游和时间面板会走时，打开其他菜单、拖动滑杆或切出游戏时暂时停表。联机时各自调节。重新启动后恢复默认值。

云和风按游戏时钟循环，不连接天气服务。建筑和绿化按外观估算。学校名称代替照片中被遮挡的临时标语。夜间灯位、窗内亮灯和日月运行是模拟效果。游戏将 [CC0 贴图](src/surfaces/README.md) 与几何、灯光数据和着色器一起打包，可离线运行。

![五个联机角色在卓越广场](outputs/外高/联机截图/五人同屏.png)

## Blender 工程

打开文件链接并下载原始文件，即可在 Blender 中编辑。两份工程都用 Blender 5.3.1 复核过，可单独打开。

| 工程 | 内容 |
| --- | --- |
| [三门峡市外国语高级中学.blend](models/三门峡市外国语高级中学.blend) | 校园建筑、道路、绿化和两个动画场景，包含校园宣传片和从校门到学生宿舍西院的漫游 |
| [奶蛙.blend](models/奶蛙.blend) | 可编辑的蒙皮和 18 根骨骼，含 240 帧角色动画。骨架默认隐藏，可在大纲视图中显示 |

其他四个角色由 [family_mesh.py](game/family_mesh.py) 生成，网格保存在 [family.mesh](game/family.mesh)。

## v0.6.2 · 游戏设置与鼠标灵敏度

按 **Esc → 游戏设置** 或按 **O** 打开设置页。画质、显示模式、垂直同步、帧率显示、视角、漫游界面、脚步声和鼠标灵敏度都在这里用鼠标调节。多人漫游时，**T** 和 **回车** 都能发起聊天。

鼠标灵敏度默认显示 **1.514**。点击右侧数值输入或粘贴小数，最多三位小数。按回车或点击其他位置确认，按 Esc 取消输入。也可以拖动滑杆，或点击两侧按钮微调。点击「恢复默认」即可回到原来的转速。设置在本次运行期间有效。

[游戏设置](outputs/外高/界面截图/07%20游戏设置.png) · [数值输入](outputs/外高/界面截图/13%20输入灵敏度.png) · [拖动滑杆](outputs/外高/界面截图/14%20拖动滑杆.png) · [操作指南](outputs/外高/界面截图/08%20操作指南.png)

## 和朋友一起玩

从 [Releases](https://github.com/H2SO4xSO3/Waigao/releases) 下载 Windows x64 程序。v0.8.1 客户端沿用 v0.6.0 服务器。单人或加入朋友的房间只需游戏客户端，房主另需独立服务器。启动后点击画面即可选择模式。

1. 房主打开服务器，开启公网房间。等状态就绪，点「复制邀请」，私发给朋友。房主电脑需要已有 cloudflared。
2. 双方进入「多人游戏」，输入不同昵称，再从奶蛙、奶蛋、小奶蛙、奶鼠和奶豆中选择一个。房主点「本机房间」，朋友复制邀请后点「粘贴邀请加入」。
3. **T / 回车** 聊天，**M** 看地图和玩家位置。在「游戏设置 → 漫游视角」切换人称。按 **Esc** 可复制邀请或离开房间。管理窗口关闭后房间仍在运行，关服请点「关闭房间」。

每个房间最多 12 人。公网连接经过 Cloudflare 临时隧道。请保持房主电脑开机联网，重开房间后需要更新邀请。

[操作说明](outputs/外高/操作说明.txt) · [服务器](server/README.md) · [选角](outputs/外高/联机截图/选择形象.png) · [聊天](outputs/外高/联机截图/聊天.png) · [地图](outputs/外高/联机截图/玩家地图.png)

单人游戏用 WASD 移动，鼠标转向，Shift 跑步，空格跳跃。**C** 看角色正面，**B** 是原奶蛙的亮掌动作。四个新角色保持自然站姿，移动时有各自的步态。

## v0.5.2 · 东教学楼外

沿用原来的砖柱和铁栏杆，围栏随道路转折，草地留在校内。12 棵行道树移到人行道靠路缘的一侧，树池采用方形格栅。位置根据实拍和现有场景估算。

[东向西](outputs/外高/商贸路东段/东向西.png) · [沿街展栏](outputs/外高/商贸路东段/沿街展栏.png) · [从校门向东](outputs/外高/商贸路东段/校门向东.png) · [俯视](outputs/外高/商贸路东段/俯视.png)

## 从源码构建

本次使用 Blender 5.3.1、Zig 0.14.1、Python 3.14、NumPy 和 Pillow。克隆仓库后，在项目根目录使用 PowerShell 运行以下命令。第一步仅将缺少的工程还原到 `outputs/`，保留已有文件。

```powershell
python -X utf8 src/sync_models.py --restore
if ($LASTEXITCODE -ne 0) { throw 'Model restore failed' }
.\game\build.ps1 -Zig zig -Blender blender -Export -Release
```

输出为 `outputs/外高/外高.exe`。如需从脚本重新生成校园，先备份手工编辑的版本，再运行 `blender --factory-startup --disable-autoexec --background --python-exit-code 1 --python src/campus.py -- no_cache`。重新生成时 Windows 字体目录需要有 STXINGKA.TTF、STZHONGS.TTF、simhei.ttf 和 arialbd.ttf。

### 更新模型

在 `outputs/` 中编辑工作文件。保存后运行 `python -X utf8 src/sync_models.py --update --blender blender`，将最后一个参数换成本机 Blender 路径也可以。脚本会清理文件浏览器中记住的本机目录，检查外部引用并为有改动的工程生成 `models/` 副本。运行 `python -X utf8 src/sync_models.py` 可以只做核对。

提交前重新打开副本检查场景和动画，将变更的工程、[哈希清单](models/manifest.json) 和相关源码一起提交。若在 `models/` 中直接编辑了工程，请先保留该版本并核对两边的改动，脚本不会直接覆盖它。

## 验证

```powershell
python -X utf8 game/check_layout.py
$exe = (Get-Item -LiteralPath 'outputs/外高/外高.exe').FullName
foreach ($test in @('--cloud-check --high','--cloud-check','--cloud-check --fast','--clouds --high','--lights --high','--reference --high','--street --high','--stress','--ui','--family --high')) {
    $p = Start-Process -FilePath $exe -WorkingDirectory (Get-Location).Path -ArgumentList "--test $test" -WindowStyle Hidden -Wait -PassThru
    if ($p.ExitCode -ne 0) { throw "Failed $test" }
    Get-Content -LiteralPath work/play/test.txt -Tail 2
}
```

[游戏代码与构建说明](game/README.md) · [界面规范](DESIGN.md) · [校园生成脚本](src/campus.py) · [商贸路与校门](src/approach.py)

`game/README.md` 里提到的历史视频、旧版本对照和工作目录由本地保留。仓库只包含项目文件和选定的实机画面。
