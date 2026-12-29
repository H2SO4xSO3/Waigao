"""Build the four additional campus characters from sculpted fields in model units.
Reuses Naiwa's joint storage, surface nets and mesh writer. No image input is needed.
"""
from pathlib import Path
from functools import lru_cache
import math
import struct
import numpy as np
import frog_mesh as mesh
from frog_mesh import (ease, join, capsule, norm, tint, closed, BODY, HAND_L, HAND_R,
                       FOOT_L, FOOT_R, IRIS_L, IRIS_R, NECK, HEAD, NJ)

# Profile heights in metres, then the eye anchor, its visible radii and the skin ramp.
FAMILY = [
    ("奶蛋", 1.28, (141, 801, 52, 54), (249, 221, 148), (255, 241, 168)),
    ("小奶蛙", 1.18, (148, 811, 57, 64), (255, 216, 114), (255, 247, 164)),
    ("奶鼠", 1.38, (104, 751, 44, 45), (246, 218, 120), (255, 243, 156)),
    ("奶豆", 1.00, (254, 688, 110, 107), (251, 220, 70), (255, 252, 128)),
]

# Front silhouette sampled as (height, half width). Depth falls off elliptically.
PROFILES = [
    [(0,116),(6,197),(25,273),(67,335),(130,388),(214,424),(300,441),
     (400,444),(510,423),(620,388),(720,342),(810,289),(880,230),(935,165),
     (975,104),(994,50),(1000,2)],
    [(87,5),(96,117),(122,207),(156,253),(199,286),(266,312),(341,323),
     (411,316),(479,294),(546,275),(618,261),(699,255),(778,248),
     (849,234),(908,206),(951,161),(978,113),(994,62),(1000,1)],
    [(59,3),(76,134),(112,209),(165,250),(238,283),(304,290),(376,278),
     (456,241),(525,204),(600,183),(681,170),(733,158),(782,143),
     (825,110),(852,73),(863,38),(866,2)],
    [(79,2),(85,140),(107,245),(165,342),(248,418),(327,459),(421,484),
     (512,487),(600,473),(697,442),(795,381),(872,310),(940,216),
     (983,121),(998,54),(1000,4)],
]


def form(k, x, y, z):
    a = np.abs(x)

    def oval(cx, cy, cz, rx, ry, rz, power=2):
        q = np.abs((a-cx)/rx)**power + np.abs((y-cy)/ry)**power + np.abs((z-cz)/rz)**power
        return (q**(1/power) - 1) * min(rx, ry, rz)

    def limb(start, end):
        return capsule(a, y, z, start, end)

    rows = PROFILES[k-1]
    radius, = mesh.cubic(z, rows)
    depth = [.89, .837, .86, .866][k-1]
    f = np.sqrt(a*a + ((y-13*ease(570,840,z))/depth)**2) - radius
    f = np.maximum(f, np.maximum(rows[0][0]-z, z-rows[-1][0]))
    if k == 1:
        # A shallow, softly joined bill protrudes only in the centre of the face.
        f = join(f, oval(0, 298, 722, 103, 48, 26, 2.25), 36)
    elif k == 2:
        f = join(f, oval(164, 18, 121, 101, 122, 161, 4.4), 28)
        # Let the hands hang alongside the abdomen, with a gap below the shoulder.
        arm = mesh.pipe(a,y,z,[(233,0,539,67),(288,0,486,58),(329,3,421,50),
                              (351,11,359,37),(351,26,320,31),(342,34,296,15)],9)
        arm = join(arm,limb((350,37,355,26),(340,54,323,19)),7)
        f = join(f,arm,3+49*ease(389,533,z))
    elif k == 3:
        disk = oval(216, -17, 855, 142, 78, 144)
        recess = oval(216, 102, 855, 130, 93, 134)
        f = join(f,-join(-disk,recess,17),27)
        arm = mesh.pipe(a,y,z,[(153, 2, 480, 76),(216,4,445,63),(286,20,380,53),
                              (334,47,350,45)],11)
        for j in range(3):
            arm = join(arm,limb((323,34+j*16,357-j*12,23),
                                (378-j*10,45+j*21,328-j*6,18)),10)
        arm = join(arm,limb((290,56,391,19),(307,74,379,17)),7)
        f = join(f,arm,25+20*ease(350,532,z))
        f = join(f,oval(143,13,98,82,91,126,4.2),28)
    else:
        f = join(f,oval(0,354,506,191,81,46),34)
        f = join(f,limb((188,0,153,123),(189,17,18,60)),46)
    floor = 3 - z
    return -join(-f, -floor, 28)


@lru_cache(maxsize=2048)
def front(k, x, z):
    lo, hi = 12., 550.
    for _ in range(17):
        mid = (lo + hi)*.5
        if form(k, x, mid, z) > 0:
            hi = mid
        else:
            lo = mid
    return (lo+hi)*.5


def skin(k, step, spec):
    start = np.array([-step*(int(530/step)+.5)]*2+[-step*1.32], dtype="f")
    u, v, w = [np.arange(a, b, step, dtype="f") for a,b in zip(start,(550,550,1100))]
    field = form(k, u[:,None,None], v[None,:,None], w[None,None,:])
    p, quad, _ = mesh.surface_nets(mesh.resolve_faces(field), start, step)
    f = mesh.triangulate(p, quad)
    n = norm(mesh.smooth(mesh.normals(p, f), f, .32, 2))
    x, y, z = p.T
    a = np.abs(x)
    c = tint(spec[3], spec[4], ease(80, 907, z))
    # Soft occlusion at the ground, the shoulders and the ear folds.
    c *= (1 - .042 * (1 - ease(0, 159, z)))[:,None]
    if k == 3:
        ear = np.sqrt(((a-219)/128)**2 + ((z-854)/127)**2)
        c = tint(c, (248, 198, 113), (1-ease(.56,.98,ear))*ease(-6,13,y)*ease(667,746,z)*.93)
    if k==1:
        patch=np.sqrt((x/104)**2+((z-715)/29)**2)
        c=tint(c,(235,189,123), (1-ease(.21,1,patch))*ease(309,346,y)*.72)
    if k==2:
        c=tint(c,(255,197,90), np.exp(-((z-592)/108)**2)*ease(90,186,y)*.35)
    weights = np.zeros((len(p), NJ), "f")
    if k != 1:
        leg = ease(230, 84, z) * ease(28, 112, a)
        weights[:, FOOT_L] = leg*(x<0)
        weights[:, FOOT_R] = leg*(x>=0)
    if k in (2,3):
        paw = ease(313 if k==2 else 273,344 if k==2 else 325,a) * ease(231,299,z) * ease(592,447,z)
        weights[:, HAND_L] = paw*(x<0)
        weights[:, HAND_R] = paw*(x>=0)
    weights[:, BODY] = 1-weights.sum(axis=1)
    assert np.min(weights) >= -1.e-6
    return p,f,n,c,weights,np.full(len(p),15,"B")


def eyes(k, spec, pivots, simple):
    # Conform both surfaces of the iris to the face, leaving just a few mm of relief.
    # The pupil is placed in the frontal plane so the gaze doesn't diverge with the shell.
    if simple:
        return []  # No visible change to the silhouette of a shadow.
    ex,ez,rx,rz=spec[2]
    ex*=.955
    result=[]
    for sign,bone in [(-1, IRIS_L),(1, IRIS_R)]:
        pivot=np.array([sign*ex, front(k,ex,ez), ez])
        pivots[bone]=pivot
        def point(t, angle):
            r=math.sin(t)
            u=r*math.cos(angle)
            v=r*math.sin(angle)
            tilt=sign*[.095,.24,.20,.18][k-1]
            va,ua=v*math.cos(tilt)-u*math.sin(tilt),u*math.cos(tilt)+v*math.sin(tilt)
            x=sign*ex+rx*ua*.93
            z=ez+rz*va*.94
            iris=[(111,161,80),(239,228,150),(219,225,134),(240,243,185)][k-1]
            pupil=[.485,.671,.544,.568][k-1]
            texture=math.sin(angle*58+2*t)*.051+math.sin(angle*37-2*t)*.075
            c=np.asarray(iris)*(.994+texture*(1 if k==1 else .08)-.079*r)
            c=tint(c,(109,104,36) if k!=1 else (66,95,42),ease(.89,1.,r)*.70)
            radius=math.hypot(ua+sign*.046,va+.048)
            c=tint((19,22,16),c,ease(pupil-.031,pupil+.031,radius))
            sheen=math.hypot(ua+sign*.235,va-.242)
            c=tint(c,(255,255,248),(1-ease(.075,.15,sheen))*(.48 if k<3 else .26))
            return (x,math.cos(t),z),(0,1,0),c,0
        # Give the pupil a soft specular highlight, without an extruded eyeball.
        rows=np.r_[np.linspace(0,1.56,38),np.linspace(1.59,math.pi,8)]
        chunk=closed(rows,72,point,bone,16)
        p,f,n,c,w,m=chunk
        # Re-evaluate the field at every vertex, including the back of the lens.
        x,t,z=p.T.copy()
        lo=np.zeros_like(x)
        hi=np.full_like(x,550.)
        for _ in range(18):
            mid=(lo+hi)*.5
            inside=form(k,x,mid,z)<0
            lo=np.where(inside,mid,lo)
            hi=np.where(inside,hi,mid)
        p[:,1]=.5*(lo+hi)+.85+3.15*t
        # Smooth front-facing lighting follows the skin, even at the iris edge.
        grad=np.column_stack([form(k,x+1,lo,z)-form(k,x-1,lo,z),form(k,x,lo+1,z)-form(k,x,lo-1,z),
                              form(k,x,lo,z+1)-form(k,x,lo,z-1)])
        n=norm(grad)
        n=norm(.52*n+.48*np.array([0,1,0]))
        result.append((p,f,n,c,w,m))
    return result


def mouth(k):
    # Fine seams conform to each individual muzzle.
    half, middle, raise_end, depth = [(91,710,13,3.3), (94,684,13,5.7),
                                      (68,653,9,2.4), (170,474,15,8.6)][k-1]
    rows=np.linspace(-1,1,39)
    def point(t, angle):
        x=half*t
        r=math.sqrt(max(0,1-t*t))
        ht = depth*r*(1-abs(t)*.55)
        z=middle+raise_end*t*t + ht*math.sin(angle)
        y=front(k,x,z) + r*(1.1+3.4*math.cos(angle))
        n=norm(np.array([t*.09,math.cos(angle),math.sin(angle)]))
        hue = (102,49,12) if k!=3 else (76,49,14)
        return (x,y,z), n, hue, 0
    return closed(rows,12,point,BODY,17)


def tail():
    # A fine curved tail exits the back, tapering to a round tip on the viewer's right.
    def center(t):
        return np.array([-97-400*t, -156-244*t, 117+39*t-38*math.sin(1.80*math.pi*t)])
    def point(t,theta):
        direction=norm(center(t+.001)-center(t-.001))
        a=norm(np.cross(direction,[0,0,1]))
        b=np.cross(direction,a)
        n=a*math.cos(theta)+b*math.sin(theta)
        r=(12-6*t)*min(1,t*48,(1-t)*48)
        return center(t)+n*r,n,(198,161,73),0
    return closed(np.linspace(0,1,51),10,point,NECK,15)


def character(k, spec):
    scale=spec[1]/1000
    pivots=np.zeros((NJ,3),"f")
    pivots[BODY]=(0,0,430)
    pivots[NECK]=(-97,-156,117)
    for sign, hand, foot in [(-1,HAND_L,FOOT_L),(1,HAND_R,FOOT_R)]:
        pivots[hand] = (sign*220,0,529 if k==2 else 453)
        pivots[foot] = (sign*147,0,186)
    result=[]
    for simple in (False,True):
        parts=[skin(k,32 if simple else 12.5,spec), *eyes(k,spec,pivots,simple)]
        if not simple:
            parts.append(mouth(k))
        if k==3:
            parts.append(tail())
        p,f,n,c,w,m=mesh.combine(parts)
        base=p[:,2].min()
        p[:,2]-=base
        p*=scale/mesh.SCALE
        result.append(mesh.encode((p,f,n,c,w,m),spec[0]+(" / shadow" if simple else "")))
    return struct.pack("<4sIf",b"FAM1",NJ,spec[1])+(pivots*scale).astype("<f4").tobytes()+b"".join(result)


if __name__ == "__main__":
    target=Path(__file__).with_name("family.mesh")
    data=b"".join(character(i,s) for i,s in enumerate(FAMILY,1))
    target.write_bytes(data)
    assert target.read_bytes()==data
    print("Family meshes:",len(data),"bytes")
