"""校道近景。方塔侧小花园和立德楼转角的两块题字景石。"""


def garden_stone(x,y,angle,word,vertical=False):
    # Local X runs along the face, local Y into the stone. The letter outlines
    # and the flat bearing facet share the same small backward inclination.
    group('景石 · '+word+' ｜ 园路内侧')
    c,s=cos(angle),sin(angle)
    if vertical:
        contour=[(-1.09,.098),(-1.18,.958),(-.881,1.925),(-.793,2.747),
                 (-.478,3.095),(.208,3.229),(.682,3.035),(.791,2.492),
                 (.769,1.824),(1.125,.847),(1.197,.098)]
        mat='wheat_stone'
    else:
        contour=[(-2.07,.098),(-2.018,.736),(-1.772,1.126),(-1.215,1.574),
                 (-.69,1.748),(.367,1.634),(.972,1.571),(1.596,1.356),
                 (1.893,.92),(2.193,.394),(2.067,.098)]
        mat='rose_stone'
    lean=.148
    def pt(u,z,depth):
        v=z*lean+depth
        return x+c*u-s*v,y+s*u+c*v,z
    front=[pt(u,z,0) for u,z in contour]
    face(front[::-1],mat)
    noise=random.Random(256+int(vertical))
    for depth,w,h,slant in ((.316,1.085,1.019,.093),(.986,.943,.948,.151),
                            (1.496,.587,.767,-.239)):
        back=[pt(u*w+slant+noise.uniform(-.095,.095),z*h+noise.uniform(-.067,.067),
                 depth+noise.uniform(-.103,.103)) for u,z in contour]
        for i in range(len(front)):
            face([front[i-1],front[i],back[i]],mat)
            face([front[i-1],back[i],back[i-1]],mat)
        front=back
    face(front,mat)
    legends=[(word[0],2.574,.663),(word[1],1.789,.683)] if vertical else [(word,1.025,.789)]
    for inscription,z,height in legends:
        letters=textmesh(inscription,*pt(0,z,-.018),.683 if vertical else 1.785,
                         height,'922524','STXINGKA.TTF',depth=.009,angle=angle)
        letters.rotation_euler.x=pi/2-math.atan(lean)


def south_approach():
    group('教学楼 ｜ 方塔下的浅台阶、草坪与花岗岩缘石')
    mid=.3725
    # The walk fans out to the main alley. These paired beds stop well short
    # of the lower step, leaving the original court and tower entrances open.
    box(-61.254,mid,.021,10.035,4.879,.042,'paver_bond')
    for side in (-1,1):
        box(-61.253,mid+side*2.37,.044,10.033,.127,.009,'BFBAB1')
        for j in range(3):
            box(-65.872+j*.358,mid+side*1.17,.046,.032,2.34,.008,'8F8E83')
        rim=[(-68.036,3.736),(-67.932,3.151),(-67.256,2.757),(-60.246,2.757),
             (-59.591,2.882),(-58.993,3.242),(-58.621,3.797),(-58.519,4.522),
             (-58.519,11.101),(-58.777,11.812),(-59.542,12.153),(-67.473,12.153),
             (-68.036,11.674)]
        def fit(v):
            # The north tower projects further into this forecourt. Leave
            # a strip of plain paving around the foot of its white wall.
            return v if side<0 or v<4.522 else 4.522+(v-4.522)*.603
        points=[(u,mid+side*fit(v)) for u,v in rim]
        face([(u,v,.147) for u,v in points[::side]],'grass')
        for i,(u,v) in enumerate(points):
            a,b=points[i-1]
            line(a,b,u,v,.169,.179,.092,'B9B6AD')
            n=max(1,round(hypot(u-a,v-b)/1.085))
            for j in range(n):
                t=(j+.5)/n
                box(a+(u-a)*t,b+(v-b)*t,.182,.015,.147,.004,'838481',atan2(v-b,u-a))
            rod((u,v,.009),(u,v,.182),.084,'B9B6AD')
    garden_stone(-62.786,-5.063,2.023,'诚朴')
    garden_stone(41.268,65.938,.768,'责任',True)


def plant_edges():
    state=rng.getstate()
    rng.seed(90257)
    for side in (-1,1):
        def Y(t):return .3725+side*t
        for i in range(10 if side<0 else 7):
            v=3.344+.891*i
            plant_hedge(-59.17-.87*max(0,4.379-v),Y(v),.478,0,.431,.362,.57)
        for j in range(8):
            plant_hedge(-66.222+j*.858,Y(3.311),.413,2,.524,.314,.393)
        for j in range(7 if side<0 else 5):
            plant_hedge(-67.304,Y(4.346+j*1.134),.569,3,.542,.449,.689)
        for u,v,k,size in [(-66.18,10.207,1,.765),(-61.353,10.323,0,.743),(-66.323,5.556,3,.592)]:
            tree(u,Y(v-2.79 if side>0 and v>9 else v),size if side<0 else size*.852,k,.135)
        for u,v in [(-60.996,9.399),(-61.93,9.551),(-65.828,10.769),(-65.23,9.317)]:
            plant_hedge(u,Y(v-2.545 if side>0 else v),.615,2,.742,.565,.781)
        if side>0:
            for j in range(9):
                a=j*pi/8
                plant_hedge(-63.314+1.659*cos(a),Y(5.882+.956*sin(a)),.659,1,.492,.46,.565)
            tree(-63.284,Y(5.899),.398,1,.141)
    # Stagger two lines on opposite sides of the open western railing.
    for j in range(28):
        tree(-155.81+.325*sin(j),-30.55+j*5.179,.92+.223*sin(2.46*j),5,.06)
    for j in range(62):
        plant_hedge(-151.605,-32.551+j*2.367,.554,2,.613,.538,1.212)
    # Layered verge beyond the eastern wall. Keep the road and its
    # shoulder clear even through gaps in the inner school planting.
    for j in range(58):
        y=42.12+5.672*j
        tree(166.67+.857*sin(1.37*j),y,1.045+.208*cos(2.37*j),1 if j%5 else 3,.057)
        tree(200.336+.93*sin(j),y+1.836,1.24+.315*cos(j*1.711),0 if j%3 else 1,.023)
    rng.setstate(state)


south_approach()
