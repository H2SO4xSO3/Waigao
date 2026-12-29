# Five seconds per take, 24p. Local origin at the plaque. +Y into the campus.
shots=[
 ('黄河之畔',(-185,-176,163),(-131,-142,136),(0,127,6),(0,121,8),32),
 ('商贸路七号',(-2.739,-23.44,1.67),(.11,-21.39,1.821),(0,1,4.08),(0,1,4.56),26.67),
 ('卓越广场',(23.4,1.7,2.6),(10,10.4,10.2),(12,69,9.7),(-4,69,12.8),20.8),
 ('教学区 · 风雨连廊',(41.7,45.7,13.35),(49.8,59.7,19.62),(56.,89.8,9.75),(56.25,94,8.47),35),
 ('体育馆',(40,108.7,12.5),(20,107.7,13.25),(-4,145,7.8),(-6,143,9),26),
 # Enter above the washroom walk and rise over the straight instead of
 # cutting through the new strip of trees outside the south bend.
 ('田径场',(144.63,184.94,2.64),(138.74,210.8,16.42),(140.32,241,4.07),(86.25,251,3.6),22),
 ('学生宿舍双院',(144,179,87),(123,240,69),(-33,231,8.2),(-32,247,8.1),32),
 ('追求卓越',(0,5,10),(0,-106,78),(0,80,15),(0,89,11.8),26)]
def pose(frame):
 i,t=divmod(max(0,min(frame-1,959)),120)
 name,a,b,c,d,lens=shots[i];t/=119
 p=t*.70+(.5-.5*math.cos(t*math.pi))*.30
 if i==2:p=p**1.49
 def mix(a,b):return [k+(v-k)*p for k,v in zip(a,b)]
 return mix(a,b),mix(c,d),lens
def roof_pose(idx):
 t=(idx-1)/191
 t=t*.37+.63*(.5-.5*math.cos(math.pi*t))
 a=math.radians(-42+76*t)
 r=51+30*t
 # Orbit past the level of the parapet, then look down over the rear central platform.
 eye=[r*math.sin(a),87-r*math.cos(a),19+72*t**1.35]
 target=[-14+14*min(1.,1.38*t),81+6*t,33.55-2.0*t]
 return eye,target,34.-2.*t
def corridor_pose(idx):
 t=(idx-1)/191
 t=t*.24+.76*(.5-.5*math.cos(math.pi*t))
 angle=math.radians(42.+15.*t)
 elevation=math.radians(29.+17*t)
 r=107+12*t
 aim=[59.+25.6*t,80.4+5.8*t,7.7-2.65*t]
 eye=[aim[0]+r*math.sin(angle)*math.cos(elevation),aim[1]+r*math.cos(angle)*math.cos(elevation),aim[2]+r*math.sin(elevation)]
 return eye,aim,46.-12.2*t
def court_pose(idx):
 t=(idx-1)/119
 t=.48*t+.52*(.5-.5*math.cos(math.pi*t))
 return [128.0-12.2*t,99.8-7*t,15.5-13.5*t],[96.7-13.7*t,92.7,1.47+1.95*t],20.9+11.7*t

def academic_pose(idx):
 t=(idx-1)/119
 u=t*.53+.47*(.5-.5*math.cos(math.pi*t))
 return [-49.8-23.1*u,29.20+1.21*u,13.2+2.16*u],[-80.2-4.18*u,47,14.8-.19*u],23.7-4.5*u


# Detail passes mirror the public viewpoints but use free, original camera motion.
# (Name, eye A, eye B, target A, target B, lens A, lens B)
detail_shots=[
 ('从商贸路看校门',(-9.38,-86.6,29.87),(.36,-72.65,19.23),(-1,17.5,8.24),(0,13.2,7.86),31.15,28.9),
 ('东门 · 红柱与伸缩门',(18.99,-21.71,4.468),(27.68,-18.03,3.74),(25.173,1.94,2.991),(29.22,1.5,2.71),27.4,30.1),
 ('西门 · 外墙与值班室',(-21.04,-28.05,8.477),(-12.16,-24.32,5.434),(-26.713,1.428,3.567),(-20.12,.474,3.879),26.63,29.3),
 ('二餐、超市与体育馆',(-22.3,79.12,53.51),(-43.57,94.1,41.83),(-79.516,151.615,6.9),(-87.44,150.54,7.97),28.,27.1),
 ('学生宿舍西院 · 南立面',(-41.62,152.59,28.869),(-51.196,166.36,22.637),(-84.56,205.37,10.765),(-86.3,207.76,11.63),31.63,28.55),
 ('西院 · 门廊与方孔山墙',(-38.51,185.418,37.701),(-45.833,223.618,14.327),(-69.67,220.05,10.14),(-66.083,225.754,6.074),23.9,18.15),
 ('宿舍西院 · 园路和绿岛',(-108.4,222.8,15.88),(-99.1,218.289,7.915),(-85.1,226.181,2.13),(-78.47,230.419,3.21),23.83,23.669),
 ('北侧 · 错位楼群与双院全景',(-112.13,129.767,156.808),(-47.441,144.43,188.15),(-52.429,248.2,7.98),(-44.2,251.21,8.49),29.,30.45),
 ('田径场西看台与东院',(114.714,214.57,29.704),(109.023,260.191,29.53),(5.948,252.041,7.049),(7.215,260.939,7.313),32.315,32.44),
 ('中轴回望',(31.23,-79.552,46.71),(-3.9,-124.86,73.34),(4.12,65.6,9.727),(.163,84.18,8.33),31.55,30.65)]
def detail_pose(index,idx):
 name,a,b,c,d,L,M=detail_shots[index]
 t=(idx-1)/119
 t=t*.341+(.5-.5*math.cos(t*math.pi))*.659
 def mix(a,b):return [x+(y-x)*t for x,y in zip(a,b)]
 return mix(a,b),mix(c,d),L+(M-L)*t
def detail(index):
 return lambda idx:detail_pose(index,idx)
def tour_chapters():
 return [(detail_shots[i][0],120,detail(i)) for i in (0,1,2)]+[
  ('西侧教学楼',120,academic_pose)]+[(detail_shots[i][0],120,detail(i)) for i in (3,4,5,6,7,8)]+[
  ('主楼 · 镂空檐架',192,roof_pose),('东连廊正面',120,lambda idx:pose(idx+360)),
  ('东连廊转角与弧棚',192,corridor_pose),('双排乒乓球台',120,court_pose),
  (detail_shots[9][0],120,detail(9))]
tour_total=sum(n for _,n,_ in tour_chapters())
def tour_pose(idx):
 for name,n,func in tour_chapters():
  if idx<=n:return func(idx)
  idx-=n
 raise ValueError('frame out of range')

