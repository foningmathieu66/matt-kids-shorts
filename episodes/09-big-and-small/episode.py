"""Episode 9: Big and Small with Matt — a tiny story at the beach."""
from lib import *

TITLE = "Big and Small with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format: a tiny gentle story. Matt and Bunny spend a day at the beach and use
# big and small to solve little problems (a hat that fits, a home for a crab).
# Each "your turn" question ends a scene; the answer opens the next scene
# with "Let's see..." so children get a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi there! Today, let's learn about big, and small!"),
    (1, N, "And here comes Bunny!"),
    (2, N, "Matt and Bunny are at the beach today."),
    (2, N, "What a sunny day!|Some things are big.|Some things are small."),
    (3, N, "The sun is warm. Bunny needs a sun hat."),
    (3, M, "I have two hats.|A big hat,|and a small hat."),
    (3, N, "Bunny tries the big hat.|Oh! It's too big!"),
    (3, M, "Silly hat! Let's try the small one."),
    (4, N, "Bunny tries the small hat.|It fits just right!"),
    (4, M, "Hooray! Just right for Bunny!"),
    (4, N, "Can you point to the big hat?"),
    (5, N, "Let's see.|Yes! The big hat! Great job!"),
    (5, M, "Let's build a castle,|with the big bucket!"),
    (5, M, "Fill it,|pat it,|and flip!"),
    (5, N, "Wow! A big castle!"),
    (6, N, "Bunny uses the small bucket."),
    (6, N, "Fill it,|pat it,|and flip!"),
    (6, N, "A small castle! Bunny loves it."),
    (6, M, "Big castle,|small castle!"),
    (7, N, "Look! A little crab needs a shell home."),
    (7, M, "Here are two shells.|A big one,|and a small one."),
    (7, N, "Which shell fits the little crab?|Big,|or small?"),
    (8, N, "Let's see.|The small shell!|It fits just right!"),
    (8, M, "Now the little crab has a cozy home!"),
    (8, N, "The crab waves hello!"),
    (9, N, "Let's play a game! Make yourself big!|Stretch up tall!"),
    (9, M, "Now make yourself small!|Curl up tiny!"),
    (9, N, "Big!|Small!|Big!|Great job, friends!"),
    (10, N, "Two boats are sailing by."),
    (10, M, "One boat is big,|and one boat is small."),
    (10, N, "Which boat is big?"),
    (11, N, "Let's see.|Yes! This boat is big!"),
    (11, N, "And this boat is small."),
    (11, M, "You know big and small! Bye-bye, boats!"),
    (12, N, "Let's remember!|Big hat,|small hat."),
    (12, N, "Big castle,|small castle.|Big shell,|small shell."),
    (12, M, "Great job, friends!"),
    (13, N, "Thanks for playing at the beach, friends!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

RED = "#D9534A"
BLUE = "#3D8BD9"
GREEN = "#3FA34D"
PINK = "#D9517C"
ORNG = "#E0742A"
GOLD = "#E8A317"
PURP = "#8E6BD1"
TEAL = "#1E9C8F"
YT = "#D9517C"     # your turn
BIGC, SMLC = BLUE, PINK   # colours for the words "big" and "small"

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

def hop_at(t, t0, amp=18, dur=1.6):
    if t < t0 or t > t0 + dur: return 0.0
    return abs(math.sin((t - t0) * pi / 0.5)) * amp * (1 - ramp(t, t0 + dur - 0.3, t0 + dur))

def draw_at(ctx, x, y, f, s=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0 or s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.push_group(); f(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1.0, alpha)); ctx.restore()

def arc_path(p, a, b, lift=130):
    p = ease(p)
    return a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p - lift * math.sin(p * pi)

def lerp(a, b, p):
    return a + (b - a) * p

def fit_text(ctx, s, x, y, size, maxw, col):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    if w > maxw: size = size * maxw / w
    text(ctx, s, x, y, size, col)

def poly(ctx, pts):
    ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.close_path()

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
    tw = min(ctx.text_extents(w).x_advance, 520)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 520, col)

def pill(ctx, x, y, w, col, k, size=58):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def ear_cue(ctx, x, y, k, T):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 70, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(8); c.stroke()
        text(c, "?", 0, 32, 100, YT)
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

def glow(ctx, x, y, r, k, T, col="#FFE066"):
    if k <= 0: return
    for rr, al in ((1.0, 0.22), (0.72, 0.32)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(T * 5)), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col, al * k)); ctx.fill()

def matt_hand(x, s, T, ang, hop=0.0, side=1, ground=GROUND):
    bob = math.sin(T * 2.2) * 4
    return x + side * (78 + math.sin(ang) * 150) * s, ground - hop + (-310 + bob + math.cos(ang) * 150) * s

def bunny_pt(bx, s, T, ly, hop=0.0, ground=GROUND):
    """World point for bunny-local height ly (head centre is ly=-300)."""
    return bx, ground - hop + s * (math.sin(T * 2.2 + 1.3) * 4 + ly)

# ---------------- faces ----------------
def eyes(ctx, pts, r, T, seed=0.0):
    b = blink(T, seed)
    for x, y in pts:
        ellipse(ctx, x, y, r, r * 1.25 * b); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()
        if b > 0.5:
            ctx.new_path(); ctx.arc(x - r * 0.35, y - r * 0.45, r * 0.38, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()

def blush(ctx, pts, r):
    for x, y in pts:
        ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F28C9B", 0.45)); ctx.fill()

def smile(ctx, x, y, w, lw=5):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(x, y - w * 0.45, w * 0.7, pi * 0.25, pi * 0.75)
    ctx.set_source_rgba(*hexc("#7A3A33")); ctx.set_line_width(lw); ctx.stroke()

# ---------------- beach props ----------------
def beach_ball(ctx, r, rot=0.0):
    cols = ("#E8504A", "#FFFFFF", "#F7C23B", "#FFFFFF", "#3D8BD9", "#FFFFFF")
    ctx.save(); ctx.rotate(rot)
    for i, c in enumerate(cols):
        a0 = i * pi / 3; a1 = a0 + pi / 3
        ctx.new_path(); ctx.move_to(0, 0); ctx.arc(0, 0, r, a0, a1); ctx.close_path()
        ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r * 0.18, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#4A3B35", 0.5)); ctx.set_line_width(max(3, r * 0.03)); ctx.stroke()
    ellipse(ctx, -r * 0.38, -r * 0.42, r * 0.2, r * 0.12, -0.6); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()

def sunhat(ctx, col="#F5D58A", band="#E8504A", flower="#FFB3C6"):
    """Straw sun hat, origin at brim centre (brim 200 wide)."""
    ellipse(ctx, 0, 0, 100, 24); fs(ctx, col, "#B8962F", 4)
    ctx.save(); ctx.translate(0, -2); ctx.scale(58, 62); ctx.new_path(); ctx.arc(0, 0, 1, pi, 2 * pi); ctx.close_path(); ctx.restore()
    fs(ctx, col, "#B8962F", 4)
    ctx.save(); ctx.translate(0, -2); ctx.scale(58, 62); ctx.new_path(); ctx.arc(0, 0, 1, pi, 2 * pi); ctx.close_path(); ctx.restore()
    ctx.save(); ctx.clip(); ctx.rectangle(-70, -24, 140, 18); ctx.set_source_rgba(*hexc(band)); ctx.fill(); ctx.restore()
    for k in range(5):
        a = k * 2 * pi / 5
        ctx.new_path(); ctx.arc(34 + 9 * math.cos(a), -15 + 9 * math.sin(a), 7, 0, 2 * pi); ctx.set_source_rgba(*hexc(flower)); ctx.fill()
    ctx.new_path(); ctx.arc(34, -15, 5, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
    ellipse(ctx, -22, -36, 14, 8, -0.5); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()

def bucket(ctx, col, w=200, h=200, fill=0.0, handle=True):
    """Sand bucket, origin at bottom centre (upright)."""
    tw = w * 1.22
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if handle:
        ctx.new_path(); ctx.arc(0, -h, tw * 0.5, pi * 1.05, pi * 1.95)
        ctx.set_source_rgba(*hexc("#4A3B35", 0.55)); ctx.set_line_width(14); ctx.stroke()
        ctx.new_path(); ctx.arc(0, -h, tw * 0.5, pi * 1.05, pi * 1.95)
        ctx.set_source_rgba(*hexc("#FFE066")); ctx.set_line_width(9); ctx.stroke()
    if fill > 0:
        ellipse(ctx, 0, -h + 6, tw * 0.47, 18); ctx.set_source_rgba(*hexc("#E9C27A")); ctx.fill()
        for i in range(5):
            ctx.new_path(); ctx.arc(-tw * 0.3 + i * tw * 0.15, -h - 10 * fill + (i % 2) * 6, 22 * fill, 0, 2 * pi)
            ctx.set_source_rgba(*hexc("#EFCB85")); ctx.fill()
    poly(ctx, [(-w / 2, 0), (w / 2, 0), (tw / 2, -h), (-tw / 2, -h)]); fs(ctx, col)
    rrect(ctx, -tw / 2 - 6, -h - 8, tw + 12, 30, 12); fs(ctx, col)
    rrect(ctx, -w * 0.32, -h * 0.62, w * 0.64, h * 0.3, 12); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    star(ctx, 0, -h * 0.47, h * 0.12, 0); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()

def castle(ctx, w=220, h=220, flag="#E8504A"):
    """Sand castle, origin at bottom centre."""
    S, LN = "#EBC47E", "#B08A4A"
    tw = w * 0.8
    poly(ctx, [(-w / 2, 0), (w / 2, 0), (tw / 2, -h), (-tw / 2, -h)]); fs(ctx, S, LN)
    cw = tw / 5
    for i in (0, 2, 4):
        rrect(ctx, -tw / 2 + i * cw, -h - cw * 0.8, cw, cw * 0.8 + 8, 6); fs(ctx, S, LN, 4)
    for i in range(4):
        ctx.rectangle(-w * 0.4 + i * w * 0.05, -h * (0.2 + 0.18 * i), w * 0.8 - i * w * 0.1, 3); ctx.set_source_rgba(*hexc(LN, 0.3)); ctx.fill()
    # arched door
    dw = w * 0.22
    ctx.new_path(); ctx.move_to(-dw / 2, 0); ctx.line_to(-dw / 2, -h * 0.25); ctx.arc(0, -h * 0.25, dw / 2, pi, 2 * pi); ctx.line_to(dw / 2, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc("#A97F45")); ctx.fill()
    for dx in (-w * 0.22, w * 0.22):
        ctx.new_path(); ctx.arc(dx, -h * 0.62, w * 0.05, 0, 2 * pi); ctx.set_source_rgba(*hexc("#A97F45")); ctx.fill()
    for x, y in ((-w * 0.3, -h * 0.1), (w * 0.33, -h * 0.4), (-w * 0.12, -h * 0.78)):
        ctx.new_path(); ctx.arc(x, y, 4, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7A6B5")); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -h - cw * 0.8); ctx.line_to(0, -h - cw * 0.8 - h * 0.35)
    ctx.set_source_rgba(*hexc("#8A6A3F")); ctx.set_line_width(5); ctx.stroke()
    top = -h - cw * 0.8 - h * 0.35
    poly(ctx, [(2, top), (2 + h * 0.2, top + h * 0.07), (2, top + h * 0.14)]); ctx.set_source_rgba(*hexc(flag)); ctx.fill()

def shell(ctx, col="#FFC9B5", rib="#E8907A"):
    """Scallop shell, origin at hinge (bottom centre), radius 100."""
    R, a0, a1 = 100, pi * 1.12, pi * 1.88
    n = 7; steps = n * 10
    ctx.new_path(); ctx.move_to(0, 0)
    for i in range(steps + 1):
        a = a0 + (a1 - a0) * i / steps
        r = R * (0.95 + 0.06 * abs(math.sin(i / 10 * pi)))
        ctx.line_to(r * math.cos(a), r * math.sin(a))
    ctx.close_path(); fs(ctx, col, "#B8705E", 5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(1, n):
        a = a0 + (a1 - a0) * i / n
        ctx.new_path(); ctx.move_to(0, -10); ctx.line_to(R * 0.88 * math.cos(a), R * 0.88 * math.sin(a))
        ctx.set_source_rgba(*hexc(rib, 0.75)); ctx.set_line_width(5); ctx.stroke()
    poly(ctx, [(-30, 4), (30, 4), (20, -16), (-20, -16)]); fs(ctx, col, "#B8705E", 4)
    ellipse(ctx, -28, -62, 12, 7, -0.6); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

def crab(ctx, T, wave=0.0, walk=0.0, home=0.0):
    """Friendly little crab facing us, origin at feet. home: shell on its back (0..1 scale)."""
    C, CD, LN = "#F2876A", "#E06A50", "#A8483A"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if home > 0:
        ctx.save(); ctx.translate(0, -70); ctx.rotate(0.12); ctx.scale(0.75 * home, 0.75 * home); shell(ctx); ctx.restore()
    for d in (-1, 1):
        for i in range(3):
            lift = max(0, math.sin(T * 2 * pi * 2.2 + i * 2.1 + (d > 0) * pi)) * 10 * walk
            sx = d * (40 + i * 14); sy = -50 + i * 8
            ctx.new_path(); ctx.move_to(sx, sy); ctx.line_to(d * (78 + i * 16), -38 + i * 6 - lift); ctx.line_to(d * (88 + i * 18), -lift * 0.5)
            ctx.set_source_rgba(*hexc(LN)); ctx.set_line_width(9); ctx.stroke()
            ctx.new_path(); ctx.move_to(sx, sy); ctx.line_to(d * (78 + i * 16), -38 + i * 6 - lift); ctx.line_to(d * (88 + i * 18), -lift * 0.5)
            ctx.set_source_rgba(*hexc(CD)); ctx.set_line_width(5); ctx.stroke()
    # claws (left one waves)
    for d in (-1, 1):
        wv = wave * (0.5 + 0.5 * math.sin(T * 2 * pi * 1.4)) if d < 0 else 0.0
        ctx.save(); ctx.translate(d * 62, -70); ctx.rotate(d * (0.5 + wv * 0.6))
        ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(0, -48); ctx.set_source_rgba(*hexc(LN)); ctx.set_line_width(14); ctx.stroke()
        ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(0, -48); ctx.set_source_rgba(*hexc(C)); ctx.set_line_width(9); ctx.stroke()
        ellipse(ctx, -6, -74, 20, 28, -0.15); fs(ctx, C, LN, 4)
        ellipse(ctx, 14, -80, 11, 20, 0.35); fs(ctx, C, LN, 4)
        ctx.restore()
    ellipse(ctx, 0, -58, 76, 46); fs(ctx, C, LN)
    ellipse(ctx, -18, -76, 26, 12, -0.2); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.fill()
    # eye stalks
    for d in (-1, 1):
        ctx.new_path(); ctx.move_to(d * 20, -96); ctx.line_to(d * 26, -128); ctx.set_source_rgba(*hexc(LN)); ctx.set_line_width(10); ctx.stroke()
        ctx.new_path(); ctx.move_to(d * 20, -96); ctx.line_to(d * 26, -128); ctx.set_source_rgba(*hexc(C)); ctx.set_line_width(6); ctx.stroke()
        ctx.new_path(); ctx.arc(d * 26, -138, 17, 0, 2 * pi); fs(ctx, "#FFFFFF", LN, 3)
    eyes(ctx, [(-26, -136), (26, -136)], 9, T, 2.2)
    blush(ctx, [(-40, -52), (40, -52)], 11)
    smile(ctx, 0, -44, 22)

def umbrella(ctx, T, h=420, r=230):
    """Beach umbrella, origin at the bottom of the pole."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(0, -h); ctx.set_source_rgba(*hexc("#8A6A3F")); ctx.set_line_width(14); ctx.stroke()
    cols = ("#E8504A", "#FFFFFF")
    for i in range(6):
        a0 = pi + i * pi / 6; a1 = a0 + pi / 6
        ctx.new_path(); ctx.move_to(0, -h)
        ctx.save(); ctx.translate(0, -h); ctx.scale(1, 0.55); ctx.arc(0, 0, r, a0, a1); ctx.restore(); ctx.close_path()
        ctx.set_source_rgba(*hexc(cols[i % 2])); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(0, -h); ctx.scale(1, 0.55); ctx.arc(0, 0, r, pi, 2 * pi); ctx.restore()
    ctx.set_source_rgba(*hexc("#A8302A", 0.6)); ctx.set_line_width(5); ctx.stroke()
    for i in range(6):
        cx = -r + r / 6 + i * r / 3
        ctx.new_path(); ctx.arc(cx, -h, r / 6, 0, pi); ctx.set_source_rgba(*hexc(cols[i % 2])); ctx.fill()
    ctx.new_path(); ctx.arc(0, -h - r * 0.55, 10, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE066")); ctx.fill()

def starfish(ctx, r, col="#F7A23B", T=0.0, seed=0.0):
    star(ctx, 0, 0, r, 0.1); fs(ctx, col, "#B8662A", max(3, r * 0.05))
    for i in range(5):
        a = -pi / 2 + i * 2 * pi / 5 + 0.1
        ctx.new_path(); ctx.arc(r * 0.55 * math.cos(a), r * 0.55 * math.sin(a), r * 0.05, 0, 2 * pi)
        ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
    eyes(ctx, [(-r * 0.13, -r * 0.06), (r * 0.13, -r * 0.06)], max(3, r * 0.07), T, seed)
    smile(ctx, 0, r * 0.2, r * 0.13, max(2, r * 0.04))

def boat(ctx, T, sail="#E8504A", hull="#3D8BD9"):
    """Sail boat, origin at the waterline centre."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -40); ctx.line_to(0, -340); ctx.set_source_rgba(*hexc("#8A6A3F")); ctx.set_line_width(12); ctx.stroke()
    sw = math.sin(T * 1.5) * 6
    poly(ctx, [(12, -330), (12, -70), (160 + sw, -70)]); fs(ctx, sail, "#4A3B35", 5)
    ctx.rectangle(12, -170, 90, 22); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    poly(ctx, [(-12, -290), (-12, -70), (-120 + sw * 0.6, -70)]); fs(ctx, "#FFFFFF", "#4A3B35", 5)
    poly(ctx, [(0, -340), (50, -326), (0, -312)]); ctx.set_source_rgba(*hexc("#FFE066")); ctx.fill()
    ctx.new_path(); ctx.move_to(-185, -55); ctx.line_to(185, -55); ctx.curve_to(170, 0, 140, 25, 110, 30)
    ctx.line_to(-110, 30); ctx.curve_to(-140, 25, -170, 0, -185, -55); ctx.close_path(); fs(ctx, hull, "#4A3B35", 6)
    ctx.rectangle(-170, -42, 340, 12); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    for x in (-90, 0, 90):
        ctx.new_path(); ctx.arc(x, -8, 13, 0, 2 * pi); fs(ctx, "#FFFFFF", "#4A3B35", 4)

def wave_cover(ctx, T, x0, x1, y, col="#6CC4EA"):
    """A strip of water in front of a boat's hull."""
    ctx.new_path(); ctx.move_to(x0, y)
    x = x0
    while x <= x1:
        ctx.line_to(x, y + 8 * math.sin(x / 40 + T * 2)); x += 10
    ctx.line_to(x1, y + 60); ctx.line_to(x0, y + 60); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()

# ---------------- beach scenery ----------------
SAND_DOTS = [(int(x), int(y)) for x, y in zip(np.random.default_rng(21).uniform(10, 1070, 70), np.random.default_rng(22).uniform(1380, 1900, 70))]
PEBBLES = [(140, 1720, "#F7A6B5"), (420, 1810, "#FFFFFF"), (760, 1760, "#F7C9A0"), (980, 1860, "#FFFFFF"), (60, 1880, "#F7C9A0")]
def beach(ctx, T, top="#8ED3F6", bot="#E8F7FD", sea_top=1120, shore=1330, sun=(880, 760), sunset=False):
    g = cairo.LinearGradient(0, 0, 0, sea_top)
    g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3])
    ctx.set_source(g); ctx.paint()
    if sun:
        sc_ = "#FFC25A" if sunset else "#FFD95A"
        for r, a in ((190, 0.10), (140, 0.18)):
            ctx.new_path(); ctx.arc(sun[0], sun[1], r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
        ctx.new_path(); ctx.arc(sun[0], sun[1], 90, 0, 2 * pi); ctx.set_source_rgba(*hexc(sc_)); ctx.fill()
    for x0, y, s, sp in ((80, 700, 0.85, 7), (560, 650, 0.7, 5), (330, 880, 0.55, 6)):
        if y > sea_top - 60: continue
        x = (x0 + T * sp) % 1400 - 180
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # sea
    g = cairo.LinearGradient(0, sea_top, 0, shore)
    sea1, sea2 = ("#7FB8E0", "#B6D9EE") if sunset else ("#4FB3E0", "#9EDDF3")
    g.add_color_stop_rgb(0, *hexc(sea1)[:3]); g.add_color_stop_rgb(1, *hexc(sea2)[:3])
    ctx.rectangle(0, sea_top, W, shore - sea_top + 40); ctx.set_source(g); ctx.fill()
    ctx.rectangle(0, sea_top, W, 6); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(5)
    for i in range(9):
        row = i % 3
        y = sea_top + 40 + row * (shore - sea_top - 80) / 2.4
        x = (i * 157 + T * (18 + row * 6)) % 1200 - 60
        ctx.new_path(); ctx.arc(x, y + 14, 26 + row * 6, pi * 1.2, pi * 1.8); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.stroke()
    # foam and sand
    def edge(off):
        ctx.new_path(); ctx.move_to(0, H)
        x = 0
        while x <= W:
            ctx.line_to(x, shore + off + 10 * math.sin(x / 70 + T * 1.4)); x += 12
        ctx.line_to(W, H); ctx.close_path()
    edge(-8); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    edge(10); ctx.set_source_rgba(*hexc("#E7C98C" if sunset else "#EFD39A")); ctx.fill()
    edge(28); ctx.set_source_rgba(*hexc("#F2D9A6" if sunset else "#F7E2B0")); ctx.fill()
    for i, (x, y) in enumerate(SAND_DOTS):
        if y < shore + 40: continue
        ctx.new_path(); ctx.arc(x, y, 3 + i % 3, 0, 2 * pi); ctx.set_source_rgba(*hexc("#D9B878", 0.6)); ctx.fill()
    for x, y, c in PEBBLES:
        ellipse(ctx, x, y, 16, 10); ctx.set_source_rgba(*hexc(c, 0.9)); ctx.fill()

def beach_sunset(ctx, T):
    beach(ctx, T, "#F9C3A8", "#FFF1D6", sea_top=1120, shore=1330, sun=(800, 1080), sunset=True)

# ---------------- cards ----------------
def card(draw_item, label, col, w=230, h=250, glow_k=0.0):
    def d(ctx):
        if glow_k > 0:
            rrect(ctx, -w / 2 - 18, -h / 2 - 18, w + 36, h + 36, 50); ctx.set_source_rgba(*hexc("#FFE066", 0.7 * glow_k)); ctx.fill()
        rrect(ctx, -w / 2, -h / 2, w, h, 36); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.stroke()
        ctx.save(); rrect(ctx, -w / 2 + 8, -h / 2 + 8, w - 16, h - 16, 30); ctx.clip()
        ctx.translate(0, h / 2 - 72); draw_item(ctx); ctx.restore()
        fit_text(ctx, label, 0, h / 2 - 22, 50, w - 30, col)
    return d

# item drawers for cards: origin at the item's base, scaled to fit
def it_hat(big):
    return lambda c: draw_at(c, 0, -30, sunhat, 0.95 if big else 0.42)
def it_castle(big):
    return lambda c: draw_at(c, 0, 0, castle, 0.55 if big else 0.25)
def it_shell(big):
    return lambda c: draw_at(c, 0, -4, shell, 1.2 if big else 0.5)

# ---------------- characters with props ----------------
BIG_ON = (-322, 2.0)     # bunny-local brim height and scale for the big hat (covers her eyes)
SML_ON = (-388, 0.9)     # ... and for the small hat (sits just right between her ears)
def hat_on(bx, s, T, which, hop=0.0, ground=GROUND):
    ly, hs = BIG_ON if which == "big" else SML_ON
    x, y = bunny_pt(bx, s, T, ly, hop, ground)
    return x, y, hs * s

def bunny_hat(ctx, bx, s, T, which=None, hop=0.0, wave=None, ground=GROUND, wobble=0.0):
    bunny(ctx, bx, ground, s, T, wave=wave, hop=hop)
    if which:
        x, y, hs = hat_on(bx, s, T, which, hop, ground)
        draw_at(ctx, x, y, sunhat, hs, rot=wobble)

def matt_wave(ctx, x, s, T, t, mo, on, ground=GROUND, hop=0.0):
    matt(ctx, x, ground, s, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo, hop=hop)

def sea_col(y, sea_top, shore):
    p = max(0, min(1, (y - sea_top) / (shore - sea_top)))
    a = hexc("#4FB3E0"); b = hexc("#9EDDF3")
    return "#%02X%02X%02X" % tuple(int(255 * (a[i] + (b[i] - a[i]) * p)) for i in range(3))

def boat_at(ctx, T, x, y, s, sail, hull, sea_top, shore, alpha=1.0):
    def d(c):
        boat(c, T, sail, hull)
    draw_at(ctx, x, y, d, s, alpha)
    wl = y + 8 * s
    wave_cover(ctx, T, x - 200 * s, x + 200 * s, wl, sea_col(wl + 20, sea_top, shore))

# ---------------- scenes ----------------
HAT_BIG = (450, 985, 1.4)     # where the hats wait (x, y, world scale)
HAT_SML = (705, 1005, 0.63)
BX3, BS3 = 830, 0.7           # Bunny in the hat scenes
CASTLE_BIG = (470, 1450)
CASTLE_SML = (720, 1462)
SHELL_BIG = (500, 1475, 1.3)
SHELL_SML = (665, 1485, 0.55)
CRAB = (855, 1505, 1.0)

def fly(t, t0, d, a, b, lift=120):
    """Position and scale of something flying from a=(x,y,s) to b=(x,y,s)."""
    p = ramp(t, t0, t0 + d)
    x, y = arc_path(p, a[:2], b[:2], lift)
    return x, y, lerp(a[2], b[2], ease(p)), p

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    D = sc["dur"]
    mo = mouth_at(sc, t)
    if s == 1:
        beach(ctx, T)
        title(ctx, "Big and Small", t, BLUE)
        # hook: a big beach ball bounces in, a tiny one rolls beside it
        bk = kfrom(t, 0.05, 0.5)
        bounce = abs(math.sin(t * pi * 1.6)) * 70 * math.exp(-t * 0.9)
        pop(ctx, 600, 1000 - bounce, bk, 1.0, lambda c: beach_ball(c, 175, T * 0.4))
        sk = kfrom(t, 0.35, 0.5)
        pop(ctx, 790, 1425, sk, 1.0, lambda c: beach_ball(c, 42, T * 1.6))
        pill(ctx, 600, 735, "BIG", BIGC, kfrom(t, 0.4, 0.5), 84)
        pill(ctx, 790, 1300, "small", SMLC, kfrom(t, 0.8, 0.5), 46)
        on = ramp(t, 0.1, 0.45) * (1 - ramp(t, lend(sc, 1) - 0.2, lend(sc, 1) + 0.3))
        matt_wave(ctx, 210, 0.8, T, t, mo, on)
        k2 = kfrom(t, L[2]["start"] - 0.2, 0.7)
        if k2 > 0:
            ctx.push_group(); bunny(ctx, 950, GROUND, 0.5, T, wave=wave_angle(T, 0.8), hop=hop_at(t, L[2]["start"], 16, 1.4))
            ctx.pop_group_to_source(); ctx.paint_with_alpha(k2)
    elif s == 2:
        beach(ctx, T)
        umbrella_x = 860
        draw_at(ctx, umbrella_x, 1470, lambda c: umbrella(c, T, 430, 210))
        title(ctx, "At the Beach", t, TEAL)
        mk = marks(sc, 1)
        pop(ctx, 470, 1420, kfrom(t, mk[1] - 0.1, 0.5), 1.0 * pulse(t, mk[1], mk[2] - 0.2), lambda c: starfish(c, 110, "#F7A23B", T, 0.4))
        pill(ctx, 470, 1225, "big", BIGC, kfrom(t, mk[1], 0.5), 64)
        pop(ctx, 660, 1462, kfrom(t, mk[2] - 0.1, 0.5), 1.0 * pulse(t, mk[2], D), lambda c: starfish(c, 38, "#F28CA0", T, 1.3))
        pill(ctx, 690, 1335, "small", SMLC, kfrom(t, mk[2], 0.5), 50)
        matt(ctx, 200, GROUND, 0.72, T, mouth=mo, right=0.25 + 1.0 * ramp(t, mk[1], mk[1] + 0.4))
        bunny(ctx, 880, GROUND, 0.55, T, hop=hop_at(t, L[0]["start"] + 0.4, 12, 1.2))
    elif s in (3, 4):
        beach(ctx, T)
        mk1 = marks(sc, 1) if s == 3 else None
        bhop = 0.0
        if s == 3:
            title(ctx, "Two Hats", t, ORNG)
            kb = kfrom(t, mk1[1] - 0.1, 0.5); ks = kfrom(t, mk1[2] - 0.1, 0.5)
            pills_off = 1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)
            pill(ctx, 450, 810, "big hat", BIGC, kb * pills_off, 54)
            pill(ctx, 715, 915, "small hat", SMLC, ks * pills_off, 46)
            bhop = hop_at(t, L[3]["start"] + 0.2, 10, 1.6)
            # the big hat flies onto Bunny's head and slides over her eyes
            tb = L[2]["start"] + 0.3
            hb = hat_on(BX3, BS3, T, "big", bhop)
            x, y, sc_, p = fly(t, tb, 1.0, HAT_BIG, hb)
            wob = 0.1 * math.sin(T * 2 * pi * 0.8) * ramp(t, tb + 1.0, tb + 1.4)
            bunny(ctx, BX3, GROUND, BS3, T, hop=bhop)
            pop(ctx, x, y, kb, sc_, sunhat) if p < 1 else draw_at(ctx, x, y, sunhat, sc_, rot=wob)
            pop(ctx, *HAT_SML[:2], ks, HAT_SML[2], sunhat)
            if t > L[3]["start"]:
                floating_hearts(ctx, T, sc["start"] + L[3]["start"] + 0.3, BX3, 1020, n=3)
            matt(ctx, 210, GROUND, 0.72, T, mouth=mo, right=0.25 + 1.1 * ramp(t, mk1[1], mk1[1] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)))
        else:
            title2(ctx, t, "Just Right!", GREEN, "Your Turn!", YT, L[2]["start"])
            bhop = hop_at(t, L[1]["start"], 14, 1.6)
            # big hat goes back, small hat flies on
            hb = hat_on(BX3, BS3, T, "big", bhop)
            xb, yb, sb, pb = fly(t, 0.15, 0.9, hb, HAT_BIG, 110)
            hs = hat_on(BX3, BS3, T, "small", bhop)
            xs, ys, ss, ps = fly(t, 0.7, 1.0, HAT_SML, hs, 130)
            bunny(ctx, BX3, GROUND, BS3, T, hop=bhop)
            draw_at(ctx, xb, yb, sunhat, sb, rot=0.1 * math.sin(T * 2 * pi * 0.8) * (1 - pb))
            draw_at(ctx, xs, ys, sunhat, ss)
            mk0 = marks(sc, 0)
            if t > mk0[1]:
                sparkles(ctx, T, sc["start"] + mk0[1], BX3, 1230, 140)
            ear_cue(ctx, 640, 800, kfrom(t, lend(sc, 2) + 0.1, 0.5), T)
            ra = ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4))
            matt(ctx, 210, GROUND, 0.72, T, mouth=mo, left=0.25 + 2.3 * ra, right=0.25 + 2.3 * ra, hop=hop_at(t, L[1]["start"], 12, 1.4))
    elif s in (5, 6):
        beach(ctx, T)
        if s == 5:
            title2(ctx, t, "The Big Hat!", BIGC, "Sand Castles", ORNG, L[1]["start"])
            mk0 = marks(sc, 0)
            hk = kfrom(t, 0.05, 0.4) * (1 - ramp(t, L[1]["start"] + 0.1, L[1]["start"] + 0.6))
            if hk > 0:
                glow(ctx, HAT_BIG[0], HAT_BIG[1] - 30, 200, ramp(t, mk0[1] - 0.1, mk0[1] + 0.3) * hk, T)
                draw_at(ctx, HAT_BIG[0], HAT_BIG[1], sunhat, HAT_BIG[2] * pulse(t, mk0[1], L[1]["start"]), alpha=hk)
                pill(ctx, 450, 810, "big", BIGC, kfrom(t, mk0[1], 0.4) * hk, 64)
                if t > mk0[1]: sparkles(ctx, T, sc["start"] + mk0[1], HAT_BIG[0], HAT_BIG[1] - 30, 170)
            cx, cy = CASTLE_BIG; bw, bh, col, cw, ch = 200, 200, BLUE, 230, 230
            appear = L[1]["start"] + 0.5; fli = 2; reveal = L[3]["start"] - 0.1
        else:
            title(ctx, "Small Castle", t, PINK)
            draw_at(ctx, CASTLE_BIG[0], CASTLE_BIG[1], lambda c: castle(c, 230, 230))
            cx, cy = CASTLE_SML; bw, bh, col, cw, ch = 88, 88, PINK, 100, 100
            appear = L[0]["start"] + 0.2; fli = 1; reveal = L[2]["start"] - 0.1
        # bucket: fill it, pat it, flip!
        fm = marks(sc, fli)
        fill = ramp(t, fm[0], fm[0] + 0.8)
        pat = 1 - 0.06 * abs(math.sin((t - fm[1]) * pi / 0.3)) if fm[1] <= t <= fm[1] + 0.9 else 1.0
        flip = ramp(t, fm[2] + 0.3, fm[2] + 0.9)
        lift = ramp(t, reveal, reveal + 0.8)
        if t >= reveal:
            draw_at(ctx, cx, cy, lambda c: castle(c, cw, ch, RED if s == 5 else "#3D8BD9"))
            sparkles(ctx, T, sc["start"] + reveal + 0.2, cx, cy - ch * 0.6, ch * 0.8)
        bk = kfrom(t, appear, 0.5)
        if bk > 0 and lift < 1:
            ctx.save(); ctx.translate(cx, cy - bh / 2 - lift * 260 - flip * 4); ctx.rotate(pi * ease(flip)); ctx.scale(1, pat)
            sc_ = 0.55 + 0.45 * ease_out(bk)
            ctx.scale(sc_, sc_); ctx.translate(0, bh / 2)
            ctx.push_group(); bucket(ctx, col, bw, bh, fill, handle=flip < 0.35); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, bk * 1.6) * (1 - lift))
            ctx.restore()
        if fm[0] <= t <= fm[2] + 1.2:
            for i, m in enumerate(fm):
                lbl = ("fill", "pat", "flip!")[i]
                px = cx - 110 + i * 110 if s == 5 else cx
                py = cy - bh - (230 if s == 5 else 190)
                on = 1 if (i == len(fm) - 1 or t < fm[i + 1]) else 0
                pill(ctx, px, py, lbl, col, kfrom(t, m, 0.4) * (1 - ramp(t, fm[2] + 0.9, fm[2] + 1.2)) * on, 50)
        if s == 5:
            pill(ctx, 470, 1010, "big castle", BIGC, kfrom(t, L[3]["start"] + 0.2, 0.5), 54)
            matt(ctx, 190, GROUND, 0.7, T, mouth=mo, right=0.25 + 0.9 * ramp(t, fm[1], fm[1] + 0.3) * (1 - ramp(t, fm[2] + 0.2, fm[2] + 0.5)),
                 hop=hop_at(t, L[3]["start"], 12, 1.2))
            bunny_hat(ctx, 880, 0.5, T, "small", hop=hop_at(t, L[3]["start"] + 0.2, 12, 1.2))
        else:
            m3 = marks(sc, 3)
            pill(ctx, 470, 1010, "big", BIGC, kfrom(t, m3[0], 0.4), 60)
            pill(ctx, 720, 1225, "small", SMLC, kfrom(t, m3[1], 0.4), 50)
            matt(ctx, 190, GROUND, 0.7, T, mouth=mo, hop=hop_at(t, L[3]["start"], 10, 1.0))
            bh_ = hop_at(t, L[2]["start"], 14, 1.6)
            bunny_hat(ctx, 905, 0.5, T, "small", hop=bh_)
            if t > L[2]["start"]:
                floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.3, 760, 1150, n=4)
    elif s in (7, 8):
        beach(ctx, T)
        cxw, cyw, csw = CRAB
        if s == 7:
            title2(ctx, t, "Little Crab", ORNG, "Your Turn!", YT, L[2]["start"] + 0.2)
            walkp = ramp(t, 0.1, L[0]["start"] + L[0]["dur"] + 0.3)
            cx = lerp(1180, cxw, walkp)
            walk = 1.0 if 0.1 < walkp < 0.99 else 0.0
            mk = marks(sc, 1); mq = marks(sc, 2)
            kb = kfrom(t, mk[0] + 0.3, 0.5); ks = kfrom(t, mk[0] + 0.7, 0.5)
            pb = pulse(t, mq[1], mq[2]) ; ps = pulse(t, mq[2], D)
            pop(ctx, SHELL_BIG[0], SHELL_BIG[1], kb, SHELL_BIG[2] * pb, shell)
            pop(ctx, SHELL_SML[0], SHELL_SML[1], ks, SHELL_SML[2] * ps, shell)
            pill(ctx, 500, 1265, "big", BIGC, kfrom(t, mk[1], 0.4), 56)
            pill(ctx, 665, 1350, "small", SMLC, kfrom(t, mk[2], 0.4), 48)
            draw_at(ctx, cx, cyw, lambda c: crab(c, T, walk=walk), csw)
            ear_cue(ctx, 640, 880, kfrom(t, lend(sc, 2) + 0.1, 0.5), T)
            matt(ctx, 140, GROUND, 0.6, T, mouth=mo, right=0.25 + 1.0 * ramp(t, mk[1], mk[1] + 0.4) * (1 - ramp(t, mq[0], mq[0] + 0.4)))
            bunny_hat(ctx, 318, 0.45, T, "small")
        else:
            title(ctx, "A Cozy Home", t, TEAL)
            mk = marks(sc, 0)
            pop(ctx, SHELL_BIG[0], SHELL_BIG[1], 1.0, SHELL_BIG[2], shell)
            target = (cxw, cyw - 70 * csw, 0.75 * csw)
            x, y, ss, p = fly(t, mk[1] + 0.3, 1.1, SHELL_SML, target, 160)
            glow(ctx, SHELL_SML[0], SHELL_SML[1] - 30, 100, ramp(t, mk[1] - 0.1, mk[1] + 0.2) * (1 - ramp(t, mk[1] + 0.3, mk[1] + 0.6)), T)
            pill(ctx, 665, 1350, "small", SMLC, 1 - ramp(t, mk[1] + 0.2, mk[1] + 0.6), 48)
            wave = ramp(t, L[2]["start"], L[2]["start"] + 0.3)
            home = 1.0 if p >= 1 else 0.0
            if p < 1:
                draw_at(ctx, x, y, shell, ss, rot=0.12 * ease(p))
            draw_at(ctx, cxw, cyw - hop_at(t, mk[2], 8, 1.0), lambda c: crab(c, T, wave=wave, home=home), csw)
            if t > mk[2]:
                sparkles(ctx, T, sc["start"] + mk[2], cxw, cyw - 100, 140)
            pill(ctx, cxw - 30, 1250, "just right!", GREEN, kfrom(t, mk[2], 0.5), 50)
            if t > L[1]["start"]:
                floating_hearts(ctx, T, sc["start"] + L[1]["start"] + 0.3, cxw - 40, 1180, n=4)
            matt(ctx, 140, GROUND, 0.6, T, mouth=mo, right=0.25 + (wave_angle(T) - 0.25) * wave, hop=hop_at(t, L[1]["start"], 10, 1.2))
            bunny_hat(ctx, 318, 0.45, T, "small", wave=wave_angle(T, 0.8) if wave > 0.5 else None)
    elif s == 9:
        beach(ctx, T)
        title2(ctx, t, "Move With Me!", PURP, "Your Turn!", YT, L[0]["start"] + 1.2)
        m2 = marks(sc, 2)
        seq = [(L[0]["start"] + 1.2, "big"), (L[1]["start"] + 0.2, "small"), (m2[0], "big"), (m2[1], "small"), (m2[2], "big")]
        state, t0 = None, 0.0
        for tt, st_ in seq:
            if t >= tt: state, t0 = st_, tt
        k = kfrom(t, t0, 0.45)
        if state == "big":
            pop(ctx, 540, 820, k, 1.0, lambda c: text(c, "BIG!", 0, 60, 190, BIGC))
            arms = pi * 0.9 + 0.06 * math.sin(T * 4)
        elif state == "small":
            pop(ctx, 540, 820, k, 1.0, lambda c: text(c, "small", 0, 22, 66, SMLC))
            arms = -0.45
        else:
            arms = 0.25
        # smooth the arms between poses
        prev = 0.25
        for tt, st_ in seq:
            if tt < t0: prev = pi * 0.9 if st_ == "big" else -0.45
        a = lerp(prev if state else 0.25, arms, ramp(t, t0, t0 + 0.35)) if state else 0.25
        hm = hop_at(t, m2[3], 14, 1.4) + (hop_at(t, t0, 8, 0.5) if state == "big" else 0.0)
        matt(ctx, 360, GROUND, 0.9, T, left=a, right=a, mouth=mo, hop=hm)
        bunny(ctx, 790, GROUND, 0.62, T, wave=(pi * 0.9 if state == "big" else None), hop=hm * 0.8)
        if t > m2[3]:
            floating_hearts(ctx, T, sc["start"] + m2[3] + 0.2, 640, 1000, n=5)
    elif s in (10, 11):
        ST, SH = 900, 1330
        beach(ctx, T, sea_top=ST, shore=SH, sun=(880, 700))
        bob1 = math.sin(T * 1.4) * 8; bob2 = math.sin(T * 1.7 + 1) * 6
        if s == 10:
            title2(ctx, t, "Boats", BLUE, "Your Turn!", YT, L[2]["start"])
            pin = ramp(t, 0.1, 1.8)
            bx1 = lerp(-260, 380, pin); bx2 = lerp(1300, 780, pin)
            mk = marks(sc, 1)
            pill(ctx, 380, 735, "big", BIGC, kfrom(t, mk[0] + 0.5, 0.4), 60)
            pill(ctx, 780, 990, "small", SMLC, kfrom(t, mk[1] + 0.5, 0.4), 48)
            ear_cue(ctx, 580, 1460, kfrom(t, lend(sc, 2) + 0.1, 0.5), T)
            g1 = g2 = 0.0; ps1 = pulse(t, lend(sc, 2), D)
        else:
            mk = marks(sc, 0)
            off = ramp(t, L[2]["start"] + 1.0, D + 3) * 420
            bx1 = 380 + off; bx2 = 780 + off * 0.8
            title2(ctx, t, "The Big Boat!", BIGC, "Bye-Bye, Boats!", TEAL, L[2]["start"] + 1.0)
            g1 = ramp(t, mk[1] - 0.1, mk[1] + 0.3) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
            g2 = ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4))
            ps1 = 1.0
            pill(ctx, 380, 735, "big boat", BIGC, kfrom(t, mk[1], 0.4) * (1 - ramp(t, L[2]["start"] + 0.8, L[2]["start"] + 1.2)), 56)
            pill(ctx, 780, 990, "small boat", SMLC, kfrom(t, L[1]["start"], 0.4) * (1 - ramp(t, L[2]["start"] + 0.8, L[2]["start"] + 1.2)), 44)
            if t > mk[1]: sparkles(ctx, T, sc["start"] + mk[1], 380, 1000, 220)
        glow(ctx, bx1, 1030, 260, g1, T)
        glow(ctx, bx2, 1140, 120, g2, T, "#FFC2D4")
        boat_at(ctx, T, bx2, 1210 + bob2, 0.45 * (pulse(t, L[1]["start"], L[2]["start"]) if s == 11 else 1), "#F7C23B", "#D9517C", ST, SH)
        boat_at(ctx, T, bx1, 1190 + bob1, 1.15 * (pulse(t, mk[1], L[1]["start"]) if s == 11 else ps1), "#E8504A", "#3D8BD9", ST, SH)
        wv = ramp(t, L[2]["start"] + 1.0, L[2]["start"] + 1.4) if s == 11 else 0.0
        hm = hop_at(t, L[2]["start"], 12, 1.0) if s == 11 else 0.0
        matt(ctx, 150, GROUND + 60, 0.55, T, mouth=mo, right=0.25 + (wave_angle(T) - 0.25) * wv, hop=hm)
        bunny_hat(ctx, 940, 0.42, T, "small", ground=GROUND + 60, wave=wave_angle(T, 0.8) if wv > 0.5 else None, hop=hm)
    elif s == 12:
        beach(ctx, T)
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
        title(ctx, "Let's Remember!", t, GREEN)
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        items = [(0, 0, it_hat(True), "big", m0[1]), (0, 1, it_hat(False), "small", m0[2]),
                 (1, 0, it_castle(True), "big", m1[0]), (1, 1, it_castle(False), "small", m1[1]),
                 (2, 0, it_shell(True), "big", m1[2]), (2, 1, it_shell(False), "small", m1[3])]
        for i, (cx_, ry, fn, lbl, m) in enumerate(items):
            x = 230 + cx_ * 270; y = 800 + ry * 275
            k = kfrom(t, m - 0.1, 0.5)
            nxt = items[i + 1][4] - 0.1 if i + 1 < len(items) else lend(sc, 1) + 0.3
            pop(ctx, x, y + math.sin(T * 1.3 + i) * 5, k, 0.98 * pulse(t, m - 0.1, nxt), card(fn, lbl, BIGC if lbl == "big" else SMLC))
        hm = hop_at(t, L[2]["start"] + 0.1, 16, L[2]["dur"] + 0.4)
        matt(ctx, 120, GROUND + 30, 0.5, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mo, hop=hm)
        bunny_hat(ctx, 950, 0.42, T, "small", hop=hm * 0.9, ground=GROUND + 30)
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, 560, 1400, n=5)
    elif s == 13:
        beach_sunset(ctx, T)
        title(ctx, "Bye-Bye, Beach!", t, ORNG)
        draw_at(ctx, 470, 1420, lambda c: castle(c, 230, 230), 0.62)
        draw_at(ctx, 590, 1432, lambda c: castle(c, 100, 100, "#3D8BD9"), 0.62)
        draw_at(ctx, 680, 1480, lambda c: crab(c, T, wave=1.0, home=1.0), 0.5)
        on = ramp(t, 0.2, 0.7)
        matt_wave(ctx, 240, 0.9, T, t, mo, on, ground=GROUND + 40)
        bunny_hat(ctx, 880, 0.62, T, "small", ground=GROUND + 40, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        floating_hearts(ctx, T, sc["start"] + L[1]["start"], 560, 1150, n=5, life=3.5)
    caption(ctx, sc, t)
