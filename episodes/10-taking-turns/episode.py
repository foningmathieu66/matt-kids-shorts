"""Episode 10: Taking Turns with Matt — a "whose turn is next?" guessing game at the park."""
from lib import *

TITLE = "Taking Turns with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format: a game. Matt and Bunny take turns with bubbles, a drum and a block
# tower, and children guess "whose turn is next?". Each question ends a scene;
# the answer opens the next scene with "Let's see..." so children get a calm
# pause to answer. Then a clapping turn game and kind words for turns.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi there! Today, let's learn about taking turns!"),
    (1, N, "And here comes Bunny!"),
    (2, N, "Matt and Bunny are playing at the park."),
    (2, M, "Taking turns means,|first me,|then you!"),
    (2, N, "My turn,|your turn.|Everybody gets a turn!"),
    (3, N, "Let's play a guessing game!"),
    (3, M, "Watch closely. Whose turn is next?"),
    (3, N, "Matt,|or Bunny?"),
    (4, N, "Here is a bubble wand."),
    (4, M, "My turn first!|Blow,|blow!"),
    (4, N, "Lots of bubbles!|Now, whose turn is it?"),
    (5, N, "Let's see.|It's Bunny's turn! Great job!"),
    (5, M, "Here you go, Bunny. Your turn!"),
    (5, N, "Bunny blows bubbles too!|Pop,|pop,|pop!"),
    (6, N, "Now Bunny has a little drum."),
    (6, N, "Tap,|tap,|tap!"),
    (6, M, "I can wait. Waiting is kind."),
    (6, N, "Whose turn is next?"),
    (7, N, "Let's see.|Matt's turn! You got it!"),
    (7, N, "Bunny says, your turn, Matt!"),
    (7, M, "Thank you, Bunny!|Boom,|boom,|boom!"),
    (8, N, "Let's build a tower,|one block at a time."),
    (8, M, "I add a red block."),
    (8, N, "Bunny adds a blue block."),
    (8, M, "I add a red block."),
    (8, N, "Who adds the next block?"),
    (9, N, "Let's see.|Bunny! A blue block! Great job!"),
    (9, M, "We built it together! Hooray!"),
    (10, N, "Now let's take turns clapping!"),
    (10, M, "Matt claps.|Clap,|clap!"),
    (10, N, "Bunny claps.|Clap,|clap!"),
    (10, N, "Now it's your turn! Ready?"),
    (10, N, "Clap,|clap!|Great job, friends!"),
    (11, N, "When it's a friend's turn, we can say:"),
    (11, M, "Your turn!"),
    (11, N, "And when we get a turn, we say:"),
    (11, M, "Thank you!"),
    (12, N, "Let's remember!|My turn,|your turn."),
    (12, N, "Wait and watch.|Say, your turn.|Say, thank you."),
    (12, M, "Great job, friends!"),
    (13, N, "Thanks for playing at the park, friends!"),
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
YT = "#D9517C"      # your turn
MC, BC = TEAL, PINK  # Matt's colour, Bunny's colour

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

def lerp(a, b, p):
    return a + (b - a) * p

def fly(t, t0, d, a, b, lift=140):
    """Position along a soft arc from a to b, starting at t0 for d seconds."""
    p = ease((t - t0) / d) if d > 0 else 1.0
    if t < t0: p = 0.0
    return a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p - lift * math.sin(p * pi), p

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
    tw = min(ctx.text_extents(w).x_advance, 560)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 560, col)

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

def burst(ctx, x, y, k, col="#FFD45A", r=60):
    """Little 'pop' lines radiating out; k runs 0..1."""
    if k <= 0 or k >= 1: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(8):
        a = i * pi / 4 + 0.2
        r0 = r * (0.4 + 0.6 * k); r1 = r0 + r * 0.45
        ctx.new_path(); ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a))
        ctx.set_source_rgba(*hexc(col, 1 - k)); ctx.set_line_width(9); ctx.stroke()

def bk(t, m, d=0.6):
    return (t - m) / d if m <= t <= m + d else 0.0

def matt_hand(x, s, T, ang, hop=0.0, side=1, ground=GROUND):
    bob = math.sin(T * 2.2) * 4
    return x + side * (78 + math.sin(ang) * 150) * s, ground - hop + (-310 + bob + math.cos(ang) * 150) * s

def bunny_hand(bx, s, T, w, hop=0.0, flip=False, ground=GROUND):
    bob = math.sin(T * 2.2 + 1.3) * 4
    dx = (78 + 78 * math.sin(w)) * s
    return bx + (-dx if flip else dx), ground - hop + s * (bob - 185 + 78 * math.cos(w))

def matt_wave(ctx, x, s, T, t, mo, on, ground=GROUND, hop=0.0):
    matt(ctx, x, ground, s, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo, hop=hop)

# ---------------- park setting ----------------
TREES = [(70, 1300, 1.0), (300, 1285, 0.8), (980, 1295, 0.95), (560, 1275, 0.7)]
PFLOW = [(int(x), int(y)) for x, y in zip(np.random.default_rng(17).uniform(30, 1050, 22), np.random.default_rng(18).uniform(1580, 1880, 22))]

def tree(ctx, x, y, s, T, warm=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -18, -150, 36, 150, 14); ctx.set_source_rgba(*hexc("#A57B5B")); ctx.fill()
    sway = math.sin(T * 0.9 + x) * 3
    cols = ("#8CCB7E", "#79BE6C", "#9BD48C") if not warm else ("#A8C47A", "#96B86C", "#B5CC86")
    for (dx, dy, r), c in zip(((0, -230, 95), (-65, -175, 70), (65, -175, 70)), cols):
        ctx.new_path(); ctx.arc(dx + sway, dy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.restore()

def bg_slide(ctx, x, y):
    """Soft background slide (decor only), base at (x, y)."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*hexc("#B9A6E8")); ctx.set_line_width(10)
    for dx in (0, 34):
        ctx.new_path(); ctx.move_to(x + dx, y); ctx.line_to(x + dx, y - 190); ctx.stroke()
    for k in range(4):
        ctx.new_path(); ctx.move_to(x, y - 40 - k * 42); ctx.line_to(x + 34, y - 40 - k * 42); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + 34, y - 190); ctx.curve_to(x + 110, y - 180, x + 130, y - 20, x + 215, y - 8)
    ctx.set_source_rgba(*hexc("#F7C96A")); ctx.set_line_width(24); ctx.stroke()

def bg_swing(ctx, x, y, T):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*hexc("#E39A86")); ctx.set_line_width(10)
    ctx.new_path(); ctx.move_to(x - 90, y); ctx.line_to(x - 60, y - 200); ctx.line_to(x + 60, y - 200); ctx.line_to(x + 90, y); ctx.stroke()
    sw = math.sin(T * 1.1) * 0.12
    ctx.save(); ctx.translate(x, y - 200); ctx.rotate(sw)
    ctx.set_source_rgba(*hexc("#9C8E86", 0.8)); ctx.set_line_width(4)
    for dx in (-22, 22):
        ctx.new_path(); ctx.move_to(dx, 0); ctx.line_to(dx, 150); ctx.stroke()
    rrect(ctx, -32, 148, 64, 14, 6); ctx.set_source_rgba(*hexc("#7DB7E8")); ctx.fill()
    ctx.restore()

def park(ctx, T, warm=False):
    g = cairo.LinearGradient(0, 0, 0, 1350)
    if warm:
        g.add_color_stop_rgb(0, *hexc("#F9C9A8")[:3]); g.add_color_stop_rgb(0.6, *hexc("#FFE3C2")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF4DE")[:3])
    else:
        g.add_color_stop_rgb(0, *hexc("#A8DAF8")[:3]); g.add_color_stop_rgb(1, *hexc("#F2FAFF")[:3])
    ctx.set_source(g); ctx.paint()
    sx, sy = (880, 1050) if warm else (900, 760)
    for r, a in ((150, 0.12), (115, 0.2)):
        ctx.new_path(); ctx.arc(sx, sy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A" if not warm else "#FFC98A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(sx, sy, 78, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A" if not warm else "#FFB86A")); ctx.fill()
    for x0, y, s, sp in ((150, 700, 0.8, 7), (650, 880, 0.65, 5), (420, 1040, 0.55, 6)):
        x = (x0 + T * sp) % 1500 - 200
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # far grass
    ctx.new_path(); ctx.move_to(0, 1290)
    ctx.curve_to(300, 1250, 700, 1270, 1080, 1250); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(*hexc("#B7E0A5" if not warm else "#C9D99A")); ctx.fill()
    for x, y, s in TREES:
        tree(ctx, x, y, s, T, warm)
    bg_swing(ctx, 420, 1330, T)
    bg_slide(ctx, 700, 1330)
    # near grass + a soft sandy play path
    ctx.new_path(); ctx.move_to(0, 1360)
    ctx.curve_to(350, 1335, 750, 1345, 1080, 1365); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(*hexc("#8FD07F" if not warm else "#A9C97A")); ctx.fill()
    ellipse(ctx, 540, 1520, 560, 95); ctx.set_source_rgba(*hexc("#F3E2B8", 0.85)); ctx.fill()
    for i, (x, y) in enumerate(PFLOW):
        c = ("#FFFFFF", "#FFD3E0", "#FFF3A0")[i % 3]
        sway = math.sin(T * 1.2 + i) * 2
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + sway + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.new_path(); ctx.arc(x + sway, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()

# ---------------- props ----------------
SOAP = ("#6EC1F5", "#F58CD0", "#7EDB98", "#F7C948", "#A98BF0")
def soap(ctx, x, y, r, seed=0, alpha=1.0):
    if r <= 1 or alpha <= 0: return
    col = SOAP[seed % len(SOAP)]
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi)
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.25 * alpha); g.add_color_stop_rgba(0.7, *hexc(col)[:3], 0.35 * alpha); g.add_color_stop_rgba(1, *hexc(col)[:3], 0.8 * alpha)
    ctx.set_source(g); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(col, 0.95 * alpha)); ctx.set_line_width(max(3, r * 0.07)); ctx.stroke()
    ellipse(ctx, x - r * 0.38, y - r * 0.42, r * 0.22, r * 0.12, -0.7); ctx.set_source_rgba(1, 1, 1, 0.85 * alpha); ctx.fill()

def wand(ctx, col=PURP):
    """Bubble wand, origin at the grip, loop at (0, -125)."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, 10); ctx.line_to(0, -92); ctx.set_source_rgba(*hexc("#4A3B35", 0.5)); ctx.set_line_width(18); ctx.stroke()
    ctx.new_path(); ctx.move_to(0, 10); ctx.line_to(0, -92); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(12); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -125, 32, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(11); ctx.stroke()
    ctx.new_path(); ctx.arc(-9, -135, 8, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()

def drum(ctx, col=RED, squash=0.0):
    """Little drum, origin at the base centre; about 160 wide and 95 tall."""
    ctx.save(); ctx.scale(1 + 0.05 * squash, 1 - 0.08 * squash)
    ellipse(ctx, 0, -12, 80, 20); fs(ctx, col)
    ctx.new_path(); ctx.rectangle(-80, -80, 160, 68); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.set_source_rgba(*hexc("#4A3B35", 0.55)); ctx.set_line_width(5)
    ctx.new_path(); ctx.move_to(-80, -80); ctx.line_to(-80, -12); ctx.stroke()
    ctx.new_path(); ctx.move_to(80, -80); ctx.line_to(80, -12); ctx.stroke()
    ctx.set_source_rgba(*hexc("#FFD45A")); ctx.set_line_width(6)
    ctx.new_path()
    for i in range(9):
        x = -72 + i * 18; y = -70 if i % 2 == 0 else -22
        ctx.line_to(x, y)
    ctx.stroke()
    ellipse(ctx, 0, -80, 80, 22); fs(ctx, "#FFF3DE")
    ctx.restore()

def blockc(ctx, col, size=120, q=False):
    """Toy block centred on its base at the origin."""
    rrect(ctx, -size / 2, -size, size, size, 18); fs(ctx, col)
    rrect(ctx, -size / 2 + 14, -size + 14, size - 28, size - 28, 12); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.fill()
    if q: text(ctx, "?", 0, -size * 0.25, size * 0.65, "#FFFFFF")

def ghost_block(ctx, size, T):
    a = 0.55 + 0.25 * math.sin(T * 2 * pi * 0.8)
    rrect(ctx, -size / 2, -size, size, size, 18); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill_preserve()
    ctx.set_dash([18, 12]); ctx.set_source_rgba(*hexc(YT, a)); ctx.set_line_width(7); ctx.stroke(); ctx.set_dash([])
    text(ctx, "?", 0, -size * 0.25, size * 0.65, YT)

def badge(ctx, who, T, r=130, col=None):
    col = col or (MC if who == "matt" else BC)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF8EC")); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.clip()
    if who == "matt":
        s = r / 200; matt(ctx, 0, 470 * s + 20, s, T)
    else:
        s = r / 240; bunny(ctx, 0, 300 * s + 20, s, T)
    ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(10); ctx.stroke()

def hourglass(ctx):
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    rrect(ctx, -60, -95, 120, 18, 8); fs(ctx, "#A57B5B")
    rrect(ctx, -60, 77, 120, 18, 8); fs(ctx, "#A57B5B")
    ctx.new_path(); ctx.move_to(-45, -77); ctx.line_to(45, -77); ctx.line_to(8, 0); ctx.line_to(45, 77); ctx.line_to(-45, 77); ctx.line_to(-8, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc("#E6F4FF")); ctx.fill_preserve(); ctx.set_source_rgba(*hexc("#4A3B35", 0.5)); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.move_to(-30, -50); ctx.line_to(30, -50); ctx.line_to(4, -6); ctx.line_to(-4, -6); ctx.close_path(); ctx.set_source_rgba(*hexc("#F7C96A")); ctx.fill()
    ctx.new_path(); ctx.move_to(-42, 74); ctx.line_to(42, 74); ctx.line_to(0, 40); ctx.close_path(); ctx.set_source_rgba(*hexc("#F7C96A")); ctx.fill()

def speech_icon(ctx, label, col):
    rrect(ctx, -95, -70, 190, 110, 45); ctx.new_sub_path()
    ctx.move_to(-30, 38); ctx.line_to(-55, 80); ctx.line_to(5, 38); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    rrect(ctx, -95, -70, 190, 110, 45); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, label, 0, 0, 44, 170, col)

def clap_icon(ctx, k=0.0):
    """Two clapping hands; k=1 hands together, k=0 apart."""
    gap = 26 * (1 - k)
    for side in (-1, 1):
        ctx.save(); ctx.translate(side * (34 + gap), 0); ctx.rotate(side * (0.25 + 0.15 * (1 - k)))
        rrect(ctx, -34, -70, 68, 130, 34); fs(ctx, SKIN)
        ellipse(ctx, -side * 34, 12, 14, 26, side * 0.5); fs(ctx, SKIN)
        ctx.restore()
    if k > 0.6:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(GOLD, (k - 0.6) / 0.4)); ctx.set_line_width(8)
        for a in (-2.3, -1.57, -0.84):
            ctx.new_path(); ctx.move_to(110 * math.cos(a), -40 + 110 * math.sin(a)); ctx.line_to(150 * math.cos(a), -40 + 150 * math.sin(a)); ctx.stroke()

def card(draw_item, label, col, w=240, h=260):
    def d(ctx):
        rrect(ctx, -w / 2, -h / 2, w, h, 36); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.stroke()
        ctx.save(); ctx.translate(0, -28); draw_item(ctx); ctx.restore()
        fit_text(ctx, label, 0, h / 2 - 26, 46, w - 30, col)
    return d

# bubbles: each puff = (time, source, direction, seed)
def bubble_stream(ctx, T, t, puffs, life=4.6):
    for te, (sx, sy), dirx, seed in puffs:
        if t < te: continue
        rng = np.random.default_rng(seed)
        for i in range(4):
            a = t - te - i * 0.12
            if a < 0 or a > life: continue
            vx = rng.uniform(90, 190); vy = rng.uniform(30, 75); R = rng.uniform(28, 52)
            x = sx + dirx * vx * a + math.sin(a * 2.2 + i) * 14
            y = sy - 20 - vy * a - 20 * math.sin(a * 1.3 + i)
            r = R * ease_out(a / 0.5)
            al = 1 - ramp(a, life - 0.9, life)
            soap(ctx, x, y, r, seed + i, al)

# ---------------- layout constants ----------------
MX, MS = 210, 0.72
BX, BS = 880, 0.55
BALL_M = (372, 1262)      # ball held up by Matt (right arm at 1.2)
BALL_B = (765, 1452)      # ball resting at Bunny's feet
TX, BSZ = 560, 120        # block tower centre and block size

def ball_pos(t, legs):
    """legs = list of (t0, from, to); returns the ball position at time t."""
    pos = legs[0][1]
    for t0, a, b in legs:
        if t >= t0:
            x, y, p = fly(t, t0, 0.9, a, b, 170)
            pos = (x, y)
    return pos

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    D = sc["dur"]
    mo = mouth_at(sc, t)
    if s == 1:
        park(ctx, T)
        # hook: big rainbow bubbles float up right away
        for i, (x0, y0, r, vy, ph) in enumerate(((540, 1180, 120, 34, 0.0), (330, 1250, 70, 44, 1.1), (760, 1240, 85, 40, 2.0),
                                                  (450, 1000, 55, 30, 0.6), (680, 980, 62, 28, 1.7), (585, 860, 40, 26, 2.6))):
            k = kfrom(t, 0.05 + i * 0.12, 0.5)
            y = y0 - vy * t
            soap(ctx, x0 + math.sin(T * 1.4 + ph) * 16, y, r * ease_out(k), i, k * ramp(y, 650, 760))
        title(ctx, "Taking Turns", t, PURP)
        draw_at(ctx, 545, 1490, wand, 1.25, kfrom(t, 0.2, 0.5), rot=0.15)
        on = ramp(t, 0.1, 0.45) * (1 - ramp(t, lend(sc, 1) - 0.2, lend(sc, 1) + 0.3))
        matt_wave(ctx, 210, 0.8, T, t, mo, on)
        k2 = kfrom(t, L[2]["start"] - 0.2, 0.7)
        if k2 > 0:
            ctx.push_group(); bunny(ctx, 880, GROUND, 0.55, T, wave=wave_angle(T, 0.8), hop=hop_at(t, L[2]["start"], 16, 1.4))
            ctx.pop_group_to_source(); ctx.paint_with_alpha(k2)
    elif s == 2:
        park(ctx, T)
        title(ctx, "My Turn, Your Turn", t, TEAL)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        legs = [(0, BALL_M, BALL_M), (m1[2] - 0.2, BALL_M, BALL_B), (m2[0] - 0.3, BALL_B, BALL_M), (m2[1] - 0.3, BALL_M, BALL_B)]
        bx, by = ball_pos(t, legs)
        holding = t < m1[2] - 0.2 or (m2[0] + 0.5 < t < m2[1] - 0.3)
        mhop = hop_at(t, m2[2], 14, 1.6); bhop = hop_at(t, m2[2] + 0.15, 14, 1.6)
        bunny(ctx, BX, GROUND, BS, T, hop=bhop + hop_at(t, m1[2] + 0.6, 10, 1.0))
        matt(ctx, MX, GROUND, MS, T, mouth=mo, right=1.2 if holding else 0.25, hop=mhop)
        ball(ctx, bx, by - (mhop if holding else 0), 44, T * 0.8 if not holding else 0)
        # word pills
        first_k = kfrom(t, m1[1], 0.4) * (1 - ramp(t, L[2]["start"] - 0.4, L[2]["start"]))
        then_k = kfrom(t, m1[2], 0.4) * (1 - ramp(t, L[2]["start"] - 0.4, L[2]["start"]))
        pill(ctx, 300, 930, "first me", MC, first_k, 54)
        pill(ctx, 800, 1110, "then you", BC, then_k, 54)
        pill(ctx, 300, 930, "my turn", MC, kfrom(t, m2[0], 0.4) * (1 - ramp(t, m2[2] - 0.2, m2[2] + 0.2)), 54)
        pill(ctx, 800, 1110, "your turn", BC, kfrom(t, m2[1], 0.4) * (1 - ramp(t, m2[2] - 0.2, m2[2] + 0.2)), 54)
        pill(ctx, 540, 900, "everybody gets a turn!", PURP, kfrom(t, m2[2], 0.5), 54)
        if t > m2[2]:
            floating_hearts(ctx, T, sc["start"] + m2[2] + 0.2, 540, 1150, n=5)
    elif s == 3:
        park(ctx, T)
        title(ctx, "Guessing Game!", t, ORNG)
        m2 = marks(sc, 2)
        km = kfrom(t, L[1]["start"] + 0.2, 0.5); kb = kfrom(t, L[1]["start"] + 0.6, 0.5)
        glow(ctx, 310, 900, 190, ramp(t, m2[0], m2[0] + 0.3) * (1 - ramp(t, m2[1] - 0.2, m2[1] + 0.1)), T)
        glow(ctx, 770, 900, 190, ramp(t, m2[1], m2[1] + 0.3), T)
        pop(ctx, 310, 900, km, pulse(t, m2[0], m2[1] - 0.1), lambda c: badge(c, "matt", T))
        pop(ctx, 770, 900, kb, pulse(t, m2[1], D), lambda c: badge(c, "bunny", T))
        pill(ctx, 310, 1100, "Matt", MC, kfrom(t, m2[0], 0.4), 56)
        pill(ctx, 770, 1100, "Bunny", BC, kfrom(t, m2[1], 0.4), 56)
        ear_cue(ctx, 540, 900, kfrom(t, L[1]["start"] + 1.0, 0.5), T)
        matt(ctx, 150, GROUND, 0.58, T, mouth=mo, right=0.25 + 0.9 * ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, lend(sc, 1), lend(sc, 1) + 0.4)))
        bunny(ctx, 905, GROUND, 0.46, T, hop=hop_at(t, L[0]["start"] + 0.3, 12, 1.2))
    elif s == 4:
        park(ctx, T)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        title2(ctx, t, "Bubble Time!", PURP, "Your Turn!", YT, m2[1])
        # the wand pops up in the middle, then flies to Matt's hand
        arm_up = ramp(t, L[1]["start"] - 0.3, L[1]["start"]) * (1 - ramp(t, m2[1], m2[1] + 0.5))
        ang = 0.25 + 1.95 * arm_up
        hx, hy = matt_hand(MX, MS, T, ang)
        wk = kfrom(t, L[0]["start"], 0.5)
        x, y, p = fly(t, L[1]["start"] - 0.5, 0.8, (540, 1260), (hx, hy), 80)
        if p >= 1: x, y = hx, hy
        rot = -0.35 * arm_up if p >= 1 else 0.0
        loop = (x + 125 * 0.9 * math.sin(rot), y - 125 * 0.9 * math.cos(rot))
        bubble_stream(ctx, T, t, [(m1[1], loop, 1, 11), (m1[2], loop, 1, 23), (m1[2] + 0.6, loop, 1, 31)])
        matt(ctx, MX, GROUND, MS, T, mouth=mo, right=ang)
        draw_at(ctx, x, y, wand, 0.9, wk, rot=rot)
        pill(ctx, 560, 1060, "blow!", PURP, kfrom(t, m1[1], 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), 56)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[2]["start"], 12, 1.4))
        ear_cue(ctx, 540, 1180, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
    elif s == 5:
        park(ctx, T)
        m0 = marks(sc, 0); m2 = marks(sc, 2)
        title(ctx, "Bunny's Turn!", t, BC)
        BXF5 = 830
        bw = 0.4 + 1.8 * ramp(t, L[1]["start"] + 0.3, L[1]["start"] + 0.8)
        hop_b = hop_at(t, m0[1], 14, 1.6)
        glow(ctx, BXF5, GROUND - 170 - hop_b, 240, ramp(t, m0[1] - 0.1, m0[1] + 0.3) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), T)
        if t > m0[1]: sparkles(ctx, T, sc["start"] + m0[1], BXF5, GROUND - 250, 170)
        mang = 2.2 * (1 - ramp(t, L[1]["start"] + 0.6, L[1]["start"] + 1.0)) + 0.25 * ramp(t, L[1]["start"] + 0.6, L[1]["start"] + 1.0)
        mh = matt_hand(MX, MS, T, 2.2)
        bh = bunny_hand(BXF5, BS, T, bw, hop_b, flip=True)
        x, y, p = fly(t, L[1]["start"] + 0.2, 1.0, mh, bh, 150)
        rot = lerp(-0.35, -0.3, p)
        bloop = (bh[0] + 125 * 0.8 * math.sin(-0.3), bh[1] - 125 * 0.8 * math.cos(0.3))
        bubble_stream(ctx, T, t, [(L[2]["start"] + 0.2, bloop, -1, 41), (L[2]["start"] + 0.9, bloop, -1, 53)])
        # three big bubbles to pop
        for i, (px, py) in enumerate(((380, 930), (560, 820), (740, 960))):
            k = kfrom(t, L[2]["start"] + 0.6 + i * 0.25, 0.6)
            m = m2[1 + i]
            if t < m:
                soap(ctx, px + math.sin(T * 1.3 + i) * 10, py + math.cos(T * 1.1 + i) * 8, 70 * k, i + 2, k)
            else:
                burst(ctx, px, py, bk(t, m), SOAP[(i + 2) % 5], 70)
                pill(ctx, px, py + 20, "pop!", PURP, kfrom(t, m, 0.3) * (1 - ramp(t, m + 0.9, m + 1.2)), 50)
        matt(ctx, MX, GROUND, MS, T, mouth=mo, right=mang, hop=hop_at(t, m2[3] + 0.3, 12, 1.2))
        bunny(ctx, BXF5, GROUND, BS, T, wave=bw, hop=hop_b, flip=True)
        draw_at(ctx, x, y, wand, 0.9 if p < 1 else 0.8, rot=rot)
        pill(ctx, BXF5 - 90, 1080, "Bunny!", BC, kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)), 56)
    elif s in (6, 7):
        park(ctx, T)
        BXF = 830
        if s == 6:
            title2(ctx, t, "Drum Time!", RED, "Your Turn!", YT, L[3]["start"])
            m1 = marks(sc, 1)
            dk = kfrom(t, L[0]["start"] + 0.2, 0.5)
            w = 1.35
            sq = 0.0
            for m in m1:
                if m - 0.15 <= t <= m + 0.35:
                    q = (t - (m - 0.15)) / 0.5
                    w = 1.35 + 0.6 * abs(math.cos(q * pi)) ; sq = max(sq, math.sin(q * pi))
            if t < m1[0] - 0.4: w = 0.4 + 0.95 * ramp(t, L[0]["start"] + 0.6, L[0]["start"] + 1.1)
            pop(ctx, 700, 1500, dk, 1.0, lambda c: drum(c, RED, sq))
            for i, m in enumerate(m1):
                burst(ctx, 700, 1380, bk(t, m), GOLD, 60)
                pill(ctx, 500 + i * 150, 1110, "tap", RED, kfrom(t, m, 0.3) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), 48)
            bunny(ctx, BXF, GROUND, BS, T, wave=w, flip=True)
            wait_k = kfrom(t, L[2]["start"] + 0.1, 0.5) * (1 - ramp(t, L[3]["start"] + 0.2, L[3]["start"] + 0.6))
            pill(ctx, 250, 930, "I can wait", MC, wait_k, 50)
            matt(ctx, MX, GROUND, MS, T, mouth=mo, left=0.15, right=-0.15)
            if t > L[2]["start"]:
                floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.5, 420, 1200, n=3)
            ear_cue(ctx, 540, 1060, kfrom(t, lend(sc, 3) + 0.05, 0.5), T)
        else:
            m0 = marks(sc, 0); m2 = marks(sc, 2)
            title(ctx, "Matt's Turn!", t, MC)
            hop_m = hop_at(t, m0[1], 14, 1.6)
            glow(ctx, MX, GROUND - 280, 280, ramp(t, m0[1] - 0.1, m0[1] + 0.3) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), T)
            if t > m0[1]: sparkles(ctx, T, sc["start"] + m0[1], MX, GROUND - 330, 190)
            # the drum slides over to Matt
            p = ramp(t, L[1]["start"] + 0.3, L[1]["start"] + 1.3)
            dx = lerp(700, 345, p); ds = lerp(1.0, 1.22, p)
            ang = 0.25
            sq = 0.0
            if t > L[2]["start"]:
                ang = 0.25 + 0.5 * ramp(t, L[2]["start"], L[2]["start"] + 0.5)
            for m in m2[1:]:
                if m - 0.15 <= t <= m + 0.35:
                    q = (t - (m - 0.15)) / 0.5
                    ang = 0.48 + 0.3 * abs(math.cos(q * pi)); sq = max(sq, math.sin(q * pi))
            draw_at(ctx, dx, 1500, lambda c: drum(c, RED, sq), ds)
            for i, m in enumerate(m2[1:]):
                burst(ctx, 345, 1360, bk(t, m), GOLD, 70)
                pill(ctx, 220 + i * 170, 900, "boom", RED, kfrom(t, m, 0.3), 46)
            matt(ctx, MX, GROUND, MS, T, mouth=mo, right=ang, hop=hop_m)
            bunny(ctx, BXF, GROUND, BS, T, wave=None if t < L[1]["start"] else 1.0 + 0.25 * math.sin(T * 2 * pi * 0.8) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)),
                  flip=True, hop=hop_at(t, m2[3] + 0.3, 12, 1.2))
            bubble(ctx, 740, 1060, "Your turn, Matt!", kfrom(t, L[1]["start"], 0.4) * (1 - ramp(t, L[2]["start"] + 0.4, L[2]["start"] + 0.8)), tail=1, color="#FFFFFF", tcol=BC)
            pill(ctx, MX + 30, 900, "Matt!", MC, kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)), 56)
    elif s in (8, 9):
        park(ctx, T)
        BXF = 840
        slots = [(TX, 1500 - i * BSZ) for i in range(4)]
        if s == 8:
            title2(ctx, t, "Block Tower", BLUE, "Your Turn!", YT, L[4]["start"])
            m0 = marks(sc, 0)
            pill(ctx, 540, 960, "one block at a time", BLUE, kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.6)), 50)
            plan = [(1, "m", RED), (2, "b", BLUE), (3, "m", RED)]
        else:
            m0 = marks(sc, 0)
            title(ctx, "Bunny's Turn!", t, BC)
            plan = [(-1, "m", RED), (-1, "b", BLUE), (-1, "m", RED), (0, "b", BLUE)]
        mang = 0.25; bw = None
        flying = []
        for i, (li, who, col) in enumerate(plan):
            if li < 0:
                draw_at(ctx, slots[i][0], slots[i][1], lambda c, col=col: blockc(c, col)); continue
            t0 = L[li]["start"] + 0.35 if s == 8 else m0[1] + 0.1
            up = ramp(t, t0 - 0.4, t0) * (1 - ramp(t, t0 + 1.0, t0 + 1.4))
            if who == "m":
                mang = max(mang, 0.25 + 1.05 * up); src = matt_hand(MX, MS, T, 1.3)
                src = (src[0] + 20, src[1] - 40)
            else:
                bw = 0.4 + 1.2 * up; src = bunny_hand(BXF, BS, T, 1.6, flip=True)
                src = (src[0] - 20, src[1] - 40)
            if t < t0 - 0.3: continue
            x, y, p = fly(t, t0, 0.9, src, slots[i], 150)
            sz = lerp(0.55, 1.0, p)
            flying.append((x, y, sz, col, p, t0))
        if s == 8:
            ghost_k = kfrom(t, L[4]["start"] + 0.2, 0.5)
            if ghost_k > 0:
                draw_at(ctx, slots[3][0], slots[3][1], lambda c: ghost_block(c, BSZ, T), 1.0, ghost_k)
            ear_cue(ctx, 540, 860, kfrom(t, lend(sc, 4) + 0.05, 0.5), T)
        for x, y, sz, col, p, t0 in flying:
            draw_at(ctx, x, y, lambda c, col=col: blockc(c, col), sz)
            if p >= 1:
                sparkles(ctx, T, sc["start"] + t0 + 0.95, x, y - 60, 90, n=4, life=1.6)
        if s == 9:
            hop_b = hop_at(t, m0[1], 14, 1.6)
            glow(ctx, BXF, GROUND - 170, 230, ramp(t, m0[1] - 0.1, m0[1] + 0.3) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), T)
            pill(ctx, BXF - 60, 1080, "Bunny!", BC, kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)), 56)
            hop_all = hop_at(t, L[1]["start"] + 0.4, 16, 1.8)
            if t > L[1]["start"] + 0.3:
                draw_at(ctx, TX, 1500 - 4 * BSZ - 45, lambda c: (star(c, 0, 0, 44, 0), fs(c, "#FFD45A", lw=4)), kfrom(t, L[1]["start"] + 0.3, 0.5) * pulse(t, L[1]["start"] + 0.3, D))
                floating_hearts(ctx, T, sc["start"] + L[1]["start"] + 0.4, TX, 960, n=5)
            ra = ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.6)
            matt(ctx, MX, GROUND, MS, T, mouth=mo, left=0.25 + 2.2 * ra, right=max(mang, 0.25 + 2.2 * ra), hop=hop_all)
            bunny(ctx, BXF, GROUND, BS, T, wave=bw if ra == 0 else 2.2, flip=True, hop=hop_b + hop_all * 0.9)
        else:
            matt(ctx, MX, GROUND, MS, T, mouth=mo, right=mang)
            bunny(ctx, BXF, GROUND, BS, T, wave=bw, flip=True)
    elif s == 10:
        park(ctx, T)
        m1 = marks(sc, 1); m2 = marks(sc, 2); m4 = marks(sc, 4)
        title2(ctx, t, "Clap Turns!", ORNG, "Your Turn!", YT, L[3]["start"])
        # Matt's claps
        up = 0.0
        for m in m1[1:]:
            if m - 0.2 <= t <= m + 0.45:
                up = max(up, math.sin((t - (m - 0.2)) / 0.65 * pi))
        mhands = 0.25 + 2.3 * up
        bw = None
        bup = 0.0
        for m in m2[1:]:
            if m - 0.2 <= t <= m + 0.45:
                bup = max(bup, math.sin((t - (m - 0.2)) / 0.65 * pi))
        if bup > 0: bw = 0.4 + 1.9 * bup
        hop_all = hop_at(t, m4[2], 16, 1.8)
        ra = ramp(t, m4[2], m4[2] + 0.4)
        matt(ctx, MX, GROUND, MS, T, mouth=mo, left=max(mhands, 0.25 + 2.2 * ra), right=max(mhands, 0.25 + 2.2 * ra), hop=hop_all)
        bunny(ctx, BX, GROUND, BS, T, wave=bw if ra == 0 else 2.2, hop=hop_all * 0.9)
        for m in m1[1:]:
            burst(ctx, MX, 1080, bk(t, m), GOLD, 80)
        for m in m2[1:]:
            burst(ctx, BX, 1260, bk(t, m), "#FF8FA8", 70)
        pill(ctx, 300, 960, "clap, clap!", MC, kfrom(t, m1[1], 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), 50)
        pill(ctx, 800, 1130, "clap, clap!", BC, kfrom(t, m2[1], 0.4) * (1 - ramp(t, L[3]["start"], L[3]["start"] + 0.4)), 50)
        # your turn: big clapping hands in the middle
        ck = kfrom(t, L[3]["start"], 0.5)
        together = 0.0
        for m in m4[:2]:
            if m - 0.15 <= t <= m + 0.45:
                together = max(together, math.sin((t - (m - 0.15)) / 0.6 * pi))
        if ck > 0:
            glow(ctx, 540, 960, 200, ck * (0.6 + 0.4 * together), T)
            pop(ctx, 540, 980, ck, 1.15 * pulse(t, L[3]["start"], m4[0]), lambda c: clap_icon(c, together))
            pill(ctx, 540, 1170, "your turn!", YT, ck * (1 - ramp(t, m4[2], m4[2] + 0.4)), 52)
        for m in m4[:2]:
            burst(ctx, 540, 940, bk(t, m), GOLD, 130)
        if t > m4[2]:
            sparkles(ctx, T, sc["start"] + m4[2], 540, 980, 200)
            floating_hearts(ctx, T, sc["start"] + m4[2] + 0.2, 540, 1200, n=5)
    elif s == 11:
        park(ctx, T)
        title(ctx, "Kind Words", t, GREEN)
        legs = [(0, BALL_M, BALL_M), (L[1]["start"] + 0.5, BALL_M, BALL_B), (L[2]["start"] + 0.7, BALL_B, BALL_M)]
        bx, by = ball_pos(t, legs)
        holding = t < L[1]["start"] + 0.5 or t > L[2]["start"] + 1.6
        matt(ctx, MX, GROUND, MS, T, mouth=mo, right=1.2 if holding else 0.25, hop=hop_at(t, L[3]["start"], 12, 1.2))
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[1]["start"] + 1.4, 12, 1.2))
        ball(ctx, bx, by, 44, 0 if holding else T * 0.8)
        bubble(ctx, 360, 920, "Your turn!", kfrom(t, L[1]["start"], 0.4) * (1 - ramp(t, L[2]["start"] + 0.2, L[2]["start"] + 0.6)), tail=-1, tcol=MC)
        bubble(ctx, 360, 920, "Thank you!", kfrom(t, L[3]["start"], 0.4), tail=-1, tcol=MC)
        if t > L[1]["start"] + 1.4:
            floating_hearts(ctx, T, sc["start"] + L[1]["start"] + 1.4, BX, 1150, n=3)
        if t > L[3]["start"] + 0.3:
            floating_hearts(ctx, T, sc["start"] + L[3]["start"] + 0.3, 540, 1150, n=5)
    elif s == 12:
        park(ctx, T)
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
        title(ctx, "Let's Remember!", t, GREEN)
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        items = [(230, 800, lambda c: badge(c, "matt", T, 80), "My turn", MC, m0[1]),
                 (500, 800, lambda c: badge(c, "bunny", T, 80), "Your turn", BC, m0[2]),
                 (770, 800, lambda c: draw_at(c, 0, 0, hourglass, 0.8), "Wait & watch", ORNG, m1[0]),
                 (365, 1080, lambda c: speech_icon(c, "Your turn!", BLUE), "Say it!", BLUE, m1[1]),
                 (635, 1080, lambda c: (heart(c, 0, 0, 62), fs(c, "#FF8FA8")), "Thank you!", PINK, m1[2])]
        for i, (x, y, fn, lbl, col, m) in enumerate(items):
            k = kfrom(t, m - 0.1, 0.5)
            nxt = items[i + 1][5] - 0.1 if i + 1 < len(items) else lend(sc, 1) + 0.3
            pop(ctx, x, y + math.sin(T * 1.3 + i) * 5, k, 0.98 * pulse(t, m - 0.1, nxt), card(fn, lbl, col))
        hm = hop_at(t, L[2]["start"] + 0.1, 16, L[2]["dur"] + 0.4)
        matt(ctx, 130, GROUND + 30, 0.5, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mo, hop=hm)
        bunny(ctx, 930, GROUND + 30, 0.42, T, hop=hm * 0.9)
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, 540, 1400, n=5)
    elif s == 13:
        park(ctx, T, warm=True)
        title(ctx, "Bye-Bye, Park!", t, ORNG)
        for i, col in enumerate((RED, BLUE, RED, BLUE)):
            draw_at(ctx, 545, 1470 - i * 60, lambda c, col=col: blockc(c, col), 0.5)
        draw_at(ctx, 640, 1475, lambda c: drum(c, RED), 0.5)
        on = ramp(t, 0.2, 0.7)
        matt_wave(ctx, 240, 0.9, T, t, mo, on, ground=GROUND + 40)
        bunny(ctx, 860, GROUND + 40, 0.62, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        floating_hearts(ctx, T, sc["start"] + L[1]["start"], 560, 1150, n=5, life=3.5)
    caption(ctx, sc, t)
