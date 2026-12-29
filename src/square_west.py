"""图 7。从西教学楼三层看向广场，前景有小树、宣传栏和铺装转角。"""
def square_west():
    group('卓越广场 ｜ 西路圆角树池和教学楼前铺地')
    # West curb returns follow the intersection. The trunks are spaced on the far side.
    gym_plot(-62.34,-53.24,lambda x:36.61,lambda x:59.76,3.153)
    gym_plot(-61.28,-53.30,lambda x:66.21,lambda x:72.222,1.219)
    gym_plot(-61.28,-53.30,lambda x:78.38,lambda x:87.362,2.21)
    box(-60.849,75.301,.017,15.469,6.076,.034,'side_pavers')
    # Keep the north and south approaches flush. Fine paver seams across the school-side walk only.
    box(-62.98,63.001,.007,11.153,6.248,.014,'side_pavers')
    for k in (-1,1):box(-62.95,62.989+3.129*k,.016,11.31,.065,.017,'A29988')
    box(-49.52,62.532,.006,7.14,92.84,.012,'plaza_lane')
    box(-34.627,61.541,.009,25.132,5.953,.018,'plaza_lane')
    for cx,cy in ((-57.592,60.403),(-45.394,61.224),(-49.176,67.694)):
        rod((cx,cy,.019),(cx,cy,.031),.382,'818784',27)
        rod((cx,cy,.03),(cx,cy,.034),.323,'959D99',27)
        for i in range(-3,4):box(cx+i*.081,cy,.036,.018,2*sqrt(.311**2-(.081*i)**2),.004,'777D7A')
    # Slim school boards, facing both ways. No photographic notices or names are used.
    for k,x in [(-1,-57.48),(1,-58.92)]:
        y=62.978+k*3.439
        for t in (-1,1):
            box(x+t*1.366,y,1.068,.092,.121,2.136,'8C9593')
            box(x+t*1.366,y,.083,.255,.252,.166,'676D6C')
        box(x,y,1.453,2.841,.179,1.363,'748082')
        box(x,y,2.177,3.004,.261,.104,'9BA4A2')
        for t in (-1,1):
            box(x,y+t*.102,1.454,2.671,.047,1.203,'DDD7BA')
            box(x,y+t*.132,1.938,2.636,.012,.194,'45908D')
            box(x,y+t*.132,1.152,2.624,.012,.385,'ADB98F')
            for j in range(3):
                box(x-.87+j*.88,y+t*.147,1.493,.774,.016,.581,'A7CCD2' if j==0 else 'ECDDC4')
                for m in range(5):box(x-.87+j*.88,y+t*.162,1.618-m*.064,.626-(m==4)*.106,.011,.016,'7E9187')
    for x,y in [(-54.481,60.145),(-42.37,56.758),(-54.06,67.214)]:
        box(x,y,.473,.557,.449,.884,'464D4B')
        box(x,y,.954,.61,.491,.069,'555F5D')
        for k in (-1,1):
            box(x,y+k*.23,.378,.481,.028,.587,'737C77')
            box(x,y+k*.231,.818,.328,.029,.139,'2D3334')
    for y in (16.83,30.48,44.13,55.24):
        box(-44.971,y-.132,3.252,.035,.451,.896,'ECE6CD')
        box(-44.993,y-.132,3.521,.016,.411,.241,'72A09C')
        box(-44.993,y-.132,3.034,.016,.411,.117,'849766')
    flush()

def square_plants():
    section('07F  西教学楼 ｜ 庭前小树与路口绿篱')
    state=rng.getstate()
    rng.seed(412778)
    for x,y,size,k in ((-56.41,40.62,.675,0),(-57.96,47.163,.481,3),(-55.1,54.94,.377,1),
                       (-58.95,57.632,.394,3),(-55.98,68.964,.879,8),(-59.73,70.49,.857,3),
                       (-57.35,80.39,.946,1),(-58.17,84.017,.918,8)):
        # Compact pale mineral rings around individual trees, keeping the grass exposed.
        group('西侧教学楼 ｜ 树穴')
        rod((x,y,.105),(x,y,.12),.741,'B2A991',30)
        rod((x,y,.119),(x,y,.124),.587,'76694F',30)
        flush()
        tree(x,y,size,k,.116)
    # A trimmed evergreen boundary follows all the way round the corner.
    for i in range(29):
        y=22.02+i*1.114
        plant_hedge(-45.049,y,.436,2,.523,.398,.689)
    for j in range(8):
        a=pi*.5*j/7
        plant_hedge(-41.11-3.931*cos(a),53.81+3.931*sin(a),.465,2,.579,.419,.617)
    for j in range(20):plant_hedge(-40.41+1.035*j,57.746,.467,2,.664,.418,.47)
    for j in range(20):
        x=-40.95+.993*j
        plant_hedge(x,56.835+.256*sin(j*.67),.464,0 if j%7!=3 else 3,.678,.373,.676)
    for i,(x,y) in enumerate([(-43.192,49.167),(-39.866,55.448),(-31.73,55.644),(-24.13,55.44)]):
        tree(x,y,.421 if i>1 else .569,3 if i!=2 else 0,.173)
    for j in range(7):
        a=.5*pi*j/6
        plant_hedge(-39.918-2.95*cos(a),68.294-2.788*sin(a),.783,2,.746,.744,.751)
    tree(-38.149,66.942,.921,1,.158)
    tree(-42.114,70.598,.925,0,.172)
    rng.setstate(state)

