"""Read the *exported* campus. Check plant centres against roofs and paths, measure the gate and landing."""
import json, struct, sys, numpy as np, hashlib
from pathlib import Path
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
wd=root/'work/play'
meta=json.loads((wd/'world.json').read_text(encoding='utf-8-sig'))
assert meta['sha256'].lower()==hashlib.sha256((root/'outputs'/meta['source']).read_bytes()).hexdigest()
def check_lighting():
    lamps=np.fromfile(wd/'lights.bin',dtype='<f4').reshape(-1,8)
    assert lamps.shape[0]==meta['lights']>0 and np.isfinite(lamps).all()
    assert np.all((lamps[:,:2]>=(-192,-84))&(lamps[:,:2]<(192,396)))
    assert np.all(lamps[:,3:7]>0) and np.all(lamps[:,3]<256)
    assert set(lamps[:,7])=={-1.,0.,1.}
    atlas=np.memmap(wd/'surfaces.bin',dtype=np.uint8,mode='r').reshape(6,1024**2,4)
    # The albedo of every stone and turf map should retain its full contrast.
    assert np.all(np.abs(atlas[:5,:,0].mean(axis=1)-127.5)<1)
    assert np.all(atlas[:5,:,0].std(axis=1)>[10,4,15,12,10])
    assert atlas[5,:,3].min()==0 and atlas[5,:,3].max()==255
    print('Verified light grid sources',len(lamps),'and surface layers',atlas.shape[0])
if 'lights' in meta:check_lighting()
# The optional path can also be an archived build from before the new
# terraces. Always require the complete set in a current checkout.
grounds=any(name.startswith('田径场围网') for name,*_ in meta['meshes'])
if len(sys.argv)==1:assert grounds,'missing athletics perimeter'
verges=any(name.startswith('运动区 ｜ 西网内侧树池') for name,*_ in meta['meshes'])
if len(sys.argv)==1:assert verges,'missing track planters'
verge_samples=0

# From the dormitory intersection there are two north-south routes.
# Check the whole cross section of each, including props and low branches.
west_paths=(
    ('west carriageway',-55.60,-47.24,116.34,178.694),
    ('path to main building',-43.85,-42.19,102.08,112.76),
    ('along the front garden',-43.85,-34.5,102.089,103.58),
    ('south turn',-47.24,-39.46,116.34,122.64),
    ('open apron outside the tree line',-47.24,-42.41,146.11,178.694),
    ('west approach to dorm',-54.465,-45.36,178.694,192.82),
    ('dorm frontage by hall',-52.055,-45.36,192.82,198.92),
    ('gym inner walk',-39.46,-36.67,122.64,201.58),
    ('south wall pavement',-36.67,-33.63,134.94,157.21),
    ('north wall pavement',-36.67,-33.63,176.8,199.32),
    ('canteen crossing to kerb',-61.3,-47.24,128.368,132.814),
    ('between shops and inner walk',-68.42,-36.68,150.612,155.926),
    ('supermarket crossing',-66.21,-45.36,161.86,165.56),
    ('west door landing to step',-55.6,-36.63,161.0,173.45),
    ('north road junction',-52.055,-36.91,201.58,208.245),
    ('west dorm through route',-52.055,-43.945,198.92,279.45),
    # Stop at the outer faces of the existing porch rails.
    ('west porch landing',-53.60,-52.055,210.10,241.46),
    ('east porch landing',-43.945,-42.39,233.86,262.32),
)
def west_clear(name,xyz,plant):
    x,y,z=xyz.T
    region=(x>-69)&(x<-33)&(y>102.08)&(y<279.45)&(z<2.45)
    if not plant:region&=z>.19   # exclude walkable paving and the terrace step
    if not region.any():return
    pts=xyz[region]
    x,y,z=pts.T
    for label,x0,x1,y0,y1 in west_paths:
        hit=(x>x0)&(x<x1)&(y>y0)&(y<y1)
        if hit.any():raise AssertionError((label,name,pts[hit][0].round(3)))
    # The south S turn consists of sixteen straight segments in the export.
    t=np.linspace(0,1,17)
    f=np.interp((y-102.08)/14.26,t,t*t*(3-2*t))
    hit=(y<116.34)&(x>-51.506-4.094*f)&(x<-44.063-2.049*f)
    if hit.any():raise AssertionError(('west S bend',name,pts[hit][0].round(3)))

def check_crown(name,xyz):
    # Verify real leaf, bark and ground-cover vertices after instancing.
    # A root-only test cannot see a low branch obstructing a doorway.
    x,y,z=xyz.T
    def clear(area,label):
        if area.any():
            raise AssertionError((label,name,xyz[area][0].round(3)))
    west_clear(name,xyz,True)
    low=z<2.45
    clear((x>-33.18)&(x<23.18)&(y>=134.86)&(y<199.29)&(z<15.98),'gym wall')
    clear((x>23)&(x<34)&(abs(y-167)<8.01)&(z<3.1),'gym east door')
    clear((x>-47.24)&(x<-33)&(abs(y-167)<6.49)&(z<3.1),'gym west door')
    clear((x>-39.46)&(x<-36.67)&(y>122.64)&(y<201.58)&(z<2.8),'under the west crowns')
    clear((x>-46)&(x<33.8)&(y>201.71)&(y<208.175)&low,'north road')
    clear((x>-55.915)&(x<-50.78)&(y>117)&(y<192.82)&low,'west walk')
    clear((x>-54.465)&(x<-52.055)&(y>210.1)&(y<241.46)&low,'west porch vegetation')
    clear((x>-43.945)&(x<-41.904)&(y>233.86)&(y<262.32)&low,'east porch vegetation')
    clear((x>33.81)&(x<40.69)&(y>124)&(y<346)&low,'east road')
    for cx in (-23,-5,13):
        clear((abs(x-cx)<3.15)&(y>199.2)&(y<201.58)&(z<4.35),'north exit')
    clear((abs(x-54.06)<.08)&(y<349.4)&(y>184)&(z<3.51),'west mesh')
    clear((x>56.296)&(x<67.23)&(y>211.4)&(y<338.95)&(z<3.),'track lane')
    for cy in (204.91,232.16,288.64):
        clear((abs(y-cy)<2.08)&(x>40.724)&(x<56.26)&(z<2.47),'west gate')
    for cy in (211,227.89,304,335):
        clear((abs(y-cy)<.27)&(abs(x-55.25)<.26),'floodlight')
    return len(xyz)
kinds=set()
stand_samples={}
plants=[]
geometry=[]
with (wd/'world.bin').open('rb') as fp:
    sig,nm=struct.unpack('<II',fp.read(8))
    assert sig==0x57474331 and nm==len(meta['meshes'])
    for name,faces,occ,cls in meta['meshes']:
        n,k,flags=struct.unpack('<III',fp.read(12))
        assert (n,k,flags)==(faces*3,occ,cls)
        v=np.frombuffer(fp.read(n*20),np.uint8).reshape(n,20)
        pos=v[:,:12].copy().view('f').reshape(n,3)
        if 'lights' in meta:
            kinds.update(map(int,np.unique(v[:,19])))
            if flags&8:
                twigs=v[v[:,19]==26,16:18]
                assert (flags&2) and np.all(np.ptp(twigs,axis=0)>64),name
            if name.startswith('园艺 ｜ 花木 · 立德楼平剪'):
                assert flags&4 and np.all(v[:,19]==29)
            glass=v[v[:,19]==1,15].reshape(-1,3)
            assert np.all(glass>0) and np.all(glass==glass[:,0:1])
        m=np.frombuffer(fp.read(k*48),'f').reshape(k,3,4)
        if verges and flags&6:
            if name.startswith('园艺 ｜ 花木 · 平剪冬青'):
                assert flags&4 and np.all(v[:,19]==29)
            if name.startswith('乔木样本 · 运动区'):
                accents=name.startswith(('乔木样本 · 运动区金叶','乔木样本 · 运动区紫叶'))
                assert flags&2 and np.all(v[v[:,19]==12,15]==(127 if accents else 0))
            for M in m:
                x,y,z=M[:,3]
                if (-74<x<76 and 92<y<360) or (k==1 and x==0):
                    verge_samples+=check_crown(name,pos@M[:,:3].T+M[:,3])
        if '十六块透光篮板' in name:
            assert flags&1 and len(v)==16*6 and np.all(v[:,19]==22) and k==1
            print('All sixteen basketball backboards are in the transparent pass')
        if '对称分色台阶' in name:
            # Recover the actual painted steps in exported game coordinates.
            for rgb in ('458658','2384AC','AD4540'):
                hit=(v[:,16:19]==list(bytes.fromhex(rgb))).all(axis=1)
                stand_samples[rgb]=pos[hit]@m[0,:,:3].T+m[0,:,3]
        if name.startswith('宿舍地面 ｜'):
            assert {30,36,38}<=set(v[:,19]),('porch, brick and return stone',name)
        if name.startswith('体育馆西 ｜ 二餐和超市'):
            assert {27,36,38}<=set(v[:,19]),('road, brick and terrace',name)
        if name.startswith(('乔木样本','灌丛样本')):
            for M in m:
                x,y,z=M[:,3]
                if abs(x)<152 and -34<y<376:
                    plants.append((x,y,z,name.startswith('乔木'),name))
                    if '球形冬青' in name:
                        # Account for the full clipped crown, not just its origin.
                        for ax,ay,d in [(-115.092115,74.3725,1),(114.092115,35.8725,-1),(-100.74125,.3725,1)]:
                            if 0<(x-ax)*d<6 and abs(y-ay)<5.5:
                                verts=pos@M[:,:3].T+M[:,3]
                                radius=np.hypot((verts[:,0]-ax)*d-.704,verts[:,1]-ay)
                                assert radius.min()>3.387,('shrub over fan landing',x,y,name)
                    if 38<abs(x)<76 and 60<y<103 and grounds:
                        vx,vy,vz=(pos@M[:,:3].T+M[:,3]).T
                        rooms=((abs(vx)>40.43)&(abs(vx)<64.64)&(abs(vy-93.35)<2.24))
                        rooms|=(abs(vx-68.65)<2.24)&(vy>64)&(vy<93.35)
                        assert not (rooms&(vz<10.31)).any(),('foliage through gallery',x,y,name)
                    if 40.25<x<45.07 and 234<y<286 and stand_samples:
                        verts=pos@M[:,:3].T+M[:,3]
                        side=np.abs(verts[:,1]-260.4)
                        intrudes=(verts[:,0]>45.685)&(side<=23.6)&(verts[:,2]<np.where(side<7.95,5.18,4.81))
                        assert not intrudes.any(),('foliage through stand',x,y,name)
            continue
        if flags&4:continue
        for M in m:
            xyz=pos@M[:,:3].T+M[:,3]
            if verges:west_clear(name,xyz,False)
            geometry.append((name,xyz.reshape(-1,3,3)))
    assert not fp.read(1)
if verges:
    assert verge_samples>0
    print('Sports verges, clear crown and branch vertex samples',verge_samples)
if 'lights' in meta:assert set(range(18,34))<=kinds,sorted(kinds)
print('Model SHA256',meta['sha256'],'triangles',meta['triangles'])
for side,sign in [('东',1),('西',-1)]:
    boom=side+'门 ｜ 黄色道闸'
    assert not any(name.startswith(boom) for name,m in geometry)
    posts,=[m for name,m in geometry if name.startswith(side+'门 ｜ 入口防撞短柱')]
    gate,=[m for name,m in geometry if name.startswith(side+'门 ｜ 伸缩门')]
    assert posts[:,:,2].max()<.74 and posts[:,:,2].max()>.70
    for x in (26.378,26.871,27.364):
        assert np.any((abs(posts[:,:,0]*sign-x)<.11)&(posts[:,:,2]>.68))
    assert gate[:,:,2].max()>1.85
    for name,m in geometry:
        zone=(m[:,:,0]*sign>18.7)&(m[:,:,0]*sign<25.35)&(abs(m[:,:,1]+2.1)<.38)&(m[:,:,2]>.25)&(m[:,:,2]<7.6)
        assert not zone.any(),(name,side)
    print('Clear',side,'no arm or motor pedestal, sliding gate and three posts intact.')
p=np.array([s[:2] for s in plants],float)
is_tree=np.array([s[3] for s in plants],bool)
print('Study window |x|<152, -34<y<376:',len(plants),'plant centres,',is_tree.sum(),'trees')
def contains(tri,px,py):
    (ax,ay),(bx,by),(cx,cy)=tri[:,:,:2].transpose(1,2,0)
    D=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax)
    good=abs(D)>1.e-6
    u=(px-ax)*(cy-ay)-(py-ay)*(cx-ax)
    v=(py-ay)*(bx-ax)-(px-ax)*(by-ay)
    return good & (u*D>=0)&(v*D>=0)&((D-u-v)*D>=0)
over={}
for name,g in geometry:
    if not name.startswith(('主楼','教学楼','西区连廊','东连廊','前后排连廊','西侧低楼','北侧错层','宿舍','立德楼','体育馆','西院','东院','东门','西门','西南侧','弧棚','西侧与教学楼','端墙','山墙','西看台','田径场西','校园西侧')):continue
    t=g[g[:,:,2].min(axis=1)>1.9]
    if not len(t):continue
    mi=t[:,:,:2].min(1);ma=t[:,:,:2].max(1)
    inside=(p>=mi.min(0)).all(1)&(p<=ma.max(0)).all(1)
    for i in np.flatnonzero(inside):
        x,y=p[i]
        candidate=(mi[:,0]<=x)&(ma[:,0]>=x)&(mi[:,1]<=y)&(ma[:,1]>=y)
        if candidate.any() and contains(t[candidate],x,y).any():over.setdefault(i,[]).append(name)
for i,titles in over.items():print('OVERLAP',plants[i][4],p[i].round(3),titles[0])
print('Plant centres under the selected building roofs and bridges:',len(over))
roads=[('lower west ramp',-24.16,-20.94,63.45,67.04),('lower east ramp',20.94,24.16,63.45,67.04),
       ('stone / guard',-44,44,2.18,12.16),('central path',-9.094,9.094,12.54,46.2),
       ('lawn / entrance',-44,44,58.691,63.409),('table tennis',74.86,119.12,82,103),
       ('western sprint',56.73,67.12,211.26,339.1),('eastern sprint',139.11,149.57,193.86,335.1),
       ('basketball court',51.71,142.29,118.2,183.8),
       ('north door path',-3.5,3.5,101,119),('north exit lane',-44.0,33.55,201.625,208.18),
       ('gym to river',33.8,40.7,119,347),('east dorm portal',23.5,44.93,244.41,251.89),
       ('open east-west lane',-123.4,-45,150.67,155.91),('former annex',-57.31,-50.67,119,181),
       ('canteen entrance',-62.55,-47.24,128.469,132.45),('shop entrance',-66.86,-46.13,161.86,165.568),
       ('washroom to track',142.73,146.41,182.5,316),
       ('stand flights',46.15,55.79,235.24,285.581),('stand apron',54.366,56.51,241.1,280.41),
       ('shelter lane',142.61,146.44,118.12,183.89),('shed',146.73,151.78,119,182.98),
       ('tennis avenue',51.62,145.95,107.01,112.72),('tennis forecourt',75.03,119.86,77.01,82.3),
       ('gym access',-10.07,-5.26,101,134),('gym west doors',-47.24,-34,160.52,173.48),('gym east doors',24,35,158,176),
       ('south garden steps',-74.8,-54,-1.37,2.11),('court to track',102.93,105.03,109.84,193.76),
       ('east avenue',46.06,53.21,10.5,89.22),('west avenue',-52.81,-46.06,10.5,89.22)]
if grounds:
    for y in (204.91,232.16,288.64):
        roads.append(('track gate',40.72,56.26,y-1.97,y+1.97))
    for x,y,left,right in ((-88,225.85,37.073,37.498),(-8,248.15,38.396,41.648)):
        # The centre of each pair is a planted court with curving paths.
        # Only the porch and the approach outside each gable are rectangular.
        roads.append(('west porch forecourt',x-left,x-27.9,y-3.86,y+3.86))
        roads.append(('east porch forecourt',x+27.9,x+right,y-3.86,y+3.86))
    roads.extend([('west ground gallery',-64.48,-40.43,91.6,95.1),
                  ('east ground gallery',40.43,70.4,91.6,95.1),
                  ('pavilion return',66.9,70.4,64.,93.35),
                  ('shared terrace',-61.41,-55.65,122.45,178.66),
                  ('west dorm lane',-52.055,-50.63,192.,258.78),
                  ('east dorm lane',-46.31,-43.945,199.4,277.12)])
if verges:
    roads.extend(west_paths)
    # Regenerating the west wall by mirroring the east must fail, even
    # when the carriageway is clear. Check soil, wells and the actual mesh.
    strip=p[is_tree&(p[:,0]>-47.24)&(p[:,0]<-33.20)&(p[:,1]>122.64)&(p[:,1]<199.30)]
    assert len(strip)==9,strip
    mesh_west=next(g for title,g in geometry if title.startswith('体育馆西 ｜ 二餐和超市'))
    def plane(z):
        return mesh_west[(abs(mesh_west[:,:,2]-z)<.0001).all(axis=1)]
    soil,paving,grass,lawns=map(plane,(.048,.062,.103,.129))
    wells=strip[(strip[:,1]>146)&(strip[:,1]<178.7)]
    assert len(wells)==2 and np.ptp(wells[:,1])>14.,wells
    for x,y in strip:
        if 146<y<178.7:
            assert -42.15<x<-40.6
            for i,j in ((0,1),(1,0),(-1,0),(0,-1)):
                assert contains(soil,x+i*.59,y+j*.59).any()
                assert not contains(paving,x+i*.59,y+j*.59).any()
                assert contains(paving,x+i*.84,y+j*.84).any()
        else:
            assert -45.2<x<-40 and contains(grass,x,y).any(),(x,y)
    for y in np.arange(124.,198.,.5):
        assert all(contains(paving,x,y).any() for x in (-39.21,-37.77,-36.82)),y
    for y in (147.45,153.269,167.,172.66,177.43):
        assert all(contains(paving,x,y).any() for x in np.arange(-47.19,-36.68,.19)),y
    for y in np.arange(124.37,143.1,.33):
        assert contains(grass,-46.603,y).any(),y
    # Keep both sides planted. No tree may remain between the porches.
    for x0,x1,lo,hi in ((-54.465,-52.055,192.82,210.10),(-43.945,-41.535,216.73,233.86),
                        (-54.465,-52.055,241.46,258.61),(-43.945,-41.535,262.32,279.45)):
        line=p[is_tree&(p[:,0]>x0)&(p[:,0]<x1)&(p[:,1]>lo)&(p[:,1]<hi)]
        assert len(line)==3 and np.min(np.diff(np.sort(line[:,1])))>5.,line
        assert all(contains(lawns,x,y).any() for x,y in line)
    print('West walk, S bend, doorways and junction clear. Two shaded banks, seven trees, two flush wells and four planted gables.')
if any('西区连廊' in n for n,g in geometry):
    roads.extend([('western link',-78.12,-73.86,90.7,120),('under gallery',-86.47,-65.8,108.18,112.32)])
    for k in (-1,1):
        for t in np.linspace(0,1,42):
            angle=np.radians(41*t)
            for v in np.linspace(-1.64,1.64,9):
                x=k*(8.44+(18.9+v)*np.sin(angle))
                y=49.877+(18.9+v)*np.cos(angle)
                roads.append(('arc',x-.26,x+.26,y-.26,y+.26))
# The two court pathways are mirrored around the leaf-shaped centre.
for x,y in [(-88,225.85),(-8,248.15)]:
    for s in [-1,1]:
        for q in np.arange(-33.,33.1,.5):
            j=(min(1.,abs(q)/16.))
            h=3.923*(.5+.5*np.cos(np.pi*j))
            d=y+s*h+.47*np.sin(np.pi*q/8.86)*(1-j)
            roads.append(('dormitory',x+q-.29,x+q+.29,d-.746,d+.746))
# Include the tangents and all eight lanes, excluding the planted corners
# outside the curved boundary. Sprint extensions are covered separately.
dy=np.maximum(0,np.abs(p[:,1]-273)-(400-2*np.pi*36.8)*.25)
dist=np.hypot(p[:,0]-103.25,dy)
assert dist.min()>46.65, p[dist<=46.65]
fail=0
for label,a,b,c,d in roads:
    hit=(p[:,0]>=a)&(p[:,0]<=b)&(p[:,1]>=c)&(p[:,1]<=d)
    if hit.any():
        fail+=1
        print('OBSTRUCTION',label,p[hit].round(3)[:3])
print('Protected walkways & playing areas:',len(roads),'obstructions',fail)
def mesh(key):
    return next(g for name,g in geometry if key in name)
if grounds:
    # Test the *exported* geometry. The shared south panel belongs to
    # the basketball court, with two swinging leaves and two clear gaps.
    porches=[g for name,g in geometry if name.startswith('宿舍地面 ｜')]
    assert len(porches)==4 and {36,38}<=kinds
    panels=[g for name,g in geometry if name.startswith('田径场围网')]
    assert len(panels)==3
    net=np.concatenate(panels)
    court=mesh('篮球场 · 围网及出入口')
    for tri in (court,net):
        # A diamond consists of two families of clipped sloping wires.
        dz=np.ptp(tri[:,:,2],axis=1)
        run=np.linalg.norm(np.ptp(tri[:,:,:2],axis=1),axis=1)
        assert np.sum((abs(run-dz)<.009)&(dz>1.))>5000
    def rail(tri,coord,value,lo,hi,z):
        other=1-coord
        t=tri[(abs(tri[:,:,coord]-value).max(axis=1)<.062)&
              (abs(tri[:,:,2]-z).max(axis=1)<.062)&
              (np.ptp(tri[:,:,other],axis=1)>.33)]
        spans=t[:,:,other]
        covered=np.zeros(round((hi-lo)/.05)+1,bool)
        sample=np.linspace(lo,hi,len(covered))
        for a,b in zip(spans.min(1),spans.max(1)):
            covered|=(sample>=a-.001)&(sample<=b+.001)
        assert covered.all(),('gap in perimeter',value,lo,hi,z)
    for x,a,b in ((54.06,183.78,235.06),(54.06,285.74,349.44),(150.27,183.78,361.993)):
        rail(net,0,x,a,b,3.45)
    rail(net,1,361.993,97.2,150.27,3.45)
    rail(net,1,183.78,142.28,150.27,3.45)
    for a,b in ((54.06,64.25),(66.65,102.78),(105.18,142.28)):
        rail(court,1,183.78,a,b,3.45)
    for coord,value,mid,span in [(0,54.06,y,2.1) for y in (204.91,232.16,288.64)]+[(1,183.78,144.63,2.35)]:
        rail(net,coord,value,mid-span,mid+span,2.51)
        mask=(abs(net[:,:,coord]-value).min(1)<.1)&(net[:,:,2].min(1)<2.42)
        t=net[mask,:,1-coord]
        assert not np.any((t.min(1)<mid+span-.11)&(t.max(1)>mid-span+.11)),('blocked net gate',mid)
    print('Grounds: four surfaced porches, continuous fence rails, open west and south gates, diamond mesh')
if stand_samples:
    assert 34 in kinds
    for i,(rgb,paint) in enumerate(stand_samples.items()):
        assert len(paint)>0
        for sign in (-1,1):
            col=paint[(paint[:,1]-260.4)*sign>0]
            extent=abs(col[:,1]-260.4)
            assert np.allclose([extent.min(),extent.max()],[7.95+5.22*i,7.95+5.22*(i+1)],atol=.001)
            assert len(np.unique(col[:,2].round(3)))==8
    print('Stand, both wings: green, blue, red, seven risers in each block. No foliage through rear wall.')
    # The field centre must remain on the halfway line when details are added to the track.
    grass=mesh('足球场 · 草皮与标线').reshape(-1,3)
    assert np.allclose(.5*(grass.max(0)+grass.min(0))[:2],[103.25,273.],atol=.03)
    bands=grass[abs(grass[:,2]-.102)<.0002]
    assert len(bands)==21*6 and np.allclose(np.unique(bands[:,1].round(3)),np.arange(220.5,326,5))
    staff=mesh('中线旗杆')
    assert 67.3<staff[:,:,0].min()<staff[:,:,0].max()<67.8 and abs(staff[:,:,1].mean()-273)<.001
    assert staff[:,:,2].max()>11
    oval=mesh('八道塑胶跑道')
    stripes=oval[np.all(abs(oval[:,:,2]-.077)<.0002,axis=1)&(np.ptp(oval[:,:,1],axis=1)>80)]
    edges=np.unique(((stripes[:,:,0].max(1)+stripes[:,:,0].min(1))*.5).round(3))
    assert len(edges)==18 and np.allclose(np.diff(edges.reshape(2,9)),1.22,atol=.0001)
    assert abs(edges[9]-edges[8]-73)<.0002
    length=np.ptp(stripes[:,:,1])+np.pi*(36.5+.3)
    assert abs(2*length-400.)<.001
    lane=mesh('场边通路与排水沟')
    joints=lane[(np.abs(np.ptp(lane[:,:,0],axis=1)-4.03)<.001)]
    axis=.5*(joints[:,:,0].min()+joints[:,:,0].max())
    assert abs(axis-edges[13])<.001
    sprints=oval[np.all(abs(oval[:,:,2]-.058)<.0002,axis=1)&(np.ptp(oval[:,:,1],axis=1)>120)]
    assert len(sprints)==36
    for side,lo,hi in ((-1,211.8,338.5),(1,194.4,334.5)):
        lines=sprints[(sprints[:,:,0].mean(1)-103.25)*side>0]
        assert len(lines)==18 and np.allclose([lines[:,:,1].min(),lines[:,:,1].max()],[lo,hi],atol=.001)
        assert np.allclose(np.unique(((lines[:,:,0].min(1)+lines[:,:,0].max(1))*.5).round(3)),edges[9 if side>0 else 0:18 if side>0 else 9],atol=.0001)
    sectors=mesh('对称投掷扇区')
    blades=sectors[np.all(abs(sectors[:,:,2]-.078)<.0001,axis=1)]
    assert len(blades)==160 and blades[:,:,1].max()<212 and blades[:,:,1].min()>196
    assert np.isclose(blades[:,:,0].min()+blades[:,:,0].max(),206.50,atol=.001)
    pit=mesh('并排跳远道')
    assert 213<pit[:,:,1].min() and pit[:,:,1].max()<218 and pit[:,:,0].max()>132
    assert not any('跳高垫' in name for name,g in geometry)
    print('Both sprint extensions, mirrored southern sectors and the double long-jump runway checked')
    road=mesh('看台后校道')
    north=road[(np.ptp(road[:,:,1],axis=1)>220)&(np.ptp(road[:,:,0],axis=1)>6.9)]
    assert len(north) and np.allclose([north[:,:,0].min(),north[:,:,0].max()],[33.78,40.72],atol=.001)
    print('400 m track, 8 x 1.22 m. Washroom axis %.3f m on lane 4/5. Straight gym road to y %.2f'%(axis,north[:,:,1].max()))
    sites=[name for name,g in geometry if name.startswith('西侧低楼')]
    assert set(sites)=={'西侧低楼 ｜ 南段 · 二餐','西侧低楼 ｜ 北段 · 超市'}
    def walls(key):
        t=mesh(key)
        return t[(np.ptp(t[:,:,2],axis=1)>10)&(np.ptp(t[:,:,0],axis=1)>8)]
    gap=walls('北段 · 超市')[:,:,1].min()-walls('南段 · 二餐')[:,:,1].max()
    assert abs(gap-11.659)<.002
    print('Separate dining hall and supermarket, %.3f m between walls'%gap)
    for name,center in [('西教学楼',74.3725),('东教学楼',35.8725),('西南教学楼',.3725)]:
        terrace=mesh(name+' · 三层后楼 · 条纹草坪')
        roof=terrace[np.all(abs(terrace[:,:,2]-12.1195)<.001,axis=1)]
        assert len(roof)==20 and np.ptp(roof[:,:,0])>15 and np.ptp(roof[:,:,1])>25
        assert abs(.5*(roof[:,:,1].min()+roof[:,:,1].max())-center)<.001
        assert len(np.unique(roof[:,:,1].round(3)))==11
        print(name,'roof at 12.12 m, 10 continuous grass strips, area %.1f m²'%(np.ptp(roof[:,:,0])*np.ptp(roof[:,:,1])))
    hall=mesh('体育馆｜侧窗与圆形高窗')
    for sign in (-1,1):
        X=-5+sign*29.235
        leaves=hall[(abs(hall[:,:,0].mean(1)-X)<.051)&(np.ptp(hall[:,:,1],axis=1)>3.)&
                    (np.ptp(hall[:,:,2],axis=1)>2.99)&(hall[:,:,2].max(1)<3.69)]
        assert 6.42<np.ptp(leaves[:,:,1])<6.51
        assert abs(np.mean(leaves[:,:,1])-167)<.001
    print('Gym, two wide door assemblies under the oculi at y=167')
if any('弯曲卵石路与梅花纹' in n for n,g in geometry):
    # Independent coordinates at each real opening. Recover the actual ribbons,
    # step landings and benches from the triangles in the game export.
    courts=[('西教学楼',-82.35,-115.092115,74.3725,0),
            ('东教学楼',81.35,114.092115,35.8725,0),
            ('西南教学楼',-73.62,-100.74125,.3725,1),
            ('西教学楼南院',-78.12,-113.44,37.3725,2)]
    for label,x0,x1,my,kind in courts:
        path=mesh(label+' · 弯曲卵石路')
        stones=path[np.all(abs(path[:,:,2]-.062)<.0001,axis=1)]
        circle=mesh(label+' · 圆形休息区')
        disc=circle[np.all(abs(circle[:,:,2]-.079)<.0001,axis=1)]
        length=abs(x1-x0)
        R=4.17 if kind==0 else 3.54
        W=.712 if kind==0 else .667
        def axis(t):
            h=max(0.,np.sin(t*np.pi));smooth=t*t*(3-2*t)
            if kind==0:return my+1.079-.57*h*h+.992*smooth+.771*np.sin(6*np.pi*t)*h**.53
            return my+(.53*np.sin(5*np.pi*t)-.348*np.sin(2*np.pi*t))*h**.4+(2.131 if kind==1 else 0.)*smooth
        c=np.array([x0+.494*(x1-x0),axis(.494)])
        assert len(disc)>70 and abs(np.linalg.norm(disc[:,:,:2]-c,axis=2).max()+.093-R)<.002
        assert (np.linalg.norm(p-c,axis=1)>R).all(),label+' circle'
        # Upper sides of the five seat slats at each end of the circle.
        seat=circle[np.all(abs(circle[:,:,2]-.5595)<.0001,axis=1)&(abs(np.ptp(circle[:,:,0],axis=1)-2.036)<.001)]
        assert len(seat)==20
        for k in (-1,1):
            boards=seat[(seat[:,:,1].mean(axis=1)-c[1])*k>0]
            assert len(boards)==10 and np.allclose(boards[:,:,:2].mean(axis=(0,1)),c+[0,k*(R-.654)],atol=.001)
        # Half a metre between samples would leave small gaps in a curve.
        samples=round(length/.18)
        for x in np.linspace(x0,x1,samples+1):
            t=(x-x0)/(x1-x0);y=axis(t)
            d=np.hypot(x-c[0],y-c[1])
            if .75<length*t<length-.48 and d>R-.10:
                assert contains(stones,x,y).any(),(label,x,y)
            assert np.hypot(p[:,0]-x,p[:,1]-y).min()>W+.28,(label,x,y)
        if not kind:
            origin=np.array([x0+np.sign(x1-x0)*.673,axis(0)])
            fan=path[np.all(abs(path[:,:,2]-.069)<.0001,axis=1)]
            assert len(fan)>=500 and abs(np.linalg.norm(fan[:,:,:2]-origin,axis=2).max()-2.634)<.002
            assert np.hypot(p[:,0]-origin[0],p[:,1]-origin[1]).min()>2.634
        print(label,samples+1,'path samples, diameter %.2f m, paired benches free of plants'%(2*R))
    lane=mesh('体育馆前 ｜ 弧形道路')
    lane=lane[np.all(abs(lane[:,:,2]-.014)<.0001,axis=1)]
    for x in np.arange(-39.,35.01,.25):
        y0=116.27+2.563*np.exp(-((x+4)/16.5)**2)-.0021*(x+4)**2
        for dy in (.235,3.56,6.885):
            assert contains(lane,x,y0+dy).any(),('gym pavement',x,y0+dy)
        hits=(abs(p[:,0]-x)<.133)&(p[:,1]>y0)&(p[:,1]<y0+7.12)
        assert not hits.any(),('gym lane',p[hits])
    print('Gym approach, 297 sections passed, 7.12 m between planter edges')
if any('八级花岗岩' in n for n,g in geometry):
    for side,s in [('东',1),('西',-1)]:
        g=mesh(side+'门 ｜ 朱红圆柱')
        # The section is at the inner post's own x coordinate rather than on the fascia.
        y0=g[:,:,1].max()
        roof=mesh(side+'门 ｜ 两跨深挑檐')[:,:,1].max()
        pts=mesh(side+'草坪 ｜ 圆角')
        lawn=pts[pts[:,:,2].min(1)>.16]
        lawn=lawn[(lawn[:,:,1].max(1)<23)&(lawn[:,:,0].min(1)<=s*30)&(lawn[:,:,0].max(1)>=s*30)]
        inter=[]
        for a,b,c in lawn:
            for u,v in [(a,b),(b,c),(c,a)]:
                if (u[0]-30*s)*(v[0]-30*s)<=0 and abs(v[0]-u[0])>.001:
                    inter.append(u[1]+(v[1]-u[1])*(30*s-u[0])/(v[0]-u[0]))
        y=min(inter)
        print(side,'x=',s*30,'roof edge y= %.3f, last post y= %.3f, lawn y= %.3f, roof-to-lawn %.3f, post-to-lawn %.3f'%(roof,y0,y,y-roof,y-y0))
        assert y-roof>10 and y-y0>11.
    steps=mesh('八级花岗岩')
    surfaces=steps[(np.ptp(steps[:,:,2],axis=1)<.0001)&(np.ptp(steps[:,:,0],axis=1)>10)&(np.ptp(steps[:,:,1],axis=1)>.25)]
    r=[]
    for i in range(8):
        x=1.21;y=63.82+(i+.5)*.364
        r.append(surfaces[contains(surfaces,x,y),0,2].max())
    print('Risers, top z:',np.round(r,4))
    assert np.allclose(np.diff([.055]+r),.134,atol=.0003)
    assert len([n for n,g in geometry if '宿舍立面' in n])==4
    assert not fail
    assert not over
    if any('西区连廊' in n for n,g in geometry):
        # Read dimensions directly off the exported triangle data.
        for side,s in [('东',1),('西',-1)]:
            mid=mesh(side+'弧坡 · 花岗岩坡面')
            def arc_data(m):
                d=m.reshape(-1,3).copy()
                d[:,0]=s*d[:,0]-8.44
                d[:,1]-=49.877
                r=np.hypot(*d[:,:2].T)
                a=np.arctan2(d[:,0],d[:,1])/np.radians(41.)
                return r,a,d[:,2]-(1.127-1.114*a)
            radius,theta,delta=arc_data(mid)
            width=np.ptp(radius)
            assert abs(width-3.45)<.0003 and theta.min()>-.0001 and abs(theta.max()-1)<.0001
            assert abs(delta.max())<.0022 and np.sum(abs(delta)<.0002)>=144
            for i,tag in [(-1,'内'),(1,'外')]:
                rim=mesh(side+'弧坡 · '+tag+'沿一步石阶')
                r,t,h=arc_data(rim)
                assert abs(np.ptp(r)-.32)<.0005 and abs((r.min()+r.max())/2-18.9-i*1.885)<.0004
                assert h.max()<.136 and np.sum(abs(h-.134)<.0004)>=144
                for j in range(73):
                    assert ((abs(t-j/72)<.0004)&(abs(h-.134)<.0004)).any()
            wall=mesh(side+'门侧短砖墙与竖牌')
            w=wall[(np.ptp(wall[:,:,2],axis=1)>4.25)&(np.ptp(wall[:,:,0],axis=1)>1.44)]
            y=w[:,:,1].min()
            doors=mesh('三组玻璃门及两侧固定窗')
            d=doors[(abs(np.ptp(doors[:,:,0],axis=1)-.056)<.001)&(np.ptp(doors[:,:,2],axis=1)>2.48)]
            sy=(d[:,:,1].min()+d[:,:,1].max())*.5
            print(side,'arc width %.3f, angle %.2f deg, both rims +0.134, exposed return %.3f'%(width,theta.max()*41,sy-y))
            assert abs(sy-y-.85)<.002
        g=mesh('西教学楼 · 北段 · 齐平楼板')
        floors=g[(np.ptp(g[:,:,1],axis=1)>16)&(np.ptp(g[:,:,0],axis=1)>4.25)&(np.ptp(g[:,:,2],axis=1)<.0002)]
        q=floors[:,:,1]
        assert np.allclose([q.min(),q.max()],[102.,118.5],atol=.0005)
        hs=np.unique(floors[:,0,2].round(3))
        assert len(hs)==6 and np.allclose(hs[1::2],[.30,4.22,8.14],atol=.0005)
        low=mesh('西侧低楼 ｜ 南段')
        low=low[(np.ptp(low[:,:,2],axis=1)>12)&(np.ptp(low[:,:,0],axis=1)>8)]
        assert abs(low[:,:,1].min()-q.max())<.0006
        print('West bridge span %.3f, width %.3f, levels'%(np.ptp(q),np.ptp(floors[:,:,0])),hs[1::2])
    print('LAYOUT VERIFIED')
else:
    # Same linear section as above on the archived model.
    lawn=mesh('花岗岩步道及弧形收口')
    for side,s in [('东',1),('西',-1)]:
        piers=mesh(side+'门 ｜ 朱红圆柱')
        candidates=lawn[(lawn[:,:,0].min(1)<s*30)&(lawn[:,:,0].max(1)>s*30)&(lawn[:,:,2].max(1)>.16)]
        y=candidates[:,:,1].min()
        print('Previous',side,'lawn %.3f last post %.3f gap %.3f'%(y,piers[:,:,1].max(),y-piers[:,:,1].max()))

