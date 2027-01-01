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

    group('立德楼 ｜ 连廊桥下的校道与步砖')
    # Different paving either side of the main building. The strip of
    # small warm blocks widens on the teaching side of the west crossing.
    slab(45.95,53.09,16.32,106.91,.012,'plaza_lane')
    for side in (-1,1):
        inner=51.506 if side<0 else 53.09
        for a,b in ((45.254,45.95),(inner,55.506)):
            slab(*sorted((side*a,side*b)),87.57,102.08,.029,'avenue_brick')
        for x in (45.91,inner+.038):
            box(side*x,94.825,.03,.104,14.51,.008,'C6C1B6')
        for y in (89.68,93.35,97.02):
            box(side*(inner+45.95)/2,y,.015,inner-46.13,.022,.004,'80837F')
        for y in (91.3,95.4):
            box(side*54.793,y,.032,1.327,.054,.006,'D9D2BF')
    slab(53.09,73.795,72.42,76.918,.038,'avenue_brick')
    slab(59.548,72.019,76.918,79.344,.035,'avenue_brick')
    slab(73.775,74.721,76.69,78.774,.039,'avenue_brick')
    # The main avenue bends gently towards the lamp standards by the
    # canteen. Construct the three adjoining ribbons from common stations.
    def join(a,b,t):return a+(b-a)*t
    edge0=(-55.506,-51.506,-45.95,-44.063)
    edge1=(-58.051,-55.60,-49.30,-46.112)
    def station(f,i):
        z0=(.029,.029,.012,.018)[i]
        z1=(.05,.041,.041,.062)[i]
        t=f*f*(3-2*f)
        return (join(edge0[i],edge1[i],t),join(102.08,116.34,f),join(z0,z1,f))
    for j in range(16):
        for i,mat in enumerate(('avenue_brick','gym_paving','avenue_brick')):
            face([station(j/16,i),station(j/16,i+1),station((j+1)/16,i+1),station((j+1)/16,i)],mat)
    slab(-64.094,-55.506,87.57,91.105,.092,'walk_stone')
    slab(-55.506,-53.09,78.41,87.57,.105,'walk_stone')
    # Freestanding announcement case to the south of the foot of the
    # stairs. The opaque panel and the stone feet line up with the verge.
    x=-54.527
    cy=85.582
    for y in (cy-1.127,cy+1.127):
        box(x,y,.636,.294,.362,1.162,'D5D6D1')
        box(x,y,.178,.369,.426,.159,'84857B')
    box(x,cy,1.476,.242,3.332,1.501,'AEB5B1')
    box(x,cy,2.262,.333,3.413,.114,'E6E6E2')
    for s in (-1,1):
        u=x+.134*s
        box(u,cy,1.463,.048,3.113,1.317,'5E7273')
        box(u+.029*s,cy,1.441,.017,3.012,1.187,'BBD2CF')
        box(u+.044*s,cy,1.924,.019,3.012,.215,'658EA5')
        for i in range(4):
            y=cy-.747*(i-1.5)
            box(u+.039*s,y,1.327,.017,.704,.879,'ECEAD9')
            box(u+.053*s,y,1.561,.016,.626,.306,('6A9495','AD916F','778EA3','92A279')[i])
            for j in range(4):
                box(u+.054*s,y,1.314-j*.084,.016,.597-j*.023,.026,'939997')
    box(-54.544,82.966,.569,.561,.579,.936,'465C55')
    box(-54.544,82.966,1.041,.621,.629,.086,'344441')
    box(-54.256,82.966,.889,.028,.381,.187,'282E2E')

    group('体育馆北 ｜ 东西向校道、转角与宿舍前林带')
    # The roadway follows the north wall and turns past the eastern dorm gate.
    slab(-41.904,33.72,201.58,208.245,.039,'gym_paving')
    slab(-44.162,33.89,198.92,201.58,.027,'side_lane')
    for x in (-39.34,29.34):
        slab(x-6.772,x+6.772,128.368,198.91,.032,'side_lane')
        slab(x-6.55,x+6.55,158.259,175.741,.05,'gym_paving')
        for i in (-2,-1,0,1,2):
            box(x,167+i*3.4,.052,12.765,.029,.007,'8D918C')
    # Small low beds either side of each north exit, no hedge in front of the doors.
    for a,b in north_beds:
        bed_edge(a,b,199.34,201.417,.597)
        for j in range(round((b-a)/1.05)):
            hedge(a+.68+j*1.009,200.181,.68,.667,.534,3)
    bed_edge(-41.137,25.227,208.49,215.426,2.424)
    avenue(-40.74,24.731,210.914,4.529,.989,1)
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
    # The former row used 68 independent shrub rotations at this point.
    # Reserve its slots so replanting the hall leaves distant courts intact.
    district_shrubs.extend([None]*68)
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
    # Track entrances connect across the entire gap between the school
    # road and lane eight. They stop short of the running surface.
    for y in TRACK_GATES:
        far=TRACK_X-46.995
        slab(right,far,y-2.082,y+2.082,.068,'track_gate_brick')
        for s in (-1,1):
            v=y+s*2.105
            box((right+far)/2,v,.061,far-right,.136,.047,'B19887')
        for x in (41.269,53.744):
            box(x,y,.063,.129,3.971,.034,'685851')
            for i in range(29):
                box(x,y+(i-14)*.134,.082,.123,.04,.009,'95877D')
    for a,b in outer_beds:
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
    # Keep the entrance to the dormitory open. Two narrow planted strips
    # shade the path behind the stands without covering the crosswalk.
    for a,b in ((235.526,243.331),(253.27,285.158)):
        bed_edge(41.703,44.848,a,b,1.097)
    for y in (236.797,241.65,254.796,260.81,267.611,275.38,281.207,283.85):
        district_trees.append((43.186+.127*sin(y),y,.712+.023*cos(y),1 if 250<y<271 else 3))
        for t in (-1,1):hedge(43.863,y+t*.657,.517,.615,.447)
    for a,b in ((216.785,241.125),(255.213,278.634)):
        bed_edge(25.958,29.666,a,b,1.127)
        for i in range(22):hedge(28.831,a+.624+1.048*i,.654,.677,.486,3)
    for y in (214.59,231.28,242.882,255.911,272.18,290.131,309.311,328.42):
        lantern(left-.507,y,0)
        drain(left+.348,y-1.827,pi/2)
    # Keep the concrete carriageway continuous. The painted bays occupy
    # the paved recess on its east side, between the kerb and clipped hedge.
    group('东院 ｜ 灰色步砖 · 路边白线与灯下车位')
    for a,b in ((210.096,228.402),(292.441,306.85),(310.765,336.349)):
        n=round((b-a)/2.612)
        slab(right+.032,43.246,a,b,.054,'gym_paving')
        box(right+.127,(a+b)/2,.056,.094,b-a,.009,'DFE0D7')
        for j in range(n+1):
            box(right+1.258,a+j*(b-a)/n,.057,2.324,.088,.009,'E6E6D8')
    for a,b in ((209.013,243.916),(252.384,286.47)):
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
        # Keep the wider crowns clear of the open side of the gallery.
        if k%2:district_trees.append((73.503,y,.678+.019*sin(k),1))
        else:district_trees.append((73.166,y,.795+.073*sin(k),3))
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
    # Stone apron, poured concrete and small warm bricks form three bands.
    # The two entrances are at different setbacks. The path crosses the
    # stone without a roof or a raised island between the buildings.
    kerb,brick=-55.60,-49.30
    axis=(kerb+brick)*.5
    slab(-64.131,-46.112,118.497,147.451,.031,'side_lane')
    slab(-68.455,-46.112,159.096,174.67,.031,'side_lane')
    slab(-122.613,-46.112,147.451,159.096,.027,'side_lane')
    slab(kerb,brick,116.34,178.694,.041,'gym_paving')
    slab(-123.422,-69.926,150.612,155.926,.044,'gym_paving')
    for i in range(12):box(-121.6+4.64*i,153.269,.045,.017,5.27,.005,'91948E')
    for a,b in ((116.34,150.51),(156.076,178.694)):
        n=round((b-a)/4.384)
        for k in range(1,n):box(axis,a+(b-a)*k/n,.042,brick-kerb-.037,.017,.005,'8D918D')
        box(axis,(a+b)/2,.042,.022,b-a,.005,'81857F')
    # The shop-side edge is low enough to cross at any point.
    def terrace(x0,y0,y1):
        slab(x0,kerb,y0,y1,.154,'walk_stone')
        n=round((y1-y0)/.914)
        for k in range(n):
            y=y0+(k+.5)*(y1-y0)/n
            box(kerb-.091,y,.099,.182,(y1-y0)/n-.012,.128,
                ('71736B','777972','767670','787872')[k%4])
            box(kerb-.277,y,.155,.184,(y1-y0)/n-.009,.006,'89857C')
    terrace(-57.473,118.493,122.273)
    terrace(-64.137,122.273,147.451)
    terrace(-68.465,147.451,178.694)
    def ribbon(a,b,c,d,y0,y1,za,zb,mat):
        face([(a,y0,za),(b,y0,za),(d,y1,zb),(c,y1,zb)],mat)
    # Match the height at each end of the approach, including the two
    # exposed side faces of the tapered stone margins.
    apron=[(-58.051,116.34,.05),(kerb,116.34,.041),
           (kerb,118.493,.154),(-57.473,118.493,.154)]
    face(apron,'walk_stone')
    for u,v in ((apron[1],apron[2]),(apron[3],apron[0])):
        face([(*u[:2],.008),(*v[:2],.008),v,u],'89857C')
    ribbon(-68.465,kerb,-68.465,-56.687,178.694,181.873,.154,.042,'walk_stone')
    for u,v in (((kerb,178.694,.154),(-56.687,181.873,.042)),
                ((-68.465,181.873,.042),(-68.465,178.694,.154))):
        face([(*u[:2],.008),(*v[:2],.008),v,u],'89857C')
    # The shop side follows the existing terrace, then the brick edge
    # sweeps toward the gym to leave room for the dormitory wall planting.
    # Carry each joint, border and surface through the same stations.
    west,return_x=-54.465,-41.904
    verge=-45.36
    turn=((178.694,kerb,brick,.041,.062),(181.873,-56.687,-49.14,.041,.062),
          (187.921,-55.106,-48.44,.045,.062),(191.754,west,-48.105,.045,.062),
          (197.64,west,-48.105,.045,.062),(198.92,west,-48.105,.045,.045))
    for (a,x,y,h,t),(b,u,v,k,s) in zip(turn,turn[1:]):
        ribbon(x,y,u,v,a,b,h,k,'gym_paving')
        ribbon(y,return_x,v,return_x,a,b,t,s,'avenue_brick')
        ribbon((x+y)/2-.011,(x+y)/2+.011,(u+v)/2-.011,(u+v)/2+.011,
               a,b,h+.003,k+.003,'81857F')
        ribbon(y,y+.186,v,v+.186,a,b,t+.0085,s+.0085,'BBB4A8')
        if b<198.92:box((u+v)/2,b,k+.001,v-u-.037,.018,.005,'8D918D')
    # A flush T junction joins the north road. One continuous, undivided
    # stretch of concrete passes the two staggered dormitory doorways.
    ribbon(west,return_x,west,return_x,198.92,201.58,.045,.039,'gym_paving')
    slab(west,return_x,201.58,208.245,.039,'gym_paving')
    ribbon(west,return_x,west,return_x,208.245,211.82,.039,.045,'gym_paving')
    slab(west,-41.48,211.82,279.55,.045,'gym_paving')
    for x in (-50.654,-45.987):
        box(x,204.913,.040,.019,6.296,.005,'888983')
    for y in (201.725,208.107):
        box(-41.159,y,.04,1.556,.117,.006,'B6B5AC')
    # Set the four planting beds back from the assembly markings.
    # Round the ends so both porches can open onto the full width.
    for x0,x1,lo,hi,side in gable_beds:
        bed_edge(x0,x1,lo,hi,1.098)
        for j in (1,2):
            y=lo+(hi-lo)*j/3
            lantern((x0+x1)/2+side*.654,y,0 if side==1 else pi)
    for a,b in ((211.82,220.41),(231.417,242.637),(253.672,279.51)):
        n=round((b-a)/4.15)
        box(-48.,(a+b)/2,.046,.02,b-a,.005,'858884')
        for k in range(n):
            y=a+(b-a)*(k+.5)/n
            left=west if y<241.46 or y>=258.61 else -52.107
            right=return_x if y<216.73 or 233.86<=y<262.32 else -43.997
            box((left+right)/2,y,.046,right-left-.039,.018,.006,'848885')
    for y in (218.74,233.024,241.623,255.08,267.35):
        drain(-51.65,y,pi/2)
        drain(-44.376,y,pi/2)
    y0,y1=150.612,155.926
    a,b=-69.926,-68.465
    face([(a,y0,.044),(b,y0,.154),(b,y1,.154),(a,y1,.044)],'walk_stone')
    for y in (y0,y1):
        face([(a,y,.025),(b,y,.025),(b,y,.154),(a,y,.044)][::1 if y==y0 else -1],'7C7970')
    # A pale border frames the street-facing shopfronts, set into the walk.
    for x,centre,w in ((-61.418,130.515,15.866),(-66.286,163.714,8.123)):
        slab(x,x+.213,centre-w*.5,centre+w*.5,.159,'B4AEA2')
        for s in (-1,1):
            y=centre+s*w*.5
            slab(x,x+1.537,y-.104,y+.104,.16,'B4AEA2')
    # Keep the full width of brick walk coming off the S bend, then
    # widen it toward the gym. The cross paths meet it without a step.
    path=-46.112
    ribbon(brick,path,brick,verge,116.34,122.64,.062,.062,'avenue_brick')
    slab(brick,verge,122.64,178.694,.062,'avenue_brick')
    # Follow the same stations along the eastern edge of the S curve.
    approach=[station(j/16,3) for j in range(12,17)]
    approach.append((verge,122.64,.062))
    corner=[(-43.,join(gym_edge(-43)-.52,gym_edge(-43)+7.65,i/4),.014) for i in range(5)]
    corner.append((return_x,122.64,.062))
    for j in range(5):
        face([approach[j],corner[j],corner[j+1],approach[j+1]],'gym_paving')
    for a,b in ((122.64,158.259),(175.741,178.694)):
        slab(verge,return_x,a,b,.062,'avenue_brick')
    # Low, flush stone edge. Break both borders at the two broad
    # crossings and the west doors, including the former tree-pit sites.
    for a,b in ((116.34,128.368),(132.814,150.612),(155.926,158.259),(175.741,178.694)):
        box(brick+.093,(a+b)*.5,.055,.186,b-a,.031,'BBB4A8')
    for a,b in ((122.64,128.368),(132.814,150.612),(175.741,197.64)):
        box(verge-.078,(a+b)*.5,.057,.156,b-a,.023,'BDB7AD')
    for x,y in ((-53.221,124.53),(-52.018,142.194),(-52.731,129.884),(-51.91,130.935)):
        rod((x,y,.042),(x,y,.053),.421,'70716F',36)
        rod((x,y,.053),(x,y,.057),.382,'93958D',36)
        for j in range(-4,5):
            box(x+j*.073,y,.058,.017,2*sqrt(.357**2-(j*.073)**2),.006,'787D78')
        for j in (-1,1):box(x+j*.253,y,.061,.038,.143,.006,'414747')
    # The trees now share three recessed beds along the building-side
    # hedge. Their root offsets are measured from the edge of the walk.
    beds=((123.44,128.06,.94), (133.20,147.51,1.08), (176.50,199.32,1.18))
    for lo,hi,r in beds:
        bed_edge(verge,return_x,lo,hi,r)
    groups=((0,125.83,1.94,.716),(1,136.47,2.214,.592),(1,143.82,2.194,.646),
            (2,179.66,2.101,.688),(2,187.47,2.13,.789),(2,195.64,2.193,.636))
    for j,(idx,y,offset,size) in enumerate(groups):
        x=verge+offset
        lo,hi,r=beds[idx]
        assert lo+1.82<y<hi-1.82 and verge+1.8<x<return_x-1.2
        district_trees.append((x,y,size,1 if j%3 else 3))
        # Vary the depth and leave the whitewashed bases visible.
        for k in range(8):
            t=(k+.5)*pi/4
            hedge(x+1.04*cos(t),y+1.18*sin(t),.486,.521,.279+.068*cos(t*3),3 if k%3 else 2)
    # A level service bay next to the last southern bed, away from the
    # entrance and cross path. Bin fronts face the pedestrian lane.
    slab(verge,return_x,147.51,150.34,.077,'walk_stone')
    for i,col in enumerate(('3C6351','465A6D')):
        u=verge+1.178
        y=148.516+i*.798
        box(u,y,.589,.548,.598,.916,col)
        box(u,y,1.068,.593,.644,.091,col)
        box(u-.279,y,.737,.024,.327,.194,'DCD9C6')
        for k in (-1,1):rod((u-.12,y+k*.308,.188),(u-.12,y+k*.344,.188),.108,'363A39',12)
    for y in (183.84,197.91):lantern(verge+.828,y,pi)
    for y in (121.243,140.938,161.357,177.225):
        x=-56.62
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
    for y in (127.512,147.781,159.963,170.364):drain(-55.289,y,pi/2)
    # A short stainless rail at each end of the single shop step.
    for s in (-1,1):
        y=163.714+s*2.942
        for x in (-68.012,-67.27,-66.559):
            rod((x,y,.278),(x,y,1.172),.033,'969A96',10)
            rod((x,y,.281),(x,y,.299),.096,'696F71',10)
        for z in (.563,.782,1.172):
            rod((-68.012,y,z),(-66.539,y,z),.033 if z>1 else .019,'B5BBB8',10)
    flush()
    group('桥头林带 ｜ 西侧转角和两侧柱廊前庭')
    # The corner is filled with shrubs, but a clear footpath turns at its
    # north end, underneath the separate teaching-to-canteen gallery.
    bed_edge(-64.018,-55.576,95.852,106.56,1.851)
    for i in range(9):
        hedge(-56.392,97.021+i*1.031,.769,.664,.617,3)
    for j in range(6):
        for y in (96.616,105.763):hedge(-57.759-j*1.029,y,.746,.694,.58)
    for x,y,k,r in ((-59.76,99.94,1,.932),(-61.39,103.231,3,.854),(-57.598,102.57,8,.828)):
        district_trees.append((x,y,r,k))
    for sign in (-1,1):
        for lo,hi in ((75.103,90.716),(95.981,102.86)):
            # Shorten only the west return: the first curved course of
            # brick starts at 102.08, just past the bridge.
            count=round(hi-lo)-1
            bend=sign<0 and lo>95
            if bend:hi=101.94
            bed_edge(*sorted((sign*40.872,sign*45.139)),lo,hi,.882)
            for j in range(count):
                y=lo+.844+j*.852 if bend else lo+.96+j
                hedge(sign*44.445,y,.633,.682,.483,3)
            n=round((hi-lo)/5.)
            for j in range(n):
                district_trees.append((sign*43.138,lo+(hi-lo)*(j+.5)/n,.765 if j%2==0 else .684,8 if j%2 else 3))
    # At the south end of the apron the hedge sweeps into the path toward
    # the west block. The pedestrian way beside it remains free of trunks.
    bed_edge(-63.922,-57.478,112.855,122.271,2.57)
    for j in range(6):
        hedge(-58.329,115.076+.859*j,.711,.614,.58,3)
    for side in (-1,1):
        for j in range(4):
            t=(j+.5)*pi/8
            hedge(-60.044+1.742*cos(t),117.563+side*(2.342+1.612*sin(t)),.71,.679,.616,3)
        for j in range(3):
            hedge(-60.329-j*1.036,117.563+side*3.987,.694,.633,.613,3)
    for x,y in ((-60.471,116.037),(-61.076,119.541)):
        district_trees.append((x,y,.804,1))
    # Small-panel lamp and long slender mast just outside the curve.
    x,y=-58.326,116.793
    rod((x,y,.129),(x,y,5.382),.063,'D7D7D0',10)
    rod((x,y,4.91),(x+.93,y,4.629),.035,'BFC0B4')
    box(x+.987,y,4.617,.691,.243,.085,'CFCFC7')
    box(x+1.002,y,4.56,.57,.207,.029,'lamp_cool')
    luminaire('桥头 · 小路灯',x+1.002,y,4.457,10.46,1.304,(1.,.873,.627),-1)
    for j in range(-3,4):
        box(x,y+j*.147,5.507+.053*j,.794,.146,.041,'364754')
        for i in (-1,1):box(x+i*.407,y+j*.147,5.507+.053*j,.021,.146,.062,'C9C9BF')
    # Continue the standard white fence-side stop line towards the steps.
    for y in (89.394,97.683):
        box(-53.498,y,.033,3.885,.129,.005,'C5BEAC')
    flush()
    sports_verges(bed_edge,slab)


def plant_district():
    state=rng.getstate()
    rng.seed(861729)
    section('07G  校道 ｜ 运动区与东院的树列')
    for x,y,size,kind in district_trees:tree(x,y,size,kind,.129)
    for item in district_shrubs:
        if item is None:rng.random()
        else:plant_hedge(*item)
    rng.setstate(state)
