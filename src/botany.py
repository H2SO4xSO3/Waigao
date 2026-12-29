"""枝叶网格。分枝按螺旋序错落，近景加入叶簇，远景使用多个可复用的疏密样本。"""
leaf_sets=[
 ('203F2F','335937','416D36','618941','799E4E','86A84C'),
 ('1B4639','325E42','42764A','588C4D','749C52','94AF59'),
 ('2F4C25','49652B','678136','7F9C43','9BAC4E','A8BA54'),
 ('244C3B','3B6E45','508545','76A144','93AF4C','B2BE5B'),
 ('17392F','204D3B','23563D','336449','467854','58884B'),
 ('294D34','34613A','487547','608541','819F53','91B156'),
 ('234334','346037','4B743E','62883D','7D9741','9AB15C'),
 ('234839','326041','407343','5B894C','689552','88A74B'),
 ('455729','5D6F32','758638','9AA342','B8BA56','D9C462')]
for leafset in leaf_sets:
    for hue in leafset:
        if hue not in special:special[hue]=(hue,12)
def sprig(x,y,z,w,d,h,palette,steps=8,tier=0,spray=34):
    # Small irregular crown with discrete colour changes at the perimeter and fine peripheral leaves.
    levels=4 if steps>=7 else 3
    a0=rng.uniform(0,2*pi)
    pts=[(x,y,z-h)]
    for j in range(1,levels):
        b=(j/levels-.5)*pi
        for i in range(steps):
            a=(i+.45*(j%2))*2*pi/steps+a0
            r=rng.uniform(.756,1.136)*cos(b)
            pts.append((x+w*cos(a)*r,y+d*sin(a)*r,z+h*(sin(b)+rng.uniform(-.13,.13))))
    top=len(pts);pts.append((x,y,z+h*.913))
    idx=len(V)
    V.extend(pts)
    def tri(a,b,c,light):
        F.append((idx+a,idx+b,idx+c))
        C.append(palette[max(0,min(len(palette)-1,light+tier+rng.choice((-1,0,0,0,0,1))))])
    for i in range(steps):
        nxt=(i+1)%steps
        tri(0,1+nxt,1+i,0)
        for j in range(levels-2):
            a=1+j*steps+i
            b=1+j*steps+nxt
            tri(a,b,a+steps,j+1)
            tri(b,b+steps,a+steps,j+1)
        k=top-steps
        tri(top,k+i,k+nxt,levels-1)
    for j in range(spray):
        el=1.-(j+.375)*2/spray
        a=a0+j*2.39996323
        r=rng.uniform(.81,1.19)*sqrt(1-el*el)
        xx=x+w*cos(a)*r
        yy=y+d*sin(a)*r
        zz=z+h*el*rng.uniform(.84,1.096)
        phi=a+rng.uniform(-.576,.576)
        width=min(w,d)*rng.uniform(.182,.346)
        U=width*cos(phi);W=width*sin(phi)
        dh=width*rng.uniform(-.423,.561)
        col=round(2.44+2.022*el)+tier+rng.choice((-1,0,0,1))
        shade=palette[max(0,min(5,col))]
        p=(xx-U,yy-W,zz-dh)
        q=(xx+U*1.341,yy+W*1.341,zz+dh)
        t=(xx-W*.837,yy+U*.837,zz+width*rng.uniform(-.426,.79))
        face([p,q,t],shade)
        if j%2==0:
            face([(xx+W*.789,yy-U*.789,zz-width*.644),q,p],palette[max(0,min(5,col-1))])

def makeTree(idx):
    group('乔木样本 %02d'%idx)
    col=leaf_sets[idx]
    def branch(a,b,r0,r1,hue='615142',n=6):
        ax=Vector(b)-Vector(a)
        u=ax.orthogonal().normalized();v=ax.normalized().cross(u)
        pts=[tuple(Vector(pt)+radius*(cos(t*2*pi/n)*u+sin(t*2*pi/n)*v))
             for pt,radius in ((a,r0),(b,r1)) for t in range(n)]
        solid(pts,[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)],hue)
    if idx<4 or idx==8:
        breadth=(1.054,1.0,1.083,.837,.89,1,1,1,1.052)[idx]
        slope=(.268,.181,.196,.314,.13,.2,.2,.2,.138)[idx]
        lean=rng.uniform(-.238,.238)
        branch((0,0,0),(.023,0,1.136),.209,.156,'E0E0D3',9)
        branch((.023,0,1.122),(lean,.059,4.44),.158,.043,'6C5744',8)
        for j in range(14):
            a=j*2.39996+.417
            frac=j/14
            rad=rng.uniform(1.625,2.256)*sqrt(1.-frac)*breadth
            x=rad*cos(a);y=rad*sin(a);z=3.296+slope*j+rng.uniform(-.311,.311)
            org=(lean*.5,.036,1.376+j*.165)
            bend=(x*.51+.108,y*.49,z*.71)
            branch(org,bend,.092,.053)
            branch(bend,(x,y,z),.061,.017)
            sprig(x,y,z,breadth*1.03,breadth*1.026,1.179,col,8,0,54)
            for i in range(14):
                t=i*2.39996+1.713*j
                u=1.-2*(i+.512)/14
                scale=rng.uniform(.68,1.112)*sqrt(1-u*u)
                dx=breadth*rng.uniform(.407,.626)
                xx=x+breadth*scale*cos(t);yy=y+breadth*scale*sin(t);zz=z+u*1.038
                sprig(xx,yy,zz,dx,dx*.946,dx*rng.uniform(.78,1.22),col,6,
                      (-1 if u<-.5 else 0 if u<.335 else 1),16)
                if i%3==0:branch((x,y,z-.251),(xx,yy,zz),.029,.009,n=4)
    elif idx==4:
        branch((0,0,0),(.01,.062,8.153),.194,.023,'6D5540')
        for j in range(12):
            z=1.168+j*.605
            rad=1.831*(1-j/12)**.794
            for k in range(14):
                a=j*.747+k*pi/7
                R=rad*rng.uniform(.803,1.136)
                x=R*cos(a);y=R*sin(a)
                branch((0,0,z+.453),(x,y,z-.13),.029,.009,n=4)
                sprig(.678*x,.678*y,z+.016,.364*rad,.37*rad,.568,col,6,0,15)
                for t in range(9):
                    alpha=a+t*.024-.112
                    xx=R*cos(alpha);yy=R*sin(alpha)
                    r1=rng.uniform(.759,1.105)
                    face([(xx*r1,yy*r1,z-rng.uniform(.138,.427)),
                          ((xx-.133*yy)*.659,(yy+.133*xx)*.659,z+.184),
                          (.478*xx,.478*yy,z+rng.uniform(.312,.821))],rng.choice(col[1:5]))
        sprig(0,0,8.071,.241,.252,.603,col,7,0,21)
    else:
        # Distant trees have fewer leaves, and a dozen crowns instead of a single sphere.
        branch((0,0,0),(.082,0,6.243),.294,.131,'665440',5)
        for j in range(14):
            a=j*2.39996+idx
            r=(2.671-.051*j)*sqrt(1-j/14)
            x=r*cos(a);y=r*sin(a)
            z=3.269+.31*j+rng.uniform(-.651,.532)
            D=rng.uniform(1.331,2.164)
            if j%2==0:branch((0,0,z*.424),(x,y,z),.158,.03,n=4)
            sprig(x,y,z,D,D*.966,D*rng.uniform(.834,1.096),col,7,0,18)
    ob=flush()
    templates[idx]=ob.data
    bpy.data.objects.remove(ob,do_unlink=True)
_botany_state=rng.getstate()
rng.seed(281042)
for i in range(len(leaf_sets)):makeTree(i)
rng.setstate(_botany_state)
def tree(x,y,size=1,kind=None,z=0):
    if kind is None:kind=rng.randrange(4)
    if kind==5:
        variation=int(abs(x*4.117+y*1.713))
        # The oblique approach down lane four now looks right over the
        # boundary. Give the first row the same crowns as the school trees.
        nearby=(-170<x<-153 or 153<x<222) and -33<y<382
        kind=(0,1,3)[variation%3] if nearby else 5+variation%3
    ob=add('行道树' if kind<5 or kind==8 else '林带',templates[kind])
    ob.location=(x,y,z);ob.rotation_euler.z=rng.uniform(0,pi*2)
    ob.scale=(size,size,size*rng.uniform(.889,1.183))

