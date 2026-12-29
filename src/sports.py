"""外高运动区。单位 m，+Y 指向运动场北端。与主场景共用几何批处理器。"""


def build_sports():
    from math import pi, sin, cos, hypot, acos

    white, china, steel = 'FAF9EC', 'F5F6F1', 'A3B3BB'
    teal, net, blue, shock = '203F43', '344B50', '087F82', 'E76129'
    mid, pavement = '487442', 'D5CAB7'
    x, y = 94., 273.
    # 内沿半径 36.5 m，离内沿 30 cm 处的 400 m 测量线。
    radius, lane = 36.5, 1.22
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

    def guard(ax, ay, bx, by, ht=3.6, foot=.08, gap=.24):
        """Distance-readable wire mesh. Thin flat strips keep the face count small."""
        dx, dy = bx - ax, by - ay
        length = hypot(dx, dy)
        count = max(1, round(length / 3.6))
        for i in range(count+1):
            a, b = ax + dx * i / count, ay + dy * i / count
            rod((a, b, foot), (a, b, ht+.10), .047, teal)
        for z in (foot+.12, ht/2, ht):
            rod((ax, ay, z), (bx, by, z), .033, teal)
        count = int(length/gap)
        for i in range(1, count):
            a, b = ax+dx*i/count, ay+dy*i/count
            u, v = dx*.005/length, dy*.005/length
            face([(a-u, b-v, foot), (a+u, b+v, foot),
                  (a+u, b+v, ht), (a-u, b-v, ht)], net)
        for i in range(1, round((ht-foot)/gap)):
            z = foot + i*gap
            face([(ax, ay, z), (bx, by, z), (bx, by, z+.01), (ax, ay, z+.01)], net)

    group('运动区｜田径场 · 八道塑胶跑道')
    box(x, y, .02, 95, 177.8, .04, pavement)
    panel(x, y, 94, 177.4, .045, mid)
    # 缓冲带及两端半圆的运动区底色。
    rim(x, y, outside+.02, .63, .052, 'D0896E')
    panel(x, y, 2*radius, straight, .05, 'track_infield')
    for sign in (-1, 1):
        a = 0 if sign > 0 else pi
        arc(x, y+sign*h, radius/2, .052, radius, a, a+pi, 154, 'track_infield')
    # 西侧百米直道，两端延长。
    for i in range(8):
        c = ('track_oxide', 'track_russet')[i%2]
        xf = x-radius-(i+.5)*lane
        panel(xf, y+5., lane, 121., .055, c)
        rim(x, y, radius+(i+.5)*lane, lane, .062, c)
    for i in range(9):
        r = radius+i*lane
        rim(x, y, r, .078 if i else .14, .077, white)
        panel(x-r, y+5., .078, 121., .074, white)
    panel(x-radius-4*lane, y-h, 8*lane, .13, .092, white)
    panel(x-radius-4*lane, y-h+100, 8*lane, .105, .091, white)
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
                panel(x-r-lane*.5-sx, y-h+1.8-sy, ax, ay, .095, white)

    # The apron continues the red coating to the bottom of the stand.
    # Recessed drain at the inner kerb of the home straight.
    panel(46.364,260.4,2.745,51.534,.051,'track_russet')
    box(57.684,273,.069,.326,84.36,.018,'583C36')
    for i in range(337):
        grate_y=230.89+i*.25
        box(57.684,grate_y,.079,.302,.132,.008,'84544A')
        for j in (-1,0,1):box(57.684+.092*j,grate_y,.084,.018,.244,.007,'9B7366')

    group('运动区｜足球场 · 草皮与标线')
    panel(x, y, 69.5, 105.8, .096, '408346')
    for i in range(18):
        panel(x, y - 52.5 + (i+.5)*105/18, 68, 105/18, .102,
              ('football_light','football_dark')[i%2])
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
    group('运动区｜球门 · 拦球网与沙坑')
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

        # 跳远道在南北两端留出的弓形区域。
        cy = y+s*64.1
        panel(x, cy, 51.0, 3.4, .084, '964139')
        for off in (-.61,.61):
            panel(x,cy+off,41.6,.08,.096,white)
        panel(x+s*19.5, cy, .27, 1.22, .099, white)
        box(x+s*24.1, cy, .088, 6.8, 3.3, .04, 'DBB688')
        for t in (-1,1):
            box(x+s*24.1,cy+t*1.64,.125,6.88,.09,.09,china)
            box(x+s*24.1+t*3.40,cy,.125,.09,3.3,.09,china)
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

    group('运动区｜弯道内侧 · 跳高垫与立柱')
    for s in (-1,1):
        a,b=x+6*s,y+70.6*s
        panel(a,b,10.,6.7,.072,'388575')
        box(a,b,.145,6.14,4.06,.14,'294657')
        for i in (-1,0,1):
            box(a+i*2.01,b,.481,1.995,4.,.54,'499AC4')
        box(a,b,.817,6.04,4.04,.13,'90CDE4')
        for t in (-1,1):
            box(a+t*3.025,b,.735,.035,4.04,.07,china)
            k=a+t*2.08
            box(k,b-s*2.36,.145,.37,.72,.14,steel)
            rod((k,b-s*2.36,.20),(k,b-s*2.36,2.56),.04,china)
        rod((a-2.06,b-s*2.36,1.68),(a+2.06,b-s*2.36,1.68),.02,'F0C140')

    group('运动区｜田径场 · 两侧白色投光灯')
    for sx in (-1,1):
        for offset in (-62.,-31.,0.,31.,62.):
            a, b = x+sx*48., y+offset
            if sx<0 and offset==0:continue  # 中部看台的上场通道净空
            if sx<0 and offset==-31.:b=232.1  # keep the southern steps and tiers clear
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

    def hoop(cx, cy, sign):
        """前伸式篮球架，篮圈上沿距地面 3.05 m。"""
        pole, plane = cy + sign*1.14, cy-sign*1.20
        box(cx, pole, .34, 1.02, 1.44, .56, blue)
        box(cx, pole-sign*.09, 1.5, .41, .46, 2.43, blue)
        box(cx, pole-sign*.37, 1.25, .56, .22, 2.1, '19A59B')
        rod((cx,pole,2.52),(cx,plane,3.40),.165,blue)
        rod((cx,pole,1.86),(cx,plane+sign*.69,3.10),.078,blue)
        for side in (-1,1):
            rod((cx,pole,2.66),(cx+side*.67,plane,3.91),.049,blue)
        box(cx,plane,3.55,1.8,.080,1.05,china)
        box(cx,plane,3.036,1.82,.13,.120,blue)
        for yy in (plane-.045, plane+.045):
            for side in (-1,1):
                box(cx+side*.864,yy,3.575,.055,.014,.945,blue)
                box(cx+side*.295,yy,3.352,.043,.014,.45,blue)
            box(cx,yy,4.042,1.80,.014,.055,blue)
            for z in (3.15,3.56):
                box(cx,yy,z,.61,.014,.045,blue)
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
    group('运动区｜篮球场 · 围网及出入口')
    for yy in (118.22,183.78):
        for a,b in ((51.72,64.25),(66.65,112.1),(114.5,142.28)):
            guard(a,yy,b,yy,3.45)
    for xx in (51.72,142.28):
        for yy in (134.5,167.5):
            guard(xx,yy-15.,xx,yy+15.,3.45)
    group('运动区｜分隔网中央 · 校名横牌')
    box(94.,183.78,3.15,18.8,.22,1.14,'254C7A')
    for s in (-1,1):
        box(94.,183.78+s*.124,3.15,18.65,.035,1.01,china)
        textmesh('三门峡市外国语高级中学',94.,183.78+s*.15,3.15,
                 17.12,.81,'175395','simhei.ttf',depth=.01,angle=pi if s>0 else 0)


build_sports()
