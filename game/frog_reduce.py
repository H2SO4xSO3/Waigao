"""Run inside Blender. Preserve colour and skin groups as vertex attributes when simplifying."""
import bpy, numpy as np
from pathlib import Path
wd=Path(__file__).resolve().parents[1]/'work'/'play'
src=np.load(wd/'frog-source.npz')
p,f,c,w=(src[n] for n in ('p','f','c','w'))
bpy.ops.wm.read_factory_settings(use_empty=True)
me=bpy.data.meshes.new('Skin')
me.vertices.add(len(p))
me.vertices.foreach_set('co',p.ravel())
me.loops.add(3*len(f))
me.loops.foreach_set('vertex_index',f.ravel())
me.polygons.add(len(f))
me.polygons.foreach_set('loop_start',np.arange(0,3*len(f),3,dtype='i'))
me.update(calc_edges=True)
assert not me.validate(clean_customdata=False)
ob=bpy.data.objects.new('Frog',me)
bpy.context.scene.collection.objects.link(ob)
bpy.context.view_layer.objects.active=ob
ob.select_set(True)
cols=np.hstack((c,w)).T
for j,a in enumerate(cols):
    me.attributes.new('a%02d'%j,'FLOAT','POINT').data.foreach_set('value',a.copy())
mod=ob.modifiers.new('Progressive simplification','DECIMATE')
mod.decimate_type='COLLAPSE'
mod.use_collapse_triangulate=True
mod.use_symmetry=True
mod.symmetry_axis='X'
def reduce(tag,n):
    mod.ratio=n/len(f)
    dg=bpy.context.evaluated_depsgraph_get()
    dg.update()
    geo=ob.evaluated_get(dg).data
    pos=np.empty((len(geo.vertices),3),'f')
    geo.vertices.foreach_get('co',pos.ravel())
    t=np.empty((len(geo.loop_triangles),3),'i')
    geo.loop_triangles.foreach_get('vertices',t.ravel())
    a=np.empty((len(cols),len(pos)),'f')
    for j,v in enumerate(a):geo.attributes['a%02d'%j].data.foreach_get('value',v)
    print('reduced',tag,len(t),'v',len(pos),'min weight sum',a[3:].sum(axis=0).min(),flush=True)
    np.savez(wd/('frog-'+tag+'.npz'),p=pos,f=t,c=a[:3].T,w=a[3:].T)
reduce('surface',40200)
reduce('proxy',3860)

