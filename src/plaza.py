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

def square_marker():
    # One blade at the turn into the main walk. The layout is taken from
    # ground-level photos. Keep the inset lettering separate and editable.
    group('卓越广场 ｜ 酒红色导视立牌')
    x,y,angle=11.538,16.634,-.395
    c,s=cos(angle),sin(angle)
    def point(u,v,z):return (x+c*u-s*v,y+s*u+c*v,z)
    def block(u,v,z,w,d,h,key):
        box(*point(u,v,z),w,d,h,key,angle)
    def plaque(shape,front,back,material):
        face([point(u,front,z) for u,z in shape],material)
        face([point(u,back,z) for u,z in reversed(shape)],material)
        for a,b in zip(shape,shape[1:]+shape[:1]):
            face([point(a[0],front,a[1]),point(a[0],back,a[1]),
                  point(b[0],back,b[1]),point(b[0],front,b[1])],material)
    block(0,0,.219,1.017,.409,.123,'A29C92')
    block(0,0,.301,.923,.246,.068,'433333')
    plaque([(-.442,.32),(.423,.32),(.423,2.479),(.332,2.557),
            (-.128,2.681),(-.442,2.499)],-.089,.094,'66332C')
    plaque([(-.189,.36),(.463,.36),(.543,.437),(.543,2.198),
            (.48,2.232),(-.095,2.101),(-.189,2.018)],-.131,-.084,'C3D4D6')
    plaque([(-.177,.391),(.437,.391),(.521,.459),(.521,2.195),
            (.45,2.203),(-.081,2.082),(-.177,2.004)],-.151,-.131,'EEF0E8')
    def lettering(body,u,v,z,w,h,key,ft='simhei.ttf',extrude=.007):
        textmesh(body,*point(u,v,z),w,h,key,ft,depth=extrude,angle=angle)
    lettering('卓\n越\n广\n场',.222,-.165,1.274,.316,1.335,'512F28','STXINGKA.TTF')
    lettering('拒\n绝\n平\n庸\n\n追\n求\n卓\n越',-.31,-.101,1.269,.093,1.294,'E8E3CB')
    # A small blue-and-white roundel with an open book and a bird in flight.
    for k,r,m in ((-.111,.384,'D5DAD6'),(-.139,.354,'223E69'),
                  (-.164,.259,'F0F0E8'),(-.175,.241,'305485')):
        rod(point(-.128,k+.033,2.472),point(-.128,k,2.472),r,m,40)
    for a in range(20):
        phi=a*pi/10
        u,z=-.128+.302*cos(phi),2.472+.302*sin(phi)
        rod(point(u,-.142,z),point(u,-.153,z),.012,'DFE2D7',6)
    for a in (-1,1):
        face([point(-.128+a*u,-.185,2.472+z)
              for u,z in ((0,-.139),(.164,-.096),(.174,-.058),(.087,-.062),(0,-.099))],'F1F1E9')
        face([point(-.128+a*u,-.188,2.472+z)
              for u,z in ((0,-.062),(.068,.047),(.19,.081),(.101,.079),(.046,.113),(0,.019))],'F1F1E9')
    flush()
square_marker()


def lawn_display():
    # A panel on the west lawn, seen with the teaching towers and the bridge
    # in the background. The frame, cutouts and type remain individual meshes.
    x,y,angle=-35.676,51.732,.498
    c,s=cos(angle),sin(angle)
    def p(u,v,z):
        return x+u*c-v*s,y+u*s+v*c,z
    def block(u,v,z,w,d,h,key):
        box(*p(u,v,z),w,d,h,key,angle)
    def relief(shape,front,back,key):
        face([p(u,front,z) for u,z in shape],key)
        face([p(u,back,z) for u,z in reversed(shape)],key)
        for a,b in zip(shape,shape[1:]+shape[:1]):
            face([p(a[0],front,a[1]),p(a[0],back,a[1]),
                  p(b[0],back,b[1]),p(b[0],front,b[1])],key)

    group('西草坪 ｜ 蓝色展牌 · 白鸽和弧形边饰')
    block(0,0,.223,5.26,.693,.119,'918F87')
    block(0,0,.344,5.15,.525,.182,'1C4164')
    block(-.917,0,1.438,3.24,.29,2.109,'1A5283')
    block(-.917,-.155,1.445,3.026,.051,1.874,'E9E6DA')
    block(-.917,-.184,1.445,2.899,.014,1.738,'EFEFEA')
    # Swept blue neck with an open centre. Keep a real gap to the sky.
    path=[]
    def sweep(A,B,C,D):
        for i in range(17):
            if path and not i:continue
            t=i/16;u=1-t
            path.append(tuple(a*u**3+3*b*u*u*t+3*c*u*t*t+d*t**3 for a,b,c,d in zip(A,B,C,D)))
    sweep((.503,.429,.199),(1.635,.618,.934),(2.163,1.474,.475),(1.456,2.053,.236))
    sweep((1.456,2.053,.236),(.494,2.925,.126),(1.324,3.926,.098),(2.122,3.352,.147))
    sweep((2.122,3.352,.147),(2.35,3.162,.192),(2.389,2.879,.164),(2.288,2.713,.075))
    def side(i,sign):
        a=path[max(0,i-1)]
        b=path[min(i+1,len(path)-1)]
        u,z,r=path[i]
        du,dz=b[0]-a[0],b[1]-a[1]
        k=r*sign/hypot(du,dz)
        return u-dz*k,z+du*k
    relief([side(i,-1) for i in range(len(path))]+[side(i,1) for i in reversed(range(len(path)))],
           -.089,.115,'165D96')
    relief([(.39,.402),(2.493,.402),(2.489,1.011),(2.271,1.529),
            (1.422,2.149),(.894,2.464),(.757,1.081)],-.115,.163,'226BA6')
    relief([(2.266,2.816),(2.411,2.859),(2.381,2.621),(2.299,2.696)],-.114,.074,'E2A85B')
    rod(p(2.263,-.128,3.047),p(2.263,-.099,3.047),.032,'F5F6F0',12)
    # White painted slots in the blue panel, no guessed fine print.
    for i,h in enumerate((.676,.943,1.181,.798)):
        for j in range(6):
            block(1.431+i*.203,-.129,.668+j*h/6,.071,.013,h/8,'C0DCDE')
    relief([(-2.427,2.464),(-2.269,2.663),(-2.628,3.167),(-2.403,3.038),
            (-2.468,3.239),(-2.224,3.035),(-2.181,3.343),(-2.027,3.211),
            (-1.936,2.831),(-1.668,2.975),(-1.559,2.963),(-1.467,2.893),
            (-1.636,2.874),(-1.892,2.638),(-2.198,2.551)],-.129,.022,'F4F3E8')
    flush()
    for z,body in ((1.774,'不忘初心'),(1.122,'牢记使命')):
        textmesh(' '.join(body),*p(-.914,-.205,z),1.817,.321,'952B29',
                 'simhei.ttf',depth=.009,angle=angle)
lawn_display()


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

