"""三层后楼与五层连廊共用结构轴线。外向为 s，沿门厅中线保留穿楼通道。"""

def teaching_annex(row,grid):
    s=-row['face']
    cx,_=row['south']
    x=row['x'];r=row['width']*.5
    a,b=row['y0'],row['y1']
    mid=(a+b)/2
    length=b-a
    # The roof runs from the fourth-floor sill back to the recessed end wall.
    inner=x+s*r
    outer=cx+s*(32.5 if cx==-94 else 36.)-s*1.64
    depth=abs(outer-inner)
    xc=(outer+inner)*.5
    tag='教学楼 ｜ '+row['tag'].split(' · ')[0]+' · 三层后楼'
    light='F1EFE6'
    coping='666764'
    iron='40474A'
    soffit='C0C1BB'
    clear=(grid[5]-mid)+.178  # side-door pulls stay behind the opening
    top=class_deck(3)
    assert 3.59<clear<3.89 and 15.<depth<23.

    def block(y,z,span,h,mat):
        box(xc,y,z,depth,span,h,mat)

    def outer_detail(y,z,d,w,h,o,mat):
        box(outer+s*o,y,z,d,w,h,mat)

    def pane(y,z,o,w,h,fixed=False):
        # Dark aluminium deep reveal, two casements, clerestory, drip ledge.
        outer_detail(y,z,.158,w+.146,h+.153,o+.065,iron)
        outer_detail(y,z,.044,w-.035,h-.03,o+.158,'glass2' if fixed else 'glass')
        outer_detail(y,z,.061,.066,h+.002,o+.202,'848D8A')
        outer_detail(y,z+.32*h,.074,w,.064,o+.202,'848D8A')
        outer_detail(y,z-.5*h-.094,.394,w+.281,.092,o+.139,'969891')

    group(tag+' · 门厅与教室')
    for sign in (-1,1):
        yy=mid+sign*(length*.25+clear*.5)
        width=length/2-clear
        block(yy,2.021,width,4.042,'989793')
        block(yy,1.034,width+.012,2.061,'777877')
        # Longitudinal strips are set back from the gallery walking surface.
        box(inner-s*.075,yy,1.941,.177,width,3.621,'A8AAA6')
        for k in (0,1):
            y=mid+sign*(clear+2.346+4.683*k)
            box(inner-s*.188,y,2.315,.14,3.355,1.973,iron)
            box(inner-s*.271,y,2.311,.062,3.104,1.804,'glass2')
            box(inner-s*.301,y,2.542,.071,3.21,.052,'858B89')
            for offset in (-.544,.544):
                box(inner-s*.313,y+offset,2.284,.084,.064,1.99,'6D7476')
        # Recessed side doors inside the covered passage.
        for u in (.258,.742):
            X=inner+s*u*depth
            y=mid+sign*clear
            box(X,y-sign*.082,1.581,2.454,.238,2.744,iron)
            for q in (-1,1):
                box(X+q*.576,y-sign*.203,1.531,1.067,.064,2.461,'626965')
                box(X+q*.576,y-sign*.249,1.969,.837,.053,1.199,'glass2')
                box(X+q*.137,y-sign*.312,1.428,.047,.101,.419,'B6B8AF')
            box(X,y-sign*.246,3.054,2.437,.17,.247,'glass')
    block(mid,2.036+top/2,length,top-4.072,light)
    block(mid,3.876,length,.44,soffit)
    block(mid,.15,clear*2,.3,'landing')
    block(mid,top-.15,length,.297,'C4C3B8')
    for f in (.137,.367,.633,.863):
        X=inner+s*depth*f
        box(X,mid,3.584,.38,2*clear,.257,'BCBFB8')
        box(X,mid,3.426,.175,1.456,.061,'lamp_warm')
        luminaire('教学楼 · 后楼穿堂灯',X,mid,3.311,6.748,.851,aim=-1)
    for i in range(round(depth/1.692)):
        box(inner+s*(.791+i*1.667),mid,.301,.014,2*clear-.084,.004,'90928F')
    for j in (1,2):
        z=class_deck(j)
        # Inner face across the gallery, aligned to the eight exterior bays.
        for k in range(8):
            yc=(grid[k]+grid[k+1])/2
            door=k in (2,5)
            h=2.748 if door else 1.996
            wid=1.349 if door else 2.356
            zc=z+1.39 if door else z+1.891
            box(inner-s*.102,yc,zc,.212,wid+.147,h+.106,'565759')
            box(inner-s*.227,yc,zc,.065,wid,h,'glass2' if not door else '6A7475')
            if door:
                box(inner-s*.283,yc,zc+.441,.068,wid-.222,1.057,'glass')
                box(inner-s*.359,yc+.47,zc-.193,.12,.081,.359,'ADAEA3')
            else:
                box(inner-s*.283,yc,zc,.08,.063,h,'B5B7B4')
                box(inner-s*.291,yc,zc+.515,.071,wid,.063,'C2C3BE')

    group(tag+' · 北窗、外门和空调机组')
    for sign in (-1,1):
        outer_detail(mid+sign*(length/4+clear*.5),2.043,.17,length/2-clear+.013,4.035,.081,'6C706F')
        outer_detail(mid+sign*(clear+.35),1.961,.533,.67,3.903,.224,'5B5C5A')
        for offset in (5.851,10.841):pane(mid+sign*offset,2.127,.165,2.384,1.841,True)
    for z in (4.087,7.98,11.765):
        outer_detail(mid,z,.263,length+.213,.216,.123,'CDCDC3')
        outer_detail(mid,z-.151,.222,length+.162,.092,.144,'858781')
    for j in (1,2):
        z=class_deck(j)
        for k in range(7):
            y=mid+(k-3)*(length-3.974)/6
            if k in (1,5):
                outer_detail(y,z+1.49,.165,1.678,2.909,.071,iron)
                outer_detail(y,z+1.532,.071,1.489,2.653,.18,'glass2')
                outer_detail(y,z+2.325,.08,1.547,.079,.215,'828885')
                outer_detail(y,z+.014,.834,2.16,.163,.407,'9C9C98')
                for d in (-1,1):outer_detail(y+d*.981,z+.446,.08,.062,.86,.729,'5A615F')
                for h in (.286,.573,.855):outer_detail(y,z+h,.052,2.023,.049,.739,'686F6D')
            else:pane(y,z+1.914,0.,1.774,1.735,k%3==0)
        for t in (-1,1):
            y=mid+t*(length*.5-4.358)
            outer_detail(y,z+.783,.489,1.021,.746,.307,'D3D0C6')
            rod((outer+s*.561,y-.046,z+.781),(outer+s*.599,y-.046,z+.781),.277,'616662',16)
            for k in range(-2,3):outer_detail(y-.046,z+.784+.093*k,.037,.424,.021,.621,'B2B6AF')
            for q in (-1,1):outer_detail(y+q*.415,z+.369,.667,.058,.077,.333,'666765')
    for sign in (-1,1):
        y=mid+sign*(length*.5-.435)
        rod((outer+s*.272,y,.088),(outer+s*.272,y,top+.309),.093,'787F7E',10)
        for z in (1.978,5.789,10.671):outer_detail(y,z,.365,.218,.079,.198,'656B6B')
    outer_detail(mid,.099,1.435,2*clear+.142,.197,.717,'landing')
    outer_detail(mid,.045,.348,2*clear+.16,.09,1.604,'landing')
    outer_detail(mid,3.784,1.347,2*clear+1.403,.194,.656,'7E8581')
    outer_detail(mid,3.655,1.312,2*clear+1.426,.094,.658,'A6A9A6')

    group(tag+' · 条纹草坪屋面与排水')
    # Ten bands parallel to the classroom walls. Allow room at the edges
    # for the perimeter drain, its grilles and a narrow roof parapet.
    width=(length-.986)/10.
    for k in range(10):
        y=a+.493+(k+.5)*width
        box(xc,y,top+.028,depth-.951,width,.063,'roof_grass_a' if k%2 else 'roof_grass_b')
    for t in (-1,1):
        y=mid+t*(length*.5-.25)
        box(xc,y,top+.044,depth,.498,.092,coping)
        box(xc,y+t*.104,top+.315,depth,.184,.621,'81847F')
        box(xc,y+t*.104,top+.648,depth,.238,.078,'515958')
        for i in range(6):
            xx=inner+s*(1.348+i*(depth-2.674)/5)
            box(xx,y-t*.107,top+.107,.624,.173,.031,'404642')
            for k in range(-4,5):
                box(xx+k*.064,y-t*.107,top+.129,.021,.177,.019,'A1A29C')
    for X in (inner+s*.225,outer-s*.225):
        box(X,mid,top+.041,.482,length-.908,.087,coping)
    box(outer-s*.07,mid,top+.345,.228,length,.705,'777B76')
    box(outer-s*.08,mid,top+.751,.348,length+.044,.116,'535956')
    for i in range(13):
        outer_detail(a+.264+(length-.528)*i/12,top+.91,.049,.049,.369,-.144,'616762')
    outer_detail(mid,top+1.098,.047,length-.426,.047,-.144,'71746E')
    flush()
