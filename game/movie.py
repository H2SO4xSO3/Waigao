"""Record the actual executable's scripted input demo. No prerecorded backgrounds."""
from pathlib import Path
import subprocess as sp,sys
root=Path(__file__).resolve().parents[1]
wd=root/'work/play'
out=root/'outputs/外高'
exe=out/'外高.exe' if 'release' in sys.argv else wd/'walk.exe'
preview='ui' in sys.argv
party='party' in sys.argv
day='day' in sys.argv
cloud='cloud' in sys.argv
district='district' in sys.argv
if sum([party,preview,day,cloud,district])>1: raise ValueError('Choose a single recording mode')
proc=sp.Popen([str(exe),'--test','--district-movie' if district else '--cloud-movie' if cloud else '--day-movie' if day else '--party-movie' if party else '--preview' if preview else '--tour','--high'],cwd=root,stdout=sp.PIPE,stderr=sp.DEVNULL,stdin=sp.DEVNULL,creationflags=sp.CREATE_NO_WINDOW)
target=out/'漫游演示.mp4' if 'release' in sys.argv else wd/'demo.mp4'
if preview:target=(out if 'release' in sys.argv else wd)/'界面演示.mp4'
if district:target=(out if 'release' in sys.argv else wd)/'校园实景演示.mp4'
if cloud:target=(out if 'release' in sys.argv else wd)/'体积云演示.mp4'
if day:target=(out if 'release' in sys.argv else wd)/'昼夜光影演示.mp4'
if party:target=(out if 'release' in sys.argv else wd)/'联机演示.mp4'
enc=sp.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1600x900','-r','60','-i','pipe:0',
 '-vf','vflip,scale=1600:900:out_color_matrix=bt709:out_range=tv,format=yuv420p',
 '-c:v','libx264','-preset','veryfast','-threads','8','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
 '-an','-movflags','+faststart',str(target)],stdin=proc.stdout,creationflags=sp.CREATE_NO_WINDOW)
proc.stdout.close()
code=proc.wait()
if enc.wait() or code:raise RuntimeError(f'Capture failed: game {code}')
print('Movie saved:',target.stat().st_size)
