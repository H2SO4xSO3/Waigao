"""主楼顶层和四面外挑花架。米制外观估算，不作结构计算。
屋顶白线按两期公开俯视影像与正侧照片交叉判读。
"""
def build_roof():
    yc=87.; half=33.55; deep=9.18
    delta=3.72; rise=3.1
    basez=27.68; eave=32.34
    white='F9F8EF'; sill='E8E6DD'; side='DEDED6'
    centres=[-33.55+j*6.0 for j in range(6)]+[3.55+j*6.0 for j in range(6)]
    def beam(a,b,w,h,col):
        # Prismatic raking beam, with its own local section
        A,B=Vector(a),Vector(b)
        D=(B-A).normalized();W=Vector((-D.y,D.x,0)).normalized()*w/2
        H=D.cross(W.normalized())*h/2
        solid([tuple(p+u*W+v*H) for v in (-1,1) for p,u in ((A,-1),(B,-1),(B,1),(A,1))],cube_faces,col)
    group('主楼顶层 01 ｜ 退台 · 石材腰线')
    box(0,yc,27.44,80.86,25.76,.32,'A6AAAB')
    box(0,yc,27.65,67.81,18.97,.37,'86888B')
    for s in [-1,1]:
        box(0,yc+s*9.42,27.885,67.88,.22,.35,side)
        box(0,yc+s*9.42,28.058,67.95,.26,.06,white)
        box(s*33.84,yc,27.885,.22,18.83,.35,side)
        box(s*33.84,yc,28.058,.26,18.96,.06,white)
        # Thin rail on the side terraces
        for z in (28.03,28.52):
            box(s*37.38,74.43,z,6.0,.044,.047,al)
            box(s*40.33,87,z,.05,25.18,.05,al)
        for xx in range(5):box(s*(34.41+xx*1.47),74.43,28.07,.044,.049,.92,base)
        for yy in range(18):box(s*40.33,74.45+yy*1.47,28.07,.05,.05,.92,base)
    group('主楼顶层 02 ｜ 11 跨深色柱列 · 银色窗梃')
    # Recessed glass strip, with dark tall piers and pale fine mullions
    for s in (-1,1):
        y=yc+s*deep
        for idx,X in enumerate(centres):
            w=.76 if idx in (0,11) else 1.14
            box(X,y-.25*s,29.988,w,.73,4.451,'414A50')
            box(X,y+.136*s,30.12,w*.83,.085,4.07,'4C5054')
            for sideX in (-1,1):
                box(X+sideX*w*.5,y+.182*s,30.1,.068,.104,4.15,'979D9C')
        for j in range(11):
            cx=(centres[j]+centres[j+1])*.5
            step=(centres[j+1]-centres[j]-.98)/4
            for i in range(4):
                X=cx+(i-1.5)*step
                box(X,y-s*.24,30.05,step-.006,.095,4.17,('glass','glass3','glass','glass')[i])
                box(X-step*.5,y-s*.134,30.05,.062,.154,4.19,'D2D6D4')
            for z in [28.12,29.46,31.01,31.97]:
                box(cx,y-.1*s,z,step*4,.088,.069,al)
            box(cx,y-.24*s,28.12,step*4,.14,.35,'62717A')
        for xx in (-1,1):
            box(xx*33.25,yc+s*4.57,29.92,.12,9.13,4.39,'glass')
            for k in range(7):box(xx*33.36,yc+s*(k+1)*1.28,29.98,.11,.074,4.19,al)
        for z in [28.12,29.46,31.01,31.97]:box(33.39*s,yc,z,.1,18.25,.08,al)
    group('主楼顶层 03 ｜ 内侧大分格 · 北侧浅色平台')
    # The top deck sits below the white roof structure and only within the 11 bays.
    box(0,yc,31.695,66.93,18.19,.21,'515B60')
    for j in range(11):
        X=(centres[j]+centres[j+1])*.5
        box(X,yc,31.85,centres[j+1]-centres[j]-.06,17.93,.09,('626C72','596369','5D656B')[j%3])
        for off in range(-2,3):
            box(X+1.02*off,yc,31.92,.052,17.83,.058,'848B8F')
    for y in [yc-deep,yc-.62,yc+2.43,yc+deep]:
        box(0,y,32.095,67.47,.325,.576,'D8D8D1')
        box(0,y,32.393,67.47,.355,.042,white)
    for j,X in enumerate(centres):
        box(X,yc,32.131,.35,18.52,.545,side)
        box(X,yc,32.423,.372,18.54,.052,white)
    box(0,91.21,32.287,18.22,9.88,1.14,'A7AAA7')
    box(0,91.21,32.89,18.43,9.99,.17,'D0CFC7')
    for s in (-1,1):
        box(9.12*s,91.21,33.021,.151,10.01,.27,side)
        box(0,91.21+4.94*s,33.021,18.35,.145,.27,side)
    for X,Y in [(-6.7,92.5),(5.76,94.2),(7.33,94.2)]:
        box(X,Y,33.23,1.03,.81,.49,'AAAAA4')
        box(X,Y,33.512,1.15,.9,.093,sill)
    group('主楼顶层 04 ｜ 四面外挑 · 分层横梁与封边')
    # Fully open outside the retracted glass band. No polygon is used to fill the flared eaves.
    for k in range(5):
        t=[0.,.25,.454,.683,1.0][k]
        x=half+delta*t; y=deep+delta*t; z=eave+rise*t
        wide=[.47,.286,.284,.292,.454][k];h=[.52,.306,.312,.324,.55][k]
        for s in (-1,1):
            box(0,yc+s*y,z,x*2+wide,wide,h,white)
            box(s*x,yc,z,wide,y*2-wide,h,white)
            if k in (0,4):
                box(0,yc+s*y,z+h*.5+.026,x*2+wide+.05,wide+.056,.061,'EEEDE4')
                box(s*x,yc,z+h*.5+.026,wide+.056,y*2-wide,.061,'EEEDE4')
    group('主楼顶层 05 ｜ 前后檐 24 格 · 斜挑肋')
    # 22 regular subdivisions align with the eleven piers. Two diagonal corner bays complete 24.
    for s in (-1,1):
        for i in range(23):
            x=centres[i//2] if i%2==0 else (centres[i//2]+centres[i//2+1])*.5
            w=.276 if i%2==0 else .196
            beam((x,yc+s*(deep-.10),eave-.079),(x,yc+s*(deep+delta),eave+rise-.028),w,.327 if i%2==0 else .25,white)
            if i%2==0:box(x,yc+s*(deep-.13),32.05,.56,.57,.45,sill)
    group('主楼顶层 06 ｜ 东西侧檐 · 四角收口')
    for s in (-1,1):
        for i in range(1,7):
            y=yc+deep*(2*i/7-1)
            beam((s*half,y,eave-.048),(s*(half+delta),y,eave+rise-.032),.227,.28,white)
        for d in (-1,1):
            beam((s*half,yc+d*deep,eave-.084),(s*(half+delta),yc+d*(deep+delta),eave+rise-.06),.371,.48,white)
            beam((s*half,yc+d*deep,eave-.053),(s*(half+delta),yc+d*deep,eave+rise-.035),.248,.315,white)
    flush()
build_roof()
