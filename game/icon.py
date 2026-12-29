"""Vector shapes for the game's own executable icon."""
from pathlib import Path
from PIL import Image,ImageDraw
p=Path(__file__).resolve().parents[1]/'work/play/campus.ico'
im=Image.new('RGBA',(384,384))
d=ImageDraw.Draw(im)
d.rounded_rectangle((0,0,383,383),82,fill='#132F46')
d.rounded_rectangle((14,14,369,369),70,outline='#6FD9BE',width=8)
d.polygon([(48,297),(48,141),(336,141),(336,297)],'#8CDDCB')
d.rectangle((120,112,264,298),fill='#F8F4E3')
d.rectangle((150,132,234,296),fill='#194E66')
for y in (164,208,252):
    for x in (65,280):d.rectangle((x,y,x+38,y+23),fill='#194E66')
for y in (176,222):
    d.rectangle((150,y,234,y+6),fill='#8CDDCB')
d.rectangle((42,291,342,307),fill='#F8F4E3')
d.rectangle((186,51,195,121),fill='#F8F4E3')
d.polygon([(196,52),(266,52),(253,71),(266,88),(196,88)],fill='#FFAD4C')
d.polygon([(192,238),(237,327),(192,307),(147,327)],fill='#FFBD5D',outline='#12324B',width=5)
im.save(p,format='ICO',sizes=[(s,s) for s in (16,24,32,48,64,96,128,256)])
