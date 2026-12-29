"""Render original Cycles stills with the active camera of either film scene."""
import bpy,sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent
args=sys.argv[sys.argv.index('--')+1:]
p=bpy.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX'
p.refresh_devices()
gpu=[d for d in p.devices if d.type=='OPTIX']
for d in p.devices:d.use=(d in gpu) if gpu else (d.type=='CPU')
print('Render devices',[(d.name,d.type) for d in p.devices if d.use],flush=True)
poster='poster' in args
for item in args:
 if item=='poster':continue
 s=bpy.data.scenes['02  校门与学生宿舍西院 · 校园漫游' if item[0]=='r' else '01  校园宣传片']
 bpy.context.window.scene=s
 s.render.engine='CYCLES'
 s.cycles.device='GPU' if gpu else 'CPU'
 s.cycles.samples=72 if poster else 8
 s.cycles.use_denoising=True
 s.cycles.max_bounces=5 if poster else 3
 s.cycles.use_adaptive_sampling=True
 s.cycles.adaptive_threshold=.017 if poster else .092
 s.cycles.adaptive_min_samples=12 if poster else 4
 s.render.resolution_percentage=200 if poster else 58
 s.render.image_settings.file_format='PNG'
 s.render.image_settings.color_mode='RGB'
 s.render.use_persistent_data=True
 s.frame_set(int(item[1:]))
 s.render.filepath=str(root/'work'/'north'/('c'+item+'.png'))
 print(s.camera.name,item,s.render.filepath,flush=True)
 bpy.ops.render.render(write_still=True,scene=s.name)
 print('Rendered',item,flush=True)

