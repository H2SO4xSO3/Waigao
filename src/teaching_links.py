"""Bridges between the classroom rows. Coordinates share the actual classroom bay grid."""
# The near bridge lands just under the perforated strip next to each tower.
# The outer bridge is aligned to a full bay of the open teaching gallery.
def wing_layout():
    items=[]
    for tag,cx,s,ys,yn,span,slot in [('西教学楼',-102,-1,54,95,72,8),('东教学楼',101,1,15,57,72,8),('西南教学楼',-94,-1,-20,21,65,6)]:
        pitch=(span-3.1-9.19)/round((span-3.1-9.19)/4.47)
        tx=cx-s*(span*.5-3.1)
        near=tx+s*(4.59+2.30)
        far=tx+s*(9.19+pitch*(slot+.5))
        items.append(dict(tag=tag+' · 方塔侧',x=near,y0=ys+7,y1=yn-7.255,levels=3,
                         width=4.26,face=-s,kind=('plain' if span==65 else 'court'),south=(cx,ys),north=(cx,yn)))
        items.append(dict(tag=tag+' · 外侧',x=far,y0=ys+7,y1=yn-7.255,levels=5,
                         width=3.20 if span==65 else pitch-.115,face=-s,kind='upper',south=(cx,ys),north=(cx,yn)))
    # A separate straight, roofed connection appears between the newer southern
    # west wing and the perforated end of the original front block.
    items.append(dict(tag='西教学楼 · 南段',x=-75.99,y0=28.,y1=46.745,levels=3,width=4.26,
                      face=1,kind='plain',south=(-94,21),north=(-102,54)))
    return items
school_links=wing_layout()+[west_branch()]
def class_deck(j):return j*3.92+.30

def rear_wall(cx,cy,span,height,connections):
    """Blind classroom volume with actual recessed portals in the rear wall."""
    if any(r.get('through') for r in connections):
        west_void_shell(cx,cy+1.26,span,11.48,height,ivory,3.96)
        return
    if not connections:
        box(cx,cy+1.26,height/2,span,11.48,height,ivory)
        box(cx,cy+1.26,1.98,span+.045,11.53,3.96,'B9B9B3')
        return
    depth=2.87
    for z0,z1,col,extra in ((0.,3.96,'B9B9B3',.025),(3.96,height,ivory,0.)):
        start=cx-span/2-extra*.9
        right=cx+span/2+extra*.9
        rear=cy+7+extra
        front=cy-4.48-extra
        split=cy+7-depth
        box(cx,(front+split)/2,(z0+z1)/2,right-start,split-front,z1-z0,col)
        def segment(a,b,bottom,top):
            if b-a>.0001 and top-bottom>.0001:
                box((a+b)/2,(split+rear)/2,(bottom+top)/2,b-a,rear-split,top-bottom,col)
        for row in sorted(connections,key=lambda r:r['x']):
            w=row['width']-.74
            a=row['x']-w/2;b=a+w
            segment(start,a,z0,z1)
            prev=z0
            for i in range(row['levels']):
                sill=class_deck(i)
                head=sill+2.96
                if head<z0 or sill>=z1:continue
                segment(a,b,prev,sill-.128)
                prev=head-.047
            segment(a,b,prev,z1)
            start=b
        segment(start,right,z0,z1)

def gallery_inlet(cx,cy,tx,s,front,H,tile,landing):
    # Open the lower floors below the original two 5-by-5 perforated panels.
    x=landing['x']
    for j in range(3):
        z=class_deck(j)
        box(x,front+1.22,z-.151,4.614,2.95,.302,'D0CFC8')
        box(x-s*2.18,front+1.08,z+1.73,.238,2.61,3.5,tile)
        # The lateral walk turns into the existing open corridor on the classroom side.
        if j<2:
            box(x,front+.095,z+3.48,4.60,.61,.36,tile)
            box(x,front-.228,z+3.32,4.61,.07,.079,'D2D0C8')
        if landing['north']==(-102,95):
            west_frame(x,front+2.423,z,-1)
            continue
        # Inset side-light and framed entrance to the adjacent stair bay.
        for sign in (-1,1):
            box(x+sign*1.212,front+2.46,z+1.34,.122,.18,2.68,'363D40')
            box(x+sign*.59,front+2.416,z+1.22,1.092,.072,2.436,'glass2')
            box(x+sign*.589,front+2.364,z+.29,1.093,.04,.446,'555F62')
            box(x+sign*.125,front+2.322,z+1.10,.036,.069,.458,al)
        box(x,front+2.364,z+1.25,.083,.067,2.5,'2D373F')
        box(x,front+2.405,z+2.562,2.46,.095,.186,'glass3')
        box(x,front+2.36,z+2.436,2.45,.13,.073,'414955')
        box(x,front+2.34,z+2.725,2.658,.33,.125,al)
    box(x,front+1.227,11.368,4.598,2.926,.258,tile)
    box(x,front-.186,11.28,4.567,.155,.071,'BDC3C3')

def bridge_lobby(row):
    x,y,w=row['x'],row['y0'],row['width']-.74
    group('前后排连廊 ｜ '+row['tag']+' · 嵌入前楼的门厅')
    for j in range(row['levels']):
        z=class_deck(j)
        # Recess extends into the front building. The doorway remains open down its centre.
        box(x,y-1.435,z-.064,w-.002,2.87,.128,'C9C9C4')
        box(x,y-1.435,z+2.932,w,2.868,.055,'E8E5DC')
        for d in (-1,1):
            box(x+d*(w*.5+.075),y+.095,z+1.48,.184,.32,2.96,'606B76')
            box(x+d*(w*.5-.067),y-.095,z+1.45,.124,.252,2.90,'333E47')
            box(x+d*(w*.5-.117),y-.209,z+1.46,.028,.026,2.91,al)
            box(x+d*(w*.5-.03),y-1.491,z+.106,.05,2.74,.212,'626C73')
            ew=(w-1.82)*.5
            box(x+d*(.91+.5*ew),y-.113,z+1.236,ew-.08,.055,2.41,'glass3')
            box(x+d*.906,y-.113,z+1.224,.079,.132,2.448,'2D373F')
            box(x+d*.904,y-.55,z+1.165,.064,.838,2.33,'glass2')
            box(x+d*.904,y-.972,z+1.165,.081,.048,2.33,al)
            box(x+d*.836,y-.811,z+1.08,.031,.042,.497,'C4CACA')
            box(x+d*.61,y-2.805,z+1.26,1.19,.06,2.52,'glass2')
            box(x+d*.615,y-2.761,z+.335,1.21,.045,.429,'475460')
        box(x,y-2.74,z+1.227,.063,.038,2.455,'2D373F')
        box(x,y-2.766,z+2.48,min(2.51,w),.05,.09,'3A4352')
        box(x,y-1.42,z+2.875,min(1.05,w*.55),.225,.041,'F0EFE5')
        box(x,y-.093,z+2.672,w-.14,.091,.441,'glass2')
        for h in (2.409,2.879):box(x,y-.09,z+h,w-.1,.162,.081,'414954')
        box(x,y+.04,z+2.994,w+.398,.387,.13,'E6E7E1')
        box(x,y-.035,z+.009,w,.218,.018,'ABAFAD')
    flush()


def build_teaching_bridge(row):
    x,a,b,w=row['x'],row['y0'],row['y1'],row['width']
    r=w*.5
    L=b-a
    mid=(a+b)*.5
    high=row['kind']=='upper'
    platform=row['kind']=='court'
    south_door=row['tag']=='西南教学楼 · 方塔侧'
    side=row['face']
    lv=row['levels']
    tag='前后排连廊 ｜ '+row['tag']
    tile='F1EFE6'
    apron='C8CBC7'
    border='E7E6DC'
    guard='303941'
    pf=6.36              # platform half-width across the walk
    le=4.36              # half-length along the walk
    lo,hi=mid-le,mid+le
    def seg(x0,x1,y0,y1,z0,z1,c):
        if x1-x0<=.0001 or y1-y0<=.0001 or z1-z0<=.0001:return
        box((x0+x1)*.5,(y0+y1)*.5,(z0+z1)*.5,x1-x0,y1-y0,z1-z0,c)
    def levels():
        return [class_deck(i) for i in range(lv)]
    def rail(x0,y0,x1,y1,z,wall=False,light=False):
        span=hypot(x1-x0,y1-y0)
        if span<.12:return
        metal='535E68' if light else guard
        count=max(1,math.ceil(span/(1.55 if not wall else 1.79)))
        start=.373 if wall else .121
        line(x0,y0,x1,y1,.268 if wall else .195,start,z+start*.5,'B5B8B7' if wall else border)
        for k in range(count+1):
            px=x0+(x1-x0)*k/count;py=y0+(y1-y0)*k/count
            box(px,py,z+(1.075+start)/2,.058,.058,1.075-start,metal)
            box(px,py,z+start+.046,.102,.102,.092,'6E787E')
        for i,h in enumerate((.334,.578,.836,1.073) if not wall else (.58,.904,1.081)):
            line(x0,y0,x1,y1,.066 if h>1. else .041,.07 if h>1. else .044,z+h,metal)
    def parapet(cx,p,q,z,sgn,mat):
        # 1.27 m of masonry and coping on a 3.92 m floor-to-floor module.
        u=(p+q)*.5
        length=q-p
        box(cx,u,z+.589,.278,length,1.178,mat)
        box(cx,u,z+1.222,.329,length,.093,'D3D2C9')
        box(cx+sgn*.143,u,z+.184,.032,length,.086,'797C79')
        for h in (1.391,1.585):
            box(cx,u,z+h,.054,length,.052,'98A2A2')
        n=max(1,round(length/1.272))
        for k in range(n+1):
            box(cx,p+length*k/n,z+1.416,.049,.052,.322,'828A8C')

    def ground_approach(xx,yy,extent,direction):
        # A flush threshold meets the narrow walk cut through the raised planting bed.
        d=direction
        inside=(d!=side)
        if inside:return  # the court itself supplies two risers and a half-round landing
        apron_width=extent+.39
        box(xx+.194*d,yy,.119,.388,apron_width,.238,'D6D6D0')
        box(xx+.359*d,yy,.24,.042,apron_width,.004,'8C9596')
        run=2.37 if inside else (3.96 if side>0 else 1.916)
        x1=xx+d*.389;x2=x1+d*run
        box((x1+x2)*.5,yy,.093,run,apron_width,.186,'stone')
        for sign in (-1,1):
            box((x1+x2)*.5,yy+sign*(apron_width/2-.1),.188,run,.2,.012,'8F989D')
        if not inside:
            # Three shallow nosings finish outside the lawn, clear of the cross-aisle.
            for i in range(3):
                dist=i*.319+.16
                z=.1395-.0465*i
                box(x2+d*dist,yy,z*.5,.323,apron_width,z,'BEC3C3')
                box(x2+d*(dist+.102),yy,z+.002,.030,apron_width,.004,'888F92')
            return
    # The solids end at the existing north gallery edge, z=.30+3.92*n.
    group(tag+' · 齐平楼板与梁架')
    for j,z in enumerate(levels()):
        thick=.283 if j else .30
        seg(x-r,x+r,a,b,z-thick,z,apron)
        if j>0:
            seg(x-r+.245,x+r-.245,a,b,z-.428,z-thick,border)
        for k in range(1,round(L/1.51)):
            yy=a+k*L/round(L/1.51)
            box(x,yy,z+.0014,w-.38,.016,.0028,'A1A7A6')
        for end in (a+.042,b-.042):box(x,end,z+.0045,w-.39,.082,.009,'8C9598')
        if not j:continue
        for dx in (-1,1):
            runs=[(a,lo),(hi,b)] if platform else [(a,b)]
            for u,v in runs:
                cx=x+dx*(r-.118)
                if high:
                    box(cx,(u+v)/2,z-.335,.278,v-u,.584,tile)
                    box(cx+.154*dx,(u+v)/2,z-.475,.049,v-u,.069,'BBC0BF')
                else:
                    box(cx,(u+v)/2,z-.469,.276,v-u,1.009,'bond' if dx==side else '5A6172')
                    box(cx,(u+v)/2,z+.052,.306,v-u,.092,border)
                    box(cx,(u+v)/2,z-.972,.283,v-u,.048,'36404D')
                    if dx==side and platform:
                        parapet(cx,u+.089,v-.089,z,dx,'courtyard_brick')
                    elif south_door and dx==side:
                        # The short landing opens off the second level only.
                        spans=[(u+.088,mid-2.582),(mid+2.582,v-.088)] if j==1 else [(u+.088,v-.088)]
                        for p,q in spans:rail(cx,p,cx,q,z,True,True)
                    else:
                        rail(cx,u+.088,cx,v-.088,z,False,dx!=side)
    if platform:
        # Four notice cases on the street side. The centre stays open all
        # the way from the forecourt stairs to the shaded inner garden.
        cx=x+side*(r-.117)
        for sign in (-1,1):
            u,v=(a,lo) if sign<0 else (hi,b)
            box(cx,(u+v)/2,1.675,.249,v-u,2.82,'courtyard_brick')
            for i in range(2):
                y=u+(i+.5)*(v-u)*.5
                wcase=(v-u)*.5-.827
                box(cx+side*.151,y,1.842,.164,wcase,1.957,'777F7F')
                box(cx+side*.247,y,1.838,.072,wcase-.149,1.779,'313C42')
                cool=sign==side and (i if side>0 else 1-i)==1
                for k in range(4):
                    pitch=(wcase-.351)*.25
                    sy=y+(k-1.5)*pitch
                    ink=('357483','479490','A8934B','A76E27')[k] if cool else ('963230','B44133','9C3028','AE423C')[k]
                    box(cx+side*.29,sy,1.825,.042,pitch-.031,1.58,ink)
                    box(cx+side*.318,sy,2.385,.023,pitch*.751,.057,'E2C594')
                    for m in range(5):
                        box(cx+side*.316,sy,2.116-.086*m,.021,pitch*(.568 if m==4 else .74),.013,'D4BCAE')
                    box(cx+side*.316,sy,1.361,.021,pitch*.702,.297,'CDC1A6' if cool else 'C5674C')
                box(cx+side*.167,y,.825,.473,wcase+.064,.086,'BCBFB6')
                box(cx+side*.157,y,2.863,.479,wcase+.146,.11,'AEB7B9')

    # Stanchions support the sides and framing, leaving the full central walk clear.
    if high:
        bays=8
        grid=[a+.279+(L-.558)*i/bays for i in range(bays+1)]
        # Widen the two passage bays equally to meet the offset garden path.
        grid[3]-=.192
        grid[5]+=.192
    elif platform:
        grid=[a+.377,(a+lo)/2,lo+.124,hi-.124,(hi+b)/2,b-.277]
    else:
        count=max(3,round(L/5.61))
        grid=[a+.335+(L-.625)*i/count for i in range(count+1)]
    for yy in grid:
        for dx in (-1,1):
            cx=x+dx*(r-.198)
            h=19.64 if high else 7.77
            box(cx,yy,h/2,.43 if high else .468,.482 if high else .531,h,tile if high or dx!=side else 'bond')
            box(cx,yy,.236,.48 if high else .508,.569,.472,'515867')
        for z in levels()[1:]:
            box(x,yy,z-.625,w-.41,.474,.437,border)
    if high:
        group(tag+' · 五层平顶通廊')
        box(x,mid,19.655,w+.08,L,.319,tile)
        box(x,mid,19.831,w-.07,L,.064,'roof_slab')
        for dx in (-1,1):
            cx=x+dx*(r-.164)
            box(cx,mid,19.63,.363,L,.842,tile)
            box(cx,mid,20.135,.22,L,.407,'D5D4CE')
            box(cx,mid,20.354,.312,L,.075,'575D60')
            box(cx-dx*.16,mid,19.915,.078,L,.096,'858C90')
            for i in range(bays):
                p,q=grid[i]+.238,grid[i+1]-.238
                ln=q-p
                for j,z in enumerate(levels()[1:],1):
                    if j<3:
                        if dx==side:
                            parapet(cx,p,q,z,dx,'82878A')
                            box(cx+dx*.148,(p+q)*.5,z+.937,.046,q-p,.049,'A6ABA7')
                        continue
                    rail(cx,p,cx,q,z,True)
                    box(cx+dx*.051,(p+q)/2,z+.196,.294,ln,.32,'7E8085')
                    # Hang one panel above the eye line of the fourth-floor
                    # west balcony. Its frame still follows the eight-bay grid.
                    lookout=dx==side and i==4 and j==3 and row['south'][0]==-102
                    # Upper bays have a dark perimeter and a suspended pale panel.
                    for y in (p+.066,q-.066):
                        box(cx,y,z+1.758,.166,.115,2.977,'303B42')
                    for h in (1.181,2.935,3.116):
                        box(cx,(p+q)/2,z+h,.142,ln,.081,'343B43')
                    panel=z+(2.58 if lookout else 2.012)
                    hh=.75 if lookout else 1.309
                    if not lookout:
                        for side0 in (-1,1):
                            box(cx,(p+q)/2+side0*ln*.241,z+2.269,.073,.045,1.641,'596169')
                    box(cx+dx*.009,(p+q)/2,panel,.128,ln*.733,hh+.109,'40454C')
                    box(cx+dx*.028,(p+q)/2,panel,.126,ln*.702,hh,'E5E4D8')
                    # Pale inset panels sit inside the charcoal metal frame.
                    for t in (-1,1):
                        box(cx+dx*.099,(p+q)/2,panel+t*hh*.292,.021,ln*.571,.028,'ACB6AB')
                        box(cx+dx*.103,(p+q)/2+t*.462,panel,.022,.372,.256,'B9C8BF')
                    box(cx+dx*.106,(p+q)/2,panel,.028,.363,.353,'A9B99F' if (i+j)%3 else 'B3C3CA')
        for g in range(1,5):
            box(x,a+L*g/5,19.876,w-.48,.031,.025,'868A8B')
    if platform:
        group(tag+' · 中央十字平台')
        # The main deck and projecting wings meet along an unobstructed floor edge.
        # The centre is free at ground level for passage from the square to the court.
        for dx in (-1,1):
            x0,x1=sorted((x+dx*r,x+dx*pf))
            centre=(x0+x1)/2
            for j,z in enumerate(levels()):
                seg(x0,x1,lo,hi,z-(.286 if j else .30),z,apron)
                if j:
                    box(centre,mid,z-.343,pf-r,le*2-.524,.134,border)
                    for yy in (lo+.146,hi-.146):
                        box(centre,yy,z-.471,pf-r,.298,1.006,'courtyard_brick')
                        box(centre,yy,z+.078,pf-r,.336,.09,border)
                        rail(x+dx*(r-.117),yy,x+dx*(pf-.23),yy,z)
                    # Keep the central part of the balcony accessible from both halls.
                    for yy in (lo+.85,mid,hi-.85):
                        box(centre,yy,z+.0014,pf-r-.37,.016,.0028,'9CA2A2')
                    box(x+dx*(pf-.223),mid,z-.432,.452,le*2,.878,'courtyard_brick')
                    box(x+dx*(pf-.225),mid,z+.064,.464,le*2,.129,'E1E1DB')
                for i in range(1,4):
                    box(x+dx*(r+i*(pf-r)/4),mid,z+.0012,.013,le*2-.48,.0024,'A5ABA9')
            ground_approach(x+dx*pf,mid+.53,5.794,dx)
            for yy in (lo+.346,hi-.346):
                xx=x+dx*(pf-.376)
                box(xx,yy,4.06,.711,.692,8.12,'courtyard_brick')
                box(xx,yy,.344,.801,.76,.688,'363F4C')
        # Narrow stone bands mark the rim, with no change of level at the central join.
        for z in levels():
            for dx in (-1,1):
                for sy in (-1,1):
                    box(x+dx*(r+pf)/2,mid+sy*(le-.416),z+.0035,pf-r-.4,.077,.007,'8B9397')
                box(x+dx*(pf-.652),mid,z+.0035,.072,2*le-.85,.007,'8B9397')
        group(tag+' · 平台穿孔砖墙与栏板')
        # Perforations on the forward pier pass all the way through the tilework.
        for dx in (-1,1):
            wallx=x+dx*(pf-.321)
            if dx==side:
                # Facing the square, the centre is a symmetrical portal. The
                # pierced brick screen is on the garden side of the crossing.
                for sy in (-1,1):
                    yp=mid+sy*(le-.478)
                    box(wallx,yp,4.638,.752,.941,9.27,'courtyard_brick')
                    box(wallx,yp,.335,.811,1.017,.669,'464A50')
                    box(wallx+dx*.376,yp,8.838,.097,.961,1.426,'919693')
                    box(wallx,yp,9.563,.831,1.12,.104,'C6C9C6')
                    box(x+dx*(r-.18),yp,8.884,.454,.59,1.553,tile)
                box(wallx,mid,7.472,.785,le*2-.961,1.274,'courtyard_brick')
                box(wallx+dx*.463,mid,7.532,.18,le*2-.368,1.062,'DDDCD1')
                for z in (6.986,8.116):
                    box(wallx+dx*.49,mid,z,.391,le*2+.109,.095,'ABADA6')
                textmesh('教 学 楼',wallx+dx*.588,mid,7.511,3.364,.612,'444543',
                         'STZHONGS.TTF',depth=.021,angle=dx*pi/2)
                for j in (1,2):
                    z=class_deck(j)
                    box(wallx,mid,z+.469,.362,2*le-1.844,.751,'777D7D')
                    box(wallx,mid,z+.857,.426,2*le-1.84,.094,'C9C9C2')
                    for k in range(-3,4):
                        box(wallx,mid+k*1.124,z+1.071,.055,.044,.412,'848F8F')
                    for h in (1.051,1.289):
                        box(wallx,mid,z+h,.067,2*le-1.84,.058,'BCBFBA')
                for yy in (lo+.067,hi-.067):
                    box(x+dx*(pf+r)/2,yy,10.438,pf-r,.118,.175,'BBC6C7')
                for u in (-1,1):
                    box(x+dx*4.511,mid+2.11*u,3.767,.901,.167,.057,'lamp_warm')
                    luminaire('教学楼 · 门厅照明',x+dx*4.511,mid+2.11*u,3.667,8.88,1.283,aim=-1)
                for yp in ((a+lo)/2,(b+hi)/2):
                    box(x+dx*(r+.13),yp,3.079,.529,2.511,.068,'lamp_warm')
                    luminaire('教学楼 · 橱窗照明',x+dx*(r+.45),yp,2.921,4.79,.768,aim=-1)
                continue
            start,end=lo+.037,lo+2.896
            edge_y=(start+end)/2
            dep=.628
            def wall(y0,y1,za,zb,mat='courtyard_brick'):
                if zb-za>0. and y1-y0>0.:
                    box(wallx,(y0+y1)/2,(za+zb)/2,dep,y1-y0,zb-za,mat)
            # One screen per side. All bottom and top voids remain real holes.
            last=.289
            for base,n in ((.93,4),(4.61,4)):
                for j in range(n):
                    z=base+.6*j
                    wall(start,end,last,z-.132)
                    at=start
                    for i in (-1,0,1):
                        q=edge_y+i*.554
                        wall(at,q-.133,z-.132,z+.132)
                        at=q+.133
                    wall(at,end,z-.132,z+.132)
                    last=z+.132
            wall(start,end,last,7.185)
            # Return plates, outer pilaster and cream lintel span the entrance to the campus.
            box(wallx,edge_y,8.313,.692,2.944,2.295,'courtyard_brick')
            box(wallx,edge_y,9.49,.836,3.128,.153,border)
            box(wallx+dx*.366,edge_y,8.296,.046,1.398,1.472,'787D87')
            box(wallx+dx*.402,edge_y,8.296,.043,1.284,1.343,'EFEDE3')
            box(wallx,hi-.342,8.328,.676,.673,2.206,'courtyard_brick')
            box(wallx,hi-.342,9.49,.785,.82,.147,border)
            yy0,yy1=end+.025,hi-.67
            box(wallx,(yy0+yy1)/2,7.546,.643,yy1-yy0,1.347,'courtyard_brick')
            box(wallx+dx*.344,(yy0+yy1)/2,7.594,.142,yy1-yy0+.048,1.319,'E9E7DA')
            if side<0:
                box(wallx+dx*.435,(yy0+yy1)/2,7.594,.11,yy1-yy0-.579,1.177,'33353B')
            rail(wallx,yy0,wallx,yy1,class_deck(2))
            rail(wallx,yy0,wallx,yy1,class_deck(1))
            for yy in (lo+.347,hi-.346):
                box(x+dx*(r-.18),yy,8.833,.434,.473,1.484,tile)
            for j in (1,2):
                h=class_deck(j)
                for yy in (lo+.537,hi-.537):
                    box(x+dx*(r-.18),yy,h-.604,.512,.086,.351,'F3F1DF')
            if dx!=side:
                # Posters are on the returns, clear of both footpaths.
                for sg in (-1,1):
                    ywall=end if sg<0 else hi-.69
                    thumb=x+dx*(pf-1.494)
                    box(thumb,ywall,1.847,1.77,.098,2.96,'E3E1DB')
                    for j,clr in enumerate(['6B9396','B3706A']):
                        box(thumb,ywall-.067*sg,2.381-j*1.043,1.644,.061,.978,'D8D6CD')
                        box(thumb,ywall-.107*sg,2.381-j*1.043,1.548,.038,.889,clr)
                        for m in range(4):
                            box(thumb,ywall-.131*sg,2.591-j*1.043-m*.093,1.27-.18*(m==3),.014,.022,'C4DBDA')
            # Across the platform the arch springs sit on narrow white edge beams.
            for yy in (lo+.067,hi-.067):
                box(x+dx*(pf+r)/2,yy,10.438,pf-r,.118,.175,'BBC6C7')
        # The soffit and paired end piers carry the centre, never a column through it.
        for yy in (lo+.309,hi-.309):
            for z in levels()[1:]:
                box(x,yy,z-.648,2*pf-.89,.54,.477,border)
    if south_door:
        # A shallow portico between the two end towers. Its stair and the
        # pathway through the beds share the centre of the inner garden.
        group(tag+' · 双孔砖屏与二层挑台')
        edge_x=x+r
        front=edge_x+2.153
        level=class_deck(1)
        for z in (.30,level):
            seg(edge_x,front,mid-3.211,mid+3.211,z-.295,z,apron)
            for sy in (-1,1):
                yy=mid+sy*2.752
                box((edge_x+front)/2,yy,z-.072,front-edge_x,.719,.166,'B5B9B4')
        for sy in (-1,1):
            yy=mid+sy*2.725
            # Two perforated returns, three square voids across by five up.
            post=front-.312
            box(post,yy,.471,.768,1.223,.942,'bond')
            box(post,yy,3.248,.717,1.193,1.036,'bond')
            for j in range(6):
                box(post,yy,1.014+j*.329,.717,1.193,.145,'bond')
            for j in range(4):
                box(post,yy+(j-1.5)*.307,1.832,.717,.116,1.793,'bond')
            box(post,yy,.166,.81,1.313,.332,'4B5155')
            box((edge_x+front)/2,yy,3.602,2.32,.616,.565,'bond')
            rail(edge_x-.055,mid+sy*2.658,front-.11,mid+sy*2.658,level,True,True)
        box(front-.106,mid,3.827,.614,6.854,.749,'bond')
        box(front+.225,mid,3.856,.161,6.544,.509,'DDDCD3')
        for z in (3.508,4.181):box(front+.164,mid,z,.438,6.954,.087,'B9C0BD')
        rail(front-.112,mid-2.682,front-.112,mid+2.682,level,True,True)
        for k in range(3):
            top=.228-k*.069
            box(front+.164+k*.324,mid,top*.5,.325,4.286,top,'C1BDB5')
            box(front+.282+k*.324,mid,top+.003,.054,4.27,.006,'797F7E')
        for yy in (mid-1.377,mid+1.377):
            rod((front-1.08,yy,3.88),(front-1.08,yy,3.93),.17,'lamp_warm',16)
    if high:
        teaching_annex(row,grid)
    else:
        make_teaching_roof(x,a,b,r,mid,platform,pf,le,tag)
    flush()
    if row.get('through'):
        west_passage()
    else:
        bridge_lobby(row)

def make_teaching_roof(x,a,b,r,mid,platform,pf,le,tag):
    group(tag+' · 弧棚肋架与雨槽')
    height=10.443
    rise=.665
    R=r+.05
    assert abs(R-le/2)<1e-6
    radius=(R*R+rise**2)/(2*rise)
    def roof(h):return height+rise-radius+math.sqrt(max(0.,radius**2-h*h))
    glass=[]
    def sheet(pts):
        p,q,s=pts[0],pts[1],pts[2]
        if (q[0]-p[0])*(s[1]-p[1])-(q[1]-p[1])*(s[0]-p[0])<0:
            pts=pts[::-1]
        glass.append(pts)
    def spandrel(centre,along,across,start,stop,postpositions,visible_end=False):
        def at(t,k,z):return (centre[0]+along[0]*t+across[0]*k,centre[1]+along[1]*t+across[1]*k,z)
        def loc(t,k):return at(t,k,roof(k))
        for dx in (-1,1):
            k=dx*(R-.083)
            p,q=loc(start,k),loc(stop,k)
            line(*p[:2],*q[:2],.115,.148,height,'BCCACD')
            line(*p[:2],*q[:2],.125,.051,height-.097,'4E5864')
            for t in postpositions:
                pos=at(t,dx*(r-.226),0.)
                if visible_end and abs(pos[1]-mid)<.51:
                    # Edge beams carry the valleys over the open middle of both wings.
                    continue
                box(*pos[:2],9.297,.079,.079,2.315,'828E96')
                box(*pos[:2],8.359,.122,.129,.383,'637078')
                rod(at(t,dx*(r-.226),10.16),loc(t,dx*(R-.552)),.035,'9CAAAE',6)
        for i in range(24):
            u=R*(i/12-1);v=R*((i+1)/12-1)
            sheet([loc(start,u),loc(stop,u),loc(stop,v),loc(start,v)])
        for k in (-2,-1,0,1,2):
            rod(loc(start,k*R/3),loc(stop,k*R/3),.031,'D0DADA',6)
        for t in sorted(set([start,stop]+list(postpositions))):
            c='7D898A' if visible_end and (t==start or t==stop) else 'EAEDE9'
            for j in range(12):
                u=R*(j/6-1);v=R*((j+1)/6-1)
                rod(loc(t,u),loc(t,v),.055 if visible_end and t==stop else .036,c,6)
    for u,v in ([(a,mid-le),(mid+le,b)] if platform else [(a,b)]):
        n=round((v-u)/2.28)
        posts=[u+.18+(v-u-.36)*i/n for i in range(n+1)]
        spandrel((x,0),(0,1),(1,0),u,v,posts)
    if platform:
        # Twin crossing barrel vaults. The panes share the diagonal valley seams, so
        # even from inside the landing no hidden sheet intersects another span.
        for centre_y in (mid-R,mid+R):
            for direction in (-1,1):
                spandrel((x,centre_y),(direction,0),(0,1),R,pf+.082,
                         [R+.117,(R+pf)/2,pf-.351],True)
            def corner(p,q):
                return (x+p,centre_y+q,roof(min(abs(p),abs(q))))
            for sx in (-1,1):
                for sy in (-1,1):
                    for k in range(12):
                        u=R*k/12;v=R*(k+1)/12
                        t1=corner(sx*u,sy*u)
                        t2=corner(sx*v,sy*v)
                        A=corner(sx*u,sy*R)
                        B=corner(sx*v,sy*R)
                        C=corner(sx*R,sy*u)
                        D=corner(sx*R,sy*v)
                        sheet([t1,A,B,t2] if k!=11 else [t1,A,t2])
                        sheet([t1,C,D,t2] if k!=11 else [t1,C,t2])
                        if k%2==0:rod(t1,corner(sx*(u+R/6),sy*(u+R/6)),.041,'D2DCDD',6)
                    for k in (0,1,2):
                        s=R*k/3.
                        if k or sx==1:rod(corner(sx*s,sy*s),corner(sx*s,sy*R),.033,'D2DCDD',6)
                        if k or sy==1:rod(corner(sx*s,sy*s),corner(sx*R,sy*s),.033,'D2DCDD',6)
        for dx in (-1,1):
            box(x+dx*(R+pf)*.5,mid,10.397,pf-R+.184,.189,.112,'77858C')
            box(x+dx*(pf-.351),mid,9.297,.111,.112,2.315,'77858C')
            for sense in (-1,1):
                rod((x+dx*(pf-.351),mid,10.055),(x+dx*(pf-.351),mid+sense*.76,10.756),.034,'A2B1B5',6)
        for i in range(12):
            h=R*(i/6-1);k=R*((i+1)/6-1)
            rod((x+h,mid,roof(h)),(x+k,mid,roof(k)),.047,'D7E1E1',6)
    group('弧棚透光板 · '+tag)
    for pane0 in glass:face(pane0,'vault')
    flush()

# The bridge approaches retain the original plants. Only plantings physically
# intersecting a widened deck, a pillar or its entrance are moved to the adjoining beds.
