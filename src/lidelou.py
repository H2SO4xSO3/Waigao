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
    cap='C9C8C2'
    side='8F9497'
    steel='D3DCDE'
    group('立德楼 ｜ 八级花岗岩宽阶及门前平台')
    box(0,(deck+74.2)/2,top/2-.025,2*w,74.2-deck,top-.05,side)
    box(0,(deck+74.2)/2,top-.044,2*w,74.2-deck,.088,'B9BABC')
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
        box(k*7.70,70.416,top-.044,1.48,7.368,.088,cap)
        curved_ramp(k,deck,top,rise)
        group('立德楼 ｜ '+('东' if k>0 else '西')+'门侧短砖墙与竖牌')
        # Visible projection of 0.85 m beyond the door frame. The wall continues into the facade.
        front=71.585
        depth=74.55-front
        box(k*7.67,front+depth/2,3.277,1.451,depth,4.304,'lobby_tile')
        box(k*7.67,front+depth/2,5.49,1.54,depth+.116,.148,'A1A6A5')
        box(k*7.67,front-.046,3.323,.731,.092,4.148,'842D2C')
        box(k*7.67,front-.107,3.323,.649,.043,4.065,'BB302F')
        for d in (-1,1):box(k*7.67+d*.333,front-.136,3.32,.022,.025,4.116,'D3B071')
        box(k*7.061,front-.084,1.867,.471,.069,.173,'215389')
        textmesh('无障碍通道',k*7.061,front-.125,1.871,.381,.079,edge,'STZHONGS.TTF',.003)
        # Keep the inset plaques within the new short return.
        for yy in (front+.238,front+.651):
            box(k*6.93,yy,2.843,.045,.354,.401,'81684D')
            box(k*6.895,yy,2.843,.032,.331,.363,'C8B788')
        for j in range(2):
            x=k*(7.351+.633*j)
            box(x,72.293,6.153,.61,.514,1.191,'DDDAD3')
            for z in (5.903,6.411):
                rod((x,72.040,z),(x,72.005,z),.209,'667175',20)
                for h in range(-3,4):
                    box(x,71.981,z+.048*h,2*sqrt(.208**2-(.048*h)**2),.023,.013,'ADAEAB')
    group('立德楼 ｜ 三组玻璃门及两侧固定窗')
    # Short wall behind the glazing keeps the door shut even at the jambs.
    box(0,73.626,3.88,14.1,1.728,5.734,'38434B')
    box(0,72.716,3.107,13.872,.148,4.0,'glass2')
    for k in (-1,1):
        box(k*3.72,72.58,2.803,1.292,.361,3.42,'lobby_tile')
        box(k*3.72,72.369,3.51,.886,.064,.593,'E0DCCF')
        box(k*3.72,72.321,3.716,.143,.032,.093,'9B4337')
        for z,wide in [(3.514,.653),(3.418,.437)]:box(k*3.72,72.325,z,wide,.014,.024,'A9A497')
        for i in range(2):
            x=k*(5.02+1.273*i)
            box(x,72.564,2.843,1.253,.135,3.4,'glass2')
            box(x,72.483,2.839,1.28,.067,.036,'3E4B54')
        for x in (4.381,5.652,6.922):box(k*x,72.476,2.826,.043,.075,3.439,'485258')
    for j in (-1,0,1):
        x=j*2.027
        for k in (-1,1):
            box(x+k*.507,72.517,2.362,.96,.111,2.443,'glass2')
            for z in (1.245,3.564):box(x+k*.507,72.435,z,1.009,.094,.113,steel)
            rod((x+k*.141,72.317,1.825),(x+k*.141,72.317,2.578),.022,steel,9)
            for z in (1.877,2.525):rod((x+k*.141,72.317,z),(x+k*.141,72.466,z),.024,steel,9)
        box(x,72.435,2.359,.056,.102,2.488,'B9BBBA')
        box(x,72.544,4.032,1.944,.089,.737,'glass3')
    for i in range(4):box((i-1.5)*2.027,72.419,2.772,.106,.127,3.296,steel)
    for z in (3.633,4.432):box(0,72.409,z,6.19,.136,.125,steel)
    group('立德楼 ｜ 门楣电子屏 · 金色楼名')
    box(0,72.373,4.982,13.924,.42,1.216,'463C3C')
    box(0,72.136,4.982,13.862,.062,1.092,'35292A')
    for z in (4.386,5.576):box(0,72.274,z,13.95,.438,.098,steel)
    # A neutral school name, with no dated event banner.
    textmesh('三门峡市外国语高级中学',0,72.082,4.977,8.08,.527,'F35C49','STZHONGS.TTF')
    for x in range(-3,4):
        box(x*2,72.603,6.531,1.964,.13,1.846,'glass')
        box(x*2+.984,72.502,6.531,.043,.063,1.898,'46525A')
    textmesh('立 德 楼',0,72.426,6.264,4.397,.886,'F3CA6C','STXINGKA.TTF',depth=.033)
    for x in (-5.342,-1.785,1.785,5.342):
        box(x,72.467,7.013,1.039,.151,.481,'8A8275')
        for j in range(6):box(x,72.372,6.812+j*.078,1.01,.052,.024,'B8B0A0')
    group('立德楼 ｜ 蓝玻璃悬挑雨篷与钢格栅')
    box(0,70.836,7.635,17.921,6.35,.105,'glass3')
    for i in range(13):
        x=(i-6)*1.487
        box(x,70.838,7.548,.107,6.428,.193,'4F595D')
        if i%2==0:rod((x,74.396,10.041),(x,67.893,7.737),.036,'596569',9)
    for j in range(6):box(0,67.716+j*1.243,7.558,17.936,.074,.142,'515F66')
    box(0,67.649,7.611,18.087,.206,.343,'3C484D')
    box(0,67.567,7.79,18.096,.095,.049,steel)
    flush()
main_entrance()
