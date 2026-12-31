"""外高运动区。单位 m，+Y 指向运动场北端。与主场景共用几何批处理器。"""


# The lane in front of the washroom points straight at the line dividing
# running lanes four and five. Translate the site, never rescale the oval.
SHELTER_AXIS=144.63
TRACK_RADIUS,TRACK_LANE=36.5,1.22
TRACK_X=SHELTER_AXIS-TRACK_RADIUS-4*TRACK_LANE
COURT_ENTRY=75.75+1.5*18.82
TRACK_GATES=(204.91,232.16,288.64)
TRACK_DX=TRACK_X-94.  # local origin used by the stand and its painted apron


def build_sports():
    from math import pi, sin, cos, hypot, acos

    white, china, steel = 'FAF9EC', 'F5F6F1', 'A3B3BB'
    teal, net, blue, shock = '1E4641', '235049', '087F82', 'E76129'
    x, y = TRACK_X, 273.
    # 内沿半径 36.5 m，离内沿 30 cm 处的 400 m 测量线。
    radius, lane = TRACK_RADIUS, TRACK_LANE
    straight = (400 - 2 * pi * (radius + .30)) / 2.
    h = straight / 2
    outside = radius + 8 * lane

    def segment(a, b, w, z, mat=white):
        u, v = b[0] - a[0], b[1] - a[1]
        s = .5 * w / hypot(u, v)
        i, j = -v * s, u * s
        face([(a[0]-i, a[1]-j, z), (b[0]-i, b[1]-j, z),
              (b[0]+i, b[1]+j, z), (a[0]+i, a[1]+j, z)], mat)

    def panel(cx, cy, dx, dy, z, mat):
        a, b = dx / 2, dy / 2
        face([(cx-a, cy-b, z), (cx+a, cy-b, z),
              (cx+a, cy+b, z), (cx-a, cy+b, z)], mat)

    def arc(cx, cy, r, z, w=.10, start=0., end=2*pi, n=72, mat=white):
        r1, r2 = max(0, r - w/2), r + w/2
        for i in range(n+1):
            a = start + (end-start)*i/n
            co, si = cos(a), sin(a)
            inner = cx + r1*co, cy + r1*si, z
            outer = cx + r2*co, cy + r2*si, z
            if i:
                face([v1, v2, outer, inner] if r1 else [v1, v2, outer], mat)
            v1, v2 = inner, outer

    def rim(cx, cy, r, w, z, mat):
        for sign in (-1, 1):
            panel(cx+sign*r, cy, w, straight, z, mat)
            angle = pi if sign == -1 else 0
            arc(cx, cy+sign*h, r, z, w, angle, angle+pi, 154, mat)

    def ring(cx, cy, r, z, mat, n=18, d=.012):
        last = (cx+r, cy, z)
        for i in range(1, n+1):
            a = i*2*pi/n
            point = (cx+r*cos(a), cy+r*sin(a), z)
            rod(last, point, d, mat, 5)
            last = point

    posts=set()
    def guard(ax, ay, bx, by, ht=3.45, foot=.087, gap=.106, opening=False):
        # Coated posts and a clipped diamond weave, shared by both grounds.
        dx,dy=bx-ax,by-ay
        length=hypot(dx,dy)
        count=1 if opening else max(1,round(length/3.43))
        leaf=ht<3
        for i in range(count+1):
            a,b=ax+dx*i/count,ay+dy*i/count
            key=round(a,3),round(b,3),ht
            if key in posts:continue
            posts.add(key)
            start=foot if leaf else .034
            radius=.039 if leaf else .054
            rod((a,b,start),(a,b,ht+.085),radius,teal,10)
            rod((a,b,ht+.078),(a,b,ht+.107),radius+.008,'24534F',10)
            if not leaf:
                rod((a,b,.032),(a,b,.227),.079,'26504A',10)
                box(a,b,.068,.191,.191,.067,'405955')
        for z in ((2.51,ht) if opening else (foot+.105,(ht+foot)/2,ht)):
            rod((ax,ay,z),(bx,by,z),.057 if opening and z<3 else .033,teal)
        if opening:
            foot=2.51
            for i in range(3):
                a,b=ax+dx*i/2,ay+dy*i/2
                rod((a,b,foot),(a,b,ht),.032,teal)
            for a,b in ((ax,ay),(bx,by)):
                for z in (.377,2.231):
                    rod((a,b,z),(a,b,z+.09),.064,'788F88',10)
        # The diagonal pitch is measured along the frame, not the sloping
        # wire. Clip both directions so the net ends exactly at the jamb.
        def wire(u,z):return ax+dx*u/length,ay+dy*u/length,z
        H=ht-foot
        for i in range(-int(H/gap),int(length/gap)+1):
            base=i*gap
            lo,hi=max(-base,0),min(H,length-base)
            if hi-lo<.012:continue
            for sign in (-1,1):
                z0,z1=(foot+lo,foot+hi) if sign>0 else (ht-lo,ht-hi)
                a,b=base+lo,base+hi
                face([wire(a,z0-.00265),wire(b,z1-.00265),wire(b,z1+.00265),wire(a,z0+.00265)],net)

    group('运动区｜田径场 · 八道塑胶跑道')
    box(x, y, .02, 95, 177.8, .04, 'side_lane')
    # The fence, oval and sprint run-outs have different outlines. The
    # remaining corners are paved, with the planting in district.py.
    # 缓冲带及两端半圆的运动区底色。
    rim(x, y, outside+.02, .63, .052, 'D0896E')
    panel(x, y, 2*radius, straight, .05, 'track_infield')
    for sign in (-1, 1):
        a = 0 if sign > 0 else pi
        arc(x, y+sign*h, radius/2, .052, radius, a, a+pi, 154, 'track_infield')
    # Both sprints run into the turns. The oval covers the tips of the
    # straight lane lines where they fan out across the running surface.
    for side in (-1,1):
        start,end=(211.8,338.5) if side<0 else (194.4,334.5)
        centre,run=.5*(start+end),end-start
        panel(x+side*(radius+4*lane),centre,8*lane+1.382,run+1.08,.053,'track_infield')
        for i in range(8):
            panel(x+side*(radius+(i+.5)*lane),centre,lane,run,.055,('track_oxide','track_russet')[i%2])
        for i in range(9):
            panel(x+side*(radius+i*lane),centre,.078,run,.058,white)
        for edge in (start,end):
            panel(x+side*(radius+4*lane),edge,8*lane,.073,.059,white)
        for mark in (y+h*side,y+(h-100)*side):
            panel(x+side*(radius+4*lane),mark,8*lane,.114,.092,white)
    for i in range(8):
        rim(x, y, radius+(i+.5)*lane, lane, .062, ('track_oxide','track_russet')[i%2])
    for i in range(9):
        rim(x, y, radius+i*lane, .078 if i else .14, .077, white)
    for k in range(8):
        r = radius + k*lane
        # 以西南端终点为基准，用实测线长度差计算各道 400 与 200 米起跑线。
        for frac, sign in ((1., -1), (.5, 1)):
            measured = r + (.20 if k else .30)
            advance = frac*2*pi*(measured-radius-.30)/measured
            a = advance+(pi if sign == -1 else 0)
            def mark(r0, r1, ang, col, width):
                def at(dist):
                    return x+dist*cos(ang), y+sign*h+dist*sin(ang)
                segment(at(r0), at(r1), width, .089, col)
            if k or sign > 0:
                mark(r, r+lane, a, white, .10)
            mark(r+.10, r+.37, a+.06, 'F7C344', .13)
            mark(r+.10, r+.37, a+.115, '86CAE0', .13)
        for m in (0, 10, 20, 30, 40, 50, 60, 70, 80):
            panel(x+r+.24, y-h+1+m, .46, .10, .091, 'EAC155')
            panel(x-r-.24, y-h+1+m, .46, .10, .091, 'EAC155')
        # 由短线绘制白色道次，字头面向跑动方向。
        segments = ('abcedf', 'bc', 'abged', 'abgcd', 'fgbc', 'afgcd',
                    'afgecd', 'abc', 'abcdefg')
        for part, (sx, sy, ax, ay) in zip('abcdefg',
            ((0,.59,.54,.10), (.245,.30,.10,.61), (.245,-.30,.10,.61),
             (0,-.59,.54,.10), (-.245,-.30,.10,.61), (-.245,.30,.10,.61),
             (0,0,.54,.10))):
            if part in segments[k+1]:
                for side in (-1,1):
                    panel(x+side*(r+lane*.5+sx),y+side*(h-1.8+sy),ax,ay,.095,white)

    # The apron continues the red coating to the bottom of the stand.
    # Recessed drain at the inner kerb of the home straight.
    panel(46.364+TRACK_DX,260.4,2.745,51.534,.051,'track_russet')
    drain_x=x-radius+.184
    box(drain_x,y,.069,.326,84.36,.018,'583C36')
    for i in range(337):
        grate_y=230.89+i*.25
        box(drain_x,grate_y,.079,.302,.132,.008,'84544A')
        for j in (-1,0,1):box(drain_x+.092*j,grate_y,.084,.018,.244,.007,'9B7366')

    group('运动区｜足球场 · 草皮与标线')
    panel(x, y, 69.5, 105.8, .096, '408346')
    # Twenty-one bands, with the centre stripe straddling the half-way line.
    for i in range(21):
        panel(x, y + (i-10)*5., 68, 5., .102,
              ('football_dark','football_light')[i%2])
    pen = .125
    for s in (-1,1):
        panel(x+s*34, y, pen, 105., .123, white)
        base = y+s*52.5
        panel(x, base, 68., pen, .122, white)
        for w, d in ((40.32,16.5), (18.32,5.5)):
            for t in (-1,1):
                panel(x+t*w/2, base-s*d/2, pen, d, .121, white)
            panel(x, base-s*d, w, pen, .122, white)
        a = acos(5.5/9.15)
        arc(x, base-s*11, 9.15, .126, pen, -s*pi/2-a, -s*pi/2+a, 48)
        arc(x, base-s*11, .095, .128, .19, n=16)
        for t in (-1,1):
            a = {(1,1):pi,(1,-1):1.5*pi,(-1,1):pi/2,(-1,-1):0}[s,t]
            arc(x+t*34, base, 1., .128, pen, a, a+pi/2, 12)
            rod((x+t*34,base,.1), (x+t*34,base,1.68), .022, white)
            face([(x+t*34,base,1.68), (x+t*34+.36,base+.12,1.54),
                  (x+t*34,base,1.40)], 'F2AE27')
    panel(x, y, 68, pen, .121, white)
    arc(x, y, 9.15, .125, pen, n=100)
    arc(x, y, .095, .129, .19, n=16)
    group('运动区｜西侧草边 · 中线旗杆')
    mast=x-35.74
    for low,high,r,finish in ((.078,.188,.167,'757D7C'),(.188,.47,.125,'9DA49F'),
                              (.47,4.79,.081,'B9BCB6'),(4.79,8.412,.069,'B9BCB6'),
                              (8.412,11.38,.055,'C7C8BD'),(11.38,11.46,.091,'A99866')):
        rod((mast,y,low),(mast,y,high),r,finish,12)
    for offset in (-.036,.036):
        rod((mast-.115,y+offset,1.08),(mast-.115,y+offset,11.33),.007,china,5)
    for z in (1.08,11.33):
        rod((mast,y,z),(mast-.13,y,z),.021,steel)
    group('运动区｜球门 · 拦球网')
    for s in (-1, 1):
        yy = y+s*52.5
        for t in (-1,1):
            xx = x+t*3.66
            rod((xx,yy,.105), (xx,yy,2.545), .060, white)
            rod((xx,yy,2.545), (xx,yy+s*.9,2.545), .04, china)
            rod((xx,yy+s*.9,2.545), (xx,yy+s*2.0,.105), .04, china)
            rod((xx,yy,.105), (xx,yy+s*2.0,.105), .04, china)
        rod((x-3.66, yy, 2.545),(x+3.66, yy, 2.545), .06, white)
        # 球网以拱后斜面、顶面和内侧网合围。
        for j in range(42):
            xx = x + 7.32*(j/41-.5)
            rod((xx,yy,2.545), (xx,yy+s*.9,2.545), .008, china, 4)
            rod((xx,yy+s*.9,2.545), (xx,yy+s*2.,.105), .008, china, 4)
        for j in range(15):
            z, end = .105 + 2.44*j/14, yy+s*(2.-1.1*j/14)
            rod((x-3.66,end,z),(x+3.66,end,z),.008,china,4)
            for t in (-1,1):
                rod((x+t*3.66,yy,z),(x+t*3.66,end,z),.009,china,4)

    # The two runways and the shared blue cover are south of the goal.
    group('运动区｜南弯 · 并排跳远道和蓝色沙坑盖')
    cy=y-57.37
    start,end=x-25.16,x+20.51
    panel((start+end)/2,cy,end-start,3.273,.073,'track_russet')
    for c in (-.738,.738):
        for edge in (-.61,.61):
            panel((start+end)/2,cy+c+edge,end-start,.056,.085,white)
        panel(end-1.89,cy+c,.217,1.22,.087,white)
        panel(end-1.725,cy+c,.091,1.22,.088,'593F38')
        for j in range(1,10):
            panel(start+4.5*j,cy+c-.52,.062,.168,.087,china)
    px=end+4.445
    box(px,cy,.076,9.048,4.08,.041,'D3C5AE')
    box(px,cy,.104,8.858,3.864,.025,'28778C')
    for i in range(8):
        box(px+(i-3.5)*1.089,cy,.121,1.074,3.688,.014,'458FA5' if i%3 else '4B98AE')
    for sign in (-1,1):
        box(px,cy+sign*1.866,.139,8.813,.073,.039,'326377')
        for i in range(7):box(px+1.364*(i-3),cy+sign*1.891,.151,.103,.207,.019,'ADB3AB')

    group('运动区｜南弯 · 对称投掷扇区')
    for sign in (-1,1):
        cx,cy=x+22.61*sign,y-61.77
        aim=-.369 if sign<0 else pi+.369
        left,right=aim-pi*.097,aim+pi*.097
        def sector_edge(a,r):
            return (cx+r*cos(a),cy+r*sin(a))
        # Thin, flush edgings avoid invisible steps across the grass.
        length=21.72
        arc(cx,cy,(length+1.398)/2,.078,length-1.398,left,right,40,'throw_lawn')
        arc(cx,cy,length,.084,.117,left,right,40,'C7B899')
        for angle in (left,right):
            segment(sector_edge(angle,1.283),sector_edge(angle,length+.044),.094,.086,'E4DCC5')
        arc(cx,cy,.735,.081,1.47,n=40,mat='C3BBB0')
        arc(cx,cy,.534,.088,1.068,n=40,mat='ABA89D')
        arc(cx,cy,1.067,.092,.059,n=40,mat=white)
        arc(cx,cy,1.159,.142,.142,aim-.593,aim+.593,22,china)
        for a in (aim-pi/2,aim+pi/2):
            segment(sector_edge(a,1.08),sector_edge(a,1.91),.068,.093,white)
    # The northern half-circle is uninterrupted red surfacing.
    group('运动区｜足球场 · 两侧六座训练球门')
    # 小门的门线在边线上，网兜朝跑道，收在缓冲带内。
    def training_goal(side, cy):
        def p(u, depth, z):
            return x+side*(34.+depth), cy+u, z+.105
        for s in (-1,1):
            u=1.5*s
            rod(p(u,0,0),p(u,0,2),.051,white)
            rod(p(u,0,2),p(u,.62,2),.035,white)
            rod(p(u,.62,2),p(u,1.32,0),.034,white)
            rod(p(u,1.32,0),p(u,0,0),.035,white)
            for j in range(1,11):
                rod(p(u,0,.18*j),p(u,1.32-.063*j,.18*j),.009,china,4)
            for j in range(1,7):
                rod(p(u,1.32*j/7,0),p(u,.62*j/7,2),.009,china,4)
        rod(p(-1.5,0,2),p(1.5,0,2),.052,white)
        rod(p(-1.5,1.32,0),p(1.5,1.32,0),.032,white)
        for j in range(-8,9):
            u=j/6.
            rod(p(u,0,2),p(u,.62,2),.009,china,4)
            rod(p(u,.62,2),p(u,1.32,0),.009,china,4)
        for j in range(1,13):
            z=j/6.
            rod(p(-1.5,1.32-.35*z,z),p(1.5,1.32-.35*z,z),.009,china,4)
    for s in (-1,1):
        for offset in (-32.,0.,32.):
            training_goal(s,y+offset)

    group('运动区｜田径场 · 两侧白色投光灯')
    for sx in (-1,1):
        for offset in (-62.,-31.,0.,31.,62.):
            a, b = x+sx*48., y+offset
            if sx<0 and offset==0:continue  # 中部看台的上场通道净空
            if sx<0 and offset==-31.:b=227.89  # clear the southern gate, its approach and the end stair
            box(a,b,.32,1.32,1.32,.58,'ABAB9E')
            rod((a,b,.55),(a,b,9.8),.15,white,10)
            rod((a,b,9.8),(a,b,14.9),.114,white,10)
            for ht in (13.9,14.65):
                box(a,b,ht,.18,2.86,.13,china)
            for j in range(4):
                for i in range(2):
                    yy, zz = b + .69*(j-1.5), 13.9 + .75*i
                    box(a-sx*.23, yy, zz, .35,.60,.48,'596874')
                    box(a-sx*.42, yy, zz-.035, .06,.53,.41,'lamp_cool')
            luminaire('田径场 · 投光灯',a-sx*1.18,b,14.02,42.,1.96,(.816,.922,1.),-1)
            rod((a,b,14.84),(a,b,15.6),.025,steel)

    boards=[]
    def hoop(cx, cy, sign):
        """前伸式篮球架，篮圈上沿距地面 3.05 m。"""
        pole, plane = cy + sign*1.14, cy-sign*1.20
        post='196546'
        box(cx, pole, .34, 1.02, 1.44, .56, post)
        box(cx, pole-sign*.09, 1.5, .41, .46, 2.43, post)
        box(cx, pole-sign*.37, 1.25, .56, .22, 2.1, '288468')
        rod((cx,pole,2.52),(cx,plane,3.40),.165,post)
        rod((cx,pole,1.86),(cx,plane+sign*.69,3.10),.078,post)
        for side in (-1,1):
            rod((cx,pole,2.66),(cx+side*.67,plane,3.91),.049,post)
        boards.append((cx,plane))
        box(cx,plane,3.036,1.82,.13,.114,'117982')
        for yy in (plane-.045, plane+.045):
            for side in (-1,1):
                box(cx+side*.864,yy,3.575,.047,.038,.956,'19777A')
                box(cx+side*.295,yy,3.352,.038,.014,.45,china)
            box(cx,yy,4.042,1.80,.037,.047,'297D7F')
            for z in (3.15,3.56):
                box(cx,yy,z,.61,.014,.036,china)
        ay = plane-sign*.395
        box(cx,plane-sign*.105,3.107,.20,.20,.067,shock)
        ring(cx,ay,.225,3.114,shock,22,.017)
        ring(cx,ay,.145,2.72,white,14,.007)
        for i in range(12):
            a = 2*pi*i/12
            for k in (-1,1):
                rod((cx+.225*cos(a), ay+.225*sin(a), 3.1),
                    (cx+.145*cos(a+.57*k), ay+.145*sin(a+.57*k), 2.72),
                    .007, white, 4)

    group('运动区｜篮球场 · 红色安全区')
    box(97,151,.029,91,66,.058,'sport_court')
    group('运动区｜西侧排球场 · 双场白网')
    for ay in (136.5,165.5):
        ax=59.
        panel(ax,ay,11.4,21.,.068,'court_green')
        for dy in (-9.,-3.,0.,3.,9.):
            panel(ax,ay+dy,9.08,.08,.103,white)
        for s in (-1,1):
            panel(ax+4.5*s,ay,.08,18.,.101,white)
            rod((ax+5.23*s,ay,.07),(ax+5.23*s,ay,2.67),.066,china)
            rod((ax+5.23*s,ay,.07),(ax+5.23*s,ay,1.42),.126,blue)
        for z in (1.45,2.40):
            box(ax,ay,z,10.45,.035,.075,white)
        for i in range(-30,31):
            u=ax+i*.16
            face([(u,ay,1.48),(u+.014,ay,1.48),(u+.014,ay,2.37),(u,ay,2.37)],white)
        for i in range(1,6):
            z=1.45+i*.16
            face([(ax-4.8,ay,z),(ax+4.8,ay,z),(ax+4.8,ay,z+.014),(ax-4.8,ay,z+.014)],white)
    for i in range(4):
        for j in range(2):
            group('运动区｜篮球场 %02d · 半圆区与篮架' % (1+i+4*j))
            ax, ay = 75.75+i*18.82, 151+(j-.5)*33
            surface = ('court_green', 'court_jade')[(i+j)%2]
            panel(ax, ay, 16.95, 29.25, .068, surface)
            panel(ax, ay, 15., 28., .073, 'court_jade')
            panel(ax, ay, 15., .09, .101, white)
            arc(ax, ay, .9, .088, 1.8, n=38, mat='court_key')
            arc(ax, ay, 1.8, .111, .095, n=48)
            for s in (-1,1):
                panel(ax+s*7.5,ay,.09,28.10,.111,white)
                end = ay+s*14
                panel(ax,end,15.,.09,.11,white)
                panel(ax,end-s*2.9,4.9,5.8,.085,'court_key')
                panel(ax,end-s*5.8,4.9,.095,.112,white)
                for side in (-1,1):
                    panel(ax+side*2.45,end-s*2.9,.09,5.8,.113,white)
                    panel(ax+side*6.6,end-s*1.495,.09,2.99,.113,white)
                    for dist in (1.75,2.60,3.55,4.40):
                        panel(ax+side*2.56,end-s*dist,.22,.08,.117,white)
                # 外线弧段通过两边底角线端点。
                half = acos((6.75**2-6.6**2)**.5/6.75)
                a = -s*pi/2
                arc(ax,end-s*1.575,6.75,.109,.095,a-half,a+half,58)
                arc(ax,end-s*1.575,1.25,.111,.084,a-pi/2,a+pi/2,28)
                arc(ax,end-s*5.80,1.8,.108,.093,n=52)
                hoop(ax,end,s)
    # Keep translucent surfaces in their own batch. The renderer uses the
    # first material of a batch to select its transparent pass.
    group('运动区｜篮球场 · 十六块透光篮板')
    for u,v in boards:
        face([(u-.88,v,3.034),(u+.88,v,3.034),(u+.88,v,4.048),(u-.88,v,4.048)],'board_glass')
    group('运动区｜篮球场 · 围网及出入口')
    for yy in (118.22,183.78):
        for a,b in ((51.72,64.25),(66.65,COURT_ENTRY-1.2),(COURT_ENTRY+1.2,142.28)):
            guard(a,yy,b,yy,3.45)
    for xx in (51.72,142.28):
        for yy in (134.5,167.5):
            guard(xx,yy-15.,xx,yy+15.,3.45)
    # Four open, hinged leaves on the track side. The frames continue the
    # fence but stop short of the arc and leave both 2.4 m openings usable.
    group('运动区｜朝向南弯的双扇网门')
    for axis in (65.45,COURT_ENTRY):
        for side in (-1,1):
            u,v=axis+1.2*side,axis+1.55*side
            guard(u,183.85,v,184.953,2.41,.153)
            for z in (.23,2.362):
                rod((u,183.85,z),(v,184.953,z),.047,'2B5857')
            for z in (.318,2.217):
                rod((u,183.811,z-.105),(u,183.811,z+.105),.064,'929F9B')
            box(v,184.948,1.187,.132,.099,.26,'97A8A2')
            box(v-.104*side,184.953,1.237,.159,.042,.045,'CAD1C7')
    # The bleachers themselves close the middle of the western boundary.
    # Return the mesh into their *sides*, never across their lower stairs.
    # The existing north fence of the basketball courts forms the south
    # boundary. Share it instead of drawing two nets against each other.
    W,E=x-49.19,x+47.02
    group('田径场围网 ｜ 看台南北、体育馆北侧的通行门')
    cursor=183.78
    for ymid in TRACK_GATES:
        if ymid>260:cursor=285.74
        guard(W,cursor,W,ymid-2.10)
        guard(W,ymid-2.10,W,ymid+2.10,opening=True)
        cursor=ymid+2.10
    guard(W,TRACK_GATES[1]+2.10,W,235.06)
    for yy in (235.06,285.74):guard(W,yy,52.52,yy)
    group('田径场围网 ｜ 北弯和东直道')
    # Two short splays leave the diagonal riverside path outside the net.
    corners=[(W,cursor),(W,349.44),(78,357.49),(97.2,361.993),
             (E,361.993),(E,183.78),(146.98,183.78)]
    for p,q in zip(corners,corners[1:]):guard(*p,*q)
    group('田径场围网 ｜ 公厕前校道正对第四、五道')
    guard(142.28,183.78,146.98,183.78,opening=True)
    group('运动区｜分隔网中央 · 校名横牌')
    # Keep the name plate between courts. The mesh behind each backboard
    # stays open to the track, including the views from the free throw line.
    mid=COURT_ENTRY
    box(mid,183.78,3.08,8.88,.215,.718,'254C7A')
    for s in (-1,1):
        box(mid,183.78+s*.12,3.08,8.778,.034,.626,china)
        textmesh('三门峡市外国语高级中学',mid,183.78+s*.15,3.08,
                 7.58,.47,'175395','simhei.ttf',depth=.01,angle=pi if s>0 else 0)


build_sports()
