import bpy,math
from mathutils import Vector
from collections import Counter
s=bpy.data.scenes['01  校园宣传片']
tour=bpy.data.scenes['02  校门与学生宿舍西院 · 校园漫游']
bpy.context.window.scene=s
s.frame_set(1)
assert len(tour.timeline_markers)==15 and tour.frame_end==1944
assert len([o for o in tour.objects if o.type=='CAMERA'])==15
dg=bpy.context.evaluated_depsgraph_get()
assert len(s.timeline_markers)==8 and s.frame_end==960
assert len([o for o in s.objects if o.type=='CAMERA'])==8
assert not bpy.utils.blend_paths(absolute=True,packed=False)
names=[o.name for o in s.objects]
cars=[o for o in s.objects if o.name.startswith('商贸路外侧')]
assert cars and all(o.location.y<-6.5 for o in cars)
assert not any('停车场' in k for k in names)
tables=[o for o in s.objects if o.name.startswith('乒乓球台 ·')]
assert len(tables)==30
rows=Counter(round(o.location.y,2) for o in tables)
assert sorted(rows.values())==[15,15]
print('TABLES',len(tables),'rows',rows)
assert len(set(round(o.location.x,3) for o in tables))==15
assert all(abs(o.dimensions.y-2.74)<.0001 for o in tables)
assert len([o for o in s.objects if o.name.startswith('东连廊 ·')])==5
def hit(x,y,z,dx=0,dy=0,dz=-1,dist=9.):
 r,p,n,i,o,m=s.ray_cast(dg,Vector((x,y,z)),Vector((dx,dy,dz)),distance=dist)
 return p.z if r else None,o.name if r else None
# At grade the road runs through, with five stone treads on either side.
# Sample every tread at three widths. Both doors and the return pavilion
# have the same landing height even though their roads run perpendicular.
for side in (-1,1):
 for y in (91.7,93.35,94.98):
  for x in (46.6,48.63,51.81,54.45):
   z,ob=hit(side*x,y,2.32)
   assert -.002<=z<.05,(side,x,y,z,ob)
  for j in range(5):
   d=(j+.5)*.354
   for x in (45.28-d,55.48+d):
    z,ob=hit(side*x,y,2.14)
    assert abs(z-(.185+j*.15))<.008,(x,y,z,ob)
 for x in (42.464,58.78,61.09):
  z,ob=hit(side*x,93.35,2.74)
  assert abs(z-.785)<.007,(x,z,ob)
  for n in (-1,1):
   assert hit(side*x,93.35,1.29,0,n,0,2.34)[1]
   assert hit(side*x,93.35,2.345,0,n,0,2.35)[1] is None
 for x in (47.83,49.52,52.47):
  assert hit(side*x,88.24,2.88,0,1,0,10.2)[1] is None
for off in (-1.13,0.,1.13):
 for j in range(5):
  for y in (72.41-(j+.5)*.354,79.32+(j+.5)*.354):
   z,ob=hit(68.65+off,y,2.14)
   assert abs(z-(.185+j*.15))<.008,(y,z,ob)
 assert hit(61.,75.54+off,2.8,1,0,0,11.11)[1] is None
 assert abs(hit(68.65+off,93.35,2.79)[0]-.785)<.007
print('GROUND: paired stair flights, through roads, low walls and pavilion')

# There must be a real crossbar over the opening, a clear path below it
# and a mid rail in the neighbouring bays. Include the washroom alignment.
for x,y,dx,dy,half in [(54.06,v,1,0,2.10) for v in (204.91,232.16,288.64)]+[(144.63,183.78,0,1,2.35)]:
 for offset in (-1.68,.347,1.68):
  u,v=x+offset*dy,y+offset*dx
  z,obj=hit(u,v,2.,0,0,1,1.12)
  assert obj and obj.startswith('田径场围网') and 2.451<z<2.464,(u,v,z,obj)
  for h in (.43,1.75,2.3):
   assert hit(u-dx*.3,v-dy*.3,h,dx,dy,0,.6)[1] is None,(u,v,h)
 for sign in (-1,1):
  u,v=x+sign*(half+.76)*dy,y+sign*(half+.76)*dx
  z,obj=hit(u-dx*.4,v-dy*.4,1.7685,dx,dy,0,.8)
  assert obj and obj.startswith(('田径场围网','运动区｜篮球场')),(u,v,z,obj)
for x,y,dx,dy in [(54.06,216.,1,0),(54.06,337.,1,0),(150.27,261.,1,0),(114.4,361.993,0,1)]:
 z,obj=hit(x-dx*.5,y-dy*.5,1.7685,dx,dy,0,1)
 assert obj and obj.startswith('田径场围网'),(x,y,obj)
print('TRACK: four through gates, lintels, adjoining panels, east and north perimeter')
# Shoot from just above the turf so the ray hits the soil, not a crown.
for y in (186.58,208.41,216.31,294.28,311.42,342.17):
 z,obj=hit(55.289,y,.153)
 assert obj and obj.startswith('运动区 ｜ 西网内侧树池') and abs(z-.129)<.002,(z,obj)
for y in (204.91,232.16,288.64):
 for x in (42.11,51.15,54.81,56.05):
  z,obj=hit(x,y,.315)
  assert z is not None and abs(z-.068)<.002,(x,y,z,obj)
for x in (-23.,-5.,13.):
 for dx in (-2.,0.,2.):
  assert not hit(x+dx,201.74,1.75,0,-1,0,2.22)[1],(x,dx)
print('VERGES: six inner beds, three brick paths, clear north exit aprons')
for o in tables:
 x,y,z=o.location
 assert abs(hit(x+.2,y+.7,1.3)[0]-z-.76)<.001
 assert abs(hit(x+.2,y,1.3)[0]-z-.9125)<.001
# Walk a 1.8m-wide strip in 5cm steps. Confirm level support at each sample.
assert len([o for o in s.objects if o.name.startswith('弧棚透光板 · 东连廊')])==2
assert len([o for o in s.objects if o.name.startswith('主楼顶层')])==6
assert len([o for o in s.objects if o.name.startswith('教学楼 ｜ 双组方孔花墙')])==6
for deck in [4.27,8.39]:
 zvals=[]
 for offset in (-.9,0,.9):
  points=[(40.81+i*.05,93.35+offset) for i in range(576)]+[(68.65+offset,64.4+i*.05) for i in range(595)]
  for x,y in points:
   z,obj=hit(x,y,deck+1.91)
   zvals.append(z)
   assert z is not None and deck-.008<=z<deck+.055,(x,y,z,obj)
   assert hit(x,y,deck+.075,0,0,1,1.90)[0] is None, (deck,x,y)
 for x,y,dx,dy in [(41,93.35,-1,0),(68.65,64.7,0,-1)]:
  height,name=hit(x,y,deck+1.35,dx,dy,0,.9)
  assert name.startswith('东连廊 · 05'),name
 print('WALK',len(zvals),'samples','deck_z',min(zvals),max(zvals))
for x,y in [(46.,93.35),(60.5,93.35),(68.65,66.66),(68.65,87)]:
 z,ob=hit(x,y,13.)
 assert ob.startswith('弧棚透光板') or ob.startswith('东连廊'),(z,ob)
 assert 11.4<=z<=11.6
assert abs(hit(68.65,93.35,15.89)[0]-8.39)<.01
for d in [-1,1]:
 for i in range(6):
  for j in (12.5,18.5):
   z,ob=hit(d*(7.41+i*.57),-1.2,j*.093,0,1,0,2.4)
   assert ob is None,(i,j,z,ob)
print('GATE: 24 through openings, pavilion well open, arches checked')
for k in (1,120,121,218,239,241,301,361,391,427,480,490,593,612,714,732,842,960):
 s.frame_set(k)
 assert s.camera.name.startswith('%02d'%((k-1)//120+1))
print('VIEW',[(a.spaces.active.region_3d.view_perspective,list(a.spaces.active.region_3d.view_location)) for a in bpy.context.screen.areas if a.type=='VIEW_3D'])
print('CLEAN',bpy.utils.blend_paths(absolute=True,packed=False))
print('CORRIDOR & CENTRAL ROOF VERIFIED')

# Check visible entrance geometry and new residential courtyards in the saved file.
for side,word in ((-1,'西'),(1,'东')):
 for u in [11.9,13.63,15.36]:
  h,name=hit(u*side,0,6)
  assert abs(h-3.923)<.006,(h,name)
 h,name=hit(16.86*side,0,6)
 assert abs(h-2.621)<.006,(h,name)
 h,name=hit(30.6*side,0,7)
 assert 4.1<h<4.29,(h,name)
 h,name=hit(30.593*side,-2.1,1.776,0,1,0,6)
 assert h is None,(h,name)
 assert any(k.startswith(word+'门 ｜ 伸缩门') for k in names)
 assert any(k.startswith(word+'门 ｜ 入口防撞短柱') for k in names)
 for u in (19.012,19.32,21.25,22.106,23.9,25.13):
  h,name=hit(u*side,-2.12,8)
  assert h is None or h<.16,(h,name)
 for u in (26.378,26.871,27.364):
  h,name=hit(u*side,-3.115-2.65,1.)
  assert name and name.startswith(word+'门 ｜ 入口防撞短柱') and .72<h<.73,(u,h,name)
 print('CLEAR entry',word,'booms removed, sliding gate kept')
 assert any(k.startswith(word+'门 ｜ 朱红圆柱') for k in names)
assert any('受人尊敬的品牌学校' in k for k in names)
print('ENTRANCE piers, canopies, gates, stairs, exterior cars',len(cars))
count=0
for tag,x,start,end in [('西院',-88,201.7,250.),('东院',-8,225.4,270.9)]:
 for lbl,y in [('南楼',start),('北楼',end)]:
  front=s.objects[tag+lbl+' ｜ 学生宿舍 · 成对外窗与护栏空调']
  assert abs(front.location.x-x)<.001 and abs(front.location.y-y)<.001
  for m in [-1,1]:
   for n in [-1,1]:
    for c in [2.282,5.079]:
     for i in range(6):
      z0=1.927 if i==0 else 3.64+(i-.5)*3.24
      for a in (-1,0,1):
       for b in (-1,0,1):
        v,ob=hit(x+33.567*m,y+n*(c+a*.439),z0+b*.439,-m,0,0,.506)
        assert ob is None,(x,y,m,c,i,a,b,v,ob)
        count+=1
       v,ob=hit(x+33.567*m,y+n*(c+a*.439),z0+.227,-m,0,0,.506)
       assert ob and '山墙实孔' in ob,(v,ob)
      v,ob=hit(x+33.567*m,y+n*c,z0,-m,0,0,.81)
      assert ob and '敞开楼梯间' in ob,(v,ob)
 for side in (-1,1):
  mid=(start+end)/2
  x1=x+30.297*side
  for a in range(3,round((end-start-17.45)*5)-3):
   y1=start+8.725+a/5
   z,name=hit(x1,y1,5.424)
   assert abs(z-3.7395)<.003,(x1,y1,z,name)
  for off in (-1.39,0,1.39):
   z,name=hit(x1-2.51*side,mid+off,1.77,side,0,0,7.2)
   assert name is None,(x1,mid,off,z,name)
  east=x==-8 and side>0
  edge=41.648 if east else 37.073 if x==-88 and side<0 else 38.396 if side<0 else 37.498
  road=.057 if east else .063
  for v in (-2.31,.327,2.31):
   for d,level in ((30.3,.145),(35.86,.155),(edge-.13,.155),(edge+1.,road)):
    z,name=hit(x+side*d,mid+v,1.93)
    assert z is not None and abs(z-level)<.002,(x,side,mid,d,v,level,z,name)
  for i in range(-3,4):
   for d,level in ((35.243,.155),(edge+1.484,road)):
    z,name=hit(x+side*d,mid+.941*i,1.93)
    assert abs(z-level-.0045)<.001,(x,side,i,d,z,name)
  z,name=hit(x1,mid,12)
  assert 7.92<z<8.,(x1,mid,z,name)
print('RESIDENCE',count,'perforated gable apertures, 4 through porches, all upper walkways')
assert len([k for k in names if '错位楼体' in k])==2
assert {k for k in names if k.startswith('西侧低楼')}=={'西侧低楼 ｜ 南段 · 二餐','西侧低楼 ｜ 北段 · 超市'}
# Cast from above the tallest roof. A walkable tunnel would still fail this test.
for y in (150.98,153.27,155.56):
 for x in range(-122,-45,2):
  z,ob=hit(x,y,18.,dist=20.)
  level=.044 if x<=-70 else .154 if x<=-56 else .041 if x<=-48 else .062
  assert z is not None and abs(level-z)<.009,(x,y,z,ob)
for x in (-54.7,-54.,-52.45,-51.85):
 for y in range(123,181,2):
  z,ob=hit(x,y,18.,dist=20.)
  assert z is not None and .039<=z<.081,(x,y,z,ob)
# At the eastern edge tree crowns naturally reach over the lane. Probe
# from walking height there and also check the uninterrupted sightline.
assert hit(-50.88,119.,2.32,0,1,0,61.)[1] is None
for y in range(123,181,2):
 z,ob=hit(-50.88,y,2.32)
 assert z is not None and .039<=z<.081,(y,z,ob)
for x in (-60.152,-58.916,-57.358):
 for y in range(124,178,3):
  z,ob=hit(x,y,18.,dist=20.)
  assert abs(z-.154)<.004,(x,y,z,ob)
# The old tree pits, bins and centre divider all used to pass the single
# carriageway ray. Trace both kerbs, the middle of the walk and the
# junction over the full 3D model, including objects with no game collision.
for x in (-51.58,-49.88,-48.711,-47.736,-47.34):
 for h in (.36,1.72,2.44):
  z,ob=hit(x,116.55,h,0,1,0,162.53)
  assert ob is None,(x,h,z,ob)
for y in (128.71,130.51,132.32,150.96,153.27,155.75,162.08,164.9,167.,172.9):
 for h in (.32,1.71,2.43):
  z,ob=hit(-61.02,y,h,1,0,0,13.72 if y<140 else 24.23)
  assert ob is None,(y,h,z,ob)
for y in (201.83,204.91,207.93):
 for h in (.31,1.67,2.43):
  z,ob=hit(-51.81,y,h,1,0,0,85.03)
  assert ob is None,(y,h,z,ob)
for x in (-48.93,-47.736,-47.34):
 for j in range(325):
  y=116.64+.5*j
  z,ob=hit(x,y,2.44)
  assert z is not None and .035<=z<.081,(x,y,z,ob)
# Check the route the camera actually takes. Walking clearance along the
# wall, an unobstructed eye line under the northern trees, a clipped edge to
# the south, and two flush stone collars in the otherwise open apron.
for h in (.28,1.71,2.43):
 for x in (-43.8,-42.26):
  assert hit(x,102.12,h,0,1,0,10.61)[1] is None,(x,h)
 assert hit(-43.8,103.32,h,1,0,0,9.1)[1] is None,h
for x in (-39.29,-38.75,-37.41,-36.84):
 for h in (.233,1.685,2.74):
  assert hit(x,123.1,h,0,1,0,81.2)[1] is None,(x,h)
 for j in range(305):
  y=123.+j*.25
  assert abs(hit(x,y,2.44)[0]-.062)<.001,(x,y)
for y in (179.53,184.65,191.51,194.73,197.72):
 # The last two views terminate at the existing western dormitory.
 ob=hit(-36.1,y,1.66,-1,0,0,19.2)[1]
 assert (ob is None if y<192 else ob and ob.startswith('西院南楼')),(y,ob)
for j in range(50):
 y=124.4+j*.373
 z,ob=hit(-46.502,y,1.15)
 assert ob and '冬青' in ob and .61<z<.852,(y,z,ob)
for x,y in ((-41.25,159.61),(-41.53,174.48)):
 assert hit(x-.55,y,1.29,1,0,0,1.1)[1].startswith('西门 · 方树穴')
 for u,v in ((1,0),(0,1),(-1,0),(0,-1)):
  for r,level in ((.673,.069),(.82,.062)):
   z,ob=hit(x+u*r,y+v*r,.264)
   assert z is not None and abs(z-level)<.002,(x,y,r,z,ob)
print('WEST: concrete, inner path, square wells, canopy sightlines, canteen hedge and dorm junction clear')
for x,y,dy in ((37.25,119.,227.),(144.63,119.,213.)):
 for lateral in (-.9,0.,.9):
  z,ob=hit(x+lateral,y,1.7,0,1,0,dy)
  assert ob is None,(x,y,z,ob)
print('GYM: separate dining hall and supermarket, open sky between them, two straight approaches')
motto=next(o for o in s.objects if '2000米都拿不下' in o.name)
assert abs(motto.location.x-45.926)<.001 and abs(motto.location.z-4.589)<.001
assert motto.data.materials[0].name=='led_type'
assert any('中线旗杆' in o.name for o in s.objects)
assert sum('学 生 公 寓' in o.name for o in s.objects)==4
assert any('卓越广场 ｜ 酒红色导视立牌' in ob.name for ob in s.objects)
stands=[o for o in s.objects if '西看台' in o.name]
assert len([o for o in stands if o.type=='MESH'])==2
assert len([o for o in stands if o.type=='LIGHT'])==3
for side in (-1,1):
 for k in range(7):
  for u in (10.56,15.78,21.):
   z,ob=hit(51.376-(k+.5)*.756,260.4+side*u,5.7)
   assert '对称分色台阶' in ob and abs(z-(1.584+.334*(k+1)))<.001,(z,ob)
for x,y,dx in [(-128.,74.3725,1),(127.,35.8725,-1),(-114.,.3725,1)]:
 z,ob=hit(x,y,16.)
 assert ob and '条纹草坪' in ob and abs(z-12.1195)<.001,(z,ob)
 for side in (-1,1):
  z,ob=hit(x,y+1.69*side,2.,dx,0,0,14.)
  assert ob is None,(x,y,z,ob)
# Widened rear steps must meet both bays of the gallery.
for x,y,dx in [(-115.092115, 74.3725, 1), (114.092115, 35.8725, -1), (-100.74125, 0.3725, 1)]:
 for side in (-1,1):
  for u,target in ((.166,.222),(.528,.144),(1.359,.077)):
   z,ob=hit(x+dx*u,y+1.91*side,1.1)
   assert ob and abs(z-target)<.006,(x,y,u,z,ob)
# Test between the posts of the arched canopy, on both sides of the portal.
for x,y,dx in [(-72.5,t,-1) for t in (62.,64.,66.75,68.2,79.8,81.25,82.96,84.)]+[
               (71.5,t,1) for t in (23.5,25.5,28.25,29.7,41.3,42.75,44.46,45.5)]:
 for floor in (4.22,8.14):
  z,ob=hit(x,y,floor+.868,dx,0,0,1.93)
  assert ob and '齐平楼板与梁架' in ob,(x,y,z,ob)
  z,ob=hit(x,y,floor+1.79,dx,0,0,1.93)
  assert ob is None,(x,y,z,ob)
print('DISTRICT VERIFIED: tier landings, rostrum lights, top decks, pass-throughs and parapets')
for sign in (-1,1):
 y=.3725+sign*2.725
 for u in (-.307,0.,.307):
  for j in range(5):
   z,ob=hit(-66.88,y+u,1.1785+.329*j,-1,0,0,1.018)
   assert ob is None,('south garden brick opening',y,u,j,ob)
 z,ob=hit(-66.88,y,1.014,-1,0,0,1.018)
 assert ob and '双孔砖屏' in ob,(y,ob)
for u in (-.8,0,.8):
 assert hit(-56.,.3725+u,1.63,-1,0,0,18.)[1] is None
 for x in (65.45,103.98):
  assert hit(x+u,181.,1.67,0,1,0,5.)[1] is None
print('GARDEN: open double court gates, south portico steps and pierced brickwork')
print('NORTH & GATE VERIFIED')
