from PIL import Image,ImageFont,ImageDraw,ImageFilter
from pathlib import Path
root=Path(__file__).resolve().parent.parent
fonts=Path('C:/Windows/Fonts')
gold='#FFDF90'; white='#FFFFFF';navy='#041424'
S=2
def font(file,size):return ImageFont.truetype(str(fonts/file),int(S*size))
song='STZHONGS.TTF';brush='STXINGKA.TTF';sans='msyhbd.ttc';eng='georgia.ttf'
def rule(x,y,X,Y,w,col=gold):d.line([x*S,y*S,X*S,Y*S],fill=col,width=w*S)
def words(txt,face,sz,x,y,space=0,col=white,center=False):
 ft=font(face,sz)
 adv=[ft.getlength(c) for c in txt]
 x*=S;y*=S
 if center:x-=(sum(adv)+space*S*(len(txt)-1))*.5
 for c,w in zip(txt,adv):
  d.text((round(x),round(y)),c,font=ft,fill=col,anchor='lm')
  x+=w+space*S
def diamond(x,y,r=5):
 d.polygon([(S*(x+dx),S*(y+dy))for dx,dy in ((0,r),(r,0),(0,-r),(-r,0))],fill=gold)
for k in [0,2,3,4,5,6,7]:
 im=Image.new('RGBA',(1920*S,1080*S));d=ImageDraw.Draw(im)
 if k==0:
  words('河南 · 三门峡',song,34,960,365,8,gold,True)
  rule(647,365,783,365,2);rule(1137,365,1273,365,2)
  diamond(783,365);diamond(1137,365)
  words('三门峡市外国语高级中学',song,100,960,508,8,white,True)
  words('SANMENXIA FOREIGN LANGUAGE HIGH SCHOOL',eng,27,960,643,5.1,white,True)
 elif k==7:
  words('拒绝平庸  追求卓越',brush,143,960,472,4,white,True)
  rule(670,624,941,624,2);rule(979,624,1250,624,2);diamond(960,624,8)
  words('三门峡市外国语高级中学',song,43,960,707,6,gold,True)
 else:
  name,en={2:('卓越广场','EXCELLENCE SQUARE'),3:('教学区','ACADEMIC BUILDINGS'),4:('体育馆','GYMNASIUM'),5:('田径场','TRACK AND FIELD'),6:('学生宿舍','RESIDENCE COURTYARDS')}[k]
  rule(130,845,196,845,5)
  words(name,song,64,126,908,5)
  words(en,eng,26,129,977,3.64,gold)
 sh=Image.new('RGBA',im.size,(3,26,49,255));sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(6*S)).point(lambda a:round(a*.85)))
 layer=Image.new('RGBA',im.size)
 layer.alpha_composite(sh,(1*S,3*S));layer.alpha_composite(im)
 layer.save(root/'work'/'north'/('type%d.png'%k))
