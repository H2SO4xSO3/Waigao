"""图 6。体育馆前广场的折角树带、路缘和雕塑。屋面南沿为 y=129.25。"""
# The lane bends around the trees. Where the main north/south crosswalk meets
# the entrance, both sides of the green strip return into the planting.
def gym_edge(x):
    return 116.27 + 2.563*math.exp(-((x+4)/16.5)**2)-.0021*(x+4)**2
def gym_upper(x):
    return gym_edge(x)+7.12

def gym_plot(x0,x1,south,north,r,mat='yard_grass',kerb=.128):
    P=[]
    def p(x,y):P.append((x,y))
    for j in range(15):
        a=pi/2*j/14
        x=x0+r*(1-cos(a));p(x,south(x)+r*(1-sin(a)))
    n=math.ceil(x1-x0-2*r)
    for j in range(1,n):
        x=x0+r+(x1-x0-2*r)*j/n;p(x,south(x))
    for j in range(15):
        a=pi/2*j/14;x=x1-r+r*sin(a);p(x,south(x)+r*(1-cos(a)))
    for j in range(15):
        a=pi/2*j/14;x=x1-r+r*cos(a);p(x,north(x)-r*(1-sin(a)))
    for j in range(n-1,0,-1):
        x=x0+r+(x1-x0-2*r)*j/n;p(x,north(x))
    for j in range(15):
        a=pi/2*j/14;x=x0+r-r*sin(a);p(x,north(x)-r*(1-cos(a)))
    level_poly(P,kerb-.025,mat)
    for A,B in zip(P,P[1:]+P[:1]):
        border_line(A,B,.154,kerb+.011,kerb/2-.005,'8B8D85')
        border_line(A,B,.167,.022,kerb+.002,'B7B9AC')

def sport_light(x,y,hand=1):
    rod((x,y,.02),(x,y,6.58),.061,'BCD3D0',10)
    rod((x,y,.03),(x,y,1.27),.094,'477084',10)
    rod((x,y,4.683),(x+hand*.947,y-.13,5.324),.056,'D5E5E1',9)
    box(x+hand*1.078,y-.15,5.349,.634,.206,.087,'A4B9B9')
    box(x+hand*1.078,y-.15,5.307,.594,.19,.036,'lamp_cool')
    luminaire('体育馆 · 庭灯',x+hand*1.078,y-.15,5.19,12.,1.43,(.82,.949,1.),-1)
    plate=box(x,y,5.913,1.326,.681,.098,'546775')
    for k in (-1,1):
        box(x+k*.657,y,5.923,.047,.706,.131,'C6D6DD')
        box(x,y+k*.338,5.923,1.32,.041,.131,'C6D6DD')
    for i in range(-3,4):box(x+i*.181,y,5.97,.018,.627,.016,'ADBEC9')
    rod((x,y,6.594),(x,y-.244,6.594),.067,'B8C5BF',8)
    for k in range(3):
        a=k*pi*2/3+.417
        p=(x+.697*sin(a),y-.219,6.591+.697*cos(a))
        q=(x+.187*sin(a+.309),y-.219,6.591+.187*cos(a+.309))
        rod((x,y-.219,6.594),p,.032,'DFE5E1',7)
        face([(x,y-.22,6.591),p,q],'ECF1EB')

def gym_board(x,y,ang=0):
    def part(a,b,z,w,d,h,col):box(x+a*cos(ang)-b*sin(ang),y+a*sin(ang)+b*cos(ang),z,w,d,h,col,ang)
    for s in (-1,1):
        part(1.536*s,0,1.437,.311,.37,2.511,'4888A7')
        part(1.536*s,-.191,1.476,.182,.021,2.14,'679FC1')
        part(1.536*s,0,.173,.468,.55,.344,'657E88')
    part(0,0,1.708,3.218,.198,1.668,'3B5466')
    part(0,-.112,1.701,2.88,.048,1.391,'CEE4E0')
    part(0,-.152,2.247,2.83,.022,.265,'588A9C')
    for i in range(6):
        part((i-2.5)*.44,-.149,1.891,.382,.014,.319,'6D929B' if i%2 else '517186')
        for j in range(4):part((i-2.5)*.44,-.151,1.58-j*.114,.356-.061*(i==j),.016,.033,'809790')
    part(0,-.05,2.669,3.974,.852,.129,'3C7291')
    for j in range(-3,4):part(j*.55,-.05,2.757,.062,.822,.053,'417D93')

def gym_sculpture():
    x,y=4.213,127.85
    group('体育馆前 ｜ 环形基座与浅绿色树形景观')
    for q,h,w,c in [(.022,.164,1.942,'666C6C'),(.164,.46,1.866,'767D7D'),(.46,.513,1.907,'B6B7B5'),(.513,.526,1.76,'8C9482')]:
        rod((x,y,q),(x,y,h),w,c,52)
    # A tiled upright with a circular window built as a ring, open front to back.
    stone='8A7F69'
    def block(a,z,w,h,key):box(x+a,y,z,w,.754,h,key)
    block(0,1.518,1.461,1.99,stone)
    block(0,3.67,1.461,.396,stone)
    for k in (-1,1):block(k*.608,2.992,.245,.96,stone)
    def polar(i,r):
        a=i*pi/24
        return (x+r*cos(a),2.993+r*sin(a))
    for j in range(48):
        def corner(i):return polar(i,.487/max(abs(sin(i*pi/24)),abs(cos(i*pi/24))))
        P=[polar(j,.341),polar(j+1,.341),corner(j+1),corner(j)]
        for k in (-1,1):
            face([(u,y+.376*k,h) for u,h in P][::k],stone)
        face([(u,y+.381*k,h) for k,t in ((1,j),(1,j+1),(-1,j+1),(-1,j)) for u,h in [polar(t,.341)]],'3B403C')
    for j in range(41):
        h=.576+j*.081
        if abs(h-2.993)<.359:continue
        box(x,y,h,1.477,.769,.016,'AB9E86')
    for k in (-1,1):
        for j in range(3):
            X=x+k*(.978+.565*j);Y=y+.072*j
            z=1.463+j*.492;h=5.022-j*.702
            line(x+.606*k,y+.125,X,Y,.088,.109,z,'599A83')
            box(X,Y,.5*(z+h),.104,.112,h-z,'6DB098')
            for i in range(2):
                b=h-.902-i*.883;u=X+k*(.336+.079*i)
                line(X,Y,u,Y,.089,.092,b,'619F8A')
                box(u,Y,b+.317,.083,.091,.714,'7CBC9E')
    # The slim brown orientation sign sits just in front of the plinth.
    X=x-1.422;Y=y-1.274
    box(X,Y,1.452,.521,.183,2.771,'67484A')
    box(X,Y,.521,.547,.197,.992,'6F94AC')
    for j in range(3):textmesh('体育馆'[j],X,Y-.112,2.346-j*.392,.304,.306,'F0EEDE','STZHONGS.TTF',.012)
    for j in range(24):
        def loc(i):return (X+.174*cos(i*pi/12),Y-.106,2.67+.174*sin(i*pi/12))
        rod(loc(j),loc(j+1),.015,'E4E8D9',5)
    flush()

def sports_forecourt():
    group('体育馆前 ｜ 弧形道路与树池')
    for i in range(160):
        x0=-43+i*.515;x1=x0+.515
        def corner(x,v):return (x,gym_edge(x)+v)
        level_poly([corner(x0,-.52),corner(x1,-.52),corner(x1,7.65),corner(x0,7.65)],.014,'gym_paving')
    # Foreground belt and the smaller beds at each side of the stepped entry.
    for a,b in ((-39.1,-10.316),(4.062,35.74)):
        gym_plot(a,b,lambda x:103.632,gym_edge,3.066)
    # A clear apron at the back door merges into the existing curved road.
    level_poly([(-10.54,103.286),(4.101,103.286),(4.101,119.17),(-10.54,119.17)],.012,'side_lane')
    for y in (105.02,108.274,111.53,114.782):
        box(-3.17,y,.012,14.062,.023,.005,'97958F')
    for a,b in ((-32.57,-13.61),(1.826,22.99)):
        gym_plot(a,b,gym_upper,lambda x:132.856,1.836)
    sport_light(-12.98,127.255,-1);sport_light(16.54,126.384,1)
    for x in (-29.977,-6.302,7.94,28.44):
        y=gym_edge(x)-1.32
        if -12.64<x<2.:continue
        rod((x,y,0),(x,y,5.796),.078,'BACBC7',8)
        rod((x,y,0),(x,y,1.912),.091,'3B6190',8)
        box(x,y+.309,5.763,.202,.759,.105,'B4BBC0')
    gym_board(9.73,127.67,.152);gym_board(-18.,126.425,.133)
    blob(-9.97,127.724,.473,1.291,.926,.859,'granite',11,7,.185)
    box(-9.97,127.724,.106,2.374,1.741,.151,'848682')
    # Small details on the footpath edges are kept below a centimetre.
    for x in (6.41,21.544,-20.14,-30.61):
        y=gym_edge(x)-.04
        for i in range(9):box(x+(i-4)*.068,y,.144,.044,.197,.003,'545758')
    gym_sculpture()
    group('体育馆 ｜ 五环、挑檐格栅与露台栏杆')
    # The balcony has a metal guard above the slab and a gridded soffit.
    for j in range(4):box(-5,130.25+j*1.268,6.670,24.61,.122,.377,'D6D3C8')
    for j in range(4):box(-5,129.89+j*1.401,15.557,55.81,.187,.637,'DCDAD1')
    for i in range(16):
        x=-17.491+i*1.663
        box(x,129.964,8.219,.049,.054,1.104,'495053')
    for z in (7.83,8.067,8.368,8.75):box(-5.02,129.964,z,25.12,.065,.052,'4E5353')
    for k in (-1,1):
        for h in (7.83,8.067,8.368,8.75):box(-5+k*12.48,132.247,h,.054,4.62,.051,'4E5353')
    for k in range(5):
        X=-5+(k-2)*1.568
        Y=130.002+(k%2)*.075
        Z=10.766-.861*(k%2)
        for j in range(44):
            def polar(i):
                a=2*pi*i/44
                return (X+1.331*cos(a),Y,Z+1.331*sin(a))
            rod(polar(j),polar(j+1),.042,'2F393D',6)
        if k%2==0:rod((X,Y,8.197),(X,Y,9.452),.045,'6E787D',6)
    flush()
    # A light scatter of yellow leaves beneath the ginkgo trees only.
    group('园艺 ｜ 花木 · 体育馆前银杏落叶')
    R=random.Random(91336)
    for i in range(3786):
        x=R.uniform(1.27,26.31) if i%5 else R.uniform(-33.06,-15.82)
        k=R.uniform(-1.97,2.52) if i%5 else R.uniform(.155,6.67)
        if x<4.12 and k<0:continue
        if abs(k)<.126 or x<5.11 and x>0 and k<0:continue
        y=gym_edge(x)+k;z=.108 if k<0 else .018
        a=R.uniform(0,2*pi);d=R.uniform(.022,.063)
        u=d*cos(a);v=d*sin(a)
        face([(x-u,y-v,z),(x+u*.34+v*.82,y+v*.34-u*.82,z+.001),(x+u,y+v,z+.008),(x+u*.34-v*.81,y+v*.34+u*.81,z+.002)],
             R.choice(('C8A95D','D4B760','BB9A52','E0C479','B99E5B')))
    flush()
def plant_sports():
    section('07E  体育馆前 ｜ 银杏、常绿树和修剪树篱')
    old=rng.getstate()
    rng.seed(607601)
    group('乔木样本 · 银杏')
    rod((0,0,0),(.052,.16,5.52),.173,'615142',10)
    rod((.043,.14,4.94),(-.161,.124,9.12),.107,'6C5744',9)
    gold=('76602D','94732F','B18D31','C99E38','CFB050','E6C568')
    for k in range(24):
        a=k*2.39996
        r=(.843+rng.uniform(.1,.3))*sqrt(1-k/24)*2.274
        h=4.516+k*.204
        tip=(r*cos(a),r*sin(a),h)
        core=(.48*tip[0],.48*tip[1],h-.78)
        rod((.044,.116,h-1.586),core,.065,'615142',7)
        rod(core,tip,.044,'6C5744',6)
        for j in (-1,1):
            end=(tip[0]+.605*sin(a)*j,tip[1]-.605*cos(a)*j,h+.646)
            rod(tip,end,.019,'6C5744',5)
            sprig(*end,.695,.658,.898,gold,6,0 if k<15 else 1,24)
        sprig(*tip,1.189,1.054,1.012,gold,7,-1,11)
    crown=flush();ginkgo=crown.data;bpy.data.objects.remove(crown,do_unlink=True)
    for x in (-34.44,-28.45,-22.51,-16.65,-12.636,-2.68,1.43,5.92,10.91,16.55,22.86,28.19,32.739):
        if x in (-2.68,1.43):
            # Preserve the rotations and scales of trees beside the film camera.
            rng.random();rng.random()
            continue
        y=gym_edge(x)-(2.616 if x in (-12.636,-2.68,5.02,-16.65) else 1.557)
        o=add('银杏行道树',ginkgo);o.location=(x,y,.097);o.rotation_euler.z=rng.uniform(0,2*pi)
        v=rng.uniform(.923,1.116);o.scale=(v,v,v)
    for lo,hi in [(-36.,-12.634),(5.81,32.73)]:
        for j in range(6):
            x=lo+(hi-lo)*j/5
            tree(x,105.781+.631*(j%2),rng.uniform(.74,1.021),j%2,.113)
            for s in (-1,1):
                plant_hedge(x+.51*s,108.879+rng.uniform(-.64,.833),.807,2,.9,.73,.855)
        for j in range(5):
            x=lo+(hi-lo)*j/4
            tree(x,111.007+rng.uniform(-.679,1.09),rng.uniform(.635,.93),4 if j%2 else 0,.114)
    for x in (-29.376,-23.859,-18.92,-15.22,6.281,11.97,17.874,20.694):
        tree(x,128.37 if abs(x)<17 else 127.91,rng.uniform(.627,.771),4,.103)
    for x0,x1 in [(-31.912,-14.535),(6.446,22.104)]:
        for x in np.linspace(x0,x1,max(2,round(x1-x0)+1)):
            plant_hedge(x,gym_upper(x)+.844,.554,2,.681,.457,.594)
    for x0,x1 in [(-31.,-21.777),(-15.901,-14.827),(13.,20.76)]:
        for x in np.linspace(x0,x1,max(2,round((x1-x0)*.74))):
            plant_hedge(x,gym_upper(x)+2.006,.821,3,.932,.746,.815)
    rng.setstate(old)

