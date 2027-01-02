# -*- coding: utf-8 -*-
"""Rebuild the campus with Blender 5. Run from the project root."""
import bpy, math, random, json, sys, os, time
import numpy as np
from pathlib import Path
from mathutils import Vector
from math import pi, sin, cos, sqrt, atan2, hypot
root=Path(__file__).resolve().parent.parent
src=root/'src'
os.chdir(root)
random.seed(510)
rng=random.Random(3541)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.name='01  校园宣传片'
scene.render.engine='CYCLES'
scene.cycles.samples=12
scene.cycles.use_denoising=True
scene.render.resolution_x=1920
scene.render.resolution_y=1080
scene.render.resolution_percentage=100
scene.render.fps=24
scene.frame_start=1
scene.frame_end=960
scene.unit_settings.system='METRIC'
scene.render.image_settings.file_format='PNG'
scene.render.filepath='//渲染/外高_'
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.view_settings.exposure=.045
bpy.context.preferences.filepaths.save_version=0
def section(title):
 global coll
 coll=bpy.data.collections.new(title)
 scene.collection.children.link(coll)
def add(name,data):
 obj=bpy.data.objects.new(name,data);coll.objects.link(obj);return obj
sys.path.insert(0,str(src))
from surfaces import load_surfaces, surface_nodes, FIR_UV
load_surfaces(src/'surfaces')
mats={}
backlit_leaves=set()
# IDs 15..17 are reserved for playable characters. Distinguish fixtures
# from white masonry so only the actual light sources emit after dusk.
special={
 'coolwindow':('636F6D',1),
 'glass':('667676',1),
 'glass2':('465558',1),
 'glass3':('829090',1),
 'river':('61ACB1',2),
 'yard_grass':('717F49',3), 'throw_lawn':('9C9D51',3),
 'grass':('727F51',3),
 'stone':('BCB9B4',4),
 'tarmac':('575652',5),
 'flag':('DF1D23',6),
 'star':('FFDB35',6),
 'brick':('605B56',7),
 'side_pavers':('ABA79F',8),
 'walk':('B6A895',8),
 'gate_fan':('C9A98C',8), 'gate_slate':('767775',8),
 'press_red':('A56559',8), 'press_gray':('91908A',8),
 'notice_red':('991E25',32),
 'courtyard_brick':('515159',9),
 'lobby_tile':('535358',9),
 'bond':('544F4D',9),
 'vault':('CEDCDE',10),
 'E8E5DC':('D6D3CC',11),
 'F1EFE6':('DAD8D3',11),
 'granite':('AC9F8D',13), 'rose_stone':('AB7969',13), 'wheat_stone':('BCAC91',13),
 'pebbles':('C8C4B9',14),
 'pale_aggregate':('D9D4C5',14),
 'lamp_warm':('FFF0CA',18),
 'lamp_cool':('F1F8FF',19),
 'gate_ruby':('AE242B',20),
 'led_type':('FB6454',21),
 'canopy_glass':('91AEAA',22), 'board_glass':('89AAA1',22),
 'stone_sphere':('AFADA5',23),
 'brass_letters':('BB8E43',24),
 'lobby_glass':('728589',25),
 'needles':('344B34',26),
 'plaza_lane':('A8A7A2',27),
 'gym_paving':('979995',27),
 'west_paver':('818482',36), 'west_skirt':('A2A49F',27),
 'west_ground':('535C3A',3), 'west_soil':('544A39',3),
 'west_bark':('5F554A',39), 'west_bark_mid':('6A6053',39), 'west_bark_lit':('726959',39),
 'hall_base':('595D60',9),
 'landing':('AAA59F',28), 'rose_granite':('AD8F8C',28),
 'track_oxide':('AE5749',30), 'track_russet':('AC5243',30),
 'track_infield':('A34F41',30), 'sport_court':('AD605B',30),
 'court_green':('508775',30), 'court_jade':('548F7D',30), 'court_key':('B96460',30),
 'roof_grass_a':('60783C',31), 'roof_grass_b':('758B41',31),
 'football_light':('568A4D',31), 'football_dark':('39714A',31),
 'membrane':('514F4E',34), 'roof_slab':('B6B0A6',34),
 'stand_green':('458658',30), 'stand_blue':('2384AC',30),
 'stand_red':('AD4540',30), 'rostrum':('A94941',30),
 'side_lane':('B3B2AA',27), 'tt_paving':('A8A19A',27),
 'basket_pavers':('A99888',35), 'paver_bond':('9E9388',36),
 'apartment_brick':('998B7A',36), 'avenue_brick':('8E7C72',36),
 'track_gate_brick':('916B5D',36), 'porch_floor':('486759',30),
 'gallery_stone':('ACACA1',28), 'exit_mark':('35DF8C',19),
 'walk_stone':('99958D',38), 'portico_stone':('A3A299',38),
 'led_panel':('342628',32), 'lobby_strip':('FFEBC1',33),
}
def colorcode(key):
 return special.get(key,(key,0))
def srgb(k):
 c,typ=colorcode(k)
 return [int(c[i:i+2],16)/255 for i in (0,2,4)]
def material(key):
 if key in mats:return mats[key]
 c,typ=colorcode(key);mat=bpy.data.materials.new(key)
 rgb=tuple(((i+0.055)/1.055)**2.4 for i in srgb(key))
 mat.diffuse_color=rgb+(1.,)
 mat.use_nodes=True
 bs=mat.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=rgb+(1.,)
 bs.inputs['Roughness'].default_value={1:.22,2:.24,6:.56}.get(typ,.75)
 if typ in (1,22,24,25):
  bs.inputs['Metallic'].default_value=.72 if typ==24 else .38
  bs.inputs['Roughness'].default_value=.27 if typ==24 else .18
 if typ in (18,19,20,21):
  bs.inputs['Emission Color'].default_value=rgb+(1.,)
  bs.inputs['Emission Strength'].default_value={18:.5,19:.4,20:.65,21:1.4}[typ]
 if typ==25:
  # The inner jambs and lights are visible through the panes in Cycles.
  bs.inputs['Alpha'].default_value=.119
  bs.inputs['Roughness'].default_value=.095
  mat.diffuse_color=rgb+(.321,)
 if typ==33:
  bs.inputs['Emission Color'].default_value=rgb+(1.,)
  bs.inputs['Emission Strength'].default_value=9.5
 if typ==22:
  bs.inputs['Alpha'].default_value=.55
  mat.diffuse_color=rgb+(.55,)
 if typ in (1,6):
  bs.inputs['Emission Color'].default_value=rgb+(1.,)
  bs.inputs['Emission Strength'].default_value=.32
 if typ in (2,3,4,5,7,8,12,13,29,34):
  nodes=mat.node_tree.nodes;links=mat.node_tree.links
  tex=nodes.new('ShaderNodeTexNoise');tex.location=(-560,0);tex.inputs['Scale'].default_value={2:1.1,3:.7,4:3.,5:6.,7:3.,8:6.,12:7.5,13:14.,29:8.9,34:.66}[typ]
  uv=nodes.new('ShaderNodeTexCoord');uv.location=(-810,0);links.new(uv.outputs['Object'],tex.inputs[0])
  ramp=nodes.new('ShaderNodeValToRGB');ramp.location=(-290,0)
  ramp.color_ramp.elements[0].color=tuple(v*(.43 if typ==3 else .58 if typ in (12,29) else .79) for v in rgb)+(1.,)
  ramp.color_ramp.elements[1].color=tuple(v*1.14 for v in rgb)+(1.,)
  links.new(tex.outputs[0],ramp.inputs[0]);links.new(ramp.outputs[0],bs.inputs[0])
 if typ in (12,29):
  # Fine colour and relief on the compacted crowns and clipped hedge.
  smalltex=nodes.new('ShaderNodeTexVoronoi');smalltex.location=(-790,362)
  smalltex.inputs['Scale'].default_value=22.7
  links.new(uv.outputs['Object'],smalltex.inputs[0])
  leaf=nodes.new('ShaderNodeValToRGB');leaf.location=(-561,396)
  leaf.color_ramp.elements[0].position=.188
  leaf.color_ramp.elements[0].color=(1.318,1.281,1.165,1.)
  leaf.color_ramp.elements[1].position=.699
  leaf.color_ramp.elements[1].color=(.312,.39,.232,1.)
  links.new(smalltex.outputs['Distance'],leaf.inputs[0])
  foliage=nodes.new('ShaderNodeMixRGB');foliage.location=(-240,362)
  foliage.blend_type='MULTIPLY';foliage.inputs[0].default_value=.819
  links.new(ramp.outputs['Color'],foliage.inputs[1])
  links.new(leaf.outputs['Color'],foliage.inputs[2])
  links.new(foliage.outputs[0],bs.inputs['Base Color'])
  bump=nodes.new('ShaderNodeBump');bump.location=(-280,-298)
  bump.inputs['Distance'].default_value=.021
  bump.inputs['Strength'].default_value=.762
  links.new(leaf.outputs[0],bump.inputs['Height'])
  links.new(bump.outputs[0],bs.inputs['Normal'])
  bs.inputs['Roughness'].default_value=.576
  if key in backlit_leaves:
   # Pruned and flowering crowns transmit some sun through the leaf.
   # Cut small gaps into the edge instead of a solid faceted silhouette.
   gaps=nodes.new('ShaderNodeMath');gaps.location=(-300,-526)
   gaps.operation='LESS_THAN';gaps.inputs[1].default_value=.659
   links.new(smalltex.outputs['Distance'],gaps.inputs[0])
   links.new(gaps.outputs[0],bs.inputs['Alpha'])
   thin=nodes.new('ShaderNodeBsdfTranslucent');thin.location=(12,535)
   links.new(ramp.outputs['Color'],thin.inputs['Color'])
   links.new(bump.outputs[0],thin.inputs['Normal'])
   mix=nodes.new('ShaderNodeMixShader');mix.location=(391,366)
   mix.inputs[0].default_value=.244
   links.new(bs.outputs[0],mix.inputs[1]);links.new(thin.outputs[0],mix.inputs[2])
   out=nodes.get('Material Output');out.location=(658,366)
   links.new(mix.outputs[0],out.inputs['Surface'])
 if typ==39:
  # Fine longitudinal grain with irregular lighter bark scales.
  nodes,links=mat.node_tree.nodes,mat.node_tree.links
  uv=nodes.new('ShaderNodeTexCoord');uv.location=(-1190,0)
  scale=nodes.new('ShaderNodeVectorMath');scale.operation='MULTIPLY';scale.location=(-984,0)
  scale.inputs[1].default_value=(2.36,2.36,.672)
  links.new(uv.outputs['Object'],scale.inputs[0])
  tex=nodes.new('ShaderNodeTexNoise');tex.location=(-751,0)
  tex.inputs['Scale'].default_value=7.3
  tex.inputs['Detail'].default_value=5.
  tex.inputs['Distortion'].default_value=.327
  links.new(scale.outputs[0],tex.inputs[0])
  ramp=nodes.new('ShaderNodeValToRGB');ramp.location=(-501,0)
  for v,position,ratio in ((0,.375,.498),(1,.635,1.61)):
   pt=ramp.color_ramp.elements[v];pt.position=position
   pt.color=tuple(x*ratio for x in rgb)+(1.,)
  links.new(tex.outputs[0],ramp.inputs[0]);links.new(ramp.outputs[0],bs.inputs[0])
  bump=nodes.new('ShaderNodeBump');bump.location=(-241,-322)
  bump.inputs['Distance'].default_value=.018
  bump.inputs['Strength'].default_value=.69
  links.new(tex.outputs[0],bump.inputs['Height']);links.new(bump.outputs[0],bs.inputs['Normal'])
 if key in ('BBCECF','A2BFC0'):
  bs.inputs['Emission Color'].default_value=rgb+(1.,)
  bs.inputs['Emission Strength'].default_value=.724
  bs.inputs['Base Color'].default_value=tuple(v*.38 for v in rgb)+(1.,)
 if typ==10:
  bs.inputs['Roughness'].default_value=.27
  bs.inputs['Alpha'].default_value=.68
  mat.diffuse_color=rgb+(.74,)
 if typ in (9,11):
  nodes,links=mat.node_tree.nodes,mat.node_tree.links
  tex=nodes.new('ShaderNodeTexBrick');tex.location=(-395,-23)
  uv=nodes.new('ShaderNodeTexCoord');uv.location=(-1250,0)
  sep=nodes.new('ShaderNodeSeparateXYZ');sep.location=(-1030,0)
  addnode=nodes.new('ShaderNodeMath');addnode.operation='ADD';addnode.location=(-820,0)
  vec=nodes.new('ShaderNodeCombineXYZ');vec.location=(-610,0)
  links.new(uv.outputs['Object'],sep.inputs[0])
  for j in (0,1):links.new(sep.outputs[j],addnode.inputs[j])
  links.new(addnode.outputs[0],vec.inputs[0]);links.new(sep.outputs[2],vec.inputs[1])
  links.new(vec.outputs[0],tex.inputs['Vector'])
  tex.offset=.5 if typ==9 else 0
  for k,i in [('Scale',1.),('Brick Width',.327 if typ==9 else .155),('Row Height',.112 if typ==9 else .155),('Mortar Size',.003 if typ==9 else .0018)]:
   tex.inputs[k].default_value=i
  for k,i in [('Color1',.93 if typ==9 else .988),('Color2',1.072 if typ==9 else 1.01),('Mortar',1.8 if typ==9 else .84)]:
   tex.inputs[k].default_value=tuple(v*i for v in rgb)+(1.,)
  links.new(tex.outputs[0],bs.inputs[0])
 if typ in (35,36,38):
  nodes,links=mat.node_tree.nodes,mat.node_tree.links
  tex=nodes.new('ShaderNodeTexBrick');tex.location=(-1470,-80)
  uv=nodes.new('ShaderNodeTexCoord');uv.location=(-1740,-80)
  links.new(uv.outputs['Object'],tex.inputs['Vector'])
  tex.offset=.5 if typ==36 else 0.
  w,h=(.6,.3) if typ==38 else (.24,.12)
  for socket,value in (('Scale',1.),('Brick Width',w),('Row Height',h),('Mortar Size',.003 if typ==38 else .004)):
   tex.inputs[socket].default_value=value
  for socket,value in (('Color1',.916 if typ==38 else .835),('Color2',1.079 if typ==38 else 1.105),('Mortar',.55 if typ==38 else .39)):
   tex.inputs[socket].default_value=tuple(c*value for c in rgb)+(1.,)
  links.new(tex.outputs[0],bs.inputs[0])
 if typ==14:
  nodes,links=mat.node_tree.nodes,mat.node_tree.links
  # Vary stone and joint brightness in metre-based coordinates in Blender.
  tex=nodes.new('ShaderNodeTexVoronoi');tex.location=(-660,-240)
  tex.feature='DISTANCE_TO_EDGE';tex.voronoi_dimensions='2D';tex.inputs['Scale'].default_value=21.
  uv=nodes.new('ShaderNodeTexCoord');uv.location=(-920,-240);links.new(uv.outputs['Object'],tex.inputs['Vector'])
  ramp=nodes.new('ShaderNodeValToRGB');ramp.location=(-425,-240)
  for i,pos in enumerate((.027,.076)):
   e=ramp.color_ramp.elements[i];e.position=pos;e.color=tuple(v*(.36 if not i else 1.074) for v in rgb)+(1.,)
  links.new(tex.outputs['Distance'],ramp.inputs[0]);links.new(ramp.outputs[0],bs.inputs[0])
 surface_nodes(mat,bs,typ,rgb)
 mats[key]=mat;return mat
# These point sources share positions and colours with the exported light grid.
# Keep the film's daytime sun and camera tracks intact. Photometric values
# are artistic estimates. The night gain/throw are editable custom properties.
lighting=bpy.data.collections.new('06D  夜景 · 灯位')
scene.collection.children.link(lighting)
def luminaire(name,x,y,z,reach,gain,tint=(1.,.815,.578),aim=0):
 data=bpy.data.lights.new(name,'POINT')
 data.color=tint
 data.energy=reach*reach*gain*.52
 data.shadow_soft_size=min(1.,reach*.064)
 data.use_custom_distance=True
 data.cutoff_distance=reach
 ob=bpy.data.objects.new(name,data)
 ob.location=(x,y,z)
 # Fixture meshes supply the reflections. An invisible helper light should
 # not leave a white reflection of its spherical source in the entrance.
 ob.visible_glossy=False
 data.specular_factor=0.
 ob['night_gain']=gain
 ob['vertical_aim']=aim  # 1 = upwards, -1 = downwards, 0 = diffuse
 lighting.objects.link(ob)
 return ob

V=[];F=[];C=[];label='';owner=None
def flush():
 global V,F,C
 if not F:return None
 me=bpy.data.meshes.new(label);me.from_pydata(V,[],F)
 keys={k:i for i,k in enumerate(dict.fromkeys(C))}
 for k in keys:me.materials.append(material(k))
 me.polygons.foreach_set('material_index',np.array([keys[k] for k in C],dtype=np.int32))
 me.update();ob=bpy.data.objects.new(label,me);owner.objects.link(ob)
 V=[];F=[];C=[]
 return ob
def group(title):
 global label,owner
 flush();label=title;owner=coll
def face(pts,mat):
 idx=len(V);V.extend(pts);F.append(tuple(range(idx,len(V))));C.append(mat)
def solid(pts,fs,m):
 idx=len(V);V.extend(pts)
 F.extend(tuple(idx+i for i in f) for f in fs);C.extend([m]*len(fs))
cube_faces=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
def box(x,y,z,dx,dy,dz,mat,rot=0):
 a,b,h=dx*.5,dy*.5,dz*.5;c,s=cos(rot),sin(rot)
 xy=[(x+u*c-v*s,y+u*s+v*c) for u,v in ((-a,-b),(a,-b),(a,b),(-a,b))]
 solid([(p,q,zz) for zz in (z-h,z+h) for p,q in xy],cube_faces,mat)
def rod(a,b,r,mat,n=8):
 u,v=Vector(a),Vector(b);d=(v-u).normalized();t=d.orthogonal().normalized();s=d.cross(t)
 ary=[r*(cos(i*2*pi/n)*t+sin(i*2*pi/n)*s) for i in range(n)]
 solid([tuple(p+k) for p in [u,v] for k in ary], [tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],mat)
def line(x,y,X,Y,w,h,z,k):
 box((x+X)/2,(y+Y)/2,z,hypot(X-x,Y-y),w,h,k,atan2(Y-y,X-x))
def blob(x,y,z,w,d,h,key,n=10,l=6,rough=.12):
 pts=[]
 for j in range(l+1):
  el=pi*(j/l-.5)
  for i in range(n):
   a=2*pi*(i+.31*(j%2))/n;v=(1+rng.uniform(-rough,rough))
   pts.append((x+w*cos(a)*cos(el)*v,y+d*sin(a)*cos(el)*v,z+h*sin(el)*(1+rng.uniform(-rough,rough)*cos(el))))
 for j in range(l):
  for i in range(n):
   p=j*n+i;q=j*n+(i+1)%n
   if j>0:face((pts[p],pts[q],pts[p+n]),key)
   if j<l-1:face((pts[q],pts[q+n],pts[p+n]),key)
def textmesh(body,x,y,z,w,h,key,font='STXINGKA.TTF',depth=.022,angle=0):
 ft=bpy.data.fonts.load('C:/Windows/Fonts/'+font,check_existing=True)
 cu=bpy.data.curves.new('题字','FONT');cu.body=body;cu.font=ft;cu.align_x='CENTER';cu.align_y='CENTER';cu.resolution_u=5;cu.extrude=depth
 ob=add(body,cu);ob.data.materials.append(material(key))
 bpy.context.view_layer.update()
 dg=bpy.context.evaluated_depsgraph_get()
 me=bpy.data.meshes.new_from_object(ob.evaluated_get(dg));bpy.data.objects.remove(ob,do_unlink=True)
 xyz=np.array([v.co[:] for v in me.vertices])
 if len(xyz)==0:raise ValueError(body)
 mid=(xyz.max(axis=0)+xyz.min(axis=0))*.5
 xyz=(xyz-mid)*np.array([w/np.ptp(xyz[:,0]),h/np.ptp(xyz[:,1]),1.0])
 me.vertices.foreach_set('co',np.asarray(xyz,'f').ravel());me.update()
 ob=add('题字 · '+body.replace('\n',''),me);ob.rotation_euler=(pi/2,0,angle);ob.location=(x,y,z)
 return ob
ivory='E8E5DC';edge='F5F3EB';al='B6BEC1';gray='848789';dark='39444B';black='28363E';base='596168'
section('01  商贸路 · 校门')
exec(compile((src/'gate.py').read_text(encoding='utf-8-sig'),'gate','exec'),globals())
section('02  中轴 · 主楼')
def curtain(x,y,z,w,h,n,m,side=-1):
 box(x,y,z,w,.22,h,'glass')
 for i in range(n+1):
  X=x+w*(i/n-.5)
  box(X,y+.155*side,z,.066,.13,h,al)
 for j in range(m+1):
  Z=z+h*(j/m-.5)
  box(x,y+.154*side,Z,w,.145,.08,al)
def pane(x,y,z,w,h,yaw=0,detail=True):
 # Local facade front faces -Y
 def p(u,d,v,s,t,hue,b=.06):
  box(x+u*cos(yaw)+d*sin(yaw),y+u*sin(yaw)-d*cos(yaw),z+v,s,b,t,hue,yaw)
 p(0,.028,0,w+.14,h+.14,black,.13)
 p(0,.102,0,w,h,rng.choice(['glass','glass2','glass','glass3','glass2']))
 p(0,.16,-h/2-.064,w+.32,.106,al,.36)
 if detail:
  for a in ([-.26,.26] if w>2.9 else [0]):p(w*a,.159,0,.054,h,al)
  p(0,.155,.21*h,w,.055,al)
exec(compile((src/'school_facade.py').read_text(encoding='utf-8-sig'),'school_facade','exec'),globals())
group('主楼 ｜ 浅灰石材双翼')
for s in [-1,1]:
 box(22.5*s,87,13.38,26.,26,26.76,ivory)
 box(22.5*s,87,2.23,26.08,26.09,4.46,base)
 box(37.83*s,87,11.15,5.2,25.55,22.3,ivory if s<0 else dark)
 if s<0:Lide_end(s)
 box(37.87*s,87,24.7,5.5,26,5.3,ivory)
 for i in range(8):
  u=s*(11.22+3.155*i)
  for k in range(5):pane(u,73.97,2.69+4.09*k,1.76,2.22)
  for off in [-.61,.61]:pane(u+off,73.97,24.14,.72,2.8,detail=False)
  if i<7:box(u+1.59*s,73.985,14.82,.046,.048,20.58,'CDCCC7')
 for j in [-.66,.66]:pane(s*37.24+j,73.97,24.14,.74,2.8,detail=False)
 for k in range(5):
  curtain(s*37.83,74.08,2.33+k*4.38,5.25,3.56,4,2)
  box(s*37.83,74,4.37+k*4.38,5.24,.41,.81,base)
  for j in range(7):
   if s<0 or (k<=2 and j==5):rng.choice(['glass','glass2','glass','glass3','glass2'])
   else:pane(s*40.44,76.6+j*3.4,2.21+k*4.32,2.58,2.71,s*pi/2)
 for k in range(6):
  for i in range(10):pane(s*(10.95+i*3.04),100.04,2.48+k*4.2,1.8,2.51,pi,False)
 box(25.12*s,87,27.34,31.57,26.37,.38,edge)
 box(25.12*s,87,27.59,31.29,26.18,.14,base)
 box(25.12*s,87,27.69,30.61,25.49,.11,'A8ACAA')
group('主楼 ｜ 三联玻璃幕墙 · 入口')
box(0,88.41,13.7,19.03,23,27.4,base)
for i in [-1,0,1]:
 xx=i*6.4
 curtain(xx,75.,14.46,6.06,23.56,4,12)
 for k in range(6):
  z=4.69+4.04*k
  box(xx,74.83,z,6.14,.24,1.05,'53636C')
  box(xx,74.67,z+.58,6.18,.24,.109,al)
for x in [-9.22,-3.12,3.12,9.22]:
 box(x,75.6,13.6,.74,3.5,27.2,base)
box(0,74.27,26.69,19.6,1.66,1.42,ivory)
# The pair of broad, dark fins between the three glazed bays continues
# above the entry. Smaller sill sections and drain lines break up the glazing.
group('主楼 ｜ 深色竖梃与排水立管')
for sign in (-1,1):
 box(sign*3.48,73.855,16.611,1.218,.248,18.824,'514D50')
 for offset in (-.57,.57):
  box(sign*3.48+offset,73.704,16.611,.04,.058,18.824,'746D6B')
 for u in (10.012,22.22):
  x=sign*u
  rod((x,73.673,4.323),(x,73.673,27.4),.049,'807D75',9)
  for k in range(6):box(x,73.69,4.777+k*4.041,.15,.18,.041,'6B6C68')
exec(compile((src/'lidelou.py').read_text(encoding='utf-8-sig'),'lidelou','exec'),globals())
exec(compile((src/'roof.py').read_text(encoding='utf-8-sig'),'roof','exec'),globals())
section('03  教学区 · 连廊与方塔')
exec(compile((src/'west_link.py').read_text(encoding='utf-8-sig'),'west_link','exec'),globals())
exec(compile((src/'teaching_annex.py').read_text(encoding='utf-8-sig'),'teaching_annex','exec'),globals())
exec(compile((src/'teaching_links.py').read_text(encoding='utf-8-sig'),'teaching_links','exec'),globals())
exec(compile((src/'academic.py').read_text(encoding='utf-8-sig'),'academic','exec'),globals())
for s,dx,y1,y2 in [(-1,-102,54,95),(1,101,15,57),(-1,-94,-20,21)]:
 for yy in [y1,y2]:classroom(dx,yy,s,5,72 if yy>25 or s>0 else 65)

exec(compile((src/'corridor.py').read_text(encoding='utf-8-sig'),'corridor','exec'),globals())
section('04  体育馆 · 球场 · 田径场')
for sub in ['gym','sports']:
 exec(compile((src/(sub+'.py')).read_text(encoding='utf-8-sig'),sub,'exec'),globals())
exec(compile((src/'stands.py').read_text(encoding='utf-8-sig'),'stands','exec'),globals())
section('05  学生宿舍 · 北区楼群')
exec(compile((src/'north.py').read_text(encoding='utf-8-sig'),'north','exec'),globals())
# Keep the pre-existing foreground tree seed independent of the north geometry.
for width,count in [(62,5),(57,4),(66,6),(68,6),(65,6),(67,6),(67,6),(67,6)]:
 for unused in range(count*2*int(width/3.4)):rng.randrange(3)
section('06  卓越广场 · 校园景观')
group('铺装 ｜ 中轴与草坪')
box(0,150,-.36,315,454,.72,'stone')
exec(compile((src/'approach.py').read_text(encoding='utf-8-sig'),'approach','exec'),globals())
exec(compile((src/'plaza.py').read_text(encoding='utf-8-sig'),'plaza','exec'),globals())
# Flat, slightly raked front face. Both inscriptions must sit on stone up to the last stroke.
def motto_stone(s,word):
 group('景石 · '+word)
 X,Y=23.85*s,14.484
 # Profile from the gate side: rounded high shoulder to one side, low taper at the other.
 outline=[(-3.814,.109),(-3.938,.811),(-3.654,1.383),(-3.315,1.687),(-2.41,1.92),
          (-1.042,1.984),(.258,1.912),(1.615,1.717),(2.738,1.408),(3.784,.892),(4.13,.459),(4.08,.109)]
 def stonept(x,z,off):return (X+s*x,Y+.147*(z-.3)+off,z)
 front=[stonept(x,z,0) for x,z in outline]
 face(front[::-s],'granite')
 r=random.Random(912+s)
 prev=front
 for off,w,h in [(.483,1.061,1.079),(1.591,.959,1.137),(2.876,.802,.971),(3.445,.523,.658)]:
  ring=[stonept((x+.264)*w-.264+r.uniform(-.153,.153),z*h+r.uniform(-.085,.085),off+r.uniform(-.213,.214)) for x,z in outline]
  for j in range(len(prev)):
   i=(j+1)%len(prev)
   face([prev[j],prev[i],ring[i]][::s],'granite')
   face([prev[j],ring[i],ring[j]][::s],'granite')
  prev=ring
 face(prev[::s],'granite')
 z=1.005
 ob=textmesh(word,X-.23*s,Y+.147*(z-.3)-.021,z,5.038,.742,'93271D','STXINGKA.TTF',depth=.012)
 ob.rotation_euler.x=pi/2-math.atan(.147)
for s,word in [(-1,'拒绝平庸'),(1,'追求卓越')]:motto_stone(s,word)
group('升旗台 ｜ 白色栏杆与旗杆')
fy=49.
for i in range(4):
 box(0,fy,.14+.18*i,8.22-i*.42,5.72-i*.42,.18,'E8E9E3')
# 旗台两边是白石望柱和嵌板，朝向校门的踏步中央留出通道。
def stone_rail(A,B,n):
 for i in range(n+1):
  u=i/n;x=A[0]+u*(B[0]-A[0]);y=A[1]+u*(B[1]-A[1])
  box(x,y,1.252,.208,.208,.959,'F2F1ED')
  box(x,y,.868,.272,.272,.186,'D0D2CD')
  box(x,y,1.711,.265,.265,.097,'F2F0E7')
  for z,r,h in [(1.786,.091,.097),(1.846,.118,.07),(1.899,.083,.052),(1.946,.042,.05)]:
   rod((x,y,z-h*.5),(x,y,z+h*.5),r,'F5F3EE',10)
  if i==n:continue
  X=x+(B[0]-A[0])/n;Y=y+(B[1]-A[1])/n
  for z,w,h,k in [(1.228,.084,.382,'DBDDD9'),(.97,.121,.083,'E6E6E1'),(1.498,.158,.117,'F7F6EF')]:
   line(x,y,X,Y,w,h,z,k)
  for i0 in (1,2,3):
   t=.237+.134*i0
   box(x+t*(X-x),y+t*(Y-y),1.227,.114,.114,.157 if i0!=2 else .255,'F4F2ED')
for s in [-1,1]:
 stone_rail((s*3.36,fy-2),(s*3.36,fy+2),4)
 stone_rail((s*3.36,fy-2),(s*2.37,fy-2),1)
rod((0,fy,.74),(0,fy,19.33),.131,'D2D4D3',14)
blob(0,fy,19.36,.18,.18,.18,'EDCE79')
group('国旗 ｜ 风动')
# 3:2 field. Flag local coordinates refer to the upper hoist.
def flagpoint(u,v):return (.14+u*.19,fy,19.16-v*.19)
for i in range(45):
 for j in range(15):
  u=i*2/3;v=j*4/3
  face([flagpoint(U,T) for U,T in [(u,v),(u,v+4/3),(u+2/3,v+4/3),(u+2/3,v)]],'flag')
for u,v,r in [(5,5,3),(10,2,1),(12,4,1),(12,7,1),(10,9,1)]:
 a0=-pi/2 if r==3 else atan2(5-v,5-u)
 def starpos(u,v,k):
  x,y,z=flagpoint(u,v);return x,y+k*.038,z
 for j in range(10):
  for k in (-1,1):
   pts=[starpos(u,v,k)]
   for i in (j,j+1):
    a=a0+i*pi/5;rad=r*(.382 if i%2 else 1);pts.append(starpos(u+cos(a)*rad,v+sin(a)*rad,k))
   face(pts,'star')
flag=flush()
flag.shape_key_add(name='直展')
for i in range(12):
 key=flag.shape_key_add(name='风向 %02d'%i)
 for v in key.data:
  x,y,z=v.co;phase=2*pi*i/12;u=x-.14
  v.co.y+=(.24*sin(2.21*u-phase+.42*z)+.08*sin(4*u-2*phase+z))*(.17+u*.21)
  v.co.z+=(-.075+.039*sin(1.48*u-phase+.32*z))*u
 for dt,val in [(-1,0),(0,1),(1,0)]:
  key.value=val;key.keyframe_insert('value',frame=1+(i+dt)*3)
 if i==0:
  for dt,val in [(-1,0),(0,1),(1,0)]:
   key.value=val;key.keyframe_insert('value',frame=37+dt*3)
for fc in flag.data.shape_keys.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
 i=int(fc.data_path.split('风向 ')[-1][:2]) if '风向 ' in fc.data_path else 1
 if i==0:
  for kp in list(fc.keyframe_points):
   if kp.co.x<1 or kp.co.x>37:fc.keyframe_points.remove(kp,fast=True);break
  if fc.keyframe_points[-1].co.x>37:fc.keyframe_points.remove(fc.keyframe_points[-1])
 else:
  fc.keyframe_points.insert(1,0,options={'REPLACE'} if i==1 else {'FAST'})
  fc.keyframe_points.insert(37,0,options={'REPLACE'} if i==11 else {'FAST'})
 fc.update();fc.modifiers.new('CYCLES')

group('校道 · 路缘及门柱')
for s in [-1,1]:
 for k in range(4):
  radius=11.0+k*1.087
  # Inner running lanes turn into the north-south avenue without crossing either lawn.
  xx=37.2+radius
  if s>0:box(s*xx,62.16,.022,.072,91.68,.014,'F7F4EA')
  last=None
  for j in range(31):
   a=j*pi/60
   pt=(s*(37.2+radius*cos(a)),16.32-radius*sin(a))
   if last:line(*last,*pt,.072,.014,.022,'F7F4EA')
   last=pt
  line(17.7*s,last[1],*last,.072,.014,.022,'F7F4EA')
for side,lo,hi in [(-1,116,273),(1,0,380)]:
 box(153*side,(lo+hi)/2,1.33,.6,hi-lo,2.66,'bond')
 box(153*side,(lo+hi)/2,2.72,.88,hi-lo,.19,ivory)
exec(compile((src/'garden_edges.py').read_text(encoding='utf-8-sig'),'garden_edges','exec'),globals())
exec(compile((src/'beds.py').read_text(encoding='utf-8-sig'),'beds','exec'),globals())
flush()
exec(compile((src/'table_tennis.py').read_text(encoding='utf-8-sig'),'table_tennis','exec'),globals())
# Preserve the existing tree geometry and material random sequence across revisions.
for _ in range(32):rng.randrange(7)
section('06C  滨河及校外远景')
group('校道 · 远景与滨河绿带')
box(0,-50,-.24,2700,960,.38,'grass')
box(0,750,-1.31,3500,660,1.5,'river')
box(0,1900,-.4,4300,1650,.5,'85A162')
box(183,140,.038,20,513,.054,'tarmac')
for s in (-1,1):
 box(183+s*11.44,186,.009,2.88,393,.153,'side_pavers')
 box(183+s*10.04,186,.058,.214,393,.183,'B4B3A9')
 box(183+s*9.34,186,.073,.112,393,.016,'E7E2D7')
 box(183+s*15.512,186,.013,5.22,393,.087,'grass')
for j in range(-14,46):
 for s in (-1,1):box(183+s*5,j*8,.078,.18,4,.019,ivory)
river_edge()
# Indicative city massing, deliberately simplified in the distance.
group('城市剪影 ｜ 校外概貌')
for j in range(167):
 x=rng.uniform(235,680);y=rng.uniform(-259,346)
 if j%2:x=rng.uniform(-600,284);y=rng.uniform(-445,-122)
 if j%8==0:x=rng.uniform(-651,216);y=rng.uniform(-462,-226)
 if y>border_n(x)-24:y=border_n(x)-24
 w=rng.uniform(21,53);d=17;h=rng.choice([17,20,23,28,45,53,63,75])
 col=rng.choice(['D7D5CB','D5C9BE','D9D6C7','B8C2BF','C8C6B9'])
 box(x,y,h/2,w,d,h,col);box(x,y,h+.57,w*.41,9,2.1,col)
 for i in range(1,int(h/3.25)):
  box(x,y,i*3.25,w+.18,d+.24,1.17,'92A4AA')
 for s in [-1,1]:
  for i in range(5):box(x+w*(i-2)/4,y+d*s/2,h/2,1.16,.55,h,col)
  box(x+s*w/2,y,h/2,.52,6,h,col)
group('黄河对岸 ｜ 浅色山脊')
for idx,clr in enumerate(('BBCECF','A2BFC0')):
 def ridge(j):
  x=-2362+j*24
  z=(42 if idx==0 else 20)+9*cos(j*.17)+11*sin(j*.38+idx*2)+2.5*sin(j*1.28)+4*cos(j*.66)
  theta=(j/200.-.5)*2*pi
  radius=1525-252*idx
  return (radius*sin(theta),174+radius*cos(theta),z+14.*cos(3.47*theta+idx))
 for k in range(201):
  A,B=ridge(k),ridge(k+1)
  face([(A[0],A[1],-3),(B[0],B[1],-3),B,A],clr)
# Reusable botanical meshes, shared between many plantings.
section('07  乔木 · 绿篱 · 林带')
templates={}
exec(compile((src/'botany.py').read_text(encoding='utf-8-sig'),'botany','exec'),globals())
for s in [-1,1]:
 for y in range(6,363 if s>0 else 269,6):
  size=rng.uniform(.78,1.35);kind=rng.randrange(2)
  if s>0 and 117<y<186:
   # Keep both the shed and its roof clear without moving the rest of the tree line.
   rng.random();rng.random()
   continue
  # The east row continues outside the wall alongside the shifted oval.
  tree(155.674 if s>0 and y>=186 else 150*s,y,size,kind)
for j in range(1370):
 x=rng.uniform(-505,520);y=rng.uniform(-155,393)
 if abs(x)<158 and -56<y<374:continue
 if y>=border_n(x)-1:continue
 if 166<x<196 or kerb(x)-31<y<kerb(x)+6 or (abs(x)<159 and y>-112):continue
 tree(x,y,rng.uniform(.83,2.03),5)
flush()
exec(compile((src/'plantings.py').read_text(encoding='utf-8-sig'),'plantings','exec'),globals())

plant_approach()
verge_meshes=verge_species()
plant_north()
plant_beds()
plant_district()
courtyard_plants()
plant_sports()
square_plants()
plant_edges()
plant_verges()
section('08  镜头 · 日光')
exec((src/'shots.py').read_text(encoding='utf-8-sig'),globals())
sun=add('清晨 · 主光',bpy.data.lights.new('阳光','SUN'));sun.data.energy=3.81
sun.data.angle=.042;sun.data.color=(1.0,.91,.78)
sun.rotation_euler=Vector((-.51,.59,-.73)).to_track_quat('-Z','Y').to_euler()
sun.location=(95,-95,151)
world=bpy.data.worlds.new('晴空');scene.world=world;world.use_nodes=True
nt=world.node_tree;bg=nt.nodes.get('Background')
sky=nt.nodes.new('ShaderNodeTexSky');sky.sky_type='HOSEK_WILKIE';sky.sun_direction=Vector((.51,-.59,.73)).normalized()
sky.turbidity=2.26;sky.ground_albedo=.49;sky.location=(-310,0)
nt.links.new(sky.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=2.256
# Camera-only azure gradient, preserving physical illumination from the sky texture.
texco=nt.nodes.new('ShaderNodeTexCoord');sep=nt.nodes.new('ShaderNodeSeparateXYZ');ramp=nt.nodes.new('ShaderNodeValToRGB')
texco.location=(-820,-360);sep.location=(-620,-360);ramp.location=(-430,-360)
ramp.color_ramp.elements[0].color=(.795,1.238,1.785,1)
ramp.color_ramp.elements[1].color=(.043,.315,.982,1);ramp.color_ramp.elements[1].position=.386
mid=ramp.color_ramp.elements.new(.168);mid.color=(.184,.622,1.457,1)
nt.links.new(texco.outputs['Normal'],sep.inputs[0]);inver=nt.nodes.new('ShaderNodeMath');inver.operation='MULTIPLY';inver.inputs[1].default_value=-1.;inver.location=(-482,-580);nt.links.new(sep.outputs['Z'],inver.inputs[0]);nt.links.new(inver.outputs[0],ramp.inputs[0])
camg=nt.nodes.new('ShaderNodeBackground');camg.location=(-85,-380);camg.inputs[1].default_value=1.14
# Thin high clouds affect only the camera background.
mapping=nt.nodes.new('ShaderNodeVectorMath');mapping.operation='MULTIPLY';mapping.location=(-681,-740)
mapping.inputs[1].default_value=(.92,1.,3.716)
nt.links.new(texco.outputs['Normal'],mapping.inputs[0])
cloud=nt.nodes.new('ShaderNodeTexNoise');cloud.location=(-482,-770)
cloud.inputs['Scale'].default_value=4.396
cloud.inputs['Detail'].default_value=6.2
cloud.inputs['Roughness'].default_value=.569
nt.links.new(mapping.outputs[0],cloud.inputs['Vector'])
mask=nt.nodes.new('ShaderNodeValToRGB');mask.location=(-285,-690)
mask.color_ramp.elements[0].position=.534
mask.color_ramp.elements[1].position=.706
mask.color_ramp.elements[1].color=(.753,.753,.753,1)
nt.links.new(cloud.outputs[0],mask.inputs[0])
skyblend=nt.nodes.new('ShaderNodeMixRGB');skyblend.location=(14,-604)
nt.links.new(mask.outputs[0],skyblend.inputs[0])
nt.links.new(ramp.outputs[0],skyblend.inputs[1])
skyblend.inputs[2].default_value=(1.858,2.102,2.36,1.)
nt.links.new(skyblend.outputs[0],camg.inputs[0])
ray=nt.nodes.new('ShaderNodeLightPath');ray.location=(-133,344)
mix=nt.nodes.new('ShaderNodeMixShader');mix.location=(307,0)
nt.links.new(ray.outputs[0],mix.inputs[0]);nt.links.new(bg.outputs[0],mix.inputs[1]);nt.links.new(camg.outputs[0],mix.inputs[2])
nt.nodes.get('World Output').location=(540,0);nt.links.new(mix.outputs[0],nt.nodes.get('World Output').inputs[0])
for i,(title,*other) in enumerate(shots):
 name='%02d · '%(i+1)+title
 camera=add(name,bpy.data.cameras.new(name))
 camera.data.clip_end=4000;camera.data.clip_start=.15
 marker=scene.timeline_markers.new(name,frame=1+i*120)
 marker.camera=camera
 if i==0:scene.camera=camera
 for j in range(120):
  frame=i*120+1+j
  eye,target,lens=pose(frame)
  camera.location=eye;camera.data.lens=lens
  camera.rotation_euler=(Vector(target)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
  camera.keyframe_insert(data_path='location',frame=frame)
  camera.keyframe_insert(data_path='rotation_euler',frame=frame)
# The second scene reuses the exact same meshes, materials, wind animation and sun.
scene.frame_set(1)
scene['项目']='三门峡市外国语高级中学 ｜ 商贸路校区 · 外观艺术重建'
scene['说明']='主片 40 秒，校门在第 121 帧，学生宿舍区在第 721 帧。右上方切换至场景 02 可浏览各个细节机位。'
scene['建模范围']='根据校友反馈与公开影像估算，楼层、尺寸、门窗、植被与室外家具未实测。'
tour=bpy.data.scenes.new('02  校门与学生宿舍西院 · 校园漫游')
tour.world=world
tour.render.engine='CYCLES'
tour.cycles.samples=16
tour.cycles.use_denoising=True
tour.render.resolution_x,tour.render.resolution_y=1920,1080
tour.render.resolution_percentage=100
tour.render.fps=24
tour.render.filepath='//渲染/漫游_'
tour.unit_settings.system='METRIC'
tour.frame_start=1
tour.frame_end=tour_total
tour.view_settings.view_transform='AgX'
tour.view_settings.look='AgX - Medium High Contrast'
tour.view_settings.exposure=.045
tour['项目']=scene['项目']
tour['说明']='时间线上有 15 个以景点命名的镜头标记。前 15 秒看校门，20 至 50 秒看生活区和田径场西侧。'
tour['建模范围']=scene['建模范围']
for building in scene.collection.children:
 if not building.name.startswith('08 '):tour.collection.children.link(building)
tour.collection.objects.link(sun)
coll=bpy.data.collections.new('09  校园漫游 · 分镜')
tour.collection.children.link(coll)
start=1
for i,(title,length,take) in enumerate(tour_chapters()):
 name='漫游 %02d · '%(i+1)+title
 cam=add(name,bpy.data.cameras.new(name))
 cam.data.clip_end=4000
 cam.data.clip_start=.13
 marker=tour.timeline_markers.new('%02d '%(i+1)+title,frame=start)
 marker.camera=cam
 if i==0:tour.camera=cam
 for idx in range(1,length+1):
  eye,target,lens=take(idx)
  cam.location=eye;cam.data.lens=lens
  cam.rotation_euler=(Vector(target)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
  frame=start+idx-1
  cam.keyframe_insert(data_path='location',frame=frame)
  cam.keyframe_insert(data_path='rotation_euler',frame=frame)
  cam.data.keyframe_insert(data_path='lens',frame=frame)
 start+=length
tour.frame_set(1)
scene.frame_set(1)
# A free, editable overview on launch. Frame markers continue to select the main movie cameras.
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.clip_start=.107;sp.clip_end=4800;sp.overlay.show_overlays=False
  sp.shading.color_type='MATERIAL';sp.shading.light='STUDIO';sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD'
  sp.shading.curvature_ridge_factor=1.24
  sp.shading.cavity_ridge_factor=1.45
  sp.shading.cavity_valley_factor=1.56
  sp.shading.show_shadows=True
  sp.shading.shadow_intensity=.291
  eye,aim,lens=detail_pose(0,71)
  sp.lens=2.*lens
  sp.region_3d.view_perspective='PERSP'
  sp.region_3d.view_location=Vector(aim)
  sp.region_3d.view_rotation=(Vector(aim)-Vector(eye)).to_track_quat('-Z','Y')
  sp.region_3d.view_distance=(Vector(aim)-Vector(eye)).length*1.09
  sp.region_3d.view_camera_zoom=10
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type!='DOPESHEET_EDITOR' or area.ui_type!='TIMELINE':continue
  if hasattr(area.spaces.active,'show_markers'):area.spaces.active.show_markers=True
for cu in list(bpy.data.curves):
 if not cu.users:bpy.data.curves.remove(cu)
for ft in list(bpy.data.fonts):
 if ft.filepath and ft.filepath!='<builtin>':bpy.data.fonts.remove(ft,do_unlink=True)
bpy.context.view_layer.update()
# Both scenes share the same tree and shrub meshes. Compact them once before
# writing either the standalone Blender project or its film geometry cache.
_foliage={}
exec(compile((src/'greenery.py').read_text(encoding='utf-8-sig'),'greenery.py','exec'),_foliage)
_foliage['compact_foliage'](scene,src/'greenery.npz')
del _foliage
print('Scene:',len(scene.objects),'objects,',sum(len(m.polygons) for m in bpy.data.meshes),'unique faces')
if 'no_save' not in sys.argv:
 bpy.ops.wm.save_as_mainfile(filepath=str(root/'outputs'/'三门峡市外国语高级中学.blend'),compress=True)
# Raster cache of the exact source meshes, instance transforms and face materials for the film.
if 'no_cache' not in sys.argv:
 bank={};meshes={}
 for ob in scene.objects:
  if ob.type!='MESH':continue
  me=ob.data;meshes.setdefault(me,[]).append(np.asarray(ob.matrix_world)[:3,:])
 for k,(me,trans) in enumerate(meshes.items()):
  v=np.empty(3*len(me.vertices),'f');me.vertices.foreach_get('co',v);v=v.reshape(-1,3)
  me.calc_loop_triangles();tris=me.loop_triangles
  vtx=np.empty(len(tris)*3,'i');idx=np.empty(len(tris),'i')
  tris.foreach_get('vertices',vtx);tris.foreach_get('material_index',idx)
  ar=v[vtx].reshape(-1,3,3)
  norm=np.cross(ar[:,1]-ar[:,0],ar[:,2]-ar[:,0])
  norm/=np.maximum(1e-9,np.linalg.norm(norm,axis=-1)[:,None])
  pal=np.asarray([srgb(m.name)+[colorcode(m.name)[1]] for m in me.materials],dtype='f')
  mat=pal[idx];bank['v%d'%k]=np.hstack([ar.reshape(-1,3),np.repeat(np.hstack([norm,mat]),3,axis=0)]).astype('f')
  bank['m%d'%k]=np.asarray(trans,'f')
 (root/'work'/'north').mkdir(parents=True,exist_ok=True)
 np.savez(root/'work'/'north'/'stage.npz',**bank)
 print('Cached',len(meshes),'meshes',flush=True)

