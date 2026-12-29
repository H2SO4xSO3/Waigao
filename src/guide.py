"""Build a local-only, relative-path guide to the original campus renders and chaptered films."""
import base64,json,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent.parent
src=root/'src'
dest=root/'outputs'
gallery=dest/'校园图集'
tmp=root/'work'/'north'/'checks'
stills=sorted(gallery.glob('*.png'))
assert len(stills)==20
native=gallery/'Cycles 原生渲染'
stills.extend(native/(k+'.png') for k in ['校门全景','校名墙近景','西北生活区','西院花园'])
# Clip index and in-point in seconds.
where=[(0,0),(1,0),(0,5),(1,5),(1,10),(0,10),(1,15),(1,50+8),(1,71),(0,20),(0,25),(1,45),(0,30),(1,40),(1,20),(1,25),(1,30),(1,35),(1,50),(1,76),(1,0),(0,5),(1,40),(1,35)]
cards=[]
for i,p in enumerate(stills):
 thumb=tmp/('web%02d.webp'%i)
 if not thumb.exists() or thumb.stat().st_mtime<p.stat().st_mtime:
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-threads','2','-i',str(p),'-vf','scale=352:198:flags=lanczos','-frames:v','1','-c:v','libwebp','-quality','84',str(thumb)],check=True,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
 data='data:image/webp;base64,'+base64.b64encode(thumb.read_bytes()).decode('ascii')
 cards.append(dict(src=p.relative_to(dest).as_posix(),small=data,title=p.stem.split(' · ')[-1],film=where[i][0],at=where[i][1]))
for item in cards:
 item['title']={'体育馆与西北院落':'体育馆与学生宿舍','双院与错位楼群':'宿舍双院与错位楼群','西院南楼':'宿舍西院南楼','西北生活区':'学生宿舍区','西院花园':'宿舍西院花园','主楼镂空檐架':'立德楼镂空檐架'}.get(item['title'],item['title'])
marks=[('宿舍西院',17.76,39.52,14),('宿舍东院',35.43,29.31,23),('田径场',54.98,31.26,11),('体育馆',40.26,43.82,10),('西侧低楼',22.15,55.57,15),('立德楼',55.15,51.26,19),('东连廊',70.01,47.43,8),('西教学楼',33.46,68.12,7),('卓越广场',61.86,71.36,6),('校门',71.27,83.25,2)]
import math
exec((src/'shots.py').read_text(encoding='utf-8-sig'),globals())
videos=[]
for name,filename,cuts in [('校园宣传片','三门峡外高·校园宣传片.mp4',[(row[0],120,None) for row in shots]),
                           ('校园漫游','从校门到西北院落·校园漫游.mp4',tour_chapters())]:
 t=0; items=[]
 for title,n,_ in cuts:
  items.append([title,int(t/24)])
  t+=n
 videos.append(dict(name=name,path=filename,chapters=items))
out=(src/'guide.html').read_text(encoding='utf-8-sig').replace('__DATA__',json.dumps([cards,marks,videos],ensure_ascii=False,separators=(',',':')))
(dest/'校园导览.html').write_text(out,encoding='utf-8')
print('Guide ready:',len(cards),'views',len(marks),'pins',len(videos),'films')

