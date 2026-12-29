"""Simplify only this project's shared tree and hedge meshes, once per mesh.

The compact plan records source faces, vertex references and optional fitted
points on the foliage shells. A different plant topology is rejected.
The generated Blender file is self-contained and needs no external plan at runtime.
"""
import hashlib
import numpy as np

def _plant_names():
    return ['乔木样本 %02d'%k for k in range(9)]+['灌丛样本']+['灌丛样本.%03d'%k for k in (1,2,3)]

def _triangles(mesh):
    mesh.calc_loop_triangles()
    tris=mesh.loop_triangles
    vids=np.empty(len(tris)*3,np.int32)
    ids=np.empty(len(tris),np.int32)
    colors=ids.copy()
    xyz=np.empty(len(mesh.vertices)*3,np.float32)
    mesh.vertices.foreach_get('co',xyz)
    tris.foreach_get('vertices',vids)
    tris.foreach_get('polygon_index',ids)
    tris.foreach_get('material_index',colors)
    return xyz.reshape(-1,3),vids,ids,colors

def compact_foliage(scene,plan_path):
    import bpy
    todo=[]
    names=_plant_names()
    active={o.data for o in scene.objects if o.type=='MESH' and
            all(c.name.startswith('07') for c in o.users_collection)}
    with np.load(plan_path,allow_pickle=False) as file:
        for k,name in enumerate(names):
            me=bpy.data.meshes.get(name)
            if me is None or me not in active or me.shape_keys is not None:
                raise ValueError('Unexpected plant source: '+name)
            remap=file['p%d'%k]
            xyz,vid,poly,mats=_triangles(me)
            if len(poly)==len(remap):continue
            digest=hashlib.sha256(xyz[vid].tobytes()).hexdigest()
            if digest!=str(file['hash%d'%k]):
                raise ValueError('Plant geometry has changed: '+name)
            assert me.users==sum(o.type=='MESH' and o.data==me and all(c.name.startswith('07') for c in o.users_collection) for o in scene.objects)
            selection=remap[:,0]
            references=vid[remap[:,1:]]
            # Sparse silhouette adjustments use triangle-corner IDs in the original
            # mesh. Trunks, branches, leaf cards and plant transforms remain intact.
            moved_key='moved%d'%k
            if moved_key in file:
                corners=file[moved_key]
                fitted=file['xyz%d'%k]
                if (corners.ndim!=1 or corners.dtype.kind not in 'iu' or
                    (corners<0).any() or (corners>=len(vid)).any() or
                    fitted.shape!=(len(corners),3) or not np.isfinite(fitted).all()):
                    raise ValueError('Invalid foliage coordinates: '+name)
                idx=vid[corners]
                if len(np.unique(idx))!=len(idx):
                    raise ValueError('Duplicate foliage adjustment: '+name)
                lo,hi=xyz.min(0),xyz.max(0)
                xyz[idx]=fitted
                used=xyz[references.reshape(-1)]
                if not (np.array_equal(used.min(0),lo) and np.array_equal(used.max(0),hi)):
                    raise ValueError('Changed plant extent: '+name)
            # Keep original bark quads in the Blender editor. Leaf cards and
            # foliage shells are triangles; weld only precise coincident positions.
            polys=[]
            colors=[]
            i=0
            while i<len(selection):
                idx=selection[i]
                p=me.polygons[int(poly[idx])]
                if p.loop_total==4:
                    assert i+1<len(selection) and selection[i+1]==idx+1 and poly[idx+1]==poly[idx]
                    polys.append(tuple(p.vertices))
                    i+=2
                else:
                    polys.append(tuple(references[i]))
                    i+=1
                colors.append(mats[idx])
            vlist=[];lookup={};flist=[]
            for pl in polys:
                ids=[]
                for q in pl:
                    v=tuple(xyz[q])
                    if v not in lookup:
                        lookup[v]=len(vlist);vlist.append(v)
                    ids.append(lookup[v])
                assert len(set(ids))==len(ids)
                flist.append(ids)
            todo.append((me,vlist,flist,colors,xyz[references],mats[selection],len(poly)))
    for me,vs,fs,cs,expect_pos,expect_col,n in todo:
        slots=list(me.materials)
        me.clear_geometry()
        me.from_pydata(vs,[],fs)
        assert slots==list(me.materials)
        me.polygons.foreach_set('material_index',np.ascontiguousarray(cs,dtype=np.int32))
        me.update()
        if me.validate(verbose=False):raise ValueError('Invalid plant mesh: '+me.name)
        xyz,vid,poly,mats=_triangles(me)
        assert np.array_equal(xyz[vid].reshape(-1,3,3),expect_pos),me.name
        assert np.array_equal(mats,expect_col),me.name
        print('Greenery:',me.name,me.users,'x',n,'->',len(poly))
    bpy.context.view_layer.update()
    return len(todo)

