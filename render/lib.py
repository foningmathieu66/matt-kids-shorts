import cairo, math, sys, os, subprocess, numpy as np, soundfile as sf
FPS = 30

W, H = 1080, 1920
GROUND = 1500
FONT = "Fredoka"
WORK = os.environ.get("MATT_WORK", os.getcwd())
pi = math.pi

def hexc(h, a=1.0):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4)) + (a,)
def ease(x):  # smooth in-out
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def ease_out(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def ramp(t, a, b):
    return ease((t - a) / (b - a)) if b > a else float(t >= a)

def fs(ctx, fill, line="#4A3B35", lw=5):
    ctx.set_source_rgba(*hexc(fill)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(line, 0.55)); ctx.set_line_width(lw); ctx.stroke()
def ellipse(ctx, x, y, rx, ry, rot=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(rx, ry)
    ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * pi); ctx.restore()
def rrect(ctx, x, y, w, h, r):
    ctx.new_path()
    ctx.arc(x + w - r, y + r, r, -pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, pi / 2)
    ctx.arc(x + r, y + h - r, r, pi / 2, pi); ctx.arc(x + r, y + r, r, pi, 1.5 * pi); ctx.close_path()
def heart(ctx, x, y, s):
    ctx.new_path(); ctx.move_to(x, y + s * 0.9)
    ctx.curve_to(x - s * 1.4, y - s * 0.1, x - s * 0.6, y - s * 1.1, x, y - s * 0.35)
    ctx.curve_to(x + s * 0.6, y - s * 1.1, x + s * 1.4, y - s * 0.1, x, y + s * 0.9); ctx.close_path()
def star(ctx, x, y, r, rot=0):
    ctx.new_path()
    for i in range(10):
        a = rot - pi / 2 + i * pi / 5; rr = r if i % 2 == 0 else r * 0.45
        ctx.line_to(x + rr * math.cos(a), y + rr * math.sin(a))
    ctx.close_path()
def text(ctx, s, x, y, size, color="#3A3348", weight=cairo.FONT_WEIGHT_BOLD, align="center"):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, weight); ctx.set_font_size(size)
    e = ctx.text_extents(s)
    xx = x - e.x_advance / 2 if align == "center" else x
    ctx.move_to(xx, y); ctx.set_source_rgba(*hexc(color)); ctx.show_text(s)
    return e.x_advance
def wrap(ctx, s, size, maxw):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    words, lines, cur = s.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if ctx.text_extents(test).x_advance > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = test
    lines.append(cur); return lines

# ---------------- background ----------------
CLOUDS = [(150, 520, 1.0, 9), (700, 430, 0.8, 6), (420, 780, 0.7, 7), (950, 680, 0.9, 5)]
FLOWERS = [(int(x), int(y)) for x, y in zip(np.random.default_rng(7).uniform(30, 1050, 26), np.random.default_rng(8).uniform(1560, 1880, 26))]
def background(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc("#AEDCFA")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF4DE")[:3])
    ctx.set_source(g); ctx.paint()
    # sun (no face), soft glow
    for r, a in ((200, 0.10), (150, 0.18)):
        ctx.arc(900, 330, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.arc(900, 330, 100, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    for x0, y, s, sp in CLOUDS:
        x = (x0 + T * sp) % 1500 - 200
        ctx.set_source_rgba(1, 1, 1, 0.92)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # hills
    ctx.new_path(); ctx.move_to(0, 1330)
    ctx.curve_to(250, 1220, 450, 1250, 600, 1320); ctx.curve_to(760, 1250, 950, 1210, 1080, 1300)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#A9DCA0")); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1430)
    ctx.curve_to(300, 1380, 700, 1400, 1080, 1440); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(*hexc("#7FC97B")); ctx.fill()
    for i, (x, y) in enumerate(FLOWERS):
        c = ("#FFFFFF", "#FFD3E0", "#FFF3A0")[i % 3]
        sway = math.sin(T * 1.2 + i) * 2
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.arc(x + sway + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.arc(x + sway, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()

# ---------------- characters ----------------
SKIN, SKIN_D = "#D9A27A", "#B07A55"
def blink(T, seed=0):
    p = (T + seed) % 3.7
    return 0.12 if p < 0.14 else 1.0

def arm(ctx, sx, sy, ang, length, color, hand):
    ex = sx + math.sin(ang) * length; ey = sy + math.cos(ang) * length
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.set_source_rgba(*hexc("#4A3B35", 0.5)); ctx.set_line_width(40); ctx.stroke()
    ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.set_source_rgba(*hexc(color)); ctx.set_line_width(32); ctx.stroke()
    ctx.arc(ex, ey, 23, 0, 2 * pi); fs(ctx, hand)

def matt(ctx, x, ground, s, T, left=0.25, right=-0.25, mouth=0.0, hop=0.0, look=0.0):
    """left/right: arm angles (0 = hanging down, pi = straight up); right arm is viewer's right."""
    ctx.save(); ctx.translate(x, ground - hop); ctx.scale(s, s)
    bob = math.sin(T * 2.2) * 4
    # shadow
    ctx.save(); ctx.translate(0, hop / s); ellipse(ctx, 0, 0, 110, 18); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill(); ctx.restore()
    for sx in (-38, 38):
        ellipse(ctx, sx * 1.05, -14, 36, 17); fs(ctx, "#6B4A3A")
    for lx in (-52, 10):
        rrect(ctx, lx, -160, 42, 150, 18); fs(ctx, "#3E5F8F")
    ctx.translate(0, bob)
    # arms behind body
    arm(ctx, -78, -310, -left, 150, SKIN, SKIN)
    arm(ctx, 78, -310, right, 150, SKIN, SKIN)
    # body shirt
    rrect(ctx, -88, -345, 176, 205, 55); fs(ctx, "#2BB3A3")
    rrect(ctx, -88, -345, 176, 205, 55); ctx.save(); ctx.clip()
    ctx.rectangle(-100, -190, 200, 60); ctx.set_source_rgba(*hexc("#239C8E")); ctx.fill(); ctx.restore()
    star(ctx, 0, -258, 36, math.sin(T) * 0.05); fs(ctx, "#FFD45A", lw=4)
    # sleeves
    for sx, a in ((-78, -left), (78, right)):
        ctx.save(); ctx.translate(sx, -310); ctx.rotate(-a); ellipse(ctx, 0, 22, 32, 40); fs(ctx, "#2BB3A3"); ctx.restore()
    # neck & head
    rrect(ctx, -26, -370, 52, 40, 14); fs(ctx, SKIN_D)
    hx = look * 8
    for ex in (-132, 132):
        ctx.arc(ex + hx * 0.5, -470, 27, 0, 2 * pi); fs(ctx, SKIN)
    ctx.arc(hx * 0.3, -470, 135, 0, 2 * pi); fs(ctx, SKIN)
    # hair: soft curls on top
    ctx.save(); ctx.arc(hx * 0.3, -470, 137, 0, 2 * pi); ctx.clip()
    ctx.new_path(); ctx.rectangle(-150, -640, 300, 110); ctx.set_source_rgba(*hexc("#3B2A20")); ctx.fill()
    for i in range(8):
        ctx.arc(-120 + i * 34 + hx * 0.3, -528 + (i % 2) * 8, 26, 0, 2 * pi); ctx.fill()
    ctx.restore()
    for i in range(9):
        a = pi * 1.07 + i * pi * 0.86 / 8
        ctx.arc(hx * 0.3 + 128 * math.cos(a), -470 + 128 * math.sin(a), 36, 0, 2 * pi)
        ctx.set_source_rgba(*hexc("#3B2A20")); ctx.fill()
    # face
    b = blink(T)
    for ex in (-48, 48):
        ellipse(ctx, ex + hx, -468, 19, 25 * b); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()
        if b > 0.5:
            ctx.arc(ex + hx - 6, -478, 7, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.arc(ex + hx, -500, 26, pi * 1.2, pi * 1.8); ctx.set_source_rgba(*hexc("#3B2A20")); ctx.set_line_width(7); ctx.stroke()
    for ex in (-88, 88):
        ctx.arc(ex + hx, -425, 22, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F28C9B", 0.45)); ctx.fill()
    ctx.arc(hx, -440, 10, pi * 0.15, pi * 0.85); ctx.set_source_rgba(*hexc(SKIN_D)); ctx.set_line_width(6); ctx.stroke()
    if mouth > 0.06:
        def dmouth():
            ctx.save(); ctx.translate(hx, -428); ctx.scale(1, 0.45 + 0.75 * mouth)
            ctx.new_path(); ctx.move_to(-36, 0); ctx.curve_to(-36, 0, 0, 4, 36, 0)
            ctx.arc(0, 0, 36, 0, pi); ctx.close_path(); ctx.restore()
        dmouth(); ctx.set_source_rgba(*hexc("#8A3B3B")); ctx.fill()
        ctx.save(); dmouth(); ctx.clip()
        ellipse(ctx, hx, -428 + 30 + 12 * mouth, 24, 14); ctx.set_source_rgba(*hexc("#F08A8A")); ctx.fill()
        ctx.rectangle(hx - 30, -432, 60, 9); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); ctx.restore()
        dmouth(); ctx.set_source_rgba(*hexc("#7A3A33")); ctx.set_line_width(5); ctx.stroke()
    else:
        ctx.new_path(); ctx.arc(hx, -440, 40, pi * 0.2, pi * 0.8)
        ctx.set_source_rgba(*hexc("#7A3A33")); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()

def bunny(ctx, x, ground, s, T, wave=None, hop=0.0, flip=False):
    ctx.save(); ctx.translate(x, ground - hop); ctx.scale(-s if flip else s, s)
    bob = math.sin(T * 2.2 + 1.3) * 4
    ctx.save(); ctx.translate(0, hop / s); ellipse(ctx, 0, 0, 100, 16); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill(); ctx.restore()
    WHITE, LINE, PINK = "#FBF8F4", "#9C8E86", "#F6B8C6"
    for fx in (-40, 40):
        ellipse(ctx, fx, -14, 40, 17); fs(ctx, WHITE, LINE)
    ctx.translate(0, bob)
    ellipse(ctx, 0, -135, 95, 112); fs(ctx, WHITE, LINE)
    ellipse(ctx, 0, -118, 56, 70); ctx.set_source_rgba(*hexc("#FDEBEF")); ctx.fill()
    # arms
    ellipse(ctx, -82, -150, 22, 38, 0.4); fs(ctx, WHITE, LINE)
    if wave is None:
        ellipse(ctx, 82, -150, 22, 38, -0.4); fs(ctx, WHITE, LINE)
    else:
        ctx.save(); ctx.translate(78, -185); ctx.rotate(-wave); ellipse(ctx, 0, 38, 22, 40); fs(ctx, WHITE, LINE); ctx.restore()
    # ears
    sway = math.sin(T * 1.6) * 0.06
    for ex, r in ((-42, -0.14), (42, 0.14)):
        ellipse(ctx, ex, -455, 30, 92, r + sway); fs(ctx, WHITE, LINE)
        ellipse(ctx, ex, -450, 14, 64, r + sway); ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
    ctx.arc(0, -300, 98, 0, 2 * pi); fs(ctx, WHITE, LINE)
    b = blink(T, 1.1)
    for ex in (-36, 36):
        ellipse(ctx, ex, -308, 13, 17 * b); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()
        if b > 0.5:
            ctx.arc(ex - 4, -315, 5, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        ctx.arc(ex * 1.75, -278, 16, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F28C9B", 0.45)); ctx.fill()
    ellipse(ctx, 0, -280, 11, 8); ctx.set_source_rgba(*hexc("#F08AA0")); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc("#7A5A55")); ctx.set_line_width(5)
    ctx.new_path(); ctx.arc(-12, -268, 12, pi * 0.1, pi * 0.9); ctx.stroke()
    ctx.new_path(); ctx.arc(12, -268, 12, pi * 0.1, pi * 0.9); ctx.stroke()
    ctx.restore()

def ball(ctx, x, y, r, rot):
    ctx.arc(x, y, r, 0, 2 * pi); fs(ctx, "#E8504A")
    ctx.save(); ctx.arc(x, y, r, 0, 2 * pi); ctx.clip(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(r * 0.28)
    ctx.new_path(); ctx.arc(0, r * 1.25, r * 1.15, pi * 1.1, pi * 1.9); ctx.stroke(); ctx.restore()
    ctx.arc(x - r * 0.35, y - r * 0.4, r * 0.18, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

def block(ctx, x, y, size, color, letter, alpha=1.0):
    ctx.push_group()
    rrect(ctx, x - size / 2, y - size, size, size, 18); fs(ctx, color)
    text(ctx, letter, x, y - size * 0.28, size * 0.55, "#FFFFFF")
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

def bubble(ctx, x, y, label, k, tail=-1, color="#FFFFFF", tcol="#3A3348"):
    if k <= 0: return
    sc = 0.6 + 0.4 * ease_out(k)
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(60)
    w = ctx.text_extents(label).x_advance + 70; h = 110
    ctx.push_group()
    rrect(ctx, -w / 2, -h / 2, w, h, 50)
    ctx.move_to(tail * 20, h / 2 - 4); ctx.line_to(tail * 45, h / 2 + 40); ctx.line_to(tail * -10 + 0, h / 2 - 4); ctx.close_path()
    fs(ctx, color)
    rrect(ctx, -w / 2 + 3, -h / 2 + 3, w - 6, h - 6, 47); ctx.set_source_rgba(*hexc(color)); ctx.fill()
    text(ctx, label, 0, 21, 60, tcol)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(ease(k * 1.5)); ctx.restore()

def floating_hearts(ctx, T, t0, cx, cy, n=5, life=3.0):
    if T < t0: return
    for i in range(n):
        tt = (T - t0 - i * 0.35)
        if tt < 0 or tt > life: continue
        p = tt / life
        x = cx + (i - n / 2) * 55 + math.sin(tt * 2 + i) * 15
        y = cy - p * 260
        a = math.sin(p * pi)
        heart(ctx, x, y, 26 + (i % 2) * 8)
        ctx.set_source_rgba(*hexc(("#FF8FA8", "#FFB3C6", "#FF7A9A")[i % 3], 0.9 * a)); ctx.fill()

def title(ctx, label, t, color):
    k = ease_out((t - 0.1) / 0.6)
    if k <= 0: return
    ctx.save(); ctx.translate(540, 270); s = 0.85 + 0.15 * k; ctx.scale(s, s)
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(86)
    w = max(ctx.text_extents(label).x_advance + 110, 420)
    ctx.push_group()
    rrect(ctx, -w / 2, -78, w, 156, 78); ctx.set_source_rgba(1, 1, 1, 0.93); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(color)); ctx.set_line_width(8); ctx.stroke()
    text(ctx, label, 0, 30, 86, color)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k); ctx.restore()

def caption(ctx, sc, t):
    for l in sc["lines"]:
        a = min(ramp(t, l["start"] - 0.15, l["start"] + 0.1), 1 - ramp(t, l["end"] + 0.25, l["end"] + 0.45))
        if a <= 0: continue
        lines = wrap(ctx, l["text"], 50, 860)
        h = 70 * len(lines) + 40
        ctx.push_group()
        rrect(ctx, 80, 400, 920, h, 36); ctx.set_source_rgba(1, 1, 1, 0.86); ctx.fill()
        for i, s in enumerate(lines):
            text(ctx, s, 540, 400 + 20 + 52 + i * 70, 50, "#3A3348")
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a)

# mouth envelopes for Matt's own lines
ENV = {}
def mouth_at(sc, t):
    for l in sc["lines"]:
        if l["voice"] != "am_michael": continue
        if l["start"] <= t <= l["end"]:
            if l["file"] not in ENV:
                a, sr = sf.read(os.path.join(WORK, l["file"]))
                hop = sr // FPS
                e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
                ENV[l["file"]] = np.clip(e / (np.percentile(e, 90) + 1e-6), 0, 1)
            e = ENV[l["file"]]; i = int((t - l["start"]) * FPS)
            return float(e[min(i, len(e) - 1)])
    return 0.0

def wave_angle(T, speed=1.0):
    return pi * 0.82 + 0.28 * math.sin(T * 2 * pi * speed)

