"""立德楼双侧弧坡。按校友指正，短墙、无扶手，两侧用一步高的石沿收边。"""
RAMP_START=8.44
RAMP_WIDTH=2.30*1.5
RAMP_RIM=.32
RAMP_RADIUS=18.9
RAMP_ANGLE=math.radians(41.)
RAMP_HALF=RAMP_WIDTH*.5+RAMP_RIM
RAMP_TOP_Y=63.82+8*.364+RAMP_HALF

def ramp_point(k,t,v,z):
    a=t*RAMP_ANGLE
    return (k*(RAMP_START+(RAMP_RADIUS+v)*sin(a)),RAMP_TOP_Y-RAMP_RADIUS+(RAMP_RADIUS+v)*cos(a),z)

def ramp_bed_edge(x):
    # An arc parallel to the upper half of the ramp preserves a clear band of paving.
    r=RAMP_RADIUS+RAMP_HALF+.49
    return max(68.677,RAMP_TOP_Y-RAMP_RADIUS+sqrt(max(0.,r*r-(x-RAMP_START)**2)))

def ramp_bed(k):
    a,b=12.36,42.84
    def ribbon(z1,z2,dx,mat,cap):
        xs=[a-dx]+[a+j*.25 for j in range(1,30)]+[b+dx]
        for i,(p,q) in enumerate(zip(xs,xs[1:])):
            front=lambda u:ramp_bed_edge(u)-dx
            sec=[(k*p,front(p)),(k*q,front(q)),(k*q,72.957+dx),(k*p,72.957+dx)]
            sec=sec[::k]
            face([(x,y,z2) for x,y in sec],cap)
            for j in range(4):
                x,y=sec[j];X,Y=sec[(j+1)%4]
                if x==X and abs(x) not in (xs[0],xs[-1]):continue
                face([(x,y,z1),(X,Y,z1),(X,Y,z2),(x,y,z2)],mat)
    ribbon(.0,.137,.085,'B7B8AE','BCBEB4')
    ribbon(.133,.15,0.,'B7B8AE','grass')

def curved_ramp(k,deck,top,rise):
    assert abs(RAMP_TOP_Y-RAMP_HALF-deck)<1.e-5
    side='东' if k>0 else '西'
    group('立德楼 ｜ '+side+'弧坡 · 花岗岩坡面')
    half=RAMP_WIDTH/2
    n=72
    def pt(t,v,h=0):
        return ramp_point(k,t,v,top+(.013-top)*t+h)
    def strip(a,b,hi,low,topmat,sideMat):
        # Each ring shares its cross-sections. Only the visible perimeter has vertical faces.
        first=len(V)
        for j in range(n+1):
            u=j/n
            for r in (a,b):
                p=pt(u,r,hi);q=(*p[:2],-.016) if low is None else pt(u,r,low)
                V.extend([p,q])
        def quad(inds,m):
            F.append(tuple(inds[::k]));C.append(m)
        for j in range(n):
            i=first+j*4
            quad((i,i+4,i+6,i+2),topmat)
            quad((i+1,i+3,i+7,i+5),sideMat)
            quad((i+1,i+5,i+4,i),sideMat)
            quad((i+3,i+2,i+6,i+7),sideMat)
        quad((first+1,first,first+2,first+3),sideMat)
        end=first+4*n
        quad((end,end+1,end+3,end+2),sideMat)
    def seam(t,u,a,b,z,c):
        face([pt(t,a,z),pt(u,a,z),pt(u,b,z),pt(t,b,z)][::k],c)
    strip(-half,half,0,None,'C4C5C3','A1A3A2')
    # Granite slabs with fine radial joints. No rails or posts.
    for j in range(1,18):
        t=j/18
        seam(t-.00048,t+.00048,-half,half,.0017,'858B8B')
    for j in range(n):
        for v in (-.575,.575):
            seam(j/n,(j+1)/n,v-.005,v+.005,.0016,'9CA2A1')
    for s in (-1,1):
        a,b=sorted((s*half,s*RAMP_HALF))
        group('立德楼 ｜ '+side+'弧坡 · '+('外' if s>0 else '内')+'沿一步石阶')
        strip(a,b,rise-.034,None,'AAAFAE','9CA09E')
        strip(a,b,rise,rise-.034,'D7D6CF','BBBBB5')
        for j in range(1,18):
            t=j/18
            seam(t-.00065,t+.00065,a,b,rise+.0017,'9EA09B')
    group('立德楼 ｜ '+side+'弧坡 · 平台收边与坡脚')
    # Short step-height returns along the 1.48 m wing of the entrance landing.
    for sign in (-1,1):
        cy=RAMP_TOP_Y+sign*(half+RAMP_RIM/2)
        box(k*7.70,cy,top+rise/2-.017,1.48,RAMP_RIM,rise-.034,'A9ACAA')
        box(k*7.70,cy,top+rise-.017,1.48,RAMP_RIM,.034,'D7D6CF')
    # Foot paving, tangent to the curve and nearly flush with the courtyard.
    def exit_point(u,v,dz=0.):
        x,y,z=pt(1,v)
        return x+k*u*cos(RAMP_ANGLE),y-u*sin(RAMP_ANGLE),.013-.0035*u+dz
    for j in range(3):
        p=j*.84;q=p+.84
        ring=[exit_point(p,-RAMP_HALF),exit_point(q,-RAMP_HALF),exit_point(q,RAMP_HALF),exit_point(p,RAMP_HALF)][::k]
        solid([(x,y,-.012) for x,y,z in ring]+ring,cube_faces,'C6C7C3')
        face([exit_point(p,-RAMP_HALF,.001),exit_point(p+.013,-RAMP_HALF,.001),exit_point(p+.013,RAMP_HALF,.001),exit_point(p,RAMP_HALF,.001)][::k],'989F9F')
    flush()

