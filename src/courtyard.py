"""教学楼内院。沿楼分层种植，以连廊和门洞的实坐标为起止点，单位米。"""
# Coordinates (u,v) go from the near bridge towards the outer passage.
# The upper-gallery piers stand exactly on its centreline. Enter the bay beside it.
def school_court(name,side,near,far,mid,depth,style):
    D=abs(far-near)
    C=D*.494
    R=4.17 if style==0 else min(3.54,D*.151)
    w=.712 if style==0 else .667
    def world(u,v):return (near+side*u,mid+v)
    def axis(u):
        t=max(0.,min(1.,u/D))
        if style==0:
            return 1.079-.57*sin(pi*t)**2+.992*t*t*(3-2*t)+.771*sin(t*6*pi)*sin(pi*t)**.53
        return (.53*sin(5*pi*t)-.348*sin(2*pi*t))*sin(pi*t)**.4+(2.131 if style==1 else 0)*t*t*(3-2*t)
    return dict(name=name,side=side,near=near,far=far,mid=mid,depth=depth,style=style,D=D,C=C,R=R,w=w,world=world,axis=axis)

def court_plans():
    plans=[]
    for label in ('西教学楼','东教学楼'):
        a,b=[r for r in school_links if r['tag'].startswith(label+' · ')][:2]
        s=-a['face']
        plans.append(school_court(label,s,a['x']+s*6.36,b['x']-s*b['width']/2,
                                 .5*(a['y0']+a['y1']),(a['y1']-a['y0'])*.5-1.68,0))
    # The smaller yard stops by the gallery in front of the western annexe. The southern
    # connecting strip between the two west blocks has open ends.
    a,b=school_links[4:6]
    plans.append(school_court('西南教学楼',-1,a['x']-a['width']/2,b['x']+b['width']/2,.3725,11.1,1))
    plans.append(school_court('西教学楼南院',-1,-78.12,-113.44,37.3725,7.637,2))
    return plans
gardens=court_plans()

def border_line(A,B,width,h,z,key):line(*A,*B,width,h,z,key)
def level_poly(points,z,key):
    signed=sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(points,points[1:]+points[:1]))
    face([(x,y,z) for x,y in (points if signed>=0 else points[::-1])],key)

def courtyard_bench(x,y,s,angle=0):
    # Light timber slats on dark, open curved end frames.
    co,si=cos(angle),sin(angle)
    def pt(a,b,z):
        return (x+a*co-b*s*si,y+a*si+b*s*co,z)
    blackiron='31383B'
    for t in (-.86,.86):
        for d in (-1,1):
            rod(pt(t,d*.211,.082),pt(t,d*.149,.492),.038,blackiron,8)
            box(*pt(t,d*.212,.107),.113,.105,.055,blackiron,angle)
        rod(pt(t,-.267,.486),pt(t,.28,.486),.036,blackiron,8)
        rod(pt(t,.211,.373),pt(t,.376,1.024),.035,blackiron,8)
        for j in range(9):
            def arm(i):return pt(t,.041-.249*cos(i*pi/9),.537+.182*sin(i*pi/9))
            rod(arm(j),arm(j+1),.026,'3B4140',7)
    for j in range(5):
        box(*pt(0,(j-2)*.098,.536),2.036,.087,.047,'CA8D48' if j%2 else 'DDA75B',angle)
    for j in range(3):
        box(*pt(0,.255+j*.034,.70+.126*j),2.04,.047,.101,'D49D51' if j%2 else 'E0AC61',angle)
        for t in (-.86,.86):rod(pt(t,.217+j*.034,.70+.126*j),pt(t,.25+j*.034,.70+.126*j),.011,'66615E',6)

def garden_paving(plan):
    gp=plan
    label=gp['name'];D=gp['D'];C=gp['C'];R=gp['R'];W=gp['w'];style=gp['style']
    s=gp['side'];axis=gp['axis'];xy=gp['world'];depth=gp['depth']
    # The single lawn comes within a narrow service strip of the two facades.
    group('院落 ｜ '+label+' · 连片草坪和花岗岩收边')
    cx,cy=xy(D/2,0)
    box(cx,cy,.013,D-.085,depth*2,.064,'yard_grass')
    for side in (-1,1):
        def kerb(a,b,v):border_line(xy(a,v),xy(b,v),.124,.065,.031,'A6A99B')
        kerb(.035,D-.035,side*depth)
        if not style:
            lo=side*(depth+4.602)*.5
            box(*xy(-2.007,lo),.013,4.184,depth-4.602,.064,'yard_grass')
            kerb(-4.108,.08,side*depth)
            kerb(-4.108,.01,4.602*side)
            border_line(xy(-4.087,side*depth),xy(-4.087,4.602*side),.136,.075,.032,'ACAFA4')
        for u in (.05,D-.05):
            v=4.61 if u<1 and not style else axis(u)*side+W+.14
            border_line(xy(u,side*v),xy(u,side*depth),.109,.055,.023,'A1A595')
    group('院落 ｜ '+label+' · 弯曲卵石路与梅花纹')
    def lineuv(a,b,z,width,mat):
        p,q=xy(*a),xy(*b)
        dd=hypot(p[0]-q[0],p[1]-q[1])
        h=(p[1]-q[1])*width/(2*dd);k=(q[0]-p[0])*width/(2*dd)
        level_poly([(p[0]+h,p[1]+k),(q[0]+h,q[1]+k),(q[0]-h,q[1]-k),(p[0]-h,p[1]-k)],z,mat)
    def motif(u,v,r,phi):
        # Five looping lobes, with a separate whorl of dark stones around the centre.
        for j in range(5):
            a=j*2*pi/5+phi
            def at(i):
                b=i*2*pi/16
                l=(.51-.413*cos(b))*r;h=.26*r*sin(b)*(1.-.2*cos(b))
                return (u+l*cos(a)-h*sin(a),v+l*sin(a)+h*cos(a))
            for k in range(16):lineuv(at(k),at(k+1),.071,.021,'60605B')
        for j in range(9):
            a=2*pi*j/9
            X,Y=xy(u+.16*r*cos(a),v+.16*r*sin(a))
            level_poly([(X+.016*cos(i*pi/3),Y+.016*sin(i*pi/3)) for i in range(6)],.073,'6E726B')
    # Offset the two edges along the path normal so the walking width is constant in turns.
    def path(u,v):
        k=(axis(u+.015)-axis(u-.015))/.03
        l=sqrt(1+k*k)
        return xy(u-v*k/l,axis(u)+v/l)
    def strip(u,a,b,v,z,key):
        level_poly([path(u,a),path(v,a),path(v,b),path(u,b)],z,key)
    start=.592 if not style else .394
    end=D-.389 if style!=2 else D+.07
    N=round((end-start)*6)
    for i in range(N):
        u=start+(end-start)*i/N;t=start+(end-start)*(i+1)/N
        if u>C-R+.34 and t<C+R-.34:continue
        strip(u,-W,W,t,.062,'pebbles')
        for k in (-1,1):
            strip(u,k*(W-.083),k*(W+.01),t,.065,'A8A79F')
            strip(u,k*(W-.126),k*(W-.098),t,.067,'5E6059')
    for a,b in ((start+(3.49 if not style else 1.27),C-R-1.),(C+R+1.08,end-1.09)):
        for u in np.linspace(a,b,max(2,round((b-a)/2.27)+1)):
            motif(u,axis(u),.32+.039*sin(u*3.91),u*.68)
    # Treads are aligned with the clear opening of the projecting bridge.
    if not style:
        oy=axis(0.)
        for i in range(2):
            z=.30-(i+1)*.079
            box(*xy(.168+i*.336,oy),z*.5,.336,5.044,z,'B1B1AB')
            box(*xy(.294+i*.336,oy),z+.002,.047,5.041,.005,'827F7B')
            box(*xy(.168+i*.336,oy),z-.017,.342,5.046,.034,'C8C4BB')
        box(*xy(-.248,oy),.301,.113,5.125,.004,'BD9490')
        # Half-round fan outside the last step. Eight alternating sectors and concentric strips.
        def fan(a,r):return xy(.673+r*cos(a),oy+r*sin(a))
        for i in range(64):
            a=pi*(i/64-.5);b=a+pi/64
            for r,q,m in [(.001,.592,'pale_aggregate'),(.592,.644,'7B7C79'),(.644,2.496,'pebbles' if (i//8)%2==0 else 'pale_aggregate'),(2.496,2.546,'777973'),(2.546,2.634,'BDC0B6')]:
                level_poly([fan(a,r),fan(a,q),fan(b,q),fan(b,r)],.069,m)
            if i%8==0 and i:
                border_line(fan(a,.646),fan(a,2.506),.034,.004,.071,'85837A')
        for j in (-1,1):
            motif(.679+1.641*cos(.549),oy+j*1.641*sin(.549),.369,.24*j)
    else:
        box(*xy(.213,0),.087,.426,2.159,.174,'C6C4BC')
    if style!=2:
        # Two open bays serve the rear wing. A single fan of contrasting
        # stones joins both of them to the narrower lane around the trees.
        half=3.387
        for i in range(2):
            h=.222-i*.078
            u=D-.176-i*.352
            box(*xy(u,0),h/2,.352,2*half,h,'B9B9B0')
            box(*xy(u-.136,0),h+.003,.037,2*half,.006,'7A7974')
        def outer_fan(i,r):
            a=pi*(i/64-.5)
            return xy(D-.704-r*cos(a),r*sin(a))
        for i in range(64):
            light='pebbles' if (i//8)%2 else 'pale_aggregate'
            for p,q,m in ((.001,.681,'pale_aggregate'),(.681,.736,'888680'),
                          (.736,half-.16,light),(half-.16,half-.107,'777671'),(half-.107,half,'C8C8BE')):
                level_poly([outer_fan(i,p),outer_fan(i,q),outer_fan(i+1,q),outer_fan(i+1,p)],.077,m)
            if i%8==0 and i:
                border_line(outer_fan(i,.74),outer_fan(i,half-.16),.035,.005,.079,'8A8880')
    group('院落 ｜ '+label+' · 圆形休息区和相对长椅')
    cen=xy(C,axis(C))
    rod((*cen,.023),(*cen,.076),R,'979A93',92)
    rod((*cen,.073),(*cen,.079),R-.093,'pale_aggregate',92)
    # Rectangular, slightly weathered slab bands inside a neat circular perimeter.
    for i in range(-5,6):
        u=i*R/5.65;l=sqrt((R-.122)**2-u*u)
        border_line(xy(C+u,axis(C)-l),xy(C+u,axis(C)+l),.025,.002,.080,'99988F')
        for j in (-2,-1,0,1,2):
            v=(j+.5*(i%2))*1.374
            if abs(v)>R-.21:continue
            t=sqrt((R-.129)**2-v*v)
            a=max(-t,u);b=min(t,u+R/5.65)
            if b-a>.077:border_line(xy(C+a,axis(C)+v),xy(C+b,axis(C)+v),.018,.002,.080,'A9A8A0')
    for k in (-1,1):
        courtyard_bench(*xy(C,axis(C)+k*(R-.654)),k)
    flush()

def courtyard_plants():
    section('07D  教学楼内院 ｜ 行道树、花木与球形灌木')
    state=rng.getstate()
    rng.seed(733234)
    def sample(name):
        o=flush()
        me=o.data;bpy.data.objects.remove(o,do_unlink=True)
        return me
    def put(name,me,x,y,z,scale):
        ob=add(name,me);ob.location=(x,y,z);ob.rotation_euler.z=rng.uniform(0.,2*pi)
        ob.scale=(scale,scale,scale)
    # The rounded crowns of the clipped shrubs sit distinctly above the grass.
    hedgeforms=[]
    for m in range(3):
        group('灌丛样本 · 内院球形冬青 %d'%m)
        for j in range(8):
            a=j*pi/4+.1*m
            R=.16+.056*(j%3)
            rod((.074*cos(a),.074*sin(a),0),(R*cos(a),R*sin(a),.726),.021,'615142',5)
        hues=('24432C','305535','385E38','457146','568544','748F53')
        for j in range(2):blob(0,0,.938,.68-j*.078,.69,.602,hues[1+j],14,8,.045)
        for j in range(68):
            a=2.399963*j
            v=1.-2*(j+.314)/68
            R=.639*sqrt(1-v*v)
            blob(R*cos(a),R*sin(a),.956+v*.531,.131,.134,.118,
                 hues[max(0,min(5,round(2.2+v*1.741+rng.uniform(-.96,.96))))],5,3,.173)
        hedgeforms.append(sample('冬青'))
    # Alternate young, forked ornamental trees and fuller border trees.
    young=[]
    for k in range(2):
        group('乔木样本 · 内院幼树 %d'%k)
        rod((0,0,0),(.02,.035,1.471),.061,'6C5744',7)
        col=leaf_sets[3 if k else 1]
        for j in range(8):
            a=j*2.39996+k
            R=rng.uniform(.49,1.026)
            top=(R*cos(a),R*sin(a),2.23+.19*j+rng.uniform(-.12,.16))
            b=(.54*top[0],.61*top[1],1.328+j*.124)
            rod((0,0,.71+j*.081),b,.035,'615142',6)
            rod(b,top,.024,'6D5540',5)
            for t in (.42,.82,1.21):
                x,y,z=(b[i]*(1-t)+top[i]*t for i in range(3))
                sprig(x,y,z+.19,.378,.414,.66,col,6,0,15)
        young.append(sample('幼树'))
    # A textured palm trunk and fans with a shared stem and split blades.
    group('乔木样本 · 教学楼棕榈')
    rod((0,0,.008),(-.079,.047,4.116),.161,'615142',10)
    for j in range(13):
        z=1.34+j*.208
        rod((-.02,.02,z),(-.02,.02,z+.09),.19,'6D5540',8)
    for j in range(24):
        a=2.399963*j
        h=3.02+.062*j
        lift=-1.18+2.2*j/23
        d=(.63+.31*cos(lift))
        def frond(u,v,z):
            return (-.079+u*cos(a)-v*sin(a),.047+u*sin(a)+v*cos(a),h+z)
        tip=frond(d,0,lift*.81)
        rod(frond(0,0,0),tip,.028,'526546',6)
        for m in range(-8,9):
            b=m*.132
            rad=.733+.276*rng.random()
            u=d+rad*cos(b)*cos(lift)
            v=rad*sin(b)
            z=lift*.843+rad*sin(lift)*cos(b)-.244*(abs(m)/8)**2
            bend=frond(u,v,z)
            A=frond(u+.052*sin(b),v-.055*cos(b),z-.048)
            B=frond(u-.052*sin(b),v+.055*cos(b),z-.048)
            T=frond(u+.264*cos(b),v+.26*sin(b),z-.27+lift*.084)
            color=leaf_sets[1][rng.choice([1,2,2,3,4]) if j>7 else rng.choice([0,1,2])]
            face((tip,A,bend),color);face((tip,bend,B),color);face((bend,A,T),color);face((B,bend,T),leaf_sets[1][2])
    palm=sample('棕榈')
    group('灌丛样本 · 丝兰')
    for j in range(61):
        a=2.39996*j
        r=.172+.548*sqrt(j/61)
        h=(.346+.767*(1-j/61)**1.4)*rng.uniform(.9,1.16)
        c=cos(a);s=sin(a)
        A=(r*.56*c-.046*s,r*.56*s+.046*c,h*.684)
        B=(r*.56*c+.046*s,r*.56*s-.046*c,h*.684)
        face([(0,0,.032),B,(r*c,r*s,h),A],leaf_sets[1][rng.choice([0,1,2,2,3,4])])
    yucca=sample('丝兰')
    for gp in gardens:
        D=gp['D'];C=gp['C'];R=gp['R'];W=gp['w'];xy=gp['world'];axis=gp['axis']
        depth=gp['depth'];style=gp['style'];label=gp['name']
        def topiary(u,v,r):
            put(label+' · 修剪冬青',rng.choice(hedgeforms),*xy(u,v),.041,r)
        def sap(u,v,size):put(label+' · 小乔木',rng.choice(young),*xy(u,v),.042,size)
        for k in (-1,1):
            for u in (np.linspace(1.18,D-1.78,8) if style!=1 else np.linspace(1.32,D-1.43,6)):
                v=k*(depth-rng.uniform(1.54,2.31))
                x,y=xy(u+rng.uniform(-.462,.462),v)
                tree(x,y,rng.uniform(.786,.975) if style!=2 else rng.uniform(.54,.73),rng.choice((0,1,3)),.043)
            if style!=2:
                for u in (2.64,7.26,C+.485,D-6.36,D-2.29):
                    v=k*(depth-rng.uniform(4.05,5.35))
                    if u<4. and k>0 and style==0:continue
                    if abs(u-C)<R and abs(v-axis(C))<R+1.25:continue
                    sap(u,v,rng.uniform(.746,1.235))
                if not style:
                    tree(*xy(-1.862,k*7.598),.809,1,.041)
                    plant_hedge(*xy(-.874,k*5.41),.528,2,.676,.541,.747)
                    for i in range(3):
                        put('教学区 · 丝兰',yucca,*xy(1.97+i*1.174,k*(6.374+.7*(i%2))),.051,rng.uniform(.783,1.14))
            # Trimmed balls follow both shoulders of the sinuous path, leaving the middle open.
            for start,end in ((3.84 if not style else 1.444,C-R-.615),(C+R+.687,D-1.161)):
                count=1+round((end-start)/3.424)
                for j in range(count):
                    u=start+j*(end-start)/max(1,count-1)+rng.uniform(-.238,.238)
                    offset=1.571+rng.uniform(.136,.669)
                    r=rng.uniform(.66,1.024)
                    if style!=2 and D-5.65<u<D-3. and k<0:
                        # Leave the broad end of the radial pattern clear.
                        u-=.89
                    if style!=2 and u>D-2.3:
                        topiary(u,k*(4.218+.128*cos(3*u)),r)
                    else:
                        topiary(u,axis(u)+k*offset,r)
            if not style:
                for j in (0,1):topiary(1.268+j*1.66,axis(0)+k*(3.415-.419*j),.881-.138*j)
            for j in (-1,1):
                u=C+j*(R+.86)*.796
                v=axis(C)+k*(R+.86)*.616
                if abs(v)<depth-1.22:topiary(u,v,rng.uniform(.727,1.028))
        if style==0:
            for side in (-1,1):
                for u in (5.213,13.4,19.6,26.214):
                    x,y=xy(u,side*(7.414+.397*cos(u)))
                    tree(x,y,rng.uniform(.593,.797),1,.048)
            put('教学楼 · 棕榈',palm,*xy(D-6.884,-6.195),.05,.967)
            put('教学楼 · 棕榈',palm,*xy(7.41,-6.179),.05,1.018)
            sap(10.278,-5.544,.884);sap(10.801,6.193,.735)
            sap(4.49,6.27,1.145)
    rng.setstate(state)

