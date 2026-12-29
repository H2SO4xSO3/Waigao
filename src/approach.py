"""商贸路 · 校外广场。校名石中心为零，所有车位与车辆均在校门以南。"""
def kerb(x):
    return -26.2+max(-14.65,min(15.71,.176*x))
def entrance_limits(side):
    if side<0:
        return [(-41.06,0),(-42.15,-4.5),(-43,-9.8),(-45.37,-16.8),
                (-48.93,-23),(-53.61,-28.18),(-57.5,-31.2),(-63.,-33.16),(-69,-34.)]
    return [(42.11,0),(43.26,-3.7),(45.89,-6.48),(50.96,-8.66),(57.06,-9.89),(64,-10.11)]
# South frontage of the east teaching block. Share the curb bend, gate
# endpoint and planting centres between the paving, enclosure and street trees.
EAST_BEND=15.71/.176
EAST_TREES=(67,74,81,88,94,101,108,115,122,131,138,145)
def east_tree_site(x):
    return x,kerb(x)+1.22,atan2(.176,1) if x<EAST_BEND else 0

def street_frame(x,y,angle):
    # u runs along the street, positive v points toward the school.
    c,s=cos(angle),sin(angle)
    def place(u,v,z,w,d,h,mat):
        box(x+c*u-s*v,y+s*u+c*v,z,w,d,h,mat,angle)
    return place

def tree_grates():
    group('商贸路 ｜ 东侧行道树树池')
    for x in EAST_TREES:
        place=street_frame(*east_tree_site(x))
        # Thin open grating over soil, with a clear square around the trunk.
        place(0,0,.040,1.21,1.21,.007,'514536')
        for a in (-1,1):
            place(0,a*.597,.048,1.23,.036,.016,'3C6654')
            place(a*.597,0,.048,.036,1.158,.016,'3C6654')
            place(0,a*.336,.048,.692,.02,.014,'315B4B')
            place(a*.336,0,.048,.02,.652,.014,'315B4B')
        for j in range(-9,10):
            q=j*.06
            for a in (-1,1):
                place(q,a*.462,.048,.018,.232,.012,'47735D')
                place(a*.462,q,.047,.232,.016,.009,'315B4B')
            if abs(j)<6:continue
            place(q,0,.048,.018,.692,.012,'47735D')
            place(0,q,.047,.692,.016,.009,'315B4B')

def entrance_base():
    col='F2EEE3'
    shade='BEC2BC'
    gold='E7AE33'
    steel='BCC4C8'
    tarmac='tarmac'
    rng0=rng.getstate()
    rng.seed(283801)
    def roadline(x,X,o,w,hue,z=.024):
        line(x,kerb(x)+o,X,kerb(X)+o,w,.01,z,hue)
    def area(x,X,a,b,z,k):
        face([(x,kerb(x)+a,z),(X,kerb(X)+a,z),(X,kerb(X)+b,z),(x,kerb(x)+b,z)],k)
    group('商贸路 ｜ 双黄线 · 路缘和人行横道')
    nodes=[-900,-83.238636,EAST_BEND,900]
    for x,X in zip(nodes,nodes[1:]):
        area(x,X,-17.82,0,.018,tarmac)
        area(x,X,-25.7,-17.82,.076,'walk')
        area(x,X,-30.44,-25.7,.066,'grass')
        area(x,X,-54,-30.44,.071,'stone')
        area(x,X,0,5.7,.038,'stone')
        for s in (-1,1):
            roadline(x,X,-8.91+.146*s,.137,'E9B039')
            roadline(x,X,-8.91+8.45*s,.159,col)
        line(x,kerb(x)-17.84,X,kerb(X)-17.84,.318,.206,.086,shade)
    for j in range(-133,135):
        x=6.5*j
        if min(abs(x+34.46),abs(x-42.54))>4.55:
            for d in (-4.3,-13.53):roadline(x,x+3.33,d,.147,col)
    for x in (-34.46,42.54):
        for j in range(23):
            y=kerb(x)-1.103-.713*j
            line(x-2.014,y-.355,x+2.014,y+.355,.35,.013,.035,col)
        for q in (-1,1):roadline(x-2.3,x+2.3,-8.91+8.32*q,.23,col)
    for x,X in [(-850,-83.24),(-83.24,-58.7),(55.5,EAST_BEND),(EAST_BEND,850)]:
        line(x,kerb(x)-.03,X,kerb(X)-.03,.342,.213,.098,shade)
    # The low stone separators follow the skew curb. Both vehicle approaches
    # stay open and the gap between the middle pair is walkable.
    group('商贸路 ｜ 校门前花岗岩球墩与双层圆座')
    for i in range(12):
        x=(i-5.5)*1.904
        y=kerb(x)+.356
        for z,r,h,mat in ((.042,.319,.069,'999992'),(.11,.298,.036,'C6C5BD'),
                          (.143,.241,.028,'94948B'),(.169,.208,.024,'B4B3AB')):
            rod((x,y,z),(x,y,z+h),r,mat,24)
        # A lathed sphere, without doubled cap vertices or zero-area faces.
        n=28
        rings=[]
        for k in range(13):
            a=-pi*.333+k*pi*(.333+.438)/12
            rings.append([(x+.308*cos(a)*cos(j*2*pi/n),y+.308*cos(a)*sin(j*2*pi/n),
                           .446+.308*sin(a)) for j in range(n)])
        start=len(V)
        for ring in rings:V.extend(ring)
        tip=len(V);V.append((x,y,.754))
        for j in range(n):
            k=(j+1)%n
            for t in range(len(rings)-1):
                a=start+t*n
                F.append((a+j,a+k,a+k+n,a+j+n))
                C.append('stone_sphere')
            F.append((tip-n+j,tip-n+k,tip));C.append('stone_sphere')
    spheres=flush().data
    for poly in spheres.polygons:
        if spheres.materials[poly.material_index].name=='stone_sphere':poly.use_smooth=True
    group('校门前广场 ｜ 浅金铺装 · 深灰横向排水沟')
    # Paving follows both the skew road and the perpendicular line of the campus.
    face([(-58.7,kerb(-58.7),.042),(55.5,kerb(55.5),.042),(42.26,0,.042),(-40.57,0,.042)],'side_pavers')
    # A half-disc is struck from the skew street edge. Its two radii follow
    # the kerb and the arc faces the gates, with a thin, darker stone border.
    street=atan2(.176,1)
    def fan(angle,r):
        return (r*cos(angle+street),kerb(0)+r*sin(angle+street),.046)
    for j in range(84):
        a,b=pi*j/84,pi*(j+1)/84
        face([(0,kerb(0),.046),fan(a,17.32),fan(b,17.32)],'gate_fan')
        for r,R,key in [(17.32,17.41,'D6C3A6'),(17.41,17.985,'gate_slate'),(17.985,18.116,'C3C3BA')]:
            face([fan(a,r),fan(a,R),fan(b,R),fan(b,r)],key)
    for j in range(1,12):
        a=pi*j/12
        line(*fan(a,2.45)[:2],*fan(a,17.32)[:2],.043,.002,.048,'DFCCB4')
    for s in (-1,1):
        x=23.5*s
        w=9.8
        face([(x-w*.5,kerb(x-w*.5),.045),(x+w*.5,kerb(x+w*.5),.045),
              (x+w*.5,0,.045),(x-w*.5,0,.045)],'stone')
        for xx in (x-w*.5,x+w*.5):
            line(xx,kerb(xx),xx,-.02,.14,.015,.052,'C4B097')
        line(s*40.18,-3.736-GUARD_SETBACK,s*17.95,-3.736-GUARD_SETBACK,.229,.025,.051,'697074')
        for i in range(164):
            box(s*(18.03+.1351*i),-3.735-GUARD_SETBACK,.068,.058,.2,.008,'373D3F')
        for d in (-3.873,-3.6):
            box(s*29.04,d-GUARD_SETBACK,.068,22.24,.036,.018,steel)
    box(0,-2.393,.046,35.68,4.667,.008,'BBA694')
    box(0,-4.991,.047,35.68,.521,.009,'AD998B')
    for j in range(-9,10):
        box(j*1.922,-2.649,.053,.012,4.974,.004,'9C8B7C')
    for y in (-.954,-1.459,-2.12):
        box(0,y,.049,35.64,.046,.012,'BAA788')
    box(0,-.718,.055,35.626,.259,.028,'ADA397')
    for s in (-1,1):
        # Distinct approach boxes on the two sides of the diagonal road.
        x=23.48*s
        ya,yb=kerb(x)+2.02,kerb(x)+(14.1 if s<0 else 10.51)
        xa,xb=x-4.18,x+4.18
        for y in (ya,yb):line(xa,y,xb,y,.158,.013,.056,gold)
        for xx in (xa,xb):line(xx,ya,xx,yb,.158,.013,.056,gold)
        for offset in range(-11,8):
            k=offset*1.58
            lo=max(0.,-k)
            hi=min(xb-xa,yb-ya-k)
            if hi<lo+.3:continue
            line(xa+lo,ya+k+lo,xa+hi,ya+k+hi,.116,.012,.056,gold)
            line(xb-lo,ya+k+lo,xb-hi,ya+k+hi,.116,.012,.056,gold)
    # Painted markings outside the school.
    group('校门外 ｜ 路侧临停划线与挡车器')
    for i in range(13):
        x=(i-6)*2.69
        for y in [-6.23,-11.35]:
            box(x,y,.056,.096,.614,.01,col)
            box(x,y,.058,.754 if i not in (0,12) else .319,.093,.01,col)
    for i in range(11):
        x=-16.66+3.305*i
        line(x,kerb(x)+.54,x,kerb(x)+6.18,.082,.01,.054,col)
        roadline(x-.32,x+.32,.55,.09,col,.054)
        roadline(x-.32,x+.32,6.17,.09,col,.054)
    for i in range(7):
        x=-42.11-.851*i
        y=-12.48-2.68*i
        line(x,y,x+4.664,y-1.49,.102,.012,.054,col)
    group('门前 ｜ 白色可移动交通栏 · 西入口')
    def rail(x,y,X,Y):
        L=hypot(X-x,Y-y)
        n=max(1,round(L/2.37))
        for z in (.253,.966,1.084):line(x,y,X,Y,.061,.059,z,'F6F3E5')
        for i in range(n*13+1):
            t=i/(n*13)
            xx,yy=x+(X-x)*t,y+(Y-y)*t
            if i%13:
                rod((xx,yy,.265),(xx,yy,1.067),.019,'F1F2E9',6)
            else:
                box(xx,yy,.654,.109,.104,1.13,col)
                box(xx,yy,1.161,.117,.117,.1,'E6B243')
                box(xx,yy,.129,.293,.322,.163,shade)
                for sign in (-1,1):
                    rod((xx+sign*.13,yy-.191,.107),(xx+sign*.13,yy+.184,.107),.053,gold)
    for pts in ([(-27.16,-6.34),(-27.16,-8.35),(-31.77,-8.35)],
                [(-35.98,-6.92),(-35.98,-11.77),(-31.61,-11.77),(-31.61,-16.91)],
                [(35.32,-6.85),(35.33,-8.09),(31.92,-8.09)]):
        for a,b in zip(pts,pts[1:]):rail(*a,*b)
    group('商贸路 ｜ 绿岛 · 弧形边界与校外围栏')
    def boundary(x,y,X,Y,shared_start=False,school_side=False):
        n=max(1,round(hypot(X-x,Y-y)/(4.18 if school_side else 4.6)))
        line(x,y,X,Y,.41,.621,.321,'bond')
        line(x,y,X,Y,.48,.097,.638,shade)
        for z in (.822,1.94,2.105):line(x,y,X,Y,.054,.051,z,dark)
        for i in range(int(shared_start),18*n+1):
            t=i/(18*n)
            xx,yy=x+(X-x)*t,y+(Y-y)*t
            if i%18:
                if school_side:
                    crest=.14*(1-cos(2*pi*(i%18)/18))
                    box(xx,yy,1.486+crest/2,.041,.041,1.689+crest,'293338')
                else:
                    box(xx,yy,1.443,.056,.056,1.667,'3F4A4F')
            else:
                box(xx,yy,1.311,.541,.558,2.6,'bond')
                box(xx,yy,2.629,.68,.702,.134,edge)
                box(xx,yy,2.738,.732,.747,.082,'CDC9BA')
                if school_side:
                    for j in range(1,17):
                        box(xx,yy,j*.151,.553,.568,.014,'9B9993')
    boundary(-153,-34,-68,-34)
    group('西界 ｜ 教学区围栏、灰砖立柱与浅色压顶')
    boundary(-153,-34,-153,116,shared_start=True,school_side=True)
    box(-151.121,41,.057,3.14,149.32,.115,'grass')
    box(-149.547,41,.082,.16,149.48,.164,'AFAFA5')
    box(-156.18,41,.019,5.824,149.67,.103,'grass')
    group('商贸路 ｜ 沿街绿岛与侧院围栏')
    for s in (-1,1):
        pts=entrance_limits(s)
        for a,b in zip(pts,pts[1:]):
            boundary(*a,*b)
            x,y=a
            X,Y=b
            if s<0:
                face([(x-8,y,.103),(X-8,Y,.103),(X,Y,.103),(x,y,.103)],'grass')
            line(x,y,X,Y,.51,.15,.19,edge)
    # The fence itself clips the lawn. Do not extend the gate bed across
    # the pavement where the entrance curve meets the sloping street.
    arc=entrance_limits(1)
    end_x,end_y=arc[-1]
    face([(x,y,.102) for x,y in arc]+[(end_x,0,.102)],'grass')
    bend_y=kerb(EAST_BEND)+5.5
    fence=[arc[-1],(EAST_BEND,bend_y),(153,bend_y),(153,0)]
    for (x,y),(X,Y) in zip(fence,fence[1:]):
        boundary(x,y,X,Y,shared_start=True)
        if X>x:
            face([(x,y,.102),(X,Y,.102),(X,0,.102),(x,0,.102)],'grass')
    # A low curb, clipped hedge and two tones of brick separate the display
    # from the vehicle exit. Use the permanent motto in lieu of dated notices.
    group('商贸路 ｜ 东门斜铺步砖与公告屏花池')
    for i in range(15):
        x=41.48+i*.626
        for j in range(8):
            y=-9.465-j*.573
            box(x,y,.046,.625,.572,.011,
                'press_red' if (i+j)%6 in (0,1) else 'press_gray')
    box(45.24,-8.439,.163,6.217,1.503,.26,'7F7D76')
    box(45.24,-8.439,.298,6.261,1.549,.065,'C9C5B6')
    box(45.24,-8.439,.33,6.069,1.317,.036,'584C3E')
    group('东门外 ｜ 公告屏 · 矩形不锈钢支架')
    for s in (-1,1):
        box(45.24+s*2.18,-8.171,.977,.229,.261,1.348,steel)
        box(45.24+s*2.18,-8.171,.448,.421,.444,.259,iron_color)
    box(45.24,-8.17,2.267,5.669,.309,2.127,'23282A')
    box(45.24,-8.341,2.264,5.36,.044,1.813,'notice_red')
    box(45.24,-8.17,3.364,5.75,.453,.089,'394043')
    for z in (1.547,2.98):
        box(45.24,-8.372,z,4.425,.015,.029,'DB8A51')
    textmesh('三门峡市外国语高级中学',45.24,-8.381,2.664,3.77,.279,
             'F6C882','simhei.ttf',depth=.013)
    textmesh('拒绝平庸  追求卓越',45.24,-8.379,2.032,4.57,.412,
             'lamp_warm','simhei.ttf',depth=.013)
    group('校门外 ｜ 路灯与沿街展栏')
    for x in [-134,-96,-66,-51,52,77,96,129,148]:
        y=kerb(x)+.86
        rod((x,y,.042),(x,y,9.97),.089,'929C9F',12)
        rod((x,y,.043),(x,y,1.04),.163,'858B89',12)
        for a in (-1,1):
            rod((x,y,8.96),(x,y+a*1.324,10.025),.053,steel)
            rod((x,y+a*1.324,10.025),(x,y+a*2.414,10.21),.067,steel)
            box(x,y+a*2.416,10.206,.417,1.109,.157,shade)
            box(x,y+a*2.416,10.118,.331,.932,.061,'lamp_cool')
            luminaire('商贸路 · 双臂路灯',x,y+a*2.416,10.02,21.5,1.55,(.89,.939,1.),-1)
    board=street_frame(end_x,end_y,atan2(bend_y-end_y,EAST_BEND-end_x))
    for i in range(5):
        u=3.6+4.61*i
        board(u,-.627,1.655,4.4,.27,1.922,dark)
        board(u,-.79,1.655,4.26,.075,1.791,'EFF1DF')
        board(u,-.837,2.335,4.073,.025,.274,'9D3B3E')
        for j in [-1,0,1]:
            board(u+j*1.332,-.837,1.571,1.19,.027,.94,'79959D' if j else 'ACBABA')
        board(u,-.632,2.762,4.61,.774,.152,'354854')
        for a in (-1,1):
            board(u+a*1.344,-.626,.51,.134,.151,.914,steel)
    tree_grates()
    flush()
    rng.setstate(rng0)
iron_color='53585A'
entrance_base()

def street_cars():
    # 局部坐标 +Y 车头。横截面放样，玻璃、压条和车轮单独建面。
    def body(paint,sport):
        group('车辆轮廓')
        high=.172 if sport else 0
        rubber='252C31'
        alloy='B6BFC2'
        windows='284051'
        def hull(sections):
            rings=[]
            for y,w,bot,top in sections:
                ring=[(-w*.922,y,bot), (w*.922,y,bot), (w,y,bot+.146),(w*.974,y,top-.091),
                      (w*.868,y,top),(0,y,top+.036),(-w*.868,y,top),(-w*.974,y,top-.091),(-w,y,bot+.146)]
                if rings:
                    for j in range(len(ring)):
                        face([rings[-1][j-1],ring[j-1],ring[j],rings[-1][j]],paint)
                rings.append(ring)
            face(rings[0],paint)
            face(rings[-1][::-1],paint)
        hull([(-2.32,.761,.34,.877+high),(-2.204,.906,.227,.988+high),(-1.85,.923,.19,1.033+high),
              (-.84,.914,.175,1.047+high),(.51,.927,.178,.976+high),(1.39,.931,.197,.932+high),
              (1.956,.88,.201,.856+high),(2.284,.795,.256,.742+high)])
        yy=-1.39 if sport else -.983
        trunk=-2.101 if sport else -1.856
        def v(x,y,z):return (x,y,z+high)
        # slightly crowned roof, windscreen and rear window.
        for sign in (-1,1):
            face([v(0,yy,1.49),v(0,.361,1.476),v(sign*.649,.315,1.445),v(sign*.645,yy,1.46)],paint)
            face([v(0,.361,1.476),v(0,1.224,.99),v(.785*sign,1.121,.952),v(sign*.649,.315,1.445)],windows)
            face([v(0,yy,1.49),v(0,trunk,1.061),v(sign*.787,trunk+.069,1.039),v(sign*.645,yy,1.46)],windows)
            profile=[v(sign*.787,trunk+.069,1.039),v(sign*.645,yy,1.46),v(sign*.649,.315,1.445),v(.785*sign,1.121,.952)]
            face(profile,'203442')
            for i,m in enumerate([paint,alloy,paint,alloy]):
                rod(profile[i],profile[(i+1)%4],.052 if i in (0,2) else .027,m)
            rod(v(sign*.654,-.353,1.451),v(sign*.791,-.353,1.009),.052,rubber)
            rod(v(sign*.658,yy+.16,1.45),v(sign*.797,yy+.043,1.047),.026,rubber)
            for y in (.033,-.995):
                box(sign*.918,y,.865+high,.028,.21,.038,alloy)
            box(sign*.923,-.312,.58+high/2,.016,.016,.583+high,'5A6569')
            box(sign*.917,-.141,.245,.062,2.166,.085,rubber)
            box(sign*.926,.842,1.035+high,.221,.186,.128,paint)
            box(sign*.922,.736,1.036+high,.198,.037,.093,windows)
            for y in (-1.437,1.439):
                def wheel(a,b,r,m,n=16):
                    rod((sign*a,y,.35),(sign*b,y,.35),r,m,n)
                wheel(.761,.964,.348,rubber,22)
                wheel(.963,.98,.231,alloy)
                wheel(.98,.987,.193,'434A50')
                wheel(.984,.997,.081,alloy)
                for i in range(7):
                    a=i*2*pi/7
                    rod((sign*.997,y,.35),(sign*.989,y+.206*sin(a),.35+.206*cos(a)),.023,alloy,5)
            for y,z,h,m in [(2.254,.659,.127,'E9F7F7'),(-2.301,.774,.138,'BA2634')]:
                rot=sign*(-.21 if y>0 else .191)
                box(.634*sign,y,z+high,.368,.093,h,m,rot)
                box(.764*sign,y,z+high,.067,.099,h*.95,'E6922C',rot)
            if sport:
                for a in (-1,1):box(.528*sign,-.497+.607*a,1.49+high,.039,.087,.108,alloy)
                box(.528*sign,-.489,1.54+high,.052,1.339,.04,alloy)
        box(0,2.29,.481+high,.925,.055,.283,rubber)
        for z in (.392,.47,.548):
            box(0,2.324,z+high,.884,.019,.017,alloy)
        for j in (-1,1):
            box(0,j*2.34,.49+high,.432,.043,.16,'456D96')
        box(0,-2.31,.371,.924,.073,.097,rubber)
        ob=flush();me=ob.data
        bpy.data.objects.remove(ob,do_unlink=True)
        return me
    palette=[body(c,i in (0,2,4)) for i,c in enumerate(['EBECE7','DFE2DE','3B5367','A43E3E','838E95','ECEADE','36424C'])]
    def car(x,y,a,i,f=1.):
        ob=add('商贸路外侧 · 临停车',palette[i])
        ob.location=(x,y,.044)
        ob.rotation_euler.z=a
        ob.scale=(f,f,f)
    for n,index in [(-6,0),(5,2)]:
        car(1.345+n*2.69,-9.03,pi if n>=0 else 0,index)
    for j,index in enumerate((6,0,5,4,1,2)):
        car(-40.193-.855*j,-14.621-2.68*j,-1.86,index,.978)
    for x,i in [(-14.9,5),(-11.69,6),(11.445,4),(14.817,5)]:
        car(x,kerb(x)+3.074,pi-.131,i)
    for j in range(28):
        x=-138.6+10.74*j
        if abs(x)<22 or min(abs(x+34),abs(x-42))<3.8:continue
        car(x,kerb(x)-21.21,pi*.5+.16 if abs(x)<83 else pi*.5,(j*5)%7)
street_cars()

def plant_approach():
    section('07A  校门 ｜ 侧院与道路绿化')
    rng0=rng.getstate()
    rng.seed(1088)
    group('门前庭荫 ｜ 红叶石楠与黄杨')
    for s in (-1,1):
        pts=entrance_limits(s)
        for j,(a,b) in enumerate(zip(pts,pts[1:])):
            x,y=a
            X,Y=b
            tree(x+s*3.246,y+.6,rng.uniform(.96,1.45),1 if j%2 else 3)
            n=round(hypot(X-x,Y-y))
            for k in range(n):
                u=k/n
                for h in range(2):
                    bx=x+(X-x)*u+s*(1.08+h*1.149)
                    by=y+(Y-y)*u
                    if s>0 and bx>56:
                        by=max(by,-8.87+max(0,bx-64)*.21)
                    blob(bx,by,.63,.98,.893,.654+h*.31,
                         rng.choice(('6F912E','85A636','71923A') if not h else ('495D2E','406731','3C552C')),8,4,.14)
        for xx in (EAST_TREES if s>0 else range(71,149,7)):
            x,y,_=east_tree_site(xx) if s>0 else (-xx,-32.404,0)
            tree(x,y,rng.uniform(1.04,1.426),rng.randrange(4),.038 if s>0 else 0)
        for j in range(10):
            x=46+s*.58+1.56*j
            tree(x*s,(-2.91 if s>0 else -12.07-(j%3)*4.73),rng.uniform(.74,1.3),rng.choice((1,4)))
    for x in range(-151,162,7):
        if -5<x<5:continue
        tree(x,kerb(x)-28.23,rng.uniform(.86,1.38),3)
    for x in range(-431,451,8):
        if abs(x)<162 or 163<x<201:continue
        tree(x,kerb(x)-28.98,rng.uniform(.88,1.57),5)
        tree(x,kerb(x)+3.11,rng.uniform(.88,1.67),5)
    flush()
    rng.setstate(rng0)

