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
                   (53.92,59.32,27.43,47.44),(53.92,59.32,54.93,72.25),
                   (53.92,59.32,77.1,88.22),(53.92,59.32,98.37,111.62)]:
    bed(x0,x1,y0,y1,round((y1-y0)/5),1,1.08)
# Two continuous teaching gardens and their two smaller southern neighbours.
exec(compile((src/'courtyard.py').read_text(encoding='utf-8-sig'),'courtyard','exec'),globals())
for layout in gardens:garden_paving(layout)
group('教学楼 ｜ 西端小花池')
for a,b,y0,y1 in [(-134.37,-122.54,64.73,72.29),(-134.37,-122.54,77.2,84.04),
                  (123.26,133.75,25.32,33.31),(123.26,133.75,38.95,46.33)]:
    bed(a,b,y0,y1,round((b-a)/5.55),3,.819)
bed(-71.57,-63.25,32.03,43.1,1,1,.854,False)
bed(-131.5,-87.1,106.1,110.9,8,1,.929)
# Behind the main building, bends and entrance are tied to the south face.
exec(compile((src/'sports_garden.py').read_text(encoding='utf-8-sig'),'sports_garden','exec'),globals())
sports_forecourt()
exec(compile((src/'square_west.py').read_text(encoding='utf-8-sig'),'square_west','exec'),globals())
square_west()
group('体育馆 ｜ 侧门行道树池')
# Gym doors on each side are at y=161 and 173. Keep a clear passage around both.
for x in (-39.34,29.34):
    for lo,hi in [(133.2,157.5),(176.5,199.32)]:bed(x-2.42,x+2.42,lo,hi,5,8,1.092)
# Trees along the table area stop outside the ends of the rows. Clear the whole court.
group('球场 ｜ 场外树池和通道')
bed(74.27,116.26,76.168,80.37,7,1,.728)
bed(74.78,115.89,105.01,108.99,7,3,.862)
bed(121.8,126.21,78.33,107.92,5,1,.764)
bed(129.9,139.667,74.46,109.9,5,0,.948)
for a,b in [(52.5,62.4),(68.91,109.48),(116.52,141.51)]:
    bed(a,b,111.92,115.51,round((b-a)/5.43),1,.879)
for a,b in [(118.68,131.25),(138.9,163.03),(171.41,182.7)]:bed(42.68,46.62,a,b,round((b-a)/5),3,1.)
# Keep the north and east stands clear. The track continues north past y=356.
bed(143.53,147.118,189.62,351.93,25,1,1.187)
for a,b in [(67.72,86.),(86.7,111.),(111.7,139.55)]:
    bed(a,b,362.19,365.423,round((b-a)/6.3),1,1.504,False)

def plant_beds():
    section('07C  校园林荫 ｜ 教学楼与体育馆、运动区')
    state=rng.getstate()
    rng.seed(535028)
    for x,y,w,d,count,kind,size,hedge in bed_lines:
        along=w>=d
        length=max(w,d)
        for j in range(count):
            t=(j+.5)/count-.5
            scale=rng.uniform(.912,1.076)*size
            tx=x+(t*w if along else rng.uniform(-.183,.183))
            ty=y+(t*d if not along else rng.uniform(-.183,.183))
            tree(tx,ty,scale,kind if j%4!=1 or kind==8 else 0,.16)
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
