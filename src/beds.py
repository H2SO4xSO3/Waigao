"""校园花池与植栽共用轴线。单位米，坐标来自楼体和航拍相对比例。"""
# x1, x2, y1, y2, number of trees, type, scale, hedge
# The inner walks between classroom blocks are reserved under the bridge decks.
bed_lines=[]
def bed(x0,x1,y0,y1,count,kind,size,hedge=True):
    assert x0<x1 and y0<y1
    x=(x0+x1)/2;y=(y0+y1)/2;w=x1-x0;d=y1-y0
    bed_lines.append((x,y,w,d,count,kind,size,hedge))
    box(x,y,.074,w+.275,d+.275,.145,'B9B9AF')
    box(x,y,.128,w,d,.077,'grass')
group('教学楼 ｜ 沿楼体花池与院内林带')
# West, east and southwest wings. Leave the approach to each tower and the classroom crosswalks open.
for x0,x1,y0,y1 in [(-57.63,-53.43,7.33,26.36),(53.921,59.32,8.66,22.77),
                   (53.92,59.32,27.43,33.44),(53.92,59.32,40.31,47.44),(53.92,59.32,54.93,72.25),
                   (53.92,59.32,77.1,88.22),(53.92,59.32,98.37,106.42)]:
    bed(x0,x1,y0,y1,round((y1-y0)/5),1,1.08)
box(59.873,36.889,.017,13.624,6.336,.034,'side_pavers')
# Two continuous teaching gardens and their two smaller southern neighbours.
exec(compile((src/'courtyard.py').read_text(encoding='utf-8-sig'),'courtyard','exec'),globals())
for layout in gardens:garden_paving(layout)
group('教学楼 ｜ 南院及西侧花池')
bed(-71.57,-63.25,32.03,43.1,1,1,.854,False)
bed(-131.5,-87.1,106.1,110.9,8,1,.929)
# Behind the main building, bends and entrance are tied to the south face.
exec(compile((src/'sports_garden.py').read_text(encoding='utf-8-sig'),'sports_garden','exec'),globals())
sports_forecourt()
exec(compile((src/'square_west.py').read_text(encoding='utf-8-sig'),'square_west','exec'),globals())
square_west()
exec(compile((src/'sports_verges.py').read_text(encoding='utf-8-sig'),'sports_verges','exec'),globals())
exec(compile((src/'gym_west.py').read_text(encoding='utf-8-sig'),'gym_west','exec'),globals())
group('体育馆 ｜ 东门行道树池')
for lo,hi in hall_beds:bed(26.92,31.76,lo,hi,5,8,1.092)
# Trees along the table area stop outside the ends of the rows. Clear the whole court.
group('球场 ｜ 场外树池和通道')
bed(123.05,126.21,78.33,104.27,5,1,.771)
bed(129.9,139.667,74.46,104.21,6,0,.974)
exec(compile((src/'district.py').read_text(encoding='utf-8-sig'),'district.py','exec'),globals())
district_paving()
group('运动区 ｜ 围墙与跑道边分段树池')
for a,b in court_beds:bed(42.68,46.62,a,b,round((b-a)/5),3,1.)
# A single narrow verge fits between lane eight and the east boundary.
# Break it at each floodlight, leaving the whole approach from the washroom clear.
for i in range(6):
    a=189.62 if i==0 else 211+31*(i-1)+1.47
    b=351.93 if i==5 else 211+31*i-1.47
    bed(TRACK_X+47.293,152.351,a,b,(3,5,5,5,5,2)[i],1,.966)
for a,b in [(67.72,86.),(86.7,111.),(111.7,139.55)]:
    bed(a+TRACK_DX,b+TRACK_DX,362.19,365.423,round((b-a)/6.3),1,1.504,False)

def plant_beds():
    section('07C  校园林荫 ｜ 教学楼与体育馆、运动区')
    state=rng.getstate()
    rng.seed(535028)
    for x,y,w,d,count,kind,size,hedge in bed_lines:
        if kind==8 and y<167:
            # Preserve the east bank and the playing fields when the two
            # former west beds move into their own planting sequence.
            for lo,hi in hall_beds:
                for _ in range(5*4+round((hi-lo)/1.139)):rng.random()
        along=w>=d
        length=max(w,d)
        for j in range(count):
            t=(j+.5)/count-.5
            scale=rng.uniform(.912,1.076)*size
            tx=x+(t*w if along else rng.uniform(-.183,.183))
            ty=y+(t*d if not along else rng.uniform(-.183,.183))
            if kind==8:
                # In the aerial view each bank reads as a connected yellow
                # canopy. Its crown flares out above a straight clear stem.
                yaw=rng.uniform(0,2*pi)
                tall=scale*rng.uniform(.888,1.039)
                verge_instance('金叶' if j%2 else '金叶乙',
                               '体育馆侧门 · 黄绿树列',tx,ty,.166,yaw,scale,scale,tall)
            else:
                tree(tx,ty,scale,kind if j%4!=1 else 0,.16)
        if not hedge:continue
        # Low clipped planting is kept inside the kerb. Breaks correspond to crossing paths.
        n=max(2,round(length/1.139))
        for j in range(n):
            t=(j+.5)/n-.5
            a=x+(w*t if along else (-1 if x>0 else 1)*(w*.5-.77))
            b=y+(-d*.5+.76 if along else d*t)
            plant_hedge(a,b,.462,2 if kind!=8 else 3,.697,.396,.643)
    # A continuous clipped band on the lawn in front of the westernmost classroom tower.
    for j in range(22):
        a=j*pi/21
        plant_hedge(-67.38+2.811*cos(a),37.36-3.974*sin(a),.443,0,.638,.339,.539)
    rng.setstate(state)
