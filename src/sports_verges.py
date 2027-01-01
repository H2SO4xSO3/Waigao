"""体育馆四面与田径场西侧。种植坐标跟随围网、球场和场馆的实际建模轴线。"""

hall_beds=((133.2,157.5),(176.5,199.32))
court_beds=((118.68,131.25),(138.9,163.03),(171.41,182.7))
north_beds=((-32.5,-26.74),(-19.28,-8.71),(-1.29,9.22),(16.81,22.36))
outer_beds=((210.31,228.394),(292.464,306.72),(310.661,336.38))
# The two paths immediately beside the stand are full-width crossings.
track_beds=((184.96,TRACK_GATES[0]-2.51),
            (TRACK_GATES[0]+2.51,WEST_POLES[0]-1.08),
            (WEST_POLES[0]+1.08,WEST_POLES[1]-1.08),
            (TRACK_GATES[2]+2.51,WEST_POLES[2]-1.08),
            (WEST_POLES[2]+1.08,WEST_POLES[3]-1.08),
            (WEST_POLES[3]+1.08,348.95))

# The fence, floodlights and both ends of the stand have fixed clearances.
# These beds stop before the brick approaches, and leave the run-out paved.
def sports_verges(edge,slab):
    group('运动区 ｜ 西网内侧树池与边道')
    W=TRACK_WEST
    slab(W+.012,TRACK_X-47.43,183.873,234.62,.046,'paver_bond')
    slab(W+.012,TRACK_X-47.43,286.19,349.29,.046,'paver_bond')
    # The outer sprint strip starts at x=56.299. Keep over a metre of
    # paving between the kerb and the lane-eight white line, also at the turns.
    for a,b in track_beds:
        edge(W+.207,W+1.461,a,b,.407)
    for y in WEST_POLES:
        # A paved square to service each floodlight without trampling plants.
        slab(W+.16,W+2.21,y-.936,y+.936,.061,'side_lane')
    group('运动区 ｜ 网外南北林地与看台背面花池')
    edge(42.91,W-.67,184.23,202.156,2.02)
    edge(43.49,W-.69,337.04,348.861,1.76)
    # Keep a narrow tree shoulder between the road and the big road-side
    # bed. The two short breaks correspond to the ball-court passages.
    for a,b in court_beds:
        edge(46.98,51.28,a,b,1.29)
    # Rounded islands turn into the east road and border the southwest walk.
    group('运动区 ｜ 体育馆四角花池与墙根绿化')
    for side in (-1,1):
        def strip(d0,d1,y0,y1,r):
            edge(*sorted((-5+side*d0,-5+side*d1)),y0,y1,r)
        for a,b in ((135.5,156.96),(177.04,198.737)):
            strip(28.61,30.57,a,b,.736)
        strip(31.85,36.72,125.111,132.814,1.77)
        strip(28.21,31.48,199.413,201.403,.748)
    flush()


def verge_species():
    # A few instanced crowns. Separate yellow-green clusters sit above the
    # darker crown. Their small sprays catch sunlight without glowing at night.
    state=rng.getstate()
    rng.seed(175206)
    forms={}
    tones={
        '金叶':('304322','475A27','708031','9C9E33','CDC341','EACC56'),
        '绿荫':('253A29','314D31','496839','637D40','789749','9CAB52'),
        '紫叶':('351F27','4E2B33','69353B','874748','AB6050','C9795C'),
        '窄冠':('253D27','38582E','517234','659040','88A54D','ACBC64'),
        '嫩黄':('90832A','AC982A','CBAE30','E1C337','F2D647','F9E068'),
    }
    for palette in tones.values():
        backlit_leaves.update(palette)
        for key in palette:special.setdefault(key,(key,12))
    def take(name):
        ob=flush()
        forms[name]=ob.data
        if name in tones or name in ('金叶乙','山墙甲','山墙乙'):
            # Only smooth leaf clusters. Branches retain their bark facets.
            leaf=[m.name in backlit_leaves for m in ob.data.materials]
            for polygon in ob.data.polygons:
                polygon.use_smooth=leaf[polygon.material_index]
        bpy.data.objects.remove(ob,do_unlink=True)
    def limb(start,end,r0,r1,color,n=6):
        # Two radii keep the leading shoot strong near a fork and slender
        # where it disappears into leaf clusters.
        u,v=Vector(start),Vector(end)
        axis=(v-u).normalized()
        right=axis.orthogonal().normalized()
        back=axis.cross(right)
        ring=[cos(i*2*pi/n)*right+sin(i*2*pi/n)*back for i in range(n)]
        solid([tuple(p+radius*d) for p,radius in ((u,r0),(v,r1)) for d in ring],
              [tuple(reversed(range(n))),tuple(range(n,2*n))]+
              [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],color)
    for idx,name in enumerate(('金叶','绿荫','紫叶','窄冠','金叶乙','山墙甲','山墙乙')):
        gable=name.startswith('山墙')
        if name=='山墙甲':before_gables=rng.getstate()
        gold=idx in (0,4)
        slim=idx==3
        group('乔木样本 · 运动区'+name)
        palette={'金叶乙':'金叶','山墙甲':'绿荫','山墙乙':'窄冠'}.get(name,name)
        leaves=tones[palette]
        # Fork the slim trees above the top rail to keep the wire visible.
        fork=3.74 if slim else (1.48 if idx==2 else 2.18+.162*sin(idx*2.08))
        r=.122 if slim or idx==2 else .183
        H=9.62 if slim else (4.61 if idx==2 else 8.91)
        R=1.28 if slim else (1.62 if idx==2 else 3.47)
        if gable:
            fork,H,R=(2.71,6.74,2.84) if idx==5 else (2.87,7.48,2.656)
        bark='C4C0AB' if gable else ('E0E0D3' if idx!=2 else '615142')
        limb((0,0,-.012),(.018,0,1.14),r*1.15,r*.981,bark,9)
        limb((.018,0,1.116),(0,0,fork+.147),r,r*.819,'615142',9)
        limb((0,0,fork),(.065,-.022,H*.87),r*.789,r*.23,'6C5744',7)
        count=19 if gold else 16
        for j in range(count):
            a=2.39996*j+idx*1.276+rng.uniform(-.18,.18)
            t=(j+.38)/count
            c,s=cos(a),sin(a)
            z=fork+(H-fork)*(.258+t*.638)+.203*sin(j*3.735)
            d=R*(.31+1.014*t if slim and t<.4 else .798)*sqrt(1-t*t)*rng.uniform(.804,1.1)
            tip=(c*d,s*d,z)
            start=fork+(z-fork)*(.05+.52*t+.101*cos(a*2.6))
            knee=(c*d*.521-.119*s,s*d*.464+.112*c,start+(z-start)*(.48+.139*sin(j*4.33)))
            limb((.041*t,-.019*t,start),knee,r*(.468-.188*t),r*.237,'615142')
            limb(knee,tip,r*.237,r*.077,'6C5744',5)
            w=R*(.378 if not slim else .454)
            h=w*(1.087 if not slim else 1.52)
            sprig(*tip,w,w*.928,h,leaves,7,-1,9)
            for i in range(5):
                phi=a+i*2.4
                v=cos(phi);u=sin(phi)
                x1=c*d+.702*w*v;y1=s*d+.744*w*u
                z1=z+h*(.617*sin(1.996*i+j)+.18)
                sprig(x1,y1,z1,.574*w,.548*w,h*.659,leaves,6,0 if z1<z else 1,12)
                if gold and z1>z-.226 and rng.random()>.08:
                    sprig(x1+.276*v,y1+.252*u,z1+.534*h,.473,.484,.418,
                          tones['嫩黄'],5,1,12)
        take(name)
        if gable:
            # Keep the bole plumb. Prune the back of each crown close to
            # the gable, allowing the outer limbs to shade the paving.
            for vert in forms[name].vertices:
                p=vert.co
                if p.y<-.21:p.y=-.21+.186*(p.y+.21)
                elif p.y>.21:p.y=.21+.825*(p.y-.21)
            forms[name].update()
    rng.setstate(before_gables)
    # These trees have their lower limbs pruned over the road. Keep the
    # stem behind the hedge and lean gradually out from the wall above 2 m.
    elm=forms['绿荫'].copy()
    elm.name='乔木样本 · 运动区北墙高枝'
    for vertex in elm.vertices:
        p=vertex.co
        t=min(1.,max(0.,(p.z-1.16)/1.38))
        p.y+=1.835*t
        p.z+=.755*t
    elm.update()
    forms['高枝']=elm
    # Mounding leaves and flower spikes are shared across a few small
    # patches by the noticeboard. They never generate walking collisions.
    for bloom in (0,1):
        group('园艺 ｜ 花木 · '+('紫花地被' if bloom else '路缘麦冬'))
        for i in range(18):
            a=i*2.4
            radius=rng.uniform(.096,.283)
            x=radius*cos(a);y=radius*sin(a)
            h=rng.uniform(.117,.278)
            shade=rng.choice(('3E552D','667A36','88974B','596E2E'))
            solid([(0,0,0),(.5*x-.127*y,.5*y+.127*x,h),(.51*x+.127*y,.51*y-.127*x,h),
                   (x,y,h*.46)],[(0,2,1),(1,2,3)],shade)
        if bloom:
            for i in range(3):
                x=.081*cos(2.1*i);y=.081*sin(2.1*i)
                h=.295+.066*i
                rod((0,0,0),(x,y,h),.006,'698041',3)
                for k in range(5):
                    a=k*2*pi/5
                    u=.052*cos(a);v=.052*sin(a)
                    face([(x,y,h),(x+u-v*.485,y+v+u*.485,h+.068),
                          (x+u+v*.485,y+v-u*.485,h+.066)],'A89BD5' if k%2 else '7B64AE')
        take('花穗' if bloom else '麦冬')
    rng.setstate(state)
    return forms


def verge_instance(species,label,x,y,z,angle,sx,sy,sz):
    ob=add(label,verge_meshes[species])
    ob.location=(x,y,z)
    ob.rotation_euler.z=angle
    ob.scale=(sx,sy,sz)
    return ob


def plant_verges():
    # Use a private sequence so adding a flower cannot move a distant tree.
    state=rng.getstate()
    rng.seed(62195)
    def woody(species,label,x,y,size=1,z=.129,wide=1,deep=1,angle=None):
        a=rng.uniform(0,2*pi) if angle is None else angle
        return verge_instance(species,label,x,y,z,a,wide*size,deep*size,size)
    def bush(x,y,r,t=2,depth=1,height=.77,base=.129):
        h=r*height
        plant_hedge(x,y,base+h*.771,t,r,h,r*depth)
    def tuft(x,y,base=.131,flower=False):
        v=rng.uniform(.787,1.314)
        verge_instance('花穗' if flower else '麦冬','林下地被',x,y,base,rng.random()*2*pi,v,v,v)
    def clipped(x,y,X,Y,width,height,base=.129,curve=None):
        # A slightly chamfered hedge follows the kerb, with a shadowed
        # underside, rounded ends, and uneven individual tips above the cut.
        length=hypot(X-x,Y-y)
        c=(X-x)/length;s=(Y-y)/length
        def p(d,w,h):
            px=x+c*d-w*s
            py=(curve(px) if curve else y+s*d)+w*c
            return (px,py,base+h)
        hw=width*.5
        segments=max(3,round(length/.428))
        prev=[]
        for j in range(segments+1):
            d=j*length/segments
            endcap=min(1.,j,segments-j)
            r=hw*(.641+.359*endcap)+.016*sin(j*2.71)
            h=height+rng.uniform(-.032,.032)-.059*(1-endcap)
            sec=[p(d,u*r,v*h) for u,v in ((-.92,0),(-1,.76),(-.847,.965),
                                         (0,1),(.848,.98),(1,.812),(.932,0))]
            if not prev:face(sec[::-1],'405B35')
            else:
                for i,col in enumerate(('354D2A','496C37','60793C','657B41','4F6B3B','354B2D')):
                    face([prev[i],sec[i],sec[i+1],prev[i+1]],col)
                for k in range(7):
                    t=d-rng.random()*length/segments
                    u=rng.uniform(-.94,.94)
                    a=p(t,u*r,h-.077)
                    b=p(t+.11,u*r-.037,h+.031)
                    q=p(t+.145,u*r+.026,h+.077)
                    e=p(t+.04,u*r+.063,h+.027)
                    face([a,b,q,e],rng.choice(('748F4E','65824B','58753A','60793C')))
            prev=sec
        face(prev,'405B35')

    section('07H  体育馆 ｜ 四角绿岛和门前花木')
    group('园艺 ｜ 花木 · 平剪冬青 · 馆前与两翼')
    for side in (-1,1):
        def at(d):return -5+side*d
        # The two access aprons stop the beds short of the side canopies.
        for lo,hi in hall_beds:
            clipped(at(35.826),lo+.81,at(35.826),hi-.81,1.039,1.033,.166)
            for i in range(7):
                t=(i+.5)/7
                y=lo+(hi-lo)*t
                bush(at(34.75+.22*cos(i*3.07)),y,.723+.12*cos(i),3 if i%3 else 2,1.135,.69,.166)
                if i%2:
                    for j in range(5):tuft(at(35.019+.119*j),y+.773+j*.227,.168)
            for y in (lo+.902,hi-.902):
                bush(at(33.878),y,.815,3,1.,.86,.166)
                bush(at(32.831),y,.579,2,1.,.75,.166)
        # Narrow evergreen understory beside the windows and a paved gap
        # between it and the tall, yellow-green crowns.
        for a,b in ((135.5,156.96),(177.04,198.737)):
            for i in range(12):
                y=a+(b-a)*(i+.5)/12
                bush(at(29.622+.143*sin(i)),y,.742+.172*sin(i*1.72),3,1.14,.95)
                if i in (0,5,10):
                    tree(at(29.704),y,.562+.056*sin(i),4,.128)
            for i in range(17):tuft(at(30.254),a+.759+i*1.21)
        # The transition beside the signboard is lower and more open than
        # the side alleys. A purple crown marks the bend in the path.
        x=at(34.147)
        woody('紫叶','馆前转角 · 紫叶树',x,129.495,1.238)
        bush(at(35.214),131.444,.941,2)
        bush(at(33.274),131.77,.716,3)
        bush(at(32.983),127.81,.896,3)
        for i in range(12):
            t=i*pi/11
            bush(x+1.776*cos(t),127.852-2.026*sin(t),.535+.094*cos(3*t),2)
        for i in range(28):
            tuft(x+1.44*cos(i*.652),126.876+.528*sin(i*2.66),.13,i%3==0)
        # Step down at the end of each north wing.
        bush(at(29.35),200.217,.799,3)
        bush(at(30.522),200.435,.698,2)
    # Curve around the posters without masking the displays or stone.
    for a,b in ((-31.912,-14.535),(6.446,22.104)):
        clipped(a,0,b,0,.943,.881,.103,lambda x:gym_upper(x)+.917)
    for left,right in ((-31.657,-20.41),(12.27,22.316)):
        for i in range(10):
            x=left+(right-left)*(i+.5)/10
            u=gym_upper(x)
            tuft(x,u+.38,.104,i%3==0)
            tuft(x+.229,u+.418,.104,i%2==0)
    for x,y,r in ((-30.108,128.921,.833),(-21.687,129.036,.866),(14.59,129.109,1.031)):
        woody('绿荫','体育馆前 · 阔叶小乔木',x,y,.732*r,.103)
    woody('紫叶','宣传栏东头 · 紫叶小乔木',20.926,128.748,1.164,.103)
    # Beds facing the basketball fence. Leave gaps at the entries. Alternate
    # evergreen spires and broad shade behind the first row of street trees.
    for a,b in court_beds:
        n=round((b-a)/4.9)
        for i in range(n):
            y=a+(i+.54)*(b-a)/n
            k=(3,4,0,1)[i%4]
            tree(49.574+.316*cos(i),y,.871+.096*sin(i),k,.129)
            bush(48.562,y-1,.932,2)
        for j in range(round((b-a)/1.93)):
            bush(50.455,a+1.202+1.83*j,.617+.081*cos(j),3,1.43)
    flush()

    section('07J  北路 ｜ 平剪绿篱、窗下灌丛和乔木')
    group('园艺 ｜ 花木 · 平剪冬青 · 体育馆北路')
    clipped(-39.295,209.387,23.446,209.387,1.496,1.157)
    for i,(a,b) in enumerate(north_beds):
        # The three emergency exits between the islands have clear
        # aprons. Match the darker conifers seen a little west of centre.
        clipped(a+.64,200.913,b-.64,200.913,.684,.722)
        n=round((b-a)/3.82)
        for j in range(n):
            x=a+(b-a)*(j+.5)/n
            if (i+j)%3==1:
                tree(x,200.507,.491+.009*i,4,.129)
            else:
                woody('高枝','北墙 · 阔叶树',x,200.362,.794+.045*cos(x),wide=.516,deep=.398,angle=0)
        for j in range(round((b-a)/.743)):
            x=a+.481+j*.733
            tuft(x,201.253,.133,j%5==0)
    flush()

    section('07K  田径场 ｜ 西网内的窄冠树、外侧树丛和看台树池')
    group('园艺 ｜ 花木 · 平剪冬青 · 西网外沿')
    W=TRACK_WEST
    for a,b in track_beds:
        # Lane side: upright deciduous trees with a visible whitewashed
        # trunk. Never place a tree on a light footing or across a gateway.
        n=max(1,round((b-a)/5.23))
        for j in range(n):
            phase=.5 if n==1 else .659+.039*cos(.47*a+j*2.3)
            y=a+(b-a)*(j+phase)/n
            x=W+.775+.059*sin(2.11*j)
            woody('窄冠','田径场 · 网内白干乔木',x,y,.997+.096*cos(y),
                  wide=1.098,deep=1.255,angle=.266*sin(y))
        for j in range(round((b-a)/.872)):
            y=a+.56+j*.859
            if (j+1)%5 not in (3,4):
                bush(W+.682,y,.364+.056*sin(j*1.36),3 if j%4 else 2,1.284,.729)
            tuft(W+1.107,y-.105)
            tuft(W+1.018,y+.214)
    # Wider shade at both corners, outside the wire. Trees, lawn and
    # mounded shrubs turn the corner but stop before all three gate paths.
    for a,b in ((184.23,202.156),(337.04,348.861)):
        n=round((b-a)/5.31)
        for j in range(n):
            y=a+(b-a)*(j+.466)/n
            tree(45.525+.514*cos(j),y,.94+.103*sin(y),1 if j%2 else 0,.129)
            tree(50.369+.361*sin(j),y+.479,.837+.069*cos(y),3 if j%2 else 4,.129)
            if j%2==0:woody('紫叶','网外 · 紫叶小乔木',48.211,y+.355,.876)
        for j in range(round((b-a)/1.726)):
            y=a+1.412+j*1.625
            bush(52.302,y,.808,2,1.124,.879)
            bush(44.417,y,.701,3)
    for a,b in ((184.23,202.156),*outer_beds,(337.04,348.861)):
        x=44.21 if a<205 else 44.283
        clipped(x,a+1.661,x,b-1.623,1.126,.893)
        for j in range(round((b-a)/1.24)):
            y=a+.892+1.192*j
            if j%5<3:tuft(52.279,y,.134)
            if j%4==1:bush(48.661,y,.938,3,1.049,.811)
    # Small trees stand between the rear wall and the roadway. Keep the
    # east dormitory porch and the stand's return stairs visible.
    for a,b in ((236.141,242.642),(254.11,282.566)):
        clipped(42.427,a+.416,42.427,b-.416,.922,.849)
    flush()
    section('07L  西路 ｜ 宿舍端墙下的绿带')
    # The two lamp bases sit between the three trunks in each bed.
    # A low margin of liriope leaves the stone edges and drains exposed.
    for x0,x1,lo,hi,side in gable_beds:
        axis=(x0+x1)/2
        for i in range(32):
            t=(i+.5)/32
            y=lo+1.04+(hi-lo-2.08)*t
            if min(abs(y-(lo+(hi-lo)*j/3)) for j in (1,2))<.51:continue
            tuft(axis+side*(.821+.036*sin(i*3.24)),y,.129,i%11==3)
    for a,b in ((133.2,147.51),(176.50,199.32)):
        for i in range(round(b-a)):
            y=a+1.148+i*.876
            if min(abs(y-183.84),abs(y-197.91))>.84:
                tuft(-44.824+.107*sin(i*1.97),y,.129,i%8==4)
    rng.setstate(state)
