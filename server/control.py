"""Native local controls. Closing this window never disconnects friends."""
import ctypes
import os
from pathlib import Path
import time
import tkinter as tk
from tkinter import messagebox

from service import find_tunnel, request_stop, snapshot, start_host

PAPER, INK, DEEP, SEA = "#fffcf3", "#153d4b", "#0c3342", "#076f70"
FOAM, MINT, YELLOW, WHITE = "#ddefe8", "#89e9cc", "#ffc850", "#ffffff"
MUTED, RED, LINE, TEAL = "#506d73", "#a23f2a", "#c9d9d4", "#0d8884"
W, H, PAD, GAP, RADIUS = 518, 412, 32, 16, 12
BODY, SMALL, LEAD, TITLE = 16, 14, 22, 31
FONT = "Microsoft YaHei UI"


def display_size():
    if os.name == "nt":
        try:
            api = ctypes.windll.user32
            api.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
            return min(api.GetDpiForSystem() / 96, api.GetSystemMetrics(1) * .89 / H)
        except AttributeError:
            pass
    return 1.0


def duration(n):
    return f"{n//3600:02d}:{(n//60)%60:02d}:{n%60:02d}"


def traffic(amount):
    if amount < 1024:
        return f"{amount} B"
    if amount < 1024**2:
        return f"{amount / 1024:.1f} KB"
    if amount < 1024**3:
        return f"{amount / 1024**2:.1f} MB"
    return f"{amount / 1024**3:.2f} GB"


class Dashboard:
    def __init__(self, root, folder, scale):
        self.root, self.folder, self.scale = root, folder, scale
        self.notice, self.expire = "", 0.
        self.starting, self.stopping, self.action_at = None, False, 0.
        self.current, self.status = None, ""
        self.active, self.hover, self.actions = -1, -1, []
        self.prev, self.buttons = None, []
        self.tunnel = find_tunnel()
        root.title("外高 · 服务器")
        root.resizable(False, False)
        root.configure(bg=PAPER)
        icon = Path(__file__).with_name("campus.ico")
        if icon.exists():
            root.iconbitmap(str(icon))
        self.canvas = tk.Canvas(root, width=self.px(W), height=self.px(H),
                                bg=PAPER, highlightthickness=0)
        self.canvas.pack()
        self.canvas.bind("<Motion>", self.motion)
        self.canvas.bind("<Leave>", lambda _: self.focus(-1, True))
        self.canvas.bind("<Button-1>", lambda e: self.activate(self.hit(e)))
        for key in ("<Left>", "<Right>", "<Tab>"):
            root.bind(key, self.step)
        for key in ("<Return>", "<space>"):
            root.bind(key, lambda _: self.activate(self.active))
        root.bind("<Escape>", lambda _: root.destroy())
        self.tick()

    def px(self, x):
        return round(x * self.scale)

    def text(self, x, y, label, size=BODY, color=INK, bold=False, anchor="w"):
        self.canvas.create_text(self.px(x), self.px(y), text=label,
                                font=(FONT, -self.px(size), "bold" if bold else "normal"),
                                fill=color, anchor=anchor)

    def rect(self, x, y, w, h, fill, r=0):
        coords = (x, y, x+w, y+h)
        if r:
            for cx in (x+r, x+w-r):
                for cy in (y+r, y+h-r):
                    self.canvas.create_oval(*(self.px(q) for q in (cx-r,cy-r,cx+r,cy+r)),
                                            fill=fill, outline="")
            self.rect(x+r, y, w-2*r, h, fill)
            self.rect(x, y+r, w, h-2*r, fill)
        else:
            self.canvas.create_rectangle(*(self.px(q) for q in coords), fill=fill, width=0)

    def campus(self):
        def line(*points, color=TEAL, width=1):
            self.canvas.create_line(*(self.px(p) for p in points), fill=color, width=self.px(width))
        x, y = W-PAD-8, 70
        line(x-146,y,x,y)
        line(x-140,y,x-140,y-19,x-120,y-19,x-120,y-26,x-94,y-26,x-94,y-31,
             x-52,y-31,x-52,y-26,x-26,y-26,x-26,y-19,x-6,y-19,x-6,y)
        line(x-91,y,x-91,y-26,x-55,y-26,x-55,y)
        for a in range(4):
            line(x-85+8*a, y-23,x-85+8*a,y)
        for a in (-135,-115,-45,-22):
            for b in (-6,-14):
                line(x+a,y+b,x+a+10,y+b)
        line(x-73,y-32,x-73,y-52)
        line(x-72,y-51,x-56,y-48,x-57,y-41,x-72,y-43, color="#df9524", width=2)

    def note(self, text, seconds=4.):
        self.notice, self.expire = text, time.monotonic() + seconds
        self.draw()

    def start(self, public):
        if self.starting or self.stopping or snapshot(self.folder):
            return
        if public and not find_tunnel():
            self.tunnel = None
            self.note("未找到 cloudflared，请先安装或选择仅本机。")
            return
        try:
            self.starting = start_host(self.folder, public)
        except OSError:
            self.note("启动失败，请检查程序是否完整。")
            return
        self.action_at = time.monotonic()
        self.note("正在启动独立服务器…", 1.5)

    def stop(self):
        s = snapshot(self.folder)
        if not s or not self.current or self.current["session"] != s["session"]:
            return
        if s["count"] and not messagebox.askyesno("关闭房间",
                f"还有 {s['count']} 位玩家在线。关闭将断开连接并使邀请失效。是否关闭？",
                parent=self.root, default="no"):
            return
        try:
            self.stopping = request_stop(self.folder, s["session"])
            self.action_at = time.monotonic()
            self.note("正在关闭房间…" if self.stopping else "房间已变更，请刷新后重试。", 1.8)
        except OSError:
            self.note("关闭失败，请稍后重试。")

    def copy(self):
        s = snapshot(self.folder)
        if not s or s["status"] != "online" or not s["invite"]:
            self.note("公网入口尚未就绪，请稍后重试。")
            return
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(s["invite"])
            self.root.update_idletasks()
            self.note("邀请已复制，请私发给朋友。")
        except tk.TclError:
            self.note("剪贴板忙，请稍后重试。")

    def hit(self, event):
        for i, (left, top, width, height) in enumerate(self.buttons):
            if (left <= event.x / self.scale <= left + width and
                    top <= event.y / self.scale <= top + height and self.actions[i]):
                return i
        return -1

    def focus(self, index, mouse=False):
        if (index, mouse) == (self.active, self.hover):
            return
        self.active, self.hover = index, mouse
        self.canvas.configure(cursor="hand2" if mouse and index >= 0 else "")
        self.draw()

    def motion(self, event):
        self.focus(self.hit(event), True)

    def step(self, _):
        for step in (1,2):
            index = (self.active + step) % 2
            if self.actions[index]:
                self.focus(index)
                break
        return "break"

    def activate(self, index):
        if index >= 0 and self.actions[index]:
            self.actions[index]()

    def tick(self):
        s = self.current = snapshot(self.folder)
        elapsed = time.monotonic() - self.action_at
        if self.starting:
            if s:
                self.starting = None
            elif self.starting.poll() is not None or elapsed > 17:
                self.starting = None
                self.note("服务器启动失败，请检查目录权限后重试。")
        if self.stopping and (not s or elapsed > 12):
            self.stopping = False
            if s:
                self.note("关闭超时，请再次尝试。")
            else:
                self.note("房间已关闭，原邀请已失效。")
        status = s["status"] if s else "starting" if self.starting else "idle"
        if status != self.status:
            self.active, self.status = -1, status
            self.canvas.configure(cursor="")
        if self.expire and time.monotonic() >= self.expire:
            self.notice, self.expire = "", 0.
        stamp = (s, status, self.notice, self.stopping)
        if self.prev != stamp:
            self.draw()
            self.prev = stamp
        self.root.after(550, self.tick)

    def draw(self):
        s, status = self.current, self.status
        self.canvas.delete("all")
        self.text(PAD, 51, "外高服务器", TITLE, INK, True)
        self.campus()
        self.rect(PAD,92,W-2*PAD,146,DEEP,RADIUS)
        title, subtitle = {
            "idle": ("房间未开启", "开启公网房间后，可邀请不同网络的朋友。"),
            "starting": ("正在开启", "正在启动本机服务器…"),
            "online": ("公网房间已开启", "朋友复制邀请后，在游戏里选择「粘贴邀请加入」。"),
            "local": ("仅本机可用", "如需邀请朋友，请关闭房间后重新开启公网房间。"),
            "connecting": ("正在连接公网", "已可从本机进入，正在等待 Cloudflare 连接。"),
            "missing": ("仅本机可用", "未找到 cloudflared，请安装后重开房间。"),
            "unavailable": ("公网暂不可用", "请检查网络，关闭房间后再重新开启。")
        }.get(status, ("服务暂不可用", "请重新开启房间。"))
        self.rect(PAD+22, 118, 12, 12, MINT if status=="online" else YELLOW, 6)
        self.text(PAD+46, 124, title, LEAD, WHITE, True)
        self.rect(PAD+22,149,W-2*(PAD+22),1,"#365863")
        count = (str(s["count"]) + " / " + str(s["cap"])) if s else "—"
        values = [count, duration(s["uptime"]) if s else "—", traffic(s["tx"]) if s else "—"]
        for i, label in enumerate(("在线人数", "运行时长", "累计发送")):
            x = PAD + 22 + (139*i)
            self.text(x,174,label,SMALL,"#bbd9d9")
            self.text(x,204,values[i],LEAD,WHITE,True)
        self.text(PAD, 264, self.notice or subtitle, SMALL, SEA if self.notice else INK, bool(self.notice))
        if s:
            labels = ("复制邀请", "关闭房间")
            self.actions = [self.copy if s["invite"] and status=="online" else None, self.stop]
        else:
            labels = ("开启公网房间", "仅本机")
            self.actions = [lambda: self.start(True), lambda: self.start(False)]
        if self.stopping or self.starting:
            self.actions = [None,None]
        self.buttons = [(PAD,290,278,54),(PAD+278+GAP,290,W-PAD*2-278-GAP,54)]
        for i, b in enumerate(self.buttons):
            hot = self.active==i
            bg = (DEEP if hot else SEA) if not i else (RED if s else SEA) if hot else LINE
            fg = WHITE if not i or hot else RED if s else SEA
            if not self.actions[i]:
                fg, bg = MUTED, LINE
            self.rect(*b, bg, RADIUS)
            x,y,w,h = b
            if i and not hot:
                self.rect(x+1, y+1, w-2, h-2, WHITE, RADIUS-1)
            self.text(x+w/2,y+h/2,labels[i],BODY,fg,True,"center")
        footer = "关闭此窗口后，房间仍会运行。关服请点「关闭房间」。" if s else "公网房间使用 Cloudflare 临时隧道，重开后邀请会改变。"
        self.text(PAD, 376, footer, SMALL, MUTED)


def dashboard(folder):
    scale = display_size()
    root = tk.Tk()
    Dashboard(root, folder, scale)
    root.mainloop()
    return 0
