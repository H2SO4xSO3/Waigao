"""Film the campus in a single FPV take, using the shipping game's assets."""
import argparse
import bisect
import json
import math
import os
from pathlib import Path
import shutil
import struct
import subprocess as sp
import tempfile

DURATION = 60
FPS = 60
# Seconds, east, north, altitude (metres). The outer keys are handles:
# recording begins with forward motion, and ends in a gentle pullback.
POSITION = [
    (-2, 1.3, -46, 1.8),
    (0, 0, -35.5, 2.32),
    (1.5, -1.35, -25, 2.78),
    (2.75, -2.1, -12.4, 3.87),
    (3.9, -2.46, 3.4, 5.92),
    (5.1, -2.3, 21.6, 4.07),
    (6.8, -5.16, 45, 3.16),
    (7.6, -8.16, 55.96, 3.87),
    (8.6, -17.9, 63.78, 3.96),
    (9.6, -33.27, 61.61, 2.71),
    (10.16, -42.87, 63.93, 2.53),
    (10.94, -53.12, 72.36, 2.71),
    (11.6, -64.76, 74.3, 2.12),
    (12.55, -76.12, 74.49, 1.97),
    (13.25, -84.74, 74.38, 2.36),
    (14.4, -98.8, 75.3, 15.2),
    (15.45, -109.6, 88.67, 33.13),
    (16.6, -114.4, 111.6, 45.15),
    (17.8, -108.5, 135.7, 37.55),
    (18.86, -94.82, 149.33, 19.84),
    (19.57, -81.8, 153.51, 8.43),
    (20.35, -66.42, 153.54, 3.44),
    (21.25, -53.1, 161, 3.84),
    (22.2, -49.67, 175.15, 3.58),
    (23.6, -49.04, 197.2, 4.95),
    (24.9, -55.9, 218.3, 20.1),
    (26, -68.4, 235.5, 44.99),
    (27.4, -80.3, 263.1, 74.2),
    (29, -71.1, 294.9, 101.9),
    (30.6, -42.2, 317.5, 116.4),
    (32.4, 2.6, 331.5, 108.8),
    (34, 44.2, 337.2, 81.14),
    (35.4, 77.7, 337.7, 50.84),
    (36.65, 95.14, 322.76, 23.12),
    (37.95, 90.56, 298.5, 7.16),
    (39.5, 73.3, 269.5, 3.17),
    (40.7, 64.23, 244.37, 1.85),
    (41.95, 71.5, 219.46, 2.72),
    (43.5, 99.68, 198.8, 8.1),
    (44.6, 116.2, 186.43, 11.87),
    (45.8, 122.48, 167.41, 10.26),
    (46.85, 113.1, 150.85, 5.51),
    (48, 100.24, 132.68, 9.55),
    (49.15, 86.86, 114.81, 14.94),
    (50.42, 68.8, 110.91, 8.1),
    (51.22, 56.2, 110.21, 3.03),
    (51.79, 50.24, 103.28, 2.07),
    (52.5, 49.47, 90.12, 1.99),
    (53.55, 49.71, 70.68, 3.64),
    (54.65, 50.75, 49.57, 10.74),
    (55.92, 45.17, 22.21, 18.67),
    (57.14, 29.63, -5.3, 20.68),
    (58.4, 10.39, -29.6, 15.72),
    (59.4, 1.8, -41.53, 10.21),
    (60, 0, -44.48, 8.84),
    (60.58, 1.24, -42.89, 9.51),
]
# Time, heading clockwise from north (unwrapped), pitch (+up), vertical FOV.
# Steering the lens just ahead of the craft leaves room to see through each turn.
LENS = [
    (0, .55, 4.3, 43),
    (2, 1.9, 5, 49),
    (4, 1.8, 3.7, 58),
    (5.82, -2, 6.7, 60),
    (7.27, -12, 9.45, 62),
    (8.3, -46, 3.2, 66),
    (9.36, -84.8, 1.7, 62),
    (9.98, -73, 0.35, 63),
    (10.58, -66.15, 1.11, 64),
    (11.62, -88.5, 0.55, 61.5),
    (12.57, -89.95, 1.3, 64),
    (13.45, -79.6, 14.88, 65),
    (14.34, -46.6, 7.7, 63),
    (15.38, 0.5, -11.34, 59.5),
    (16.62, 47.5, -21.6, 56.75),
    (17.82, 75.63, -23.59, 57.23),
    (18.83, 83.52, -27.52, 61.45),
    (19.82, 84.51, -8.93, 65.14),
    (21.24, 37.23, 2.6, 63.5),
    (22.5, 2.35, 1.72, 60),
    (23.78, -4, 5.8, 63),
    (25, -20, -3, 62),
    (26.05, -10, -22.32, 58),
    (27.2, 39.5, -33.6, 56),
    (28.78, 113.6, -37.1, 56.82),
    (30.8, 159.7, -39.1, 58.3),
    (32.86, 167.62, -38, 58.9),
    (34.23, 154.4, -33.5, 58),
    (35.72, 161.95, -29.2, 63),
    (37.29, 205.4, -26.6, 66),
    (38.4, 221.44, -8.1, 61),
    (39.78, 220.6, -0.4, 58),
    (40.77, 183.51, 2.1, 63),
    (41.95, 137.65, 4.2, 64),
    (43.19, 120.4, -.83, 59),
    (44.45, 143.9, -9, 59),
    (45.95, 202.65, -11.08, 63),
    (47.44, 202.92, -6.32, 62),
    (48.28, 199.86, -14.74, 62),
    (49.04, 221.6, -6.82, 62.3),
    (49.94, 256.25, -0.65, 62.92),
    (50.55, 257.38, -5.88, 63.2),
    (51.55, 217.28, -2.89, 64.1),
    (52.51, 179.25, 1.18, 63),
    (53.45, 177.56, 3.26, 61),
    (54.9, 232.94, -7.96, 60),
    (56.8, 313.4, -8.26, 53),
    (58.57, 353.21, -3.64, 40.6),
    (60, 360, 0.8, 34.7),
    (60.58, 358.89, 0.01, 35.75),
]
# Local solar time, in minutes. The warm hours get a longer exposure in the film.
CLOCK = [(0,352),(4,377),(8.6,420),(14,501),(21.8,645),(28,756),
         (36.4,877),(42,989),(46.7,1041),(50.6,1067),(53.1,1081),
         (55.5,1102),(57.75,1146),(60,1220)]


def spline(keys):
    """Natural cubic interpolation for C2 position, optics and clock tracks."""
    t, *channels = zip(*keys)
    n = len(t)
    gaps = [b-a for a,b in zip(t,t[1:])]
    if n < 3 or min(gaps)<=0:
        raise ValueError("The key times must increase")
    # Solve a tridiagonal system for the acceleration at each key.
    factors = [0.0]*n
    accel = []
    for y in channels:
        z = [0.0]*n
        for i in range(1,n-1):
            a, b = gaps[i-1], gaps[i]
            inv = 1.0/(2*(a+b)-a*factors[i-1])
            factors[i] = b*inv
            z[i] = (6*((y[i+1]-y[i])/b-(y[i]-y[i-1])/a)-a*z[i-1])*inv
        for i in range(n-2,0,-1):
            z[i] -= factors[i]*z[i+1]
        accel.append(z)

    def at(s):
        j = min(max(1,bisect.bisect_right(t,s)),n-1)
        i = j-1
        h = gaps[i]
        b = (s-t[i])/h
        a = 1.0-b
        return tuple(a*y[i]+b*y[j]+((a**3-a)*z[i]+(b**3-b)*z[j])*h*h/6
                     for y,z in zip(channels,accel))
    return at


position = spline(POSITION)
lens = spline(LENS)
clock = spline(CLOCK)


def attitude(t):
    # Bank into the turn using the actual horizontal acceleration, damping
    # out the faster steering corrections as a stabilised FPV rig would.
    h = 1.06
    x, y, _ = position(t)
    left = position(t-h)
    right = position(t+h)
    dx = right[0]-left[0]
    dy = right[1]-left[1]
    ax = (left[0]+right[0]-2*x)/(h*h)
    ay = (left[1]+right[1]-2*y)/(h*h)
    lateral = (ax*dy-ay*dx)/max(1,math.hypot(dx,dy))
    yaw_speed = (lens(t+h)[0]-lens(t-h)[0])/(2*h)
    roll = 22*math.tanh(lateral*.038+yaw_speed*.010)
    ease = max(0,min(1,(59.87-t)/2.67))
    return roll * ease * ease * (3-2*ease)


def pose(t):
    x,y,z = position(t)
    yaw,pitch,fov = lens(t)
    return x,y,z,math.radians(yaw),math.radians(pitch),math.radians(attitude(t)),fov


def sample_count(t, base):
    # Extra samples where a nearby beam, hoop or tree crosses the frame.
    if base == 1:
        return 1
    zones = ((2.9,4.3), (7.2,13.8), (18.8,24.8), (38.3,43.5),
             (45.5,47.8), (50.5,54.5))
    return base*2 if any(a<=t<=b for a,b in zones) else base


def exposure(count):
    """Midpoint shutter times and a centred, subpixel Hammersley pattern."""
    def radical_inverse(n):
        result, factor = 0., .5
        while n:
            result += (n%2)*factor
            factor *= .5
            n //= 2
        return result

    x = [radical_inverse(i) for i in range(count)]
    y = [((i+.5)*.61803398875)%1. for i in range(count)]
    cx, cy = sum(x)/count, sum(y)/count
    return [(((i+.5)/count-.5)*.32/FPS, x[i]-cx, y[i]-cy) for i in range(count)]


def timeline(stream, width, height, samples):
    frames = DURATION*FPS
    patterns = {n: exposure(n) for n in (samples, samples*2)}
    print(width, height, frames, 1 if samples==1 else samples*2, file=stream)
    for i in range(frames):
        t = (i+.5)/FPS
        count = sample_count(t, samples)
        print(f'{clock(t)[0]:.8f}', count, file=stream)
        for dt, dx, dy in patterns[count]:
            sec = t+dt
            row = (sec, *pose(sec), dx, dy)
            print(' '.join(f'{value:.8f}' for value in row), file=stream)


def build(zig, package, target):
    """Build a private recorder with just the asset payload from pack.py."""
    with package.open('rb') as game:
        game.seek(-12, os.SEEK_END)
        size, raw, magic = struct.unpack('<3I', game.read(12))
        if magic!=0x33475743 or not (0<size<game.tell()-12 and raw>0):
            raise ValueError('Expected a packed Waigao executable')
        game.seek(-12-size, os.SEEK_END)
        source = Path(__file__).resolve().with_name('fpv.cpp')
        sp.run([zig,'c++',source,'-std=c++17','-fno-exceptions','-fno-rtti',
                '-DUNICODE','-D_UNICODE','-DNDEBUG','-O3','-s','-o',target,
                '-luser32','-lgdi32','-lopengl32','-lwinmm','-lcabinet',
                '-lshell32','-limm32','-lwinhttp'], cwd=target.parent, check=True)
        with target.open('ab') as recorder:
            shutil.copyfileobj(game, recorder)


def encode(exe, plan, video, width, height):
    # No raw frame files. Back pressure from ffmpeg slows the renderer but
    # never drops a frame or changes the solar clock.
    cmd = [
        'ffmpeg','-nostdin','-hide_banner','-loglevel','error','-xerror',
        '-f','rawvideo','-pix_fmt','bgra','-s',f'{width}x{height}',
        '-r',str(FPS),'-i','pipe:0','-an',
        '-vf','vflip,scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd,format=yuv420p',
        '-c:v','libx264','-preset','slow' if width>=1920 else 'fast',
        '-crf','15','-threads','10','-g',str(2*FPS),'-profile:v','high',
        '-x264-params','aq-mode=3:aq-strength=0.9',
        '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
        '-movflags','+faststart',video,
    ]
    with plan.open('rb') as script, sp.Popen(
        [exe], cwd=exe.parent, stdin=script, stdout=sp.PIPE,
        creationflags=sp.CREATE_NO_WINDOW
    ) as game:
        try:
            enc = sp.Popen(cmd, stdin=game.stdout)
            game.stdout.close()
            with enc:
                if enc.wait() or game.wait():
                    raise RuntimeError('Flight recording failed')
        finally:
            if game.poll() is None:
                game.terminate()


def verify(movie, width, height):
    raw = sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',movie])
    streams = json.loads(raw)['streams']
    if len(streams)!=1:
        raise RuntimeError('Expected one silent video track')
    v = streams[0]
    if (v['codec_name']!='h264' or (v['width'],v['height'])!=(width,height)
            or v['avg_frame_rate']!=f'{FPS}/1' or int(v['nb_frames'])!=DURATION*FPS
            or abs(float(v['duration'])-DURATION)>.001 or v['color_space']!='bt709'):
        raise RuntimeError('Unexpected export format, duration or frame count')


def main():
    dist = Path(__file__).resolve().parents[1]/'outputs'/'外高'
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, default=dist/'外高.exe')
    parser.add_argument('--output', type=Path, default=dist/'全景穿越·晨昏校园.mp4')
    parser.add_argument('--width', type=int, choices=(960,1280,1920,2560,3840), default=3840)
    parser.add_argument('--samples', type=int, choices=range(1,33), default=12,
                        help='Base shutter samples per frame. Use 1 for a quick preview.')
    parser.add_argument('--zig', default='zig', help='Zig executable on Windows')
    args = parser.parse_args()
    target = args.output.absolute()
    if target.suffix.lower()!='.mp4' or target.exists():
        parser.error('Choose a new .mp4 path. Existing recordings are preserved.')
    if not args.game.is_file():
        parser.error('Build the game first or use --game to select a local release.')
    for tool in (args.zig,'ffmpeg','ffprobe'):
        if not shutil.which(tool):
            parser.error(f'Cannot find {tool}')
    width, height = args.width, args.width*9//16
    target.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='flight-',dir=target.parent) as temp:
        exe = Path(temp)/'camera.exe'
        plan = Path(temp)/'flight.txt'
        video = Path(temp)/'take.mp4'
        with plan.open('w',encoding='ascii',newline='\n') as stream:
            timeline(stream, width, height, args.samples)
        build(args.zig, args.game, exe)
        encode(exe, plan, video, width, height)
        verify(video, width, height)
        video.rename(target)
    print(f'{target}  {width}x{height}  {FPS} fps  {DURATION} s')


if __name__=='__main__':
    main()
