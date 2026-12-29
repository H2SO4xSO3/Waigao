"""Build the school player's skinned Naiwa mesh. Units in the profiles are 1/1000 of standing height.
Requires only NumPy. No textures, photos, credentials, or downloaded geometry are embedded.
Z is up, Y is forward. The submitted front and profile views set the silhouette.
"""
import math, struct, sys, time
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
GAME=ROOT/'game'
SCALE=0.001736
BODY,NECK,HEAD,IRIS_L,IRIS_R,UPPER_L,UPPER_R,LOWER_L,LOWER_R,HAND_L,HAND_R,THIGH_L,THIGH_R,SHIN_L,SHIN_R,FOOT_L,FOOT_R=range(17)
SMILE=17
NJ=18
# Root-space centre lines. Left and right are mirrored about X=0.
PIVOTS=np.array([(0,16,372),(0,17,694),(0,21,820),(0,0,0),(0,0,0),
                (-150,14,686),(150,14,686),(-212,110,573),(212,110,573),
                (-148,222,518),(148,222,518),(-121,10,339),(121,10,339),
                (-123,21,213),(123,21,213),(-118,0,81),(118,0,81),(0,155,887)],dtype='f')

def norm(a):
    return a/np.maximum(1.e-10,np.linalg.norm(a,axis=-1,keepdims=True))
def sat(x):
    return np.clip(x,0,1)
def ease(a,b,v):
    t=sat((v-a)/(b-a))
    return t*t*(3-2*t)
def blend(a,b,t):
    return (1-t)*a+t*b
def join(a,b,k):
    t=sat(.5+.5*(b-a)/k)
    return blend(b,a,t)-k*t*(1-t)
def cubic(x,rows):
    # Bounded Hermite interpolation, also near the narrow ankles and lower lip.
    r=np.asarray(rows,dtype='f')
    u,cols=r[:,0],r[:,1:]
    dif=np.diff(cols,axis=0)/np.diff(u)[:,None]
    m=2*dif[1:]*dif[:-1]/np.where(abs(dif[1:]+dif[:-1])<1.e-5,1,dif[1:]+dif[:-1])
    m=np.where(dif[1:]*dif[:-1]>0,m,0)
    m=np.vstack([dif[0],m,dif[-1]])
    h=np.clip(np.searchsorted(u,x)-1,0,len(u)-2)
    d=u[h+1]-u[h]
    t=sat((x-u[h])/d);w=t*t*(3-2*t)
    return [blend(c[h],c[h+1],w)+d*t*(1-t)*((1-t)*v[h]-t*v[h+1]) for c,v in zip(cols.T,m.T)]
def capsule(x,y,z,a,b):
    x,y,z=x-a[0],y-a[1],z-a[2]
    u,v,w,r=(b[i]-a[i] for i in range(4))
    t=sat((x*u+y*v+z*w)/(u*u+v*v+w*w))
    return np.sqrt((x-t*u)**2+(y-t*v)**2+(z-t*w)**2)-(a[3]+r*t)
def pipe(x,y,z,points,k=3):
    f=capsule(x,y,z,points[0],points[1])
    for i in range(1,len(points)-1):f=join(f,capsule(x,y,z,points[i],points[i+1]),k)
    return f
# Each row contains elevation, half width, back edge and front edge on midline.
BODY_SHAPE=[
 (256.5,.7,24,26),(258,29,1,53),(263,61,-33,88),(276,96,-84,135),
 (292,131,-115,163),(315,166,-141,194),(345,199,-163,219),
 (377,220,-177,238),(410,229,-187,251),(450,234,-193,261),
 (472,234,-193,262),(505,230,-190,258),(543,221,-184,247),
 (580,205,-176,231),(618,185,-167,211),(653,164,-156,189),
 (687,153,-147,171),(718,151,-139,155),(741,151,-132,147),
 (769,145,-125,141),(798,129,-117,141),(819,120,-112,145),
 (840,114,-107,150),(861,109,-102,154),(882,106,-94,157),
 (900,104,-86,156),(920,101,-78,153),(940,96,-68,147),
 (960,86,-55,137),(979,69,-34,118),(990,52,-18,100),
 (996,36,2,83),(999,20,21,61),(1000,.35,40.6,41.4)]
LEG_SHAPE=[
 (28,10,17,117,0),(49,27,25,118,-2),(70,22,24,118,-3),
 (86,19.5,22,118,0),(98,22.8,28,118,2),(125,34.2,44,118,10),
 (151,43,57,121,15),(180,54,66,123,18),(212,63,74,124,18),
 (248,70,80,123,15),(286,76,84,121,13),(319,76,82,118,13),
 (347,69,74,116,18),(385,40,41,112,21),(399,2,3,107,25)]
def muzzle(x,z):
    return (18*np.exp(-((z-885)/24)**2)+6*np.exp(-((z-887)/6)**2))*np.exp(-(x/49)**2)
def front(x,z):
    rx,y0,y1=cubic(z,BODY_SHAPE)
    return (y0+y1)*.5+(y1-y0)*.5*np.sqrt(np.maximum(0,1-(x/rx)**2))+muzzle(x,z)

def trunk(x,y,z):
    rx,y0,y1=cubic(z,BODY_SHAPE)
    ry=(y1-y0)*.5
    f=(np.sqrt((x/rx)**2+((y-(y1+y0)*.5-muzzle(x,z)*ease(4,99,y))/ry)**2)-1)*np.minimum(rx,ry)
    f=np.maximum(f,np.maximum((256.45-z),(z-1000)))
    # Ellipsoidal tips keep the normals stable near the poles of each ring.
    crown=(((x/102)**2+((y-41)/109)**2+((z-904)/96)**2)**.5-1)*96
    bottom=(((x/220)**2+((y-25)/212)**2+((z-417)/160.5)**2)**.5-1)*160.5
    return blend(blend(f,crown,ease(978,996,z)),bottom,ease(276,260,z))
def legs(x,y,z):
    rx,ry,mx,my=cubic(z,LEG_SHAPE)
    f=np.maximum((np.sqrt(((x-mx)/rx)**2+((y-my)/ry)**2)-1)*np.minimum(rx,ry),np.maximum(z-399,28-z))
    # Outward turned webbed feet. Each toe is modelled through to its tip.
    u=(x-118)*.9191-y*.394
    v=(x-118)*.394+y*.9191
    sole=((abs(u/54.)**2.4+abs((v-30)/93.)**2.4+abs((z-29)/33.)**2.4)**(1/2.4)-1)*35
    toes=None
    for x0,x1,y1,w,h in [(-21,-40,152,22,24),(3,3,172,24,26),(22,43,151,21,23)]:
        toe=capsule(u,v,(z-22)*1.17,(x0,72,4,27),(x1,y1,0,w))
        toes=toe if toes is None else join(toes,toe,3.8)
    foot=join(sole,toes,11)
    return np.maximum(join(f,foot,22),.48-z)

def opening(z):
    # Let the palm rest on the belly without welding the hand to the belly.
    return 64*ease(731,602,z),65*ease(701,579,z)
def arms(x,y,z):
    dx,dy=opening(z);x=x-dx;y=y-dy
    upper=pipe(x,y,z,[(119,0,698,53),(152,14,684,54),(179,49,643,51),
                      (207,92,593,55.6),(212,110,573,58.3)],6)
    lower=pipe(x,y,z,[(212,110,573,58.3),(205,143,554,57),
                      (186,181,537,53),(162,212,524,45),(141,230,514,36)],6)
    sleeve=join(upper,lower,4)
    # Taper the palm and lay the fingers over the curved belly.
    u=(x-127)*.795-(y-243)*.607
    v=(x-127)*.607+(y-243)*.795
    palm=(((u/45)**2+(v/27)**2+((z-504+.19*u)/41)**2)**.5-1)*30
    pad=join(sleeve,palm,12)
    thumb=pipe(x,y,z,[(131,239,529,16.8),(108,253,540,14.6),
                     (88,253,545,13.3),(70,249,546,11.9)],3.3)
    pad=join(pad,thumb,7)
    for row in [[(108,254,512,15),(82,269,505,13.5),(48,271,501,12.2)],
                [(108,253,490,15.1),(81,270,482,13.7),(51,273,477,12.2)],
                [(111,243,471,13.7),(86,261,463,12.5),(65,265,456,10.8)]]:
        pad=join(pad,pipe(x,y,z,row,3.8),4.1)
    return pad
def composition(x,y,z,weights=False):
    x=np.abs(x)
    core=trunk(x,y,z)
    leg=legs(x,y,z)
    hipblend=50
    body=join(core,leg,hipblend)
    arm=arms(x,y,z)
    shoulderblend=5+49*ease(622,728,z)
    if weights:
        return sat(.5+.5*(core-leg)/hipblend),sat(.5+.5*(body-arm)/shoulderblend)
    return join(body,arm,shoulderblend)
def make_field(d):
    starts=np.array([-d*.5,-d*int(217/d)-d*.47,-d*3.29],dtype='f')
    x,y,z=[np.arange(a,b+d,d,dtype='f') for a,b in zip(starts,[360,378,1018])]
    A=x[:,None,None];B=y[None,:,None]
    f=np.zeros((len(x),len(y),len(z)),'f')
    for i in range(0,len(z),30):
        C=z[None,None,i:i+30]
        value=trunk(A,B,C)
        if C.min()<400:value=join(value,legs(abs(A),B,C),50)
        if C.min()<790 and C.max()>415:value=join(value,arms(abs(A),B,C),5+49*ease(622,728,C))
        f[:,:,i:i+30]=value
    # Make samples around the seam exactly symmetric.
    full=np.concatenate((f[-1:1:-1],f),axis=0)
    starts[0]-=d*(len(x)-2)
    return resolve_faces(full),starts

def resolve_faces(full):
    # Resolve ambiguous checkerboard faces in the sampling lattice. Close the
    # thinnest gap first, keeping the same decision for each pair of adjacent cells.
    for _ in range(12):
        changes=0
        for k in range(3):
            v=full.transpose(k,(k+1)%3,(k+2)%3)
            s=v>0
            a=s[:,:-1,:-1];b=s[:,1:,1:];c=s[:,1:,:-1];e=s[:,:-1,1:]
            idx=np.argwhere((a==b)&(c==e)&(a!=c))
            for h,i,j in idx:
                w=v[h,i:i+2,j:j+2]
                key=np.unravel_index(np.argmin(abs(w)),(2,2))
                w[key]=(-1 if w[key]>0 else 1)*(1.+abs(w[key]))
                changes+=1
        if not changes:break
    return full
def surface_nets(field,start,pitch):
    # One centre per sign-changing voxel, positioned at the mean of its edge crossings.
    pos=field[1:,1:,1:]>0
    active=np.zeros_like(pos)
    for i in np.ndindex(2,2,2):
        active|=pos!=(field[tuple(slice(b,b+n) for b,n in zip(i,pos.shape))]>0)
    cells=np.transpose(np.where(active)).astype('i')
    ids=np.full(pos.shape,-1,'i');ids[active]=np.arange(len(cells))
    coord=np.zeros(cells.shape,'f');adj=np.zeros((len(cells),1),'f')
    inds=[]
    for a in range(3):
        e=np.eye(3,dtype='i')
        u=e[(a+1)%3];v=e[(a+2)%3]
        for offset in [np.zeros(3,'i'),u,v,u+v]:
            q=cells+offset
            c0=field[tuple(q.T)]
            c1=field[tuple((q+e[a]).T)]
            sign=(c0>0)!=(c1>0)
            sel=np.nonzero(sign)[0]
            t=c0[sel]/(c0[sel]-c1[sel])
            coord[sel]+=offset+t[:,None]*e[a];adj[sel]+=1
            if not offset.any():
                m=q[sel]
                quad=np.stack([ids[tuple((m-r).T)] for r in (u+v,v,np.zeros(3,'i'),u)],axis=1)
                flip=c0[sel]>0
                quad[flip]=quad[flip,::-1]
                assert quad.min()>=0,'surface must stay inside the sampled box'
                inds.append(quad)
    p=(cells+coord/adj)*pitch+start
    f=np.vstack(inds)
    # Symmetric smoothing uses all four edges, before splitting each quad.
    p=smooth(p,f,.35,2)
    return p,f,cells
def smooth(p,f,factor,iters):
    edges=f[:,[0,1,1,2,2,3,3,0]].reshape(-1,2) if f.shape[1]==4 else f[:,[0,1,1,2,2,0]].reshape(-1,2)
    a,b=edges.T
    x=np.r_[a,b];y=np.r_[b,a]
    den=np.maximum(1,np.bincount(x,minlength=len(p)))
    for k in range(iters):
        averages=np.stack([np.bincount(x,weights=u[y],minlength=len(p))/den for u in p.T],axis=1)
        p=blend(p,averages,factor)
    return p
def triangulate(p,f):
    shorter=np.linalg.norm(p[f[:,0]]-p[f[:,2]],axis=-1) > np.linalg.norm(p[f[:,1]]-p[f[:,3]],axis=-1)
    f[shorter]=f[shorter][:,[1,2,3,0]]
    return f[:,[0,1,2,0,2,3]].reshape(-1,3)
def normals(p,f):
    a,b,c=p[f].transpose(1,0,2)
    raw=norm(np.cross(b-a,c-a))
    return norm(np.stack([np.bincount(f.ravel(),weights=np.repeat(k,3),minlength=len(p)) for k in raw.T],axis=-1))

def tint(a,b,t):
    return blend(np.asarray(a),np.asarray(b),np.asarray(t)[...,None])
def bodymesh(pitch):
    p,quad,cells=surface_nets(*make_field(pitch),pitch)
    leg,arm=composition(*p.T,True)
    a,b=opening(p[:,2])
    p[:,0]-=arm*a*np.sign(p[:,0]);p[:,1]-=arm*b
    p=smooth(p,quad,.42,2)
    p[:,2]=np.maximum(0,p[:,2]-.47)
    f=triangulate(p,quad)
    normals3=normals(p,f)
    sign=p[:,0]>0
    idx=np.arange(len(p))
    x,y,z=np.abs(p[:,0]),p[:,1],p[:,2]
    w=np.zeros((len(p),NJ),'f')
    # Shoulder, elbow and wrist weights are continuous across their bending axes.
    head=ease(775,864,z)
    neck=ease(548,762,z)
    mass=(1-arm)*(1-leg)
    w[:,BODY]=mass*(1-neck)
    w[:,NECK]=mass*neck*(1-head)
    w[:,HEAD]=mass*neck*head
    bend=ease(-56,56,.747*(y-110)-.652*(z-573))
    hand=ease(-32,27,.72*(148-x)+.62*(y-222)+.21*(518-z))
    w[idx,UPPER_L+sign]=arm*(1-bend)
    w[idx,LOWER_L+sign]=arm*bend*(1-hand)
    w[idx,HAND_L+sign]=arm*bend*hand
    knee=ease(270,149,z)
    ankle=ease(114,56,z)
    w[idx,THIGH_L+sign]=leg*(1-arm)*(1-knee)
    w[idx,SHIN_L+sign]=leg*(1-arm)*knee*(1-ankle)
    w[idx,FOOT_L+sign]=leg*(1-arm)*knee*ankle
    # Warm yellow skin. A softly edged cream marking follows the abdomen itself.
    col=tint((246,172,48),(255,218,84),ease(235,921,z))
    z0=np.where(z>533,175,152)
    patch=np.sqrt((x/221)**2+((z-533)/z0)**2)
    belly=(1-ease(.934,1.038,patch))*ease(41,94,y)*(1-arm)
    col=tint(col,tint((234,182,104),(255,226,159),ease(368,670,z)),belly)
    glov=ease(-46,23,.75*(150-x)+.66*(y-221))*arm
    col=tint(col,tint((152,115,48),(108,84,35),ease(146,66,x)),glov)
    toe=(x-118)*.394+y*.9191
    dark=ease(177,82,z)*leg
    col=tint(col,tint((160,107,53),(92,73,29),ease(33,166,toe)),dark)
    # Contact tint underneath arms, chin and feet, retained in indirect light.
    underarm=(1-arm)*ease(405,488,z)*(1-ease(615,718,z))*ease(81,190,x)*ease(-97,65,y)
    chin=np.exp(-((z-825)/54)**2)*ease(33,148,y)
    col*=1-(.092*underarm+.046*chin+.09*(1-ease(0,20,z)))[:,None]
    return p,f,normals3,col,w,np.full(len(p),15,'B')
def verify(p,f,title):
    edges=np.sort(f[:,[0,1,1,2,2,0]].reshape(-1,2),axis=1)
    key=edges[:,0].astype('int64')*len(p)+edges[:,1]
    ids,num=np.unique(key,return_counts=True)
    chi=len(p)-len(ids)+len(f)
    print(title,len(p),'vertices',len(f),'triangles. Euler',chi,'nonmanifold edges',int((num!=2).sum()),flush=True)
    assert np.isfinite(p).all() and f.min()>=0 and f.max()<len(p)
    return chi,int((num!=2).sum())

def emitbody(step):
    p,f,n,c,w,m=bodymesh(step)
    e,b=verify(p,f,'smooth skin')
    assert b==0 and e==2,(e,b)
    assert np.max(np.abs(w.sum(1)-1))<1e-5
    wd=ROOT/'work'/'play'
    wd.mkdir(parents=True,exist_ok=True)
    np.savez(wd/'frog-source.npz',p=p.astype('f'),f=f.astype('i'),c=c.astype('f'),w=w)
    print('profile span',np.round(p.max(0)-p.min(0),1))
if __name__=='__main__' and '--body' in sys.argv:
    emitbody(float(sys.argv[-1]))

def skin(tag):
    stored=np.load(ROOT/'work'/'play'/('frog-'+tag+'.npz'))
    p,f,c,w=(stored[a] for a in ('p','f','c','w'))
    if w.shape[1]<NJ:w=np.pad(w,((0,0),(0,NJ-w.shape[1])))
    n=normals(p,f)
    # On the low-frequency body surface damp edge variation from decimation.
    for j in range(2):
        n=norm(smooth(n,f,.22,1))
    return p,f,n,c,w,np.full(len(p),15,'B')
def closed(rows,sides,point,bone,material):
    v=[];f=[];behind=[0]
    weights=[]
    for j,r in enumerate(rows):
        count=1 if j==0 or j==len(rows)-1 else sides
        idx=np.arange(count)+len(v)
        for i in range(count):
            pt,n,clr,smile=point(r,i*2*math.pi/sides)
            v.append((*pt,*n,*clr))
            w=np.zeros(NJ,'f');w[bone]=1-smile;w[SMILE]=smile
            weights.append(w)
        if j:
            for k in range(sides):
                a,b=behind[k%len(behind)],behind[(k+1)%len(behind)]
                c,d=idx[(k+1)%count],idx[k%count]
                if a!=b:f.append([a,b,c])
                if c!=d:f.append([c,d,a])
        behind=idx
    v=np.array(v);f=np.array(f,'i')
    p=v[:,:3];n=v[:,3:6]
    a,b,c=p[f].transpose(1,0,2)
    if (np.cross(b-a,c-a)*n[f[:,0]]).sum()<0:f=f[:,::-1].copy()
    return p,f,n,v[:,6:9],np.array(weights),np.full(len(v),material,'B')
def eye(s,proxy=False):
    # Eye white, iris transition and the pupil are all on the same curved surface.
    centre=np.array([s*64.3,123,936.9])
    PIVOTS[IRIS_R if s>0 else IRIS_L]=centre
    forward=norm(np.array([-s*.224,1.,-.126]))
    across=norm(np.cross(forward,[0,0,1]))
    vertical=np.cross(across,forward)
    radii=np.array([25.2,22.4,28.25])
    def point(polar,rot):
        t=math.sin(polar)
        d=math.cos(polar)*forward+t*(math.cos(rot)*across+math.sin(rot)*vertical)
        pos=centre+d*radii
        nn=norm(d/radii)
        pupil=ease(.547,.566,polar)
        green=tint((193,216,152),(121,149,85),ease(.55,1.34,polar))
        green=tint(green,(103,120,76),ease(1.11,1.85,polar))
        clr=tint((6,7,5),green,pupil)
        return pos,nn,clr,0
    phis=[0,.19,.36,.49,.547,.566,.591,.651,.757,.882,1.02,1.17,1.34,1.51,1.68,1.87,2.12,2.39,2.71,math.pi]
    return closed(np.linspace(0,math.pi,6) if proxy else phis,12 if proxy else 44,
                  point,IRIS_R if s>0 else IRIS_L,16)
def mouth():
    def point(t,a):
        r=max(0,1-t*t)**.64
        x=t*41.35
        z=885.6+2.2*(1-t*t)+2.21*r*math.sin(a)
        y=front(x,z)+1.54*r*math.cos(a)+.46
        n=norm(np.array([t*.11,math.cos(a),math.sin(a)]))
        return (x,y,z),n,(47,22,15),t*t
    return closed(np.linspace(-1,1,35),10,point,HEAD,17)
def combine(chunks):
    arr=[]
    offset=0
    for p,f,n,c,w,m in chunks:
        assert np.isfinite(p).all() and np.min(np.linalg.norm(n,axis=1))>.95
        arr.append([p,f+offset,n,c,w,m])
        offset+=len(p)
    return [np.concatenate(a) for a in zip(*arr)]
def encode(model,tag):
    p,f,n,c,w,m=model
    assert verify(p,f,tag)[1]==0
    elems=np.dtype([('pos','<f4',3),('normal','i1',4),('color','u1',4),('bones','u1',4),('w','u1',4)])
    v=np.zeros(len(p),elems)
    v['pos']=p*SCALE
    v['normal'][:,:3]=np.round(n*127).clip(-127,127)
    v['color'][:,:3]=np.round(c).clip(0,255)
    v['color'][:,3]=m
    order=np.argsort(-w,axis=1,kind='stable')[:,:4]
    v['bones']=order
    weights=np.take_along_axis(w,order,axis=1)
    assert weights.sum(1).min()>.998
    q=np.rint(weights/weights.sum(1,keepdims=True)*255).astype('i')
    q[:,0]+=255-q.sum(1)
    assert q.min()>=0 and q.max()<=255
    v['w']=q
    assert v.itemsize==28
    return struct.pack('<II',len(v),f.size)+v.tobytes()+f.astype('<u4').tobytes()
def save():
    hi=combine([skin('surface'),eye(-1),eye(1),mouth()])
    lo=combine([skin('proxy'),eye(-1,True),eye(1,True)])
    head=struct.pack('<4sI',b'NWF1',NJ)+(PIVOTS*SCALE).astype('<f4').tobytes()
    model=head+encode(hi,'Full model')+encode(lo,'Dynamic shadow')
    target=GAME/'naiwa.mesh'
    target.write_bytes(model)
    assert target.read_bytes()==model
    print('Wrote',len(model),'bytes')
if __name__=='__main__' and '--pack' in sys.argv:
    save()

