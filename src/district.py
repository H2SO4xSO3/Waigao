"""运动区、东院、体育馆共用的校道。路面、树池、路灯与种植中心使用同一组边界。"""

district_trees=[]
district_shrubs=[]


def district_paving():
    district_trees.clear()
    district_shrubs.clear()

    def slab(x0,x1,y0,y1,z,mat):
        box((x0+x1)/2,(y0+y1)/2,z/2,x1-x0,y1-y0,z,mat)

    def bed_edge(x0,x1,y0,y1,r=.72):
        # Two nested rounded polygons with a narrow kerb and a continuous reveal.
        r=min(r,(x1-x0)/2-.01,(y1-y0)/2-.01)
        assert r>.145
        P=[]
        for u,v,t in ((x1-r,y1-r,0),(x0+r,y1-r,.5),(x0+r,y0+r,1),(x1-r,y0+r,1.5)):
            for k in range(7):
                a=pi*(t+k/12)
                P.append([(u+R*cos(a),v+R*sin(a),h)
                          for R,h in ((r,.008),(r,.156),(r-.128,.159),(r-.13,.129))])
        for A,B in zip(P,P[1:]+P[:1]):
            for j,m in enumerate(('8D9089','C5C4B8','9C998F')):
                face([A[j],B[j],B[j+1],A[j+1]],m)
        face([a[3] for a in P],'yard_grass')

    def hedge(x,y,w=.617,d=.517,h=.473,kind=2):
        district_shrubs.append((x,y,.116+h*.816,kind,w,h,d))

    def avenue(x0,x1,y,step,size,kind=1):
        n=round((x1-x0)/step)
        for j in range(n):
            x=x0+(x1-x0)*(j+.5)/n
            district_trees.append((x,y+.11*sin(j*3.82),size*(.987+.054*cos(j*2.34)),kind if j%3 else 0))
        n=round((x1-x0)/1.079)
        for j in range(n):hedge(x0+(x1-x0)*(j+.5)/n,y-.689,.682,.491,.399+.035*sin(3.4*j))

    def lantern(x,y,a):
        # Short swan-neck posts anchored in the edge of the planting strip.
        c,d=cos(a),sin(a)
        def p(w,z):return (x+c*w,y+d*w,z)
        rod(p(0,.053),p(0,.289),.181,'74776F',8)
        rod(p(0,.201),p(0,1.196),.089,'2B5381',8)
        rod(p(0,1.193),p(0,4.123),.057,'DDDFDA',8)
        for j in range(6):
            def arm(k):
                t=pi*.5*k/6
                return p(.656*(1-cos(t)),4.123+.673*sin(t))
            rod(arm(j),arm(j+1),.05,'E0E1DD',8)
        rod(p(.652,4.796),p(1.057,4.796),.049,'E3E4E0',8)
        box(*p(1.134,4.787),.687,.244,.107,'275485',a)
        box(*p(1.147,4.716),.608,.206,.047,'lamp_warm',a)
        luminaire('校道 · 弯臂路灯',*p(1.147,4.615),13.57,1.808,(1.,.886,.703),-1)

    def drain(x,y,a=0):
        box(x,y,.047,.742,.331,.041,'464A48',a)
        for j in range(12):
            u=(j-5.5)*.061
            box(x+u*cos(a),y+u*sin(a),.069,.027,.315,.014,'747B7A',a)

    group('体育馆北 ｜ 东西向校道、转角与宿舍前林带')
    # The roadway follows the north wall and turns past the eastern dorm gate.
    slab(-45.86,33.72,201.58,208.245,.039,'gym_paving')
    slab(-44.162,33.89,198.92,201.58,.027,'side_lane')
    for x in (-39.34,29.34):
        slab(x-6.772,x+6.772,128.368,198.91,.032,'side_lane')
        slab(x-6.55,x+6.55,158.259,175.741,.05,'gym_paving')
        for i in (-2,-1,0,1,2):
            box(x,167+i*3.4,.052,12.765,.029,.007,'8D918C')
    # Small low beds either side of each north exit, no hedge in front of the doors.
    for a,b in ((-32.5,-26.74),(-19.28,-8.71),(-1.29,9.22),(16.81,22.36)):
        bed_edge(a,b,199.34,201.417,.597)
        for j in range(round((b-a)/1.05)):
            hedge(a+.68+j*1.009,200.181,.68,.667,.534,3)
    bed_edge(-41.137,25.227,208.49,215.426,2.424)
    avenue(-40.74,24.731,210.499,4.529,.989,1)
    for j in range(18):
        x=-38.983+3.649*j
        # Maintain the gap at the centre of the long dormitory facade.
        if abs(x+8)>4.2:
            district_trees.append((x,213.473+cos(j*1.711)*.346,.639+sin(j*2.253)*.079,(3,4,2,1)[j%4]))
            for k in (-1,0,1):hedge(x+k*1.128,214.424,.731,.561,.582,3)
    for x in (-39.02,-20.52,-1.95,16.63):
        lantern(x,208.806,-pi/2)
        drain(x+1.27,208.05)
    for x in (-38.28,-15.38,6.25,24.13):drain(x,201.924)
    # A clipped hedge behind the lamps follows the entire north walk.
    # Vary the top by a few centimetres to keep its continuous silhouette.
    for j in range(68):
        x=-39.337+j*.931
        hedge(x,209.213,.681,.581,.581+.02*cos(j*1.72),2)
    # Return the west and east corners of the broad paved path.
    for y in (201.725,208.107):
        box(-8.09,y,.04,64.686,.117,.006,'B6B5AC')
    for k in range(15):
        box(-41.32+k*4.667,204.95,.04,.019,6.296,.005,'888983')

    group('东院 ｜ 看台后校道、门前树池和田径场林带')
    # Carry the gym approach past the stands all the way to the riverside walk.
    # The dorm forecourt is a cross path, not a bend in the northbound lane.
    axis=37.25
    left,right=axis-3.47,axis+3.47
    back=35.81+TRACK_DX
    verge=46.492+TRACK_DX
    slab(25.514,back,208.245,338.9,.039,'side_lane')
    slab(33.72,verge,198.944,208.245,.025,'side_lane')
    slab(back,verge,208.245,235.023,.042,'side_lane')
    slab(back,verge,285.74,338.9,.043,'side_lane')
    # Blend into the low curved forecourt without a raised lip across it.
    slab(32.017,42.569,121.31,198.944,.027,'side_lane')
    slab(left,right,116.087,121.32,.0145,'gym_paving')
    face([(left,121.32,.028),(right,121.32,.028),(right,124.124,.057),(left,124.124,.057)],'gym_paving')
    slab(left,right,124.124,border_n(axis)-9.922,.057,'gym_paving')
    for a,b in ((124.124,158.2),(175.8,201.58),(208.245,243.916),(252.384,345.)):
        for x in (left+.087,right-.087):
            box(x,(a+b)/2,.059,.143,b-a,.007,'BBBDB4')
        n=round((b-a)/4.937)
        for i in range(1,n):box(axis,a+i*(b-a)/n,.058,6.627,.021,.006,'858883')
    slab(25.342,back,243.916,252.384,.06,'side_lane')
    for k in range(6):box((25.342+back)/2,244.568+k*1.398,.061,back-25.652,.018,.003,'9A9C91')
    for a,b in ((210.31,232.573),(288.12,306.72),(310.661,336.38)):
        bed_edge(34.134+TRACK_DX,43.815+TRACK_DX,a,b,1.964)
        n=round((b-a)/4.)
        for i in range(n):
            y=a+(i+.5)*(b-a)/n
            district_trees.append((36.595+TRACK_DX+.523*cos(i),y,.928+.172*sin(i),1 if i%3 else 0))
            district_trees.append((41.38+TRACK_DX,y+.641,.953 if i%2 else .71,3 if i%3 else 4))
        for k in range(round((b-a)/1.163)):
            y=a+.967+k*1.122
            hedge(35.192+TRACK_DX,y,.582,.782,.462)
            hedge(42.018+TRACK_DX,y,.788,.89,.655,3)
    for y in (235.109,241.65,254.796,260.81,267.611,275.38,281.807,285.47):
        # One pit per trunk on the stadium side, outside the dorm portico.
        bed_edge(33.524+TRACK_DX,35.63+TRACK_DX,y-1.185,y+1.185,.398)
        district_trees.append((34.287+TRACK_DX,y,.701+.027*cos(y),4 if 250<y<271 else 3))
        for t in (-1,1):hedge(34.496+TRACK_DX,y+t*.657,.49,.477,.307)
    for a,b in ((216.785,241.125),(255.213,278.634)):
        bed_edge(25.958,29.666,a,b,1.127)
        for i in range(22):hedge(28.831,a+.624+1.048*i,.654,.677,.486,3)
    for y in (214.59,231.28,242.882,255.911,272.18,290.131,309.311,328.42):
        lantern(left-.507,y,0)
        drain(left+.348,y-1.827,pi/2)
    # Short parallel muster lines on the dormitory forecourt end at the
    # kerb. The roadway through to the river is left unmarked.
    for j in range(-3,4):
        box(29.681,248.15+j*.98,.065,7.722,.063,.006,'EAE7DD')
    box(33.576,248.15,.065,.067,5.942,.006,'EAE7DD')
    # Keep the concrete carriageway continuous. The painted bays occupy
    # the paved recess on its east side, between the kerb and clipped hedge.
    group('东院 ｜ 灰色步砖 · 路边白线与灯下车位')
    for a,b in ((210.096,232.76),(288.029,306.85),(310.765,336.349)):
        n=round((b-a)/2.612)
        slab(right+.032,43.246,a,b,.054,'gym_paving')
        box(right+.127,(a+b)/2,.056,.094,b-a,.009,'DFE0D7')
        for j in range(n+1):
            box(right+1.258,a+j*(b-a)/n,.057,2.324,.088,.009,'E6E6D8')
    for a,b in ((209.013,243.857),(252.456,286.47)):
        slab(29.794,left-.132,a,b,.105,'basket_pavers')
        for j in range(28):
            box(left-.137,a+(j+.5)*(b-a)/28,.085,.212,(b-a)/28-.013,.091,'AEAFA5')
    for y in (232.865,263.717):
        x=32.709
        rod((x,y,.106),(x,y,.683),.122,'AC3236',12)
        for z in (.175,.512,.696):rod((x,y,z),(x,y,z+.044),.151,'8C2428',12)
        for s in (-1,1):
            rod((x,y+s*.063,.518),(x,y+s*.193,.518),.073,'C1473E',10)
        rod((x,y,.733),(x,y,.787),.073,'B23431',10)
    for i in range(4):
        x,y=30.748+.673*i,276.06
        paint=('414742','386549','47534F','476350')[i]
        box(x,y,.589,.556,.604,.834,paint)
        box(x,y,1.045,.616,.65,.091,paint)
        box(x,y-.325,.772,.18,.022,.226,'D7D7C6')
        for d in (-1,1):
            rod((x+d*.275,y+.208,.203),(x+d*.31,y+.208,.203),.096,'34383B',10)

    group('运动区｜南弯外侧 · 篮球场边的弧形树池')
    # Follow the curve instead of filling the corners of the oval with a
    # rectangular grass plane. Keep the gate recesses and both sprints clear.
    y0=273.-(400-2*pi*(TRACK_RADIUS+.30))/4
    def verge_y(t):return y0-((TRACK_RADIUS+8*TRACK_LANE+2.33)**2-t*t)**.5
    for side,end in ((-1,43.916),(1,34.19)):
        def pos(t,j):
            start=187.597+.088*cos(t*.69)
            return TRACK_X+side*t,start+j*(verge_y(t)-start)
        def at(t,j,z):
            X,Y=pos(t,j)
            return X,Y,z
        def edge(a,b):
            line(*a,*b,.183,.143,.102,'BEBDB1')
        for i in range(24):
            a=24.39+(end-24.39)*i/24
            b=24.39+(end-24.39)*(i+1)/24
            path=[at(a,0,.127),at(b,0,.127),at(b,1,.127),at(a,1,.127)]
            face(path if side>0 else path[::-1],'yard_grass')
            for j in (0,1):edge(pos(a,j),pos(b,j))
        for t in (24.39,end):edge(pos(t,0),pos(t,1))
        for i,t in enumerate((29.22,33.83,38.52,42.156)):
            if t>end-1:break
            for j in ((.31,.74) if i>1 else (.48,)):
                a,b=pos(t,j)
                district_trees.append((a,b,.813+.091*sin(t*j),1 if i%2 else 3))
        n=round((end-24.39)/1.054)
        for k in range(n):
            t=24.39+(k+.5)*(end-24.39)/n
            for j in (0,1):
                a,b=pos(t,j)
                hedge(a,b+(.732 if j==0 else -.918),.643,.702,.403+.056*cos(t),2)
        if side>0:district_trees.append((*pos(32.84,.68),.727,3))
        else:
            for j in (2,8,14):
                district_trees.append((TRACK_X-40.13,187.95+j,.562,4))
    # The small-block path runs from the openings in the mesh right to the
    # white edge line. Use the same radius and centre as the curved lanes.
    group('运动区｜南弯 · 抵达跑道的灰砖引道')
    def end_y(t):
        return y0-sqrt((TRACK_RADIUS+8*TRACK_LANE+.062)**2-t*t)
    for i in range(54):
        a=-24.281+i*48.562/54
        b=-24.281+(i+1)*48.562/54
        face([(TRACK_X+a,183.951,.049),(TRACK_X+b,183.951,.049),
              (TRACK_X+b,end_y(b),.049),(TRACK_X+a,end_y(a),.049)],'paver_bond')
    slab(59.57,TRACK_X-24.281,184.116,187.391,.049,'paver_bond')
    slab(TRACK_X+24.281,139.407,184.116,187.391,.049,'paver_bond')
    # A narrow curb parallel to the drain. No raised lip on the approach axis.
    for x0,x1 in ((51.711,63.928),(66.864,COURT_ENTRY-1.39),(COURT_ENTRY+1.39,142.217)):
        box(.5*(x0+x1),184.334,.059,x1-x0,.181,.064,'8B8D86')
    for x in (60.57,76.2,99.19,118.85,137.872):drain(x,184.857)

    group('乒乓球场 ｜ 外廊树荫、步道与球场出入口')
    # Across the east gallery to the lane beside the basketball shelter.
    slab(51.485,146.691,106.921,112.794,.051,'side_lane')
    slab(63.817,146.691,112.795,118.152,.036,'stone')
    slab(72.093,121.47,80.61,106.922,.028,'tt_paving')
    for y in (107.176,112.537):
        box(98.92,y,.053,93.24,.084,.007,'C6C4BD')
    for x in range(55,146,4):box(x,109.87,.052,.024,5.292,.006,'929591')
    # Short gaps between beds line up with gates in the fence and the ends of the tables.
    for a,b in ((52.29,62.616),(68.16,COURT_ENTRY-3.2),(COURT_ENTRY+3.2,141.071)):
        bed_edge(a,b,112.996,115.861,.74)
        avenue(a+.26,b-.26,114.586,5.711,.706,1)
    for a,b in ((73.137,82.37),(85.526,100.64),(103.844,117.133),(122.895,138.915)):
        bed_edge(a,b,103.638,106.715,.741)
        avenue(a+.095,b-.095,105.176,4.877,.684,3)
    for x in (74.424,92.736,109.887,128.612,140.517):
        lantern(x,113.153,-pi/2)
        drain(x-1.03,112.376)
    for x in (83.94,102.228):
        # A small break in the hedge leaves a paved seating recess.
        slab(x-1.337,x+1.337,104.087,106.75,.087,'landing')
        courtyard_bench(x,105.593,1)
    bed_edge(72.024,74.477,78.828,102.347,.981)
    for k in range(5):
        y=81.097+k*4.643
        district_trees.append((73.166,y,.795+.073*sin(k),1 if k%2 else 3))
        for z in (-1.3,0,1.3):hedge(73.014,y+z,.683,.771,.517,2)
        if k in (1,2,3):
            box(74.186,y+1.115,1.182,.068,.09,1.604,'4D5552')
            box(74.213,y+1.115,1.528,.089,.924,1.059,'86443F')
            box(74.263,y+1.115,1.449,.022,.828,.774,'E6E5D5')
            for j in range(4):box(74.28,y+1.115,1.698-j*.153,.015,.645,.024,'778887')
    group('乒乓球场 ｜ 东端红框展板 · 菱格花边与修剪球灌')
    for j in range(6):
        x,y=122.171,82.133+3.716*j
        for side in (-1,1):
            box(x,y+side*.668,1.053,.107,.082,2.086,'934438')
            box(x,y+side*.668,.104,.275,.251,.125,'75726C')
        for z in (.59,1.898):
            box(x,y,z,.114,1.326,.068,'A74B40')
        for s in (-1,1):
            for h in range(3):
                t=.43*(h-1)
                for z in (.333,2.141):
                    for d in (-1,1):
                        rod((x,y+t+s*.199,z),(x,y+t,z+d*.194),.015,'9F5140',5)
        box(x,y,1.244,.091,1.274,1.239,'BD5545' if j%2 else 'E0D7C2')
        box(x-.052,y,1.692,.024,1.041,.108,'E7BD7C' if j%2 else 'A75449')
        for k in range(6):
            box(x-.056,y,1.511-.107*k,.015,.849 if k<5 else .518,.025,
                'DAB29B' if j%2 else '937C69')
        if j<5:hedge(122.287,y+1.858,.866,.824,.739,0)
    bed_edge(73.797,137.832,68.227,76.598,2.361)
    avenue(74.148,137.454,74.315,5.051,1.058,1)
    for k in range(12):district_trees.append((77.047+5.136*k,70.723,.749+.099*cos(k),3 if k%2 else 4))
    # A packed row of shade trees on the classroom side, with an open end walk.
    slab(74.714,122.01,76.684,80.587,.037,'tt_paving')
    # Tree pairs frame the entrance to the covered arcade on each square.
    for x,y in ((-62.765,69.939),(-62.765,80.681),(60.916,31.23),(60.916,42.32)):
        bed_edge(x-1.053,x+1.053,y-1.065,y+1.065,.835)
        district_trees.append((x,y,.996,8))
        for i in range(5):
            hedge(x+.596*cos(2*pi*i/5),y+.596*sin(2*pi*i/5),.38,.381,.325,3)
    # Continue the tree line at the dorm wall without blocking the end portal.
    for y in (219.1,224.29,229.48,234.67,239.11,257.3,262.06,266.82,271.58,276.34):
        # Set back the crowns as well as the trunks; the paired square
        # openings in the dormitory end walls remain clear at every storey.
        district_trees.append((28.474,y,.71+.043*sin(y),1))

    group('体育馆西 ｜ 二餐和超市之间的露天通道')
    # The east-facing doors have individual aprons. There is no roof or shared
    # volume across the centre line of either walk.
    slab(-64.13,-46.112,118.497,147.451,.031,'side_lane')
    slab(-68.455,-46.112,159.096,174.67,.031,'side_lane')
    slab(-122.613,-46.112,147.451,159.096,.027,'side_lane')
    slab(-57.413,-50.587,115.862,183.746,.041,'gym_paving')
    slab(-123.422,-46.112,150.612,155.926,.044,'gym_paving')
    for i in range(14):box(-121.6+4.64*i,153.269,.045,.017,5.27,.005,'91948E')
    for a,b in ((116.337,127.035),(133.913,150.512),(156.076,163.151),(170.604,183.516)):
        n=round((b-a)/4.31)
        for k in range(1,n):box(-54,a+(b-a)*k/n,.042,6.709,.019,.005,'93978F')
    # Continuous light concrete in the middle. The two raised, grey
    # forecourts stop either side of the crossing. Open the curb at the ramps.
    for a,b in ((116.71,150.413),(156.13,183.213)):
        box(-54,(a+b)/2,.041,.018,b-a,.006,'96978F')
        slab(-50.578,-46.119,a,b,.064,'side_pavers')
    for x,a,b,entry in ((-64.124,118.546,147.443,130.44),(-68.447,159.103,174.656,163.71)):
        slab(x,-57.61,a,b,.146,'tt_paving')
        for lo,hi in ((a,entry-2.825),(entry+2.825,b)):
            box(-57.593,(lo+hi)*.5,.105,.203,hi-lo,.145,'727875')
        face([(-57.614,entry-2.831,.149),(-56.394,entry-2.831,.043),
              (-56.394,entry+2.831,.043),(-57.614,entry+2.831,.149)],'side_lane')
        for i in range(1,round((b-a)/2.156)):
            box((x-57.64)*.5,a+i*2.156,.147,-57.64-x,.017,.005,'827E77')
        for i in range(1,int((-57.58-x)/2.041)+1):
            box(-57.58-i*2.041,(a+b)/2,.147,.016,b-a,.005,'86817A')
    for x,y in ((-54.81,124.53),(-52.899,142.194),(-54.731,169.398)):
        rod((x,y,.042),(x,y,.053),.421,'737574',24)
        rod((x,y,.054),(x,y,.058),.382,'90938F',24)
        for j in (-1,1):box(x+j*.261,y,.059,.046,.143,.006,'626460')
    # Keep the facades visible across the paved walk. The avenue of shade
    # trees and small lamps lies on the opposite side, by the gym.
    for a,b in ((124.871,127.451),(133.483,149.327),(157.227,161.13),(173.553,181.638)):
        bed_edge(-49.889,-46.306,a,b,.853)
        for j in range(round((b-a)/4.373)):
            u=a+(b-a)*(j+.5)/round((b-a)/4.373)
            district_trees.append((-47.827,u,.946+.054*sin(u),1 if j%3 else 3))
        for i in range(round((b-a)/1.067)):
            hedge(-49.135,a+.679+1.041*i,.599,.647,.443,2)
    for y in (121.243,140.938,161.357,177.225):
        x=-58.143
        lantern(x,y,0)
        # Back-to-back printed banners. Use simple school colours.
        for z in (2.226,3.511):box(x+.387,y,z,.88,.071,.049,'B4BDBA')
        box(x+.424,y,2.862,.702,.048,1.22,'CDA55A')
        for sign in (-1,1):
            v=y+sign*.028
            box(x+.424,v,2.885,.642,.014,1.034,'BCD5CF')
            box(x+.424,v+.009*sign,2.678,.528,.013,.294,'588683')
            box(x+.424,v+.019*sign,2.691,.296,.014,.388,'F7E0AF')
            box(x+.424,v+.024*sign,2.927,.417,.012,.079,'5E6C7B')
            for dx in (-.071,.071):box(x+.424+dx,v+.035*sign,2.757,.071,.011,.088,'737661')
            rod((x+.538,v+.015*sign,3.237),(x+.538,v+.031*sign,3.237),.098,'E1A656',14)
    for y in (127.512,147.781,159.963,170.364):drain(-57.102,y,pi/2)
    flush()


def plant_district():
    state=rng.getstate()
    rng.seed(861729)
    section('07G  校道 ｜ 运动区与东院的树列')
    for x,y,size,kind in district_trees:tree(x,y,size,kind,.129)
    for item in district_shrubs:plant_hedge(*item)
    rng.setstate(state)
