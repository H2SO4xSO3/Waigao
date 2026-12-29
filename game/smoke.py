"""Exercise the isolated Win32 game through messages, without taking desktop focus."""
from pathlib import Path
import subprocess as sp
import ctypes as c
from ctypes import wintypes as wt
import time
wd=Path(__file__).resolve().parents[1]/'work/play/独立运行测试'
exe=wd/'外高.exe'
assert exe.is_file()
si=sp.STARTUPINFO()
si.dwFlags|=sp.STARTF_USESHOWWINDOW
si.wShowWindow=sp.SW_HIDE
u=c.WinDLL('user32',use_last_error=True)
u.FindWindowExW.argtypes=[wt.HWND,wt.HWND,wt.LPCWSTR,wt.LPCWSTR]
u.FindWindowExW.restype=wt.HWND
u.GetWindowThreadProcessId.argtypes=[wt.HWND,c.POINTER(wt.DWORD)]
u.PostMessageW.argtypes=[wt.HWND,wt.UINT,wt.WPARAM,wt.LPARAM]
u.IsWindowVisible.argtypes=[wt.HWND]
u.GetForegroundWindow.restype=wt.HWND
u.GetWindowTextW.argtypes=[wt.HWND,wt.LPWSTR,c.c_int]
u.WaitForInputIdle.argtypes=[wt.HANDLE,wt.DWORD]
u.SetWindowPos.argtypes=[wt.HWND,wt.HWND,c.c_int,c.c_int,c.c_int,c.c_int,wt.UINT]
u.GetWindowRect.argtypes=[wt.HWND,c.POINTER(wt.RECT)]
u.GetClientRect.argtypes=[wt.HWND,c.POINTER(wt.RECT)]
u.SetThreadDpiAwarenessContext.argtypes=[wt.HANDLE]
u.SetThreadDpiAwarenessContext.restype=wt.HANDLE
ESC,UP,DOWN=27,38,40
WM_MOUSEMOVE,WM_LBUTTONDOWN,WM_LBUTTONUP,WM_MOUSELEAVE=0x0200,0x0201,0x0202,0x02A3
MK_LBUTTON=1
proc=sp.Popen([str(exe)],cwd=wd,startupinfo=si)
def own_window():
    h=None
    while True:
        h=u.FindWindowExW(None,h,'SMX_Waigao_01',None)
        if not h:return None
        pid=wt.DWORD()
        if u.GetWindowThreadProcessId(h,c.byref(pid)) and pid.value==proc.pid:return h
def check_hidden():
    if proc.poll() is not None or not h or h!=own_window():
        raise RuntimeError("The isolated game window closed unexpectedly")
    if u.IsWindowVisible(h) or u.GetForegroundWindow()==h:
        raise RuntimeError("The game window must remain hidden and inactive")
def post(msg,w=0,l=0):
    check_hidden()
    if not u.PostMessageW(h,msg,w,l):raise c.WinError(c.get_last_error())
def tap(k):
    post(0x100,k);post(0x101,k)
def navigate(*keys):
    for key in keys:
        tap(ord(key) if isinstance(key,str) else key)
        time.sleep(.12)
        check_hidden()
def move_pointer(client,u,v):
    # Only local client coordinates are posted. Never move the desktop pointer.
    x,y=round(client[0]*u),round(client[1]*v)
    assert 0<=x<client[0] and 0<=y<client[1]
    point=x|(y<<16)
    post(WM_MOUSEMOVE,0,point)
    time.sleep(.09)
    check_hidden()
    return point
def start_by_click(client):
    point=move_pointer(client,.5,.5)
    post(WM_LBUTTONDOWN,MK_LBUTTON,point)
    time.sleep(.06)
    post(WM_LBUTTONUP,0,point)
    time.sleep(.18)
    check_hidden()
def sweep_pause(client):
    # Pass over Resume, its gap, Map, the scene, Settings, then leave the client.
    for u,v in ((.20,.366),(.20,.408),(.20,.45),(.82,.45),(.20,.534),(.82,.534)):
        move_pointer(client,u,v)
    post(WM_MOUSELEAVE)
    time.sleep(.09)
    check_hidden()
def resize(width,height):
    check_hidden()
    # Match the game's physical pixels even on desktops with non-100% scaling.
    previous=u.SetThreadDpiAwarenessContext(-4)
    if not previous:raise c.WinError(c.get_last_error())
    try:
        # SWP_NOMOVE | SWP_NOZORDER | SWP_NOACTIVATE | SWP_NOOWNERZORDER
        if not u.SetWindowPos(h,None,0,0,width,height,0x0216):
            raise c.WinError(c.get_last_error())
        time.sleep(.18)
        check_hidden()
        frame,client=wt.RECT(),wt.RECT()
        if not u.GetWindowRect(h,c.byref(frame)) or not u.GetClientRect(h,c.byref(client)):
            raise c.WinError(c.get_last_error())
        actual=(frame.right-frame.left,frame.bottom-frame.top)
        assert actual==(width,height), (actual,width,height)
        assert 0<client.right<=width and 0<client.bottom<=height
        print('hidden resize',actual,'client',(client.right,client.bottom))
        return client.right,client.bottom
    finally:
        u.SetThreadDpiAwarenessContext(previous)
try:
    u.WaitForInputIdle(int(proc._handle),8000)
    until=time.monotonic()+5
    h=own_window()
    while not h and time.monotonic()<until and proc.poll() is None:
        time.sleep(.05)
        h=own_window()
    assert h
    time.sleep(1.2)
    print('normal startup',proc.pid,'window hidden',not u.IsWindowVisible(h))
    check_hidden()
    caption=c.create_unicode_buffer(100)
    assert u.GetWindowTextW(h,caption,len(caption))==2 and caption.value=='外高'
    print('window title',caption.value)
    post(0x1c,1)
    # Each shortcut opens a page over the text-only title. Esc returns to it.
    navigate('M')
    resize(800,490)
    navigate(DOWN,UP,ESC,'O',DOWN,UP)
    client=resize(1280,760)
    navigate(ESC,'I',ESC)
    start_by_click(client)
    navigate(ESC)
    sweep_pause(client)
    navigate(ESC)
    print('title shortcuts, left click, pause hover and resume messages sent')
    post(0x100,87)
    post(0x100,16)
    time.sleep(.35)
    tap(32)
    time.sleep(.86)
    post(0x101,87)
    post(0x101,16)
    time.sleep(.46)
    for key in (67,66,67,77,56,48,55,86,86,72,71,80,80,80,84,84,112,113,114,115,116,117,118,54,78):
        tap(key)
        time.sleep(.12)
    post(0x1c,0)
    time.sleep(.15)
    check_hidden()
    post(0x1c,1)
    # Resume from automatic pause, then explicitly pause and open both submenus.
    navigate(ESC,ESC,DOWN,UP,'O',DOWN,UP,ESC,'I',ESC)
    client=resize(960,600)
    sweep_pause(client)
    print('focus loss, resume and pause navigation messages processed')
    post(0x100,ord('Q'))  # The window may be gone before a key-up message.
    code=proc.wait(timeout=5)
    print('normal shutdown',code)
    assert code==0
finally:
    if proc.poll() is None:
        handle=own_window()
        if handle:u.PostMessageW(handle,0x10,0,0)
        try:proc.wait(timeout=5)
        except sp.TimeoutExpired:proc.terminate();proc.wait()
