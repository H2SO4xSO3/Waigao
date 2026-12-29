"""卓越广场。校门内为横向水泥路。南侧景石随路缘，北端草坪绕旗台打开。"""
def front_edge(x):
    return 12.42+.091*(x-17.4)
def approach_edge(y):
    if y<=12.42:return 17.4
    if y<20.62:return 17.4-sqrt(max(0.,8.2**2-(y-20.62)**2))
    if y>46.0:return sqrt(max(0.,16.7**2-(min(y,58.5)-59.937)**2))
    return 9.2
def lawn_outline():
    # Clockwise east outline. Mirror the same coordinates for the other side.
    P=[]
    for j in range(25):
        a=pi*(j/24)*.5
        P.append((17.4-8.2*sin(a),20.62-8.2*cos(a)))
    P.append((9.2,46.))
    for j in range(1,31):
        y=46.+(58.5-46.)*j/30
        P.append((approach_edge(y),y))
    for j in range(17):
        a=pi*j/32
        P.append((41.11+4.69*sin(a),53.81+4.69*cos(a)))
    for j in range(17):
        a=pi*j/32
        P.append((40.66+5.14*cos(a),front_edge(40.66)+5.14-5.14*sin(a)))
    return P

def plaza():
    group('卓越广场 ｜ 中轴石材步道与环形收口')
    box(0,38.19,.026,34.98,51.54,.055,'walk')
    for i in range(-5,6):box(i*3.044,38.19,.056,.061,51.54,.008,'ECE2D2')
    for j in range(18):box(0,12.52+3.009*j,.057,34.95,.072,.01,'F1E6D8')
    for y in (20.897,32.011,44.225,58.542):
        half=9.17 if y<54 else 17.458
        for off,col in [(-.284,'A39889'),(-.151,ivory),(0,'B4AAA0'),(.151,ivory),(.284,'A39889')]:
            box(0,y+off,.067,half*2,.121,.009,col)
    for s in [-1,1]:
        # The continuous narrow granite edging follows all four lawn boundaries.
        group(('东' if s>0 else '西')+'草坪 ｜ 圆角花岗岩路缘与旗台弧口')
        P=lawn_outline()
        face([(s*x,y,.167) for x,y in P][::-s],'grass')
        for j,(x,y) in enumerate(P):
            X,Y=P[(j+1)%len(P)]
            line(s*x,y,s*X,Y,.155,.168,.089,'B4B2A8')
            line(s*x,y,s*X,Y,.156,.024,.166,'CAC5B8')
        for y in [13.05,21.1,32.8,44.35,53.4]:
            x=s*(approach_edge(y)+(.966 if y<15 else .698))
            box(x,y,.297,.388,.388,.307,'A39D92')
            box(x,y,1.421,.273,.277,2.058,'E9EAE1')
            for side in [-1,1]:
                box(x+.14*side,y,1.427,.021,.271,2.156,'B6C1BC')
            for z in (.68,1.069,1.46,1.85,2.239,2.435):
                box(x,y,z,.306,.306,.028,'99A19D')
            luminaire('卓越广场 · 步道灯',x,y,2.488,9.72,1.674)
            for z,w,h,col in [(2.50,.365,.134,'B5B4AA'),(2.601,.529,.084,'lamp_warm'),(2.673,.722,.067,'E5E7E2')]:
                box(x,y,z,w,w,h,col)
        for y in (16.83,30.48,44.13,55.24):
            x=s*44.98
            rod((x,y,.138),(x,y,5.73),.073,'F6F3E8',10)
            rod((x,y,5.7),(x+s*.32,y,6.117),.062,al)
            rod((x+s*.32,y,6.117),(x+s*.81,y,6.26),.066,al)
            box(x+s*1.12,y,6.246,.756,.312,.159,'386A9B')
            box(x+s*1.126,y,6.165,.622,.24,.063,'lamp_cool')
            luminaire('广场 · 侧路灯',x+s*1.126,y,6.044,14.1,1.72,(.893,.926,1.),-1)
        x=s*17.621
        y=61.56
        rod((x,y,0),(x,y,5.212),.117,'7E775D',12)
        for i in range(8):
            a=pi*i/4
            dx=.418*cos(a);dy=.418*sin(a)
            rod((x,y,3.831),(x+dx,y+dy,4.663),.037,'C3AF7D')
            rod((x+dx,y+dy,4.663),(x+dx,y+dy,5.949),.044,'D6CEAD')
            rod((x+dx,y+dy,5.949),(x,y,6.672),.034,'BCA164')
        rod((x,y,4.573),(x,y,6.05),.185,'lamp_warm',12)
        luminaire('广场 · 花灯',x,y,5.13,13.7,1.79)
        for u in (13.7,31.5):
            luminaire('立德楼 · 外墙投光',s*u,55.15,3.619,56.,1.085,(1.,.842,.658),1)
        luminaire('立德楼 · 檐口照明',s*18.55,66.23,29.1,34.,1.347,(1.,.853,.723),1)
        # Return beds keep a clear strip in front of the building and a cross street
        # between y=58.5 and y=63.5; the narrow parts are set back from the ramps.
        ramp_bed(s)
        for x,y,w,d in [(33.73,66.02,18.22,4.97)]:
            box(x*s,y,.070,w+.162,d+.162,.14,'B7B8AE')
            box(x*s,y,.123,w,d,.054,'grass')
        # Flat-topped trimmed trees in gray planters flank the foot of the steps.
        X=s*7.991;Y=64.683
        for z,r,h,k in [(.136,1.017,.19,'797F82'),(.528,.949,.674,'8A9193'),(.916,1.046,.139,'B8B9B4'),(.989,.908,.019,'685D4C')]:
            rod((X,Y,z-h*.5),(X,Y,z+h*.5),r,k,24)
    flush()
plaza()

def front_detail():
    group('主楼 · 窗间机组与百叶格栅')
    for x,z in [(-32.75,21.67),(-17.16,20.02),(-14.04,19.96),(13.7,19.96),(22.56,21.41),(32.6,21.3)]:
        y=73.45 if abs(x)>10 else 74.018
        box(x,y,z,1.026,.52,.708,'D2D1C7')
        rod((x-.113,y-.257,z),(x-.113,y-.298,z),.284,'5C6165',20)
        for j in range(-4,5):
            w=2*sqrt(.27**2-(j*.052)**2)
            box(x-.113,y-.313,z+j*.052,w,.018,.021,'ACAFAD')
        box(x+.3,y-.247,z,.158,.036,.48,'B5B6B1')
        for s in [-1,1]:
            box(x+.361*s,y+.122,z-.39,.048,1.012,.075,'6C7476')
    for z in [8.98,13.01,17.06,21.14]:
        for x in [-6.4,0,6.4]:
            for j in range(9):
                box(x+(j-4)*.671,74.413,z+.44,.041,.071,.888,'484F59')
            for j in [0,.545,.888]:
                box(x,74.398,z+j,5.68,.05,.041,'3C4955')
    flush()
front_detail()

