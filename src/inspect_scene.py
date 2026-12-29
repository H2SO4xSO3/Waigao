import bpy,sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent
s=bpy.context.scene
print("Length",s.frame_end,"shots",[(i.frame,i.camera.name) for i in s.timeline_markers])
print("Fonts",[(i.name,i.users,i.filepath) for i in bpy.data.fonts])
print("Missing",bpy.utils.blend_paths(absolute=True,packed=False))
for t in (1,4,7,19,36,37,180,240,243,301,414,511,623,748,871,960):
 s.frame_set(t);print('shot',t,s.camera.name,'flag',[round(i.value,2) for i in bpy.data.shape_keys[0].key_blocks[1:]])
if 'test' in sys.argv or 'poster' in sys.argv:
 p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.refresh_devices()
 for d in p.devices:d.use=d.type=='OPTIX'
 s.cycles.device='GPU'
 s.render.resolution_percentage=50 if 'test' in sys.argv else 150
 s.cycles.samples=5 if 'test' in sys.argv else 48
 s.cycles.max_bounces=3
 s.cycles.use_denoising=True
 for t in ([175,278] if 'test' in sys.argv else [int(sys.argv[-1])]):
  s.frame_set(t)
  s.render.filepath=str(root/'work'/('cycles%d.png'%t))
  bpy.ops.render.render(write_still=True)

