"""Inner teaching facade details, arranged from classroom and bridge positions."""
def courtyard_windows(cx,cy,span,s,connections):
    front=cy+7.
    tower=cx-s*(span*.5-3.06)
    # The courtyard wall has pairs of tall panes with a blue-grey bottom light.
    # Skip the actual bridge portals and keep the old pane RNG sequence elsewhere.
    def free(x,j,pad):
        # On the first three floors the outer wing abuts the new annexe.
        if j<3 and any(r['levels']==5 and s*(x-r['x'])>0 for r in connections):return False
        return all(j>=r['levels'] or abs(r['x']-x)>r['width']*.5+pad for r in connections)
    def at(x,y,z,w,d,h,m):box(x,front+y,z,w,d,h,m)
    frame='394348';still='758285'
    group('庭院教室 ｜ 两扇高窗与下亮窗 %d'%cx)
    n=round((span-7.1)/3.21)
    pitch=(span-7.1)/n
    origin=cx-s*(span/2-6.36-pitch/2)
    for j in range(5):
        z=2.21+3.92*j
        at(tower,.083,z,1.675,.125,3.92,'glass2')
        at(tower,.155,z-1.047,1.7,.052,.062,frame)
        for i in range(n):
            x=origin+s*i*pitch
            if not free(x,j,1.02):continue
            at(x,.089,z,1.982,.112,2.42,frame)
            at(x,.163,z+.319,1.862,.054,1.681,'coolwindow')
            at(x,.169,z-.862,1.86,.057,.592,'869B98')
            at(x,.211,z-.555,1.93,.071,.055,'596264')
            at(x,.208,z,.063,.078,2.38,'687477')
            at(x,.182,z-1.213,2.157,.384,.106,'717978')
            if (i+j)%4==2:
                for k in (-1,1):
                    at(x+k*.793,.199,z+.314,.192,.021,1.688,'97A1A3')
            # Outdoor units are stacked vertically on brackets between bays.
            if i not in (0,3,7,11,15,18) or j==0:continue
            x-=s*pitch*.49
            if not free(x,j,.593) or not free(x,j-1,.593):continue
            h=z-1.995
            for k in (-1,1):
                at(x+.344*k,.266,h-.722,.055,.562,.074,'565B58')
                rod((x+.344*k,front+.047,h-1.07),(x+.344*k,front+.48,h-.75),.026,'565B58',5)
            at(x,.297,h,.837,.468,1.349,'D9D8CF')
            for k in (-1,1):
                Z=h+k*.324
                rod((x,front+.531,Z),(x,front+.564,Z),.271,'646E6C',12)
                for v in (-.15,-.05,.05,.15):
                    at(x,.576,Z+v,2*sqrt(.269**2-v*v),.022,.018,'B8BDB8')
    for i in (1,6,12,17):
        x=origin+s*(i-.5)*pitch
        if not free(x,0,.328):continue
        rod((x,front+.23,.17),(x,front+.23,19.93),.093,'E5E3D8',9)
        for j in range(5):
            at(x,.229,.862+j*3.92,.215,.225,.063,'A3A39B')
    # Two legible phrases on the rear of the front teaching wing.
    if cy==54:
        for positions,words in [([3.,3.446,3.897,4.347,4.795,5.208,5.966],'用最踏实的努力'),
                                ([10.98,11.892,12.319,12.75,13.183,13.612,14.041],'用最响亮的口号')]:
            for u,ch in zip(positions,words):
                textmesh(ch,origin+s*u*pitch,front+.171,12.081,.841,.75,'A63938','STXINGKA.TTF',.017,pi)
    flush()

def Lide_end(s):
    # Long narrow stair windows and the white end wall are visible above the courtyard roof.
    def block(y,z,w,h,key,d=.119,x=40.497):
        box(s*x,y,z,d,w,h,key)
    for k in range(5):
        z=2.33+k*4.38
        block(76.83,z,5.204,3.56,'glass3',.153)
        for j in range(5):block(74.267+j*1.282,z,.052,3.606,'657376',.08,40.62)
        block(76.83,z+1.037,5.19,.044,al,.053,40.64)
        block(76.83,z+2.04,5.37,.72,'596168',.247)
        block(84.69,z,2.449,3.176,'coolwindow')
        for j in range(3):block(83.5+j*1.186,z,.056,3.17,al,.067,40.605)
        for dz in (-.549,1.072):block(84.69,z+dz,2.49,.048,dark,.047,40.616)
        block(84.69,z-1.724,2.544,.307,base,.249)
        if k>=3:
            for oy in (90.1,94.84):block(oy,z,1.133,2.333,'glass2')
    for y in [78.17,79.52,83.02,84.37,88.07,89.42]:
        block(y,24.526,.696,2.725,'glass2',.141,40.672)
        block(y,24.524,.7,.062,'90999B',.141,40.703)

