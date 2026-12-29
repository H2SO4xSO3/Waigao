"""体育馆。按河南省数字校园全景图和屋顶影像作外观近似，局部坐标 y=0 为南立面。"""


def _build_smx_gym(cx=-5.0, cy=167.0):
    ivory = 'EAE4D8'
    stone = 'D7D2C9'
    edge = 'FAF6ED'
    deep = '3D3D44'
    frame = '343B43'
    sill = 'C6C4BC'
    silver = 'C9D3D4'
    blue = 'glass'
    dark = 'glass2'

    def at(x, y, z):
        return (x + cx, y + cy - 32, z)

    def b(x, y, z, w, d, h, m):
        box(*at(x, y, z), w, d, h, m)

    def line(p, q, r=.05, m=silver):
        rod(at(*p), at(*q), r, m, 8)

    def side_panel(x, width, profile, m):
        # 逆时针绕 YZ 截面布点，封闭两侧及斜边
        left = [at(x-width/2, y, z) for y, z in profile]
        right = [at(x+width/2, y, z) for y, z in profile]
        face(left[::-1], m)
        face(right, m)
        for i in range(len(profile)):
            j = (i+1) % len(profile)
            face([left[i], left[j], right[j], right[i]], m)

    group('体育馆｜主体和屋顶采光带')
    b(0, 32, 7.95, 56, 64, 15.9, ivory)
    b(0, 32, .31, 56.25, 64.15, .62, '918E87')
    b(0, 32, 15.97, 56.12, 64.08, .20, '4F575A')
    for x in (-27.87, 27.87):
        b(x, 32, 16.26, .40, 64.25, .56, ivory)
        b(x, 32, 16.586, .473,64.32,.121,'757B7D')
    b(0, 63.92, 16.26, 56.14, .38, .56, ivory)
    for x in range(-27, 28, 1):
        b(x, 32, 16.096, .037, 63.8, .073, '717A7B')
    # 采光带两边是有排水沟的暗色卷材屋面。
    group('体育馆｜中跨金属屋面与四排蓝色斜采光带')
    b(0, 32, 16.839, 55.84, 18.419, 1.57, '404748')
    b(0, 32, 17.675, 56.423, 18.802, .214, '454B4F')
    for i in range(73):
        b((i-36)*.777, 32, 17.831, .058, 18.79, .121, '646D70')
    for side in (-1,1):
        y0=32+side*9.341
        b(side*27.393,32,17.873,.36,18.952,.19,'9CA6A9')
        b(0,y0,17.831,56.47,.229,.214,'A9B4B7')
        for lane in (0,1):
            ya=32+side*(9.568+lane*4.596)
            yb=ya+side*3.593
            base=16.147
            za,zb=17.736-lane*.21,16.306
            side_panel(0,53.478,[(min(ya,yb),base),(max(ya,yb),base),
                                  (max(ya,yb),zb if side>0 else za),
                                  (min(ya,yb),za if side>0 else zb)],'D3D9D6')
            def pos(x,t,h=0.):
                return (x,ya+(yb-ya)*t,za+(zb-za)*t+h)
            for row in range(2):
                l,r=.029+row*.481,.493+row*.481
                for j in range(32):
                    left=(j-16)*1.374+.021
                    right=left+1.324
                    pts=[at(*pos(x,t,.034)) for x,t in ((left,l),(right,l),(right,r),(left,r))]
                    face(pts if side>0 else pts[::-1],['284564','335574','2E4B6B','334D6B'][(row+j+lane)%4])
                    line(pos(left,l,.063),pos(left,r,.063),.023,'95AAB4')
                    line(pos((left+right)/2,l,.05),pos((left+right)/2,r,.05),.011,'6A8998')
                line(pos(-22.03,l,.068),pos(22.059,l,.068),.028,'B7C9CF')
                line(pos(-22.03,r,.068),pos(22.059,r,.068),.029,'B7C9CF')
            for k in (-1,1):
                for j in range(5):
                    x0=k*(22.189+j*1.021)
                    line(pos(x0,0,.03),pos(x0,1,.03),.047,'A1AAAA')
            b(0,yb,16.214,53.754,.178,.181,'889699')
        yc=32+side*24.838
        for x in [-23.611,-14.476,-5.349,5.349,14.476,23.611]:
            for delta in (-1.792,1.792):
                y=yc+delta
                rod(at(x,y,16.105),at(x,y,16.664),.372,'909A9C',14)
                rod(at(x,y,16.664),at(x,y,16.947),.344,'39464C',14)
                rod(at(x,y,16.874),at(x,y,17.061),.5,'A4ADAA',16)
                rod(at(x,y,17.047),at(x,y,17.11),.303,'C0C9C4',12)
        for x in range(-26,27,3):
            b(x, yc,16.178,.076,12.415,.132,'747E80')
        b(0,32+side*29.297,16.222,54.53,.234,.213,'A6AAAB')

    group('体育馆｜南立面悬挑屋檐与斜墙')
    b(0, -.15, 11.72, 55.60, .42, 8.46, deep)
    b(0, -2.55, 16.19, 57, 6.40, .68, ivory)
    b(0, -5.66, 16.08, 56.92, .25, 1.14, edge)
    for i in range(27):
        b((i-13)*2.10, -2.87, 15.55, .19, 5.43, .64, stone)
    for s in (-1, 1):
        side_panel(s*28.0, .98, [(.29, 5.54), (1.08, 5.54),
                                 (1.08, 16.52), (-5.75, 16.52)], ivory)
        for col in range(3):
            for row in range(3):
                x = s*(20.62+2.23*col)
                z = 9.63+1.81*row
                b(x, -.39, z, .86, .10, .80, '27272B')
                b(x+.044, -.454, z-.04, .72, .04, .67, '656869')
                b(x, -.51, z-.42, .91, .23, .065, '888786')
        for x in (20.73, 24.26):
            b(s*x, -.14, 4.01, 1.78, .32, 5.98, frame)
            b(s*x, -.324, 4.01, 1.55, .10, 5.70, dark)
            for z in (2.4, 4.01, 5.62):
                b(s*x, -.41, z, 1.72, .08, .07, silver)
    for i in range(5):
        x = (i-2)*7.30
        b(x, -.58, 11.42, .98, .95, 8.03, frame)
        b(x, -1.055, 11.42, .78, .07, 7.98, '525359')
    for i in range(4):
        x = (i-1.5)*7.30
        b(x, -.415, 11.15, 6.47, .19, 6.50, dark)
        b(x, -.529, 10.38, 6.32, .065, 4.07, blue)
        for j in range(5):
            b(x+(j-2)*1.575, -.592, 11.16, .087, .12, 6.58, frame)
        for z in (7.97, 10.36, 12.38, 14.36):
            b(x, -.60, z, 6.36, .14, .107, frame)
        for j in range(3):
            b(x+(j-1)*2.13, -.73, 14.78, .99, .54, 1.16, stone)
    b(0, -.60, 7.65, 36.7, .85, .64, '606064')

    group('体育馆｜门廊和台阶')
    b(0, -2.37, 7.22, 25.42, 5.69, .74, ivory)
    b(0, -5.17, 7.23, 25.49, .18, .87, edge)
    for s in (-1, 1):
        side_panel(s*12.32, .77, [(-.17, .62), (.47, .62),
                                 (.47, 7.59), (-5.22, 7.59)], ivory)
        b(8.25*s, -.56, 3.80, 6.98, 1.18, 6.13, stone)
        b(8.25*s, -1.21, 3.80, 5.54, .18, 5.64, 'A9A69B')
    for i in range(13):
        b((i-6)*1.91, -2.9, 6.68, .11, 4.32, .36, stone)
    b(0, -.53, 3.75, 9.61, 1.18, 6.36, frame)
    for i in range(8):
        x = (i-3.5)*1.15
        b(x, -1.148, 3.70, 1.08, .15, 5.76, dark if i in (0,7) else blue)
        b(x, -1.263, 1.01, 1.10, .12, .25, silver)
        if i not in (0,7):
            line((x+(-1)**(i+1)*.41,-1.41,1.49),
                 (x+(-1)**(i+1)*.41,-1.41,2.36), .034)
    for z in (.81, 3.73, 5.27, 6.61):
        b(0, -1.26, z, 9.20, .17, .114, silver)
    for i in range(9):
        b((i-4)*1.15, -1.26, 3.70, .095, .16, 5.83, silver)
    b(0, -1.35, .41, 24.25, 2.9, .82, sill)
    for i in range(5):
        h = .82*(5-i)/6
        b(0, -2.97-i*.34, h/2, 24.24, .34, h, stone)
        b(0, -3.14-i*.34, h-.02, 24.25, .054, .047, edge)
    for x in (-10.9, 10.9, -5.57, 5.57):
        for i in range(3):
            p = (x, -2.83-.758*i, .82-.332*i)
            line(p, (x, p[1], p[2]+.90), .046)
        line((x,-2.79,1.74), (x,-4.45,1.01), .057)

    group('体育馆｜侧窗与圆形高窗')
    for s in (-1, 1):
        def side(y, z, width, height, depth, offset, m):
            b(s*(28+offset), y, z, depth, width, height, m)

        for t in (0, 1):
            for i in range(5):
                y = 3.50 + 3.22*i
                if t:
                    y = 64-y
                for z in (4.15, 9.31, 13.38):
                    side(y, z, 1.69, 2.95, .17, .056, frame)
                    side(y, z, 1.49, 2.71, .085, .18, blue)
                    side(y, z+.59, 1.62, .076, .077, .25, silver)
                    side(y, z-1.5, 1.89, .127, .42, .17, sill)
            y = 20.6 if not t else 43.4
            side(y, 8.13, 4.75, 15.61, .16, .07, frame)
            side(y, 8.13, 4.41, 15.26, .09, .19, dark)
            for z in range(1,16,2):
                side(y, z, 4.6, .09, .09, .26, frame)
            for d in (-1.17,0,1.17):
                side(y+d, 8.13, .08, 15.27, .09, .26, frame)
        side(32, 8.79, 17.59, 17.18, .65, .13, ivory)
        for i in (-4,-3,3,4):
            for j in range(5):
                side(32+1.79*i, 7.35+1.77*j, .83, .85, .1, .464, frame)
                side(32+1.79*i, 7.31+1.77*j, .72, .74, .05, .54, dark)
        # 圆窗沿 X 轴，深色圆盘嵌入白色外墙
        rod(at(s*28.43,32,11.12), at(s*28.55,32,11.12), 3.95, frame, 48)
        rod(at(s*28.54,32,11.12), at(s*28.58,32,11.12), 3.76, blue, 48)
        for d in (-2.80,-1.4,0,1.4,2.80):
            span = 2*(3.78**2-d*d)**.5
            side(32+d,11.12,.073,span,.068,.61,frame)
            side(32,11.12+d,span,.073,.068,.61,frame)
        for d in (-6,6):
            side(32+d, 2.10, 3.36, 4.01, .23, .53, frame)
            side(32+d, 2.12, 3.04, 3.71, .09, .68, dark)
            side(32+d, 2.14, .13, 3.70, .08, .75, silver)
            side(32+d, 4.21, 4.42, .21, 1.92, 1.37, stone)
    for i in range(12):
        x = (i-5.5)*4.26
        b(x, 64.09, 10.30, 3.2, .21, 7.93, frame)
        b(x, 64.22, 10.30, 2.9, .09, 7.6, dark)
        for z in (8.38, 10.30, 12.22):
            b(x, 64.30, z, 3.16, .08, .09, silver)
    for x in (-18, 0, 18):
        b(x, 64.12, 2, 5.88, .3, 4, frame)
        b(x, 64.31, 1.92, 5.50, .16, 3.84, dark)
        b(x, 64.95, 4.14, 6.66, 2.18, .3, stone)


_build_smx_gym()
del _build_smx_gym
