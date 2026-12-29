"""Validate the actual two sets of camera keys and near clipping against the saved geometry."""
import bpy, math, numpy as np, sys, os
from pathlib import Path
from mathutils import Vector, Euler
from mathutils.bvhtree import BVHTree
from collections import defaultdict
root=Path(__file__).resolve().parent.parent
exec((root/'src'/'shots.py').read_text(encoding='utf-8-sig'),globals())
main=bpy.data.scenes['01  校园宣传片']
tour=bpy.data.scenes['02  校门与学生宿舍西院 · 校园漫游']
bpy.context.window.scene=main
main.frame_set(1)
dg=bpy.context.evaluated_depsgraph_get()
objs=[o for o in main.objects if o.type=='MESH']
assert set(objs)==set(o for o in tour.objects if o.type=='MESH')
bounds=np.asarray([[(o.matrix_world@Vector(c))[:] for c in o.bound_box] for o in objs])
lo=bounds.min(axis=1)
hi=bounds.max(axis=1)
M=[o.matrix_world.inverted() for o in objs]
nearest={}
def query(i):
 me=objs[i].data
 if me not in nearest:nearest[me]=BVHTree.FromObject(objs[i],dg)
 return nearest[me]
def keys(x,key):
 action=x.animation_data.action
 curves=action.layers[0].strips[0].channelbag(x.animation_data.action_slot).fcurves
 seq=sorted([f for f in curves if f.data_path==key],key=lambda f:f.array_index)
 return np.array([[v.co[1] for v in f.keyframe_points] for f in seq]).T
collisions=defaultdict(list)
warnings=defaultdict(list)
nframes=0
mindist=100.
for scene,getpose in [(main,pose),(tour,tour_pose)]:
 markers=sorted(scene.timeline_markers,key=lambda x:x.frame)
 for j,m in enumerate(markers):
  a,b=m.frame,(markers[j+1].frame if j<len(markers)-1 else scene.frame_end+1)
  cam=m.camera
  scene.frame_set(a)
  assert scene.camera==cam,(scene.name,m.name,scene.camera.name,cam.name)
  xyz=keys(cam,'location')
  angles=keys(cam,'rotation_euler')
  lens=keys(cam.data,'lens')[:,0] if cam.data.animation_data else np.full(b-a,cam.data.lens)
  assert len(xyz)==len(angles)==len(lens)==b-a
  dist=100.
  last=None
  for k in range(a,b):
   p,t,L=getpose(k)
   q=xyz[k-a]
   X=Vector(q)
   rot=Euler(angles[k-a]).to_matrix()
   f=rot@Vector((0,0,-1))
   wanted=(Vector(t)-Vector(p)).normalized()
   assert (f-wanted).length<.00002 and (X-Vector(p)).length<.0001 and abs(lens[k-a]-L)<.0001,(cam.name,k,p,X,f,wanted,L)
   near=max(.49,min(19.,(Vector(t)-X).length*.061))
   rad=near*math.sqrt(1.+(18./L)**2*(1+(9/16)**2))
   radius=max(2.25,rad+.38)
   idx=np.flatnonzero(np.all((q>=lo-radius)&(q<=hi+radius),axis=1))
   for i in idx:
    o=objs[i]
    uv=M[i]@X
    mesh=query(i)
    point,normal,ind,d=mesh.find_nearest(uv,(radius/min(o.scale))+.01)
    if point is None:continue
    delta=(o.matrix_world@point-X)
    dist=min(dist,delta.length)
    if delta.length<.23:collisions[(cam.name,o.name)].append(k)
    if last is not None:
     dir0=(M[i]@last)-uv
     if dir0.length>1.e-6 and mesh.ray_cast(uv,dir0,dir0.length)[0] is not None:
      collisions[(cam.name,o.name)].append(k)
    if delta.length<rad:
     # Check the near plane including the corners and center, with overscan.
     for l,m0 in ((0,0),(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)):
      ray=M[i].to_3x3()@(rot@Vector((18*l/L*near,10.125*m0/L*near,-near)))
      if mesh.ray_cast(uv,ray,ray.length)[0] is not None:
       warnings[cam.name,o.name].append(k)
       break
   last=X
   nframes+=1
  print(cam.name,a,b-1,'clearance lower bound',round(min(dist,2.25),3),flush=True)
  mindist=min(mindist,dist)
for kind,issues in [('collision',collisions),('near_clip',warnings)]:
 for (cam,obj),frames in issues.items():print(kind,cam,obj,min(frames),max(frames),len(set(frames)))
print('frames',nframes,'min camera distance bound',round(min(2.25,mindist),3),'collision',len(collisions),'clip',len(warnings))
assert nframes==960+1944 and not collisions and not warnings
print('CAMERA AND TRAJECTORY VERIFIED')
