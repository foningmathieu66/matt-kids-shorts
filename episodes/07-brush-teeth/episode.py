"""Episode 7: Brushing Teeth with Matt — a brushing chant with actions."""
from lib import *

TITLE = "Brushing Teeth with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format: an original rhythmic chant with actions to copy (clap, wiggle, jump).
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi there! Let's brush our teeth, and say a brushing chant!"),
    (1, N, "Bunny has her toothbrush, too!"),
    (2, N, "The moon is up. It's almost bedtime."),
    (2, M, "Before bed, I brush my teeth!"),
    (2, N, "We brush our teeth in the morning,|and at night."),
    (3, N, "To brush, we need three things."),
    (3, N, "A toothbrush,|toothpaste,|and a cup of water."),
    (3, M, "I'm ready!"),
    (4, N, "We use just a tiny dot of toothpaste."),
    (4, M, "Squeeze, squeeze. Just a little!"),
    (4, N, "Can you make a tiny dot|with your fingers?"),
    (5, N, "Great job! Here is our brushing chant."),
    (5, M, "Swish, swish,|up and down!|Little circles,|round and round!"),
    (5, N, "Can you clap,|and say it too?"),
    (6, N, "Let's say it together!"),
    (6, M, "Swish, swish,|up and down!|Little circles,|round and round!"),
    (6, N, "Great clapping, friends!"),
    (7, N, "Next, we brush every tooth."),
    (7, M, "Top teeth,|bottom teeth,|front and back!|Brush them all,|then smile like that!"),
    (7, N, "Now wiggle your arm,|like a toothbrush!"),
    (8, N, "Now, let's brush and count to five."),
    (8, M, "One,|two,|three,|four,|five!"),
    (8, N, "Super brushing!"),
    (9, N, "Then we spit,|and rinse with water."),
    (9, M, "Spit and rinse,|a splash, a smile!|Shiny teeth|for a long, long while!"),
    (9, N, "Jump up high|for shiny teeth!"),
    (10, N, "Bunny wants shiny teeth, too!"),
    (10, M, "Let's help Bunny!"),
    (10, N, "What comes first?|Toothpaste,|or rinse?"),
    (11, N, "Toothpaste comes first!|Then brush,|spit,|and rinse!"),
    (11, N, "Bunny's teeth are shiny!"),
    (11, M, "Hooray, Bunny!"),
    (12, N, "Let's remember!|A tiny dot,|brush up and down,|spit,|and rinse!"),
    (12, N, "We brush in the morning,|and at night."),
    (12, M, "Shiny teeth, happy smile!"),
    (13, N, "Thank you for brushing with Matt and Bunny!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

MINT = "#2FB39B"
BLUE = "#3D8BD9"
PURP = "#8E6BD1"
PINK = "#D9517C"
ORNG = "#E0742A"
GOLD = "#E8A317"
YT = "#D9517C"     # your turn

BMX, BMS = 290, 0.85     # Matt in the bathroom
BBX, BBS = 880, 0.62     # Bunny in the bathroom
IX, IY, IR = 610, 830, 165   # close-up circle of teeth

# ---------------- small helpers ----------------
def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

def lend(sc, li):
    l = sc["lines"][li]; return l["start"] + l["dur"]

def kfrom(t, t0, d=0.45):
    return ease_out((t - t0) / d) if t >= t0 else 0.0

def pop(ctx, x, y, k, s, draw, alpha=1.0):
    if k <= 0 or alpha <= 0: return
    sc = s * (0.55 + 0.45 * ease_out(k))
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group(); draw(ctx); ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(1, k * 1.6) * alpha); ctx.restore()

def pulse(t, a, b):
    if a <= t < b:
        return 1 + 0.08 * math.sin(2 * pi * 1.0 * (t - a)) * ramp(t, a, a + 0.3)
    return 1.0

def glow(ctx, x, y, r, col, t, a, b):
    if not (a <= t < b): return
    k = ramp(t, a, a + 0.4) * (1 - ramp(t, b - 0.3, b))
    for rr, al in ((1.35, 0.16), (1.15, 0.22)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(2 * pi * (t - a))), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col, al * k)); ctx.fill()

def sparkles(ctx, T, t0, cx, cy, spread=150, n=6, life=2.4):
    if T < t0: return
    for i in range(n):
        tt = T - t0 - i * 0.15
        if tt < 0 or tt > life: continue
        p = tt / life
        a = i * 2 * pi / n + 0.3
        x = cx + math.cos(a) * spread * (0.6 + 0.5 * p); y = cy + math.sin(a) * spread * (0.6 + 0.5 * p) - p * 40
        star(ctx, x, y, 16 + (i % 2) * 6, T + i)
        ctx.set_source_rgba(*hexc(("#FFD45A", "#FFB3C6", "#9FD8FF")[i % 3], 0.9 * math.sin(p * pi))); ctx.fill()

def hop_at(t, t0, amp=18, dur=1.6):
    if t < t0 or t > t0 + dur: return 0.0
    return abs(math.sin((t - t0) * pi / 0.5)) * amp * (1 - ramp(t, t0 + dur - 0.3, t0 + dur))

def matt_hand(x, s, T, ang, hop=0.0, side=1):
    bob = math.sin(T * 2.2) * 4
    return x + side * (78 + math.sin(ang) * 150) * s, GROUND - hop + (-310 + bob + math.cos(ang) * 150) * s

def matt_mouth(x, s, T, hop=0.0):
    bob = math.sin(T * 2.2) * 4
    return x, GROUND - hop + (-428 + bob) * s

def bub(ctx, x, y, label, t, a, b, tail=-1, color="#FFFFFF", tcol="#3A3348"):
    if t < a or t > b + 0.4: return
    k = ramp(t, a, a + 0.5); out = 1 - ramp(t, b, b + 0.4)
    ctx.push_group(); bubble(ctx, x, y, label, k, tail, color, tcol); ctx.pop_group_to_source(); ctx.paint_with_alpha(out)

def title2(ctx, t, a_label, a_col, b_label, b_col, t_switch):
    if t < t_switch:
        ctx.push_group(); title(ctx, a_label, t, a_col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, t_switch - 0.4, t_switch))
    else:
        title(ctx, b_label, t - t_switch + 0.1, b_col)

def poly(ctx, pts):
    ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.close_path()

def shine(ctx, x, y, rx, ry):
    ellipse(ctx, x, y, rx, ry, 0.5); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()

def draw_at(ctx, x, y, f, s=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.push_group(); f(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha); ctx.restore()

def fit_text(ctx, s, x, y, size, maxw, col):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    if w > maxw: size = size * maxw / w
    text(ctx, s, x, y, size, col)

def one_bubble(ctx, x, y, r, a=1.0):
    if r <= 0.5 or a <= 0: return
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi)
    ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#7FD3C6", 0.9 * a)); ctx.set_line_width(max(2, r * 0.14)); ctx.stroke()
    ctx.new_path(); ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.22, 0, 2 * pi)
    ctx.set_source_rgba(1, 1, 1, 0.95 * a); ctx.fill()

def foam(ctx, T, cx, cy, n, k, spread=50, seed=0, size=1.0, a=1.0):
    if k <= 0 or a <= 0: return
    for i in range(n):
        ki = max(0.0, min(1.0, k * n - i * 0.7))
        if ki <= 0: continue
        ang = i * 2.39996 + seed
        rr = spread * (0.25 + 0.75 * ((i * 0.618) % 1))
        x = cx + math.cos(ang + math.sin(T * 0.6 + i) * 0.15) * rr
        y = cy + math.sin(ang) * rr * 0.6 + math.sin(T * 1.5 + i) * 3
        one_bubble(ctx, x, y, (7 + (i % 4) * 4) * size * ease_out(ki), a)

def rising_bubbles(ctx, T, n=12, y0=650, y1=1300, a=0.85, speed=0.10, x0=80, xw=860):
    for i in range(n):
        p = (T * speed + i / n) % 1
        x = x0 + (i * 83) % xw + math.sin(T + i) * 20
        y = y1 - p * (y1 - y0)
        one_bubble(ctx, x, y, 14 + (i % 3) * 8, a * math.sin(p * pi))

def twinkle_stars(ctx, T, pts, col="#FFF3B0", size=1.0, a=1.0):
    for i, (x, y) in enumerate(pts):
        k = 0.55 + 0.45 * math.sin(T * 1.7 + i * 1.9)
        star(ctx, x, y, (9 + (i % 3) * 4) * size, i * 0.4)
        ctx.set_source_rgba(*hexc(col, k * a)); ctx.fill()

# ---------------- props ----------------
def toothbrush(ctx, col=BLUE, paste=0.0, dot=0.0):
    """Head centre at the origin, bristles up, handle to the right."""
    rrect(ctx, 34, -11, 200, 24, 12); fs(ctx, col, lw=4)
    rrect(ctx, 120, -6, 90, 14, 7); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    rrect(ctx, -54, -12, 100, 26, 12); fs(ctx, col, lw=4)
    for i in range(7):
        rrect(ctx, -48 + i * 13, -42, 10, 32, 4); fs(ctx, "#FFFFFF", "#7C93A6", 2)
        rrect(ctx, -48 + i * 13, -42, 10, 9, 4); ctx.set_source_rgba(*hexc("#9FD8FF")); ctx.fill()
    if paste > 0:
        n = max(1, int(6 * paste))
        for i in range(n):
            x = -40 + i * 15
            ctx.new_path(); ctx.arc(x, -52 - 4 * math.sin(i * 1.3), 12, 0, 2 * pi); fs(ctx, "#FFFFFF", "#7FD3C6", 3)
        for i in range(n):
            x = -40 + i * 15
            ctx.new_path(); ctx.arc(x, -52 - 4 * math.sin(i * 1.3), 5, 0, 2 * pi); ctx.set_source_rgba(*hexc("#7FD3C6")); ctx.fill()
    if dot > 0:
        ctx.new_path(); ctx.arc(-4, -52, 13 * dot, 0, 2 * pi); fs(ctx, "#E9FBF6", "#2FB39B", 3)
        ctx.new_path(); ctx.arc(-4, -52, 6 * dot, 0, 2 * pi); ctx.set_source_rgba(*hexc("#7FD3C6")); ctx.fill()

def tube(ctx, squeeze=0.0):
    """Toothpaste tube lying sideways, cap to the left; origin at its middle."""
    sq = squeeze * 10
    poly(ctx, [(70, -38 + sq), (90, -44), (90, 44), (70, 38 - sq)]); fs(ctx, "#FFFFFF", lw=4)
    ctx.new_path(); ctx.move_to(-60, -30)
    ctx.curve_to(0, -36 + sq, 40, -40 + sq, 70, -38 + sq); ctx.line_to(70, 38 - sq)
    ctx.curve_to(40, 40 - sq, 0, 36 - sq, -60, 30); ctx.close_path(); fs(ctx, "#FFFFFF", lw=4)
    ctx.rectangle(-40, -10, 100, 20); ctx.set_source_rgba(*hexc(MINT, 0.9)); ctx.fill()
    for x in (-20, 10, 40):
        ctx.new_path(); ctx.arc(x, 0, 5, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    rrect(ctx, -92, -20, 34, 40, 8); fs(ctx, "#7FD3C6", lw=4)

def cup(ctx, col="#FFC94D"):
    """Cup on a counter: origin bottom centre."""
    poly(ctx, [(-48, -120), (48, -120), (38, 0), (-38, 0)]); fs(ctx, col, lw=5)
    ctx.save(); poly(ctx, [(-48, -120), (48, -120), (38, 0), (-38, 0)]); ctx.clip()
    ctx.rectangle(-60, -70, 120, 12); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill(); ctx.restore()
    ellipse(ctx, 0, -120, 48, 10); fs(ctx, "#9FD8FF", lw=4)

def drop_path(ctx, s=1.0):
    ctx.new_path(); ctx.move_to(0, -46 * s)
    ctx.curve_to(18 * s, -20 * s, 34 * s, 0, 34 * s, 14 * s)
    ctx.arc(0, 14 * s, 34 * s, 0, pi)
    ctx.curve_to(-34 * s, 0, -18 * s, -20 * s, 0, -46 * s); ctx.close_path()

def moon(ctx, x, y, r, sky="#2E3A78"):
    ctx.new_path(); ctx.arc(x, y, r * 1.5, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF3B0", 0.15)); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF1A8")); ctx.fill()
    ctx.new_path(); ctx.arc(x + r * 0.45, y - r * 0.2, r * 0.85, 0, 2 * pi); ctx.set_source_rgba(*hexc(sky)); ctx.fill()

def sun_icon(ctx):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(8):
        a = i * pi / 4
        ctx.new_path(); ctx.move_to(44 * math.cos(a), 44 * math.sin(a)); ctx.line_to(60 * math.cos(a), 60 * math.sin(a))
        ctx.set_source_rgba(*hexc("#F7B733")); ctx.set_line_width(9); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, 36, 0, 2 * pi); fs(ctx, "#FFD95A", lw=4)

def moon_icon(ctx):
    ctx.new_path(); ctx.arc(0, 0, 52, 0, 2 * pi); ctx.set_source_rgba(*hexc("#3F4C93")); ctx.fill()
    moon(ctx, -6, 2, 34, "#3F4C93")
    for x, y in ((26, -30), (32, 22)):
        star(ctx, x, y, 8); ctx.set_source_rgba(*hexc("#FFF3B0")); ctx.fill()

def tooth_icon(ctx, s=1.0, col="#FFFFFF"):
    ctx.save(); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-40, -30)
    ctx.curve_to(-40, -62, -10, -58, 0, -46); ctx.curve_to(10, -58, 40, -62, 40, -30)
    ctx.curve_to(40, 0, 30, 10, 26, 40); ctx.curve_to(22, 62, 8, 60, 6, 34)
    ctx.curve_to(4, 20, -4, 20, -6, 34); ctx.curve_to(-8, 60, -22, 62, -26, 40)
    ctx.curve_to(-30, 10, -40, 0, -40, -30); ctx.close_path(); fs(ctx, col, "#7C93A6", 4)
    shine(ctx, -20, -30, 6, 12)
    ctx.restore()

def icon_brush(ctx):
    ctx.save(); ctx.rotate(-0.5); ctx.scale(0.42, 0.42); ctx.translate(-80, 30); toothbrush(ctx, BLUE, paste=1.0); ctx.restore()
def icon_paste(ctx):
    ctx.save(); ctx.rotate(-0.25); ctx.scale(0.62, 0.62); tube(ctx); ctx.restore()
def icon_cup(ctx):
    ctx.save(); ctx.translate(0, 48); ctx.scale(0.72, 0.72); cup(ctx); ctx.restore()
def icon_dot(ctx):
    ctx.save(); ctx.scale(0.42, 0.42); ctx.translate(-50, 60); toothbrush(ctx, BLUE, dot=1.4); ctx.restore()
def icon_updown(ctx):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(*hexc(BLUE)); ctx.set_line_width(12)
    ctx.new_path(); ctx.move_to(0, -44); ctx.line_to(0, 44); ctx.stroke()
    for d in (-1, 1):
        ctx.new_path(); ctx.move_to(-20, d * 24); ctx.line_to(0, d * 46); ctx.line_to(20, d * 24); ctx.stroke()
    tooth_icon(ctx, 0.45); ctx.save(); ctx.restore()
def icon_spit(ctx):
    ctx.save(); ctx.translate(0, 0)
    for x, y, s in ((-30, -4, 0.5), (0, 16, 0.58), (30, -4, 0.5)):
        ctx.save(); ctx.translate(x, y); drop_path(ctx, s); fs(ctx, "#7FD3C6", lw=3); ctx.restore()
    ctx.restore()
def icon_rinse(ctx):
    ctx.save(); ctx.translate(0, 48); ctx.scale(0.62, 0.62); cup(ctx, "#9FD8FF"); ctx.restore()
    ctx.save(); ctx.translate(40, -30); drop_path(ctx, 0.35); fs(ctx, "#5DB8F0", lw=3); ctx.restore()

def card(words, col, icon_fn, w=260, h=230, fsize=52):
    def d(ctx):
        rrect(ctx, -w / 2, -h / 2, w, h, 34); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.stroke()
        ctx.save(); ctx.translate(0, -h / 2 + 78); icon_fn(ctx); ctx.restore()
        fit_text(ctx, words, 0, h / 2 - 28, fsize, w - 36, col)
    return d

BRUSH = ("toothbrush", BLUE, icon_brush)
PASTE = ("toothpaste", MINT, icon_paste)
CUP = ("water", GOLD, icon_cup)
DOT = ("tiny dot", MINT, icon_dot)
UPDN = ("brush", BLUE, icon_updown)
SPIT = ("spit", PURP, icon_spit)
RINSE = ("rinse", ORNG, icon_rinse)
MORN = ("morning", GOLD, sun_icon)
NIGHT = ("night", PURP, moon_icon)

# action badges
def clap_icon(ctx, k=1.0):
    """Two mittens meeting, with a little burst."""
    gap = 14 * (1 - k)
    for side in (-1, 1):
        ctx.save(); ctx.translate(side * (26 + gap), 0); ctx.rotate(side * 0.35)
        ellipse(ctx, 0, 0, 26, 44); fs(ctx, SKIN, SKIN_D, 4)
        ellipse(ctx, side * 22, 14, 10, 18, side * 0.6); fs(ctx, SKIN, SKIN_D, 4)
        ctx.restore()
    if k > 0.5:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(GOLD)); ctx.set_line_width(7)
        for a in (-2.2, -1.57, -0.94):
            ctx.new_path(); ctx.move_to(62 * math.cos(a), -10 + 62 * math.sin(a)); ctx.line_to(82 * math.cos(a), -10 + 82 * math.sin(a)); ctx.stroke()

def action_badge(ctx, x, y, label, col, k, draw_icon, wob=0.0):
    if k <= 0: return
    def d(c):
        rrect(c, -120, -120, 240, 240, 60); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(col)); c.set_line_width(9); c.stroke()
        c.save(); c.translate(0, -24); c.rotate(wob); draw_icon(c); c.restore()
        fit_text(c, label, 0, 92, 46, 210, col)
    pop(ctx, x, y, k, 1.0, d)

def wiggle_icon(ctx):
    ctx.save(); ctx.rotate(-0.6); ctx.scale(0.42, 0.42); ctx.translate(-60, 40); toothbrush(ctx, PINK); ctx.restore()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(PINK, 0.7)); ctx.set_line_width(6)
    for d in (-1, 1):
        ctx.new_path(); ctx.arc(-10, 0, 70, pi + d * 0.5 - 0.25, pi + d * 0.5 + 0.25); ctx.stroke()

def jump_icon(ctx):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(*hexc(ORNG)); ctx.set_line_width(14)
    ctx.new_path(); ctx.move_to(0, 50); ctx.line_to(0, -40); ctx.stroke()
    ctx.new_path(); ctx.move_to(-30, -12); ctx.line_to(0, -46); ctx.line_to(30, -12); ctx.stroke()
    star(ctx, 40, -40, 16); ctx.set_source_rgba(*hexc("#FFD45A")); ctx.fill()

def dot_icon(ctx):
    for side in (-1, 1):
        ctx.save(); ctx.translate(side * 30, 10); ctx.rotate(side * 0.5)
        rrect(ctx, -13, -60, 26, 70, 13); fs(ctx, SKIN, SKIN_D, 4); ctx.restore()
    ctx.new_path(); ctx.arc(0, -50, 12, 0, 2 * pi); fs(ctx, "#E9FBF6", MINT, 3)

# ---------------- teeth close-up ----------------
TX = [-100, -60, -20, 20, 60, 100]
def teeth_view(ctx, T, brush=0.0, bx=0.0, by=0.0, part=None, pk=0.0, bub=0.0, shinek=0.0, circles=0.0, paste_dot=0.0):
    # soft gums
    for gy in (-95, 95):
        rrect(ctx, -140, gy - 30, 280, 60, 30); fs(ctx, "#F7B7C3", "#D98A9A", 4)
    if part and pk > 0:
        zones = {"top": [(x, -50) for x in TX], "bottom": [(x, 50) for x in TX],
                 "front": [(x, y) for x in (-20, 20) for y in (-50, 50)],
                 "back": [(x, y) for x in (-100, 100) for y in (-50, 50)]}[part]
        for x, y in zones:
            ctx.new_path(); ctx.arc(x, y, 34 * (1 + 0.05 * math.sin(T * 6)), 0, 2 * pi)
            ctx.set_source_rgba(*hexc("#FFE066", 0.55 * pk)); ctx.fill()
    for x in TX:
        rrect(ctx, x - 17, -82, 34, 58, 14); fs(ctx, "#FFFFFF", "#9AA9B8", 3)
        rrect(ctx, x - 17, 24, 34, 58, 14); fs(ctx, "#FFFFFF", "#9AA9B8", 3)
        ellipse(ctx, x - 7, -62, 4, 9); ctx.set_source_rgba(*hexc("#DDEFFF")); ctx.fill()
    foam(ctx, T, bx, by, 14, bub, spread=70, seed=0.4, size=1.0)
    if circles > 0:
        ctx.set_source_rgba(*hexc(BLUE, 0.6 * circles)); ctx.set_line_width(5)
        ctx.new_path(); ctx.arc(bx, by, 26, T * 5, T * 5 + 4.4); ctx.stroke()
    if brush > 0:
        ctx.push_group()
        ctx.save(); ctx.translate(bx, by + 8); ctx.scale(0.75, 0.75); toothbrush(ctx, BLUE, paste=0, dot=paste_dot); ctx.restore()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(brush)
    if shinek > 0:
        for i, (x, y) in enumerate(((-110, -120), (90, -130), (-30, 130), (120, 120), (10, -140))):
            star(ctx, x, y, 16 + 6 * (i % 2), T + i)
            ctx.set_source_rgba(*hexc("#FFD45A", shinek * (0.6 + 0.4 * math.sin(T * 4 + i)))); ctx.fill()

def inset(ctx, k, draw, col=BLUE, x=IX, y=IY, r=IR):
    if k <= 0: return
    s = 0.6 + 0.4 * ease_out(k)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF6F8")); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.arc(0, 0, r - 6, 0, 2 * pi); ctx.clip(); draw(ctx); ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(10); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

# ---------------- characters holding toothbrushes ----------------
BRUSH_ANG = 2.45
def matt_brushing(ctx, x, s, T, mo, k=1.0, hop=0.0, col=BLUE, scrub=1.0, cupk=0.0, left=0.25):
    """Matt raises his right arm and brushes; k blends from arm-down to brushing."""
    ang = 0.25 + (BRUSH_ANG - 0.25) * k + 0.08 * math.sin(T * 2 * pi * 2.0) * scrub * k
    matt(ctx, x, GROUND, s, T, left=left, right=ang, mouth=max(mo, 0.45 * k), hop=hop)
    hx, hy = matt_hand(x, s, T, ang, hop)
    if k <= 0.02: return hx, hy
    mx, my = matt_mouth(x, s, T, hop)
    wig = 7 * math.sin(T * 2 * pi * 2.0) * scrub
    tx, ty = mx + 30 * s, my + wig * s
    tx = hx + (tx - hx) * k; ty = hy + (ty - hy) * k
    a = math.atan2(hy - ty, hx - tx)
    ctx.save(); ctx.translate(tx, ty); ctx.rotate(a); ctx.scale(-0.62 * s, 0.62 * s); ctx.rotate(pi)
    toothbrush(ctx, col); ctx.restore()
    ctx.new_path(); ctx.arc(hx, hy, 23 * s, 0, 2 * pi); fs(ctx, SKIN)
    if cupk > 0: pass
    return hx, hy

def bunny_brushing(ctx, x, s, T, k=1.0, hop=0.0, col=PINK, scrub=1.0):
    w = 0.3 + (2.15 - 0.3) * k + 0.1 * math.sin(T * 2 * pi * 2.0) * scrub * k
    bunny(ctx, x, GROUND, s, T, wave=w if k > 0.02 else None, hop=hop)
    if k <= 0.02: return
    bob = math.sin(T * 2.2 + 1.3) * 4
    px = x + (78 + 70 * math.sin(w)) * s; py = GROUND - hop + (-185 + bob + 70 * math.cos(w)) * s
    mx, my = x + 22 * s, GROUND - hop + (-268 + bob) * s
    a = math.atan2(py - my, px - mx)
    ctx.save(); ctx.translate(mx, my); ctx.rotate(a); ctx.scale(0.5 * s, -0.5 * s)
    ctx.push_group(); toothbrush(ctx, col); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 2)); ctx.restore()
    ellipse(ctx, px, py, 20 * s, 20 * s); fs(ctx, "#FBF8F4", "#9C8E86")

# ---------------- settings ----------------
BATH_STARS = [(745, 690), (880, 700), (790, 800), (900, 830), (760, 860)]
def night_bathroom(ctx, T, cupk=1.0, brushes=True, tubek=1.0, tube_sq=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1450)
    g.add_color_stop_rgb(0, *hexc("#D9CFF6")[:3]); g.add_color_stop_rgb(1, *hexc("#EEE8FC")[:3])
    ctx.set_source(g); ctx.rectangle(0, 0, W, 1460); ctx.fill()
    # wallpaper dots
    for i in range(40):
        x = (i * 137) % 1080; y = 640 + (i * 211) % 800
        ctx.new_path(); ctx.arc(x, y, 7, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    # floor
    ctx.rectangle(0, 1440, W, H - 1440); ctx.set_source_rgba(*hexc("#E9C9A2")); ctx.fill()
    for y in (1530, 1640, 1760):
        ctx.rectangle(0, y, W, 5); ctx.set_source_rgba(*hexc("#D4AE84")); ctx.fill()
    ctx.rectangle(0, 1432, W, 16); ctx.set_source_rgba(*hexc("#FFFFFF", 0.8)); ctx.fill()
    # round window with the night sky
    wx, wy, wr = 830, 770, 125
    ctx.new_path(); ctx.arc(wx, wy, wr, 0, 2 * pi)
    sg = cairo.LinearGradient(0, wy - wr, 0, wy + wr)
    sg.add_color_stop_rgb(0, *hexc("#2E3A78")[:3]); sg.add_color_stop_rgb(1, *hexc("#4B5BA6")[:3])
    ctx.set_source(sg); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.arc(wx, wy, wr, 0, 2 * pi); ctx.clip()
    moon(ctx, wx + 35, wy - 30, 40, "#34418A")
    twinkle_stars(ctx, T, BATH_STARS, size=0.8)
    ctx.restore()
    ctx.new_path(); ctx.arc(wx, wy, wr, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(18); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(8)
    ctx.new_path(); ctx.move_to(wx - wr, wy); ctx.line_to(wx + wr, wy); ctx.stroke()
    ctx.new_path(); ctx.move_to(wx, wy - wr); ctx.line_to(wx, wy + wr); ctx.stroke()
    # mirror
    rrect(ctx, 400, 700, 250, 300, 120); fs(ctx, "#DFF3FB", "#9C8E86", 8)
    for (a, b) in (((440, 820), (520, 740)), ((450, 880), (560, 770))):
        ctx.new_path(); ctx.move_to(*a); ctx.line_to(*b); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(12); ctx.stroke()
    # counter and cabinet
    rrect(ctx, 360, 1270, 470, 180, 20); fs(ctx, "#B9D9F2", "#7C93A6")
    for dx in (380, 600):
        rrect(ctx, dx, 1290, 200, 140, 14); fs(ctx, "#CFE6F7", "#7C93A6", 4)
        ctx.new_path(); ctx.arc(dx + (170 if dx == 380 else 30), 1360, 10, 0, 2 * pi); fs(ctx, "#FFFFFF", "#7C93A6", 3)
    rrect(ctx, 340, 1238, 510, 40, 18); fs(ctx, "#FFFFFF", "#7C93A6")
    # little sink bowl and tap
    ellipse(ctx, 525, 1244, 85, 16); fs(ctx, "#E8F2F8", "#7C93A6", 4)
    rrect(ctx, 515, 1160, 22, 80, 9); fs(ctx, "#C9D3DC", "#6E8496", 4)
    rrect(ctx, 480, 1160, 56, 20, 9); fs(ctx, "#C9D3DC", "#6E8496", 4)
    # cup with brushes
    if cupk > 0:
        ctx.push_group()
        if brushes:
            for a, c in ((-0.25, BLUE), (0.22, PINK)):
                ctx.save(); ctx.translate(735, 1180); ctx.rotate(-pi / 2 + a); ctx.scale(0.42, 0.42)
                ctx.translate(-210, 0); toothbrush(ctx, c); ctx.restore()
        draw_at(ctx, 735, 1240, cup)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(cupk)
    if tubek > 0:
        draw_at(ctx, 640, 1215, lambda c: tube(c, tube_sq), 0.7, tubek)

def bright_bathroom(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#B8F0E6")[:3]); g.add_color_stop_rgb(0.55, *hexc("#FFE3EE")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF4D6")[:3])
    ctx.set_source(g); ctx.paint()
    for i in range(7):
        a = i * pi / 7 + 0.15
        ctx.new_path(); ctx.move_to(540, 880)
        ctx.arc(540, 880, 900, a - 0.08, a + 0.08); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.22); ctx.fill()
    ctx.rectangle(0, 1440, W, H - 1440); ctx.set_source_rgba(*hexc("#BDE7DD")); ctx.fill()
    ctx.rectangle(0, 1432, W, 14); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()

ROOM_STARS = [(110, 700), (260, 640), (420, 720), (980, 1010), (150, 980), (640, 660), (560, 760)]
def night_bedroom(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, 1450)
    g.add_color_stop_rgb(0, *hexc("#5C63B0")[:3]); g.add_color_stop_rgb(1, *hexc("#8C8FD1")[:3])
    ctx.set_source(g); ctx.rectangle(0, 0, W, 1460); ctx.fill()
    twinkle_stars(ctx, T, ROOM_STARS, size=1.2, a=0.9)
    # window
    rrect(ctx, 700, 650, 260, 300, 26); ctx.set_source_rgba(*hexc("#2E3A78")); ctx.fill()
    ctx.save(); rrect(ctx, 700, 650, 260, 300, 26); ctx.clip()
    moon(ctx, 860, 740, 46, "#2E3A78"); twinkle_stars(ctx, T, [(740, 700), (780, 880), (900, 900), (930, 820)], size=0.7)
    ctx.restore()
    rrect(ctx, 700, 650, 260, 300, 26); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(14); ctx.stroke()
    ctx.new_path(); ctx.move_to(830, 650); ctx.line_to(830, 950); ctx.set_line_width(8); ctx.stroke()
    # floor + rug
    ctx.rectangle(0, 1440, W, H - 1440); ctx.set_source_rgba(*hexc("#C7A37E")); ctx.fill()
    ellipse(ctx, 560, 1500, 440, 55); ctx.set_source_rgba(*hexc("#F6D7C3", 0.9)); ctx.fill()
    # bed
    rrect(ctx, 560, 1180, 30, 290, 12); fs(ctx, "#C98B55")
    rrect(ctx, 560, 1300, 500, 130, 30); fs(ctx, "#9FD8FF", "#5C7FA0")
    rrect(ctx, 590, 1250, 150, 70, 30); fs(ctx, "#FFFFFF", "#9C8E86", 4)
    for i in range(5):
        star(ctx, 640 + i * 90, 1365, 14, 0.2); ctx.set_source_rgba(*hexc("#FFF3B0")); ctx.fill()
    # night light
    ctx.new_path(); ctx.arc(120, 1400, 60, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", 0.25 + 0.05 * math.sin(T * 2))); ctx.fill()
    rrect(ctx, 95, 1380, 50, 50, 20); fs(ctx, "#FFE58A")

STARRY = [(120, 700), (300, 650), (520, 720), (760, 660), (930, 760), (180, 1100), (960, 1120), (60, 900)]
def starry_soft(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#BFC6F5")[:3]); g.add_color_stop_rgb(0.6, *hexc("#F3E6FA")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF0DD")[:3])
    ctx.set_source(g); ctx.paint()
    twinkle_stars(ctx, T, STARRY, col="#FFFFFF", size=1.3, a=0.9)
    ctx.rectangle(0, 1440, W, H - 1440); ctx.set_source_rgba(*hexc("#D8EBC8")); ctx.fill()

# ---------------- chant panel ----------------
def chant_panel(ctx, t, T, sc, li, col, y0=650, x=560, w=620, claps=False):
    mk = marks(sc, li)
    pieces = sc["lines"][li]["text"].split()
    rows = [p.strip() for p in EP_PIECES[sc["lines"][li]["text"]]]
    k0 = kfrom(t, mk[0] - 0.4, 0.5)
    if k0 <= 0: return
    h = 70 + 92 * len(rows)
    ctx.push_group()
    rrect(ctx, x - w / 2, y0, w, h, 44); ctx.set_source_rgba(1, 1, 1, 0.93); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(8); ctx.stroke()
    end = lend(sc, li)
    for i, r in enumerate(rows):
        k = kfrom(t, mk[i] - 0.1, 0.35)
        if k <= 0: continue
        cur = mk[i] - 0.1 <= t < (mk[i + 1] - 0.1 if i + 1 < len(rows) else end + 0.3)
        c = col if cur else "#8A8399"
        s = 1.0 + (0.1 * math.sin(min(1, (t - mk[i] + 0.1) / 0.35) * pi) if cur else 0)
        ctx.save(); ctx.translate(x, y0 + 100 + i * 92); ctx.scale(s * (0.7 + 0.3 * k), s * (0.7 + 0.3 * k))
        fit_text(ctx, r, 0, 0, 68, w - 80, c); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k0)
    if claps:
        for i, m in enumerate(mk):
            a = ramp(t, m - 0.1, m + 0.05) * (1 - ramp(t, m + 0.35, m + 0.7))
            if a <= 0: continue
            yy = y0 + 85 + i * 92
            for side in (-1, 1):
                draw_at(ctx, x + side * (w / 2 + 2), yy, lambda c: clap_icon(c, min(1, a * 1.5)), 0.55, a)

EP_PIECES = {}
for _sc, _v, _txt in LINES:
    EP_PIECES[" ".join(p.strip() for p in _txt.split("|"))] = [p.strip() for p in _txt.split("|")]

def word_pill(ctx, w, col):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(58)
    tw = min(ctx.text_extents(w).x_advance, 440)
    rrect(ctx, -tw / 2 - 30, -52, tw + 60, 84, 42); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(6); ctx.stroke()
    fit_text(ctx, w, 0, 8, 58, 440, col)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    D = sc["dur"]
    mo = mouth_at(sc, t)
    if s == 1:
        bright_bathroom(ctx, T)
        rising_bubbles(ctx, T, n=14, y0=640, y1=1400, a=0.9, speed=0.12)
        title(ctx, "Brush Your Teeth!", t, MINT)
        # the hook: a big toothbrush pops in and the paste swirls on
        bk = kfrom(t, 0.15, 0.6)
        pk = ramp(t, 0.6, 1.6)
        rot = -0.18 + 0.04 * math.sin(T * 1.3)
        pop(ctx, 600, 830 + math.sin(T * 1.4) * 8, bk, 1.75,
            lambda c: (c.rotate(rot), c.translate(-90, 0), toothbrush(c, BLUE, paste=pk)))
        if pk > 0.95:
            sparkles(ctx, T, sc["start"] + 1.6, 470, 760, 140, n=6, life=2.2)
        draw_at(ctx, 870, 1060 + math.sin(T * 1.7) * 6, lambda c: tooth_icon(c, 1.1), 1.0, kfrom(t, 0.5, 0.6))
        on = ramp(t, 0.15, 0.5) * (1 - ramp(t, L[1]["start"] + 2.2, L[1]["start"] + 2.7))
        matt(ctx, 310, GROUND, 0.92, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo)
        bk2 = kfrom(t, L[2]["start"] - 0.2, 0.8)
        if bk2 > 0:
            ctx.push_group(); bunny_brushing(ctx, 820, 0.72, T, k=ramp(t, L[2]["start"] + 0.4, L[2]["start"] + 1.2), scrub=0.4)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(bk2)
    elif s == 2:
        night_bathroom(ctx, T)
        title(ctx, "Bedtime Brushing", t, PURP)
        mk = marks(sc, 2)
        for i, (x, c) in enumerate(((560, MORN), (790, NIGHT))):
            pop(ctx, x, 1060 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i] - 0.1, 0.5), 0.8, card(*c, w=230, h=230))
        glow(ctx, 830, 770, 125, "#FFF3B0", t, L[0]["start"] + 0.3, L[1]["start"])
        hb = hop_at(t, L[1]["start"] + 0.1, 14, 1.4)
        matt(ctx, BMX, GROUND, BMS, T, right=0.25 + 2.2 * ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), mouth=mo, hop=hb)
        bunny(ctx, BBX, GROUND, BBS, T, hop=hb * 0.8)
    elif s == 3:
        night_bathroom(ctx, T, cupk=0, tubek=0)
        title(ctx, "What We Need", t, BLUE)
        mk = marks(sc, 1)
        for i, (x, c) in enumerate(((250, BRUSH), (535, PASTE), (820, CUP))):
            on = (mk[i] - 0.1, mk[i + 1] - 0.1) if i < 2 else (mk[2] - 0.1, lend(sc, 1) + 0.4)
            ps = pulse(t, *on) if on[0] <= t < on[1] else 1.0
            pop(ctx, x, 760 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i] - 0.1, 0.5), 0.92 * ps, card(*c, w=250, h=240))
        # the real items arrive on the counter one by one
        ck = ramp(t, mk[2], mk[2] + 0.6)
        if ck > 0:
            ctx.push_group(); draw_at(ctx, 735, 1240, cup); ctx.pop_group_to_source(); ctx.paint_with_alpha(ck)
        tk = ramp(t, mk[1], mk[1] + 0.6)
        draw_at(ctx, 640, 1215, tube, 0.7, tk)
        bk = ramp(t, L[2]["start"], L[2]["start"] + 0.6)
        hb = hop_at(t, L[2]["start"] + 0.1, 14, 1.2)
        if bk > 0:
            matt_brushing(ctx, BMX, BMS, T, mo, k=0, hop=hb)
            hx, hy = matt_hand(BMX, BMS, T, 0.25, hb)
            ctx.save(); ctx.translate(hx, hy - 10); ctx.rotate(-pi / 2 - 0.2); ctx.scale(0.5, 0.5); ctx.translate(-200, 0)
            ctx.push_group(); toothbrush(ctx, BLUE); ctx.pop_group_to_source(); ctx.paint_with_alpha(bk); ctx.restore()
            ctx.new_path(); ctx.arc(hx, hy, 23 * BMS, 0, 2 * pi); fs(ctx, SKIN)
        else:
            matt(ctx, BMX, GROUND, BMS, T, mouth=mo)
            hx, hy = matt_hand(BMX, BMS, T, 0.25)
            pop(ctx, hx + 10, hy - 90, kfrom(t, mk[0] - 0.1, 0.5), 0.5,
                lambda c: (c.rotate(-pi / 2 - 0.2), c.translate(-200, 0), toothbrush(c, BLUE)))
        bunny(ctx, BBX, GROUND, BBS, T, hop=hb * 0.8)
    elif s == 4:
        night_bathroom(ctx, T, tube_sq=ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.8) * (1 - ramp(t, L[1]["start"] + 1.4, L[1]["start"] + 1.8)))
        title2(ctx, t, "A Tiny Dot", MINT, "Your Turn!", YT, L[2]["start"])
        # close-up of the brush with a tiny dot
        dk = ramp(t, L[0]["start"] + 1.2, L[0]["start"] + 2.0)
        wait = (lend(sc, 2) + 0.2, D + 1)
        sq = ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 1.0)
        dot = max(dk * 0.6, sq)
        ps = pulse(t, *wait)
        inset(ctx, kfrom(t, L[0]["start"] - 0.2, 0.6),
              lambda c: (c.save(), c.translate(-20, 50), c.scale(1.5 * ps, 1.5 * ps), toothbrush(c, BLUE, dot=dot), c.restore()),
              col=MINT)
        glow(ctx, IX - 26, IY - 28, 50, "#FFE066", t, L[0]["start"] + 2.0, L[1]["start"])
        matt(ctx, BMX, GROUND, BMS, T, mouth=mo, right=0.25 + 0.6 * sq * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.5)))
        bunny(ctx, BBX, GROUND, BBS, T)
        mk = marks(sc, 2)
        action_badge(ctx, 610, 1150, "tiny dot", MINT, kfrom(t, mk[1] - 0.2, 0.5) if t < D else 0, dot_icon)
    elif s == 5:
        night_bathroom(ctx, T)
        title2(ctx, t, "Brushing Chant", BLUE, "Your Turn!", YT, L[2]["start"])
        mk = marks(sc, 1)
        bk = ramp(t, L[0]["start"] + 0.6, L[0]["start"] + 1.4)
        matt_brushing(ctx, BMX, BMS, T, mo, k=bk, scrub=1.0 if t > mk[0] else 0.3)
        bunny_brushing(ctx, BBX, BBS, T, k=bk, scrub=0.6)
        # teeth close-up follows the words
        if t < mk[1] - 0.1:
            bx, by = 0, 0
        elif t < mk[2] - 0.1:
            bx, by = 0, -50 + 100 * (0.5 + 0.5 * math.sin(T * 2 * pi * 1.2))
            bx, by = -20, by
        else:
            bx, by = 40 * math.cos(T * 5), 40 * math.sin(T * 5) * 0.6
        bub = ramp(t, mk[0], mk[0] + 2.5)
        inset(ctx, kfrom(t, mk[0] - 0.3, 0.6),
              lambda c: teeth_view(c, T, brush=1.0, bx=bx, by=by, bub=bub, circles=ramp(t, mk[2] - 0.1, mk[2] + 0.3)),
              col=BLUE)
        if mk[0] - 0.1 <= t < lend(sc, 1) + 0.4:
            words = EP_PIECES[L[1]["text"]]
            cur = max(i for i, m in enumerate(mk) if t >= m - 0.1)
            ctx.save(); ctx.translate(IX + 20, IY + IR + 60); k = kfrom(t, mk[cur] - 0.1, 0.35)
            ctx.scale(0.8 + 0.2 * k, 0.8 + 0.2 * k); word_pill(ctx, words[cur], BLUE); ctx.restore()
        wait = (lend(sc, 2) + 0.2, D + 1)
        ck = kfrom(t, marks(sc, 2)[0] - 0.1, 0.5)
        if ck > 0 and t > lend(sc, 1) + 0.4:
            cl = 0.5 + 0.5 * math.sin(T * 2 * pi * 1.2) if t >= wait[0] else 1.0
            action_badge(ctx, IX, IY + IR + 120, "clap!", GOLD, ck, lambda c: clap_icon(c, cl))
    elif s == 6:
        starry_soft(ctx, T)
        title(ctx, "Clap Along!", t, GOLD)
        mk = marks(sc, 1)
        chant_panel(ctx, t, T, sc, 1, BLUE, y0=650, x=590, w=560, claps=True)
        # Matt and Bunny bounce to the beat
        beat = sum(ramp(t, m - 0.1, m + 0.05) * (1 - ramp(t, m + 0.25, m + 0.55)) for m in mk)
        hb = 14 * beat
        up = ramp(t, mk[0] - 0.5, mk[0]) * (1 - ramp(t, lend(sc, 1), lend(sc, 1) + 0.5))
        a = 0.25 + (2.2 - 0.25) * up - 0.25 * beat
        matt(ctx, 200, GROUND, 0.78, T, left=a, right=a, mouth=mo, hop=hb)
        bunny(ctx, 870, GROUND, 0.62, T, wave=(1.5 + 0.6 * beat) if up > 0.1 else None, hop=hb * 0.8)
        ck = kfrom(t, L[0]["start"] + 1.2, 0.5) * (1 - ramp(t, mk[0] - 0.6, mk[0] - 0.2))
        action_badge(ctx, 560, 900, "clap, clap!", GOLD, ck, lambda c: clap_icon(c, 0.5 + 0.5 * math.sin(T * 2 * pi * 1.3)))
        sparkles(ctx, T, sc["start"] + L[2]["start"] + 0.1, 560, 900, 220)
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, 560, 1250, n=5)
    elif s == 7:
        night_bathroom(ctx, T)
        title2(ctx, t, "Every Tooth", MINT, "Your Turn!", YT, L[2]["start"])
        mk = marks(sc, 1)
        parts = ("top", "bottom", "front", "back", None)
        part, pk = None, 0.0
        for i in range(4):
            a = mk[i] - 0.1; b = mk[i + 1] - 0.1
            if a <= t < b:
                part = parts[i]; pk = ramp(t, a, a + 0.3) * (1 - ramp(t, b - 0.25, b))
        pos = {"top": (0, -60), "bottom": (0, 60), "front": (0, 0), "back": (-100, 0)}
        bx, by = pos.get(part, (0, 0)) if part else (0, 0)
        bx += 30 * math.sin(T * 2 * pi * 1.5)
        smile = t >= mk[4] - 0.1
        wig = t >= L[2]["start"]
        bk = 1 - ramp(t, mk[4] - 0.1, mk[4] + 0.4)
        if wig:
            # Matt shows the wiggle: arm up, brush swaying
            wa = 1.9 + 0.35 * math.sin(T * 2 * pi * 1.4) * ramp(t, L[2]["start"], L[2]["start"] + 0.4)
            matt(ctx, BMX, GROUND, BMS, T, right=wa, mouth=mo)
            hx, hy = matt_hand(BMX, BMS, T, wa)
            ctx.save(); ctx.translate(hx, hy); ctx.rotate(-pi / 2 + (wa - 1.9) * 0.8); ctx.scale(0.5, 0.5); ctx.translate(-200, 0)
            toothbrush(ctx, BLUE); ctx.restore()
            ctx.new_path(); ctx.arc(hx, hy, 23 * BMS, 0, 2 * pi); fs(ctx, SKIN)
        else:
            matt_brushing(ctx, BMX, BMS, T, mo if smile else max(mo, 0.5), k=bk)
        bunny_brushing(ctx, BBX, BBS, T, k=1.0 - ramp(t, mk[4] - 0.1, mk[4] + 0.4), scrub=0.6)
        inset(ctx, 1.0, lambda c: teeth_view(c, T, brush=bk, bx=bx, by=by, part=part, pk=pk, bub=0.7 * bk, shinek=ramp(t, mk[4] - 0.1, mk[4] + 0.4)), col=MINT)
        if mk[0] - 0.1 <= t < lend(sc, 1) + 0.4:
            words = EP_PIECES[L[1]["text"]]
            cur = max(i for i, m in enumerate(mk) if t >= m - 0.1)
            ctx.save(); ctx.translate(IX + 20, IY + IR + 60); k = kfrom(t, mk[cur] - 0.1, 0.35)
            ctx.scale(0.8 + 0.2 * k, 0.8 + 0.2 * k); word_pill(ctx, words[cur], MINT); ctx.restore()
        ak = kfrom(t, marks(sc, 2)[1] - 0.1, 0.5)
        if ak > 0:
            action_badge(ctx, IX, IY + IR + 120, "wiggle!", PINK, ak, wiggle_icon, wob=0.3 * math.sin(T * 2 * pi * 1.4))
    elif s == 8:
        night_bathroom(ctx, T)
        title(ctx, "Count to Five", t, BLUE)
        mk = marks(sc, 1)
        n = sum(1 for m in mk if t >= m - 0.1)
        done = t >= L[2]["start"]
        hb = hop_at(t, L[2]["start"] + 0.1, 14, 1.4)
        matt_brushing(ctx, BMX, BMS, T, mo, k=1 - ramp(t, L[2]["start"], L[2]["start"] + 0.5), hop=hb)
        bunny_brushing(ctx, BBX, BBS, T, k=1 - ramp(t, L[2]["start"], L[2]["start"] + 0.5), hop=hb * 0.8)
        bx = 90 * math.sin(T * 2 * pi * 0.4)
        inset(ctx, 1.0, lambda c: teeth_view(c, T, brush=1 - ramp(t, L[2]["start"], L[2]["start"] + 0.5), bx=bx, by=0,
                                             bub=0.5 + 0.1 * n, shinek=ramp(t, L[2]["start"], L[2]["start"] + 0.5)), col=BLUE)
        for i, m in enumerate(mk):
            k = kfrom(t, m - 0.1, 0.4)
            if k <= 0: continue
            a = -pi * 0.9 + i * pi * 0.8 / 4
            bx2, by2 = IX + math.cos(a) * (IR + 50), IY + math.sin(a) * (IR + 50)
            one_bubble(ctx, bx2, by2, 34 * k)
            ctx.save(); ctx.translate(bx2, by2 + 13); text(ctx, str(i + 1), 0, 0, 38 * k, BLUE); ctx.restore()
        if n > 0 and not done:
            k = kfrom(t, mk[n - 1] - 0.1, 0.35)
            ctx.save(); ctx.translate(IX, IY + IR + 110); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
            one_bubble(ctx, 0, 0, 80); text(ctx, str(n), 0, 36, 104, BLUE); ctx.restore()
        sparkles(ctx, T, sc["start"] + L[2]["start"] + 0.1, IX, IY, 190)
    elif s == 9:
        night_bathroom(ctx, T, cupk=1.0, brushes=True)
        title2(ctx, t, "Spit and Rinse", ORNG, "Your Turn!", YT, L[2]["start"])
        mk0 = marks(sc, 0); mk = marks(sc, 1)
        wait = (lend(sc, 2) + 0.2, D + 1)
        # Matt sips from a little cup, then shows a shiny smile
        cupk = ramp(t, mk0[1] - 0.3, mk0[1] + 0.3) * (1 - ramp(t, mk[1], mk[1] + 0.4))
        hb = hop_at(t, wait[0], 22, D - wait[0]) if t >= wait[0] else hop_at(t, mk[1] + 0.1, 10, 1.0)
        la = 0.25 + (2.6 - 0.25) * cupk
        matt(ctx, BMX, GROUND, BMS, T, left=la, right=0.25 + 2.0 * ramp(t, wait[0] - 0.3, wait[0]), mouth=mo, hop=hb)
        if cupk > 0:
            hx, hy = matt_hand(BMX, BMS, T, la, hb, side=-1)
            draw_at(ctx, hx + 20, hy + 40, lambda c: cup(c, "#9FD8FF"), 0.55, min(1, cupk * 2))
            ctx.new_path(); ctx.arc(hx, hy, 23 * BMS, 0, 2 * pi); fs(ctx, SKIN)
        bunny(ctx, BBX, GROUND, BBS, T, hop=hb * 0.8)
        # splash in the sink
        sk = ramp(t, mk0[0], mk0[0] + 0.3) * (1 - ramp(t, mk0[1] + 1.5, mk0[1] + 2.0))
        for i in range(6):
            p = (T * 1.6 + i / 6) % 1
            side = -1 if i % 2 else 1
            ctx.save(); ctx.translate(525 + side * (20 + 50 * p), 1230 - 60 * math.sin(p * pi)); drop_path(ctx, 0.22)
            ctx.set_source_rgba(*hexc("#6EC1F0", 0.85 * sk * (1 - p))); ctx.fill(); ctx.restore()
        shk = ramp(t, mk[2] - 0.1, mk[2] + 0.4)
        inset(ctx, kfrom(t, mk[0] - 0.3, 0.6), lambda c: teeth_view(c, T, shinek=shk), col=ORNG, y=850, r=150)
        if mk[0] - 0.1 <= t < lend(sc, 1) + 0.4:
            words = EP_PIECES[L[1]["text"]]
            cur = max(i for i, m in enumerate(mk) if t >= m - 0.1)
            ctx.save(); ctx.translate(IX + 20, 850 + 150 + 60); k = kfrom(t, mk[cur] - 0.1, 0.35)
            ctx.scale(0.8 + 0.2 * k, 0.8 + 0.2 * k); word_pill(ctx, words[cur], ORNG); ctx.restore()
        ak = kfrom(t, marks(sc, 2)[0] - 0.1, 0.5)
        if ak > 0:
            action_badge(ctx, IX, 1120, "jump!", ORNG, ak, jump_icon)
        sparkles(ctx, T, sc["start"] + mk[2], IX, 850, 170)
    elif s in (10, 11):
        night_bathroom(ctx, T)
        if s == 10:
            title2(ctx, t, "Bunny's Turn", "#D9558E", "Your Turn!", YT, L[2]["start"])
            mk = marks(sc, 2)
            wait = (lend(sc, 2) + 0.2, D + 1)
            for i, (x, c) in enumerate(((330, PASTE), (720, RINSE))):
                ps = 1 + (pulse(t, *wait) - 1) * (1 if i == 0 else -1)
                pop(ctx, x, 800 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i + 1] - 0.1, 0.5), ps, card(*c, w=260, h=250))
            qk = kfrom(t, mk[0], 0.5)
            if qk > 0:
                ctx.save(); ctx.translate(525, 1040); ps = pulse(t, *wait); ctx.scale(ps, ps)
                bubble(ctx, 0, 0, "?", qk); ctx.restore()
            matt(ctx, BMX, GROUND, BMS, T, mouth=mo, right=0.25 + 2.2 * ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)))
            bunny_brushing(ctx, BBX, BBS, T, k=ramp(t, L[0]["start"] + 0.3, L[0]["start"] + 1.0), scrub=0.0)
        else:
            title(ctx, "Toothpaste First!", t, MINT)
            mk = marks(sc, 0)
            for i, c in enumerate((PASTE, UPDN, SPIT, RINSE)):
                x = 180 + i * 215
                on = (mk[i] - 0.1, mk[i + 1] - 0.1) if i < 3 else (mk[3] - 0.1, lend(sc, 0) + 0.5)
                ps = pulse(t, *on) if on[0] <= t < on[1] else 1.0
                pop(ctx, x, 790 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i] - 0.1, 0.5), 0.75 * ps, card(*c, w=250, h=260, fsize=54))
            hb_b = hop_at(t, L[1]["start"] + 0.3, 18, 1.8)
            hb_m = hop_at(t, L[2]["start"] + 0.1, 18, 1.4)
            matt(ctx, BMX, GROUND, BMS, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mo, hop=hb_m)
            bunny_brushing(ctx, BBX, BBS, T, k=1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5), hop=hb_b + hb_m * 0.8)
            inset(ctx, kfrom(t, L[1]["start"], 0.6), lambda c: teeth_view(c, T, shinek=1.0), col=PINK, x=610, y=1080, r=120)
            floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, 560, 1250, n=5)
    elif s == 12:
        starry_soft(ctx, T)
        title(ctx, "Let's Remember!", t, MINT)
        mk = marks(sc, 0); mk2 = marks(sc, 1)
        pos = ((215, 740), (430, 740), (645, 740), (860, 740))
        for i, c in enumerate((DOT, UPDN, SPIT, RINSE)):
            x, y = pos[i]
            pop(ctx, x, y + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i + 1] - 0.1, 0.5), 0.78, card(*c, w=250, h=250, fsize=50))
        for i, (x, c) in enumerate(((430, MORN), (645, NIGHT))):
            pop(ctx, x, 1010 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk2[i] - 0.1, 0.5), 0.7, card(*c, w=230, h=230))
        hm = hop_at(t, L[2]["start"] + 0.1, 16, L[2]["dur"])
        matt(ctx, 190, GROUND, 0.72, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mo, hop=hm)
        bunny(ctx, 860, GROUND, 0.62, T, hop=hm * 0.9)
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, 540, 1250, n=5)
    elif s == 13:
        night_bedroom(ctx, T)
        title(ctx, "Sweet Dreams!", t, PURP)
        on = ramp(t, 0.2, 0.7)
        matt(ctx, 330, GROUND, 0.95, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo)
        bunny(ctx, 780, GROUND, 0.8, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        for i in range(6):
            p = ((T * 0.1 + i / 6) % 1)
            x = 120 + (i * 151) % 780 + math.sin(T + i) * 20
            y = 1200 - p * 520
            star(ctx, x, y, 20, T * 0.4 + i); ctx.set_source_rgba(*hexc(("#FFF3B0", "#FFD3E0")[i % 2], 0.85 * math.sin(p * pi))); ctx.fill()
    caption(ctx, sc, t)
