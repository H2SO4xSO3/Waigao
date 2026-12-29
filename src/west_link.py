"""西教学楼北段。影像可见直廊，两端室内通行空间按漫游需要补建。"""
WEST_X=-75.99
WEST_SOUTH=102.
WEST_NORTH=118.50
WEST_WIDTH=4.26
WEST_Q=2.36
WEST_LOW_X=-93.36
WEST_LOW_D=28.94
WEST_LOW_Y=WEST_NORTH+WEST_LOW_D*.5
WEST_LOW_W=58.47
WEST_TURN=WEST_NORTH+9.10
WEST_FOOT=WEST_NORTH+3.10
WEST_TOP=WEST_FOOT+3.60

def west_branch():
    return dict(tag='西教学楼 · 北段',x=WEST_X,y0=WEST_SOUTH,y1=WEST_NORTH,levels=3,width=WEST_WIDTH,
                face=1,kind='plain',south=(-102,95),north=(WEST_LOW_X,WEST_LOW_Y),through=True)

def west_void_shell(x,y,w,d,h,finish,skirt=0.,is_low=False):
    # The lower three storeys have real openings instead of glass applied to a solid wall.
    half=WEST_Q if is_low else 1.86
    a,b=x-w/2,x+w/2
    front=y-d/2
    back=y+d/2
    cut=min(h,11.60)
    for u,v in [(a,WEST_X-half),(WEST_X+half,b)]:
        box((u+v)/2,y,h/2,v-u,d,h,finish)
    if is_low and back>WEST_TURN:
        box(WEST_X,(back+WEST_TURN)*.5,cut/2,half*2,back-WEST_TURN,cut,finish)
    if h>cut:box(WEST_X,y,(h+cut)*.5,half*2,d,h-cut,finish)
    if skirt>0:
        for u,v in [(a,WEST_X-half),(WEST_X+half,b)]:
            box((u+v)/2,y,skirt/2,v-u,d+.04,skirt,'B9B9B3')

def west_frame(x,y,z,faceSign=1,span=1.86):
    # A pair of fixed sidelights leaves a 2.54 m clear opening in the centre.
    frame='364454'
    for s in (-1,1):
        for a in (span-.048,1.293):
            box(x+a*s,y,z+1.486,.092,.184,2.972,frame)
            box(x+a*s,y+faceSign*.096,z+1.487,.026,.018,2.885,'9CA6AF')
        w=span-1.382
        if w>.02:
            X=x+s*(1.335+w*.5)
            box(X,y,z+1.411,w,.066,2.806,'glass3')
            box(X,y,z+.243,w,.114,.486,'65717A')
            box(X,y,z+1.363,w,.103,.064,frame)
        box(x+s*1.254,y,z+.012,.062,.235,.023,frame)
    box(x,y,z+2.815,span*2,.096,.365,'glass2')
    for h in (2.626,2.983):box(x,y,z+h,span*2,.178,.086,frame)
    box(x,y,z+3.204,span*2,.207,.38,'E2E1DB')
    box(x,y,z+3.015,span*2,.211,.041,'ACB5BB')
    for s in (-1,0,1):box(x+1.295*s,y,z+2.814,.061,.125,.373,frame)
    box(x,y,z+.006,2.493,.175,.012,'919792')

def west_passage():
    x=WEST_X
    group('西区连廊 ｜ 教学楼穿堂与北侧门套')
    a,b=90.695,WEST_SOUTH
    for j in range(3):
        z=class_deck(j)
        box(x,(a+b)/2,z-.15,3.72,b-a,.30,'C9CAC5')
        box(x,(a+b)/2,z+3.432,3.72,b-a,.282,'DFE0DD')
        for yy in (92.2,95.95,99.70):
            box(x,yy,z+3.245,1.34,.453,.094,'858D94')
            box(x,yy,z+3.193,1.225,.357,.027,'lamp_cool')
            luminaire('教学楼 · 穿堂灯',x,yy,z+3.146,5.819,1.42,(.972,.971,1.),-1)
        for s in (-1,1):
            X=x+s*1.842
            box(X,(a+b)/2,z+.192,.046,b-a,.384,'6D777D')
            box(X,(a+b)/2,z+1.08,.048,b-a,.082,'899397')
            for yy in (93.44,98.86):
                box(X-s*.032,yy,z+1.30,.11,1.505,2.60,'4D555C')
                box(X-s*.096,yy,z+1.24,.058,1.338,2.481,'637E87')
                box(X-s*.131,yy,z+1.64,.029,1.072,.886,'glass2')
                box(X-s*.155,yy+.413,z+.98,.098,.201,.048,'DEE3DF')
            box(x+s*1.534,(a+b)/2,z+.002,.076,b-a,.004,'868D8F')
        for i in range(1,11):
            box(x,a+(b-a)*i/11,z+.0015,3.66,.013,.003,'A2A7A5')
        west_frame(x,b-.026,z,1)
    # The two shallow steps at the sides only flank the central opening under the bridge.
    group('西区连廊 ｜ 廊下东西通道和两侧石踏步')
    mid=(WEST_NORTH+WEST_SOUTH)/2
    for s in (-1,1):
        box(x+s*(WEST_WIDTH*.5+.224),mid,.075,.448,4.52,.15,'B7BAB8')
        box(x+s*(WEST_WIDTH*.5+.384),mid,.151,.043,4.52,.003,'949899')
        box(x+s*(WEST_WIDTH*.5+1.964),mid,.017,3.48,4.52,.034,'D3D3CC')
        for i in (-1,1):
            box(x+s*(WEST_WIDTH*.5+2.08),mid+i*2.226,.037,3.18,.07,.006,'ABB0AF')
    flush()

def west_stair():
    # Insert a compact switchback stair entirely inside the low block. This is an
    # inferred playable connection, not a surveyed interior layout.
    x=WEST_X;w=WEST_Q
    a=WEST_NORTH;u=WEST_FOOT;v=WEST_TOP;b=WEST_TURN
    h=3.92
    g='D1D0C9'
    group('西区连廊 ｜ 北端三层门厅与转向平台')
    for j in range(3):
        z=class_deck(j)
        box(x,(a+u)/2,z-.15,2*w,u-a,.30,g)
        box(x,(a+u)/2,z+3.426,2*w,u-a,.215,'E9E7DE')
        box(x,(a+u)/2,z+3.296,1.181,.28,.057,'BBCECF')
        for s in (-1,1):
            # Main jambs fill the area between the portal and the enclosing shell.
            box(x+s*(w+1.862)*.5,a+.047,z+1.64,w-1.862,.231,3.28,'F0EFE7')
            box(x+s*(w-.026),(a+u)/2,z+.184,.054,u-a,.368,'828788')
            box(x+s*(w-.036),(a+u)/2,z+1.066,.071,u-a,.075,'95A5A5')
            box(x+s*1.722,(a+u)*.5,z+.001,.085,u-a,.002,'858D8A')
        for k in range(1,4):box(x,a+(u-a)*k/4,z+.001,w*2,.015,.002,'ADABA4')
        west_frame(x,a+.034,z,-1)
        if j==2:continue
        # Plenty of clear turning depth beyond the central spine.
        mid=z+h/2
        box(x,(v+b)*.5,mid-.129,w*2,b-v,.258,g)
        box(x,(v+b)*.5,mid+3.556 if j==0 else 11.49,2*w,b-v,.137,'E4E4DB')
        barz=mid+3.461 if j==0 else 11.386
        box(x,(v+b)*.5,barz,1.14,.393,.067,'BBCECF')
        box(x,b-.049,mid+.196,2*w,.10,.392,'737E82')
        # Two small wayfinding signs remain visible from the respective flight,
        # even when the centre divider is directly ahead.
        for s in (-1,1):
            sx=x+s*1.19
            box(sx,b-.075,mid+1.55,1.342,.152,.704,'255752')
            box(sx,b-.163,mid+1.55,1.269,.035,.621,'2A655F')
            label=str(j+(2 if s<0 else 1))+'F'
            textmesh(label,sx+.152,b-.191,mid+1.55,.619,.364,'F6F3E3','arialbd.ttf',depth=.009)
            cx=sx-.365
            box(cx,b-.19,mid+1.55,.043,.018,.267,'F9D288')
            for k in (-1,1):
                rod((cx,b-.19,mid+1.55-s*.142),
                    (cx+k*.114,b-.19,mid+1.55-s*.028),.024,'F9D288',8)
        # A strip parallel to the back wall ties both flights together visually.
        box(x,b-.319,mid+.003,2*w-.1,.095,.006,'9F9F99')
    group('西区连廊 ｜ 楼内双跑楼梯 · 每层二十四级')
    # The first flight rises on the west and returns on the east. Tread widths
    # and nosing runs keep the 0.27 m player from touching the following rise.
    count=12
    run=(v-u)/count
    rise=h/(2*count)
    box(x,(u+v)/2,4.67,.164,v-u,9.34,'DBDAD2')
    box(x,(u+v)/2,9.375,.205,v-u+.044,.072,'657074')
    box(x,u-.035,4.635,.179,.072,9.27,'B4BEC2')
    for j in range(2):
        zbase=class_deck(j)
        for d in (1,-1):
            bottom=zbase+(0 if d>0 else h/2)
            left=u if d>0 else v
            xx=x-d*(w+.082)*.5
            for i in range(count):
                yy=left+d*(i+.5)*run
                z=bottom+(i+1)*rise
                low=.002 if j==0 else z-.355
                box(xx,yy,(z+low-.038)/2,w-.082,run,z-low-.038,'A8ADA9')
                box(xx,yy-d*.006,z-.019,w-.083,run+.012,.038,g)
                box(xx,yy-d*(run/2-.049),z+.0016,w-.151,.038,.0032,'8A908C')
            for s in (-1,1):
                X=xx+s*((w-.082)/2-.105)
                def at(t):return X,left+d*(t*run),bottom+.983+(t+.47)*rise
                P=at(.18);Q=at(count-.18)
                rod(P,Q,.042,'596367',9)
                for t in (1.25,5.25,9.75):
                    X0,Y0,Z0=at(t)
                    rod((X0,Y0,Z0-.052),(X0+s*.089,Y0,Z0-.127),.027,'767F80',7)
    # Block accidental falls from the blind half of the top landing.
    box(x-w/2,u+.049,class_deck(2)+.515,w-.082,.106,1.03,'D2D2CA')
    box(x-w/2,u+.049,class_deck(2)+1.064,w-.083,.153,.074,'697679')
    flush()

