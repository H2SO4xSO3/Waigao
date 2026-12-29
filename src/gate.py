"""商贸路校门。沿用主脚本原点及校门南向，尺寸按照片估计。"""


GUARD_SETBACK=2.65  # 保卫厅、通道和深挑檐整体向商贸路外移
def _smx_gate():
    from random import Random
    local = Random(70315)
    mortar, trim = '767170', 'F4F0E3'
    shades = ('514D4C','544F4E','504A49','544F50','595452','4D4848')
    steel, shine, iron = 'A3AEB2', 'E0E5E6', '414951'
    step = .093
    pitch = .33

    def courses(x1, x2, depth, count, cut=False):
        # 灰浆退进砖面约 20 mm。灰浆与砖逐皮同时为穿孔让位。
        for j in range(count):
            z = (j+.5)*step
            openings = []
            if cut and 10 <= j < 22:
                openings = [(-6.05, 6.05)]
            if cut and (11 <= j < 14 or 17 <= j < 20):
                for sign in (-1,1):
                    for i in range(6):
                        a = sign*(7.41+.57*i)
                        openings.append((a-.143, a+.143))
            left = x1
            for right, after in sorted(openings)+[(x2,x2)]:
                if right > left:
                    box((left+right)*.5, 0, z, right-left, depth-.0062, step, mortar)
                    # 同一条砖缝跨过洞口后连续。
                    a = x1+pitch*((left-x1)//pitch)-pitch*.5*(j%2)
                    while a < right:
                        l, r = max(left,a), min(right,a+pitch)
                        if r-l > .018:
                            box((l+r)*.5,0,z,r-l-.009,depth+local.uniform(-.001,.001),
                                step-.009,local.choice(shades))
                        a += pitch
                left = after

    def cap(x, width, depth, z):
        box(x,0,z+.014,width+.02,depth+.02,.042,'343D46')
        box(x,0,z+.077,width+.078,depth+.079,.091,'D5D1C9')
        box(x,0,z+.151,width+.165,depth+.159,.072,trim)


        box(x,0,z+.194,width+.09,depth+.099,.018,'B29880')
        for side in (-1,1):
            for k in range(-int(width/.61),int(width/.61)+1):
                box(x+k*.305,side*(depth+.159)/2,z+.151,.005,.007,.071,'CFCBC3')

    group('校名墙 ｜ 清水砖 · 双排穿孔')
    courses(-11.4,11.4,1.016,30,True)
    cap(0,22.8,1.016,30*step)
    zmid=16*step
    box(0,.063,zmid,12.1,.84,step*12,'303840')
    box(0,-.399,zmid,12,.078,step*12-.061,'FFFCF0')
    for s in (-1,1):
        box(s*6.023,-.421,zmid,.048,.124,12*step,'6C747A')
        box(0,-.42,zmid+s*(6*step-.013),12.01,.116,.028,'717278')
    textmesh('三门峡市外国语高级中学',0,-.468,zmid,10.94,.90,
             'A62128','STXINGKA.TTF',depth=.028)
    # 题字背面也要有砖面，盲缝与两侧通孔分开。
    for j in range(12):
        for i in range(37):
            a=-6.05+i*.33-(j%2)*.165
            b=min(a+.33,6.05)
            a=max(a,-6.05)
            if b-a>.017:box((a+b)*.5,.493,(10+j+.5)*step,b-a-.007,.03,step-.009,local.choice(shades))

    # Looking from the quad towards the street reverses X. Both courses
    # of square openings must remain clear of the two lines of raised type.
    group('校名墙 ｜ 内侧低草带与路缘')
    box(0,1.152,.043,35.274,1.32,.109,'grass')
    for i in range(40):
        box((i-19.5)*.887,1.875,.063,.882,.156,.158,'B5B3A8')
    for s in (-1,1):
        box(s*17.682,1.151,.063,.148,1.295,.158,'B5B3A8')
    for x,line_text in ((3.257,'拒绝平庸'),(-3.257,'追求卓越')):
        for i,ch in enumerate(line_text):
            textmesh(ch,x+(1.5-i)*1.51,.541,2.004,1.063,.893,
                     'A21A28','simhei.ttf',depth=.037,angle=pi)
    textmesh('Off mediocrity; for brilliance.',0,.536,1.111,9.478,.557,
             '961F28','timesbd.ttf',depth=.031,angle=pi)

    group('校名墙 ｜ 伞形庭灯与白石洗墙光')
    for s in (-1,1):
        for x,h in ((6.58,.28),(8.13,.49),(16.462,.442)):
            xx=s*x
            bottom=(26 if x>15 else 30)*step+.19
            rod((xx,0,bottom),(xx,0,bottom+h),.075,'918F7C',12)
            for dz,rad,t,mat in ((.008,.151,.046,trim),(.068,.157,.082,steel),
                                 (h,.185,.084,'lamp_warm'),(h+.064,.281,.056,'lamp_warm'),
                                 (h+.103,.349,.038,trim),(h+.132,.249,.027,'A49D8B')):
                rod((xx,0,bottom+dz),(xx,0,bottom+dz+t),rad,mat,16)
            luminaire('校名墙 · 伞形灯',xx,-.39,bottom+h+.054,4.7,.64)
        luminaire('校名墙 · 题字洗墙灯',s*2.83,-3.06,.12,10.2,1.185,(1.,.874,.675),1)
        luminaire('校名墙 · 侧面投光',s*12.32,-6.47,5.17,17.6,1.093,(1.,.923,.718),-1)
    for s, name in ((-1,'西'),(1,'东')):
        group(name+'门 ｜ 三根砖柱 · 退台与矮翼墙')
        for a,b,n in ((12.4,13.13,32),(14.13,14.86,32),(15.86,17.75,26)):
            u,v=sorted((s*a,s*b))
            courses(u,v,1.064,n)
            cap((u+v)/2,v-u,1.064,n*step)
        for pos in (11.9,13.63,15.36):
            x=s*pos
            courses(x-.5,x+.5,1.394,40)
            cap(x,1.,1.394,40*step)
        # Recessed illuminated strips span the two lower bays, not the piers.
        group(name+'门 ｜ 红色横格灯箱')
        for cx in (12.765,14.495):
            box(s*cx,0,3.362,.75,.901,.557,'642930')
            for k in range(9):
                box(s*cx,-.47,3.128+k*.058,.726,.077,.041,'gate_ruby')
            for z in (3.08,3.655):
                box(s*cx,0,z,.753,1.04,.049,trim)
            luminaire('校门 · 灯箱反光',s*cx,-.607,3.371,2.47,.69,(1.,.055,.042))
        x=s*13.63
        box(x,-.707,2.003,.369,.049,1.82,'51585C')
        box(x,-.738,2.01,.338,.024,1.79,'CDCAC1' if s>0 else 'CCAD68')
        box(x,-.755,2.01,.296,.008,1.74,'E8E7DE' if s>0 else 'DCC58A')
        for k in (-1,1):
            for z in (1.16,2.86):rod((x+.136*k,-.768,z),(x+.136*k,-.751,z),.012,iron)
        def b(x,y,z,w,d,h,m):
            box(s*x,y,z,w,d,h,m)

        group(name+'门 ｜ 两跨深挑檐 · 高墙与檐口收边')
        fin=33.92 if s==-1 else 34.35
        outer=41.19 if s==-1 else 42.36
        inner=27.1 if s==-1 else 27.43
        front=(-2.87 if s==-1 else -3.19)-GUARD_SETBACK
        back=4.38-GUARD_SETBACK
        length=back-front
        cy=(front+back)/2
        b(fin,cy,2.594,.54,length+.42,5.19,'bond')
        b(fin,cy,5.226,.647,length+.52,.12,trim)
        b(fin,cy,5.31,.733,length+.59,.073,'AAA99C')
        for lo,hi in ((inner,fin-.24),(fin+.24,outer)):
            u=(lo+hi)/2
            w=hi-lo
            b(u,cy,3.735,w-.37,length-.36,.264,steel)
            b(u,cy,3.94,w,length,.29,'F6F3E9')
            b(u,cy,4.109,w-.147,length-.147,.093,'393F44')
            b(u,cy,4.178,w-.277,length-.28,.08,'757978')
            for k in range(11):
                b(u,cy+(k-5)*.6,4.223,w-.44,.029,.016,'979E9D')
            for t in (-1,1):
                b(u+t*(w/2-.144),cy,4.249,.114,length-.094,.25,iron)
                b(u,cy+t*(length/2-.144),4.249,w-.126,.134,.25,iron)
                b(u,cy+t*(length/2-.144),4.385,w-.091,.161,.045,steel)
                b(u+t*(w/2-.144),cy,4.385,.171,length-.37,.045,steel)
            for x in (lo+.58,hi-.58):
                b(x,cy,3.535,.199,length-.81,.171,'CDD1CE')
            for a in (-1,0,1):
                b(u+a*1.46,cy,3.59,.144,4.97,.045,'lamp_cool')
            luminaire(name+'门 · 值班厅筒灯',s*u,cy-1.51,3.36,8.72,1.63,(.92,.965,1.),-1)
        if s>0:
            b(fin-3.19,front+.42,4.67,2.61,.23,.71,'9F2131')
            b(fin-3.19,front+.292,4.68,2.46,.025,.572,'BA3030')
            for j in (-1,1):
                b(fin-3.19+j,front+.42,4.32,.088,.152,.51,iron)
        group(name+'门 ｜ 朱红圆柱 · 行人通道')
        for x in (inner+.659,fin-.731,outer-.65):
            for y in (front+.81,back-.72):
                rod((s*x,y,.122),(s*x,y,3.677),.222,'A62627',24)
                for z,r,h,m in ((.052,.342,.104,'929699'),(.26,.267,.316,iron),(.456,.241,.076,'DABE77'),
                                (3.376,.247,.088,'DAB879'),(3.486,.261,.115,'962329'),(3.58,.312,.112,trim)):
                    rod((s*x,y,z-h/2),(s*x,y,z+h/2),r,m,24)
        # 中间行人通道，空隙一直通到校内。
        for i in range(5):
            x=inner+1.06+i*(fin-inner-2.13)/4
            b(x,.81-GUARD_SETBACK,.493,.28,1.48,.931,steel)
            b(x,.81-GUARD_SETBACK,.1,.295,1.46,.172,iron)
            b(x,.81-GUARD_SETBACK,.973,.295,1.50,.093,iron)
            b(x,.25-GUARD_SETBACK,1.024,.165,.226,.032,'2B7A6F')
            if i!=4:
                for z in (.51,.73):b(x+.397,.736-GUARD_SETBACK,z,.61,.057,.042,steel)
            for a in (-1,1):
                b(x,.81-GUARD_SETBACK+a*1.88,.476,.065,1.96,.888,'879097') if i in (0,4) else None
        for a in (inner+.86,fin-.8):
            b(a,cy,.974,.086,5.67,.081,shine)
            for q in range(8):b(a,cy+(q-3.5)*.764,.49,.043,.043,.934,steel)

        group(name+'门 ｜ 值班室 · 三联窗与侧门')
        lo=fin+.3
        hi=outer-.515
        w=hi-lo
        u=(lo+hi)/2
        d=length-2.02
        b(u,cy,1.874,w,d,3.711,'bond')
        b(u,cy,.18,w+.08,d+.14,.36,'ACAEAB')
        for side in (-1,1):
            yy=cy+side*(d/2+.035)
            pitch=(w-.604)/3
            for j in [-1,0,1]:
                x=u+j*pitch
                b(x,yy,1.854,pitch-.091,.104,1.94,black)
                b(x,yy+side*.066,1.852,pitch-.219,.052,1.775,'glass2' if j else 'glass')
                for z in (.965,2.32,2.75):
                    b(x,yy+side*.104,z,pitch-.14,.047,.056,'C5C8C5')
                for t in (-1,0,1):
                    b(x+t*(pitch-.225)/2,yy+side*.099,1.846,.045,.05,1.84,steel)
                b(x,yy+side*.107,.834,pitch-.092,.28,.108,'E1DFD4')
            b(u,yy+side*.223,3.018,w-.351,.61,.105,trim)
        for j in range(4):
            a=cy+(j-1.5)*1.065
            floor=.198 if j in (1,2) else .97
            b(hi+.046,a,(floor+2.82)/2,.109,1.057,2.82-floor,'glass2')
            b(hi+.11,a-.51,(floor+2.82)/2,.071,.057,2.82-floor,steel)
            if j in (1,2):
                b(hi+.186,cy+(.177 if j==2 else -.177),1.23,.06,.047,.72,shine)
        b(hi+.129,cy,2.374,.065,4.283,.061,steel)
        b(hi+.386,cy,.124,.77,2.51,.239,'ADAFA8')

        group(name+'门 ｜ 伸缩门 · 剪叉与门轮')
        first=18.008
        last=inner+.122
        gap=(last-first)/19
        for j in range(20):
            x=first+j*gap
            for y in (-.342,.152):
                b(x,y,.926,.047,.051,1.586,steel if j%2 else shine)
                b(x,y,1.72,.081,.084,.158,iron)
                b(x,y,1.812,.054,.075,.046,shine)
                if not j%2:
                    rod((s*x,y-.047,.138),(s*x,y+.052,.138),.107,'222B33',12)
                    rod((s*x,y-.061,.138),(s*x,y+.061,.138),.051,steel,10)
            b(x,-.095,1.743,.072,.519,.086,shine)
            for k in (-1,1):
                rod((s*x,-.095+k*.244,1.723),(s*x,-.095+k*.14,1.953),.027,steel)
            b(x,-.095,1.95,.054,.292,.049,shine)
        for j in range(18):
            x=first+j*gap
            for y in (-.394,.209):
                for k in range(2):
                    z=.226+.685*k
                    rod((s*x,y,z),(s*(x+2*gap),y,z+.685),.023,shine,6)
                    rod((s*x,y-.022,z+.685),(s*(x+2*gap),y-.022,z),.022,iron,6)
                    rod((s*(x+gap),y-.045,z+.342),(s*(x+gap),y+.042,z+.342),.041,steel)
        b(last,-.108,1.002,.72,.875,1.887,'282F35')
        b(last,-.58,.978,.611,.076,1.72,steel)
        b(last,-.625,1.458,.524,.049,.512,'222932')
        b(last,-.652,1.452,.379,.033,.079,'BC2827')
        b(last,-.628,.809,.483,.033,.493,iron)
        b(last,-.103,1.98,.784,.89,.108,shine)
        for y in (-.35,.17):b((last+first)/2,y,.049,last-first+.56,.066,.044,iron)
        group(name+'门 ｜ 入口防撞短柱')
        for j in range(3):
            x=26.378+j*.493
            rod((s*x,-3.115-GUARD_SETBACK,.058),(s*x,-3.115-GUARD_SETBACK,.684),.104,steel,12)
            rod((s*x,-3.115-GUARD_SETBACK,.485),(s*x,-3.115-GUARD_SETBACK,.561),.108,'BF3936',12)
            rod((s*x,-3.115-GUARD_SETBACK,.674),(s*x,-3.115-GUARD_SETBACK,.726),.109,shine,12)

    group('门前 ｜ 铸铁井盖')
    for x,y in ((-13.76,-5.40),(12.22,-8.9)):
        rod((x,y,.026),(x,y,.049),.407,'777677',32)
        rod((x,y,.046),(x,y,.056),.374,'4D5253',32)
        rod((x,y,.054),(x,y,.066),.344,'686B69',32)
        for j in range(-5,6):
            box(x,y+j*.057,.068,2*(.319**2-(j*.057)**2)**.5,.011,.007,'868886')
        for s in (-1,1):
            box(x+.23*s,y,.075,.066,.031,.006,'383D40')

_smx_gate()
del _smx_gate

