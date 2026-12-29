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
        rod(p(0,.201),p(0,1.196),.089,'8D9492',8)
        rod(p(0,1.193),p(0,4.123),.057,'A8ACAA',8)
        for j in range(6):
            def arm(k):
                t=pi*.5*k/6
                return p(.656*(1-cos(t)),4.123+.673*sin(t))
            rod(arm(j),arm(j+1),.05,'ABB1AE',8)
        rod(p(.652,4.796),p(1.057,4.796),.049,'AFB3B1',8)
        box(*p(1.134,4.787),.687,.244,.107,'657276',a)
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
    # Return the west and east corners of the broad paved path.
    for y in (201.725,208.107):
        box(-8.09,y,.04,64.686,.117,.006,'B6B5AC')
    for k in range(15):
        box(-41.32+k*4.667,204.95,.04,.019,6.296,.005,'888983')

    group('东院 ｜ 看台后校道、门前树池和田径场林带')
    slab(25.514,35.81,208.245,335.34,.039,'side_lane')
    slab(33.72,46.493,198.944,208.245,.025,'side_lane')
    slab(35.81,46.492,208.245,235.023,.042,'side_lane')
    slab(35.81,46.492,285.74,338.9,.043,'side_lane')
    # Straight, unobstructed 6.15 m lane. Portico and podium share a
    # widened forecourt. Seams in the surface stop at the street junction.
    slab(27.472,33.623,208.246,334.86,.047,'gym_paving')
    for y in range(213,334,5):
        if abs(y-248.15)<4:continue
        box(30.547,y,.048,6.11,.017,.005,'8F938D')
    slab(25.342,35.816,243.916,252.384,.06,'side_lane')
    for k in range(6):box(30.637,244.568+k*1.398,.061,9.842,.018,.003,'9A9C91')
    for a,b in ((210.31,232.573),(288.12,306.72),(310.661,336.38)):
        bed_edge(34.134,43.815,a,b,1.964)
        n=round((b-a)/4.)
        for i in range(n):
            y=a+(i+.5)*(b-a)/n
            district_trees.append((36.595+.523*cos(i),y,.928+.172*sin(i),1 if i%3 else 0))
            district_trees.append((41.38,y+.641,.953 if i%2 else .71,3 if i%3 else 4))
        for k in range(round((b-a)/1.163)):
            y=a+.967+k*1.122
            hedge(35.192,y,.582,.782,.462)
            hedge(42.018,y,.788,.89,.655,3)
    for y in (235.109,241.65,254.796,260.81,267.611,275.38,281.807,285.47):
        # One pit per trunk on the stadium side, outside the dorm portico.
        bed_edge(33.524,35.63,y-1.185,y+1.185,.398)
        district_trees.append((34.287,y,.701+.027*cos(y),4 if 250<y<271 else 3))
        for t in (-1,1):hedge(34.496,y+t*.657,.49,.477,.307)
    for a,b in ((216.785,241.125),(255.213,278.634)):
        bed_edge(25.958,27.306,a,b,.586)
        for i in range(22):hedge(26.647,a+.624+1.048*i,.459,.677,.486,3)
    for y in (214.59,231.28,242.882,255.911,272.18,290.131,309.311,328.42):
        lantern(33.897,y,pi)
        drain(33.452,y-1.827,pi/2)

    group('乒乓球场 ｜ 外廊树荫、步道与球场出入口')
    # Across the east gallery to the lane beside the basketball shelter.
    slab(51.485,146.691,106.921,112.794,.051,'side_lane')
    slab(63.817,146.691,112.795,118.152,.036,'stone')
    slab(72.093,121.47,80.61,106.922,.028,'tt_paving')
    for y in (107.176,112.537):
        box(98.92,y,.053,93.24,.084,.007,'C6C4BD')
    for x in range(55,146,4):box(x,109.87,.052,.024,5.292,.006,'929591')
    # Short gaps between beds line up with gates in the fence and the ends of the tables.
    for a,b in ((52.29,62.616),(68.16,110.183),(116.593,141.071)):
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
    flush()


def plant_district():
    state=rng.getstate()
    rng.seed(861729)
    section('07G  校道 ｜ 运动区与东院的树列')
    for x,y,size,kind in district_trees:tree(x,y,size,kind,.129)
    for item in district_shrubs:plant_hedge(*item)
    rng.setstate(state)
