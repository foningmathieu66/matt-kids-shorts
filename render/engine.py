import os, sys, subprocess, cairo
from lib import *
from episode import draw_scene
from timeline import SCENES, FPS, XF
OUT = os.path.join(WORK, "out")

def frame_surface(sc, t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf); draw_scene(ctx, sc, t)
    return surf

def render_scene(idx):
    sc = SCENES[idx]
    prev = SCENES[idx - 1] if idx > 0 else None
    prev_last = frame_surface(prev, prev["dur"] - 1 / FPS) if prev else None
    tmp = os.path.join(OUT, f"scene{idx + 1}.tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for f in range(sc["nframes"]):
        t = f / FPS
        surf = frame_surface(sc, t)
        ctx = cairo.Context(surf)
        if prev_last is not None and t < XF:
            ctx.set_source_surface(prev_last); ctx.paint_with_alpha(1 - ease(t / XF))
        if idx == 0 and t < 0.6:   # fade in from white at the start
            ctx.set_source_rgba(1, 1, 1, 1 - ease(t / 0.6)); ctx.paint()
        if idx == len(SCENES) - 1 and t > sc["dur"] - 0.8:
            ctx.set_source_rgba(1, 1, 1, ease((t - (sc["dur"] - 0.8)) / 0.8)); ctx.paint()
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    if p.returncode == 0:
        os.rename(tmp, tmp.replace(".tmp", ""))
    return p.returncode

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1] == "stills":
        for idx, sc in enumerate(SCENES):
            for frac in (0.35, 0.8):
                t = sc["dur"] * frac
                frame_surface(sc, t).write_to_png(os.path.join(OUT, f"still_s{idx + 1}_{t:.1f}.png"))
    else:
        for i in map(int, sys.argv[1:]):
            print("scene", i + 1, render_scene(i))
