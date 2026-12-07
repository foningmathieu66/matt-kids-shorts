"""Episode 17: Rainbow Colors with Matt — a tiny story: Matt and Bunny turn Bunny's white kite into a rainbow kite."""
from lib import *

TITLE = "Rainbow Colors with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format: a tiny gentle story in a sunny park after a little rain. Bunny's new
# kite is all white, so Matt and Bunny look around the park for the six colors
# of the rainbow (red strawberry, orange, yellow sunflower, green leaf, blue
# bird, purple grapes). Each color is painted onto one stripe of the kite and
# fills a dot on the color checklist. Two "what color is it?" questions end
# scenes 5 and 8; the answer opens the next scene with "Let's see." Then the
# kite flies and we say the colors together (a third "your turn").
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, let's learn the colors of the rainbow!"),
    (1, N, "And here comes Bunny, with a new kite!"),
    (2, N, "Oh! Bunny's kite is all white."),
    (2, M, "Don't worry, Bunny.|Let's make it a rainbow kite!"),
    (2, N, "A rainbow has six colors.|Let's find them in the park!"),
    (3, N, "The first color is red."),
    (3, M, "Look!|A red strawberry!"),
    (3, N, "Red goes on the kite.|Red!"),
    (3, M, "Red, like a strawberry!"),
    (4, N, "The next color is orange."),
    (4, M, "Look!|A round, juicy orange!"),
    (4, N, "Orange goes on the kite.|Orange!"),
    (4, M, "Orange, like an orange!"),
    (5, N, "Bunny found a big, sunny flower."),
    (5, N, "It is the color of the sun."),
    (5, M, "Your turn!|What color is this flower?"),
    (6, N, "Let's see.|Yellow!|A yellow sunflower!|Great job!"),
    (6, N, "Look, there is a leaf on the grass."),
    (6, M, "A green leaf!|Green goes next!"),
    (7, N, "Who is hopping on the grass?"),
    (7, M, "A little blue bird!|Hello, bird!"),
    (7, N, "Blue goes on the kite.|Blue!"),
    (7, M, "Blue, like a little bird!"),
    (8, N, "Just one more color!"),
    (8, N, "Bunny has a snack.|Some yummy grapes!"),
    (8, M, "Your turn!|What color are the grapes?"),
    (9, N, "Let's see.|Purple!|Purple grapes!|Great job!"),
    (9, N, "Now Bunny's kite is a rainbow!"),
    (9, M, "Thank you for helping, friends!"),
    (10, N, "Let's fly the kite!|Up,|up,|up!"),
    (10, M, "Say the colors with me!|Red,|orange,|yellow,|green,|blue,|purple!"),
    (10, N, "Hooray!|What a beautiful kite!"),
    (11, N, "Let's remember!"),
    (11, N, "Red,|orange,|yellow,|green,|blue,|purple!"),
    (11, M, "Strawberry,|orange,|sunflower,|leaf,|bird,|and grapes!"),
    (12, N, "Bunny waves goodbye too."),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so the French version can swap them)
TXT = dict(
    title="Rainbow Colors!", kite_t="Bunny's Kite", white="All white!", rainbow_kite="A rainbow kite!",
    six="6 colors", find="Let's find them!",
    colors=["red", "orange", "yellow", "green", "blue", "purple"],
    col_t=["Red", "Orange", "Yellow", "Green", "Blue", "Purple"],
    items=["strawberry", "orange", "sunflower", "leaf", "bird", "grapes"],
    flower_t="A Big Flower", yourturn="Your Turn!", whatcolor="What color?", great="Great job!", hello="Hello, bird!",
    one_more="One more!", thanks="Thank you!", fly_t="Fly, Kite, Fly!", up="Up, up, up!",
    say="Say the colors!", hooray="Hooray!", rem_t="Let's Remember!", bye_t="Bye-Bye, Friends!",
)

COL = ["#E8504A", "#F28A2E", "#FFD23F", "#3FA34D", "#3D8BD9", "#8E6BD1"]   # fills
TCOL = ["#D9433D", "#E0742A", "#D49A00", "#2F8F3E", "#2F78C4", "#7A55C2"]  # text / outlines
PURP, ORNG, GREEN, PINK, YT = "#8E6BD1", "#E0742A", "#3FA34D", "#D9517C", "#D9517C"

# ---------------- small helpers ----------------
def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

def lend(sc, li):
    l = sc["lines"][li]; return l["start"] + l["dur"]

def kfrom(t, t0, d=0.45):
    return ease_out((t - t0) / d) if t >= t0 else 0.0

def seq(t, t0, d):
    return max(0.0, min(1.0, (t - t0) / d)) if t >= t0 else 0.0

def lerp(a, b, p):
    return a + (b - a) * p

def pop(ctx, x, y, k, s, draw, alpha=1.0):
    if k <= 0 or alpha <= 0: return
    sc = s * (0.55 + 0.45 * ease_out(k))
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group(); draw(ctx); ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(1, k * 1.6) * alpha); ctx.restore()

def hop_at(t, t0, amp=18, dur=1.6):
    if t < t0 or t > t0 + dur: return 0.0
    return abs(math.sin((t - t0) * pi / 0.5)) * amp * (1 - ramp(t, t0 + dur - 0.3, t0 + dur))

def beat(t, ms, d=0.55):
    v = 0.0
    for m in ms:
        if m - 0.1 <= t <= m - 0.1 + d:
            v = max(v, math.sin((t - (m - 0.1)) / d * pi))
    return v

def draw_at(ctx, x, y, f, s=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0 or s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.push_group(); f(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1.0, alpha)); ctx.restore()

def fit_text(ctx, s, x, y, size, maxw, col):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    if w > maxw: size = size * maxw / w
    text(ctx, s, x, y, size, col)

def title2(ctx, t, a_label, a_col, b_label, b_col, t_switch):
    if t < t_switch:
        ctx.push_group(); title(ctx, a_label, t, a_col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, t_switch - 0.4, t_switch))
    else:
        title(ctx, b_label, t - t_switch + 0.1, b_col)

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

def word_pill(ctx, w, col, size=58):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    tw = min(ctx.text_extents(w).x_advance, 640)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 640, col)

def pill(ctx, x, y, w, col, k, size=58):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def ear_cue(ctx, x, y, k, T):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 66, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(8); c.stroke()
        text(c, "?", 0, 32, 96, YT)
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

def glow(ctx, x, y, r, k, T, col="#FFE066"):
    if k <= 0: return
    for rr, al in ((1.0, 0.22), (0.72, 0.32)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(T * 5)), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col, al * k)); ctx.fill()

def burst(ctx, x, y, k, col="#FFD45A", r=60):
    if k <= 0 or k >= 1: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(8):
        a = i * pi / 4 + 0.2
        r0 = r * (0.4 + 0.6 * k); r1 = r0 + r * 0.45
        ctx.new_path(); ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a))
        ctx.set_source_rgba(*hexc(col, 1 - k)); ctx.set_line_width(9); ctx.stroke()

def bk(t, m, d=0.6):
    return (t - m) / d if m <= t <= m + d else 0.0

def dim(ctx, a=0.35):
    ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()

def mixc(c1, c2, p):
    a = hexc(c1); b = hexc(c2); return tuple(a[i] + (b[i] - a[i]) * p for i in range(3))

# ---------------- layout ----------------
MX, MS = 160, 0.7
BX, BS = 905, 0.52
KX, KY = 540, 860                 # kite centre on its stand
PILL_Y = 1165                     # colour word
PAL_Y = 1262                      # colour checklist dots
PAL_X = [540 + (i - 2.5) * 86 for i in range(6)]
ITEM_X, ITEM_Y = 540, 1452        # found things sit here (bottom centre)

def mattw(ctx, T, t, mo, x=None, s=None, ground=GROUND, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, ground, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

# ---------------- the park after a little rain ----------------
TREES = [(60, 1265, 70), (190, 1250, 55), (330, 1270, 48), (760, 1262, 52), (900, 1250, 66), (1030, 1268, 50)]
DAISY = [(int(x), int(y)) for x, y in zip(np.random.default_rng(21).uniform(30, 1050, 30), np.random.default_rng(22).uniform(1540, 1890, 30))]

def rainbow_arc(ctx, k, cx=540, cy=1330, r0=560, bw=34, alpha=0.85):
    """The big sky rainbow, drawn left to right as k goes 0 -> 1."""
    if k <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    for i in range(6):
        r = r0 - i * bw
        kk = ease(max(0.0, min(1.0, k * 1.25 - i * 0.05)))
        if kk <= 0: continue
        ctx.new_path(); ctx.arc(cx, cy, r, pi, pi + pi * kk)
        ctx.set_source_rgba(*hexc(COL[i], alpha)); ctx.set_line_width(bw + 1); ctx.stroke()

def park(ctx, T, rainbow=0.0, evening=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1350)
    g.add_color_stop_rgb(0, *mixc("#9ED8FB", "#F4A98A", evening)); g.add_color_stop_rgb(1, *mixc("#FFF6E2", "#FFE1BE", evening))
    ctx.set_source(g); ctx.paint()
    # sun peeking out after the rain (no face)
    sy = 330 + 120 * evening
    for r, a in ((190, 0.10), (140, 0.18)):
        ctx.new_path(); ctx.arc(150, sy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(150, sy, 92, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    # soft clouds drifting
    for x0, y, s, sp in ((700, 330, 0.9, 6), (980, 700, 0.7, 4), (380, 690, 0.6, 5)):
        x = (x0 + T * sp) % 1500 - 200
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    rainbow_arc(ctx, rainbow, alpha=0.8)
    # far hill with round trees
    ctx.new_path(); ctx.move_to(0, 1300); ctx.curve_to(260, 1230, 700, 1240, 1080, 1290); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(*hexc("#B4E0A4")); ctx.fill()
    for x, y, r in TREES:
        ctx.new_path(); ctx.rectangle(x - 8, y - 10, 16, 40); ctx.set_source_rgba(*hexc("#A27A55")); ctx.fill()
        for dx, dy, rr in ((0, -r * 0.6, r * 0.75), (-r * 0.45, -r * 0.2, r * 0.55), (r * 0.45, -r * 0.2, r * 0.55)):
            ctx.new_path(); ctx.arc(x + dx, y + dy, rr, 0, 2 * pi); ctx.set_source_rgba(*hexc("#6FBF6A")); ctx.fill()
        ctx.new_path(); ctx.arc(x - r * 0.2, y - r * 0.8, r * 0.25, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    # near meadow
    ctx.new_path(); ctx.move_to(0, 1390); ctx.curve_to(360, 1350, 720, 1365, 1080, 1395); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(*hexc("#86CF7E")); ctx.fill()
    # sandy path winding to the front
    ctx.new_path(); ctx.move_to(470, 1375); ctx.curve_to(430, 1500, 700, 1600, 560, 1920); ctx.line_to(820, 1920)
    ctx.curve_to(900, 1640, 600, 1520, 610, 1375); ctx.close_path(); ctx.set_source_rgba(*hexc("#F2DDB0")); ctx.fill()
    # little puddles that shine like the sky
    for x, y, rx in ((250, 1720, 120), (880, 1800, 100)):
        ellipse(ctx, x, y, rx, rx * 0.22); ctx.set_source_rgba(*hexc("#BFE6FF", 0.9)); ctx.fill()
        ellipse(ctx, x - rx * 0.2, y - 4, rx * 0.4, rx * 0.06); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    for i, (x, y) in enumerate(DAISY):
        if 470 < x < 830 and y > 1500: continue
        sway = math.sin(T * 1.2 + i) * 2
        c = ("#FFFFFF", "#FFD3E0", "#FFF3A0")[i % 3]
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + sway + 8 * math.cos(a), y + 8 * math.sin(a), 6, 0, 2 * pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.new_path(); ctx.arc(x + sway, y, 5, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
    if evening > 0:
        ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*hexc("#FFB37A", 0.10 * evening)); ctx.fill()

# ---------------- the kite ----------------
KT, KB, KW, KM = -215, 225, 160, -40     # top, bottom, half width, y of the cross bar

def kite_path(c):
    c.new_path(); c.move_to(0, KT); c.line_to(KW, KM); c.line_to(0, KB); c.line_to(-KW, KM); c.close_path()

def _kite_bands():
    # stripe edges chosen so every stripe has the same area (the top and bottom tips are narrow)
    ys = np.linspace(KT, KB, 2001)
    w = np.where(ys < KM, (ys - KT) / (KM - KT), (KB - ys) / (KB - KM))
    a = np.concatenate([[0], np.cumsum((w[1:] + w[:-1]) / 2 * np.diff(ys))])
    edges = [float(np.interp(a[-1] * k / 6, a, ys)) for k in range(7)]
    edges[0], edges[-1] = KT, KB
    return edges
BANDS = _kite_bands()

def band_y(i):
    return BANDS[i], BANDS[i + 1] - BANDS[i]

def kite(c, fills, T, glow_i=-1, glow_k=0.0, tail=0.0):
    """fills[i] in 0..1 paints stripe i from left to right."""
    if tail > 0:
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_path(); c.move_to(0, KB)
        pts = []
        for q in range(1, 13):
            y = KB + q * 18; x = 26 * math.sin(q * 0.7 - T * 4)
            c.line_to(x, y); pts.append((x, y))
        c.set_source_rgba(*hexc("#6B5A50", 0.8 * tail)); c.set_line_width(4); c.stroke()
        for j, q in enumerate((3, 7, 11)):
            x, y = pts[q]
            for s_ in (-1, 1):
                c.new_path(); c.move_to(x, y); c.line_to(x + s_ * 22, y - 12); c.line_to(x + s_ * 22, y + 12); c.close_path()
                c.set_source_rgba(*hexc(COL[(j * 2 + 1) % 6], tail)); c.fill()
    kite_path(c); c.set_source_rgba(1, 1, 1, 1); c.fill()
    c.save(); kite_path(c); c.clip()
    for i in range(6):
        y, h = band_y(i)
        f = fills[i]
        if f <= 0: continue
        c.new_path(); c.rectangle(-KW - 2, y, (2 * KW + 4) * f, h + 1); c.set_source_rgba(*hexc(COL[i])); c.fill()
    if glow_i >= 0 and glow_k > 0:
        y, h = band_y(glow_i)
        c.new_path(); c.rectangle(-KW, y, 2 * KW, h); c.set_source_rgba(1, 1, 1, 0.45 * glow_k); c.fill()
    # soft shine
    c.new_path(); c.move_to(-KW, KM); c.line_to(0, KT); c.line_to(-30, KM + 10); c.close_path(); c.set_source_rgba(1, 1, 1, 0.18); c.fill()
    c.restore()
    c.set_source_rgba(*hexc("#8A6A4A", 0.55)); c.set_line_width(4)
    c.new_path(); c.move_to(0, KT); c.line_to(0, KB); c.stroke()
    c.new_path(); c.move_to(-KW, KM); c.line_to(KW, KM); c.stroke()
    kite_path(c); c.set_source_rgba(*hexc("#6B5A50")); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    if glow_i >= 0 and glow_k > 0:
        y, h = band_y(glow_i)
        c.save(); kite_path(c); c.clip()
        c.new_path(); c.rectangle(-KW, y, 2 * KW, h); c.set_source_rgba(*hexc(TCOL[glow_i], glow_k)); c.set_line_width(8); c.stroke()
        c.restore()

def stand(ctx):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for x0, x1 in ((KX - 10, KX - 120), (KX + 10, KX + 120)):
        ctx.new_path(); ctx.move_to(x0, KY + 60); ctx.line_to(x1, ITEM_Y - 20)
        ctx.set_source_rgba(*hexc("#7A4E2A", 0.6)); ctx.set_line_width(20); ctx.stroke()
        ctx.new_path(); ctx.move_to(x0, KY + 60); ctx.line_to(x1, ITEM_Y - 20)
        ctx.set_source_rgba(*hexc("#C98C55")); ctx.set_line_width(13); ctx.stroke()

def kite_on_stand(ctx, fills, T, glow_i=-1, glow_k=0.0, bob=True):
    stand(ctx)
    y = KY + (5 * math.sin(T * 1.6) if bob else 0)
    draw_at(ctx, KX, y, lambda c: kite(c, fills, T, glow_i, glow_k), 1.0, 1.0, rot=0.02 * math.sin(T * 1.3))

def band_center(i, kx=KX, ky=KY, s=1.0):
    y, h = band_y(i); return kx, ky + (y + h / 2) * s

def orb(ctx, i, t, tf, T):
    """A colour drop flies from the found thing up to its stripe."""
    p = seq(t, tf, 0.8)
    if p <= 0 or p >= 1: return
    sx, sy = ITEM_X, ITEM_Y - 90
    ex, ey = band_center(i)
    pe = ease(p)
    x = lerp(sx, ex, pe) + 120 * math.sin(pe * pi); y = lerp(sy, ey, pe) - 80 * math.sin(pe * pi)
    for j in range(4):
        q = max(0.0, pe - j * 0.06)
        xx = lerp(sx, ex, q) + 120 * math.sin(q * pi); yy = lerp(sy, ey, q) - 80 * math.sin(q * pi)
        ctx.new_path(); ctx.arc(xx, yy, 26 - j * 5, 0, 2 * pi); ctx.set_source_rgba(*hexc(COL[i], 0.9 - j * 0.2)); ctx.fill()
    ctx.new_path(); ctx.arc(x - 8, y - 8, 7, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()

def fill_k(t, tf):
    return ease(seq(t, tf + 0.75, 0.6))

def palette(ctx, ks, T, hi=-1):
    for i in range(6):
        x = PAL_X[i]; k = ks[i]
        ctx.new_path(); ctx.arc(x, PAL_Y, 34, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.92); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc("#9C8E86", 0.8)); ctx.set_line_width(4); ctx.set_dash([10, 8]); ctx.stroke(); ctx.set_dash([])
        if k > 0:
            r = 30 * (0.5 + 0.5 * ease_out(k)) * (1 + (0.12 * math.sin(T * 6) if i == hi else 0))
            ctx.new_path(); ctx.arc(x, PAL_Y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(COL[i], min(1, k * 1.5))); ctx.fill_preserve()
            ctx.set_source_rgba(*hexc(TCOL[i], min(1, k * 1.5))); ctx.set_line_width(4); ctx.stroke()
            ctx.new_path(); ctx.arc(x - 9, PAL_Y - 10, 7, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.55 * k); ctx.fill()

# ---------------- the things we find (bottom centre at 0,0) ----------------
def strawberry(c):
    c.new_path(); c.move_to(0, 0)
    c.curve_to(-40, -20, -42, -70, -20, -80); c.curve_to(-8, -86, 8, -86, 20, -80); c.curve_to(42, -70, 40, -20, 0, 0); c.close_path()
    fs(c, "#E8504A", "#9A2E2A", 3)
    for x, y in ((-14, -60), (10, -64), (-4, -44), (16, -40), (-18, -34), (2, -22), (-2, -70)):
        ellipse(c, x, y, 2.5, 4); c.set_source_rgba(*hexc("#FFE38A")); c.fill()
    for a in (-0.9, -0.3, 0.3, 0.9):
        ellipse(c, 16 * math.sin(a), -86, 7, 15, a); fs(c, "#5FBF6A", "#3E8F49", 2)
    ellipse(c, -12, -64, 6, 10, 0.3); c.set_source_rgba(1, 1, 1, 0.35); c.fill()

def orange_fruit(c):
    c.new_path(); c.arc(0, -52, 52, 0, 2 * pi); fs(c, "#F28A2E", "#A8521E", 3)
    for x, y in ((-18, -66), (10, -40), (22, -70), (-24, -34), (0, -82), (-6, -56), (28, -46)):
        c.new_path(); c.arc(x, y, 2.6, 0, 2 * pi); c.set_source_rgba(*hexc("#D9701E", 0.7)); c.fill()
    c.new_path(); c.arc(-18, -70, 12, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.3); c.fill()
    c.new_path(); c.arc(0, -104, 5, 0, 2 * pi); c.set_source_rgba(*hexc("#6B4A3A")); c.fill()
    ellipse(c, 18, -110, 18, 9, -0.4); fs(c, "#5FBF6A", "#3E8F49", 2)

def sunflower(c, T=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, 0); c.curve_to(6, -60, -6, -110, 0, -150); c.set_source_rgba(*hexc("#3E8F49")); c.set_line_width(14); c.stroke()
    c.new_path(); c.move_to(0, 0); c.curve_to(6, -60, -6, -110, 0, -150); c.set_source_rgba(*hexc("#5FBF6A")); c.set_line_width(9); c.stroke()
    ellipse(c, -32, -62, 30, 13, 0.5); fs(c, "#5FBF6A", "#3E8F49", 3)
    ellipse(c, 32, -92, 30, 13, -0.5); fs(c, "#5FBF6A", "#3E8F49", 3)
    c.save(); c.translate(0, -195); c.rotate(0.05 * math.sin(T * 1.5))
    for k in range(14):
        a = k * 2 * pi / 14
        ellipse(c, 52 * math.cos(a), 52 * math.sin(a), 30, 14, a); fs(c, "#FFD23F", "#C99A10", 2)
    c.new_path(); c.arc(0, 0, 34, 0, 2 * pi); fs(c, "#8A5A3A", "#5A3A2A", 3)
    for k in range(10):
        a = k * 2.4
        c.new_path(); c.arc(16 * math.cos(a) * (k % 3) / 2, 16 * math.sin(a) * (k % 3) / 2, 3, 0, 2 * pi)
        c.set_source_rgba(*hexc("#5A3A2A")); c.fill()
    c.restore()

def leaf(c):
    c.save(); c.translate(0, -50); c.rotate(-0.35)
    c.new_path(); c.move_to(-70, 0); c.curve_to(-30, -50, 40, -50, 70, 0); c.curve_to(40, 50, -30, 50, -70, 0); c.close_path()
    fs(c, "#3FA34D", "#2A7A36", 3)
    c.set_source_rgba(*hexc("#BFE8B8", 0.9)); c.set_line_width(4)
    c.new_path(); c.move_to(-82, 0); c.line_to(60, 0); c.stroke()
    for x in (-30, 0, 30):
        c.new_path(); c.move_to(x, 0); c.line_to(x + 18, -20); c.stroke()
        c.new_path(); c.move_to(x, 0); c.line_to(x + 18, 20); c.stroke()
    ellipse(c, 10, 2, 3, 2); c.set_source_rgba(*hexc("#BFE6FF", 0.9)); c.fill()
    c.new_path(); c.arc(20, -12, 7, 0, 2 * pi); c.set_source_rgba(*hexc("#DFF3FF", 0.95)); c.fill()   # a raindrop
    c.restore()

def bird(c, T=0.0, flap=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for x in (-12, 12):
        c.new_path(); c.move_to(x, -24); c.line_to(x, -2); c.set_source_rgba(*hexc("#E0742A")); c.set_line_width(5); c.stroke()
    ellipse(c, 0, -62, 54, 44); fs(c, "#3D8BD9", "#2A5F99", 3)
    ellipse(c, 6, -50, 30, 24); c.set_source_rgba(*hexc("#CFE6FA")); c.fill()          # light tummy
    c.new_path(); c.move_to(-50, -70); c.line_to(-84, -84); c.line_to(-80, -58); c.close_path(); fs(c, "#2F78C4", "#2A5F99", 3)  # tail
    c.save(); c.translate(-8, -70); c.rotate(-0.3 - 0.6 * flap)
    ellipse(c, -10, 0, 30, 17); fs(c, "#2F78C4", "#2A5F99", 3); c.restore()
    b = blink(T, 0.5)
    ellipse(c, 24, -78, 7, 9 * b); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
    if b > 0.5:
        c.new_path(); c.arc(22, -81, 2.6, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
    c.new_path(); c.move_to(48, -72); c.line_to(66, -66); c.line_to(48, -60); c.close_path(); fs(c, "#F2A72E", "#C97A1E", 2)
    c.new_path(); c.arc(34, -60, 7, 0, 2 * pi); c.set_source_rgba(*hexc("#F28C9B", 0.45)); c.fill()

def grapes(c):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, -130); c.curve_to(4, -150, 10, -158, 18, -164); c.set_source_rgba(*hexc("#6B4A3A")); c.set_line_width(7); c.stroke()
    ellipse(c, 34, -150, 26, 14, -0.3); fs(c, "#5FBF6A", "#3E8F49", 3)
    rows = [(-36, -110), (0, -110), (36, -110), (-18, -78), (18, -78), (-36, -78), (36, -78), (0, -46), (-18, -16), (18, -46), (0, -14)]
    for x, y in rows:
        if abs(x) == 36 and y == -78: continue
        c.new_path(); c.arc(x, y - 4, 20, 0, 2 * pi); fs(c, "#8E6BD1", "#5A3E99", 3)
        c.new_path(); c.arc(x - 6, y - 11, 5, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.4); c.fill()

ITEMS = [lambda c, T: strawberry(c), lambda c, T: orange_fruit(c), lambda c, T: sunflower(c, T),
         lambda c, T: leaf(c), lambda c, T: bird(c, T), lambda c, T: grapes(c)]
ISCALE = [1.45, 1.25, 0.62, 1.15, 1.2, 1.0]

def item(ctx, i, t, T, t_in, t_out=1e9, hopping=False):
    k = kfrom(t, t_in, 0.5)
    a = 1 - ramp(t, t_out - 0.35, t_out)
    if k <= 0 or a <= 0: return
    h = hop_at(t, t_in, 14, 1.0)
    rot = 0.0
    if hopping:
        h += abs(math.sin(T * 3.2)) * 16; rot = 0.05 * math.sin(T * 3.2)
    glow(ctx, ITEM_X, ITEM_Y - 70, 95, 0.5 * min(k, a), T, "#FFFFFF")
    sc_ = ISCALE[i] * (0.55 + 0.45 * ease_out(k))
    if i == 4:
        draw_at(ctx, ITEM_X, ITEM_Y - h, lambda c: bird(c, T, abs(math.sin(T * 7)) if hopping else 0.0), sc_, min(1, k * 1.6) * a, rot)
    else:
        draw_at(ctx, ITEM_X, ITEM_Y - h, lambda c: ITEMS[i](c, T), sc_, min(1, k * 1.6) * a, rot)

def fills_upto(n):
    return [1.0 if i < n else 0.0 for i in range(6)]

# ---------------- scenes ----------------
def color_scene(ctx, sc, t, T, mo, i, intro_li, find_li, fly_li, fly_piece=0, hopping=False, extra=None):
    """One colour: name it, find the thing, the colour flies to the kite stripe."""
    L = sc["lines"]
    park(ctx, T)
    tf = marks(sc, fly_li)[fly_piece]
    fills = fills_upto(i); fills[i] = fill_k(t, tf)
    pal = fills_upto(i); pal[i] = kfrom(t, tf + 1.2, 0.4)
    gk = 0.0
    if t > tf + 0.75: gk = 0.5 + 0.5 * math.sin((t - tf) * 5) if t < tf + 2.6 else 0.0
    kite_on_stand(ctx, fills, T, i, gk)
    palette(ctx, pal, T, hi=i if t > tf + 1.2 else -1)
    title(ctx, TXT["col_t"][i], t, TCOL[i])
    fm = marks(sc, find_li)
    item(ctx, i, t, T, fm[-1] - 0.1 if len(fm) > 1 else L[find_li]["start"], hopping=hopping)
    pill(ctx, 540, PILL_Y, TXT["colors"][i], TCOL[i], kfrom(t, L[intro_li]["start"] + 0.8, 0.4), 64)
    orb(ctx, i, t, tf, T)
    burst(ctx, *band_center(i), bk(t, tf + 0.8, 0.7), COL[i], 130)
    if t > tf + 1.2: sparkles(ctx, T, T - t + tf + 1.2, PAL_X[i], PAL_Y, 70, n=6, life=1.8)
    point = ramp(t, fm[0] - 0.2, fm[0] + 0.2) * (1 - ramp(t, lend(sc, find_li) + 0.3, lend(sc, find_li) + 0.7))
    mattw(ctx, T, t, mo, right=0.25 + 1.4 * point, hop=hop_at(t, tf + 0.8, 12, 1.1), look=0.4)
    bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, tf + 0.8, 16, 1.2), wave=(1.5 + 0.3 * math.sin(T * 5)) if tf + 0.8 < t < tf + 2.4 else None)

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    if s == 1:
        # hook: a big rainbow sweeps across the sky right away
        park(ctx, T, rainbow=seq(t, 0.05, 1.3))
        for i in range(6):
            x = 540 + (560 - i * 34) * math.cos(pi + pi * min(1.0, seq(t, 0.05, 1.3) * 1.25 - i * 0.05))
            if 0.1 < t < 1.6:
                sparkles(ctx, T, T0 + 0.2 + i * 0.12, x, 1330 - (560 - i * 34) * 0.7, 40, n=3, life=1.2)
        title(ctx, TXT["title"], t, PURP)
        dots = (0.3, 0.45, 0.6, 0.75, 0.9, 1.05)
        for i in range(6):
            k = kfrom(t, dots[i], 0.45)
            y = 1060 + 12 * math.sin(T * 2.4 + i)
            def d(c, i=i):
                c.new_path(); c.arc(0, 0, 40, 0, 2 * pi); c.set_source_rgba(*hexc(COL[i])); c.fill_preserve()
                c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(7); c.stroke()
                c.new_path(); c.arc(-11, -12, 9, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
            pop(ctx, 330 + i * 84, y, k, 1.0, d)
        bk_ = L[2]["start"]
        bxx = lerp(1250, BX, ease_out((t - bk_) / 1.0)) if t > bk_ else 1300
        if t > bk_:
            draw_at(ctx, bxx - 150, 1300 + 6 * math.sin(T * 2), lambda c: kite(c, fills_upto(0), T), 0.42, 1.0, rot=-0.25)
        mattw(ctx, T, t, mo, wave_on=1.0 - 0.6 * ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.7), look=0.3)
        bunny(ctx, bxx, GROUND, BS, T, hop=hop_at(t, bk_, 22, 1.4))
    elif s == 2:
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        park(ctx, T)
        title2(ctx, t, TXT["kite_t"], ORNG, TXT["six"], PURP, m2[0])
        # the white kite goes onto its stand
        p = ease(seq(t, 0.0, 0.9))
        if p < 1:
            draw_at(ctx, lerp(BX - 150, KX, p), lerp(1300, KY, p), lambda c: kite(c, fills_upto(0), T), lerp(0.42, 1.0, p), 1.0, rot=lerp(-0.25, 0, p))
            ctx.push_group(); stand(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(p)
        else:
            kite_on_stand(ctx, fills_upto(0), T)
        pill(ctx, 540, PILL_Y, TXT["white"], "#7E8792", kfrom(t, L[0]["start"] + 0.9, 0.4) * (1 - ramp(t, m1[1] - 0.3, m1[1])), 60)
        # a rainbow preview shimmers over the kite
        pk = kfrom(t, m1[1] + 0.2, 0.5) * (1 - ramp(t, m2[0] - 0.3, m2[0] + 0.2))
        if pk > 0:
            ctx.push_group(); draw_at(ctx, KX, KY + 5 * math.sin(T * 1.6), lambda c: kite(c, [1.0] * 6, T), 1.0, 1.0)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(0.55 * pk)
            pill(ctx, 540, PILL_Y, TXT["rainbow_kite"], PURP, pk, 58)
        pal = [kfrom(t, m2[0] + 0.3 + i * 0.18, 0.35) for i in range(6)]
        if t > m2[0]:
            ctx.push_group(); palette(ctx, [0.0] * 6, T); ctx.pop_group_to_source(); ctx.paint_with_alpha(kfrom(t, m2[0], 0.4))
            for i in range(6):
                if pal[i] > 0 and t < m2[1]:
                    ctx.new_path(); ctx.arc(PAL_X[i], PAL_Y, 30 * pal[i], 0, 2 * pi); ctx.set_source_rgba(*hexc(COL[i], 0.5 * pal[i] * (1 - ramp(t, m2[1] - 0.4, m2[1])))); ctx.fill()
            pill(ctx, 540, PILL_Y, TXT["find"], GREEN, kfrom(t, m2[1], 0.4), 58)
        mattw(ctx, T, t, mo, left=0.25 + 1.6 * ramp(t, m1[1] - 0.2, m1[1] + 0.3) * (1 - ramp(t, m2[0], m2[0] + 0.4)),
              right=0.25 + 2.0 * ramp(t, m2[1] - 0.2, m2[1] + 0.2), hop=hop_at(t, m1[1], 12, 1.0), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m1[1] + 0.2, 14, 1.2) + hop_at(t, m2[1], 12, 1.0),
              wave=(1.4 + 0.3 * math.sin(T * 5)) if m1[1] + 0.2 < t < m1[1] + 1.8 else None)
    elif s == 3:
        color_scene(ctx, sc, t, T, mo, 0, 0, 1, 2, 1)
    elif s == 4:
        color_scene(ctx, sc, t, T, mo, 1, 0, 1, 2, 1)
    elif s == 5:
        m1 = marks(sc, 2)
        park(ctx, T)
        kite_on_stand(ctx, fills_upto(2), T)
        palette(ctx, fills_upto(2), T)
        title2(ctx, t, TXT["flower_t"], ORNG, TXT["yourturn"], YT, m1[0])
        # Bunny brings the sunflower
        p = ease_out(seq(t, L[0]["start"], 1.2))
        x = lerp(BX - 90, ITEM_X, p)
        draw_at(ctx, x, ITEM_Y - 30 * math.sin(p * pi), lambda c: sunflower(c, T), ISCALE[2], min(1, p * 3))
        pill(ctx, 540, PILL_Y, TXT["whatcolor"], YT, kfrom(t, m1[1], 0.4), 60)
        ear_cue(ctx, 800, 1060, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        point = ramp(t, m1[1] - 0.2, m1[1] + 0.2)
        mattw(ctx, T, t, mo, right=0.25 + 1.4 * point, look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[0]["start"], 12, 1.2))
    elif s == 6:
        m0 = marks(sc, 0); m2 = marks(sc, 2)
        park(ctx, T)
        ty = m0[1] + 0.1; tg = m2[1]
        fills = fills_upto(2); fills[2] = fill_k(t, ty); fills[3] = fill_k(t, tg)
        pal = fills_upto(2); pal[2] = kfrom(t, ty + 1.2, 0.4); pal[3] = kfrom(t, tg + 1.2, 0.4)
        gi, gk = -1, 0.0
        if ty + 0.75 < t < ty + 2.6: gi, gk = 2, 0.5 + 0.5 * math.sin((t - ty) * 5)
        if tg + 0.75 < t < tg + 2.6: gi, gk = 3, 0.5 + 0.5 * math.sin((t - tg) * 5)
        kite_on_stand(ctx, fills, T, gi, gk)
        palette(ctx, pal, T)
        title2(ctx, t, TXT["col_t"][2], TCOL[2], TXT["col_t"][3], TCOL[3], L[1]["start"])
        tout = L[1]["start"] + 0.3
        item(ctx, 2, t, T, -1.0, tout)
        item(ctx, 3, t, T, marks(sc, 2)[0] - 0.2)
        pill(ctx, 540, PILL_Y, TXT["colors"][2], TCOL[2], kfrom(t, m0[1], 0.4) * (1 - ramp(t, m0[3] - 0.3, m0[3])), 64)
        pill(ctx, 540, PILL_Y, TXT["great"], GREEN, kfrom(t, m0[3], 0.4) * (1 - ramp(t, tout - 0.3, tout)), 60)
        pill(ctx, 540, PILL_Y, TXT["colors"][3], TCOL[3], kfrom(t, m2[0], 0.4), 64)
        for i, tt in ((2, ty), (3, tg)):
            orb(ctx, i, t, tt, T)
            burst(ctx, *band_center(i), bk(t, tt + 0.8, 0.7), COL[i], 130)
        if m0[3] < t < m0[3] + 3: floating_hearts(ctx, T, T0 + m0[3], 540, 1150, n=5)
        cheer = ramp(t, m0[3], m0[3] + 0.4) * (1 - ramp(t, tout, tout + 0.4))
        point = ramp(t, m2[0] - 0.2, m2[0] + 0.2) * (1 - ramp(t, tg + 1.0, tg + 1.4))
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer + 1.4 * point, hop=hop_at(t, m0[3], 14, 1.3), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[3], 16, 1.3) + hop_at(t, tg + 0.8, 14, 1.0), wave=2.2 if cheer > 0.5 else None)
    elif s == 7:
        color_scene(ctx, sc, t, T, mo, 4, 0, 1, 2, 1, hopping=True)
        m1 = marks(sc, 1)
        pill(ctx, 790, 1090, TXT["hello"], TCOL[4], kfrom(t, m1[1], 0.4) * (1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"] + 0.2)), 50)
    elif s == 8:
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        park(ctx, T)
        kite_on_stand(ctx, fills_upto(5), T)
        palette(ctx, fills_upto(5), T, hi=5)
        title2(ctx, t, TXT["one_more"], PURP, TXT["yourturn"], YT, m2[0])
        p = ease_out(seq(t, m1[0] + 0.2, 1.2))
        x = lerp(BX - 90, ITEM_X, p)
        draw_at(ctx, x, ITEM_Y - 30 * math.sin(p * pi), grapes, ISCALE[5], min(1, p * 3))
        pill(ctx, 540, PILL_Y, TXT["whatcolor"], YT, kfrom(t, m2[1], 0.4), 60)
        ear_cue(ctx, 800, 1060, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        point = ramp(t, m2[1] - 0.2, m2[1] + 0.2)
        mattw(ctx, T, t, mo, right=0.25 + 1.4 * point, look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m1[0], 12, 1.2) + hop_at(t, L[0]["start"], 10, 0.9))
    elif s == 9:
        m0 = marks(sc, 0)
        park(ctx, T)
        tp = m0[1] + 0.1
        fills = fills_upto(5); fills[5] = fill_k(t, tp)
        pal = fills_upto(5); pal[5] = kfrom(t, tp + 1.2, 0.4)
        gk = (0.5 + 0.5 * math.sin((t - tp) * 5)) if tp + 0.75 < t < tp + 2.6 else 0.0
        done = L[1]["start"]
        if t > done:   # the whole kite shimmers stripe by stripe
            gi = int(((t - done) * 6) % 6); gk = 0.5
        else:
            gi = 5
        kite_on_stand(ctx, fills, T, gi, gk)
        palette(ctx, pal, T)
        title2(ctx, t, TXT["col_t"][5], TCOL[5], TXT["rainbow_kite"], PURP, done)
        item(ctx, 5, t, T, -1.0, done + 0.3)
        pill(ctx, 540, PILL_Y, TXT["colors"][5], TCOL[5], kfrom(t, m0[1], 0.4) * (1 - ramp(t, m0[3] - 0.3, m0[3])), 64)
        pill(ctx, 540, PILL_Y, TXT["great"], GREEN, kfrom(t, m0[3], 0.4) * (1 - ramp(t, done - 0.2, done + 0.1)), 60)
        pill(ctx, 540, PILL_Y, TXT["thanks"], PINK, kfrom(t, L[2]["start"], 0.4), 60)
        orb(ctx, 5, t, tp, T)
        burst(ctx, *band_center(5), bk(t, tp + 0.8, 0.7), COL[5], 130)
        if t > done:
            sparkles(ctx, T, T0 + done, KX, KY, 230, n=8, life=2.6)
        if t > L[2]["start"]:
            floating_hearts(ctx, T, T0 + L[2]["start"], 540, 1120, n=6, life=3.2)
        cheer = ramp(t, done, done + 0.4)
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)),
              right=0.25 + 2.0 * cheer * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), wave_on=ramp(t, L[2]["start"], L[2]["start"] + 0.4),
              hop=hop_at(t, done, 14, 1.4) + hop_at(t, m0[3], 10, 1.0), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, done, 18, 1.6) + hop_at(t, m0[3], 12, 1.0), wave=(2.0 + 0.3 * math.sin(T * 6)) if t > done else None)
    elif s == 10:
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        park(ctx, T, rainbow=seq(t, L[2]["start"] - 0.3, 1.6))
        title2(ctx, t, TXT["fly_t"], ORNG, TXT["say"], PURP, m1[0])
        # up, up, up: the kite rises a step on each "up"
        up = sum(ease(seq(t, m, 0.6)) for m in m0[1:4]) / 3
        kx = lerp(700, 560, up) + 30 * math.sin(T * 0.9) * up
        ky = lerp(1180, 830, up) + 14 * math.sin(T * 1.7)
        ks = lerp(0.55, 0.82, up)
        gi, gk = -1, 0.0
        cm = m1[1:7]
        for j, m in enumerate(cm):
            if m - 0.1 <= t < (cm[j + 1] - 0.1 if j < 5 else m + 1.2):
                gi, gk = j, 0.6 + 0.4 * math.sin((t - m) * 6)
        hx, hy = BX - 80, GROUND - 92 + 4 * math.sin(T * 2.2 + 1.3)
        ctx.new_path(); ctx.move_to(hx, hy)
        ctx.curve_to(hx - 60, hy - 120, kx + 40, ky + KB * ks + 200, kx, ky + KB * ks * 0.2)
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(4); ctx.stroke()
        draw_at(ctx, kx, ky, lambda c: kite(c, [1.0] * 6, T, gi, gk, tail=1.0), ks, 1.0, rot=0.1 * math.sin(T * 1.3))
        pill(ctx, 540, 1250, TXT["up"], ORNG, kfrom(t, m0[1], 0.4) * (1 - ramp(t, m1[0] - 0.3, m1[0])), 58)
        if gi >= 0 and t < cm[5] + 1.2:
            m = cm[gi]
            pill(ctx, 540, 1250, TXT["colors"][gi], TCOL[gi], kfrom(t, m - 0.1, 0.3), 66)
        if t > L[2]["start"]:
            pill(ctx, 540, 1250, TXT["hooray"], PINK, kfrom(t, L[2]["start"], 0.4), 62)
            floating_hearts(ctx, T, T0 + L[2]["start"], 540, 1150, n=6, life=3.2)
            sparkles(ctx, T, T0 + L[2]["start"], kx, ky, 200, n=8)
        cheer = ramp(t, L[2]["start"], L[2]["start"] + 0.4)
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 1.2 * ramp(t, m1[0], m1[0] + 0.3) * (1 - cheer) + 2.0 * cheer + 0.2 * beat(t, cm, 0.4),
              hop=hop_at(t, L[2]["start"], 14, 1.5) + 5 * beat(t, cm, 0.45), look=0.5)
        bunny(ctx, BX, GROUND, BS, T, flip=True, wave=1.5 + 0.1 * math.sin(T * 3), hop=hop_at(t, m0[1], 8, 2.2) + hop_at(t, L[2]["start"], 14, 1.5))
    elif s == 11:
        park(ctx, T, rainbow=1.0)
        dim(ctx, 0.38)
        title(ctx, TXT["rem_t"], t, GREEN)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        xs = (215, 505, 795); ys = (830, 1125)
        for i in range(6):
            x, y = xs[i % 3], ys[i // 3]
            k = kfrom(t, m1[i] - 0.1, 0.45); ik = kfrom(t, m2[i] - 0.1, 0.45)
            on = (m2[i] - 0.1 < t < (m2[i + 1] - 0.1 if i < 5 else lend(sc, 2) + 0.3))
            if on: glow(ctx, x, y, 170, 0.6, T)
            def d(c, i=i, ik=ik):
                w, h = 250, 270
                rrect(c, -w / 2, -h / 2, w, h, 30); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
                c.set_source_rgba(*hexc(TCOL[i])); c.set_line_width(8); c.stroke()
                c.save(); rrect(c, -w / 2, -h / 2, w, h, 30); c.clip()
                c.new_path(); c.rectangle(-w / 2, -h / 2, w, 82); c.set_source_rgba(*hexc(COL[i])); c.fill(); c.restore()
                fit_text(c, TXT["colors"][i], 0, -h / 2 + 58, 50, w - 30, "#FFFFFF" if i != 2 else "#6B4A1A")
                if ik > 0:
                    c.save(); c.translate(0, 118); s_ = (0.55 + 0.45 * ease_out(ik)) * (1.55, 1.25, 0.62, 1.35, 1.3, 0.92)[i]; c.scale(s_, s_)
                    c.push_group(); ITEMS[i](c, T); c.pop_group_to_source(); c.paint_with_alpha(min(1, ik * 1.6)); c.restore()
            pp = 1 + 0.1 * beat(t, [m1[i], m2[i]], 0.5)
            pop(ctx, x, y, k, pp, d)
            burst(ctx, x, y, bk(t, m1[i], 0.6), COL[i], 150)
        mattw(ctx, T, t, mo, x=125, s=0.5, ground=GROUND + 60, right=0.25 + 0.3 * beat(t, m2, 0.5), hop=4 * beat(t, m1, 0.45))
        bunny(ctx, 950, GROUND + 60, 0.38, T, hop=4 * beat(t, m1, 0.5), wave=(1.2 + 0.4 * math.sin(T * 7)) if t > lend(sc, 2) else None)
    elif s == 12:
        park(ctx, T, rainbow=1.0, evening=ramp(t, 0, 6) * 0.6)
        title2(ctx, t, TXT["title"], PURP, TXT["bye_t"], ORNG, L[1]["start"])
        kx = 560 + 30 * math.sin(T * 0.9); ky = 840 + 16 * math.sin(T * 1.7); ks = 0.8
        hx, hy = BX - 80, GROUND - 92 + 4 * math.sin(T * 2.2 + 1.3)
        ctx.new_path(); ctx.move_to(hx, hy)
        ctx.curve_to(hx - 60, hy - 120, kx + 40, ky + KB * ks + 200, kx, ky + KB * ks * 0.2)
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(4); ctx.stroke()
        draw_at(ctx, kx, ky, lambda c: kite(c, [1.0] * 6, T, tail=1.0), ks, 1.0, rot=0.1 * math.sin(T * 1.3))
        on = ramp(t, 0.2, 0.7)
        mattw(ctx, T, t, mo, wave_on=on, look=0.3)
        bunny(ctx, BX, GROUND, BS, T, flip=True, wave=1.4 + 0.25 * math.sin(T * 2 * pi * 0.9))
        if t > L[1]["start"]:
            floating_hearts(ctx, T, T0 + L[1]["start"], 540, 1180, n=5, life=3.5)
    caption(ctx, sc, t)
