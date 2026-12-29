"""Outdoor play area to the east of the main walkway.
Two rows from the alumnus' description. 30 tables from the 2021 school profile.
"""
def outdoor_tables():
    section('06B  东区 · 乒乓球场')
    group('乒乓球场 · 灰色小方砖')
    # One extra bay of clearance for the shaded walkway beside the east gallery.
    centre=96.9
    basez=.068
    box(centre,92.6,.029,43.9,20.1,.054,'C8C6BD')
    box(centre,92.6,.058,43.41,19.68,.020,'basket_pavers')
    # A shallow edge drain only at the outer boundary, walkable on both sides.
    for j in (-1,1):
        box(centre+j*21.83,92.6,.062,.092,19.75,.023,'7C8787')
    flush()
    group('乒乓球台 · 样板')
    bright='F6F6EF'; blue='467EAA'; frame='234E77'
    foot='9B3433'; net='BE3C42'
    length,width,ht=2.740,1.525,.76
    box(0,0,ht-.027,width,length,.054,blue)
    box(0,0,ht-.059,width-.027,length-.028,.012,frame)
    # The two tubular trestles are arcs of a circle viewed side-on. Their
    # centre is below ground; both tips rest on small shoes at pavement level.
    run,rise=.989,.639
    radius=(run*run+rise*rise)/(2*rise)
    aperture=atan2(run,radius-rise)
    for s in (-1,1):
        box(s*(width/2-.01),0,ht+.0009,.020,length,.0018,bright)
        box(0,s*(length/2-.01),ht+.0009,width-.04,.020,.0018,bright)
        x=s*.554
        box(x,0,.674,.053,2.54,.049,frame)
        def tube(k):
            angle=aperture*(k/12-1)
            return (x,radius*sin(angle),.025+rise-radius*(1-cos(angle)))
        for j in range(24):
            rod(tube(j),tube(j+1),.0275,foot,8)
        for d in (-1,1):
            box(x,d*run,.014,.101,.127,.028,'71504C')
            rod(tube(12+7*d),(x,d*1.067,.667),.018,foot,8)
            rod(tube(12+7*d),(-x,d*.378,.663),.013,'813C38',6)
        box(0,s*.923,.679,1.342,.055,.046,frame)
    box(0,0,ht+.0012,.003,length,.0024,bright)
    # Red perforated steel divider with clipped corners and through slots.
    for s in (-1,1):
        box(s*.788,0,.729,.126,.043,.035,foot)
        box(s*.83,0,.809,.027,.021,.166,net)
        rod((s*.83,0,.89),(s*.811,0,.904),.011,net,6)
    for i in range(58):
        box((i-28.5)*.0284,0,ht+.076,.009,.012,.133,net)
    for i in range(6):
        box(0,0,ht+.014+.024*i,1.661,.016,.0075,net)
    box(0,0,ht+.1465,1.629,.026,.012,'C63B3B')
    proto=flush()
    for row,y in enumerate([87.95,97.65]):
        for j in range(15):
            name='乒乓球台 · %s排 %02d'%('南北'[row],j+1)
            obj=proto if row==0 and j==0 else add(name,proto.data)
            obj.name=name
            obj.location=(centre+(j-7)*2.80,y,basez)
            obj['说明']='室外球台｜台面 2.74 m × 1.525 m'
outdoor_tables()
