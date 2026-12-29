"""教学楼的开放式外廊、花格墙和朝向广场的方塔。"""

def classroom(cx,cy,s,levels=5,span=72):
    H=levels*3.92+.45
    tx=cx-s*(span*.5-3.1)
    ty=cy-5.46
    front=cy-7
    tile='F1EFE6'; joint='E0DED8'; frame='363D40'; iron='262F33'
    tag=' %d · %d'%(cx,cy)
    group('教学楼 ｜ 教室与北立面'+tag)
    # 将南侧退进 2.52 m，给开放走廊留出真实进深。北侧仍在 cy+7。
    outbound=[r for r in school_links if r['south']==(cx,cy)]
    inbound=[r for r in school_links if r['north']==(cx,cy)]
    low=next((r for r in inbound if r['levels']==3),None)
    rear_wall(cx,cy,span,H,outbound)
    box(cx,cy,H+.19,span+.32,14.35,.39,tile)
    box(cx,cy,H+.46,span+.39,14.40,.15,frame)
    box(cx,cy,H+.56,span-.43,13.51,.12,'roof_slab')
    for xx in range(3):
        X=cx+(xx-1)*span*.35
        box(X,cy+1.6,H+1.33,4.4,4.26,1.47,ivory)
        box(X,cy+1.6,H+2.11,4.69,4.56,.14,gray)
        box(X,cy-.57,H+1.35,2.8,.12,.82,'glass')
    # 保持原始 pane() 用到的随机数次序，门洞处跳过窗体也消耗一次。
    def skip_pane():
        rng.choice(['glass','glass2','glass','glass3','glass2'])
    for j in range(levels):
        z=2.25+3.92*j
        for i in range(10):
            X=cx+span*(i-4.5)/10
            if (X-tx)*s>4.7 and not (low and j<3 and abs(X-low['x'])<3.2):
                pane(X,front+2.46,z,span*.068,2.05)
                box(X+span*.043,front+2.44,z-.56,.94,.12,2.28,frame)
                box(X+span*.043,front+2.36,z-.21,.72,.057,1.18,'glass2')
            else:skip_pane()
            if cy in (54,15,-20) or (j<=2 and (cx,cy)==(101,57) and i==0) or any(j<r['levels'] and abs(X-r['x'])<span*.0375+.5*r['width']+.04 for r in outbound):skip_pane()
            else:pane(X,cy+7.09,z,span*.075,2.28,pi)
        # The outer gable has a single stack of stair windows and paired
        # ventilation grids. Keep the previous facade RNG stream elsewhere.
        sign=1 if cy in (54,15,-20) else -1
        gable=cx+s*span*.5
        for _ in range(5):skip_pane()
        pane(gable+s*.063,cy+sign*4.917,z,1.682,2.247,s*pi/2)
        for yc in (cy+sign*1.813,cy-sign*3.986):
            for i in range(3):
                for k in range(3):
                    yy=yc+(i-1)*.539
                    zz=z+(k-1)*.572
                    box(gable+s*.033,yy,zz,.078,.27,.287,'777974')
                    box(gable+s*.082,yy,zz+.014,.028,.197,.214,'383D3D')
        if j==0:
            box(gable+s*.068,cy,1.012,.165,13.931,2.024,'777977')
    if sign>0:
        # The name is legible on the end elevation. Do not infer a block
        # number or reproduce an unidentified crest.
        textmesh('教\n学\n楼',gable+s*.177,cy-1.082,13.698,1.296,7.041,'414343',
                 'STZHONGS.TTF',depth=.034,angle=s*pi/2)
    for side in (-1,1):
        for k in range(2):
            xx=gable-s*(1.564+.739*k)
            yy=cy+side*5.478
            box(xx,yy,H+.719,.586,.59,.238,'9B9C95')
            rod((xx,yy,H+.764),(xx,yy,H+2.718),.154,'DDDBD0',10)
            rod((xx,yy,H+2.685),(xx,yy,H+2.81),.2,'767D7D',10)
    skip_pane();skip_pane()
    if cy in (54,15,-20):courtyard_windows(cx,cy,span,s,outbound)
    group('教学楼 ｜ 外廊深窗及钢栏杆'+tag)
    # u 由方塔向走廊远端增加，东西两侧镜像。四个大字自左向右阅读。
    def X(u):return tx+s*u
    u0=4.59; start=u0+4.6; end=span-3.1
    bays=round((end-start)/4.47); pitch=(end-start)/bays
    for i in range(bays+1):
        box(X(start+i*pitch),front+.13,H/2,.47,.67,H,tile)
    box(X(end-.15),front+1.41,H/2,.31,2.46,H,tile)
    for j in range(levels):
        z=3.92*j
        box(X((start+end)/2),front+1.22,z+.15,end-start+.38,2.95,.30,'D0CFC8')
        box(X((start+end)/2),front+.11,z+3.81,end-start+.40,.63,.58,tile)
        box(X((start+end)/2),front-.22,z+3.70,end-start+.39,.08,.085,'D2D0C8')
        for i in range(bays):
            mid=start+(i+.5)*pitch
            w=pitch-.45
            entry=any(r['levels']==5 and abs(X(mid)-r['x'])<.01 for r in inbound)
            if j>0 and not entry:
                box(X(mid),front+.10,z+.46,w,.42,.42,'D5D4CE')
                for h in (.71,1.35,1.51):
                    box(X(mid),front+.037,z+h,w,.073,.068,iron)
                for k in range(1,19):
                    box(X(mid+w*(k/19-.5)),front+.04,z+1.04,
                        .063 if k%5==0 else .028,.041,.71,iron)
            if entry:
                actual=next(r['width'] for r in inbound if r['levels']==5)
                gap=(w-actual)*.5
                if gap>.013:
                    for sgn in (-1,1):box(X(mid)+sgn*(actual+gap)*.5,front+.09,z+1.896,gap,.45,3.65,tile)
                box(X(mid),front-.147,z+.306,min(w,actual)-.26,.201,.012,'BDC1BF')
            if not entry and j>=levels-2 and i<7 and cy in (95,57):
                box(X(mid),front+.145,z+2.184,w,.166,2.202,'2E383C')
                box(X(mid),front+.044,z+2.15,w*.693,.094,1.314,'E4E3CE')
                for hz in (1.254,1.395,2.952,3.095):box(X(mid),front-.032,z+hz,w,.048,.052,'515956')
                if i<4 and j==levels-1:
                    phrase='高效学习'
                    textmesh(phrase[i if s>0 else 3-i],X(mid),front-.044,z+2.156,.827,.871,'C5AA53','STZHONGS.TTF',.014)
            if j==levels-1 and i<4 and (cx,cy) in ((-102,54),(101,15)):
                box(X(mid),front+.24,z+2.27,w,.12,2.40,'242B2E')
                box(X(mid),front+.11,z+2.32,w*.68,.12,1.46,'F9F8ED')
                box(X(mid),front+.03,z+2.32,w*.64,.048,1.33,'FFFDF3')
                ch='高效学习'[i if s>0 else 3-i]
                textmesh(ch,X(mid),front-.036,z+2.31,1.08,1.13,'D99A16','STZHONGS.TTF',.016)
    # 上下两组 5×5 方孔采用连续条带与孔间窄柱，后方保留暗色空间。
    group('教学楼 ｜ 双组方孔花墙'+tag)
    um=(u0+start)/2
    width=start-u0
    previous=11.236 if low else 0.
    box(X(um),front+1.01,(H+previous)/2,width,.22,H-previous,'343C40')
    for center in (H-7.63,H-3.12):
        for row in range(5):
            z=center+(row-2)*.52
            gap=.24
            h=z-.5*gap-previous
            box(X(um),front+.06,previous+h*.5,width,.45,h,tile)
            left=u0
            for col in range(5):
                u=um+(col-2)*.52
                limit=u-.5*gap
                box(X(.5*(left+limit)),front+.06,z,limit-left,.45,gap,tile)
                left=u+.5*gap
            box(X(.5*(left+start)),front+.06,z,start-left,.45,gap,tile)
            previous=z+.5*gap
    box(X(um),front+.06,(H+previous)/2,width,.45,H-previous,tile)
    if low:
        group('前后排连廊 ｜ '+low['tag']+' · 花墙下的外廊入口')
        gallery_inlet(cx,cy,tx,s,front,H,tile,low)
    group('教学楼 ｜ 广场方塔与瓷砖分缝'+tag)
    top=H+2.36
    # 面向中轴的塔身与北侧楼梯间连成一体，只有近方形的南端继续挑高。
    box(tx,cy-.60,H/2,9.06,13.25,H,ivory)
    box(tx,ty,top*.5,9.18,9.18,top,tile)
    box(tx,ty,.36,9.24,9.24,.72,'AEADA6')
    fy=ty-4.59
    for k in range(1,int(top/.30)+1):
        z=k*.30
        box(tx,fy-.009,z,9.18,.021,.012,joint)
        for side in (-1,1):box(tx+side*4.60,ty,z,.022,9.18,.012,joint)
    for i in range(-14,15):
        box(tx+i*.306,fy-.013,top/2,.012,.023,top,joint)
        for side in (-1,1):box(tx+side*4.603,ty+i*.306,top/2,.024,.012,top,joint)
    # 立面双竖窗与端部单竖窗，窗间暗带和偏内侧的竖中梃。
    def slit(u,is_side=False):
        def bar(q,z,w,d,h,m):
            if is_side:box(tx-s*(4.64+d*.5),ty+u+q,z,d,w,h,m)
            else:box(tx+u+q,fy-.05-d*.5,z,w,d,h,m)
        ht=top-6.45
        bar(0,1.08+ht*.5,1.47,.105,ht,iron)
        bar(0,1.08+ht*.5,1.23,.128,ht-.18,'glass2' if is_side else '263941')
        bar(0,1.08+ht*.5,.053,.154,ht-.1,frame)
        for j in range(1,levels):
            bar(0,3.92*j,1.4,.16,.21,iron)
        if not is_side or span>=72:
            bar(0,top-3.29,1.55,.089,1.55,frame)
            bar(0,top-3.29,1.35,.135,1.35,'glass2')
            bar(0,top-3.28,.06,.16,1.4,al)
            bar(0,top-3.08,1.42,.16,.062,al)
    slit(-2.58);slit(2.58)
    if span==72:
        # The two towers framing a courtyard have matching pairs of lights
        # on the plaza side. On the south block they face the rear stair.
        if cy in (54,15):
            y=cy+2.562
            box(tx,y,top*.5,9.184,6.871,top,tile)
            box(tx,y,top+.182,9.486,7.162,.358,'DFDEDA')
            box(tx,y,top+.412,9.512,7.18,.098,'727775')
            box(tx,y,top+.514,9.125,6.87,.142,'roof_slab')
            for u in (-1.644,1.644):slit(y-ty+u,True)
        else:
            slit(-1.921,True);slit(1.921,True)
    else:slit(-1.39,True)
    # 西侧的南排方塔可从广场和校门看见，其他方塔未辨认出相同的题字。
    if (cx,cy)==(-102,54):
        textmesh('\n'.join('把外高办成一所受人尊敬的品牌学校'),tx,fy-.078,11.58,.954,17.2,'A9262C','STZHONGS.TTF',.026)
    group('教学楼 ｜ 塔冠四面窗与三重挑檐'+tag)
    box(tx,ty,top+.14,9.46,9.46,.28,frame)
    box(tx,ty,top+.34,9.83,9.83,.16,tile)
    box(tx,ty,top+1.23,8.55,8.55,1.66,'glass3')
    def square(size,z,w,h,m):
        for side in (-1,1):
            box(tx,ty+side*(size-w)/2,z,size,w,h,m)
            box(tx+side*(size-w)/2,ty,z,w,size-2*w,h,m)
    for sign in (-1,1):
        for i in range(-4,5):
            w=.34 if abs(i)==4 or i==0 else .079
            box(tx+i*1.038,ty+sign*4.295,top+1.24,w,.19,1.72,frame)
            box(tx+sign*4.295,ty+i*1.038,top+1.24,.19,w,1.72,frame)
    square(8.73,top+1.74,.15,.074,frame)
    box(tx,ty,top+2.11,8.95,8.95,.25,tile)
    for layer,size in enumerate((9.98,11.06,12.16)):
        z=top+2.26+layer*.48
        square(size,z,.235,.21 if layer<2 else .285,edge)
        for sign in (-1,1):
            for i in range(-3,4):
                # 方框之间用短肋分格，每层保留真正透空的檐口。
                offset=i*(size-.5)/6
                def support(u,v):
                    a=4.25+layer*.54
                    b=size/2-.12
                    rod((tx+u*a+v*offset,ty+v*a+u*offset,z-.39),
                        (tx+u*b+v*offset,ty+v*b+u*offset,z),.112,tile,4)
                support(sign,0);support(0,sign)
        if layer<2:
            for a in (-1,1):
                for b in (-1,1):
                    r=(size-.235)/2
                    rod((tx+a*r,ty+b*r,z),(tx+a*(r+.54),ty+b*(r+.54),z+.48),.145,edge,4)
