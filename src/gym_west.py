"""体育馆西侧，沿北路转向二餐。数值由连续画面估算，单位为米。"""

# One continuous, walkable strip against the wall. A single bank of trees
# separates the walk and the road. At the west entrance only the two square
# collars remain. South of the bins the hedge runs right up to the kerb.
WEST_CURB=-47.24
WEST_INNER=-39.48
WEST_SKIRT=-34.83
WEST_FLOOR=.062
WEST_PITS=((-41.25,159.61),(-41.53,174.48))
WEST_BANKS=((WEST_CURB,WEST_INNER,122.79,144.51,1.42),
            (-45.213,WEST_INNER,178.72,198.83,.86))
WEST_TREES=(
    # x, y, mesh, yaw, crown width, height
    (-42.66,125.28,1,1.927,1.035,1.018),
    (-44.37,131.91,0,.281,1.026,.934),
    (-41.05,136.65,2,2.773,1.068,1.11),
    (-43.89,141.86,1,4.59,1.129,1.037),
    (*WEST_PITS[0],0,2.48,1.027,.968),
    (*WEST_PITS[1],2,5.47,.98,1.04),
    (-41.39,181.39,1,3.082,.989,.954),
    (-42.01,188.30,2,1.306,1.063,1.046),
    (-41.36,196.29,0,4.196,.969,.985),
)

def west_paving(bed_edge,lantern,drain):
    # Lay the blocks up to the well edges so that the soil, sunk a few cm,
    # can be seen between the roots and the flush four-piece stone collars.
    h=WEST_FLOOR
    # Close the reveals where the concrete drops below the grey brick.
    face([(WEST_CURB,116.34,.041),(WEST_CURB,116.34,h),
          (WEST_CURB,178.694,h),(WEST_CURB,178.694,.041)],'646764')
    def tile(x0,x1,y0,y1,z=h,mat='west_paver'):
        face([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],mat)

    y0=122.64
    for x,y in WEST_PITS:
        r=.736
        tile(WEST_CURB,WEST_SKIRT,y0,y-r)
        tile(WEST_CURB,x-r,y-r,y+r)
        tile(x+r,WEST_SKIRT,y-r,y+r)
        y0=y+r
        tile(x-r,x+r,y-r,y+r,.048,'west_soil')
        for side in (-1,1):
            box(x+side*(r-.058),y,.046,.116,2*r,.046,'91948E')
            box(x,y+side*(r-.058),.046,2*r-.244,.116,.046,'959891')
        # A fine closed seam in the paving, no raised planter plinth.
        for side in (-1,1):
            box(x+side*(r+.008),y,h,.016,2*r+.034,.004,'5C605D')
            box(x,y+side*(r+.008),h,2*r,.016,.004,'5C605D')
    tile(WEST_CURB,WEST_SKIRT,y0,178.694)
    # North of the end of the broad apron the west edge is a curved ribbon.
    tile(-41.904,WEST_SKIRT,178.694,198.92)
    tile(WEST_SKIRT,-32.86,122.64,198.92,h,'west_skirt')
    # The two returns open onto the S bend and the dormitory junction.
    for x0,x1,y0,y1,za,zb,mat in (
            (-41.904,-32.86,122.21,122.64,.016,h,'west_paver'),
            (-41.904,WEST_SKIRT,198.92,201.58,h,.039,'west_paver'),
            (WEST_SKIRT,-32.86,198.92,201.58,h,.039,'west_skirt')):
        face([(x0,y0,za),(x1,y0,za),(x1,y1,zb),(x0,y1,zb)],mat)
    # Narrow saw cuts and intermittent catch basins in the concrete apron.
    for a,b in ((134.92,157.44),(176.57,198.97)):
        box(WEST_SKIRT,(a+b)/2,h,.034,b-a,.004,'6C6E6B')
        for i in range(1,9):
            y=a+(b-a)*i/9
            box(-34.044,y,h,1.539,.017,.004,'81847E')
        for y in (a+2.73,b-2.21):
            drain(-34.47,y,pi/2)
    for x0,x1,lo,hi,r in WEST_BANKS:
        bed_edge(x0,x1,lo,hi,r,'west_ground',.103)
    # Broad paved bay. The gully and the two lidded bins are on the
    # end of the planting, in line across the bank rather than on the walk.
    for x,y in ((WEST_CURB-.276,126.51),(WEST_CURB-.276,145.79),
                (WEST_CURB-.276,178.21),(-46.98,196.35)):
        drain(x,y,pi/2)
    for i,col in enumerate(('355849','386151','455760')):
        x=WEST_CURB+.851+i*.747
        y=145.107+.04*sin(i*2.41)
        # Tapered body, seam beneath the hinged lid and two small wheels.
        rings=[(x+s*w,y+t*d,z) for w,d,z in ((.239,.247,.136),(.283,.303,.937))
               for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))]
        solid(rings,cube_faces,col)
        box(x,y,.942,.602,.648,.049,'263832')
        box(x,y,.998,.62,.663,.073,col)
        box(x,y+.277,.968,.247,.155,.048,'1F3431')
        box(x,y+.298,.613,.214,.018,.248,'CED1BC')
        for s in (-1,1):
            rod((x+s*.239,y-.132,.173),(x+s*.305,y-.132,.173),.11,'313534',12)
            rod((x+s*.297,y-.132,.173),(x+s*.31,y-.132,.173),.041,'686C68',10)
    # Match the small warm lamp at the end of the hedge. The second post
    # stays behind the northern canopy, leaving the inside footpath clear.
    lantern(-46.266,138.054,pi,True)
    lantern(-44.54,185.039,pi,True)
    # Slender pale pole beside the low entrance platform.
    x,y=-36.43,160.68
    rod((x,y,h),(x,y,.337),.124,'888C87',10)
    rod((x,y,.331),(x,y,5.347),.052,'D7DAD6',10)
    for sign in (-1,1):
        rod((x,y,5.15),(x,y+sign*.506,5.402),.035,'B9BFBD',8)
        box(x,y+sign*.538,5.43,.246,.462,.088,'6D7777')
        box(x,y+sign*.538,5.369,.19,.367,.041,'lamp_warm')
    luminaire('体育馆西 · 门侧小灯',x,y,5.287,11.48,1.5,(1.,.864,.685),-1)

WEST_PALETTES=(
    ('233B2C','304831','3B5936','55713D','76934B','9DAA5C'),
    ('22382B','304B33','405F39','627E3B','819745','A6AA56'),
    ('2D4328','43562D','5A6E32','7A8A41','A3A54C','C1B959'),
)

def west_crowns(take,limb):
    # High, spreading forks form the tunnel over the walk. Keep the lower
    # trunk continuous and unpainted, from the root flare to the first fork.
    state=rng.getstate()
    rng.seed(574934)
    for i,palette in enumerate(WEST_PALETTES):
        name='西路高枝'+str(i)
        group('乔木样本 · '+name)
        backlit_leaves.update(palette)
        for col in palette:special.setdefault(col,(col,12))
        fork=(3.28,3.03,3.64)[i]
        dx,dy=((.074,-.039),(-.06,.111),(.034,.087))[i]
        H=(10.14,9.73,10.67)[i]
        R=(4.85,4.634,4.963)[i]
        ring=[]
        sides=20
        bark=('west_bark','west_bark_mid','west_bark_lit','west_bark_mid')
        for k,(z,radius) in enumerate(((-.012,.271),(.169,.226),(.459,.201),
                                       (.944,.188),(1.36,.183),(1.85,.181),
                                       (2.16,.175),(2.68,.168),(fork+.23,.163))):
            prev=ring
            ring=[]
            for j in range(sides):
                a=(j+.106*sin(k*1.646+j))*2*pi/sides
                r=radius*(1+.044*cos(j*5.316)+.062*sin(k+j*2.679))
                ring.append((dx*z/fork+r*cos(a),dy*z/fork+r*sin(a),z))
            if k:
                for j in range(sides):
                    material='west_bark_mid'
                    face([prev[j-1],prev[j],ring[j],ring[j-1]],material)
        # Shallow, curved root buttresses merge into the taper. Keep their
        # irregular ends inside the soil and below the edge of each collar.
        for j in range(5):
            a=(j+.334*i)*2*pi/5+.223*sin(j)
            reach=.426+.073*cos(j*1.78+i)
            prev=[]
            for k in range(6):
                t=k/5
                r=.142+(reach-.142)*t
                b=a+.18*sin(3*t+i+j)
                w=.117*(1.-.79*t)
                h=(.33+.084*cos(j*4.17))*(1.-t)**2
                def root_point(u,z):
                    return (r*cos(b)-u*w*sin(b),r*sin(b)+u*w*cos(b),z)
                row=[root_point(u,v*h-.006) for u,v in ((-1,0),(-.53,.64),(.03,1),(.65,.58),(1,0))]
                if prev:
                    for n in range(4):
                        face([prev[n],row[n],row[n+1],prev[n+1]],'west_bark')
                prev=row
        # Dominant scaffold branches split into upward and outward sprays.
        # Each has a shallow arc and a few gaps where the sky can show.
        # Three leaders support the upper crown. Short rising limbs that
        # meet the trunk at different levels avoid a spoke-like joint.
        leaders=[]
        for j in range(3):
            a=2*pi*j/3+i*1.045
            elbow=(dx+.449*cos(a),dy+.449*sin(a),fork+.783+.307*j)
            leaders.append(elbow)
            limb((dx,dy,fork-.187+.097*j),elbow,.143-.016*j,.084,'west_bark_mid',10)
        for j in range(8):
            a=j*2.39996+i*1.263+rng.uniform(-.181,.181)
            u,v=cos(a),sin(a)
            d=R*(1.-.102*j)
            apex=fork+(H-fork)*(.403+.078*j)+.417*cos(j*1.75)
            P=max(leaders,key=lambda p:p[0]*u+p[1]*v) if j>2 else (dx,dy,fork-.35+.211*j)
            Q=(dx+.328*u*d,dy+.328*v*d,fork+.674+.25*j+.24*sin(a))
            J=(dx+.547*u*d-.22*v,dy+.547*v*d+.22*u,apex-.841)
            limb(P,Q,.105-.005*j,.065,bark[(j+1)%4],8)
            limb(Q,J,.067,.045,'west_bark',7)
            for t in range(3):
                e=a+.526*(t-1)+rng.uniform(-.14,.14)
                side=(t-1)*(.723+.096*cos(e))
                dist=d*(.904+.111*cos(e))
                pos=(dist*cos(e)-side*v*.41,dist*sin(e)+side*u*.41,
                     apex+.846*sin(2.391*j+e+t))
                start=Q if t==2 else J
                knee=tuple(.533*b+.467*c+off for b,c,off in zip(start,pos,(.26*v,-.26*u,-.14)))
                limb(start,knee,.057,.038,'west_bark_mid')
                limb(knee,pos,.039,.014,'west_bark',5)
                w=rng.uniform(1.102,1.451)
                x,y,z=pos
                sprig(x,y,z,w,w*.956,w*.813,palette,8,-1,11)
                for k in range(5):
                    b=k*2.39996+e
                    ax=x+w*.778*cos(b)
                    ay=y+w*.778*sin(b)
                    az=z+w*(.064+.601*sin(b*1.754+j))
                    r=w*rng.uniform(.399,.622)
                    sprig(ax,ay,az,r,r*.908,r*1.011,palette,6,int(az>z+.234),14)
                    if k%2:
                        tip=(ax+r*.713*cos(b),ay+r*.713*sin(b),az+r*.515)
                        sprig(*tip,.366,.391,.419,palette,5,1,12)
        # Break up the silhouette above walking height. Shoots hang lower
        # toward the road while the centre of the tree remains translucent.
        for j in range(9):
            a=2.39996*j+.691*i
            u,v=cos(a),sin(a)
            P=max(leaders,key=lambda p:p[0]*u+p[1]*v)
            knee=(u*1.87,v*1.87,4.93+.39*cos(j*4.65))
            d=3.41+.692*sin(j*1.732)
            tip=(u*d+.27*v,v*d-.27*u,4.79+.55*cos(j*3.43+i))
            limb(P,knee,.062,.037,'west_bark_mid',6)
            limb(knee,tip,.039,.012,'west_bark',5)
            for k in range(5):
                r=.72+.128*sin(k*4.03)
                a1=k*2.39996+i
                x,y,z=tip
                sprig(x+.79*cos(a1),y+.79*sin(a1),z+.411*sin(2*a1),r,r*.883,r*.765,palette,6,-1,16)
        take(name)
    rng.setstate(state)

def west_plants(clipped,bush,tuft):
    state=rng.getstate()
    rng.seed(574935)
    section('07M  体育馆西 ｜ 贴墙步道、门前方树穴与临路矮篱')
    for x,y,k,angle,s,h in WEST_TREES:
        well=(x,y) in WEST_PITS
        z=.048 if well else .103
        verge_instance('西路高枝'+str(k),'西门 · 方树穴' if well else '西路 · 乔木',
                       x,y,z,angle,s,s,h)
        if well:
            for j in (0,2,3,6):
                a=j*pi/4+angle
                v=.459+.154*cos(j*.71)
                verge_instance('麦冬','方穴 · 树脚',x+.427*cos(a),y+.427*sin(a),z,a,v,v,v*.634)

    group('园艺 ｜ 花木 · 平剪冬青 · 西路')
    # A dark low hedge folds around the south return. The northern bank
    # has a low understory, not a waist-high screen in front of the shops.
    x=WEST_CURB+.728
    clipped(x,124.24,x,143.047,1.048,.618,.103)
    for s,y in ((-1,124.24),(1,143.047)):
        for j in range(6):
            a=(j+.5)*pi/12
            bush(x+.932*(1-cos(a)),y+s*.862*sin(a),.491+.034*cos(2*j),3,1.,.696,.103)
        clipped(x+.912,y+s*.848,-42.38,y+s*.848,1.004,.559,.103)
    # A second, lower layer of lightly shaded leaves at the two entrances
    # to the inner walk. Most of the middle stays visually open.
    for x,y,r in ((-44.26,124.49,.689),(-41.43,124.09,.881),(-40.55,125.49,.667),
                  (-41.41,143.39,.681),(-40.59,142.88,.611),(-44.04,179.78,.482),
                  (-41.97,197.743,.461),(-40.64,197.63,.601),(-44.04,197.74,.538)):
        bush(x,y,r,3,1.,.715,.103)
    clipped(-44.589,180.07,-44.589,198.115,.707,.363,.103)
    clipped(-44.22,198.218,-40.75,198.218,.783,.494,.103)
    # Turn of the northern hedge, before the gap at the corner.
    clipped(-35.98,200.972,-33.71,200.972,.637,.69)
    for x,y,r in ((-35.616,200.237,.557),(-34.424,200.215,.614)):
        bush(x,y,r,3,1.,.96)
    flush()

    # Denser understory behind the canteen hedge. Keep both the path to
    # the west door and the sightline through the north trees unplanted.
    for x,y,r in ((-43.14,125.01,1.18),(-44.16,126.42,1.153),(-41.35,129.23,1.036),
                  (-43.41,132.31,1.11),(-41.21,137.52,1.067),(-44.16,140.38,1.238),
                  (-42.63,141.91,1.163),(-41.67,142.24,.975)):
        for i in range(3):
            a=i*2.4+y
            bush(x+.397*cos(a),y+.538*sin(a),r*(1.-.142*i),3 if i%2==0 else 2,
                 1.,1.073-.133*i,.103)

    # Varied patches of liriope concentrate at the kerb. Sparse ground cover
    # is recessed from the paving and from the flared base of each trunk.
    for a,b,lo,hi,r in WEST_BANKS:
        for j in range(42):
            x=rng.uniform(a+.94,b-.88)
            y=rng.uniform(lo+.996,hi-1.084)
            if any(hypot(x-u,y-v)<.946 for u,v,*_ in WEST_TREES):continue
            if j%3==1:
                bush(x,y,.418+.108*cos(j*2.64),3 if j%2 else 2,1.,.542,.103)
            for k in range(2+j%4):
                t=2.39996*k+j
                tuft(x+.367*cos(t),y+.358*sin(t),.104)
        for j in range(16):
            t=lo+1.704+j*(hi-lo-3.408)/15
            if j%5!=2:tuft(b-.674+.079*sin(j*1.578),t,.104)
    # At the end of the turn, evergreens fill the end of the existing
    # curved bed. Keep the main-building footpath and the curve separate.
    tree(-39.39,106.21,1.041,4,.103)
    tree(-39.87,110.27,.917,4,.103)
    for x,y,r in ((-41.04,107.03,.761),(-40.84,108.12,.84),(-40.83,109.66,.72),
                  (-40.28,111.1,.787),(-38.85,112.01,.714),(-37.44,112.11,.812),
                  (-38.03,108.19,.961),(-38.12,105.43,.727),(-39.93,105.17,.543)):
        bush(x,y,r,3,1.,.78+.085*cos(y),.103)
        for j in range(4):
            a=j*1.571+y
            tuft(x+.657*cos(a),y+.65*sin(a),.104)
    rng.setstate(state)
