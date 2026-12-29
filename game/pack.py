"""Assemble one offline Win64 executable, using the Windows cabinet API."""
from pathlib import Path
import ctypes as c,struct,hashlib,sys
root=Path(__file__).resolve().parents[1]
wd=root/'work/play'
game=root/'game'
dist=root/'outputs/外高'
dist.mkdir(parents=True,exist_ok=True)
files=['world.vert','world.frag','cloud_noise.frag','cloud.frag','post.frag','glow.frag','map.frag','naiwa.mesh','family.mesh','lights.bin','surfaces.bin']
pack=lambda *items:struct.pack('<'+'I'*len(items),*items)
data=bytearray(pack(len(files)))
for name in files:
    text=((wd if name.endswith('.bin') else game)/name).read_bytes()
    data+=pack(len(name),len(text))+name.encode('ascii')+text
data+=(wd/'world.bin').read_bytes()
lib=c.WinDLL('cabinet',use_last_error=True)
handle=c.c_void_p()
size=c.c_size_t()
if not lib.CreateCompressor(4,None,c.byref(handle)):raise c.WinError(c.get_last_error())
inp=(c.c_char*len(data)).from_buffer(data)
lib.Compress(handle,inp,len(data),None,0,c.byref(size))
if not size.value:raise c.WinError(c.get_last_error())
out=c.create_string_buffer(size.value)
if not lib.Compress(handle,inp,len(data),out,len(out),c.byref(size)):raise c.WinError(c.get_last_error())
lib.CloseCompressor(handle)
exe=(wd/'walk.exe').read_bytes()
assert exe[:2]==b'MZ'
offset=struct.unpack_from('<I',exe,60)[0]
assert struct.unpack_from('<H',exe,offset+92)[0]==2
target=dist/'外高.exe'
data_out=exe+out.raw[:size.value]+pack(size.value,len(data),0x33475743)
target.write_bytes(data_out)
assert target.read_bytes()==data_out
print('Win64 single-file package',len(data_out),'bytes',hashlib.sha256(data_out).hexdigest())
