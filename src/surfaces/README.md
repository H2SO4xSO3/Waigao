# 校园表面材质

这里保存 17 张 1024 × 1024 贴图及其 [SHA-256 清单](sha256.json)。它们来自 Poly Haven，按 [CC0 许可](https://polyhaven.com/license)使用。原始文件名与作者见下表。校园建筑、校名、角色和游戏代码不在这组贴图的许可范围内。

| 原始资源 | 作者 | 本项目的用途 |
| --- | --- | --- |
| [Asphalt 07](https://polyhaven.com/a/asphalt_07) | Charlotte Baglioni | 商贸路沥青，操场塑胶面颗粒 |
| [Concrete Floor Worn 001](https://polyhaven.com/a/concrete_floor_worn_001) | Dimitrios Savva、Rico Cilliers | 步道、石球和部分墙面微表面 |
| [Granite Tile 03](https://polyhaven.com/a/granite_tile_03) | Charlotte Baglioni | 立德楼台阶及平台 |
| [Granite Tile 04](https://polyhaven.com/a/granite_tile_04) | Amal Kumar | 广场及两侧铺装 |
| [Grass Ground](https://polyhaven.com/a/grass_ground) | Charlotte Baglioni | 校园草地和足球场 |
| [Fir Tree 01](https://polyhaven.com/a/fir_tree_01) | Rob Tuytel、Rico Cilliers | 仅使用枝梢颜色和透明度图，雪松树干、枝条和叶片位置由建模脚本生成 |

前五项各含漫反射颜色、OpenGL 法线和粗糙度。最后一项只取两张枝梢 PNG。建模时，[surfaces.py](../surfaces.py) 校验每个文件，把贴图打包到 Blender 工程，材质节点按米制坐标映射。工程中的贴图记录使用相对路径。

[游戏导出脚本](../../game/extract.py) 从已打包的工程读取贴图。前五层依次存储归一化亮度、法线 XY 和粗糙度。第六层存储枝梢颜色与透明度。阔叶细节使用固定种子在程序启动时生成。运行游戏不需要联网下载。
