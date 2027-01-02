"""Run via blender -b campus.blend --python-exit-code 1 --python game/extract.py."""
import bpy, numpy as np
from pathlib import Path
import struct,json,hashlib,sys
root=Path(__file__).resolve().parents[1]
wd=root/'work'/'play'
wd.mkdir(exist_ok=True,parents=True)
sys.path.insert(0,str(root/'src'))
from surfaces import export_surfaces
export_surfaces(wd/'surfaces.bin')
scene=bpy.data.scenes.get('01  校园宣传片') or next(s for s in bpy.data.scenes if s.name.startswith('01'))
meshes={}
for ob in scene.objects:
    if ob.type=='MESH':
        meshes.setdefault(ob.data,[]).append(np.asarray(ob.matrix_world,dtype='f')[:3,:])
# Material attributes use exactly the same convention as the campus film.
source=(root/'src/campus.py').read_text(encoding='utf-8-sig')
exec(source[source.index('special={'):source.index('def material(')])
manifest={'source':bpy.data.filepath.split('\\')[-1],'sha256':hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest(),'meshes':[]}
total=0
with (wd/'world.bin').open('wb') as out:
    out.write(struct.pack('<II',0x57474331,len(meshes)))
    for me,transforms in meshes.items():
        verts=np.empty(3*len(me.vertices),'f')
        me.vertices.foreach_get('co',verts)
        me.calc_loop_triangles()
        t=me.loop_triangles
        idx=np.empty(3*len(t),'i')
        mat=np.empty(len(t),'i')
        t.foreach_get('vertices',idx)
        t.foreach_get('material_index',mat)
        v=verts.reshape(-1,3)[idx].reshape(-1,3,3)
        # In the playable copy, retract the east gate and leave the vehicle lane open.
        # The original Blender project and the film cache are read-only.
        label=me.name
        if label.startswith('东门') and '伸缩门' in label:
            x=v[:,:,0]
            x[:]=18.008+(x-18.008)*.26
        n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
        n/=np.maximum(1.e-9,np.linalg.norm(n,axis=-1)[:,None])
        pal=np.array([[round(z*255) for z in srgb(m.name)]+[colorcode(m.name)[1]] for m in me.materials],np.uint8)
        if label.startswith(('乔木样本','灌丛样本','门前庭荫')):
            # Botanical palettes are created after the general material table.
            # Only leaves, never the whitewashed bark or timber, use foliage shading.
            for mi,slot in enumerate(me.materials):
                if slot.name=='needles' or slot.name.startswith('west_bark'):continue
                if not label.startswith('乔木') or slot.name not in {'615142','6D5540','665440','E0E0D3','6C5744'}:
                    pal[mi,3]=12
        if label.startswith(('园艺 ｜ 花木 · 立德楼平剪','园艺 ｜ 花木 · 平剪冬青')):
            pal[:,3]=29  # dense clipped holly, retain the solid hedge core
        p=np.zeros((len(t),3,20),np.uint8)
        p[:,:,:12]=v.view(np.uint8)
        p[:,:,12:15]=np.rint(n[:,None,:]*127).astype(np.int8).view(np.uint8)
        # One occupancy value per glass polygon, shared by both triangles.
        # The spare signed byte after the normal avoids cut-off half-lit panes.
        glass=pal[mat,3]==1
        if glass.any():
            poly=np.empty(len(t),'i')
            t.foreach_get('polygon_index',poly)
            seed=((poly[glass].astype('int64')*2654435761>>17)%127)+1
            if '车辆' in label:seed[:]=127
            p[glass,:,15]=seed[:,None]
        p[:,:,16:]=pal[mat,None,:]
        rounded=np.isin(pal[mat,3],(23,39))
        if rounded.any():
            normals=np.empty_like(verts)
            me.vertices.foreach_get('normal',normals)
            corners=normals.reshape(-1,3)[idx].reshape(-1,3,3)
            p[rounded,:,12:15]=np.rint(corners[rounded]*127).astype(np.int8).view(np.uint8)
        foliage=pal[mat,3]==12
        if foliage.any():
            # Shape the diffuse lobes around the crown instead of lighting each
            # coarse triangle as a flat plate. The silhouette stays unchanged.
            # Glass occupancy and leaf accents are disjoint. Share the
            # signed normal's spare byte without changing the mesh layout.
            if label.startswith(('乔木样本 · 运动区金叶','乔木样本 · 运动区紫叶')):
                p[foliage,:,15]=127
            elif label.startswith('乔木样本 · 西路高枝2'):
                p[foliage,:,15]=86
            verts_leaf = v[foliage]
            extent = np.ptp(verts_leaf, axis=(0,1))
            offset = verts_leaf-(verts_leaf.min(axis=(0,1))+.5*extent)
            radial = offset/np.maximum(.01,extent)
            radial /= np.maximum(.001,np.linalg.norm(radial,axis=2,keepdims=True))
            face_n = n[foliage,None,:]
            normal = radial+.52*face_n*np.sign((radial*face_n).sum(axis=2,keepdims=True))
            normal /= np.maximum(.001,np.linalg.norm(normal,axis=2,keepdims=True))
            p[foliage,:,12:15]=np.rint(normal*127.).astype(np.int8).view(np.uint8)
        needles=pal[mat,3]==26
        if needles.any():
            # Store the atlas UVs in RG. B stays available for the tint.
            loops=np.empty_like(idx)
            t.foreach_get('loops',loops)
            uv=np.empty(len(me.loops)*2,'f')
            me.uv_layers.active.data.foreach_get('uv',uv)
            corners=uv.reshape(-1,2)[loops].reshape(-1,3,2)
            p[needles,:,16:18]=np.rint(corners[needles]*255.).astype(np.uint8)
        tf=np.asarray(transforms,'f')
        assert np.isfinite(v).all() and np.isfinite(tf).all()
        flags=(1 if (pal[mat[0],3] in (10,22)) else 0) | (2 if label.startswith('乔木样本') else 0) | (4 if label.startswith(('灌丛样本','门前庭荫','园艺 ｜ 花木')) else 0)
        if needles.any():flags|=8
        if label.startswith('乔木样本 · 西路高枝'):flags|=16
        if '伸缩门' in label or '入口防撞短柱' in label or '样本' in label:print(label,flags)
        out.write(struct.pack('<III',len(v)*3,len(tf),flags))
        out.write(p.tobytes())
        out.write(tf.tobytes())
        manifest['meshes'].append([label,len(t),len(tf),flags])
        total+=len(t)*len(tf)
# Locations, range and colour belong to the Blender project. Pack a separate
# list to keep the existing mesh format and geometry validation byte-compatible.
lights=[]
for ob in scene.objects:
    if ob.type!='LIGHT' or 'night_gain' not in ob:continue
    rgb=np.array(ob.data.color)*ob['night_gain']
    lights.append([*ob.matrix_world.translation,ob.data.cutoff_distance,*rgb,ob['vertical_aim']])
assert lights and np.isfinite(lights).all()
(wd/'lights.bin').write_bytes(np.array(lights,dtype='<f4').tobytes())
manifest['lights']=len(lights)
print('Night lights',len(lights))
manifest['triangles']=total
(wd/'world.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=1),encoding='utf-8')
print('Exported',len(meshes),'meshes and',total,'triangles from',scene.name,flush=True)



