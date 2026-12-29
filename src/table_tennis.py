"""Outdoor play area to the east of the main walkway.
Two rows from the alumnus' description. 30 tables from the 2021 school profile.
"""
def outdoor_tables():
    section('06B  东区 · 乒乓球场')
    group('乒乓球场 · 磨砂硬地')
    # One extra bay of clearance for the shaded walkway beside the east gallery.
    centre=96.9
    basez=.068
    box(centre,92.6,.029,43.9,20.1,.054,'C8C6BD')
    box(centre,92.6,.058,43.41,19.68,.020,'tt_paving')
    # A shallow edge drain only at the outer boundary, walkable on both sides.
    for j in (-1,1):
        box(centre+j*21.83,92.6,.062,.092,19.75,.023,'7C8787')
    flush()
    group('乒乓球台 · 样板')
    bright='F8F9EE'; blue='16629D'; frame='205077'; foot='186D91'
    length,width,ht=2.740,1.525,.76
    box(0,0,ht-.03,width,length,.060,blue)
    box(0,0,ht-.08,width-.052,length-.035,.043,frame)
    for s in (-1,1):
        box(s*(width/2-.01),0,ht+.0009,.020,length,.0018,bright)
        box(0,s*(length/2-.01),ht+.0009,width-.04,.020,.0018,bright)
        box(s*.66,0,.631,.055,2.49,.065,frame)
        # Steel trestle, braces, contrasting foot pads and bolted floor plates.
        for d in (-1,1):
            x,y=s*.556,d*.876
            box(x,y,.025,.162,.214,.05,'3F5059')
            box(x,y,.086,.103,.115,.105,'D6DCDB')
            box(x,y,.374,.085,.097,.545,foot)
            rod((x,y,.204),(x,d*.50,.624),.024,foot,8)
        box(0,s*.876,.236,1.123,.059,.062,foot)
        box(0,s*.876,.636,1.355,.080,.059,frame)
        box(s*.556,0,.31,.048,1.77,.055,foot)
    box(0,0,ht+.0012,.003,length,.0024,bright)
    # Net height 152.5 mm; narrowly spaced threads and a white top band.
    for s in (-1,1):
        box(s*.824,0,.729,.196,.037,.035,frame)
        box(s*.915,0,.814,.022,.022,.205,'2F4559')
    for i in range(91):
        box((i-45)*.0201,0,ht+.076,.0045,.005,.15,'264055')
    for i in range(7):
        box(0,0,ht+.012+.019*i,1.824,.0045,.0055,'314258')
    box(0,0,ht+.1465,1.854,.013,.012,bright)
    proto=flush()
    for row,y in enumerate([87.95,97.65]):
        for j in range(15):
            name='乒乓球台 · %s排 %02d'%('南北'[row],j+1)
            obj=proto if row==0 and j==0 else add(name,proto.data)
            obj.name=name
            obj.location=(centre+(j-7)*2.80,y,basez)
            obj['说明']='室外球台｜台面 2.74 m × 1.525 m'
outdoor_tables()
