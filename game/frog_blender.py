"""Build the editable actor from the exact bundled mesh and the game pose capture.
Run from project root after the game --test --rig. No images or linked files needed.
"""
import bpy, math,sys
from mathutils import Vector, Matrix, Quaternion
from pathlib import Path
import struct,numpy as np
root=Path(__file__).resolve().parents[1]
schema=np.dtype([('pos','<f4',3),('normal','i1',4),('color','u1',4),('bones','u1',4),('w','u1',4)])
with (root/'game/naiwa.mesh').open('rb') as f:
    tag,J=struct.unpack('<4sI',f.read(8))
    assert tag==b'NWF1' and J==18
    P=np.fromfile(f,dtype='<f4',count=3*J).reshape((-1,3))
    n,ni=struct.unpack('<II',f.read(8))
    v=np.fromfile(f,dtype=schema,count=n)
    tris=np.fromfile(f,dtype='<u4',count=ni).reshape((-1,3))
    assert (v['w'].sum(axis=1)==255).all() and v['bones'].max()<J
pose=np.fromfile(root/'work/play/naiwa_pose.bin',dtype='<f4').reshape(240,J,4,4)
assert np.isfinite(pose).all()
names=['躯干','肩颈','头','眼.L','眼.R','上臂.L','上臂.R','前臂.L','前臂.R','手.L','手.R','大腿.L','大腿.R','小腿.L','小腿.R','脚.L','脚.R','嘴角']

out=root/'outputs/外高'
out.mkdir(exist_ok=True,parents=True)
dest=out/'奶蛙.blend'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.name='奶蛙 · 动作预览'
sc.unit_settings.system='METRIC'
sc.render.engine='CYCLES'
sc.cycles.samples=16
sc.cycles.use_denoising=True
sc.cycles.max_bounces=4
sc.render.resolution_x=900
sc.render.resolution_y=960
sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.render.fps=30
sc.frame_start=1
sc.frame_end=240
sc.view_settings.view_transform='Khronos PBR Neutral'
actor=bpy.data.collections.new('奶蛙')
studio=bpy.data.collections.new('摄影棚')
for c in (actor,studio):sc.collection.children.link(c)
def node(name,data,coll=actor):
    ob=bpy.data.objects.new(name,data)
    coll.objects.link(ob)
    return ob
mesh=bpy.data.meshes.new('奶蛙 · 游戏网格')
mesh.from_pydata(v['pos'].tolist(),[],tris.tolist())
mesh.update()
assert not mesh.validate()
mesh.polygons.foreach_set('use_smooth',np.ones(len(tris),bool))
normals=v['normal'][:,:3].astype('f')
normals/=np.linalg.norm(normals,axis=1,keepdims=True)
mesh.normals_split_custom_set_from_vertices(normals.tolist())
rgb=v['color'][:,:3].astype('f')/255.
rgba=np.ones((n,4),'f')
rgba[:,:3]=np.where(rgb<.04045,rgb/12.92,((rgb+.055)/1.055)**2.4)
col=mesh.color_attributes.new(name='原色',type='FLOAT_COLOR',domain='POINT')
col.data.foreach_set('color',rgba.ravel())
mesh.color_attributes.active_color_index=0
def mat(name,rough,rgb,paint=False):
    m=bpy.data.materials.new(name)
    if not m.node_tree:m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF')
    m.diffuse_color=(*rgb,1.)
    p.inputs['Base Color'].default_value=m.diffuse_color
    p.inputs['Roughness'].default_value=rough
    p.inputs['Specular IOR Level'].default_value=.14 if rough>.35 else .23
    if paint:
        layer=m.node_tree.nodes.new('ShaderNodeVertexColor')
        layer.layer_name=col.name
        layer.location=(-460,240)
        layer.location=(-760,330)
        occ=m.node_tree.nodes.new('ShaderNodeAmbientOcclusion')
        occ.location=(-445,250)
        occ.samples=8
        occ.inputs['Distance'].default_value=.074
        m.node_tree.links.new(layer.outputs['Color'],occ.inputs['Color'])
        m.node_tree.links.new(occ.outputs['Color'],p.inputs['Base Color'])
    return m
for spec in [('金黄与奶油色',.59,(1.,.58,.065)),('绿眼与黑瞳',.285,(.35,.55,.17)),('嘴线',.65,(.022,.005,.002))]:
    mesh.materials.append(mat(*spec,paint=True))
mesh.polygons.foreach_set('material_index',(v['color'][tris[:,0],3].astype('i')-15))
body=node('奶蛙 · 蒙皮',mesh)
body['来源']='外高 v0.4 的游戏网格。全身、四肢和手脚一体，另含两眼和可微笑的嘴线。'
arm=bpy.data.armatures.new('奶蛙 · 18 关节')
rig=node('奶蛙 · 骨架',arm)
rig.show_in_front=True
arm.display_type='STICK'
arm.show_names=False
bpy.context.view_layer.objects.active=rig
rig.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
parent=[None,0,1,2,2,1,1,5,6,7,8,0,0,11,12,13,14,2]
child={0:1,1:2,5:7,6:8,7:9,8:10,11:13,12:14,13:15,14:16}
for j,name in enumerate(names):
    b=arm.edit_bones.new(name)
    b.head=Vector(P[j])
    side=-1 if j%2 else 1
    if j in child:b.tail=Vector(P[child[j]])
    elif j==2:b.tail=b.head+Vector((0,0,.28))
    elif j in (9,10):b.tail=b.head+Vector((-side*.154,.091,-.045))
    elif j in (15,16):b.tail=b.head+Vector((.099*side,.241,-.09))
    else:b.tail=b.head+Vector((0,.064,0))
    b.roll=0
    if j in (3,4,17):b.align_roll(Vector((0,0,1)))
    if parent[j] is not None:b.parent=arm.edit_bones[names[parent[j]]]
    b.inherit_scale='NONE'
bpy.ops.object.mode_set(mode='OBJECT')
for j,name in enumerate(names):
    group=body.vertex_groups.new(name=name)
    weight=(v['w']*(v['bones']==j)).sum(axis=1)
    for w in np.unique(weight[weight>0]):
        group.add(np.where(weight==w)[0].tolist(),float(w)/255,'REPLACE')
body.parent=rig
mod=body.modifiers.new('线性蒙皮','ARMATURE')
mod.object=rig
mod.use_deform_preserve_volume=False
bones=[rig.pose.bones[name] for name in names]
rests=[p.bone.matrix_local.copy() for p in bones]
prev=[None]*J
for t,mats in enumerate(pose):
    world=[Matrix(m.tolist())@rest for rest,m in zip(rests,mats)]
    for j,pb in enumerate(bones):
        k=parent[j]
        kw={} if k is None else dict(parent_matrix=world[k],parent_matrix_local=rests[k])
        basis=pb.bone.convert_local_to_pose(world[j],rests[j],invert=True,**kw)
        loc,rot,scale=basis.decompose()
        if prev[j] is not None and prev[j].dot(rot)<0:rot.negate()
        prev[j]=rot.copy()
        pb.rotation_mode='QUATERNION'
        pb.location=loc
        pb.rotation_quaternion=rot
        pb.scale=scale
        for channel in ('location','rotation_quaternion','scale'):
            pb.keyframe_insert(data_path=channel,frame=t+1,group=pb.name)
rig.animation_data.action.name='奶蛙 · 站立、行走、跑跳、摆姿势'
for label,fr in [('站立',1),('起步',37),('跑步',77),('跳跃',97),('落地',117),('停下',141),('屈膝亮掌',166),('收势',220)]:
    sc.timeline_markers.new(label,frame=fr)
# Uncluttered solid viewport and a separately lit, renderable studio.
floor=bpy.data.meshes.new('无缝背景')
floor.from_pydata([(-100,-100,0),(100,-100,0),(100,100,0),(-100,100,0)],[],[(0,1,2,3)])
matte=mat('暖白背景',.95,(.934,.922,.893))
# Lift the distant floor without a bright light under the chin.
tree=matte.node_tree
geom=tree.nodes.new("ShaderNodeNewGeometry")
distance=tree.nodes.new("ShaderNodeVectorMath")
distance.operation='LENGTH'
fade=tree.nodes.new('ShaderNodeMapRange')
fade.interpolation_type='SMOOTHERSTEP'
fade.inputs[1].default_value=.7
fade.inputs[2].default_value=3.35
fade.inputs[3].default_value=.128
fade.inputs[4].default_value=1.16
shader=tree.nodes.get('Principled BSDF')
shader.inputs['Emission Color'].default_value=(1.,1.,1.,1.)
geom.location=(-840,-200);distance.location=(-660,-200);fade.location=(-430,-200)
tree.links.new(geom.outputs['Position'],distance.inputs[0])
tree.links.new(distance.outputs['Value'],fade.inputs[0])
ray=tree.nodes.new('ShaderNodeLightPath')
ray.location=(-840,-570)
visible=tree.nodes.new('ShaderNodeMath')
visible.operation='MULTIPLY';visible.location=(-170,-520)
tree.links.new(ray.outputs['Is Camera Ray'],visible.inputs[0])
tree.links.new(fade.outputs[0],visible.inputs[1])
tree.links.new(visible.outputs[0],shader.inputs['Emission Strength'])
bounce=tree.nodes.new('ShaderNodeMixRGB')
bounce.location=(-410,360)
bounce.inputs[1].default_value=(.21,.199,.185,1)
bounce.inputs[2].default_value=(.96,.947,.917,1)
tree.links.new(ray.outputs['Is Camera Ray'],bounce.inputs[0])
tree.links.new(bounce.outputs[0],shader.inputs['Base Color'])
floor.materials.append(matte)
node('地面',floor,studio)
sc.world=bpy.data.worlds.new('白棚')
if not sc.world.node_tree:sc.world.use_nodes=True
bg=sc.world.node_tree.nodes.get('Background')
bg.inputs[0].default_value=(.912,.936,1.,1.)
bg.inputs[1].default_value=.36
def face(ob,loc,focus=(0.,0.,.874)):
    ob.location=Vector(loc)
    ob.rotation_euler=(Vector(focus)-ob.location).to_track_quat('-Z','Y').to_euler()
def lamp(name,xyz,power,size,c):
    l=bpy.data.lights.new(name,'AREA')
    l.shape='DISK';l.size=size;l.energy=power;l.color=c
    face(node(name,l,studio),xyz)
lamp('主光',(2.85,2.98,5.12),477,3.42,(1.,.953,.895))
lamp('柔光',(-2.89,2.23,2.84),122,3.67,(.893,.929,1.))
lamp('轮廓光',(-1.05,-3.32,3.94),323,2.74,(1.,.951,.811))
def cam(name,where,scale=2.21):
    data=bpy.data.cameras.new(name)
    c=node(name,data,studio)
    data.type='ORTHO';data.ortho_scale=scale
    face(c,where)
    # Keep the actor and ground in view during the high jump.
    for fr,dz in [(1,0),(94,0),(99,.398),(107,.818),(114,.424),(120,0),(159,0),(183,-.08),(214,-.08),(231,0)]:
        c.location.z=where[2]+dz
        c.keyframe_insert(data_path='location',index=2,frame=fr)
    return c
sc.camera=cam('相机 · 造型',(-4.17,4.27,1.52))
cam('相机 · 正面',(0.,6.3,1.19))
cam('相机 · 侧面',(6.3,0.,.99))
cam('相机 · 背面',(0.,-6.3,1.17))
sc.render.filepath='//奶蛙渲染/'
sc.frame_set(1)
bpy.context.view_layer.update()
for ob in studio.objects:ob.hide_set(True)
rig.select_set(False)
rig.hide_set(True)
bpy.context.view_layer.objects.active=body
body.select_set(False)
for scr in bpy.data.screens:
    for a in scr.areas:
        if a.type=='VIEW_3D':
            s=a.spaces.active
            s.overlay.show_overlays=False
            s.shading.type='SOLID'
            s.shading.color_type='VERTEX'
            s.shading.light='STUDIO'
            s.shading.show_cavity=True
            s.shading.cavity_type='WORLD'
            s.shading.curvature_ridge_factor=.5
            s.shading.cavity_valley_factor=.62
            rv=s.region_3d
            rv.view_perspective='ORTHO'
            rv.view_rotation=sc.camera.rotation_euler.to_quaternion()
            rv.view_location=(0.,0.,.938)
            rv.view_distance=3.38
about=bpy.data.texts.new('读我')
about.write("""奶蛙  /  外高 v0.4
空间单位为米，角色正面朝向 +Y。按空格播放原地动作，时间线标有动作名。
骨架和摄影棚在视口中隐藏，需要编辑时在大纲中打开眼睛，并用 Shift + Alt + Z 或视口右上角按钮显示叠加层。
蒙皮使用 18 个关节和顶点颜色。动画采自游戏，每秒 30 帧，保留起跳高度，去掉水平位移。
当前相机是斜正面，另有正面、侧面、背面三个正交机位。按 F12 渲染。
""")
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
# Verify the saved file, not just the source arrays.
bpy.ops.wm.open_mainfile(filepath=str(dest),load_ui=False)
sc=bpy.context.scene
body=bpy.data.objects['奶蛙 · 蒙皮']
rig=bpy.data.objects['奶蛙 · 骨架']
assert len(rig.data.bones)==18 and len(body.vertex_groups)==18
assert len(body.data.color_attributes['原色'].data)==n
assert not bpy.data.libraries and sc.frame_end==len(pose)
hom=np.column_stack((v['pos'],np.ones(n,'f')))
error=0
for t in [1,27,43,66,80,89,96,97,106,115,118,126,141,167,173,188,209,224,240]:
    sc.frame_set(t)
    dg=bpy.context.evaluated_depsgraph_get()
    ev=body.evaluated_get(dg)
    p=np.empty((n,3),'f')
    ev.data.vertices.foreach_get('co',p.reshape(-1))
    ref=np.einsum('nfij,nj,nf->ni',pose[t-1][v['bones']][:,:,:3],hom,v['w'].astype('f')/255,optimize=True)
    err=np.linalg.norm(p-ref,axis=1)
    print('RIG',t,'maximum error %.8fm, lowest sole %.4fm'%(err.max(),p[:,2].min()))
    error=max(error,err.max())
print('Reopened:',dest.name,dest.stat().st_size,'max error',error)
assert error<.0001
sc.frame_set(1)
if '--render-still' in sys.argv:
    sc.cycles.samples=32
    sc.render.filepath=str(out/'奶蛙造型.png')
    bpy.ops.render.render(write_still=True)
    print('STUDIO',sc.render.filepath)
    # Orthographic turnaround at the original mesh proportions. Duplicate
    # only for this render and leave the saved actor fully rigged and single.
    sc.camera=bpy.data.objects['相机 · 正面']
    sc.camera.data.ortho_scale=4.18
    sc.render.resolution_x=1974
    sc.render.resolution_y=960
    sc.cycles.samples=24
    sc.frame_set(1)
    source=body.data
    body.hide_render=True
    for k,angle in enumerate((0.,math.pi*.5,math.pi)):
        ob=bpy.data.objects.new('转面 %d'%k,source)
        sc.collection.objects.link(ob)
        ob.location.x=1.365-k*1.365
        ob.rotation_euler.z=angle
    shade=bpy.data.materials['暖白背景'].node_tree
    axis=shade.nodes.new('ShaderNodeVectorMath')
    axis.operation='MULTIPLY'
    axis.inputs[1].default_value=(0.,1.,0.)
    distance=next(m for m in shade.nodes if m.type=='VECT_MATH' and m.operation=='LENGTH')
    shade.links.new(next(m for m in shade.nodes if m.type=='NEW_GEOMETRY').outputs['Position'],axis.inputs[0])
    shade.links.new(axis.outputs[0],distance.inputs[0])
    sc.render.filepath=str(out/'奶蛙三视图.png')
    bpy.ops.render.render(write_still=True)
    print('TURN',sc.render.filepath)

