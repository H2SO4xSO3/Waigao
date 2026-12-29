"""景观实例，枝叶使用确定性的采样，复用少量网格。"""
def plant_border():
    seed=rng.getstate()
    rng.seed(2081)
    leaves=[('567426','75942B','8BA536','A7B848'),('6F3230','984035','AB4E3D','CC6C45'),
            ('20462D','2B592C','386731','4F7F36'),('1E4B3B','34664A','528046','5E8B38')]
    for palette in leaves:
        for hue in palette:special.setdefault(hue,(hue,12))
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
    # A single specimen shared by the two alleys. The twigs hang off long
    # horizontal boughs, with gaps between the higher whorls.
    detail=random.Random(11817)
    group('乔木样本 · 立德楼雪松')
    rod((0,0,0),(0,0,4.21),.125,'6D5540',8)
    rod((0,0,4.16),(0,0,8.17),.064,'6D5540',6)
    for tier in range(17):
        radius=2.365*(1-tier/17)**.823
        z=1.146+.429*tier
        for j in range(9):
            a=tier*.869+j*2*pi/9+detail.uniform(-.18,.18)
            r=radius*detail.uniform(.77,1.167)
            h=z+detail.uniform(-.194,.194)
            def twig(t,w,d):
                return (r*(t*cos(a)-w*sin(a)),r*(t*sin(a)+w*cos(a)),
                        h+(1.-t)*.38+d+.12*sin(5.4*t))
            rod(twig(0,0,0),twig(.853,0,-.035),.018*(1.-tier*.032),'6D5540',3)
            # Layered sprays in different planes, with the stem attached to a
            # bough and lifted tips. Their cutout is used in both shadow maps.
            for k in range(4):
                t=.077+.187*k
                span=.212-.014*k
                dz=detail.uniform(.02,.126)
                for side in (-1,1):
                    low=Vector(twig(t,0,0))
                    high=Vector(twig(t+.468,side*span,.178+dz))
                    axis=Vector((-sin(a),cos(a),.83*side))*(r*.146+.095)
                    face([low-axis,low+axis,high+axis,high-axis],'needles')
    for j in range(8):
        a=j*pi/4
        d=Vector((cos(a)*.197,sin(a)*.197,0))
        p=Vector((0,0,7.656));q=Vector((.063,0,8.419+detail.random()*.257))
        face([p-d,p+d,q+d,q-d],'needles')
    ob=flush();cedar=ob.data;bpy.data.objects.remove(ob,do_unlink=True)
    layer=cedar.uv_layers.new(name='枝梢')
    u,v,U,W=FIR_UV
    for polygon in cedar.polygons:
        if cedar.materials[polygon.material_index].name!='needles':continue
        for idx,uv in zip(polygon.loop_indices,[(u,v),(U,v),(U,W),(u,W)]):
            layer.data[idx].uv=uv
    # The clipped hedge is a continuous planted strip, not individual spheres.
    # Chamfered top edges and sparse leaf tips break its silhouette.
    for hue in ('39572E','546E36','60793C','496C37','354D2A','4F6B3B','65824B','354B2D',
                '748F4E','657B41','58753A','405B35'):
        special.setdefault(hue,(hue,29))
    group('园艺 ｜ 花木 · 立德楼平剪冬青')
    for sign in (-1,1):
        x0,x1=24.982,42.621
        section=((64.084,.182),(63.855,1.161),(64.065,1.347),
                 (65.441,1.36),(65.649,1.167),(65.539,.182))
        for j in range(72):
            a=x0+(x1-x0)*j/72
            b=x0+(x1-x0)*(j+1)/72
            def strip(x,i):
                y,z=section[i]
                return (sign*x,y+.024*cos(11.1*x),z+.022*sin(4.24*x)+.029*cos(1.41*x))
            for i in range(5):
                face([strip(a,i),strip(b,i),strip(b,i+1),strip(a,i+1)][::sign],
                     ('39572E','546E36','60793C','496C37','354D2A')[i])
            # Attach folded leaf blades to the actual surface. Interpolate
            # the same corners used by the hedge core so their roots stay tucked in.
            for _ in range(22):
                t=detail.uniform(.012,.988)
                u=detail.uniform(.03,.97)
                k=detail.choice((0,0,0,1,1,2,2,2))
                start=Vector(strip(a,k)).lerp(Vector(strip(b,k)),t)
                end=Vector(strip(a,k+1)).lerp(Vector(strip(b,k+1)),t)
                cross=(end-start).normalized()
                normal=Vector((0,-cross.z,cross.y))
                stem=start.lerp(end,u)-.006*normal
                angle=detail.uniform(-1.47,1.47)
                tangent=Vector((cos(angle),0,0))+sin(angle)*cross
                length=detail.uniform(.057,.106)
                tip=stem+length*tangent+normal*detail.uniform(.017,.051)
                side=normal.cross(tangent)*length*detail.uniform(.19,.327)
                mid=stem.lerp(tip,.52)+normal*detail.uniform(.004,.011)
                rim=mid-normal*.007
                hue=detail.choice(('4F6B3B','65824B','354B2D','58753A') if k==0
                                  else ('748F4E','657B41','58753A','65824B'))
                solid([stem,rim+side,tip,rim-side,mid],
                      [(0,4,1),(1,4,2),(2,4,3),(3,4,0)],hue)
        for x in (x0,x1):face([strip(x,j) for j in range(6)],'405B35')
    flush()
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
        # In the view across the road these two crowns just clear the gate wall.
        o.scale=(1.46,1.41,1.715)
        x=18.809*s
        box(x,16.096,.207,.338,.301,.093,'635E54')
        box(x,16.096,.257,.271,.239,.024,'lamp_warm')
        luminaire('景石旁 · 树下埋地灯',x,16.096,.335,9.818,2.946,(1.,.945,.754),1)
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
        # Continue the old random sequence for unrelated trees and shrubs.
        for length,r in ((41.38-25.753,.902),(40.762-25.468,.693)):
            for _ in range(round(length/(r*1.297))+1):rng.random()
        for _ in range(12):rng.random()
        for i,x in enumerate([15.625,19.43,23.61,27.81,32.16,36.51,40.98]):
            ob=add('立德楼前 · 雪松',cedar)
            ob.location=(s*x,max(69.745+.41*cos(i),ramp_bed_edge(x)+1.255),.148)
            ob.rotation_euler.z=detail.uniform(-pi,pi)
            r=detail.uniform(.829,1.031)
            ob.scale=(r,r,[.816,.925,.889,.965,.938,.877,1.049][i])
        for x in (13.75,18.634,22.77,27.85,32.33,37.618,41.683):
            hedge(s*x,69.106 if x>24 else max(70.141,ramp_bed_edge(x)+1.402),1.024,2,1.398,1.097,1.267)
        # The pair of rounded shrubs at the foot of the eight steps are placed on pots.
        X=s*7.991;Y=64.683
        hedge(X,Y,1.936,2,1.128,1.014,1.014)
        # Parterre seen against the rear edge of the lawn.
        for j in range(21 if s>0 else 0):
            a=j*pi/20
            hedge(s*(29.884+7.609*cos(a)),56.339-2.018*sin(a),.364,0,.754,.288,.496)
    for j in range(11):
        hedge(42.593+j*.531,-8.693,.638,0,.419,.342,.394)
    rng.setstate(seed)
    return hedge
plant_hedge=plant_border()
