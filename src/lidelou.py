"""立德楼南门。以北大工学院在楼前的原图校正门组、级数和台面，坡形与收边按校友反馈校正。"""
exec(compile((src/'curved_entry.py').read_text(encoding='utf-8-sig'),'curved_entry','exec'),globals())

def main_entrance():
    base_z=.055
    rise=.134
    top=base_z+8*rise
    step=.364
    first=63.82
    deck=first+8*step
    w=6.96
    cap='landing'
    side='8F9497'
    steel='D3DCDE'
    group('立德楼 ｜ 八级花岗岩宽阶及门前平台')
    box(0,(deck+74.2)/2,top/2-.025,2*w,74.2-deck,top-.05,side)
    box(0,(deck+74.2)/2,top-.044,2*w,74.2-deck,.088,'rose_granite')
    # Each tread is level for its full width. The landing begins beyond tread 8.
    for i in range(8):
        y=first+(i+.5)*step
        z=base_z+(i+1)*rise
        box(0,y,z*.5-.019,2*w,step,z-.038,'ADAFAD')
        box(0,y-.010,z-.019,2*w,step+.019,.038,cap)
        box(0,y-step*.5-.017,z-.022,2*w,.012,.018,'E0E0DD')
        for j in range(-4,5):box(j*w/5,y,z+.001,.006,step-.009,.0025,'A3A5A2')
    for j in range(-4,5):
        box(j*w/5,69.59,top+.001,.009,5.63,.002,'919799')
    for j in range(1,8):box(0,deck+.703*j,top+.001,2*w,.009,.002,'919799')
    for k in (-1,1):
        box(k*7.70,70.416,top/2,1.48,7.342,top-.002,side)
        box(k*7.70,70.416,top-.044,1.48,7.368,.088,'rose_granite')
        curved_ramp(k,deck,top,rise)
        group('立德楼 ｜ '+('东' if k>0 else '西')+'门侧短砖墙与竖牌')
        # Visible projection of 0.85 m beyond the door frame. The wall continues into the facade.
        front=71.585
        depth=74.55-front
        box(k*7.67,front+depth/2,3.277,1.451,depth,4.304,'lobby_tile')
        box(k*7.67,front+depth/2,5.49,1.54,depth+.116,.148,'A1A6A5')
        # Reveal the expanse of grey brick. The red upright is at the outside
        # corner. The blue wheelchair sign is modelled from simple strokes.
        x=k*8.309
        box(x,front-.046,3.323,.192,.092,4.148,'842D2C')
        box(x,front-.107,3.323,.154,.043,4.065,'BB302F')
        for d in (-1,1):box(x+d*.082,front-.136,3.32,.014,.025,4.116,'D3B071')
        x=k*7.681
        box(x,front-.018,2.073,.286,.045,.286,'215FAB')
        def stroke(u,z,U,Z):
            rod((x+u,front-.054,2.073+z),(x+U,front-.054,2.073+Z),.0086,edge,8)
        rod((x-.019,front-.043,2.153),(x-.019,front-.066,2.153),.019,edge,12)
        for a,b,c,d in ((-.022,.051,-.011,-.026),(-.018,.025,.034,.025),
                        (-.011,-.026,.041,-.026),(.041,-.026,.073,-.085),(.073,-.085,.102,-.073)):
            stroke(a,b,c,d)
        for j in range(16):
            a=(.61+j*.103)*pi
            stroke(-.031+.06*cos(a),-.041+.06*sin(a),
                   -.031+.06*cos(a+.103*pi),-.041+.06*sin(a+.103*pi))
        # Keep the inset plaques within the new short return.
        for yy in (front+.238,front+.651):
            box(k*6.93,yy,2.843,.045,.354,.401,'81684D')
            box(k*6.895,yy,2.843,.032,.331,.363,'C8B788')
        for j in range(2):
            x=k*(7.351+.633*j)
            box(x,72.293,6.153,.61,.514,1.191,'DDDAD3')
            box(x+k*.238,72.027,6.152,.094,.034,1.114,'BFBFBA')
            box(x+k*.239,72.002,6.41,.061,.021,.066,'687681')
            for sign in (-1,1):
                box(x+sign*.225,72.294,5.557,.067,.669,.085,'858F90')
            for j2 in range(8):
                box(x-k*.308,72.226,5.766+.109*j2,.021,.317,.026,'6F7676')
            for z in (5.903,6.411):
                rod((x,72.040,z),(x,72.005,z),.209,'525D61',24)
                rod((x,72.006,z),(x,71.994,z),.186,'374349',24)
                for v in (-.12,-.06,0.,.06,.12):
                    a=sqrt(.205**2-v**2)
                    box(x+v,71.975,z,.011,.016,2*a,'9C9C99')
                for h in range(-3,4):
                    box(x,71.981,z+.048*h,2*sqrt(.208**2-(.048*h)**2),.023,.013,'ADAEAB')
    # A shallow vestibule for the view through the glass. A return wall
    # closes the recess and keeps the original entrance collision plane.
    group('立德楼 ｜ 门厅内侧收边、灯槽与隔扇')
    box(0,74.421,4.257,14.1,.138,6.498,'B2A083')
    for s in (-1,1):
        box(s*6.989,73.536,4.31,.097,1.736,6.421,'D3BE97')
        for x in (1.665,4.991):
            box(s*x,73.728,4.288,.202,.236,6.472,'8E7053')
    for z,bottom in ((4.458,1.145),(7.5,5.563)):
        box(0,73.539,z,13.998,1.714,.098,'E7D9BE')
        box(0,73.539,bottom,13.998,1.72,.053,'A4957B')
        for j in range(-5,6):
            box(j*1.295,73.539,z-.098,.049,1.724,.112,'987B51')
        for j in range(10):
            for y in (73.042,73.921):
                box((j-4.5)*1.295,y,z-.071,.869,.203,.047,'lobby_strip')
        height=min(z-bottom-.12,2.264)
        for j in range(12):
            x=(j-5.5)*1.106
            box(x,74.309,bottom+.5*height,1.079,.057,height,'3F4540')
            box(x,74.265,bottom+.5*height,1.016,.051,height-.105,'6E6F5F')
            box(x,74.21,bottom+.643*height,1.077,.111,.042,'383C38')
    group('立德楼 ｜ 三组玻璃门及两侧固定窗')
    box(0,72.716,3.107,13.872,.148,4.0,'lobby_glass')
    for k in (-1,1):
        box(k*3.72,72.58,2.803,1.292,.361,3.42,'lobby_tile')
        box(k*3.72,72.369,3.51,.886,.064,.593,'E0DCCF')
        box(k*3.72,72.321,3.716,.143,.032,.093,'9B4337')
        for z,wide in [(3.514,.653),(3.418,.437)]:box(k*3.72,72.325,z,wide,.014,.024,'A9A497')
        for i in range(2):
            x=k*(5.02+1.273*i)
            box(x,72.564,2.843,1.253,.135,3.4,'lobby_glass')
            box(x,72.483,2.839,1.28,.067,.036,'3E4B54')
        for x in (4.381,5.652,6.922):box(k*x,72.476,2.826,.043,.075,3.439,'485258')
    for j in (-1,0,1):
        x=j*2.027
        for k in (-1,1):
            box(x+k*.507,72.517,2.362,.96,.111,2.443,'lobby_glass')
            for z in (1.245,3.564):box(x+k*.507,72.435,z,1.009,.094,.113,steel)
            rod((x+k*.141,72.317,1.825),(x+k*.141,72.317,2.578),.022,steel,9)
            for z in (1.877,2.525):rod((x+k*.141,72.317,z),(x+k*.141,72.466,z),.024,steel,9)
        box(x,72.435,2.359,.056,.102,2.488,'B9BBBA')
        box(x,72.544,4.032,1.944,.089,.737,'lobby_glass')
    for i in range(4):box((i-1.5)*2.027,72.419,2.772,.106,.127,3.296,steel)
    for z in (3.633,4.432):box(0,72.409,z,6.19,.136,.125,steel)
    group('立德楼 ｜ 门楣电子屏 · 金色楼名')
    box(0,72.373,4.982,13.924,.42,1.216,'463C3C')
    box(0,72.136,4.982,13.862,.062,1.092,'led_panel')
    for z in (4.386,5.576):box(0,72.274,z,13.95,.438,.098,steel)
    # A neutral school name, with no dated event banner.
    textmesh('三门峡市外国语高级中学',0,72.074,4.977,10.927,.635,'led_type','STZHONGS.TTF')
    # Three bays of wired glazing, louvres above the brass characters and
    # broad brown piers at either side of the central lobby.
    box(0,72.63,6.586,14.034,.123,2.047,'lobby_glass')
    for i in range(-8,9):box(i*.873,72.518,6.553,.036,.066,1.993,'39454B')
    box(0,72.513,6.506,13.947,.078,.035,'444849')
    for s in (-1,1):
        box(s*3.489,72.465,6.519,1.249,.273,1.917,'4F4345')
        box(s*3.489,72.29,6.519,1.155,.099,1.888,'58494B')
        for x in (3.49,7.2):box(s*x,72.48,7.327,.416,.285,.517,'4B4143')
    textmesh('立 德 楼',0,72.366,6.074,3.636,.638,'brass_letters','STXINGKA.TTF',depth=.043)
    for x in (-5.342,-1.785,1.785,5.342):
        box(x,72.467,7.034,.935,.151,1.019,'635E56')
        for j in range(14):box(x,72.372,6.571+j*.07,.873,.064,.025,'AEA492')
        for sign in (-1,1):
            box(x+sign*.452,72.363,7.034,.038,.036,1.032,'D0C6B5')
            box(x,72.363,7.034+sign*.5,.915,.04,.034,'D0C6B5')
    group('立德楼 ｜ 悬挑雨篷 · 钢肋与吊杆')
    for i in range(13):
        x=(i-6)*1.487
        box(x,70.838,7.501,.121,6.428,.265,'433D40')
        box(x,70.835,7.367,.17,6.439,.029,'393336')
        if i%2==0:
            rod((x,74.396,10.041),(x,67.893,7.737),.036,'596569',9)
            box(x,67.893,7.741,.177,.307,.172,'646566')
    for j in range(6):
        y=67.716+j*1.243
        box(0,y,7.568,17.936,.064,.127,'515459')
        for i in range(12):
            x=(i-5.5)*1.487
            for dx in (-.627,.627):
                rod((x+dx,y,7.488),(x+dx,y,7.509),.043,'989992',8)
    box(0,67.649,7.611,18.087,.206,.343,'3C484D')
    box(0,67.567,7.79,18.096,.095,.049,steel)
    box(0,72.245,7.393,17.92,.356,.443,'42393C')
    for i in range(6):
        x=(i-2.5)*2.974
        rod((x,69.624,7.56),(x,69.624,7.405),.178,'57585A',16)
        rod((x,69.624,7.415),(x,69.624,7.378),.139,'lamp_warm',16)
        luminaire('立德楼 · 雨篷下照灯',x,69.624,7.267,10.8,1.08,(1.,.854,.657),-1)
    for x in (-4,0,4):
        luminaire('立德楼 · 屏幕漫反射',x,71.809,4.961,3.65,.58,(1.,.064,.027))
    # One surface per pane. Transparent panes live in their own draw batch.
    group('立德楼 ｜ 玻璃雨篷 · 青灰夹层玻璃')
    for i in range(12):
        for j in range(5):
            x=(i-5.5)*1.487
            y=67.716+(j+.5)*1.243
            face([(x+u,y+v,7.628) for u,v in ((-.742,-.612),(.742,-.612),(.742,.612),(-.742,.612))],'canopy_glass')
    flush()
def north_entrance():
    """North face of the main building, looking across to the sports hall."""
    group('立德楼 ｜ 北面幕墙与后门')
    iron='42484B'
    satin='A3ACAC'
    for col in (-1,0,1):
        x=6.31*col
        for row in range(6):
            z=2.438+row*4.191
            if row==0 and col==0:continue
            box(x,100.026,z,5.854,.23,3.439,iron)
            for j in range(4):
                u=x+(j-1.5)*1.426
                box(u,100.158,z,1.358,.069,3.264,('glass2','glass','glass2')[(col+j+row)%3])
                box(u,100.208,z+.651,1.381,.063,.053,satin)
                box(u,100.207,z-.996,1.381,.059,.045,iron)
            box(x,100.115,z-1.752,5.911,.443,.132,'898F8C')
            box(x,100.134,z+1.701,5.927,.329,.133,'696968')
        for j in range(5):
            box(x,100.113,4.615+j*4.191,6.147,.336,.761,'515256')
    for u in (-9.247,-3.202,3.202,9.247):
        box(u,100.236,13.565,.631,.998,27.12,'515155')
        box(u,100.766,13.569,.493,.093,27.121,'585759')
    box(0,100.243,26.497,19.182,.831,1.882,'59595B')
    box(0,100.255,27.421,19.42,1.231,.22,'B7B9B9')
    # Continuous slab, four glazed leaves and a glazed fanlight over the landing.
    box(0,101.687,.284,9.161,3.741,.568,'landing')
    for i in range(3):
        h=.568-(i+1)*.137
        box(0,103.736+i*.363,h/2,9.139,.363,h,'landing')
        box(0,103.881+i*.363,h-.022,9.148,.064,.046,'D1CDC4')
    box(0,100.058,2.503,5.861,.351,3.967,'303638')
    for i in range(4):
        x=(i-1.5)*1.392
        box(x,100.262,1.995,1.354,.137,2.813,'7E888A')
        box(x,100.349,2.071,1.228,.049,2.466,'lobby_glass')
        box(x,100.353,3.838,1.296,.087,.729,'glass2')
        box(x,100.408,1.689,1.286,.048,.064,'B8C5BF')
        a=x+(.512 if i%2==0 else -.512)
        for z in (1.516,2.341):
            box(a,100.493,z,.042,.225,.05,satin)
        rod((a,100.601,1.435),(a,100.601,2.415),.029,'C5C7BF',10)
    for z in (.711,3.405,4.293):box(0,100.371,z,5.737,.165,.094,satin)
    for t in (-1,1):
        for k in (0,1):
            x=t*(4.25-k*.227)
            rod((x,101.772,.565),(x,101.772,1.496),.032,satin)
            rod((x,103.442,.565),(x,103.442,1.496),.032,satin)
            rod((x,104.586,.119),(x,104.586,1.005),.032,satin)
            rod((x,101.772,1.496),(x,103.442,1.496),.039,satin)
            rod((x,103.442,1.496),(x,104.586,1.005),.039,satin)
        rod((t*4.926,100.563,6.344),(t*4.926,104.111,4.68),.053,'747B80')
        box(t*4.925,100.422,6.345,.204,.333,.35,iron)
        box(t*2.717,102.728,4.247,.792,.227,.06,'lamp_warm')
        luminaire('立德楼 · 北门下照灯',t*2.717,102.728,4.144,8.5,1.361,aim=-1)
    for j in range(-5,6):
        box(j*1.071,102.209,4.469,.13,4.397,.244,iron)
    for j in range(5):
        box(0,100.377+.981*j,4.456,10.85,.116,.174,'737879')
    box(0,104.397,4.505,11.104,.198,.36,satin)
    box(0,104.503,4.447,11.081,.035,.068,'656D70')
    for t in (-1,1):box(t*5.449,102.262,4.518,.182,4.365,.349,satin)
    group('立德楼 ｜ 后门夹层玻璃雨篷')
    for i in range(10):
        for j in range(4):
            x=(i-4.5)*1.071;y=100.868+j*.981
            face([(x+u,y+v,4.573) for u,v in ((-.527,-.481),(.527,-.481),(.527,.481),(-.527,.481))],'canopy_glass')
    flush()


main_entrance()
north_entrance()
