"""按航拍观察绘制架空连廊。平面轴线沿用上版影像估算。"""
GALLERY_DECK=.785

def gallery(title,p,q,ends,crossing,width=4.48,writing=False):
    x,y=p
    L=hypot(q[0]-x,q[1]-y)
    a=atan2(q[1]-y,q[0]-x)
    u,v=cos(a),sin(a)
    r=width*.5
    def point(t,d,z):return (x+u*t-v*d,y+v*t+u*d,z)
    def part(t,d,z,w,D,h,key):box(*point(t,d,z),w,D,h,key,a)
    def beam(d,z,D,h,key):part(L/2,d,z,L,D,h,key)
    group(title+' · 梁架和扶手')
    rail='2D373F'; sill='E7E6DC'
    # Leave the school road on grade. Each half of the gallery has its
    # own flight up to the wall, so the route across the road stays open.
    low,high=crossing
    run=5*.354
    deck=GALLERY_DECK
    def span(lo,hi,d,z,D,h,mat):
        part((lo+hi)/2,d,z,hi-lo,D,h,mat)
    def flight(edge,direction):
        head=edge+direction*run
        start,end=(0,head) if direction<0 else (head,L)
        assert end-start>2.4
        span(start,end,0,(deck-.058)/2,width-.1,deck-.058,'646967')
        span(start,end,0,deck-.029,width-.08,.058,'gallery_stone')
        # Narrow perimeter courses and flush stone joints on the landing.
        count=max(2,round((end-start)/.818))
        for j in range(1,count):
            part(start+(end-start)*j/count,0,deck+.002,.008,width-.56,.004,'797B77')
        for j in range(-2,3):
            span(start,end,j*.774,deck+.002,.008,.004,'797B77')
        # The low side walls continue horizontally past the steps, right
        # into the first two tiled pillars. The handrail does not rake.
        a,b=(start,edge) if direction<0 else (edge,end)
        for side in (-1,1):
            d=side*(r-.192)
            span(a,b,d,(deck+.675)/2,.311,deck+.675,'F1EFE6')
            span(a,b,d,deck+.684,.339,.068,'EAE7DF')
            span(start,end,d,deck+.039,.331,.078,'6B6B61')
            span(start,end,side*(r-.462),deck+.002,.074,.004,'726F68')
            for dz in (.812,.956,1.103):
                span(a,b,d,deck+dz,.05,.047 if dz<1 else .067,rail)
            bars=math.ceil((b-a)/1.64)
            for j in range(bars+1):
                t=a+.109+(b-a-.218)*j/bars
                part(t,d,deck+.913,.053,.053,.45,rail)
                part(t,d,deck+.727,.092,.092,.038,'495359')
        for j in range(5):
            top=deck-.15*(4-j)
            t=edge+direction*(j+.5)*.354
            # Different materials for the riser, returned nose and two
            # narrow anti-slip insets. The treads are real walkable solids.
            part(t,0,(top-.049)/2,.354,width-.55,top-.049,'636660')
            part(t-direction*.011,0,top-.026,.376,width-.53,.052,'gallery_stone')
            for ds in (.119,.153):
                part(t-direction*ds,0,top+.002,.009,width-.68,.004,'575C59')
    supports=[ends[0],low-.19,high+.19,ends[1]]
    assert supports==sorted(supports)
    flight(low,-1)
    flight(high,1)
    # The jambs at the foot of the stair carry framed boards and a red panel.
    # Use colour fields in place of copied posters or personal information.
    for entry,sgn in ((supports[1],1),(supports[2],-1)):
        for side in (-1,1):
            d=side*(r-.23)
            def plaque(offset,z,w,h,mat,shift=0,depth=.012):
                part(entry+sgn*offset,d+shift,deck+z,depth,w,h,mat)
            plaque(.319,1.433,.438,.67,'9B9FA0',depth=.036)
            plaque(.342,1.433,.39,.63,'EEEDE2')
            plaque(.352,1.685,.386,.119,'315C83')
            plaque(.352,1.244,.365,.203,'6D9EB0')
            for j in range(4):
                plaque(.352,1.566-j*.052,.252 if j==3 else .32,.015,'677279',-.019)
            plaque(.317,.587,.392,.626,'7B3641',depth=.024)
            plaque(.332,.758,.275,.156,'D5AC9E')
            for j in range(4):
                plaque(.332,.588-j*.05,.279 if j<3 else .18,.016,'DAB5AC')
        # Small luminous guide under the beam over the stair.
        d=-sgn*(r-.745)
        part(entry+sgn*.289,d,3.419,.076,.387,.159,'23483C')
        part(entry+sgn*.334,d,3.419,.018,.212,.023,'exit_mark')
        for k in (-1,1):
            rod(point(entry+sgn*.342,d-.105*sgn,3.419),
                point(entry+sgn*.342,d-.05*sgn,3.419+k*.041),.014,'exit_mark',6)
        t=entry+sgn*.847
        part(t,0,3.734,.42,.673,.107,'D9DAD4')
        part(t,0,3.671,.387,.631,.035,'lamp_cool')
        luminaire('风雨廊 · 梯前照明',*point(t,0,3.587),7.68,1.325,(.924,1.,.902),-1)
    for z in (4.27,8.39):
        beam(0,z-.076,width-.20,.152,'C7C8C6')
        beam(0,z-.31,width-.27,.34,sill)
        for side in [-1,1]:
            d=(r-.145)*side
            beam(d,z-.455,.295,1.08,'bond')
            beam(d,z-.972,.318,.049,'36404D')
            beam(d,z+.096,.343,.093,sill)
            for dz in (.38,.64,.93,1.06):
                beam(d,z+dz,.056,.065 if dz==1.06 else .045,rail)
            count=math.ceil(L/1.47)
            for i in range(count+1):
                t=.056+(L-.112)*i/count
                part(t,d,z+.609,.065,.066,.97,rail)
                part(t,d,z+.176,.128,.12,.099,'505B64')
        for i in range(1,int(L/1.6)):
            part(i*1.6,0,z+.002,.016,width-.46,.004,'9B9D99')
    # Keep each fixture below its own slab, midway between the cross beams.
    for left,right in zip([0]+supports,supports+[L]):
        t=(left+right)/2
        for z in (3.789,7.909):
            part(t,0,z-.041,.383,1.278,.082,'80848A')
            part(t,0,z-.091,.328,1.187,.025,'lamp_cool')
            luminaire('风雨廊 · 双管顶灯',*point(t,0,z-.143),7.34,1.48,(1.,.938,.808),-1)
    for t in supports:
        for side in [-1,1]:
            d=(r-.23)*side
            part(t,d,5.50,.586,.46,4.48,'bond' if side<0 else 'E8E5DC')
            part(t,d,1.63,.592,.466,3.26,'F1EFE6')
            part(t,d+side*.242,1.66,.599,.032,3.23,'bond')
            part(t,d,.104,.611,.485,.208,'7E817F')
        for z in [4.27,8.39]:
            part(t,0,z-.672,.566,width-.55,.39,sill)
    # Shallow cylindrical canopy, twin shoes and regularly spaced hoops.
    top=10.585
    span=r+.055
    rise=.84
    radius=(span*span+rise*rise)/(2*rise)
    theta=math.asin(span/radius)
    def arc(t,angle,h=0):return point(t,radius*sin(angle),top+rise-radius*(1-cos(angle))+h)
    bays=max(2,round(L/2.17))
    for s in [-1,1]:
        beam((r-.04)*s,top,.124,.142,'9DA9AE')
        beam((r-.043)*s,top-.077,.147,.043,'48545E')
        beam((r+.088)*s,top+.027,.088,.092,'CBD4D3')
    for i in range(bays+1):
        t=.03+(L-.06)*i/bays
        for s in [-1,1]:
            d=s*(r-.31)
            part(t,d,9.51,.074,.08,2.24,'828E96')
            part(t,d,8.59,.112,.121,.369,'68767B')
            rod(point(t,d,10.18),point(t,d*.77,10.97),.032,'97A1A1',6)
        for j in range(14):
            rod(arc(t,theta*(j/7-1)),arc(t,theta*((j+1)/7-1)),.046,'EDF0EB',6)
    for j in [-2,-1,0,1,2]:
        rod(arc(.01,j*theta/3),arc(L-.01,j*theta/3),.036,'D4DCDC',6)
    if writing:
        # Red relief letters sit just outside the fascia.
        for off,words in [(0,'怀天下抱负'),(8.13,'做未来主人')]:
            for j,ch in enumerate(words):
                textmesh(ch,*point(4.6+1.498*j+off,-r-.069,7.936),.913,.786,'BC2132','STZHONGS.TTF',.048)
        t=L*.823
        for k,(rad,col) in enumerate([(.475,'B6C5CC'),(.449,'FBFAED'),(.353,'48A6C1'),(.278,'277299')]):
            rod(point(t,-r-.01-.019*k,7.94),point(t,-r-.031-.019*k,7.94),rad,col,48)
        def symbol(x,z,depth=0.):return point(t+x,-r-.098-depth,7.94+z)
        for m in (-1,1):
            for j in range(12):
                def glyph(k):
                    h=k/12
                    return symbol(m*.228*h,-.027+.159*h**.67-.068*sin(h*pi),.009)
                rod(glyph(j),glyph(j+1),.018,'F4F6E8',6)
                def globe(k):
                    a=pi*k/24
                    return symbol(.25*m*cos(a),-.25*sin(a))
                rod(globe(j),globe(j+1),.009,'B1DEEA',5)
            rod(symbol(.127*m,-.048),symbol(.063*m,-.232),.008,'B1DEEA',5)
        for h,w in [(-.107,.207),(-.174,.167)]:
            rod(symbol(-w,h),symbol(w,h),.008,'B1DEEA',5)
        rod(symbol(0,-.032),symbol(0,-.243),.008,'B1DEEA',5)
        rod(symbol(-.047,.088),symbol(.064,.038),.024,'FAFAEA',6)
        rod(symbol(.064,.038),symbol(.098,.123),.022,'FAFAEA',6)
    if title.startswith('东连廊'):
        for s in (-1,1):
            part(L+.081,s*(r-.04),top,.213,.128,.143,'979E9C')
        for j in range(14):
            rod(arc(L+.10,theta*(j/7-1)),arc(L+.10,theta*((j+1)/7-1)),.074,'A7AFAD',6)
    group('弧棚透光板 · '+title)
    for j in range(28):
        A=theta*(j/14-1);B=theta*((j+1)/14-1)
        face([arc(0,A),arc(L,A),arc(L,B),arc(0,B)],'vault')
    flush()

def east_walkway():
    cx,cy=68.65,93.35
    half=2.81
    trim='F3F2EC';stem='444C60'; metal='364251'
    gallery('东连廊 · 01 主楼东口至方亭',(40.43,cy),(cx-half,cy),(1.035,21.41),(4.85,15.05),writing=True)
    gallery('东连廊 · 02 方亭至教学楼',(cx,64.00),(cx,cy-half),(2.33,22.3),(8.41,15.32))
    group('东连廊 · 03 转角方亭和通透窗带')
    box(cx,cy,GALLERY_DECK/2,2*half,2*half,GALLERY_DECK,'gallery_stone')
    for i in range(-3,4):
        box(cx,cy+i*.774,GALLERY_DECK+.002,2*half,.008,.004,'797B77')
        box(cx+i*.774,cy,GALLERY_DECK+.002,.008,2*half,.004,'797B77')
    for z in (4.27,8.39):
        box(cx,cy,z-.075,5.63,5.63,.15,'C7C8C6')
        box(cx,cy,z-.544,5.62,5.62,.802,'bond')
        box(cx,cy,z-.136,5.689,5.689,.114,trim)
    for sx in [-1,1]:
        for sy in [-1,1]:
            px,py=cx+sx*2.455,cy+sy*2.455
            box(px,py,6.764,.718,.718,13.52,'bond')
            box(px,py,.334,.775,.775,.668,'3C4250')
    for dx,dy in ((1,0),(0,1),(-1,0),(0,-1)):
        def edgebox(t,z,L,dz,col,d=.095,off=2.61):
            box(cx+dx*off-dy*t,cy+dy*off+dx*t,z,L,d,dz,col,atan2(dx,-dy))
        if dx+dy>0:
            edgebox(0,GALLERY_DECK+.34,4.26,.68,'F1EFE6',.29)
            edgebox(0,GALLERY_DECK+.69,4.29,.057,trim,.34)
            for h in (.812,.956,1.103):edgebox(0,GALLERY_DECK+h,4.26,.052,metal,.058)
            for j in (-1,0,1):edgebox(j*1.42,GALLERY_DECK+.919,.058,.421,metal,.058)
            for z in (4.27,8.39):
                edgebox(0,z+.101,4.28,.085,trim,.31)
                for j in range(5):edgebox((j-2)*.854,z+.583,.065,.976,metal,.069)
                for h in (.38,.64,.93,1.06):edgebox(0,z+h,4.25,.055,metal,.058)
        edgebox(0,11.456,4.25,.365,'bond',.396)
        edgebox(0,11.67,4.28,.09,trim,.47)
        for j in ((-1,1) if dx+dy>0 else (-1.5,1.5)):
            edgebox(j*1.044,12.519,.071,1.681,metal,.072)
        edgebox(0,13.401,4.34,.132,metal,.212)
    # The square well stays open through all four eaves.
    group('东连廊 · 04 三道外挑方环')
    def ring(width,z,t,h,c):
        for k in [-1,1]:
            box(cx,cy+k*(width-t)/2,z,width,t,h,c)
            box(cx+k*(width-t)/2,cy,z,t,width-2*t,h,c)
    ring(5.69,13.796,.668,.749,trim)
    ring(5.866,14.184,.558,.142,'BAC2C5')
    for i in range(3):
        w=6.44+i*.824;z=14.469+i*.428
        ring(w,z,.302,.194,trim)
        ring(w+.119,z+.13,.427,.082,'E6E6E3')
        for s in [-1,1]:
            for d in [-1,1]:
                x=cx+s*2.412;y=cy+d*2.412
                box(x,y,z-.135,.34,.34,.417,'D3D4CF')
                for j in (-1,1):
                    rod((x,y,z-.116),(cx+s*(w/2-.15),cy+d*(2.41 if j<0 else w/2-.15),z),.096,'DCDCD7',6)
    group('东连廊 · 05 两端出入口')
    def portal(x,y,theta,w,h,ground):
        def put(u,f,z,L,D,H,c):
            box(x+u*cos(theta)+f*sin(theta),y+u*sin(theta)-f*cos(theta),ground+z,L,D,H,c,theta)
        put(0,.075,h/2,w+.44,.182,h+.32,stem)
        put(0,.194,h/2,w,.088,h,'glass2')
        for k in range(-2,3):put(k*w*.245,.264,h/2,.071,.091,h,al)
        put(0,.295,h-.545,w,.083,.076,al)
        for k in [-1,1]:
            put(k*(w/2+.145),.185,h/2,.221,.35,h+.30,stem)
            put(k*.135,.345,1.17,.047,.051,.62,ivory)
        put(0,.22,h+.105,w+.62,.55,.213,trim)
        put(0,.248,.013,w+.05,.47,.053,'B2B5B3')
    for z in (GALLERY_DECK+.001,4.271,8.391):
        portal(40.43,cy,pi/2,3.56,2.595,z)
        portal(cx,64.03,pi,3.62,2.595,z)
    group('西侧与教学楼间连廊 · 入口')
    for z in (GALLERY_DECK+.001,4.271,8.391):
        portal(-40.43,cy,-pi/2,3.56,2.595,z)
        portal(-64.51,cy,pi/2,3.56,2.595,z)
    flush()
east_walkway()
gallery('主楼西翼 · 双层风雨连廊',(-64.51,93.35),(-40.43,93.35),(2.775,23.04),(9.03,19.23))
for row in school_links:
    build_teaching_bridge(row)

