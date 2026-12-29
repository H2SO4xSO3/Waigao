"""Embed four independent game captures in one portable gate comparison page."""
from pathlib import Path
import base64,json,subprocess as sp,sys
root=Path(__file__).resolve().parents[1]
before,after=map(Path,sys.argv[1:3])
dest=root/'outputs/外高/校门对照.html'
items=[
(260,'东侧入口','东侧入口 · 从校外看向门岗','去掉竖起的黄色升降杆和地上的电机箱','参照截图里的校名墙、铭牌和门岗位置设置视角。银色伸缩门仍收在墙边，沿着它和保卫厅之间的空地能走进学校。'),
(261,'西侧入口','西侧入口 · 从校外看向门岗','去掉横在车道上的黄色栏杆和底座','这里和东侧一起更新。银色伸缩门沿用展开的样子，白色活动护栏和门岗外的防撞短柱保留。要从车道进校园，可从东侧通行。')]
def picture(folder,i):
    capture=folder/f'screen{i}.bmp'
    data=sp.check_output(['ffmpeg','-v','error','-nostdin','-i',str(capture),'-frames:v','1','-pix_fmt','yuv420p','-c:v','libwebp','-quality','93','-compression_level','5','-f','webp','pipe:1'],creationflags=getattr(sp,'CREATE_NO_WINDOW',0))
    assert data[8:12]==b'WEBP'
    return 'data:image/webp;base64,'+base64.b64encode(data).decode('ascii')
rows=[[*d,picture(before,i),picture(after,i)] for i,*d in items]
assert all(r[-2]!=r[-1] for r in rows)
page=(root/'game/comparison.html').read_text(encoding='utf-8-sig')
for a,b in [
    ('三门峡外高 · 同机位对照','三门峡外高 · 校门两侧'),
    ('0.2 → 0.3','0.3 → 0.4'),('旧版 0.2','旧版 0.3'),('新版 0.3','新版 0.4'),
    ('14 组游戏实拍','2 组同机位画面'),('图中尺寸取自模型，实际距离为估算。','使用同一渲染器，分别载入两版校园模型。'),
    ('show(0);slide(36);','show(0);slide(0);'),
    ("data-s=\"47\"","data-s=\"55\""),("s==='47'","s==='55'"),
    ('__FRAMES__',json.dumps(rows,ensure_ascii=False,separators=(',',':')))]:
    assert a in page,a
    page=page.replace(a,b)
dest.write_text(page,encoding='utf-8')
assert dest.read_text(encoding='utf-8').count('data:image/webp;base64,')==4
print(dest.name,dest.stat().st_size)

