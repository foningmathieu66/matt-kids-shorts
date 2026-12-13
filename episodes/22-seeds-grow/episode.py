"""Episode 22: How Seeds Grow with Matt — a growing game in a sunny greenhouse.
Bunny finds a tiny seed and plants it in a glass jar, so we can see inside.
Game 1: "What does a seed need?" (soil, water, sun... and a teddy bear?).
Then the seed grows: roots, sprout, leaves, bud, a big sunflower.
Game 2: Bunny mixed up the pictures: which one comes first?"""
from lib import *

TITLE = "How Seeds Grow with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn|how a tiny seed|grows into a plant!"),
    (1, N, "Let's play a growing game!"),
    (2, N, "Look!|Bunny found a tiny seed."),
    (2, N, "A seed is where a plant begins."),
    (2, M, "Let's plant it in the soil!"),
    (2, N, "Pop the seed in.|Cover it up.|Pat, pat, pat!"),
    (3, N, "What does a seed need to grow?"),
    (3, N, "Here are four things.|Soil,|water,|sun,|and a teddy bear!"),
    (3, N, "Your turn!|What does the seed drink?"),
    (4, N, "Hmm...|Water!|Great job!|Drip, drip, drip."),
    (4, N, "Your turn!|What gives the seed warm light?"),
    (5, N, "Let's see...|The sun!|Wonderful!"),
    (5, N, "And does a seed need a teddy bear?"),
    (5, M, "No!|Teddy is for hugs!"),
    (5, N, "A seed needs soil,|water,|and sun."),
    (6, N, "Now, watch the seed grow!"),
    (6, N, "Roots grow down,|down,|down."),
    (6, N, "A tiny sprout pops up!|Hello, sprout!"),
    (6, M, "It's growing!"),
    (7, N, "Then come the leaves.|One leaf,|two leaves!"),
    (7, N, "Your turn!|Stretch up tall,|like a growing plant!"),
    (7, N, "Up,|up,|up!|Great stretching!"),
    (8, N, "Look at the top.|A little bud!"),
    (8, N, "The bud opens,|and pop!|A beautiful flower!"),
    (8, M, "Our seed grew into a sunflower!"),
    (9, N, "Oops!|Bunny mixed up the pictures!"),
    (9, N, "Flower,|seed,|leaves,|sprout."),
    (9, N, "Your turn!|Which one comes first?"),
    (10, N, "Hmm...|The seed!|Great job!"),
    (10, N, "Then sprout,|leaves,|and flower!"),
    (11, N, "Let's remember!"),
    (11, N, "Seed,|sprout,|leaves,|flower!"),
    (11, N, "Plants need soil,|water,|and sun."),
    (11, M, "You did great today!"),
    (12, N, "Bye-bye, sunflower!|Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Seeds Grow!", hook="How does it grow?", seedplant="Seed to plant!", game="Growing game!",
    found_t="Bunny's Seed", tiny="A tiny seed!", seed_w="Seed", begins="A plant begins!", plant_t="Plant It!",
    plantit="Let's plant it!", popin="Pop it in!", cover="Cover it up!", pat="Pat, pat, pat!",
    need_t="What Does It Need?", four="Four things", yourturn="Your Turn!", drink="What does it drink?",
    great_t="Great Job!", water_ans="Water!", great="Great job!", drip="Drip, drip, drip!", light="Warm light?",
    sun_t="The Sun!", sun_ans="The sun!", wonderful="Wonderful!", teddyq="A teddy bear?", hugs="Teddy is for hugs!",
    needs_t="Soil, Water, Sun", needs="Soil, water, sun!",
    needs_w=["Soil", "Water", "Sun", "Teddy"],
    grow_t="Watch It Grow!", roots="Roots grow down", down3="Down, down, down!", sprout_t="Hello, Sprout!",
    sprout="A tiny sprout!", growing="It's growing!",
    leaves_t="Leaves!", leaf1="One leaf", leaf2="Two leaves!", stretch="Stretch up tall!", up3="Up, up, up!",
    stretching="Great stretching!",
    bud_t="A Little Bud", bud="A little bud!", pop="Pop!", flower="A beautiful flower!", sunflower_t="Sunflower!",
    mixed_t="Oops! Mixed Up!", mixed="Mixed up!", first="Which comes first?",
    seed_ans="The seed!", order_t="In Order!",
    stages=["Seed", "Sprout", "Leaves", "Flower"],
    rem_t="Let's Remember!", did="You did great!", bye_t="Bye-Bye, Friends!",
)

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
    tw = min(ctx.text_extents(w).x_advance, 600)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 600, col)

PILL_X, PILL_Y = 520, 690

def pill(ctx, x, y, w, col, k, size=58):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def pills(ctx, t, items, y=None, size=58, x=None):
    """items: (label, color, t_in, t_out) shown one after another in the same spot."""
    y = PILL_Y if y is None else y; x = PILL_X if x is None else x
    for lab, col, a, b in items:
        pill(ctx, x, y, lab, col, kfrom(t, a, 0.4) * (1 - ramp(t, b - 0.25, b)), size)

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

# ---------------- colors ----------------
GREEN, ORNG, BLUE, PINK, YT, BROWN, GOLD = "#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C", "#8A5A2B", "#E89A12"
NCOL = [BROWN, BLUE, GOLD, PINK]                  # soil, water, sun, teddy
SCOL = ["#8A5A2B", "#4CAF50", "#2E8B3E", "#E89A12"]  # seed, sprout, leaves, flower

# ---------------- layout ----------------
MX, MS = 170, 0.7
BX, BS = 850, 0.5
JX, JT, JB, JW = 520, 1195, 1490, 150     # glass jar
SOIL_Y = 1290
SX, SY = 520, 1392                         # where the seed sleeps
SUNP = (860, 655)

def mattw(ctx, T, t, mo, x=None, s=None, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def bunny_paw(T, x, s, w, hop=0.0):
    """Paw position for a flipped Bunny (waving arm on the left side)."""
    bob = math.sin(T * 2.2 + 1.3) * 4
    return (x - s * (78 + 78 * math.sin(w)), GROUND - hop + s * (-185 + bob + 78 * math.cos(w)))

# ---------------- props ----------------
def seed_shape(c, s=1.0):
    c.save(); c.scale(s, s)
    c.new_path(); c.move_to(0, -30); c.curve_to(20, -26, 22, 14, 0, 30); c.curve_to(-22, 14, -20, -26, 0, -30); c.close_path()
    fs(c, "#4A4650", "#2A2630", 4)
    c.save(); c.new_path(); c.move_to(0, -30); c.curve_to(20, -26, 22, 14, 0, 30); c.curve_to(-22, 14, -20, -26, 0, -30); c.close_path(); c.clip()
    for dx in (-9, 0, 9):
        c.new_path(); c.move_to(dx * 0.6, -26); c.curve_to(dx * 1.3, -8, dx * 1.3, 10, dx * 0.6, 28)
        c.set_source_rgba(*hexc("#E8E4DA", 0.85)); c.set_line_width(3.5); c.stroke()
    c.restore()
    ellipse(c, -6, -12, 4, 8, 0.3); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    c.restore()

def leaf(c, x, y, s, d=1, rot=0.0):
    """Leaf attached at (x, y), pointing right (d=1) or left (d=-1)."""
    if s <= 0: return
    c.save(); c.translate(x, y); c.scale(s * d, s); c.rotate(-0.35 + rot)
    c.new_path(); c.move_to(0, 0); c.curve_to(30, -38, 95, -36, 120, 0); c.curve_to(95, 30, 30, 30, 0, 0); c.close_path()
    fs(c, "#5CBF5C", "#2E7A2E", 4)
    c.new_path(); c.move_to(4, 0); c.curve_to(40, -4, 80, -4, 112, 0); c.set_source_rgba(*hexc("#2E7A2E", 0.6)); c.set_line_width(3); c.stroke()
    c.restore()

def sunflower(c, r, op, T, seeds_glow=0.0, rot=0.0):
    """Sunflower head at 0,0. op: 0 = closed bud, 1 = wide open."""
    c.save(); c.rotate(rot + 0.04 * math.sin(T * 1.2))
    # green back
    for i in range(10):
        a = i * 2 * pi / 10 + 0.3
        ellipse(c, math.cos(a) * r * 0.45, math.sin(a) * r * 0.45, r * 0.32, r * 0.14, a); fs(c, "#5CBF5C", "#2E7A2E", 3)
    if op > 0.02:
        for layer, col, off in ((0, "#FFB627", pi / 16), (1, "#FFD23F", 0.0)):
            for i in range(16):
                a = i * 2 * pi / 16 + off
                d = r * (0.42 + 0.36 * op)
                ellipse(c, math.cos(a) * d, math.sin(a) * d, r * 0.42 * op + 4, r * 0.15 * min(1, op * 1.5) + 3, a)
                fs(c, col, "#C9821A", 3)
    cr = r * (0.36 + 0.14 * op)
    c.new_path(); c.arc(0, 0, cr, 0, 2 * pi); fs(c, "#7A4A26", "#4A2A12", 4)
    for i in range(34):
        a = i * 2.39996; d = cr * 0.85 * math.sqrt((i + 0.5) / 34)
        c.new_path(); c.arc(math.cos(a) * d, math.sin(a) * d, cr * 0.075, 0, 2 * pi)
        c.set_source_rgba(*hexc("#FFE58A" if seeds_glow > 0.5 else "#5A3418", 0.95)); c.fill()
    c.restore()

def bud(c, s):
    c.save(); c.scale(s, s)
    c.new_path(); c.move_to(0, 34); c.curve_to(-38, 20, -30, -30, 0, -44); c.curve_to(30, -30, 38, 20, 0, 34); c.close_path()
    fs(c, "#6FCB5F", "#2E7A2E", 4)
    for d in (-1, 1):
        c.new_path(); c.move_to(0, 30); c.curve_to(d * 26, 10, d * 22, -20, d * 4, -36)
        c.set_source_rgba(*hexc("#2E7A2E", 0.55)); c.set_line_width(3); c.stroke()
    c.new_path(); c.move_to(-6, -38); c.line_to(0, -50); c.line_to(6, -38); c.set_source_rgba(*hexc("#FFD23F")); c.fill()
    c.restore()

def partial_poly(c, pts, f):
    if f <= 0: return
    segs = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    tot = sum(segs) * f
    c.new_path(); c.move_to(*pts[0])
    for i, L in enumerate(segs):
        if tot <= 0: break
        p = min(1, tot / L); tot -= L
        c.line_to(lerp(pts[i][0], pts[i + 1][0], p), lerp(pts[i][1], pts[i + 1][1], p))

ROOTS = [[(520, 1412), (516, 1432), (525, 1452), (518, 1476)],
         [(516, 1410), (498, 1424), (476, 1438), (458, 1462)],
         [(524, 1410), (544, 1426), (566, 1440), (584, 1464)],
         [(510, 1414), (494, 1446), (488, 1474)],
         [(530, 1414), (548, 1450), (556, 1476)]]

def stem_top(T, h):
    return (SX + math.sin(T * 1.1) * 5 * (h / 390), SOIL_Y - h)

def plant(ctx, T, roots=0.0, sprout=0.0, stem=0.0, l1=0.0, l2=0.0, budk=0.0, bloom=0.0, seed_glow=0.0, fr=105, seeds_glow=0.0):
    """Everything that grows in the jar. Draw between jar(back) and jar(front)."""
    # seed and roots (inside the soil, seen through the glass)
    ctx.save(); rrect(ctx, JX - JW + 6, SOIL_Y - 30, 2 * JW - 12, JB - SOIL_Y + 24, 34); ctx.clip()
    if seed_glow > 0: glow(ctx, SX, SY, 60, seed_glow, T)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, pts in enumerate(ROOTS):
        f = max(0, min(1, roots * 1.25 - (0.25 if i >= 3 else 0)))
        partial_poly(ctx, pts, f); ctx.set_source_rgba(*hexc("#F1E2BE")); ctx.set_line_width(6 if i < 3 else 4); ctx.stroke()
    ctx.restore()
    draw_at(ctx, SX, SY, seed_shape, 0.8)
    h = 70 * sprout + 320 * stem
    if sprout > 0:
        tx, ty = stem_top(T, h)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for lw, col in ((17, "#2E7A2E"), (11, "#6CC85A")):
            ctx.new_path(); ctx.move_to(SX, SY - 18)
            ctx.curve_to(SX - 4, SOIL_Y + 30, tx - 8, lerp(SOIL_Y, ty, 0.5), tx, ty)
            ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(lw); ctx.stroke()
        # baby leaves stay low once the stem grows
        cy = SOIL_Y - min(h, 70); cx = SX + (tx - SX) * min(1, 70 / max(h, 1))
        for d in (-1, 1):
            ctx.save(); ctx.translate(cx, cy); ctx.scale(d * sprout, sprout); ctx.rotate(-0.5)
            ellipse(ctx, 26, 0, 28, 13); fs(ctx, "#7DD36A", "#2E7A2E", 3); ctx.restore()
        if h > 150:
            y1 = SOIL_Y - (90 + 0.25 * h); y2 = SOIL_Y - (110 + 0.45 * h)
            leaf(ctx, lerp(SX, tx, (SOIL_Y - y1) / h), y1, 0.9 * l1, 1)
            leaf(ctx, lerp(SX, tx, (SOIL_Y - y2) / h), y2, 0.9 * l2, -1)
        if budk > 0 and bloom < 0.3:
            draw_at(ctx, tx, ty - 20, lambda c: bud(c, 1.0), budk, 1 - ramp(bloom, 0.0, 0.3))
        if bloom > 0:
            draw_at(ctx, tx, ty - 10, lambda c: sunflower(c, fr, bloom, T, seeds_glow), 0.6 + 0.4 * ease_out(bloom), min(1, bloom * 3))

def jar(ctx, T, part):
    if part == "back":
        rrect(ctx, JX - JW, JT, 2 * JW, JB - JT, 40); ctx.set_source_rgba(*hexc("#E6F4FF", 0.55)); ctx.fill()
        ctx.save(); rrect(ctx, JX - JW + 6, JT, 2 * JW - 12, JB - JT - 6, 34); ctx.clip()
        ctx.new_path(); ctx.move_to(JX - JW, SOIL_Y)
        for i in range(7):
            ctx.line_to(JX - JW + i * 50 + 25, SOIL_Y - 6 + 6 * (i % 2)); ctx.line_to(JX - JW + (i + 1) * 50, SOIL_Y)
        ctx.line_to(JX + JW, JB); ctx.line_to(JX - JW, JB); ctx.close_path(); ctx.set_source_rgba(*hexc("#7A4E2D")); ctx.fill()
        for j, y in enumerate((1330, 1372, 1420, 1462)):
            ctx.new_path(); ctx.move_to(JX - JW, y); ctx.curve_to(JX - 60, y - 8, JX + 60, y + 8, JX + JW, y)
            ctx.set_source_rgba(*hexc("#5E3A20", 0.35)); ctx.set_line_width(5); ctx.stroke()
        for px, py in ((420, 1340), (610, 1360), (450, 1450), (600, 1440), (560, 1320), (470, 1395)):
            ctx.new_path(); ctx.arc(px, py, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#A0785A")); ctx.fill()
        ctx.restore()
    else:
        rrect(ctx, JX - JW + 20, JT + 40, 16, JB - JT - 90, 8); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
        rrect(ctx, JX + JW - 40, JT + 60, 10, 90, 5); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()
        rrect(ctx, JX - JW, JT, 2 * JW, JB - JT, 40); ctx.set_source_rgba(*hexc("#7FA8C4", 0.9)); ctx.set_line_width(6); ctx.stroke()
        rrect(ctx, JX - JW - 12, JT - 14, 2 * JW + 24, 28, 14); ctx.set_source_rgba(*hexc("#F2FAFF", 0.92)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc("#7FA8C4", 0.9)); ctx.set_line_width(5); ctx.stroke()

def soil_mound(c, k):
    if k <= 0: return
    ellipse(c, SX, SOIL_Y - 4, 60 * k, 16 * k); c.set_source_rgba(*hexc("#6A4226")); c.fill()

def water_can(c, T=0.0):
    c.new_path(); c.move_to(30, -10); c.line_to(105, -55); c.line_to(112, -44); c.line_to(42, 8); c.close_path(); fs(c, "#5BB0F0", "#2F78C4", 4)
    ellipse(c, 110, -52, 12, 8, -0.6); fs(c, "#5BB0F0", "#2F78C4", 3)
    c.new_path(); c.arc(-10, -40, 40, pi, 2 * pi); c.set_source_rgba(*hexc("#2F78C4")); c.set_line_width(10); c.stroke()
    rrect(c, -60, -40, 100, 90, 20); fs(c, "#6EBFF5", "#2F78C4", 5)
    ellipse(c, -30, -10, 10, 20, 0.2); c.set_source_rgba(1, 1, 1, 0.5); c.fill()

def sun_icon(c, T=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(10):
        a = i * pi / 5 + T * 0.4
        c.new_path(); c.move_to(48 * math.cos(a), 48 * math.sin(a)); c.line_to(66 * math.cos(a), 66 * math.sin(a))
        c.set_source_rgba(*hexc("#FFB627")); c.set_line_width(10); c.stroke()
    c.new_path(); c.arc(0, 0, 40, 0, 2 * pi); fs(c, "#FFD23F", "#E89A12", 4)

def soil_icon(c, T=0.0):
    c.new_path(); c.move_to(-60, -20); c.line_to(60, -20); c.line_to(44, 55); c.line_to(-44, 55); c.close_path(); fs(c, "#D9784A", "#9A4A2A", 4)
    rrect(c, -66, -30, 132, 20, 8); fs(c, "#E58A5A", "#9A4A2A", 3)
    c.new_path(); c.move_to(-56, -28); c.curve_to(-40, -62, 40, -62, 56, -28); c.close_path(); fs(c, "#7A4E2D", "#4A2A12", 3)
    for px, py in ((-20, -40), (12, -46), (30, -36)):
        c.new_path(); c.arc(px, py, 5, 0, 2 * pi); c.set_source_rgba(*hexc("#A0785A")); c.fill()

def teddy(c, T=0.0):
    B, L, LT = "#B9804F", "#7A5230", "#EAD0A8"
    for ex in (-36, 36):
        c.new_path(); c.arc(ex, -62, 20, 0, 2 * pi); fs(c, B, L, 4)
        c.new_path(); c.arc(ex, -62, 10, 0, 2 * pi); c.set_source_rgba(*hexc(LT)); c.fill()
    ellipse(c, 0, 40, 46, 46); fs(c, B, L, 4)
    ellipse(c, 0, 46, 26, 26); c.set_source_rgba(*hexc(LT)); c.fill()
    for ax in (-44, 44):
        ellipse(c, ax, 30, 15, 24, 0.3 if ax < 0 else -0.3); fs(c, B, L, 3)
    for fx in (-24, 24):
        ellipse(c, fx, 82, 18, 13); fs(c, B, L, 3)
    c.new_path(); c.arc(0, -28, 44, 0, 2 * pi); fs(c, B, L, 4)
    ellipse(c, 0, -14, 19, 14); c.set_source_rgba(*hexc(LT)); c.fill()
    ellipse(c, 0, -20, 7, 5); c.set_source_rgba(*hexc("#3A2A20")); c.fill()
    for ex in (-15, 15):
        c.new_path(); c.arc(ex, -36, 5, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
    c.new_path(); c.arc(0, -12, 8, pi * 0.2, pi * 0.8); c.set_source_rgba(*hexc("#3A2A20")); c.set_line_width(3); c.stroke()
    for ex in (-26, 26):
        c.new_path(); c.arc(ex, -18, 7, 0, 2 * pi); c.set_source_rgba(*hexc("#F28C9B", 0.5)); c.fill()
    # little bow
    for d in (-1, 1):
        c.new_path(); c.move_to(0, 12); c.line_to(d * 20, 2); c.line_to(d * 20, 22); c.close_path(); fs(c, "#F28CB0", "#C04878", 2)
    c.new_path(); c.arc(0, 12, 5, 0, 2 * pi); c.set_source_rgba(*hexc("#C04878")); c.fill()

NEED_ICONS = [soil_icon, water_can, sun_icon, teddy]

# stage icons for the picture cards
def mound(c):
    ellipse(c, 0, 52, 62, 16); c.set_source_rgba(*hexc("#7A4E2D")); c.fill()

def icon_seed(c, T=0.0):
    mound(c); draw_at(c, 0, 0, seed_shape, 1.5)

def _stem(c, top):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, col in ((13, "#2E7A2E"), (8, "#6CC85A")):
        c.new_path(); c.move_to(0, 50); c.curve_to(-4, 20, 4, top + 20, 0, top); c.set_source_rgba(*hexc(col)); c.set_line_width(lw); c.stroke()

def icon_sprout(c, T=0.0):
    mound(c); _stem(c, 0)
    for d in (-1, 1):
        c.save(); c.translate(0, 0); c.scale(d, 1); c.rotate(-0.5); ellipse(c, 24, 0, 26, 12); fs(c, "#7DD36A", "#2E7A2E", 3); c.restore()

def icon_leaves(c, T=0.0):
    mound(c); _stem(c, -58)
    leaf(c, 0, 14, 0.55, 1); leaf(c, 0, -22, 0.55, -1)
    for d in (-1, 1):
        c.save(); c.translate(0, -58); c.scale(d, 1); c.rotate(-0.5); ellipse(c, 18, 0, 18, 9); fs(c, "#7DD36A", "#2E7A2E", 3); c.restore()

def icon_flower(c, T=0.0):
    mound(c); _stem(c, -40); leaf(c, 0, 22, 0.45, 1)
    draw_at(c, 0, -38, lambda cc: sunflower(cc, 48, 1.0, T), 1.0)

STAGE_ICONS = [icon_seed, icon_sprout, icon_leaves, icon_flower]

def card(c, label, icon, col, T, w=200, h=220, check=0.0, qmark=False):
    rrect(c, -w / 2 + 6, -h / 2 + 9, w, h, 30); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 30); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(8); c.stroke()
    if qmark:
        text(c, "?", 0, 40, 130, YT)
    else:
        c.save(); rrect(c, -w / 2, -h / 2, w, h, 30); c.clip()
        c.new_path(); c.rectangle(-w / 2, h / 2 - h * 0.25, w, h * 0.25); c.set_source_rgba(*hexc(col)); c.fill(); c.restore()
        fit_text(c, label, 0, h / 2 - h * 0.075, 44 * h / 220, w - 24, "#FFFFFF")
        draw_at(c, 0, -h * 0.13, lambda cc: icon(cc, T), 0.82 * h / 220)
    if check > 0:
        c.save(); c.translate(w / 2 - 14, -h / 2 + 14); s = ease_out(check); c.scale(s, s)
        c.new_path(); c.arc(0, 0, 30, 0, 2 * pi); fs(c, "#3FB34D", "#1E7A2A", 4)
        c.new_path(); c.move_to(-13, 0); c.line_to(-3, 11); c.line_to(15, -10)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgba(1, 1, 1, 1); c.set_line_width(7); c.stroke(); c.restore()

def hand_up(c, T=0.0):
    c.save(); c.translate(0, -10 * abs(math.sin(T * 3)))
    rrect(c, -9, -96, 18, 70, 9); fs(c, "#F2C29A", "#B07A55", 3)
    ellipse(c, 0, 0, 36, 32); fs(c, "#F2C29A", "#B07A55", 3)
    for fx in (-14, 4, 20):
        ellipse(c, fx, -24, 10, 12); fs(c, "#F2C29A", "#B07A55", 3)
    c.restore()

def pat_hand(c, T=0.0):
    ellipse(c, 0, 0, 36, 22); fs(c, "#F2C29A", "#B07A55", 3)
    for j, fx in enumerate((-24, -8, 8, 24)):
        ellipse(c, fx, -18, 9, 14); fs(c, "#F2C29A", "#B07A55", 3)

def drops(ctx, T, t0, t, x0, y0, x1, y1, n=3):
    for i in range(n):
        tt = t - t0 - i * 0.18
        if tt < 0 or tt > 0.7: continue
        p = ease(tt / 0.7)
        x = lerp(x0, x1, p) + (i - 1) * 10; y = lerp(y0, y1, p)
        ctx.new_path(); ctx.move_to(x, y - 16); ctx.curve_to(x + 12, y, x + 10, y + 12, x, y + 12); ctx.curve_to(x - 10, y + 12, x - 12, y, x, y - 16)
        ctx.close_path(); ctx.set_source_rgba(*hexc("#5BB0F0", 0.95 * (1 - ramp(tt, 0.55, 0.7)))); ctx.fill()

# ---------------- the greenhouse ----------------
FERNS = [(40, 1470, 1.0), (1040, 1480, 0.9), (330, 1495, 0.6)]

def small_pot(ctx, x, y, s, col, T, flower="#FF8FA8"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    sw = math.sin(T * 1.1 + x) * 3
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for a in (-0.4, 0.0, 0.4):
        ctx.new_path(); ctx.move_to(0, -50); ctx.line_to(math.sin(a) * 60 + sw, -50 - math.cos(a) * 70); ctx.set_source_rgba(*hexc("#3E8A35")); ctx.set_line_width(6); ctx.stroke()
        for k in range(5):
            ctx.new_path(); ctx.arc(math.sin(a) * 60 + sw + 10 * math.cos(k * 1.26), -50 - math.cos(a) * 70 + 10 * math.sin(k * 1.26), 9, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(flower)); ctx.fill()
        ctx.new_path(); ctx.arc(math.sin(a) * 60 + sw, -50 - math.cos(a) * 70, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A")); ctx.fill()
    ctx.new_path(); ctx.move_to(-45, -55); ctx.line_to(45, -55); ctx.line_to(34, 0); ctx.line_to(-34, 0); ctx.close_path(); fs(ctx, col, "#9A4A2A", 4)
    rrect(ctx, -50, -62, 100, 16, 6); fs(ctx, col, "#9A4A2A", 3)
    ctx.restore()

def hanging(ctx, x, y, T):
    ctx.set_line_width(3); ctx.set_source_rgba(*hexc("#8A6A50"))
    for d in (-30, 30):
        ctx.new_path(); ctx.move_to(x, y - 120); ctx.line_to(x + d, y); ctx.stroke()
    sw = math.sin(T * 0.9 + x) * 4
    for j, dx in enumerate((-30, -10, 12, 32)):
        L = 70 + (j % 2) * 40
        for k in range(5):
            yy = y + 10 + k * L / 5
            ellipse(ctx, x + dx + sw * k / 5 + (6 if k % 2 else -6), yy, 12, 7, 0.6 if k % 2 else -0.6)
            ctx.set_source_rgba(*hexc("#5DB35A" if k % 2 else "#79C774")); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 42, y - 6); ctx.line_to(x + 42, y - 6); ctx.line_to(x + 30, y + 30); ctx.line_to(x - 30, y + 30); ctx.close_path()
    fs(ctx, "#E58A5A", "#9A4A2A", 3)

def greenhouse(ctx, T, sun_k=0.0, beam=0.0, hang=True):
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc("#B8E4FA")[:3]); g.add_color_stop_rgb(1, *hexc("#F4FBEA")[:3])
    ctx.set_source(g); ctx.paint()
    # sun outside the glass
    x, y = SUNP
    if sun_k > 0: glow(ctx, x, y, 170, sun_k, T, "#FFE58A")
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(10):
        a = i * pi / 5 + T * 0.15
        ctx.new_path(); ctx.move_to(x + 66 * math.cos(a), y + 66 * math.sin(a)); ctx.line_to(x + 86 * math.cos(a), y + 86 * math.sin(a))
        ctx.set_source_rgba(*hexc("#FFD95A")); ctx.set_line_width(9); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, 54, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    # far trees outside
    for i, (tx, r) in enumerate(((60, 90), (200, 70), (980, 95), (700, 60))):
        ctx.new_path(); ctx.arc(tx, 1250, r, pi, 2 * pi); ctx.set_source_rgba(*hexc("#A9DCA0")); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1250, W, 140); ctx.set_source_rgba(*hexc("#B9E3AE")); ctx.fill()
    # glass tint and frame
    ctx.new_path(); ctx.rectangle(0, 160, W, 1230); ctx.set_source_rgba(*hexc("#DDF5E6", 0.25)); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.9)
    for mx in (0, 270, 540, 810, 1080):
        ctx.new_path(); ctx.rectangle(mx - 7, 160, 14, 1230); ctx.fill()
    for my in (160, 960):
        ctx.new_path(); ctx.rectangle(0, my - 7, W, 14); ctx.fill()
    for mx in (0, 270, 540, 810):     # glass shine
        ctx.new_path(); ctx.move_to(mx + 40, 1000); ctx.line_to(mx + 80, 1000); ctx.line_to(mx + 150, 1200); ctx.line_to(mx + 110, 1200); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    if beam > 0:
        ctx.new_path(); ctx.move_to(x - 30, y + 40); ctx.line_to(x + 30, y + 40); ctx.line_to(640, SOIL_Y - 20); ctx.line_to(400, SOIL_Y - 20); ctx.close_path()
        gg = cairo.LinearGradient(x, y, 520, SOIL_Y)
        gg.add_color_stop_rgba(0, *hexc("#FFE58A")[:3], 0.55 * beam); gg.add_color_stop_rgba(1, *hexc("#FFE58A")[:3], 0.15 * beam)
        ctx.set_source(gg); ctx.fill()
    if hang: hanging(ctx, 135, 800, T); hanging(ctx, 945, 860, T)
    # back bench with little flower pots
    rrect(ctx, -20, 1300, W + 40, 26, 8); fs(ctx, "#C98A4B", "#7A5230", 4)
    for lx in (60, 1020):
        ctx.new_path(); ctx.rectangle(lx - 10, 1326, 20, 60); ctx.set_source_rgba(*hexc("#A06A38")); ctx.fill()
    for px, col, fl in ((95, "#E58A5A", "#FF8FA8"), (300, "#D9784A", "#C9B8FF"), (760, "#E58A5A", "#FFF3A0"), (990, "#D9784A", "#FFB3C6")):
        small_pot(ctx, px, 1300, 0.62, col, T, fl)
    # tiled floor
    ctx.new_path(); ctx.rectangle(0, 1385, W, H - 1385); ctx.set_source_rgba(*hexc("#EDBE94")); ctx.fill()
    ctx.set_source_rgba(*hexc("#D29E72", 0.8)); ctx.set_line_width(4)
    for yy in (1385, 1450, 1540, 1650, 1790):
        ctx.new_path(); ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.stroke()
    for i in range(-6, 14):
        ctx.new_path(); ctx.move_to(540 + i * 110, 1385); ctx.line_to(540 + i * 190, H); ctx.stroke()
    for fx, fy, s in FERNS:
        sw = math.sin(T * 1.0 + fx) * 0.05
        for a in (-0.9, -0.45, 0.0, 0.45, 0.9):
            ctx.save(); ctx.translate(fx, fy); ctx.rotate(a + sw); ctx.scale(s, s)
            ellipse(ctx, 0, -60, 16, 62); ctx.set_source_rgba(*hexc("#4FA84A")); ctx.fill(); ctx.restore()

def bunny_t(ctx, T, x=BX, hop=0.0, wave=None, ted=0.0):
    bunny(ctx, x, GROUND, BS, T, wave=wave, hop=hop, flip=True)
    if ted > 0:
        bob = math.sin(T * 2.2 + 1.3) * 4 * BS
        draw_at(ctx, x - 6, GROUND - hop - 70 + bob, teddy, 0.72 * (0.6 + 0.4 * ease_out(ted)), min(1, ted * 1.6), rot=0.08 * math.sin(T * 1.5))

# card row used in the "what does it need" game
NROW_X = [160, 380, 600, 820]
NROW_Y = 870

def need_cards(ctx, T, t, appear, checks, hide=None, glows=None, wig=None):
    hide = hide or [0, 0, 0, 0]; glows = glows or [0, 0, 0, 0]; wig = wig or [0, 0, 0, 0]
    for i in range(4):
        k = appear[i]
        if k <= 0 or hide[i] >= 1: continue
        if glows[i] > 0: glow(ctx, NROW_X[i], NROW_Y, 150, glows[i], T)
        rot = 0.08 * math.sin(T * 9) * wig[i]
        draw_at(ctx, NROW_X[i], NROW_Y + 6 * math.sin(T * 2 + i), lambda c, i=i: card(c, TXT["needs_w"][i], NEED_ICONS[i], NCOL[i], T, check=checks[i]),
                (0.55 + 0.45 * ease_out(k)) * (1 + 0.08 * glows[i]) * (1 - hide[i]), min(1, k * 1.6) * (1 - hide[i]), rot)

# picture-game slots
GX = [180, 400, 620, 840]
GY = 900

def board(ctx, k):
    if k <= 0: return
    ctx.push_group()
    rrect(ctx, 64, 744, 900, 320, 30); fs(ctx, "#D9A86A", "#8A5A2B", 8)
    rrect(ctx, 84, 764, 860, 280, 20); ctx.set_source_rgba(*hexc("#E8C08A")); ctx.fill()
    for px, py in ((110, 790), (918, 790)):
        ctx.new_path(); ctx.arc(px, py, 10, 0, 2 * pi); fs(ctx, "#E8504A", "#8E2B26", 3)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k)

def small_arrow(c, col="#8A5A2B"):
    c.new_path(); c.move_to(-14, -12); c.line_to(6, 0); c.line_to(-14, 12)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*hexc(col)); c.set_line_width(9); c.stroke()

def titles(ctx, t, items):
    """items: (label, color, t_on); each title replaces the one before it."""
    for i, (lab, col, a) in enumerate(items):
        b = items[i + 1][2] if i + 1 < len(items) else 1e9
        if not (a <= t < b): continue
        ctx.push_group(); title(ctx, lab, (t - a + 0.1) if a > 0 else 5.0, col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, b - 0.4, b))

def full_plant(ctx, T, **kw):
    g = dict(roots=1, sprout=1, stem=1, l1=1, l2=1, budk=1, bloom=1)
    g.update(kw); plant(ctx, T, **g)

def cue_fade(ctx, t, T, t_end, x=520, y=1090):
    ear_cue(ctx, x, y, 1 - ramp(t, t_end - 0.3, t_end), T)

def slot_x(s):
    i = int(math.floor(s)); f = s - i
    if i >= 3: return GX[3]
    return lerp(GX[i], GX[i + 1], f)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big sunflower pops open in the glass jar; Matt waves right away
        m1 = marks(sc, 1); s2 = L[2]["start"]
        greenhouse(ctx, T, sun_k=0.3)
        fade = 1 - ramp(t, dur - 1.7, dur - 0.8)
        bl = ease_out(seq(t, 0.05, 0.9))
        jar(ctx, T, "back")
        glow(ctx, SX, 890, 210, 0.7 * kfrom(t, 0.0, 0.4) * fade * (1 - 0.6 * ramp(t, 2.0, 3.0)), T)
        ctx.push_group()
        full_plant(ctx, T, bloom=bl, l1=kfrom(t, 0.0, 0.5), l2=kfrom(t, 0.1, 0.5), fr=140)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(fade)
        soil_mound(ctx, 1.0)
        jar(ctx, T, "front")
        sparkles(ctx, T, T0 + 0.25, SX, 890, 170, n=8, life=1.8)
        if t > dur - 1.8: sparkles(ctx, T, T0 + dur - 1.8, SX, 1050, 160, n=8, life=1.6)
        title(ctx, TXT["title"], t, GOLD)
        pills(ctx, t, [(TXT["hook"], GREEN, 0.3, m1[1] - 0.05), (TXT["seedplant"], GREEN, m1[1], s2 - 0.05),
                       (TXT["game"], PINK, s2 + 0.1, dur + 1)], y=655)
        mattw(ctx, T, t, mo, wave_on=1.0 - 0.7 * ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.7), look=0.3,
              hop=hop_at(t, s2 + 0.2, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, 0.4, 14, 1.2) + hop_at(t, s2 + 0.2, 12, 1.2), wave=2.2 + 0.3 * math.sin(T * 5) if t < 2.4 or t > s2 else None)
    elif s == 2:
        m0 = marks(sc, 0); m3 = marks(sc, 3); s1 = L[1]["start"]; s2 = L[2]["start"]
        greenhouse(ctx, T, sun_k=0.2)
        jar(ctx, T, "back")
        hold = t < m3[0] + 0.2
        w = 2.3 if hold and t > m0[0] else None
        px, py = bunny_paw(T, BX, BS, 2.3)
        p = ease(seq(t, m3[0] + 0.2, 1.1))
        if t > m3[0] - 0.1 and t < m3[1] + 0.3:     # a little hole in the soil
            ellipse(ctx, SX, SOIL_Y + 2, 34, 9); ctx.set_source_rgba(*hexc("#4A2A12", 0.8 * (1 - ramp(t, m3[1], m3[1] + 0.3)))); ctx.fill()
        if p > 0:
            # seed flies from Bunny's paw up and over, then down into the soil
            a, b, c3 = (px, py - 30), (640, 1020), (SX, SY)
            x = (1 - p) ** 2 * a[0] + 2 * (1 - p) * p * b[0] + p * p * c3[0]
            y = (1 - p) ** 2 * a[1] + 2 * (1 - p) * p * b[1] + p * p * c3[1]
            if p >= 1: glow(ctx, SX, SY, 50, 0.6 * (1 - ramp(t, m3[1], m3[1] + 0.5)), T)
            draw_at(ctx, x, y, seed_shape, lerp(1.1, 0.8, p))
        soil_mound(ctx, kfrom(t, m3[1], 0.5))
        jar(ctx, T, "front")
        pk = kfrom(t, m3[2] - 0.15, 0.3) * (1 - ramp(t, m3[2] + 1.3, m3[2] + 1.6))
        pb = beat(t, [m3[2] + j * 0.36 for j in range(3)], 0.34)
        draw_at(ctx, SX, SOIL_Y - 60 + 40 * pb, pat_hand, 1.1, pk)
        for j in range(3):
            burst(ctx, SX, SOIL_Y - 8, bk(t, m3[2] + j * 0.36 + 0.12, 0.45), "#A0785A", 70)
        if hold and t > m0[1] - 0.3:
            glow(ctx, px, py - 30, 60, 0.7 * kfrom(t, m0[1] - 0.3, 0.4), T)
            draw_at(ctx, px, py - 30, seed_shape, 1.1 * (0.6 + 0.4 * kfrom(t, m0[1] - 0.3, 0.4)))
        # big seed close-up while the narrator says what a seed is
        bk_ = kfrom(t, s1, 0.5) * (1 - ramp(t, s2 + 0.8, s2 + 1.2))
        if bk_ > 0:
            glow(ctx, 520, 940, 130, 0.8 * bk_, T)
            pop(ctx, 520, 940 + 8 * math.sin(T * 2), bk_, 3.0, lambda c: seed_shape(c))
            pill(ctx, 520, 1110, TXT["seed_w"], BROWN, bk_, 56)
        titles(ctx, t, [(TXT["found_t"], BROWN, 0.0), (TXT["plant_t"], GREEN, s2)])
        pills(ctx, t, [(TXT["tiny"], BROWN, m0[1], s1 - 0.05), (TXT["begins"], GREEN, s1 + 0.2, s2 - 0.05),
                       (TXT["plantit"], GREEN, s2, m3[0] - 0.05), (TXT["popin"], BROWN, m3[0], m3[1] - 0.05),
                       (TXT["cover"], BROWN, m3[1], m3[2] - 0.05), (TXT["pat"], ORNG, m3[2], dur + 1)])
        point = ramp(t, s2 - 0.1, s2 + 0.3) * (1 - ramp(t, m3[0] + 0.5, m3[0] + 0.9))
        mattw(ctx, T, t, mo, look=0.5, right=0.25 + 1.1 * point, hop=hop_at(t, m3[2] + 1.2, 12, 1.0))
        bunny_t(ctx, T, wave=w, hop=hop_at(t, m0[0] + 0.1, 14, 1.0) + hop_at(t, m3[2] + 1.2, 10, 1.0))
    elif s in (3, 4, 5):
        greenhouse(ctx, T, sun_k=0.0 if s < 5 else 0.9 * ramp(t, marks(sc, 0)[1] - 0.1, marks(sc, 0)[1] + 0.3),
                   beam=0.0 if s < 5 else 0.8 * ramp(t, marks(sc, 0)[1], marks(sc, 0)[1] + 0.5), hang=False)
        jar(ctx, T, "back")
        sg = 0.7 * beat(t, [L[0]["start"] + 0.3], 1.6) if s == 3 else 0.0
        plant(ctx, T, seed_glow=sg)
        soil_mound(ctx, 1.0)
        jar(ctx, T, "front")
        if s == 3:
            m1 = marks(sc, 1); m2 = marks(sc, 2)
            appear = [kfrom(t, m1[i + 1] - 0.1, 0.45) for i in range(4)]
            glows = [0.8 * beat(t, [m1[i + 1]], 0.9) for i in range(4)]
            wig = [0, 0, 0, 1.0 if m1[4] < t < m1[4] + 1.6 else 0.0]
            need_cards(ctx, T, t, appear, [0, 0, 0, 0], glows=glows, wig=wig)
            ear_cue(ctx, 520, 1090, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
            titles(ctx, t, [(TXT["need_t"], GREEN, 0.0), (TXT["yourturn"], YT, m2[0])])
            pills(ctx, t, [(TXT["four"], GREEN, m1[0], m1[1] - 0.05), (TXT["drink"], YT, m2[1], dur + 1)])
            mattw(ctx, T, t, mo, look=0.5, right=0.25 + 0.9 * beat(t, m1[1:5], 0.7), left=0.25 + 0.5 * beat(t, [m2[0]], 0.9))
            bunny_t(ctx, T, hop=hop_at(t, m1[4] + 0.2, 12, 1.2))
        elif s == 4:
            m0 = marks(sc, 0); m1 = marks(sc, 1); s1 = L[1]["start"]
            cue_fade(ctx, t, T, m0[1])
            gl = ramp(t, m0[1] - 0.1, m0[1] + 0.2) * (1 - ramp(t, m0[3] + 0.5, m0[3] + 1.0))
            need_cards(ctx, T, t, [1, 1, 1, 1], [0, kfrom(t, m0[1] + 0.2, 0.5), 0, 0], glows=[0, 0.8 * gl, 0, 0])
            burst(ctx, NROW_X[1], NROW_Y, bk(t, m0[1], 0.7), BLUE, 140)
            ck = kfrom(t, m0[3] - 0.4, 0.5) * (1 - ramp(t, s1 + 0.1, s1 + 0.5))
            draw_at(ctx, 370, 1080 + 6 * math.sin(T * 2), water_can, 1.2 * (0.6 + 0.4 * ck), min(1, ck * 1.6), rot=0.55 * ck)
            for j in range(3):
                drops(ctx, T, m0[3] + j * 0.42, t, 505, 1120, 522, SOIL_Y - 4, n=2)
            ear_cue(ctx, 520, 1090, kfrom(t, lend(sc, 1) + 0.05, 0.5), T)
            titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[1]), (TXT["yourturn"], YT, m1[0])])
            pills(ctx, t, [(TXT["water_ans"], BLUE, m0[1], m0[2] - 0.05), (TXT["great"], GREEN, m0[2], m0[3] - 0.05),
                           (TXT["drip"], BLUE, m0[3], s1 - 0.05), (TXT["light"], YT, m1[1], dur + 1)])
            mattw(ctx, T, t, mo, look=0.5, hop=hop_at(t, m0[2], 12, 1.2), left=0.25 + 2.3 * beat(t, [m0[2]], 1.0))
            bunny_t(ctx, T, hop=hop_at(t, m0[2], 12, 1.2), wave=(2.0 + 0.3 * math.sin(T * 5)) if m0[2] < t < m0[3] else None)
        else:
            m0 = marks(sc, 0); m2 = marks(sc, 2); m3 = marks(sc, 3); s1 = L[1]["start"]
            cue_fade(ctx, t, T, m0[1])
            sun_gl = ramp(t, m0[1] - 0.1, m0[1] + 0.2) * (1 - ramp(t, m0[2] + 0.8, m0[2] + 1.3))
            fly = ease(seq(t, m2[1], 0.8))
            hide = [0, 0, 0, ease(seq(t, m2[1], 0.25))]
            glows = [0.8 * beat(t, [m3[0]], 0.9), 0.8 * beat(t, [m3[1]], 0.9), max(0.8 * sun_gl, 0.8 * beat(t, [m3[2]], 0.9)), 0]
            wig = [0, 0, 0, 1.0 if s1 < t < m2[1] else 0.0]
            need_cards(ctx, T, t, [1, 1, 1, 1], [kfrom(t, m3[0] + 0.15, 0.5), 1, kfrom(t, m0[1] + 0.2, 0.5), 0], hide=hide, glows=glows, wig=wig)
            burst(ctx, NROW_X[2], NROW_Y, bk(t, m0[1], 0.7), GOLD, 140)
            if s1 < t < m2[1]:
                for j in range(2):
                    q = kfrom(t, s1 + 0.2 + j * 0.3, 0.4)
                    pop(ctx, NROW_X[3] - 50 + j * 100, 700 + 40 * j + 8 * math.sin(T * 3 + j), q, 0.8,
                        lambda c: (c.new_path(), c.arc(0, 0, 44, 0, 2 * pi), fs(c, "#FFFFFF", PINK, 6), text(c, "?", 0, 24, 66, PINK)))
            tx, ty = BX - 6, GROUND - 70
            if 0 < fly < 1:
                draw_at(ctx, lerp(NROW_X[3], tx, fly), lerp(NROW_Y - 30, ty, fly) - 120 * math.sin(fly * pi), teddy, lerp(0.8, 0.72, fly))
            if t > m2[1] + 0.9: floating_hearts(ctx, T, T0 + m2[1] + 0.9, BX - 20, 1200, n=4, life=2.2)
            titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["sun_t"], GOLD, m0[1]), (TXT["needs_t"], GREEN, m3[0])])
            pills(ctx, t, [(TXT["sun_ans"], GOLD, m0[1], m0[2] - 0.05), (TXT["wonderful"], GREEN, m0[2], s1 - 0.05),
                           (TXT["teddyq"], PINK, s1, m2[1] - 0.05), (TXT["hugs"], PINK, m2[1], m3[0] - 0.05),
                           (TXT["needs"], GREEN, m3[0], dur + 1)])
            look = 0.5 + (0.6 * math.sin(T * 9) if m2[0] < t < m2[0] + 0.9 else 0.0)
            mattw(ctx, T, t, mo, look=look, hop=hop_at(t, m0[2], 12, 1.2), right=0.25 + 0.9 * beat(t, m3, 0.7))
            bunny_t(ctx, T, hop=hop_at(t, m0[2], 12, 1.0) + hop_at(t, m2[1] + 0.9, 12, 1.2), ted=1.0 if fly >= 1 else 0.0)
    elif s in (6, 7, 8):
        greenhouse(ctx, T, sun_k=0.4, beam=0.35)
        jar(ctx, T, "back")
        if s == 6:
            m1 = marks(sc, 1); m2 = marks(sc, 2); s3 = L[3]["start"]
            r = (ease(seq(t, m1[0], 0.9)) + ease(seq(t, m1[1], 0.8)) + ease(seq(t, m1[2], 0.8))) / 3
            sp = ease_out(seq(t, m2[0] + 0.5, 0.9))
            plant(ctx, T, roots=r, sprout=sp, seed_glow=0.7 * beat(t, [L[0]["start"] + 0.2], 1.5))
            soil_mound(ctx, 1.0 - sp * 0.4)
            jar(ctx, T, "front")
            for m in m1:
                burst(ctx, SX, 1460, bk(t, m + 0.3, 0.6), "#F1E2BE", 50)
            if m1[0] < t < m2[0]:
                pop(ctx, 720, 1390 + 14 * math.sin(T * 4), kfrom(t, m1[0], 0.4) * (1 - ramp(t, m2[0] - 0.4, m2[0])), 0.6,
                    lambda c: (c.save(), c.rotate(pi), _arrow(c, "#B8661E"), c.restore()))
            burst(ctx, SX, SOIL_Y - 30, bk(t, m2[0] + 0.6, 0.7), GREEN, 90)
            if t > s3: sparkles(ctx, T, T0 + s3, SX, SOIL_Y - 60, 120, n=6, life=1.6)
            titles(ctx, t, [(TXT["grow_t"], GREEN, 0.0), (TXT["sprout_t"], GREEN, m2[1])])
            pills(ctx, t, [(TXT["roots"], BROWN, m1[0], m1[1] - 0.05), (TXT["down3"], BROWN, m1[1], L[2]["start"] - 0.05),
                           (TXT["sprout"], GREEN, m2[0] + 0.3, s3 - 0.05), (TXT["growing"], GREEN, s3, dur + 1)])
            mattw(ctx, T, t, mo, look=0.5, wave_on=ramp(t, m2[1], m2[1] + 0.3) * (1 - ramp(t, s3 - 0.2, s3 + 0.2)),
                  hop=hop_at(t, s3, 14, 1.4), left=0.25 + 2.3 * ramp(t, s3 - 0.1, s3 + 0.2) * (1 - ramp(t, s3 + 1.4, s3 + 1.7)))
            bunny_t(ctx, T, ted=1.0, hop=hop_at(t, m2[1], 10, 1.2) + hop_at(t, s3, 10, 1.2))
        elif s == 7:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2); s1 = L[1]["start"]
            stem = 0.35 * ease(seq(t, 0.3, 1.4)) + sum(0.2 * ease(seq(t, m, 0.6)) for m in m2[:3])
            plant(ctx, T, roots=1, sprout=1, stem=stem, l1=ease_out(seq(t, m0[1], 0.7)), l2=ease_out(seq(t, m0[2], 0.7)))
            soil_mound(ctx, 0.6)
            jar(ctx, T, "front")
            h = 70 + 320 * stem; tx, ty = stem_top(T, h)
            for m in m2[:3]:
                burst(ctx, tx, ty - 10, bk(t, m + 0.3, 0.6), GREEN, 70)
            burst(ctx, SX + 60, SOIL_Y - 150, bk(t, m0[1] + 0.2, 0.6), GREEN, 70)
            burst(ctx, SX - 60, SOIL_Y - 200, bk(t, m0[2] + 0.2, 0.6), GREEN, 70)
            pop(ctx, 330, 990, kfrom(t, m1[1], 0.5) * (1 - ramp(t, m2[3], m2[3] + 0.4)), 1.0, hand_up)
            up = ramp(t, m1[1] - 0.2, m1[1] + 0.4) * (1 - ramp(t, m2[3] + 0.6, m2[3] + 1.0))
            hp = sum(hop_at(t, m, 16, 0.5) for m in m2[:3])
            titles(ctx, t, [(TXT["leaves_t"], GREEN, 0.0), (TXT["yourturn"], YT, m1[0]), (TXT["great_t"], GREEN, m2[3])])
            pills(ctx, t, [(TXT["leaf1"], GREEN, m0[1], m0[2] - 0.05), (TXT["leaf2"], GREEN, m0[2], s1 - 0.05),
                           (TXT["stretch"], YT, m1[1], L[2]["start"] - 0.05), (TXT["up3"], GREEN, m2[0], m2[3] - 0.05),
                           (TXT["stretching"], GREEN, m2[3], dur + 1)])
            mattw(ctx, T, t, mo, look=0.4, left=0.25 + 2.1 * up, right=0.25 + 2.1 * up, hop=hp + hop_at(t, m2[3], 12, 1.2))
            bunny_t(ctx, T, ted=1.0, wave=(2.9 + 0.1 * math.sin(T * 4)) if up > 0.3 else None, hop=hp * 0.8)
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]
            stem = 0.95 + 0.05 * ease(seq(t, 0.3, 1.0))
            bl = ease_out(seq(t, m1[1] - 0.05, 0.8))
            plant(ctx, T, roots=1, sprout=1, stem=stem, l1=1, l2=1, budk=kfrom(t, m0[1] - 0.1, 0.6), bloom=bl)
            soil_mound(ctx, 0.6)
            jar(ctx, T, "front")
            h = 70 + 320 * stem; tx, ty = stem_top(T, h)
            if t < m1[1]: glow(ctx, tx, ty - 20, 90, 0.7 * ramp(t, m0[0] + 0.2, m0[0] + 0.6), T)
            burst(ctx, tx, ty - 10, bk(t, m1[1], 0.8), GOLD, 160)
            if t > m1[1]: sparkles(ctx, T, T0 + m1[1], tx, ty - 10, 170, n=8, life=2.0)
            if t > s2 + 0.3: floating_hearts(ctx, T, T0 + s2 + 0.3, 330, 1150, n=5, life=2.4)
            titles(ctx, t, [(TXT["bud_t"], GREEN, 0.0), (TXT["sunflower_t"], GOLD, m1[2])])
            pills(ctx, t, [(TXT["bud"], GREEN, m0[1], m1[1] - 0.05), (TXT["pop"], ORNG, m1[1], m1[2] - 0.05),
                           (TXT["flower"], GOLD, m1[2], dur + 1)])
            mattw(ctx, T, t, mo, look=0.5, hop=hop_at(t, m1[1] + 0.1, 14, 1.4) + hop_at(t, s2, 10, 1.0),
                  left=0.25 + 2.1 * ramp(t, m1[1], m1[1] + 0.3) * (1 - ramp(t, s2 + 1.6, s2 + 2.0)),
                  right=0.25 + 2.1 * ramp(t, m1[1], m1[1] + 0.3) * (1 - ramp(t, s2 + 1.6, s2 + 2.0)))
            bunny_t(ctx, T, ted=1.0, hop=hop_at(t, m1[1] + 0.2, 12, 1.4))
    elif s in (9, 10):
        greenhouse(ctx, T, sun_k=0.2, hang=False)
        board(ctx, kfrom(t, 0.3, 0.5) if s == 9 else 1.0)
        # slot of each stage card (seed, sprout, leaves, flower)
        pos = [1.0, 3.0, 2.0, 0.0]
        lift = [0, 0, 0, 0]
        glows = [0, 0, 0, 0]
        if s == 9:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
            order = [3, 0, 2, 1]                  # stage shown in slot 0..3
            appear = {order[j]: kfrom(t, 0.7 + 0.25 * j, 0.45) for j in range(4)}
            for j in range(4): glows[order[j]] = 0.7 * beat(t, [m1[j]], 0.8)
            wig = 1.0 if t > m2[0] else 0.0
            ear_cue(ctx, 520, 1170, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
            titles(ctx, t, [(TXT["mixed_t"], ORNG, 0.0), (TXT["yourturn"], YT, m2[0])])
            pills(ctx, t, [(TXT["mixed"], ORNG, m0[1], L[1]["start"] - 0.05), (TXT["first"], YT, m2[1], dur + 1)])
            mtalk = dict(hop=0.0, right=0.25 + 0.8 * beat(t, m1, 0.6))
            bhop = hop_at(t, m0[0] + 0.1, 12, 1.2)
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1)
            cue_fade(ctx, t, T, m0[1], 520, 1170)
            appear = {i: 1.0 for i in range(4)}
            wig = 0.0
            pa = ease(seq(t, m0[1] + 0.1, 0.8)); pb = ease(seq(t, m1[0] - 0.15, 0.8))
            pos = [lerp(1, 0, pa), lerp(3, 1, pb), 2.0, lerp(lerp(0, 1, pa), 3, pb)]
            lift = [-80 * math.sin(pa * pi), -80 * math.sin(pb * pi), 0, 70 * math.sin(pa * pi) + 70 * math.sin(pb * pi)]
            glows = [0.8 * ramp(t, m0[1], m0[1] + 0.3) * (1 - ramp(t, m0[2] + 0.6, m0[2] + 1.0)),
                     0.7 * beat(t, [m1[0] + 0.5], 0.9), 0.7 * beat(t, [m1[1]], 0.9), 0.7 * beat(t, [m1[2]], 0.9)]
            for j, x in enumerate((290, 510, 730)):
                pop(ctx, x, GY, kfrom(t, m1[j] + 0.3, 0.4), 1.0, small_arrow)
            burst(ctx, GX[0], GY, bk(t, m0[1] + 0.9, 0.7), BROWN, 130)
            titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[1]), (TXT["order_t"], GREEN, m1[0])])
            pills(ctx, t, [(TXT["seed_ans"], BROWN, m0[1], m0[2] - 0.05), (TXT["great"], GREEN, m0[2], L[1]["start"] - 0.05)])
            mtalk = dict(hop=hop_at(t, m0[2], 12, 1.2), right=0.25 + 2.3 * beat(t, [m0[2]], 1.0))
            bhop = hop_at(t, m0[2], 12, 1.2) + hop_at(t, m1[2] + 0.4, 10, 1.2)
            if t > m1[2] + 0.4: floating_hearts(ctx, T, T0 + m1[2] + 0.4, 520, 1200, n=5, life=2.2)
        for i in sorted(range(4), key=lambda i: glows[i]):
            k = appear[i]
            if k <= 0: continue
            x = slot_x(pos[i]); y = GY + lift[i] + 5 * math.sin(T * 2 + i)
            if glows[i] > 0: glow(ctx, x, y, 140, glows[i], T)
            rot = 0.06 * math.sin(T * 7 + i) * wig
            draw_at(ctx, x, y, lambda c, i=i: card(c, TXT["stages"][i], STAGE_ICONS[i], SCOL[i], T, 190, 220),
                    (0.55 + 0.45 * ease_out(k)) * (1 + 0.08 * glows[i]), min(1, k * 1.6), rot)
        mattw(ctx, T, t, mo, look=0.5, **mtalk)
        bunny_t(ctx, T, ted=1.0, hop=bhop)
    elif s == 11:
        m1 = marks(sc, 1); m2 = marks(sc, 2); s3 = L[3]["start"]
        greenhouse(ctx, T, sun_k=0.3, hang=False)
        title(ctx, TXT["rem_t"], t, PINK)
        GXr = [380, 740]; GYr = [755, 1025]
        for i in range(4):
            k = kfrom(t, m1[i] - 0.1, 0.45)
            x = GXr[i % 2]; y = GYr[i // 2]
            if 0 < k < 1: glow(ctx, x, y, 150, 1 - k, T)
            g = 0.45 * ramp(t, s3, s3 + 0.4)
            if g > 0: glow(ctx, x, y, 150, g, T)
            pop(ctx, x, y + 5 * math.sin(T * 2 + i), k, 1.0 + 0.05 * beat(t, [m1[i] + 0.3], 0.6),
                lambda c, i=i: card(c, TXT["stages"][i], STAGE_ICONS[i], SCOL[i], T, 290, 250))
        for j, x in enumerate((390, 580, 770)):
            k = kfrom(t, m2[j] - 0.1, 0.45)
            pop(ctx, x, 1295 + 4 * math.sin(T * 2 + j), k, 1.0 + 0.06 * beat(t, [m2[j] + 0.3], 0.6),
                lambda c, j=j: card(c, TXT["needs_w"][j], NEED_ICONS[j], NCOL[j], T, 160, 170))
        if t > s3: floating_hearts(ctx, T, T0 + s3, 560, 1180, n=5, life=2.4)
        mattw(ctx, T, t, mo, x=140, s=0.62, look=0.5, left=0.25 + 2.0 * ramp(t, s3, s3 + 0.3), hop=hop_at(t, s3, 12, 1.4))
        bunny_t(ctx, T, x=915, ted=1.0, hop=hop_at(t, s3, 12, 1.4))
    else:
        m0 = marks(sc, 0)
        greenhouse(ctx, T, sun_k=0.35, beam=0.3)
        jar(ctx, T, "back")
        full_plant(ctx, T)
        soil_mound(ctx, 0.6)
        jar(ctx, T, "front")
        title(ctx, TXT["bye_t"], t, PINK)
        floating_hearts(ctx, T, T0 + 0.6, 520, 1150, n=6, life=3.0)
        if t > 3.6: floating_hearts(ctx, T, T0 + 3.6, 520, 1150, n=6, life=3.0)
        if t < m0[1] + 1.5: sparkles(ctx, T, T0 + m0[0] + 0.2, SX, 890, 160, n=7, life=1.8)
        mattw(ctx, T, t, mo, wave_on=1.0, look=0.4, hop=hop_at(t, 0.5, 10, 1.0))
        bunny_t(ctx, T, ted=1.0, wave=2.2 + 0.3 * math.sin(T * 5), hop=hop_at(t, m0[1], 12, 1.0))

def _arrow(c, col, length=200, w=60):
    h = length / 2
    c.new_path(); c.move_to(0, -h); c.line_to(w * 1.05, -h + w * 1.15); c.line_to(w * 0.42, -h + w * 1.15)
    c.line_to(w * 0.42, h); c.line_to(-w * 0.42, h); c.line_to(-w * 0.42, -h + w * 1.15); c.line_to(-w * 1.05, -h + w * 1.15); c.close_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND); fs(c, col, "#3A3348", 6)
