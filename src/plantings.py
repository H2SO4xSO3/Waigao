"""景观实例，枝叶使用确定性的采样，复用少量网格。"""
def plant_border():
    seed=rng.getstate()
    rng.seed(2081)
    leaves=[('567426','75942B','8BA536','A7B848'),('6F3230','984035','AB4E3D','CC6C45'),
            ('20462D','2B592C','386731','4F7F36'),('1E4B3B','34664A','528046','5E8B38')]
    forms=[]
    for t,col in enumerate(leaves):
        group('灌丛样本')
        blob(0,0,0,1.,1.,1.,col[1],12,7,.054)
        for j in range(65):
            a=2.4*j;v=1-1.52*(j/65);h=sqrt(1-v*v)
            r=rng.uniform(.8,1.01)
            blob(r*h*cos(a),r*h*sin(a),r*v,.26,.247,.219,col[rng.choice((1,1,2,2,2,3) if v>.2 else (0,1,1,2))],6,3,.18)
        ob=flush();forms.append(ob.data);bpy.data.objects.remove(ob,do_unlink=True)
    def hedge(x,y,z,t,w,h,d=None):
        ob=add('绿篱' if t<2 else '冬青',forms[t])
        ob.location=(x,y,z);ob.scale=(w,d or w,h);ob.rotation_euler.z=rng.uniform(-.3,.3)
    # Gate-side specimens have a short visible trunk and a flat, weeping crown.
    # They are much lower than the shade trees along the academic blocks.
    group('乔木样本 · 景石旁垂枝树')
    rod((0,0,0),(0,0,1.218),.136,'6C5744',11)
    rod((0,0,1.045),(.051,0,2.21),.103,'615142',10)
    for j in range(15):
        a=j*2*pi/15
        c,d=cos(a),sin(a)
        mid=(c*.858,d*.81,2.43+rng.uniform(-.12,.13))
        R=2.03+rng.uniform(-.136,.226)
        pt=(c*R,d*R*.941,2.07+rng.uniform(-.13,.14))
        rod((0,0,1.533+.19*cos(a*3)),mid,.06,'615142',6)
        rod(mid,pt,.037,'615142',5)
        for k in range(3):
            phi=a+(k-1)*.12
            end=(R*cos(phi)*1.093,R*sin(phi)*.998,rng.uniform(1.15,1.63))
            rod(pt,end,.015,'615142',5)
            sprig(end[0],end[1],end[2]+.229,.321,.278,.467,leaf_sets[1],6,-1,19)
        sprig(pt[0]*.889,pt[1]*.889,pt[2]+.188,.771,.681,.474,leaf_sets[1],7,0,23)
        sprig(mid[0],mid[1],mid[2]+.167,.866,.856,.429,leaf_sets[1],7,0,28)
    sprig(0,0,2.656,1.216,1.214,.474,leaf_sets[1],9,0,52)
    source_tree=flush()
    def row(x0,y0,x1,y1,t,w,h,d=None):
        n=max(1,round(hypot(x1-x0,y1-y0)/(w*1.297)))
        for j in range(n+1):
            u=j/n
            hedge(x0+(x1-x0)*u,y0+(y1-y0)*u,.158+h*.765,t,w,h,d)
    for s in (-1,1):
        # Main lawn: open grass all along the inner paving. The curved double border
        # follows the outer side and turns back to the junction at the building.
        for i in range(47):
            y=17.18+i*.821
            x=41.37-2.62*cos((y-17.18)/37.78*2*pi)+.92*sin((y-17.18)/37.78*4*pi)
            for d in (0,1):
                if s>0 or y<22:hedge((x-d*1.034)*s,y,.511-.096*d,1 if not d else 0,.709,.395-.102*d,.592)
                elif d and y<50:hedge((x+.493)*s,y,.38,0 if i%4!=0 else 3,.59,.232,.57)
        for j in range(29):
            x=18.073+j*.772
            if not 19.67<x<28.14:
                hedge(x*s,front_edge(x)+1.423,.512,1,.611,.489,.544)
                if x>19.59:hedge(x*s,front_edge(x)+.639,.414,0,.611,.314,.487)
            elif x>20.39:
                hedge(x*s,front_edge(x)+.598,.391,0,.59,.243,.413)
            if x>20.43 and s>0:
                hedge(x*s,57.689,.411,0,.61,.341,.473)
                hedge(x*s,56.853,.516,1,.615,.471,.509)
        # At the stones the crown is a single low parasol with a clear, short trunk.
        o=source_tree if s<0 else add('景石旁 · 垂枝树',source_tree.data)
        o.location=(18.809*s,17.923,.161)
        o.rotation_euler.z=1.92*s
        # Specimen trees follow the very outside edge; never plant trunks on the main walk.
        for j,y in enumerate([19.351,25.13,31.992,38.831,45.572,51.907]):
            if s<0 and j>3:continue
            tree(s*(43.37-.53*cos(j)),y,(.953 if j%2 else 1.065) if s>0 else .546,1 if j%3 else 0,.166)
            for h in (-1,1):hedge(43.433*s,y+1.36*h,.79,2,1.056,.81,1.24)
        for j,(x,y) in enumerate([(37.37,18.64),(37.81,25.32),(37.57,48.95),(34.414,55.36),(22.02,55.)]):
            if s<0 and j>=2:continue
            tree(x*s,y,.619 if j!=2 else .83,3 if j%2 else 0,.16)
            hedge((x+1.006)*s,y,.781,2,.96,.71,.78)
        # The straight dark hedge sits directly in front of the two wings,
        # behind the cross street. The ramps are clear from x=-21.15 to x=21.15.
        row(25.753*s,65.092,41.38*s,65.092,2,.902,.694,.866)
        row(25.468*s,64.286,40.762*s,64.286,0,.693,.342,.439)
        for i,x in enumerate([15.625,20.63,25.69,30.456,35.659,40.26]):
            tree(s*x,max(69.991-(i%2)*.86,ramp_bed_edge(x)+1.255),[.865,.95,.78,.903,.748,.943][i],1 if i in (0,4) else 4,.148)
        for x in (13.75,18.634,22.77,27.85,32.33,37.618,41.683):
            hedge(s*x,69.106 if x>24 else max(70.141,ramp_bed_edge(x)+1.402),1.024,2,1.398,1.097,1.267)
        # The pair of rounded shrubs at the foot of the eight steps are placed on pots.
        X=s*7.991;Y=64.683
        hedge(X,Y,1.936,2,1.128,1.014,1.014)
        # Parterre seen against the rear edge of the lawn.
        for j in range(21 if s>0 else 0):
            a=j*pi/20
            hedge(s*(29.884+7.609*cos(a)),56.339-2.018*sin(a),.364,0,.754,.288,.496)
    rng.setstate(seed)
    return hedge
plant_hedge=plant_border()
