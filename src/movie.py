# -*- coding: utf-8 -*-
from pathlib import Path
import math,sys,os,time,subprocess
root=Path(__file__).resolve().parent.parent
os.chdir(root);src=root/'src';wd=root/'work'
sys.path.insert(0,str(wd/'vendor'))
import moderngl as gl
import numpy as np
from PIL import Image
exec((src/'shots.py').read_text(encoding='utf-8-sig'),globals())
video='film' in sys.argv
roof='roof' in sys.argv
campus_reel='reel' in sys.argv
west='west' in sys.argv
corridor='corridor' in sys.argv
dest=root/'outputs'
screen_test=corridor or roof or campus_reel or west
W,H=(1920,1080) if video or 'hd' in sys.argv else (960,540)
if video:W,H=3840,2160
if 'poster' in sys.argv:W,H=3840,2160
S=4 if (video or 'hd' in sys.argv or W>2000) else 2
ctx=gl.create_standalone_context(require=430)
print(ctx.info['GL_RENDERER'],flush=True)
def unit(v):return v/np.linalg.norm(v)
def basis(gaze):
 f=unit(np.array(gaze));r=unit(np.cross(f,[0,0,1]));u=np.cross(r,f);return np.array([r,u,-f])
def mat(m):return np.ascontiguousarray(m.T,np.float32).tobytes()
def view(eye,aim):
 R=basis(np.subtract(aim,eye))
 M=np.eye(4);M[:3,:3]=R;M[:3,3]=-R@np.array(eye)
 return M
def read(s):return (src/s).read_text(encoding='utf-8-sig')
sun=unit(np.array([.51,-.59,.73]))
def lightspace(center,span):
 M=view(center+sun*535,center)
 P=np.diag([2/span,2/span,-2/1070,1]);P[2,3]=-1
 return P@M
m1=lightspace(np.array([0,153,11]),533)
m2=lightspace(np.array([0,47,11]),136)
vs=read('stage.vert');fs=read('stage.frag')
quad="""#version 430
out vec2 screen;
void main(){vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);screen=p;gl_Position=vec4(p,0,1);}
"""
stage=ctx.program(vertex_shader=vs,fragment_shader=fs)
shadow=ctx.program(vertex_shader=vs,fragment_shader='#version 430\nvoid main(){}')
sky=ctx.program(vertex_shader=quad,fragment_shader=fs.replace('#version 430','#version 430\n#define SKY'))
post=ctx.program(vertex_shader=quad,fragment_shader=read('finish.frag'))
skyvao=ctx.vertex_array(sky,[]);postvao=ctx.vertex_array(post,[])
prims=[];sheets=[]
bank=np.load(wd/'north'/'stage.npz')
for k in range(len(bank.files)//2):
 v,m=bank['v%d'%k],bank['m%d'%k]
 vb=ctx.buffer(v.tobytes());mb=ctx.buffer(m.tobytes())
 va=ctx.vertex_array(stage,[(vb,'3f 3f 4f','pos','norm','color'),(mb,'4f 4f 4f /i','a','b','c')])
 sh=ctx.vertex_array(shadow,[(vb,'3f 12x 4f','pos','color'),(mb,'4f 4f 4f /i','a','b','c')])
 (sheets if v[0,9]==10 else prims).append((va,sh,len(m)))
bank.close()
def depthmap(M,size):
 depth=ctx.depth_texture((size,size));depth.compare_func='<=';depth.repeat_x=depth.repeat_y=False
 depth.filter=(gl.LINEAR,gl.LINEAR)
 fbo=ctx.framebuffer([],depth);fbo.use();ctx.enable(gl.DEPTH_TEST);fbo.clear(depth=1.)
 shadow['mvp'].write(mat(M));shadow['clockTime'].value=0.
 for _,sh,n in prims:sh.render(instances=n)
 return depth
D1=depthmap(m1,8192);D2=depthmap(m2,4096)
noise=ctx.texture((256,256),1,np.random.default_rng(580).integers(0,256,(256,256),dtype='u1').tobytes())
mult=ctx.framebuffer([ctx.renderbuffer((W,H),4,samples=S)],ctx.depth_renderbuffer((W,H),samples=S))
col=ctx.texture((W,H),4);zmap=ctx.depth_texture((W,H));zmap.compare_func='';zmap.filter=(gl.NEAREST,gl.NEAREST)
zmap.repeat_x=zmap.repeat_y=False;col.repeat_x=col.repeat_y=False
resolved=ctx.framebuffer([col],zmap)
final=ctx.simple_framebuffer((W,H),components=4)
for prog in (stage,sky):
 prog['sun'].value=tuple(sun);prog['noiseTex'].value=3
stage['light'].write(mat(m1));stage['closer'].write(mat(m2));stage['depth'].value=1;stage['detail'].value=2
post['src'].value=4;post['zbuf'].value=5;post['typeLayer'].value=6
def ease(t):
 a=max(0,min(1,t));return a*a*(3-2*a)
blank=ctx.texture((1,1),4,bytes(4));art={}
for i in range(8):
 file=wd/'north'/('type%d.png'%i)
 if file.exists() and not screen_test and (video or 'titles' in sys.argv):
  im=Image.open(file).convert('RGBA')
  tx=ctx.texture(im.size,4,im.tobytes());tx.build_mipmaps();tx.repeat_x=tx.repeat_y=False;art[i]=tx
def frame(idx):
 eye,aim,lens=(corridor_pose(idx) if idx<=192 else court_pose(idx-192)) if corridor else roof_pose(idx) if roof else pose(idx)
 if west:eye,aim,lens=academic_pose(idx)
 if campus_reel:eye,aim,lens=tour_pose(idx)
 t=(idx-1)/24
 R=view(eye,aim)
 near=max(.49,min(19.,np.linalg.norm(np.subtract(aim,eye))*.061))
 far=3500.
 s=lens/18.
 P=np.array([[s,0,0,0],[0,s*W/H,0,0],[0,0,-(far+near)/(far-near),-2*far*near/(far-near)],[0,0,-1,0]])
 mult.use();mult.clear(.86,.93,.99,1.,depth=1.)
 noise.use(3);D1.use(1);D2.use(2)
 ctx.disable(gl.DEPTH_TEST)
 sky['ray'].write(mat(R[:3,:3].T@np.diag([1/s,H/W/s,-1.])))
 skyvao.render(vertices=3)
 ctx.enable(gl.DEPTH_TEST)
 stage['mvp'].write(mat(P@R));stage['clockTime'].value=t;stage['eye'].value=tuple(eye)
 for va,_,n in prims:va.render(instances=n)
 ctx.enable(gl.BLEND);ctx.blend_func=(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA)
 for va,_,n in sheets:va.render(instances=n)
 ctx.disable(gl.BLEND)
 ctx.copy_framebuffer(resolved,mult)
 final.use();ctx.disable(gl.DEPTH_TEST);col.use(4);zmap.use(5)
 k,loc=divmod(idx-1,120);art.get(k,blank).use(6)
 start=ease((loc-9)/19);stop=ease((116-loc)/20);outro=0.
 if k==7:start=ease((loc-36)/29);outro=start;stop=1.
 if k==0:outro=start*stop*.61
 a=start*stop if k in art else 0.
 post['focal'].value=lens/36;post['nearZ'].value=near
 post['alpha'].value=a;post['offset'].value=.021*(1.-start)
 post['dim'].value=a if k!=0 and k!=7 else 0.
 post['endDim'].value=outro if k in art else 0.
 post['fade'].value=ease(idx/16)*ease((961-idx)/18) if art else 1.
 postvao.render(vertices=3)
 return final.read(components=3,alignment=1)
if video:
 cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','%dx%d'%(W,H),'-framerate','24','-i','-','-i',str(next(wd.glob('music*.wav'))),'-vf','vflip,scale=3840:2160:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p','-af','volume=4.5dB,afade=t=in:d=0.20,afade=t=out:st=37.5:d=2.5','-c:v','libx264','-preset','medium','-threads','10','-crf','16.5','-maxrate','78M','-bufsize','126M','-profile:v','high','-level:v','5.1','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',str(dest/'三门峡外高·校园宣传片.mp4')]
 if screen_test:
  pos=cmd.index('-i',cmd.index('-i')+1);del cmd[pos:pos+2]
  pos=cmd.index('-af');del cmd[pos:pos+2]
  pos=cmd.index('-c:a');del cmd[pos:pos+4]
  cmd[-1]=str(dest/('东连廊与乒乓球场·环视.mp4' if corridor else '主楼镂空檐架·环视.mp4'))
 if campus_reel:cmd[-1]=str(dest/'从校门到西北院落·校园漫游.mp4')
 if campus_reel or not screen_test:
  chapters=tour_chapters() if campus_reel else [(a[0],120,None) for a in shots]
  content=[';FFMETADATA1','title=三门峡外高 · '+('从校门到西北院落' if campus_reel else '追求卓越')]
  mark=0
  for title,n,_ in chapters:
   content+=['[CHAPTER]','TIMEBASE=1/24','START='+str(mark),'END='+str(mark+n),'title='+title]
   mark+=n
  where=wd/'north'/('tour.ffmeta' if campus_reel else 'main.ffmeta')
  where.write_text('\n'.join(content)+'\n',encoding='utf-8')
  pos=cmd.index('-vf')
  track='1' if campus_reel else '2'
  cmd[pos:pos]=['-f','ffmetadata','-i',str(where),'-map','0:v:0']+([] if campus_reel else ['-map','1:a:0'])+['-map_metadata',track,'-map_chapters',track]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 start=time.time()
 for i in range(1,tour_total+1 if campus_reel else 313 if corridor else 193 if roof else 961):
  proc.stdin.write(frame(i))
  if i%24==0:print(i,'/'+str(tour_total) if campus_reel else '/312' if corridor else '/192' if roof else '/960',round(time.time()-start,2),'seconds',flush=True)
 proc.stdin.close();sys.exit(proc.wait())
else:
 ids=[int(i) for i in sys.argv[1:] if i.isdigit()] or list(range(60,961,120))
 start=time.time()
 for idx in ids:
  im=Image.frombytes('RGB',(W,H),frame(idx)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
  im.save(wd/'north'/(('r' if campus_reel else 'f')+'%04d.png'%idx))
 print('Frame count',len(ids),'seconds',round(time.time()-start,2))

