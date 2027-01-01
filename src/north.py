"""生活区与西北侧。以校门中轴为原点，北向为正。边界和建筑平面源于外观影像估算。"""
# Recesses between the ends of the paired dormitories and the through
# road, read from south to north. End walls alternate west/east. Positive
# side means that the crown is trained eastward, away from a west wall.
gable_beds=((-54.465,-52.055,192.82,210.10,1),
            (-43.945,-41.535,216.73,233.86,-1),
            (-54.465,-52.055,241.46,258.61,1),
            (-43.945,-41.535,262.32,279.45,-1))

north_yards=[('西院',-88.,201.7,250.),('东院',-8.,225.4,270.9)]
north_blocks=[(name+end,x,y) for name,x,a,b in north_yards for end,y in [('南楼',a),('北楼',b)]]
north_back=[('西北折楼',-80.35,291.45),('北侧折楼',-3.86,315.05)]
def north_shells():
    r=random.Random(3574)
    white='F1EFE6'
    warm='E8E5DC'
    light='F4F4EE'
    chalk='FAF9F3'
    rim='CBCFCB'
    thin='ADB7B8'
    slate='485159'
    graphite='343D46'
    navy='263844'
    vault='737E88'
    height=19.84
    level=3.24
    half=33.45
    depth=8.725
    def repeat(coords,part):
        o=flush()
        for i,(tag,x,y) in enumerate(coords):
            p=add(tag+' ｜ '+part,o.data) if i else o
            p.location=(x,y,0)
            p.name=tag+' ｜ '+part
    def flashing(x,y,z,w,d,ht=.73,wall=white,cope=rim):
        for side in (-1,1):
            for X,Y,W,D in [(x+side*(w/2-.092),y,.184,d),(x,y+side*(d/2-.092),w-.37,.184)]:
                box(X,Y,z+ht/2,W,D,ht,wall)
                box(X,Y,z+ht,W+.088,D+.086,.086,cope)
    def condensate(x,y,z,s):
        box(x,y+s*.207,z,.803,.429,.536,'D9DEDA')
        box(x,y+s*.461,z-.237,.84,.077,.059,thin)
        rod((x-.076,y+s*.423,z),(x-.076,y+s*.447,z),.19,'808B89',12)
        rod((x-.076,y+s*.446,z),(x-.076,y+s*.456,z),.058,'B9BFBF',8)
        for m in (-1,1):
            box(x+m*.294,y+s*.236,z-.299,.047,.56,.057,slate)
    def longpane(x,y,z,s,w,h,rail=True):
        def b(u,v,m,a,d,t,key):
            box(x+u,y+s*v,z+m,a,d,t,key)
        # Deep reveals, aluminium transom and a casement with a slimmer light.
        b(0,.03,0,w+.198,.146,h+.157,navy)
        b(0,.117,0,w,.064,h,r.choice(('glass2','glass','glass2','glass2')))
        b(0,.17,h*.25,w,.046,.047,thin)
        b(w*.082,.165,-.123*h,.051,.051,.754*h,'99A7AE')
        b(-w*.307,.158,.377*h,.031,.049,h*.25,slate)
        b(0,.184,-h/2-.087,w+.38,.453,.114,rim)
        for k in (-1,1):
            b(k*(w/2+.121),.136,.027,.095,.299,h+.278,white)
        if rail:
            for u in (-.476,-.244,0,.244,.476):
                b(u*w,.424,-.5*h+.33,.03,.048,.676,graphite)
            for m in (.081,.411,.677):
                b(0,.427,-.5*h+m,w+.063,.043,.038,graphite)
    group('宿舍立面 ｜ 米白饰面和成对的窗')
    box(0,0,height/2,55.28,2*depth,height,white)
    box(0,0,1.818,55.47,2*depth+.136,3.636,slate)
    box(0,0,.247,55.53,2*depth+.22,.49,'777E7E')
    box(0,0,3.624,55.78,2*depth+.63,.204,light)
    for s in (-1,1):
        y=depth*s
        for j in range(8):
            X=(j-3.5)*6.694
            for i in range(6):
                z=1.955 if not i else 5.287+(i-1)*level
                for side in (-1,1):
                    x=X+side*1.593
                    longpane(x,y+s*(.066 if not i else 0),z,s,2.019,1.931 if i else 2.207,rail=i>0)
                if i>0:
                    condensate(X,y,z-.622,s)
                    box(X,y+.057*s,z+.411,.283,.128,.919,'5B676C')
                    box(X,y+.14*s,z+.451,.197,.034,.78,'354650')
                else:
                    box(X,y+.155*s,1.802,.328,.22,3.446,'6D7376')
            if j<7:
                xx=(j-3)*6.694
                box(xx,y+s*.03,11.709,.094,.093,16.045,'C4C9C9')
                if j%2:
                    rod((xx,y+s*.136,3.75),(xx,y+s*.136,19.927),.052,'BEC4C3')
        for k in range(1,6):
            box(0,y+s*.039,3.641+k*level-.073,55.416,.121,.097,'DBDCD7')
        # 宿舍长边两面均是连续的窗列，出入经楼端的门廊。
    repeat(north_blocks,'学生宿舍 · 成对外窗与护栏空调')
    group('端墙与楼梯')
    # Each end is a stair hall. Rails sit in front of the flights, behind the return of the gable.
    for a in (-1,1):
        def B(x,y,z,w,d,h,k):
            box(a*x,y,z,w,d,h,k)
        B(30.227,0,height/2,5.198,8.946,height,warm)
        B(32.934,0,height/2,.209,13.335,height,graphite)
        B(33.076,0,10.03,.199,1.487,17.778,navy)
        for i in range(6):
            z=1.84 if i==0 else 3.64+(i-.5)*level
            B(33.204,0,z,.119,1.231,2.862,'glass2')
            B(33.27,0,z,.089,.063,2.922,thin)
            for k in (-1,1):
                B(33.283,0,z+.727*k,.072,1.291,.068,thin)
        for s in (-1,1):
            B(33.28,s*6.838,10.285,.34,.648,20.57,white)
            B(33.233,s*.806,10.271,.437,.244,20.54,light)
            B(32.994,s*7.197,10.12,.901,.395,20.24,white)
            B(27.934,s*6.544,9.941,.662,4.11,19.882,warm)
            B(32.607,s*8.117,9.945,.377,1.396,19.89,white)
            B(30.411,s*4.548,9.86,4.512,.101,19.72,'69747B')
            for i in range(6):
                floor=0 if not i else 3.64+(i-1)*level
                ht=3.64 if not i else level
                B(30.321,6.587*s,floor+.124,4.612,4.211,.248,'D2D5CF')
                B(30.321,8.634*s,floor+.205,4.877,.185,.404,white)
                B(28.783,4.627*s,floor+1.312,1.519,.104,2.216,'2D3B43')
                for m in range(2):
                    direction=1 if not m else -1
                    off=7.379 if m==0 else 5.583
                    for k in range(9):
                        t=(k+.5)/9
                        B(30.343+direction*(t-.5)*2.836,off*s,
                          floor+.134+m*ht*.5+t*ht*.5,.319,1.573,.203,'A6ADAC')
                    B(30.343+direction*1.826,off*s,floor+(m+1)*ht/2+.119,.857,1.66,.236,rim)
                    rod((a*(30.343-direction*1.418),s*(off+.734),floor+1.022+m*.5*ht),
                        (a*(30.343+direction*1.418),s*(off+.734),floor+1.022+(m+1)*.5*ht),.04,slate)
                for k in range(14):
                    B(28.278+.316*k,8.523*s,floor+.766,.035,.05,.988,slate)
                for dz in (.498,.792,1.278):
                    B(30.325,8.523*s,floor+dz,4.201,.064,.05,graphite)
                B(32.444,8.261*s,floor+1.636,.114,.144,3.266,rim)
            B(30.351,s*6.674,height-.075,4.495,4.226,.244,white)
    repeat(north_blocks,'两端敞开楼梯间 · 竖向长窗')

    group('山墙镂空')
    for a in (-1,1):
        def strip(y1,y2,z1,z2):
            if z2-z1>.001 and y2-y1>.001:
                box(a*33.289,(y1+y2)/2,(z1+z2)/2,.323,y2-y1,z2-z1,white)
        for s in (-1,1):
            cols=sorted(s*(v+m*.439) for v in (2.282,5.079) for m in (-1,0,1))
            l,rgt=sorted((s*.924,s*6.539))
            t=0.
            for i in range(6):
                ctr=1.927 if i==0 else 3.64+(i-.5)*level
                for k in (-1,0,1):
                    z=ctr+k*.439
                    strip(l,rgt,t,z-.144)
                    prev=l
                    for y in cols:
                        strip(prev,y-.144,z-.144,z+.144)
                        prev=y+.144
                    strip(prev,rgt,z-.144,z+.144)
                    t=z+.144
            strip(l,rgt,t,20.574)
        box(a*33.267,0,.367,.373,1.591,.734,slate)
        box(a*33.292,0,19.94,.384,1.56,1.264,white)
        # Small circular end-wall ornament. No unsupported characters or room numbering.
        rod((a*33.477,0,19.919),(a*33.577,0,19.919),.509,slate,24)
        rod((a*33.554,0,19.919),(a*33.609,0,19.919),.427,'F3E8C7',24)
        for i in range(12):
            t=pi*i/6
            box(a*33.619,.36*cos(t),19.919+.36*sin(t),.03,.051,.058,slate)
        rod((a*33.632,0,19.919),(a*33.632,-.171,20.053),.025,graphite)
        rod((a*33.632,0,19.919),(a*33.632,.261,20.082),.018,graphite)
        box(a*33.247,0,20.618,.619,14.913,.155,light)
        box(a*33.247,0,20.741,.482,14.811,.091,vault)
    repeat(north_blocks,'山墙实孔花格 · 端部圆饰')

    def roof_box(x,y,z,w,d,h):
        box(x,y,z+h/2,w,d,h,white)
        box(x,y,z+.13,w+.15,d+.14,.259,'929A99')
        box(x,y,z+h+.019,w+.352,d+.363,.23,light)
        box(x,y,z+h+.149,w+.167,d+.173,.089,slate)
        box(x,y,z+h+.21,w-.344,d-.403,.068,'B4B5B1')
        for s in (-1,1):
            if w>=3.7:
                for k in (-1,1):
                    box(x+k*.742,y+s*(d/2+.033),z+h*.57,1.107,.095,1.273,navy)
                    box(x+k*.742,y+s*(d/2+.091),z+h*.578,.982,.04,1.145,'glass')
                    box(x+k*.742,y+s*(d/2+.121),z+h*.578,.053,.036,1.15,rim)
        box(x+w*.5+.046,y,z+1.101,.104,1.42,2.19,'607078')
        for j in range(6):box(x+w*.5+.113,y,z+1.3+j*.126,.053,1.196,.066,slate)
    def flue(x,y,z,h=.818):
        box(x,y,z+h*.5,.824,.87,h,'C6CAC6')
        box(x,y,z+h+.052,.736,.758,.176,slate)
        box(x,y,z+h+.216,.999,1.037,.158,'DBDBD5')
    group('宿舍顶面')
    box(0,0,height-.012,65.491,17.58,.222,white)
    box(0,0,height+.114,64.414,17.051,.071,'roof_slab')
    flashing(0,0,height+.061,65.32,17.544,.653,white,thin)
    for i in range(-16,17):
        box(i*1.974,0,height+.157,.025,16.951,.022,'A09F9C')
    for i in range(-4,5):
        box(0,i*1.87,height+.16,64.43,.026,.024,'B6B3AB')
    for s in (-1,1):
        roof_box(29.202*s,.42,height+.126,5.479,10.92,3.172)
        roof_box(21.31*s,3.969,height+.13,4.384,4.09,2.504)
        box(s*25.123,3.951,height+1.329,3.33,3.397,2.57,warm)
        box(s*25.123,3.951,height+2.651,3.36,3.597,.121,rim)
        for q in (-1,1):
            box(29.422*s,q*6.481,height+3.14,6.445,2.32,.193,white)
            for x in (26.818,31.941):
                box(x*s,q*7.141,height+1.664,.206,.206,3.146,white)
        for i in range(4):
            flue(s*(3.445+6.679*i),-5.944,height+.142)
            flue(s*(3.389+4.315*i),5.682,height+.142,.614)
        for k in range(3):
            u=s*(13.181+1.619*k)
            box(u,.742,height+.796,1.393,2.074,1.258,'929B9C')
            box(u,.742,height+1.453,1.443,2.144,.155,thin)
            for a in (-1,1):
                rod((u,.742+a*.443,height+1.512),(u,.742+a*.443,height+1.601),.416,slate,16)
                rod((u,.742+a*.443,height+1.591),(u,.742+a*.443,height+1.61),.134,thin,10)
        for j in (-1,1):
            y=.51*j
            rod((s*1.376,y,height+.568),(s*23.66,y,height+.568),.093,'A9AEAC')
        for j in range(7):box(s*(1.53+j*3.643),0,height+.346,.203,1.572,.411,'8E9696')
        box(s*.342,0,height+.643,.224,17.497,1.087,'A9ADAC')
        box(s*.342,0,height+1.217,.297,17.644,.096,'D8DAD4')
        for x in (2.78,24.7):
            rod((x*s,-8.565,height+.31),(x*s,-8.565,height+2.66),.027,thin)
        rod((s*2.78,-8.565,height+2.66),(s*24.7,-8.565,height+2.66),.013,thin)
    repeat(north_blocks,'女儿墙 · 梯屋 · 排气道与设备')


    # 连接同院的南北两楼，东西端各有一座。门廊中部保留地面贯通。
    for name,x,start,end in north_yards:
        middle=(start+end)*.5
        run=end-start-2*depth
        for side,label in [(-1,'西'),(1,'东')]:
            group(name+' ｜ '+label+'侧双层连廊和门洞')
            X=x+side*30.297
            def B(u,v,z,w,d,h,k):
                box(X+side*u,middle+v,z,w,d,h,k)
            B(0,0,.065,4.29,run,.129,'portico_stone')
            B(0,0,3.598,4.416,run+.084,.283,'AAB2B5')
            B(0,0,6.965,4.927,run+.083,.354,white)
            B(0,0,7.171,4.653,run-.015,.083,'AEB5B2')
            for z in (3.456,6.787):
                for i in range(-2,3):
                    v=run*i/5
                    B(0,v,z-.046,1.04,.354,.092,'636969')
                    B(0,v,z-.099,.984,.31,.026,'lamp_warm')
                    luminaire('生活区 · 过廊吸顶灯',X,middle+v,z-.139,6.112,1.259,(1.,.906,.727),-1)
            for a in [-1,1]:
                B(2.03*a,0,3.471,.383,run,.477,light)
                B(2.029*a,0,6.803,.388,run,.425,light)
                B(2.196*a,0,7.34,.178,run,.458,white)
                B(2.196*a,0,7.578,.237,run,.079,thin)
                for i in range(-3,4):
                    v=(run/2-.27)*(i/3)
                    if i==0:continue
                    B(a*1.99,v,3.494,.388,.422,6.954,white)
                    B(a*1.99,v,.391,.487,.511,.782,slate)
                B(a*1.985,0,3.939,.244,run,.464,white)
                for z in (4.276,4.54,4.817):B(a*1.998,0,z,.064,run,.064,'51626B')
                for i in range(round(run/.73)+1):
                    B(a*1.99,(i/round(run/.73)-.5)*run,4.443,.058,.061,.834,slate)
                if a<0:continue
                for sgn in (-1,1):
                    B(3.66,sgn*3.404,2.113,.629,.624,4.225,'A5583E')
                    B(3.66,sgn*3.404,.263,.79,.788,.517,slate)
                    B(3.66,sgn*3.404,3.889,.789,.772,.214,'E4C083')
                    B(2.061,sgn*4.238,3.586,.738,.762,7.179,white)
                    B(2.055,sgn*4.238,7.247,.892,.902,.234,light)
                    B(1.942,sgn*4.28,7.641,4.816,.185,.753,light)
            B(2.867,0,4.081,3.325,8.68,.292,white)
            B(2.867,0,4.257,3.369,8.72,.117,graphite)
            B(2.867,0,4.342,3.054,8.39,.082,'ABA99F')
            B(1.388,0,7.58,6.01,9.584,.396,white)
            B(1.388,0,7.806,6.1,9.704,.107,'424F55')
            B(1.388,0,7.907,5.684,9.236,.109,'B2B6B1')
            B(2.204,0,6.683,.532,8.443,1.144,white)
            for k in (-1,1):
                B(2.449,k*2.144,5.23,.14,.183,1.937,light)
            # Ground-level view: a pale fascia with spaced, dark lettering,
            # two red plaques and small recessed lights under the brow.
            B(2.529,0,6.678,.204,6.859,.958,'F0EDE4')
            B(2.561,0,6.149,.295,7.012,.098,'777B78')
            textmesh('学 生 公 寓',X+side*2.659,middle,6.681,4.992,.526,
                     '3E403D','simhei.ttf',depth=.019,angle=side*pi/2)
            for sign in (-1,1):
                B(3.99,sign*3.404,2.211,.074,.377,2.535,'A2352E')
                B(4.037,sign*3.404,2.211,.019,.274,2.387,'BF4535')
                for end in (-1,1):B(4.054,sign*3.404,2.211+end*1.197,.026,.344,.052,'D7AE66')
                B(3.817,sign*1.721,3.926,.273,.294,.051,'lamp_warm')
                luminaire('宿舍门廊 · 檐下筒灯',X+side*3.817,middle+sign*1.721,3.867,
                          8.43,1.412,(1.,.892,.716),-1)
            flush()


    # 后排的平面不像南侧的直板楼。东西单元错进约八米，各分成两段凸窗。
    group('北侧错层楼群')
    hh=19.379
    for s in (-1,1):
        x,y=s*16.14,s*4.083
        box(x,y,hh/2,32.269,12.965,hh,white)
        box(x,y,1.663,32.334,13.096,3.326,'666F74')
        box(x,y,hh+.031,32.472,13.253,.277,rim)
        box(x,y,hh+.194,32.27,13.157,.12,'ACB1AF')
        for k in [-1,1]:
            X=x+k*7.891
            box(X,y-7.825,hh/2,12.215,3.607,hh,white)
            box(X,y-7.831,1.659,12.269,3.739,3.317,'697176')
            box(X,y-7.825,hh+.066,12.563,3.977,.291,thin)
            box(X,y-7.825,hh+.249,12.44,3.774,.128,'B4B4AE')
            for j in range(6):
                z=1.893+j*3.158
                for i in (-1,1):
                    xx=X+i*3.019
                    yy=y-9.648
                    box(xx,yy-.081,z,4.833,.302,2.435,graphite)
                    box(xx,yy-.261,z,4.556,.084,2.2,r.choice(('glass2','glass','glass2')))
                    for p in (-1,0,1):
                        box(xx+p*1.138,yy-.333,z,.071,.069,2.281,thin)
                    box(xx,yy-.344,z+.567,4.693,.076,.067,thin)
                    box(xx,yy-.198,z+1.327,5.136,.692,.182,white)
                    box(xx,yy-.261,z-1.262,5.427,.734,.252,white)
                    for p in range(8):
                        box(xx+(p-3.5)*.662,yy-.568,z-.717,.039,.039,.846,navy)
                    for p in (-.322,-.677):box(xx,yy-.579,z+p,4.814,.044,.052,graphite)
                    longpane(xx,y+6.52,z,1,2.672,1.862,False)
                    condensate(xx+i*1.951,y+6.52,z-.52,1)
                box(X,yy-.129,z,.673,.338,3.173,white)
            for i in (-1,1):
                xx=X+i*5.933
                box(xx,y-9.77,9.703,.568,.437,19.406,white)
                box(xx,y-7.909,hh+.533,.219,3.625,.621,slate)
                flue(X+4.467*i,y-4.014,hh+.254,.753)
            box(X,y-9.684,hh+.533,12.565,.232,.672,slate)
            box(X,y-9.684,hh+.886,12.637,.282,.086,rim)
        for j in range(6):
            z=1.91+j*3.158
            box(x,y-6.52,z,2.93,.188,2.745,'39454D')
            longpane(x,y-6.62,z,-1,2.037,2.133,False)
            for k in (-1,1):
                longpane(x+15.101*k,y+6.512,z,1,1.283,2.06,False)
            for i in (-1,0,1):
                box(x+16.206*s,y+3.555*i,z,.19,1.781,2.132,navy)
                box(x+16.313*s,y+3.555*i,z,.047,1.632,1.937,'glass2')
                box(x+16.346*s,y+3.555*i,z,.071,.061,1.958,thin)
                box(x+16.364*s,y+3.555*i,z-1.114,.415,1.926,.129,rim)
        for i in (-1,1):
            box(x+16.063*i,y,hh+.533,.217,13.127,.664,slate)
            box(x+16.063*i,y,hh+.881,.255,13.171,.082,rim)
            box(x+15.833*i,y-6.47,9.71,.327,.505,19.4,rim)
            box(x+7.694*i,y-6.471,hh+.586,15.478,.264,.598,slate)
        box(x,y+6.438,hh+.542,32.442,.264,.622,slate)
        box(x,y+6.438,hh+.87,32.448,.303,.08,rim)
        roof_box(x,y+1.641,hh+.264,5.95,5.536,2.761)
        box(x,y+4.182,hh+3.315,4.538,.188,.711,slate)
        for j in (-1,0,1):flue(x+j*10.443,y-2.854,hh+.262)
        for k in (-1,1):
            X=x+11.294*k
            roof_box(X,y+3.386,hh+.258,3.297,3.188,2.241)
            for j in (-1,1):
                flue(X+2.952*j,y+2.737,hh+.261,.934)
        for j in (-1,1):
            box(x,y+j*.312,hh+.521,31.844,.176,.411,rim)
    repeat(north_back,'错位楼体 · 四组凸窗和深色檐线')


    def east_front(x,y,d,h,canteen):
        # On the west approach to the gym the two silhouettes are quite
        # different. Keep each set of jambs inside its own end wall.
        def B(u,v,z,w,t,height,mat):
            box(x+u,y+v,z,w,t,height,mat)
        def glazing(c,z,width,height,n,front=.271,mat='glass2',transom=True):
            B(front-.137,c,z,.273,width+.149,height+.136,navy)
            for k in range(n):
                Y=c+width*((k+.5)/n-.5)
                B(front+.009,Y,z,.055,width/n-.049,height,mat)
            if transom:B(front+.041,c,z+height*.24,.048,width,.051,thin)
            B(front-.039,c,z-height*.5-.085,.398,width+.289,.086,rim)
        # Limestone cladding wraps the dark plinth, including the stair corner.
        B(.104,0,h*.499,.219,d-.114,h*.997,white)
        B(.166,0,.332,.211,d-.116,.662,'5E6465')
        B(.21,0,h+.689,.217,d+.056,.415,'62696C')
        B(.185,0,h+.939,.338,d+.198,.088,thin)
        if canteen:
            # Northern stair tower with a continuous glazed lantern above the parapet.
            t=d*.5-2.656
            W=4.91
            B(-1.974,t,(h+3.706)*.5,4.919,W,h+3.706,chalk)
            B(.457,t,.318,.163,W+.083,.64,'606565')
            for z in (4.275,8.398,12.287):
                B(.484,t,z,.131,W+.04,.128,'848E8D')
            glazing(t,4.181,2.264,7.412,3,.555)
            glazing(t,9.593,2.212,1.958,3,.555,'glass3')
            for a in (-1,1):
                B(-1.97+a*2.446,t,h+3.077,.14,4.853,1.136,slate)
                B(-1.97,t+a*2.454,h+3.077,4.779,.141,1.136,slate)
                for j in range(-2,3):
                    B(-1.97+a*2.508,t+.925*j,h+3.072,.079,.862,1.016,'glass3')
                    B(-1.97+.925*j,t+a*2.518,h+3.072,.862,.079,1.016,'glass3')
            B(-1.97,t,h+3.827,5.483,5.489,.278,'DFE0DB')
            B(-1.97,t,h+3.993,5.561,5.56,.079,'737D7E')
            B(-1.97,t,h+4.058,5.172,5.184,.081,'roof_slab')
            centre=-2.455
            for i in range(6):
                c=centre+(i-2.5)*3.752
                for a in (-1,1):glazing(c+a*.713,10.151,.848,2.277,1,.32)
            for i in range(4):
                glazing(centre+(i-1.5)*5.672,6.351,4.921,2.313,5,.32,'glass2',False)
            for a in (-1,1):glazing(centre+a*9.653,2.038,2.674,2.526,3,.327)
            width=15.769
            name='二餐'
        else:
            # From south to north: four high windows, a vertical strip of
            # glass and three recessed square screens at the blind corner.
            centre=-3.166
            for i in range(4):
                glazing(centre+(i-1.5)*1.861,9.137,.966,2.316,1,.325)
            glazing(centre,5.876,6.659,2.061,6,.318,'glass2',False)
            glazing(2.023,5.682,2.537,9.076,3,.323)
            for z in (4.024,7.353):B(.366,2.023,z,.126,2.592,.314,'637077')
            B(.311,5.567,5.673,.22,4.046,11.287,white)
            for level in range(3):
                for j in (-1,0,1):
                    for k in (-1,0,1):
                        v=5.587+k*.962
                        z=2.142+3.522*level+j*.907
                        B(.432,v,z,.048,.454,.378,'A6ABA9')
                        B(.465,v,z+.026,.029,.422,.294,'485257')
                        B(.493,v,z-.15,.083,.477,.054,'DFE2DF')
            width=7.913
            name='超市'

        # A full-width stone portal frames a glazed, recessed shopfront.
        # The canteen threshold spans two bays; the shop has a single one.
        outer=width+.327
        depth=2.486 if canteen else 2.043
        B(.249,centre,1.895,.183,width,3.37,graphite)
        count=16 if canteen else 8
        pitch=(width-1.174)/count
        for j in range(count):
            v=centre+(j-(count-1)/2)*pitch
            B(.356,v,1.816,.078,pitch-.052,2.862,'lobby_glass' if j%4 in (0,3) else 'glass')
            B(.412,v,.392,.081,pitch-.04,.116,thin)
            if j%4 in (1,2):
                B(.441,v+(.327 if j%2 else -.327),1.411,.061,.038,.686,thin)
        B(.428,centre,2.619,.092,width-.729,.073,slate)
        B(.424,centre,1.075,.061,width-1.178,.048,'DECFAB')
        # The first step rises from the terrace, not the road below it.
        for k in range(2 if canteen else 1):
            top=.283+.127*k
            step=depth-.307-.427*k
            B(depth*.5+.09,centre,top-.071,step,outer-.462-.117*k,.142,'888783')
            B(depth*.5+.099,centre,top-.018,step+.018,outer-.445-.117*k,.036,'landing')
            for dt in (.059,.091):
                B((depth+step)*.5+.089-dt,centre,top+.002,.015,outer-.564-.117*k,.004,'595D5C')
        cap=4.38 if canteen else 4.259
        cladding='585F63'
        for a in (-1,1):
            v=centre+a*(outer-.728)*.5
            B(depth*.5,v,1.776,depth,.736,3.545,cladding)
            B(depth*.5,v,.177,depth+.049,.817,.341,'434B4E')
            for j in range(1,6):
                B(depth*.5,v,j*.578,depth+.024,.748,.019,'424A4D')
            B(depth+.019,v,1.438,.047,.351,.538,'ECEBD9')
            B(depth+.046,v,1.627,.027,.326,.097,'8D3432')
            for j in range(3):B(depth+.047,v,1.513-.093*j,.023,.258,.027,'6B7876')
        if canteen:
            B(1.375,centre,1.78,1.777,.37,3.56,'746456')
            B(2.292,centre,1.767,.101,.369,2.444,'966044')
            for a in (-1,1):B(2.347,centre+a*.162,1.77,.032,.043,2.48,'B39364')
        B(depth*.5,centre,(cap+3.48)*.5,depth,outer,cap-3.48,cladding)
        B(depth*.5,centre,cap+.052,depth+.165,outer+.164,.101,rim)
        B(depth*.5,centre,3.473,depth-.065,outer-.979,.079,'444D52')
        for j in range(1,count):
            B(depth+.012,centre+outer*(j/count-.5),(cap+3.48)*.5,.027,.018,cap-3.546,'474F53')
        textmesh(name,x+depth+.058,y+centre,(cap+3.48)*.5,1.631,.536,
                 'D3B077','simhei.ttf',depth=.036,angle=pi/2)
        for a in (-1,1):
            v=centre+a*width*.239
            B(1.254,v,3.409,.196,width*.267,.051,'lamp_warm')
            luminaire(name+' · 门廊',x+1.254,y+v,3.31,7.36 if canteen else 6.23,1.321,(1.,.869,.682),-1)

    def side_store(x,y,w,d,h,tag,kind):
        group('西侧低楼 ｜ '+tag)
        if kind==0:
            # Leave a real entrance and a stairwell in all three layers of the wall.
            west_void_shell(x,y,w,d,h,warm,is_low=True)
            west_void_shell(x,y,w+.086,d+.094,3.84,'4D575D',is_low=True)
            west_void_shell(x,y,w+.179,d+.201,.636,'788183',is_low=True)
        else:
            box(x,y,h/2,w,d,h,warm)
            box(x,y,1.92,w+.086,d+.094,3.84,'4D575D')
            box(x,y,.318,w+.179,d+.201,.636,'788183')
        box(x,y,h,w+.535,d+.461,.311,light)
        box(x,y,h+.198,w-.117,d-.125,.119,'B3B6AF')
        flashing(x,y,h+.11,w+.12,d+.12,.823,white,'989F9D')
        for i in range(1,int(w/2.1)+1):
            box(x-w/2+i*2.064,y,h+.268,.04,d-.47,.023,'9EA69F')
        for i in range(-int(d/3.6),int(d/3.6)+1):
            box(x,y+i*1.721,h+.271,w-.46,.029,.025,'C6C6BD')
        stories=3 if h>10.7 else 2
        rise=h/stories
        bays=int((w-4.249)/4.29)
        pitch=(w-4.24)/bays
        for s in (-1,1):
            yy=y+s*d*.5
            for j in range(stories):
                z=(j+.526)*rise
                for i in range(bays):
                    X=x+pitch*(i-(bays-1)/2)
                    if not j and abs(X-x)<3.25:continue
                    if kind==0 and s<0 and abs(X-WEST_X)<3.71:continue
                    if i in (0,bays-1) and j==stories-1 and kind==0:
                        box(X,yy+s*.055,z,2.96,.164,3.218,white)
                        for a in range(4):
                            for b in range(4):
                                box(X+(a-1.5)*.592,yy+s*.144,z+(b-1.5)*.606,.359,.046,.367,'37444B')
                        continue
                    for sign in (-1,1):
                        longpane(X+sign*.749,yy+s*.05,z,s,1.141,2.604 if kind!=1 else 2.422,False)
                    if i<bays-1:box(X+pitch/2,yy+s*.14,z,.184,.26,rise,'70797B' if not j else light)
                box(x,yy+s*.144,z+rise*.413,w+.121,.313,.135,light if j else thin)
            box(x,yy+s*.061,1.669,6.526,.164,3.3,navy)
            for i in range(6):
                box(x+(i-2.5)*1.03,yy+s*.153,1.815,.982,.107,2.733,'glass2')
            box(x,yy+s*.233,2.657,6.237,.086,.077,thin)
            for j in range(3):
                box(x,yy+s*1.192,.091+j*.152,7.662-j*.389,3.13-.641*j,.163,'B9BCB6')
            # Only the outer ends have projecting canopies. Leave the gap open.
            if s==(-1 if kind==0 else 1):
                box(x,yy+s*1.618,3.542,8.22,3.416,.229,'526168')
                box(x,yy+s*1.609,3.685,8.365,3.558,.098,'BCBFBE')
                for k in (-1,1):
                    rod((x+3.241*k,yy+s*.189,5.326),(x+3.241*k,yy+s*3.069,3.739),.045,slate)
            for k in (-1,1):
                box(x+k*(w/2-.834),yy+s*.085,h*.57,.68,.419,h*.867,white)
            xx=x+s*w*.5
            if s>0:
                east_front(xx,y,d,h,kind==0)
                continue
            n=max(2,round(d/3.627))
            for j in range(stories):
                z=(j+.557)*rise
                for i in range(n):
                    Y=y+d/n*(i-(n-1)/2)
                    box(xx+s*.08,Y,z,.18,2.224,2.544,graphite)
                    box(xx+s*.183,Y,z,.128,2.04,2.34,'glass2' if (i+j)%3 else 'glass')
                    box(xx+s*.251,Y,z,.081,.084,2.379,thin)
                    box(xx+s*.271,Y,z+.61,.077,2.091,.074,thin)
                    box(xx+s*.179,Y,z-1.31,.513,2.436,.133,rim)
        if kind==0:
            for i in (-1,1):
                for j in range(2):flue(x+i*(w/2-8.),y+(j*2-1)*6.73,h+.254,1.061)
            for j in range(4):
                xx=x-w*.331+j*2.98
                box(xx,y+d*.371,h+.896,2.03,2.918,1.259,'B2B9B9')
                for a in (-1,1):
                    rod((xx,y+d*.371+a*.69,h+1.52),(xx,y+d*.371+a*.69,h+1.668),.573,slate,16)
            box(x-2.584,y+9.378,h+.601,w*.58,.647,.667,'929B9B')
        if kind==1:
            roof_box(x-w*.362,y+1.16,h+.271,3.757,5.498,2.222)
            box(x-w*.362,y+1.16,h+2.816,3.92,5.677,.37,'517990')
            for i in range(6):flue(x-w*.251+4.246*i,y+4.536,h+.259,.668)
        flush()
    side_store(WEST_LOW_X,WEST_LOW_Y,WEST_LOW_W,WEST_LOW_D,12.225,'南段 · 二餐',0)
    side_store(-90.91,166.88,44.926,15.562,10.904,'北段 · 超市',1)
    west_stair()

north_shells()

def dorm_path(u):
    # The paving splits around a tapered island, with room to walk on either side.
    v=min(1.,abs(u)/18.9)
    return 2.52+3.21*(.5+.5*cos(pi*v))
def dorm_leaf(u):
    return 2.537*max(0.,1.-(u/8.86)**2)**1.21
def dorm_offset(u):
    return .47*sin(pi*u/8.86)
def yard_paving():
    def rounded(cx,cy,w,d,rad,z,mat):
        p=[]
        for sx,sy,t in [(1,1,0),(-1,1,.5),(-1,-1,1),(1,-1,1.5)]:
            for j in range(8):
                phi=pi*(t+j/14)
                p.append((cx+sx*(w/2-rad)+rad*cos(phi),cy+sy*(d/2-rad)+rad*sin(phi),z))
        face(p,mat)
    def lantern(x,y):
        rod((x,y,.088),(x,y,3.596),.063,slate0)
        rod((x,y,.064),(x,y,.321),.148,'626C70')
        box(x,y,3.64,.295,.293,.47,'lamp_warm')
        luminaire('生活区 · 玻璃庭院灯',x,y,3.64,11.95,1.68,(1.,.854,.648))
        box(x,y,3.901,.404,.406,.082,'53636A')
        box(x,y,3.424,.362,.36,.084,'53636A')
        for a in (-1,1):
            for b in (-1,1):box(x+a*.142,y+b*.14,3.656,.022,.023,.426,slate0)
    slate0='38464D'
    for idx,(name,x,start,end) in enumerate(north_yards):
        group('学生宿舍'+name+' ｜ 东西向园路和中央绿岛')
        y=(start+end)/2
        w=end-start-17.45
        box(x,y,.043,56.36,w-.112,.084,'D3D2C8')
        # Inset pavers are below the lawn surfaces. No path or plinth points at the old false entrance.
        for j in range(-17,18):
            u=j*1.56
            for i in range(-3,4):
                if abs(i*1.53)>dorm_path(u)+.44:continue
                col=('C0C1BA' if (i+j)%2 else 'D4D1C6') if idx else 'C9C9C0'
                box(x+u,y+i*1.53,.088,1.534,1.512,.012,col)
        for sign in (-1,1):
            for u in (-23.,23.):
                lantern(x+u,y+sign*3.976)
            for j in range(110):
                a=-25.85+j*.47;b=a+.47
                def profile(u):
                    d=dorm_path(u)+.812*max(0,(abs(u)-24.)/1.85)**2
                    outer=w*.5-1.92-.844*max(0,(abs(u)-24.)/1.85)**2
                    return [(x+u,y+sign*v,h) for v,h in [(d,.09),(d,.178),(d+.17,.179),(d+.18,.166),
                            (outer-.18,.166),(outer-.17,.179),(outer,.178),(outer,.09)]]
                A,B=profile(a),profile(b)
                for h in range(7):
                    face([A[h],B[h],B[h+1],A[h+1]][::sign],'grass' if h==3 else 'B4B4A9')
                if j in (0,109):
                    line(*(A if not j else B)[0][:2],*(A if not j else B)[-1][:2],.135,.119,.121,'B4B4A9')
            it=81
            for j in range(it):
                def island(u):
                    x0=x+u; y0=y+dorm_offset(u); R=dorm_leaf(u)
                    return [(x0,y0+sign*d,z) for d,z in [(0,.171),(R,.171),(R+.033,.201),(R+.172,.201),(R+.172,.092)]]
                a=-8.86+17.72*j/it
                A,B=island(a),island(a+17.72/it)
                for h in range(4):
                    pts=[A[h],B[h],B[h+1],A[h+1]]
                    if h==0 and j in (0,it-1):pts=[A[0],B[0],B[1] if not j else A[1]]
                    face(pts[::sign],'grass' if not h else 'AEADA3')
            box(x+sign*8.86,y,.15,.071,.347,.109,'B4B4AD')
        flush()
    group('宿舍区校道 ｜ 浅灰路缘 · 林荫带和步行口')
    # Shallow edging bands join each gateway without closing the east-west footpaths.
    for x,lo,hi,width in [(-134,110,272,17.722),(-44.09,284,310,3.24)]:
        spans=[]
        for _,_,a,b in north_yards:
            if x<-100 and a>210:continue
            spans.append(((a+b)/2-5.38,(a+b)/2+5.38))
        bounds=[lo]
        for a,b in sorted(spans):
            if lo<a<b<hi:bounds.extend([a,b])
        bounds.append(hi)
        for a,b in zip(bounds[::2],bounds[1::2]):
            if b-a<3:continue
            rounded(x,(a+b)/2,width,b-a,.987,.044,'B9B7AE')
            rounded(x,(a+b)/2,width-.458,b-a-.458,.891,.066,'grass')
        for side in (-1,1):
            top=.0415
            box(x+side*(width/2+1.081),(lo+hi)/2,top*.5,1.516,hi-lo,top,'walk')
            for a,b in zip(bounds[::2],bounds[1::2]):
                box(x+side*(width/2+.064),(a+b)/2,.056,.129,b-a,.091,'BFBDB3')
    for x,y,w,d in [(-87.31,185.181,64.16,6.01),(-88.1,267.633,62.361,5.769),
                     (-7.613,291.027,61.283,5.04),
                     (-116.09,167.893,4.3,19.386),(-119.18,285.51,8.519,20.88),
                     (-54.128,308.42,12.57,7.112)]:
        if w>40:
            rounded(x,y,w+.25,d+.22,1.11,.072,'CECCBF')
            rounded(x,y,w-.125,d-.11,.94,.081,'grass')
            continue
        for u in (-1,1):
            if w<10 and u<0:continue
            width=(w-5.636)/2 if w>10 else w
            X=x+u*(width/2+2.818) if w>10 else x
            rounded(X,y,width+.246,d+.243,min(d/2-.031,1.17),.072,'CECCBF')
            rounded(X,y,width-.126,d-.112,min(d/2-.156,.95),.081,'grass')
    for x,y0,y1 in [(-127,114,269),(-43.37,281,300)]:
        for y in range(y0,y1,18):
            if min(abs(y-225.85),abs(y-248.15))<5:continue
            lantern(x,y)
    # The four porticoes all have the same relationship between the dark
    # covered floor, the brick forecourt and the slightly lower concrete.
    # Their widths vary with the lane outside each pair of buildings.
    for name,x,start,end in north_yards:
        y=(start+end)*.5
        for s in (-1,1):
            group('宿舍地面 ｜ '+name+('西口' if s<0 else '东口')+' · 门廊、砖地和校道')
            def pad(a,b,v,width,base,height,mat):
                box(x+s*(a+b)*.5,y+v,(base+height)*.5,b-a,width,height-base,mat)
            east=x==-8 and s>0
            west=x==-88 and s<0
            edge=41.648 if east else 37.073 if west else 38.396 if s<0 else 37.498
            kerb=.155
            road=.057 if east else .063
            # West gate and both approaches to the through road: drop the old
            # through kerb where people actually cross into the next lane.
            if not east:
                pad(edge,55.04 if west else 45.03,0,10.752,.004,road,'plaza_lane')
                for j in (-1,1):
                    pad(edge,54.94 if west else 44.98,5.234*j,.158,road,road+.006,'A9A79E')
            # The entry flares under the projecting porch. Keep both side
            # aisles clear, the kerb outside the red pillars, and the paint
            # attached to its supporting surface, including at the step down.
            pad(28.166,34.352,0,8.508,.017,.139,'portico_stone')
            pad(28.231,34.233,0,5.988,.135,.145,'porch_floor')
            for side in (-1,1):
                pad(28.204,34.392,side*3.016,.103,.139,.153,'616763')
                pad(32.444,34.407,side*8.922,9.31,.014,.112,'portico_stone')
            pad(34.219,34.391,0,8.468,.132,.157,'76786F')
            pad(34.391,edge-.226,0,8.468,.016,kerb,'apartment_brick')
            n=10
            for i in range(n):
                v=8.468*((i+.5)/n-.5)
                pad(edge-.226,edge,v,8.468/n-.009,.007,kerb,
                    ('A09D94','9A998F','A5A39B','A7A198')[i%4])
            for j in (-1,1):
                pad(34.391,edge-.226,j*4.101,.135,kerb,kerb+.005,'ACA79D')
                pad(34.402,edge-.23,j*3.748,.085,kerb,kerb+.004,'796F62')
            # Narrow, parallel assembly lanes. Only their ends run onto
            # the grooved concrete. The light transverse line closes the box.
            mark='E5E0CC'
            for j in range(-3,4):
                v=j*.941
                pad(34.46,edge,v,.050,kerb,kerb+.0045,mark)
                pad(edge,edge+.006,v,.05,road,kerb+.004,mark)
                pad(edge+.006,edge+2.95,v,.05,road,road+.0045,mark)
            pad(edge+2.95,edge+3.005,0,5.691,road,road+.0045,mark)
            for side in (-1,1):
                pad(34.363,34.579,side*3.373,.691,.155,.166,'6B6D67')
                for j in range(8):
                    pad(34.375,34.567,side*3.373+(j-3.5)*.081,.035,.163,.171,'93958E')
    flush()

    group('校园西侧 ｜ 细柱长篷与立柱拉杆')
    for k in range(2):
        start,end=[(170.661,218.98),(232.3,257.87)][k]
        x=-138.151
        n=round((end-start)/4.16)
        box(x,(start+end)/2,.082,6.016,end-start+.182,.09,'D5D2C9')
        for i in range(n+1):
            y=start+(end-start)*i/n
            for s in [-1,1]:
                X=x+s*1.748
                box(X,y,1.38,.116,.121,2.74,'6D8188')
                box(X,y,.31,.253,.249,.418,'9C9D9C')
                rod((X,y,2.1),(X+s*.935,y,2.68),.049,'657479')
                rod((X,y,2.122),(x,y,3.008),.046,'6B777A')
            box(x,y,2.666,6.161,.118,.14,'ADBDBF')
        for side in (-1,1):
            for j in range(4):
                p,q=3.081*j/4,3.081*(j+1)/4
                def v(t,y):return (x+side*t,y,2.746+.418*cos(.51*t))
                pts=[v(p,start),v(q,start),v(q,end),v(p,end)]
                face(pts if side>0 else pts[::-1],'DEE4DD')
            box(x+side*3.066,(start+end)/2,2.703,.135,end-start,.167,'8CB0BB')
    flush()
yard_paving()


border_points=[(-760,256),(-185,257),(-153,273),(-147,286),(-138,298.5),(-117,305.9),
               (-78,318.25),(-37,332.25),(4,345.54),(49.67,361.84),(78,370.3),(116,377.5),(153,379.4),(742,382)]
def border_n(x):
    for (a,b),(c,d) in zip(border_points,border_points[1:]):
        if a<=x<=c:
            return b+(d-b)*(x-a)/(c-a)
    return border_points[0 if x<0 else -1][1]
def wet(x):
    return border_n(x)+62+6.4*sin(x/28)+3.718*sin(x/16.6)+7.635*cos(x/46.)
def lake_shore(x):
    u=(x-14.)/404.
    width=max(0.,1-u*u)**.624
    return wet(x)-2.3+width*(215.27+22.7*sin(.022*x)+14.6*cos(.039*x)+4.9*sin(.133*x))
def river_shore(x):
    return 806.1+52.4*cos(.007*x)+12.38*sin(.045*x)+5.029*cos(.127*x)-.031*x
def river_edge():
    group('北侧校界 ｜ 斜向围墙与滨水林带')
    def segment(x,X,lo,hi,z,k):
        face([(x,lo(x),z),(X,lo(X),z),(X,hi(X),z),(x,hi(x),z)],k)
    def towpath(x,offset=0):
        return border_n(x)+27.8+3.028*cos(x/37.7)+offset
    # The dark edge against the trees follows the sloping northern property line.
    for (x,y),(X,Y) in zip(border_points[2:-2],border_points[3:-1]):
        line(x,y,X,Y,.537,2.113,1.061,'687372')
        line(x,y,X,Y,.695,.149,2.162,'C8CAC3')
        n=round(hypot(X-x,Y-y)/5.79)
        for i in range(n):
            t=i/n
            box(x+(X-x)*t,y+(Y-y)*t,1.181,.742,.692,2.361,'606D6E')
        for delta,w,k in [(-4.19,6.722,'grass'),(-9.922,4.23,'walk')]:
            line(x,y+delta,X,Y+delta,w,.041,.061,k)
    xs=sorted(set(list(range(-1000,801,6))+[p[0] for p in border_points]))
    for x,X in zip(xs,xs[1:]):
        segment(x,X,border_n,wet,.127,'63894E')
        segment(x,X,lambda a:wet(a)-6,lambda a:wet(a)-1.715,.142,'8AA25C')
        segment(x,X,lambda a:wet(a)-1.719,lambda a:wet(a)+.29,.145,'C5BE91')
        segment(x,X,wet,lambda a:1160,.062,'river')
        for a,b,c,k in [(-7.143,7.143,.18,'tarmac'),(-.118,.118,.208,'E3C482'),(9.668,13.821,.187,'A15D4A'),(9.753,9.873,.201,'DADEC7'),(13.571,13.697,.202,'DFE1CC')]:
            segment(x,X,lambda t:towpath(t,a),lambda t:towpath(t,b),c,k)
        for a in (-7.221,7.221):
            line(x,towpath(x,a),X,towpath(X,a),.322,.228,.248,'D5D2BE')
        for a in (-3.586,3.586):
            line(x,towpath(x,a),(x+X)/2,towpath((x+X)/2,a),.113,.017,.188,'F3EBD4')
    # Near the school the smaller water surface ends in a belt of reeds
    # and wooded land. The broad river remains visible behind it. This is
    # indicative landscape massing; the far shore was not surveyed.
    group('校北远景 ｜ 内湖、浅滩和黄河间的林带')
    def shore(t,z):
        lo,hi=lake_shore(t),river_shore(t)
        return ((t,lo-.6,.04),(t,lo+3+.76*cos(t),.52),
                (t,lo+7.32+cos(t*.33),.931),(t,lo+14.56,1.73+.419*cos(t*.057)),
                (t,(lo+hi)*.5,2.73+.87*sin(t*.032)),
                (t,hi-32.72,1.815+.41*sin(t*.061)),
                (t,hi-8.49-.98*cos(t*.07),.793),(t,hi+1.29,.048))[z]
    for x,X in zip(xs,xs[1:]):
        for j,col in enumerate(('B5A882','889051','6D8648','587643','657B47','9A9C65','B7B088')):
            face([shore(x,j),shore(X,j),shore(X,j+1),shore(x,j+1)],col)
    # Brick-red walking strip beside the grey bikeway. Keep these distant
    # fixtures out of the close-range local light grid.
    for x in range(-312,332,24):
        a=towpath(x,8.376)
        rod((x,a,.12),(x,a,6.112),.103,'D4D6D0',6)
        rod((x,a,5.743),(x,a-1.18,6.434),.072,'D5DBD7',6)
        box(x,a-1.488,6.458,.354,1.111,.168,'BEC4C6')
        box(x,a-1.601,6.341,.277,.914,.077,'lamp_warm')
    for x in range(-162,150,3):
        poly=[]
        for xx in (x,x+3):
            y=towpath(xx,14.171)
            rod((xx,y,.184),(xx,y,1.329),.071,'85594A',6)
            poly.append((xx,y))
        for z in (.538,1.144):line(*poly[0],*poly[1],.09,.093,z,'895C48')
    group('校北远景 ｜ 滨河路与校界弯角')
    # Wide triangular embankment at the west bend.
    face([(-153,268,.064),(-133,300.9,.064),(-153,322,.064)],'grass')
    box(0,1450,-.432,2600,586,.754,'7E975C')
    for x in range(-109,158,12):
        X=x+12
        y=border_n(x)-12.748
        Y=border_n(X)-12.748
        if x>24:
            a=max(0.,47.4**2-(x-TRACK_X)**2)**.5+315.22
            b=max(0.,47.4**2-(X-TRACK_X)**2)**.5+315.22
            if x>142:a,b=335,335
        else:
            a,b=y-5.849,Y-5.849
        if max(a,b)<min(y,Y)+1.9:
            face([(x,a,.045),(X,b,.045),(X,Y,.045),(x,y,.045)],'grass')
    flush()
def plant_north():
    section('07B  学生宿舍 ｜ 两院花园与校北林带')
    state=rng.getstate()
    rng.seed(14816)
    def hedge(x,y,r,t=2,h=None):
        plant_hedge(x,y,.134+r*.71,t,r,h if h else r*.774)
    for idx,(name,x,start,end) in enumerate(north_yards):
        y=(start+end)/2
        half=(end-start-17.45)*.5
        for sign in (-1,1):
            # Parallel rows set off the walls, with an open footpath under the bridges.
            for j in range(-23,24):
                u=1.057*j
                plant_hedge(x+u,y+sign*(half-2.81),.559,2,.713,.442,.547)
            for j in range(-32,33):
                u=.739*j
                plant_hedge(x+u,y+sign*(dorm_path(u)+.764),.424,3 if idx else 2,.508,.326,.477)
            for j in range(-11,12):
                u=.721*j
                plant_hedge(x+u,y+dorm_offset(u)+sign*max(0,dorm_leaf(u)-.399),.50,2,.499,.379,.468)
            # In the west court the trees stand between the paired window bays,
            # leaving a direct sight line to the continuous ground-floor glazing.
            for j in range(-3,4 if idx else 3):
                u=j*6.18+sign*.856 if idx else (j+.5)*6.694
                v=half-4.75+(.41 if j%2 else -.329)
                tree(x+u,y+sign*v,rng.uniform(.84,1.068) if idx else rng.uniform(.456,.626),(1,0,3,1)[(j+idx)%4],.155)
            for j in (-1,1):
                tree(x+j*23.343,y+sign*(half-5.532),.79 if idx else .543,3,.162)
                for i in range(4):hedge(x+j*(21.21+i*.827),y+sign*(6.299+.445*i),.606,0)
        if idx:tree(x+.19,y,1.397,1,.163)
        else:
            for j in range(12):
                u=(j-5.5)*.78
                plant_hedge(x+u,y+.974*sin(.69*u),.646,0 if j%4 else 3,.699,.529,.636)
    for j in range(20):
        y=115.93+7.944*j
        if min(abs(y-225.85), abs(y-248.15)) < 5.5:continue
        tree(-129.463,y,rng.uniform(1.236,1.842),rng.choice((1,2,3)))
        tree(-144.259,y+1.623,rng.uniform(1.13,1.67),rng.choice((1,3,4)))
        if 166<y<258:continue
        tree(-136.24,y,rng.uniform(1.16,1.61),rng.choice((0,1,2)))
    for x in range(-114,-64,6):
        tree(x,185.42,rng.uniform(.692,.867),3,.081)
        tree(x,267.09,rng.uniform(.853,1.258),1)
    for x in range(-32,18,6):
        tree(x,291.08,rng.uniform(1.1,1.323),rng.choice((0,1)),.081)
    # Keep the tree at the end of the lawn by the shop, then follow
    # the four staggered gables instead of planting the middle of the road.
    tree(-59.23,185.181,rng.uniform(.894,1.318),rng.choice((1,2,3,4)),.081)
    for i in (-1,0,1):
        hedge(-59.23+rng.uniform(-.933,.933),185.181+i*1.614,rng.uniform(.71,.98),3)
    for x0,x1,lo,hi,side in gable_beds:
        x=(x0+x1)/2+side*.041
        for j in range(3):
            y=lo+(j+.5)*(hi-lo)/3
            # High branches can shade the walk while the stems, bases
            # and understory all remain behind the kerb.
            width=rng.uniform(.793,.896)
            tone=rng.choice((2,3,3,3))
            lean=-side*pi/2+rng.uniform(-.039,.039)
            height=rng.uniform(.944,1.076)
            crown='山墙甲' if (j+side)%3 else '山墙乙'
            verge_instance(crown,'宿舍山墙 · 行道树',x,y,.129,lean,width,.963,height)
            for i in (-1,0,1):
                dx=side*(.177 if not i else -.115)+rng.uniform(-.068,.068)
                r=rng.uniform(.524,.652)
                plant_hedge(x+dx,y+i*1.658,.129+r*.62,tone,r,r*.74,.956)
    for y in range(286,310,6):
        tree(-44.09,y,rng.uniform(.894,1.318),rng.choice((1,2,3,4)))
        for i in (-1,0,1):
            hedge(-44.09+rng.uniform(-.933,.933),y+i*1.614,rng.uniform(.71,.98),3)
    for j in range(16):
        x=-119.43-j%2*3.291
        tree(x,275.711+j*1.442,rng.uniform(.858,1.359),rng.choice((1,3)))
    for x in range(-143,151,6):
        y=border_n(x)
        if 46<x<81:continue  # the track meets the sloping northern boundary here
        tree(x,y-4.54+rng.uniform(-.913,.913),rng.uniform(1.173,1.741),1 if x%3 else 2)
        if x<26 and not -116<x<-40:
            tree(x+1.47,y-14.33,rng.uniform(.997,1.415),rng.choice((1,3,4)))
    # Riverbank does not extend into the water. Two rows leave a break for the road.
    for x in range(-711,641,7):
        y=border_n(x)
        for v in [4.677,13.646]:
            tree(x+rng.uniform(-3,3),y+v+rng.uniform(-1.7,1.7),rng.uniform(1.18,2.11),5)
        if wet(x)-y>55:
            tree(x+rng.uniform(-2,2),y+46.588,rng.uniform(.79,1.6),5)
        if abs(x)<204 and rng.random()<.887:
            tree(x,wet(x)-9.183,rng.uniform(1.03,1.657),1)
    for i in range(452):
        x=rng.uniform(-559,-157)
        y=rng.uniform(38,border_n(x)-7)
        tree(x,y,rng.uniform(.72,2.215),5)
    # Keep the wooded strip behind the inner water distinct from the
    # foreground tree row. Vary density in groups, with long breaks at the flats.
    for i in range(-66,68):
        x=i*8.176+rng.uniform(-1.8,1.8)
        lo,hi=lake_shore(x),river_shore(x)
        for j in range(4):
            if j>0 and sin(x*.029+j*.655)<-.52:continue
            y=lo+16.117+(hi-lo-.57*103.)*(.22*j)+rng.uniform(-4.625,4.723)
            tree(x+rng.uniform(-3.6,3.6),y,rng.uniform(.831,1.731),5,1.092)
        if i%6<3:tree(x,hi-23.692,rng.uniform(.81,1.212),5,.744)
    rng.setstate(state)

