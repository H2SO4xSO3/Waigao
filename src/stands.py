"""田径场西看台和篮球场东侧。以东院宿舍门廊、围网和跑道为定位参照。"""
def stand_mural(x,y0,width):
    # A two-colour cut-paper frieze. All contours lie on the apron,
    # well behind the stainless edging and clear of the running lanes.
    def polygon(points,ink):
        area=sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(points,points[1:]+points[:1]))
        face([(x,y0+u,z) for u,z in (points if area>0 else reversed(points))],ink)

    def disk(u,z,r,ink):
        polygon([(u+r*cos(i*pi/6),z+r*1.11*sin(i*pi/6)) for i in range(12)],ink)

    def stroke(a,b,w,v,ink):
        dy=b[0]-a[0];dz=b[1]-a[1]
        length=hypot(dy,dz)
        def flank(p,t):return (p[0]-t*dz/length,p[1]+t*dy/length)
        polygon([flank(a,w),flank(b,v),flank(b,-v),flank(a,-w)],ink)

    ink='E58A81'
    for k in range(49):
        u=(k-24)*(width-1.13)/48
        height=.798+.113*sin(k*3.347)+.076*cos(k*1.206)
        lean=.055*sin(k*2.137)
        z=height-.145
        polygon([(u-.098,.252),(u+.097,.252),(u+.102+lean,z),(u+lean,z+.052),(u-.102+lean,z)],ink)
        disk(u+lean,height-.025,.083,ink)
        for s in (-1,1):
            a=(u+lean+s*.066,z-.024)
            b=(a[0]+s*(.096+.043*sin(5*k)),z+.067+.08*cos(k*1.449+s))
            c=(b[0]+.112*cos(k*1.22+s),b[1]+.164+.068*sin(2.35*k+s))
            stroke(a,b,.048,.034,ink)
            stroke(b,c,.034,.022,ink)
            disk(*b,.033,ink);disk(*c,.036,ink)
        if k in (3,14,21,31,43):
            s=1 if k in (14,31) else -1
            p=u-.283*s;top=1.428-.067*sin(k*.753)
            stroke((u,z-.125),(p,top),.018,.015,ink)
            # A folded pennant above the spectators.
            polygon([(p,top),(p+s*.358,top-.043),(p+s*.411,top-.365),(p+s*.121,top-.305)],ink)
            polygon([(p+s*.358,top-.043),(p+s*.677,top-.014),(p+s*.699,top-.328),(p+s*.411,top-.365)],ink)


def west_stand():
    # The rostrum is a little north of the dormitory gate (y=248.15).
    # Build both halves from the same offsets, measured outwards from the LED.
    y0=260.4
    level=1.584
    edge=7.95
    end=edge+15.66
    chrome='B5C0BF'
    group('田径场 ｜ 西看台 · 主席台与双侧登台梯')
    box(40.52,y0,.04,9.6,2*(end+1.73),.08,'gym_paving')
    box(40.51,y0,level/2-.042,8.86,edge*2,level-.084,'B75B50')
    box(40.535,y0,level-.046,8.91,edge*2,.092,'rostrum')
    # Pink-red apron, with a lighter sweeping band below the thin metal coping.
    box(44.972,y0,.839,.074,edge*2,1.411,'BC485F')
    box(45.016,y0,.182,.08,edge*2,.089,'D5C4B9')
    box(45.012,y0,level-.04,.079,edge*2,.08,'E29890')
    for j in range(40):
        def band(k,z):return (45.011,y0-edge+2*edge*k/40,z)
        def wave(k):return .52+.206*cos(k*pi/13)+.111*cos(k*pi/7)
        face([band(j,.226),band(j+1,.226),band(j+1,wave(j+1)),band(j,wave(j))],'DB7A79')
        face([band(j,wave(j)+.042),band(j+1,wave(j+1)+.042),
              band(j+1,wave(j+1)+.064),band(j,wave(j)+.064)],'E8A198')
    stand_mural(45.027,y0,2*edge)
    box(36.202,y0,2.565,.466,2*edge,5.13,'BB6756')
    box(36.213,y0,5.155,.579,edge*2+.086,.091,'807D77')
    for z in (1.679,4.006):box(36.457,y0,z,.066,edge*2,.072,'A7574B')
    box(36.493,y0,4.607,.204,14.82,1.075,'A3A6A1')
    box(36.619,y0,4.607,.076,14.724,.996,'led_panel')
    # Retain the historic athletics motto as the current LED message. The
    # recent stand has a single screen and an unlettered terracotta wall.
    textmesh('2000米都拿不下  将来怎能闯天下',36.676+TRACK_DX,y0,4.589,
             13.29,.56,'led_type','simhei.ttf',depth=.01,angle=pi/2)
    for i in (-1,0,1):
        luminaire('西看台 · 显示屏反光',36.97+TRACK_DX,y0+i*4.6,4.57,4.8,.348,(1.,.108,.062),-1)
    # Side stairs rise parallel to the track. Leave the front landing open to
    # the stage and the coloured tiers, with no rail across the walking line.
    for s in (-1,1):
        def Y(u):return y0+s*u
        box(36.265,Y(edge-.115),2.588,.566,.238,5.186,'AC594B')
        for i in range(9):
            z=level-(8-i)*(level-.062)/9
            x=44.238
            yy=Y(edge+(8.5-i)*.316)
            box(x,yy,z/2,1.738,.316,z,'rostrum')
            box(x,yy+s*.135,z-.021,1.738,.046,.042,'D99485')
        for x in (43.432,45.025):
            rod((x,Y(edge+2.804),1.195),(x,Y(edge),level+.971),.042,chrome)
            for k in range(8):
                u=2.804*k/7
                z=level-u*.485
                rod((x,Y(edge+u),z-.13),(x,Y(edge+u),z+.971),.024,chrome,6)
        # Keep the lip of the landing clear between the two rails.
        box(43.325,Y(edge+1.431),.792,.171,2.864,1.584,'B65A4D')
        box(44.999,Y(edge-.089),.805,.146,.185,1.559,'CB6A60')

    podium=flush()
    group('田径场 ｜ 西看台 · 对称分色台阶与不锈钢栏杆')
    for s in (-1,1):
        def Y(u):return y0+s*u
        mid=(edge+end)/2
        span=end-edge
        box(39.618,Y(mid+.815),level/2-.041,7.512,span+1.63,level-.082,'AE6459')
        box(39.618,Y(mid+.815),level-.041,7.512,span+1.63,.082,'rostrum')
        box(43.39,Y(mid+2.247),.846,.05,span-1.252,1.374,'BF565B')
        box(43.421,Y(mid+2.247),.177,.086,span-1.252,.091,'D8C7BB')
        # Continuous concrete bleachers, no gaps between colour blocks.
        for j in range(7):
            x=42.126-(j+.5)*.756
            top=level+(j+1)*.334
            for b,col in enumerate(('stand_green','stand_blue','stand_red')):
                yc=Y(edge+span*(b+.5)/3)
                box(x,yc,(level+top)/2,.756,span/3,top-level,col)
                box(x+.379,yc,top-.021,.029,span/3,.042,('69A77C','519ABC','CA6963')[b])
            for i in (0,1):
                hi=top-(1-i)*.167
                xx=42.126-(2*j+i+.5)*.378
                box(xx,Y(end+.82),(level+hi)/2,.378,1.639,hi-level,'BC7065')
                box(xx+.165,Y(end+.82),hi-.017,.048,1.598,.034,'D7AE9D')
        box(36.343,Y(mid+.815),1.961,.982,span+1.63,3.922,'CDC9BD')
        box(36.082,Y(mid+.815),4.289,.351,span+1.63,.734,'DAD7CD')
        box(36.074,Y(mid+.815),4.726,.44,span+1.69,.161,'767D7F')
        # End stair balustrade and the divider beside the podium.
        for u in (edge+.035,end+1.564):
            for z in (.523,1.064):
                rod((36.25,Y(u),3.922+z),(36.867,Y(u),3.922+z),.029,chrome)
                rod((36.867,Y(u),3.922+z),(42.26,Y(u),level+z),.035,chrome)
            for j in range(29):
                x=36.861+j*.192
                hi=3.922+1.064-.434*(x-36.867)
                rod((x,Y(u),hi-1.18),(x,Y(u),hi),.026 if j%7==0 else .013,chrome,6)
        for z in (.16,.709,1.035):
            box(43.304,Y(mid),level+z,.056,span,.054,chrome)
        for j in range(85):
            u=edge+j*span/84
            box(43.304,Y(u),level+.52,.041,.047 if j%7==0 else .019,1.057,chrome)
        # Open lower end of the aisle, with a short flight to the track.
        for i in range(9):
            z=level-(8-i)*(level-.061)/9
            x=43.373+(8.5-i)*.316
            box(x,Y(end+.802),z/2,.316,1.593,z,'rostrum')
            box(x+.139,Y(end+.802),z-.017,.039,1.594,.034,'D5998E')
        for u in (end+.036,end+1.518):
            rod((43.36,Y(u),level+1.04),(46.187,Y(u),1.193),.039,chrome)
            for j in range(8):
                x=43.38+j*.397
                z=level-.503*j*.397
                rod((x,Y(u),z-.106),(x,Y(u),z+1.039),.024,chrome,6)
    tiers=flush()
    podium.location.x=tiers.location.x=TRACK_DX


def side_shelter():
    # A continuous four-metre lane between the east fence and the front posts.
    group('篮球场东侧 ｜ 场边通路与排水沟')
    box(147.486,151,.029,10.185,67.98,.058,'side_lane')
    for y in range(120,185,4):
        box(SHELTER_AXIS,y,.059,4.03,.021,.004,'92938D')
        box(142.603,y,.057,.223,3.986,.019,'505959')
        for k in range(24):
            box(142.603,y-1.91+k/6,.07,.221,.069,.014,'898F8A')
    x=149.243
    group('篮球场东侧 ｜ 蓝绿色拱棚与钢支架')
    start,n,dy=119.,12,3.18
    for i in range(n):
        y=start+(i+.5)*dy
        def p(s,t):
            a=pi*(t-.5)
            return x+s*2.466,y+sin(a)*dy/2,2.872+1.066*cos(a)
        for j in range(16):
            l,r=j/16,(j+1)/16
            face([p(-1,l),p(1,l),p(1,r),p(-1,r)],'368F92' if i%3 else '41979A')
            for s in (-1,1):rod(p(s,l),p(s,r),.047,'C2D7D2',6)
            if j%4==0:rod(p(1,l),p(-1,l),.038,'B8CECB',6)
        for s in (-1,1):
            X=x+2.251*s
            box(X,y,2.849,.098,dy,.129,'B6C9C4')
            for t in (-1,1):
                rod((X,y+t*1.579,2.254),(X,y+t*.946,2.864),.039,'A4B3B3')
        box(x,y,.092,4.997,dy,.068,'C1C3BC')
        for j in range(3):box(x+1.104+j*.161,y,.601,.14,2.894,.072,'8F7058')
        for s in (-1,1):box(x+1.263,y+s*1.164,.343,.421,.113,.449,'4D6061')
        if i%2:
            box(x,y,3.715,.88,.101,.074,'lamp_cool')
            luminaire('球场 · 棚灯',x,y,3.558,6.6,.914,(.857,.958,1.),-1)
    for i in range(n+1):
        y=start+dy*i
        box(x,y,2.888,4.98,.117,.132,'D3DCD8')
        for s in (-1,1):
            X=x+2.251*s
            box(X,y,.227,.276,.28,.367,'919A96')
            box(X,y,1.523,.112,.116,2.796,'BAC9C5')
            rod((X,y,2.201),(X-s*.734,y,2.841),.043,'B1C3BD',6)

    group('篮球场东侧 ｜ 公厕 · 双入口与通风花墙')
    cy=171.14
    # Dark flat roof, independent screened vestibules and a central high grille.
    box(x,cy,.132,5.191,23.68,.172,'B4B1A9')
    box(x+.61,cy,1.928,3.977,23.547,3.676,'646466')
    box(x,cy,3.791,5.257,23.736,.193,'94918B')
    box(x,cy,3.891,5.202,23.684,.062,'656769')
    for s in (-1,1):
        box(x+s*2.531,cy,4.077,.17,23.72,.434,'A9A7A0')
        box(x,cy+s*11.78,4.065,5.187,.15,.41,'A9A7A0')
        box(x,cy+s*11.62,1.953,5.142,.25,3.624,'6E7070')
        box(x,cy+s*5.61,2.047,5.112,.286,4.081,'595D5C')
        # The opening sits between a short privacy screen and the brick wall.
        box(x-1.382,cy+s*7.028,1.533,.064,2.306,2.671,'303A3D')
        box(x-1.423,cy+s*7.028,1.41,.046,1.976,2.353,'475458')
        box(x-1.454,cy+s*7.028,1.41,.023,.046,2.353,'A0A59F')
        box(x-2.436,cy+s*9.659,1.414,.244,3.761,2.432,'F1EFE6')
        box(x-2.427,cy+s*8.649,3.226,.268,5.842,1.039,'56595A')
        box(x-2.821,cy+s*8.651,2.741,1.052,5.827,.157,'C7C9C4')
        box(x-2.627,cy+s*8.668,2.596,.091,5.84,.137,'8D9696')
        box(x-2.593,cy+s*8.646,3.261,.111,.732,.724,'31577D' if s>0 else '9B4852')
        textmesh('男' if s>0 else '女',x-2.671,cy+s*8.646,3.257,.462,.473,
                 'F1EFE6','simhei.ttf',depth=.009,angle=-pi/2)
        box(x-2.396,cy+s*6.714,2.613,.344,.767,.072,'lamp_warm')
        luminaire('球场 · 入口灯',x-2.408,cy+s*6.713,2.51,5.38,1.043,aim=-1)
        box(x-2.756,cy+s*6.72,.102,.63,2.12,.1,'landing')
    box(x-2.032,cy,1.239,1.148,11.092,2.093,'courtyard_brick')
    box(x-2.045,cy,3.402,1.164,11.077,.617,'courtyard_brick')
    box(x-2.697,cy,2.297,.21,11.124,.083,'B2B5AF')
    box(x-1.378,cy,2.689,.08,11.134,.886,'glass2')
    for j in range(12):
        X=x-2.459
        yy=cy+(j-5.5)*.966
        box(X,yy,2.69,.299,.286,.844,'696969')
        for k in range(3):box(X+.109,yy+.483,2.471+k*.214,.15,.69,.082,'A3ACAA')
    flush()


west_stand()
side_shelter()
