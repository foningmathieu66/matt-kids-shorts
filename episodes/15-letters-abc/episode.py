"""Episode 15: The Letters A, B, C with Matt — an original beach chant with actions (clap, jump, wave)."""
from lib import *

TITLE = "A, B, C with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format: an original rhythmic chant with actions, at the beach. Each letter is
# shown and traced (its shape in simple words), then gets its own little chant
# with an action to copy: A (airplane) clap, B (ball) jump, C (castle) wave.
# "Your turn" moments: draw an A in the air, find B's bumps, make a C with your
# hand, and a "what's missing?" game (A _ C). The props are chosen so the words
# start with the same letter in Spanish too (avión, balón, castillo).
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, let's learn the letters A,|B,|and C!"),
    (1, N, "And here comes Bunny!"),
    (2, N, "Letters help us read and write words."),
    (2, M, "Let's learn them with a beach chant,|and move our bodies too!"),
    (3, N, "Look!|Here is the letter A."),
    (3, N, "A has two tall lines,|and one line across."),
    (3, M, "Your turn!|Draw an A in the air!"),
    (4, N, "Up,|down,|across!|Great job!"),
    (4, N, "Now, the A chant!|Clap with me!"),
    (4, M, "A, A, airplane,|zooming by!|Clap your hands|up to the sky!"),
    (5, N, "Here comes a new letter.|It's B!"),
    (5, N, "B has one tall line,|and two round bumps."),
    (5, M, "Can you find the bumps?|Point to them!"),
    (6, N, "One bump,|two bumps!|You found them!"),
    (6, N, "Now, the B chant!|Get ready to jump!"),
    (6, M, "B, B, ball,|bouncing round!|Jump up high,|then touch the ground!"),
    (7, N, "And here is the letter C."),
    (7, N, "C is a big round curve,|like a smile on its side."),
    (7, M, "Your turn!|Make a C with your hand!"),
    (8, N, "Curve your fingers,|just like this.|Wonderful!"),
    (8, N, "Now, the C chant!|Let's wave!"),
    (8, M, "C, C, castle,|made of sand!|Wave hello|with your hand!"),
    (9, N, "Now, let's play a game!|One letter is hiding."),
    (9, N, "Look.|A,|then C."),
    (9, M, "What's missing?|Can you say it?"),
    (10, N, "Let's see.|B!|You got it!"),
    (10, M, "Let's say them all together!|A,|B,|C!"),
    (10, N, "Hooray!"),
    (11, N, "Let's remember!"),
    (11, N, "A,|airplane.|B,|ball.|C,|castle."),
    (11, M, "And we can clap,|jump,|and wave!"),
    (12, N, "The waves say goodbye too.|Swish,|swoosh!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so the Spanish version can swap them)
TXT = dict(
    title="A, B, C!", words_t="Letters Make Words", read="read and write", moves=["clap!", "jump!", "wave!"],
    letA="The Letter A", letB="The Letter B", letC="The Letter C", yourturn="Your Turn!",
    two_lines="two tall lines", across="one line across", air="Draw it in the air!",
    up="up", down="down", across_w="across", great="Great job!",
    chantA="The A Chant", chantB="The B Chant", chantC="The C Chant",
    airplane="airplane", ball="ball", castle="castle",
    clap="clap, clap!", jump="jump!", wave="wave hello!",
    tall_line="one tall line", bumps="two round bumps", find="Find the bumps!",
    bump1="one bump", bump2="two bumps!", found="You found them!",
    curve="a big round curve", smile="a smile!", hand="Make a C!", wonderful="Wonderful!",
    game_t="What's Missing?", hiding="One letter is hiding!", gotit="You got it!", together="A, B, C!",
    hooray="Hooray!", rem_t="Let's Remember!", acts=["clap", "jump", "wave"],
    swish="swish, swoosh!", bye_t="Bye-Bye, Friends!",
)

RED = "#D9534A"
BLUE = "#3D8BD9"
GREEN = "#3FA34D"
PINK = "#D9517C"
ORNG = "#E0742A"
GOLD = "#E8A317"
PURP = "#8E6BD1"
TEAL = "#1E9C8F"
YT = "#D9517C"      # your turn
LCOL = {"A": "#E8504A", "B": "#3D8BD9", "C": "#F28A2E"}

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

def lerp(a, b, p):
    return a + (b - a) * p

def fly(t, t0, d, a, b, lift=140):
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
    tw = min(ctx.text_extents(w).x_advance, 700)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 700, col)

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
    if k <= 0 or k >= 1: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(8):
        a = i * pi / 4 + 0.2
        r0 = r * (0.4 + 0.6 * k); r1 = r0 + r * 0.45
        ctx.new_path(); ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a))
        ctx.set_source_rgba(*hexc(col, 1 - k)); ctx.set_line_width(9); ctx.stroke()

def bk(t, m, d=0.6):
    return (t - m) / d if m <= t <= m + d else 0.0

def fade_in(ctx, k, f):
    if k <= 0: return
    ctx.push_group(); f(); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k))

def dim(ctx, a=0.35):
    ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()


def mattw(ctx, T, t, mo, x=None, s=None, ground=GROUND, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, ground, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def matt_hand(T, ang, x=None, s=None, hop=0.0, ground=GROUND):
    """Where Matt's right hand (viewer's right) is, for arm angle ang."""
    x = MX if x is None else x; s = MS if s is None else s
    bob = math.sin(T * 2.2) * 4
    ex = 78 + math.sin(ang) * 150; ey = -310 + math.cos(ang) * 150 + bob
    return x + s * ex, ground - hop + s * ey

def sun_shape(ctx, x, y, r, T, a=1.0, glow_k=0.0):
    if a <= 0 or r <= 0: return
    for rr, al in ((2.1, 0.10 + 0.08 * glow_k), (1.6, 0.16 + 0.1 * glow_k)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.04 * glow_k * math.sin(T * 4)), 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", al * a)); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(r * 0.16)
    for i in range(12):
        an = T * 0.25 + i * pi / 6
        ctx.new_path(); ctx.move_to(x + r * 1.2 * math.cos(an), y + r * 1.2 * math.sin(an))
        ctx.line_to(x + r * 1.5 * math.cos(an), y + r * 1.5 * math.sin(an))
        ctx.set_source_rgba(*hexc("#FFC93C", a)); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(x - r * 0.3, y - r * 0.3, r * 0.35, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.fill()

def puff(ctx, x, y, s, col, a=1.0):
    ctx.set_source_rgba(*hexc(col, a))
    for dx, dy, r in ((0, 0, 55), (55, -28, 68), (118, 0, 58), (60, 18, 60)):
        ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()

# ---------------- layout ----------------
MX, MS = 175, 0.7
BX, BS = 890, 0.52
SUN = (975, 665)
LX, LBASE, LH = 540, 1030, 320      # the big letter (bottom-centre, height)
CBASE, CH = 985, 205                # the letter, smaller, during its chant
PILL_Y = 1150
CH_PILL = 1068
CARD_Y = 860
ROW = (250, 540, 830)

# ---------------- the beach ----------------
def mixc(c1, c2, p):
    a = hexc(c1); b = hexc(c2); return tuple(a[i] + (b[i] - a[i]) * p for i in range(3))

def puff(ctx, x, y, s, col, a=1.0):
    ctx.set_source_rgba(*hexc(col, a))
    for dx, dy, r in ((0, 0, 55), (55, -28, 68), (118, 0, 58), (60, 18, 60)):
        ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()

SHELLS = ((95, 1655, "#F6B8C6", 0.2), (470, 1735, "#FFE3B8", -0.3), (330, 1840, "#F9C9A8", 0.5), (640, 1860, "#F6B8C6", -0.1))
STARS = ((780, 1700, "#F28A6B"), (200, 1790, "#F2B04B"))

def shell(ctx, x, y, col, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path(); ctx.move_to(0, 18)
    for i in range(7):
        a = pi + i * pi / 6
        ctx.line_to(30 * math.cos(a), 30 * math.sin(a) * 0.9)
    ctx.close_path(); fs(ctx, col, "#B07A55", 3)
    ctx.set_line_width(2.5); ctx.set_source_rgba(*hexc("#B07A55", 0.6))
    for i in range(1, 6):
        a = pi + i * pi / 6
        ctx.new_path(); ctx.move_to(0, 16); ctx.line_to(26 * math.cos(a), 26 * math.sin(a) * 0.9); ctx.stroke()
    ctx.restore()

def sailboat(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-60, 0); ctx.line_to(60, 0); ctx.line_to(40, 22); ctx.line_to(-40, 22); ctx.close_path(); fs(ctx, "#D9534A", lw=3)
    ctx.new_path(); ctx.move_to(0, -6); ctx.line_to(0, -110); ctx.line_to(50, -10); ctx.close_path(); fs(ctx, "#FFFFFF", lw=3)
    ctx.new_path(); ctx.move_to(-6, -90); ctx.line_to(-6, -10); ctx.line_to(-45, -10); ctx.close_path(); fs(ctx, "#FFF3C4", lw=3)
    ctx.restore()

def beach_umbrella(ctx, T):
    x, y = 1005, 1075
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(x + 10, 1490); ctx.line_to(x, y)
    ctx.set_source_rgba(*hexc("#8A6A4A")); ctx.set_line_width(12); ctx.stroke()
    cols = ("#E8504A", "#FFFFFF", "#E8504A", "#FFFFFF", "#E8504A", "#FFFFFF")
    for j in range(6):
        a0 = pi + j * pi / 6; a1 = a0 + pi / 6
        ctx.new_path(); ctx.move_to(x, y + 20); ctx.arc(x, y + 20, 165, a0, a1); ctx.close_path(); fs(ctx, cols[j], lw=4)
    ctx.new_path(); ctx.arc(x, y - 148, 10, 0, 2 * pi); ctx.set_source_rgba(*hexc("#8A6A4A")); ctx.fill()

def bucket(ctx, x, y):
    ctx.new_path(); ctx.move_to(x - 48, y - 90); ctx.line_to(x + 48, y - 90); ctx.line_to(x + 36, y); ctx.line_to(x - 36, y); ctx.close_path()
    fs(ctx, "#3DB5C9", "#1E7F8F", 4)
    rrect(ctx, x - 54, y - 102, 108, 20, 8); fs(ctx, "#5FC9DA", "#1E7F8F", 4)
    ctx.new_path(); ctx.arc(x, y - 92, 46, pi * 1.05, pi * 1.95); ctx.set_source_rgba(*hexc("#1E7F8F")); ctx.set_line_width(5); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(x + 60, y - 130); ctx.line_to(x + 92, y - 20); ctx.set_source_rgba(*hexc("#F2C230")); ctx.set_line_width(10); ctx.stroke()
    ellipse(ctx, x + 96, y - 8, 22, 30, -0.27); fs(ctx, "#F2C230", "#B08A1A", 4)

def beach(ctx, T, warm=0.0, foam=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1060)
    g.add_color_stop_rgb(0, *mixc("#8FD0F5", "#A9C8F0", warm)); g.add_color_stop_rgb(1, *mixc("#E6F7FF", "#FFE2C2", warm))
    ctx.set_source(g); ctx.paint()
    sun_shape(ctx, SUN[0], SUN[1], 52, T, 1.0, 0.3)
    for i, (x0, y, s) in enumerate(((60, 700, 0.7), (560, 650, 0.55))):
        x = (x0 + T * 14) % 1400 - 220
        puff(ctx, x, y, s, "#FFFFFF", 0.95)
    # the sea
    g = cairo.LinearGradient(0, 1060, 0, 1270)
    g.add_color_stop_rgb(0, *hexc("#3FA2D2")[:3]); g.add_color_stop_rgb(1, *hexc("#7FD3E6")[:3])
    ctx.new_path(); ctx.rectangle(0, 1060, W, 230); ctx.set_source(g); ctx.fill()
    sailboat(ctx, (150 + T * 9) % 1300 - 110, 1075, 0.45)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(5)
    for r, y in enumerate((1110, 1160, 1210)):
        for i in range(5):
            x = (i * 260 + T * (18 + r * 8) + r * 90) % 1400 - 160
            ctx.new_path(); ctx.move_to(x, y); ctx.curve_to(x + 25, y - 12, x + 50, y - 12, x + 75, y)
            ctx.set_source_rgba(1, 1, 1, 0.55); ctx.stroke()
    for i in range(10):   # twinkles on the water
        x = (i * 113 + 40) % 1080; y = 1085 + (i * 37) % 150
        a = 0.5 + 0.5 * math.sin(T * 2.5 + i * 1.7)
        star(ctx, x, y, 9, 0.2); ctx.set_source_rgba(1, 1, 1, 0.7 * a); ctx.fill()
    # wet sand, foam and dry sand
    def edge(off, amp):
        ctx.new_path(); ctx.move_to(0, H)
        for x in range(0, W + 41, 40):
            ctx.line_to(x, off + amp * math.sin(T * 1.3 + x / 110.0) + 6 * math.sin(T * 0.7 + x / 47.0))
        ctx.line_to(W, H); ctx.close_path()
    edge(1262 - 18 * foam, 7); ctx.set_source_rgba(1, 1, 1, 0.92); ctx.fill()
    edge(1278 - 18 * foam, 6); ctx.set_source_rgba(*hexc("#E3C68C")); ctx.fill()
    g = cairo.LinearGradient(0, 1290, 0, H)
    g.add_color_stop_rgb(0, *hexc("#F3DCA3")[:3]); g.add_color_stop_rgb(1, *hexc("#F7E6BC")[:3])
    edge(1305, 5); ctx.set_source(g); ctx.fill()
    ellipse(ctx, 540, 1560, 620, 105); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    for (x, y, c, r) in SHELLS: shell(ctx, x, y, c, r)
    for (x, y, c) in STARS:
        star(ctx, x, y, 30, 0.3); fs(ctx, c, "#B0603A", 3)
    beach_umbrella(ctx, T)
    bucket(ctx, 760, 1640)

# ---------------- letters ----------------
def _arc(cx, cy, r, a0, a1, n=28):
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]

STROKES = {
    "A": [[(-0.40, 0.0), (0.0, -1.0)], [(0.0, -1.0), (0.40, 0.0)], [(-0.22, -0.36), (0.22, -0.36)]],
    "B": [[(-0.29, -1.0), (-0.29, 0.0)],
          [(-0.29, -1.0), (-0.01, -1.0)] + _arc(-0.01, -0.76, 0.24, -pi / 2, pi / 2) + [(-0.29, -0.52)],
          [(-0.29, -0.52), (0.03, -0.52)] + _arc(0.03, -0.26, 0.26, -pi / 2, pi / 2) + [(-0.29, 0.0)]],
    "C": [_arc(0.04, -0.5, 0.46, -0.2 * pi, -1.8 * pi, 48)],
}
BUMPS = [(0.02, -0.76), (0.06, -0.26)]   # centres of B's bumps

def _partial(pts, p):
    if p >= 1: return pts
    L = [0.0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    goal = L[-1] * max(0.0, p); out = [pts[0]]
    for i in range(1, len(pts)):
        if L[i] <= goal: out.append(pts[i]); continue
        f = (goal - L[i - 1]) / (L[i] - L[i - 1] + 1e-9)
        a, b = pts[i - 1], pts[i]; out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)); break
    return out

def stroke_point(ch, i, p, x, base, h):
    pts = _partial(STROKES[ch][i], p)
    px, py = pts[-1]; return x + px * h, base + py * h

def draw_letter(ctx, ch, x, base, h, prog=None, col=None, alpha=1.0, ghost=0.0, rot=0.0):
    """Big chunky letter drawn from its strokes; prog = progress (0..1) of each stroke."""
    if alpha <= 0 or h <= 0: return
    col = col or LCOL[ch]; strokes = STROKES[ch]
    prog = prog if prog is not None else [1.0] * len(strokes)
    lw = h * 0.19
    ctx.save(); ctx.translate(x, base - h / 2); ctx.rotate(rot); ctx.translate(0, h / 2)
    ctx.push_group()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    def path(pts):
        ctx.new_path(); ctx.move_to(pts[0][0] * h, pts[0][1] * h)
        for px, py in pts[1:]: ctx.line_to(px * h, py * h)
    if ghost > 0:
        for s in strokes:
            path(s); ctx.set_source_rgba(1, 1, 1, 0.75 * ghost); ctx.set_line_width(lw); ctx.stroke()
            path(s); ctx.set_source_rgba(*hexc(col, 0.35 * ghost)); ctx.set_line_width(5); ctx.set_dash([3, 16]); ctx.stroke(); ctx.set_dash([])
    for layer in range(3):
        for s, p in zip(strokes, prog):
            if p <= 0: continue
            pts = _partial(s, p)
            if len(pts) < 2: continue
            path(pts)
            if layer == 0: ctx.set_source_rgba(*hexc("#4A3B35", 0.45)); ctx.set_line_width(lw + 12)
            elif layer == 1: ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(lw)
            else: ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(lw * 0.22)
            ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1.0, alpha)); ctx.restore()

def tracer(ctx, x, y, T, a=1.0):
    if a <= 0: return
    glow(ctx, x, y, 46, a, T, "#FFF6B0")
    star(ctx, x, y, 30, T * 2); ctx.set_source_rgba(*hexc("#FFD45A", a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#B08A1A", 0.6 * a)); ctx.set_line_width(3); ctx.stroke()

def seq(t, t0, d):
    return max(0.0, min(1.0, (t - t0) / d)) if t >= t0 else 0.0

def letter_pos(t, t_shrink):
    """Big in the middle, then smaller and higher for the chant."""
    k = ramp(t, t_shrink, t_shrink + 0.7) if t_shrink is not None else 0.0
    return lerp(LBASE, CBASE, k), lerp(LH, CH, k)

def letter_card(c, ch, w=240, h=270, col=None, size=170):
    col = col or LCOL[ch]
    rrect(c, -w / 2, -h / 2, w, h, 34); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(8); c.stroke()
    draw_letter(c, ch, 0, 75, 160)

def q_card(c, T, w=240, h=270):
    rrect(c, -w / 2, -h / 2, w, h, 34); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
    c.set_source_rgba(*hexc(YT)); c.set_line_width(8); c.set_dash([18, 14]); c.stroke(); c.set_dash([])
    text(c, "?", 0, 62, 190, YT)

# ---------------- props ----------------
def airplane(c, T):
    c.save()
    # wings and tail behind
    c.new_path(); c.move_to(-20, 0); c.line_to(25, 0); c.line_to(-5, 70); c.line_to(-45, 70); c.close_path(); fs(c, "#E8504A", lw=4)
    c.new_path(); c.move_to(-95, -8); c.line_to(-70, -8); c.line_to(-95, -62); c.line_to(-118, -62); c.close_path(); fs(c, "#E8504A", lw=4)
    ellipse(c, 0, 0, 115, 36); fs(c, "#FFFFFF", lw=5)
    c.save(); ellipse(c, 0, 0, 115, 36); c.clip(); c.new_path(); c.rectangle(-120, 8, 240, 12); c.set_source_rgba(*hexc("#3D8BD9")); c.fill(); c.restore()
    for i in range(3):
        c.new_path(); c.arc(-40 + i * 32, -8, 10, 0, 2 * pi); fs(c, "#9FD8FF", "#3D8BD9", 3)
    c.new_path(); c.move_to(-20, 0); c.line_to(25, 0); c.line_to(-5, -55); c.line_to(-40, -55); c.close_path(); fs(c, "#F25A50", lw=4)
    c.new_path(); c.arc(112, 0, 12, 0, 2 * pi); fs(c, "#F2C230", lw=3)
    ellipse(c, 120, 0, 7, 44 * abs(math.cos(T * 20)) + 6); c.set_source_rgba(*hexc("#6B4A3A", 0.55)); c.fill()
    c.restore()

def beach_ball(c, r, rot):
    cols = ("#E8504A", "#FFFFFF", "#3D8BD9", "#FFFFFF", "#F2C230", "#FFFFFF")
    for j in range(6):
        a0 = rot + j * pi / 3
        c.new_path(); c.move_to(0, 0); c.arc(0, 0, r, a0, a0 + pi / 3); c.close_path(); c.set_source_rgba(*hexc(cols[j])); c.fill()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(*hexc("#4A3B35", 0.55)); c.set_line_width(5); c.stroke()
    c.new_path(); c.arc(0, 0, r * 0.18, 0, 2 * pi); fs(c, "#FFFFFF", lw=3)
    c.new_path(); c.arc(-r * 0.35, -r * 0.4, r * 0.16, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.45); c.fill()

def castle(c, k, T):
    SAND, LINE = "#E9C77E", "#B08A4A"
    def part(k0, f):
        kk = seq(k, k0, 0.22)
        if kk <= 0: return
        c.save(); s = 0.6 + 0.4 * ease_out(kk); c.translate(0, 0); c.scale(1, s)
        c.push_group(); f(); c.pop_group_to_source(); c.paint_with_alpha(min(1, kk * 2)); c.restore()
    def battl(x0, w, y):
        n = 3; cw = w / (2 * n - 1)
        for i in range(n):
            rrect(c, x0 + i * 2 * cw, y - 26, cw, 30, 5); fs(c, SAND, LINE, 4)
    def base():
        rrect(c, -170, -125, 340, 125, 12); fs(c, SAND, LINE, 4)
        battl(-170, 340, -122)
        c.new_path(); c.move_to(-34, 0); c.line_to(-34, -50); c.arc(0, -50, 34, pi, 2 * pi); c.line_to(34, 0); c.close_path(); fs(c, "#B8925A", LINE, 4)
    def towers():
        for x in (-125, 125):
            rrect(c, x - 45, -265, 90, 145, 10); fs(c, SAND, LINE, 4); battl(x - 45, 90, -262)
            c.new_path(); c.arc(x, -200, 14, pi, 2 * pi); c.line_to(x + 14, -180); c.line_to(x - 14, -180); c.close_path(); c.set_source_rgba(*hexc("#8A6A3A")); c.fill()
    def keep():
        rrect(c, -55, -335, 110, 215, 10); fs(c, SAND, LINE, 4); battl(-55, 110, -332)
        for (x, y, col) in ((-25, -230, "#F6B8C6"), (22, -180, "#FFE3B8"), (0, -280, "#9FD8FF")):
            c.new_path(); c.arc(x, y, 11, 0, 2 * pi); fs(c, col, LINE, 3)
    def flag():
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.move_to(0, -360); c.line_to(0, -450)
        c.set_source_rgba(*hexc("#6B4A3A")); c.set_line_width(6); c.stroke()
        wv = math.sin(T * 4) * 8
        c.new_path(); c.move_to(0, -450); c.curve_to(30, -455 + wv, 50, -435 - wv, 80, -440 + wv); c.line_to(0, -405); c.close_path()
        c.set_source_rgba(*hexc("#F28C9B")); c.fill()
    part(0.0, base); part(0.25, towers); part(0.5, keep); part(0.78, flag)

def hand_c(c, T):
    """A cartoon hand seen from the side, curved into a C: fingers on top, thumb below."""
    LINE = "#8A5A3A"
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    rrect(c, -165, -46, 95, 92, 30); fs(c, SKIN, LINE, 4)                       # wrist and palm
    for lw, col, a in ((70, LINE, 0.55), (60, SKIN, 1.0)):                     # fingers: the top of the C
        c.new_path(); c.arc(0, 0, 82, pi * 0.98, pi * 1.8); c.set_source_rgba(*hexc(col, a)); c.set_line_width(lw); c.stroke()
    for lw, col, a in ((52, LINE, 0.55), (42, SKIN, 1.0)):                     # thumb: the bottom of the C
        c.new_path(); c.arc_negative(0, 0, 82, pi * 1.02, pi * 0.3); c.set_source_rgba(*hexc(col, a)); c.set_line_width(lw); c.stroke()
    c.set_line_width(3.5); c.set_source_rgba(*hexc(LINE, 0.45))
    for r in (66, 82, 98):                                                     # three soft finger lines
        c.new_path(); c.arc(0, 0, r, pi * 1.12, pi * 1.74); c.stroke()
    for a, rr in ((1.8, 0), (0.3, 1)):                                         # little nails
        x = 82 * math.cos(pi * a); y = 82 * math.sin(pi * a)
        ellipse(c, x + (8 if rr == 0 else 6), y + (6 if rr == 0 else -4), 11, 8, pi * a + pi / 2); c.set_source_rgba(*hexc("#F6D0B8")); c.fill()

def chant_pill(ctx, t, items, y=CH_PILL):
    """items: (label, colour, t_on, t_off)"""
    for lab, col, a, b in items:
        pill(ctx, 540, y, lab, col, kfrom(t, a, 0.4) * (1 - ramp(t, b - 0.25, b)), 56)

def clap_pose(t, ms, d=0.5):
    """Arm angle for clapping above the head on the given beats."""
    return 2.55 + 0.45 * beat(t, ms, d)

def clap_beats(m, n=2, step=0.55):
    return [x + i * step for x in m for i in range(n)]

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t   # scene start, in episode time
    if s == 1:
        # hook: the big letters A, B, C pop out right away and a beach ball rolls in
        beach(ctx, T)
        title(ctx, TXT["title"], t, PURP)
        m1 = marks(sc, 1)
        for i, ch in enumerate("ABC"):
            k = kfrom(t, 0.12 + i * 0.3, 0.5)
            p = pulse(t, m1[i], m1[i] + 1.0)
            if k > 0:
                ctx.save(); ctx.translate(ROW[i], 960); sc_ = (0.55 + 0.45 * ease_out(k)) * p; ctx.scale(sc_, sc_)
                draw_letter(ctx, ch, 0, 0, 230, alpha=min(1, k * 1.6), rot=0.08 * math.sin(T * 1.6 + i))
                ctx.restore()
            burst(ctx, ROW[i], 845, bk(t, 0.12 + i * 0.3, 0.7), LCOL[ch], 150)
            burst(ctx, ROW[i], 845, bk(t, m1[i], 0.7), LCOL[ch], 160)
        sparkles(ctx, T, T0 + 0.6, 540, 850, 330, n=8)
        bp = ease_out(min(1, t / 1.6))
        bx_ = lerp(1200, 560, bp)
        by_ = 1445 - abs(math.sin(t * 5.2)) * 170 * (1 - bp)
        draw_at(ctx, bx_, by_, lambda c: beach_ball(c, 52, -t * 4.2 * (1 - bp) - 4.2 * min(t, 1.6) * 0.3), 1.0)
        bk_ = L[2]["start"]
        bxx = lerp(1250, BX, ease_out((t - bk_) / 1.0)) if t > bk_ else 1300
        mattw(ctx, T, t, mo, wave_on=1.0 - 0.6 * ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.7), look=0.3)
        bunny(ctx, bxx, GROUND, BS, T, hop=hop_at(t, bk_, 22, 1.4), wave=(1.2 + 0.3 * math.sin(T * 6)) if t > bk_ + 1.0 else None)
    elif s == 2:
        beach(ctx, T)
        title(ctx, TXT["words_t"], t, PURP)
        m1 = marks(sc, 1)
        for i, ch in enumerate("ABC"):
            k = kfrom(t, L[0]["start"] + 0.2 + i * 0.3, 0.45)
            pop(ctx, ROW[i] + 40 * (1 - i), 900, k, 1.0, lambda c, ch=ch: block(c, 0, 75, 170, LCOL[ch], ch), alpha=1.0)
        pill(ctx, 540, PILL_Y - 70, TXT["read"], PURP, kfrom(t, L[0]["start"] + 1.0, 0.4) * (1 - ramp(t, m1[1] - 0.3, m1[1])), 56)
        acts = [m1[1] + 0.1 + j * 0.7 for j in range(3)]
        cols = (ORNG, BLUE, GREEN)
        for j in range(3):
            pill(ctx, (340, 560, 780)[j], PILL_Y - 70, TXT["moves"][j], cols[j], kfrom(t, acts[j], 0.4), 50)
        clap = beat(t, [acts[0], acts[0] + 0.35], 0.35)
        armup = ramp(t, acts[0] - 0.2, acts[0]) * (1 - ramp(t, acts[0] + 0.7, acts[0] + 0.9))
        ang = 0.25 + (2.3 + 0.4 * clap) * armup
        mattw(ctx, T, t, mo, left=ang, right=ang, hop=hop_at(t, acts[1], 26, 0.9), wave_on=ramp(t, acts[2], acts[2] + 0.3), look=0.3)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, acts[1], 26, 0.9) + hop_at(t, L[0]["start"] + 0.4, 10, 1.0), wave=(1.2 + 0.4 * math.sin(T * 6)) if t > acts[2] else None)
    elif s in (3, 4):
        beach(ctx, T)
        ch = "A"
        if s == 3:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
            title2(ctx, t, TXT["letA"], LCOL[ch], TXT["yourturn"], YT, L[2]["start"])
            k = kfrom(t, m0[1], 0.5)
            retr = ramp(t, m1[0] - 0.2, m1[0] + 0.1)
            prog = [1 - retr + retr * seq(t, m1[0] + 0.1, 0.8), 1 - retr + retr * seq(t, m1[0] + 0.9, 0.8), 1 - retr + retr * seq(t, m1[1] + 0.1, 0.7)]
            ctx.save(); ctx.translate(LX, LBASE - LH / 2); sk = 0.55 + 0.45 * ease_out(k); ctx.scale(sk * pulse(t, m0[1], m0[1] + 1.0), sk); ctx.translate(-LX, -(LBASE - LH / 2))
            draw_letter(ctx, ch, LX, LBASE, LH, prog=prog, alpha=min(1, k * 1.6), ghost=retr * (1 - ramp(t, m1[1] + 0.8, m1[1] + 1.2)))
            ctx.restore()
            burst(ctx, LX, LBASE - LH / 2, bk(t, m0[1], 0.7), LCOL[ch], 220)
            for i, (a, d) in enumerate(((m1[0] + 0.1, 0.8), (m1[0] + 0.9, 0.8), (m1[1] + 0.1, 0.7))):
                if a <= t <= a + d: tracer(ctx, *stroke_point(ch, i, seq(t, a, d), LX, LBASE, LH), T)
            pill(ctx, 540, PILL_Y, TXT["two_lines"], LCOL[ch], kfrom(t, m1[0] + 0.3, 0.4) * (1 - ramp(t, m1[1] - 0.2, m1[1] + 0.1)), 54)
            pill(ctx, 540, PILL_Y, TXT["across"], LCOL[ch], kfrom(t, m1[1] + 0.3, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 54)
            pill(ctx, 540, PILL_Y, TXT["air"], YT, kfrom(t, m2[1], 0.4), 54)
            # in the pause, a little star draws an A in the air, slowly
            e2 = lend(sc, 2) + 0.1
            for i in range(3):
                a = e2 + i * 0.85
                if a <= t <= a + 0.8: tracer(ctx, *stroke_point(ch, i, seq(t, a, 0.8), LX, LBASE, LH), T, ramp(t, a, a + 0.15))
            up = ramp(t, m2[1] - 0.2, m2[1] + 0.2)
            mattw(ctx, T, t, mo, right=0.25 + 2.4 * up + 0.12 * math.sin(T * 3) * up, look=0.3)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 10, 1.0), wave=(2.4 + 0.25 * math.sin(T * 3)) if t > e2 else None)
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
            title2(ctx, t, TXT["letA"], LCOL[ch], TXT["chantA"], LCOL[ch], L[1]["start"])
            prog = [seq(t, m0[0] - 0.05, 0.75), seq(t, m0[1] - 0.05, 0.75), seq(t, m0[2] - 0.05, 0.7)]
            base, h = letter_pos(t, L[1]["start"])
            pp = pulse(t, m0[3], m0[3] + 1.2)
            ctx.save(); ctx.translate(LX, base - h / 2); ctx.scale(pp, pp); ctx.translate(-LX, -(base - h / 2))
            draw_letter(ctx, ch, LX, base, h, prog=prog, ghost=1 - ramp(t, m0[3], m0[3] + 0.5))
            ctx.restore()
            for i in range(3):
                a = m0[i] - 0.05; d = 0.75
                if a <= t <= a + d: tracer(ctx, *stroke_point(ch, i, seq(t, a, d), LX, base, h), T)
            for i, w in enumerate((TXT["up"], TXT["down"], TXT["across_w"])):
                pill(ctx, (405, 585, 775)[i], PILL_Y, w, LCOL[ch], kfrom(t, m0[i], 0.35) * (1 - ramp(t, m0[3] - 0.2, m0[3] + 0.1)), 48)
            pill(ctx, 540, PILL_Y, TXT["great"], GREEN, kfrom(t, m0[3], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 60)
            if t > m0[3]:
                sparkles(ctx, T, T0 + m0[3], LX, LBASE - LH / 2, 230, n=8)
                if t < L[2]["start"]: floating_hearts(ctx, T, T0 + m0[3], 540, 1250, n=5)
            # the chant: an airplane zooms by, then we clap up high
            pp = seq(t, m2[0] - 0.2, m2[2] - m2[0] + 0.6)
            if 0 < pp < 1:
                px = -170 + 1420 * pp; py = 760 + 50 * math.sin(pp * pi * 2)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(8); ctx.set_dash([2, 22])
                ctx.new_path(); ctx.move_to(max(-170, px - 520), 760 + 50 * math.sin(max(0, pp - 0.37) * pi * 2))
                for j in range(1, 13):
                    q = max(0.0, pp - 0.37 + 0.37 * j / 12); ctx.line_to(-170 + 1420 * q - 120, 760 + 50 * math.sin(q * pi * 2))
                ctx.set_source_rgba(1, 1, 1, 0.9); ctx.stroke(); ctx.set_dash([])
                draw_at(ctx, px, py, lambda c: airplane(c, T), 0.95, rot=0.25 * math.cos(pp * pi * 2) * -1)
            claps = clap_beats(m2[2:], 2, 0.55)
            chant_pill(ctx, t, [(TXT["clap"], ORNG, m1[1], L[2]["start"]), (TXT["airplane"], LCOL[ch], m2[0] + 0.2, m2[2] - 0.1), (TXT["clap"], ORNG, m2[2], sc["dur"] + 1)])
            armup = max(ramp(t, m1[1] - 0.1, m1[1] + 0.3) * (1 - ramp(t, L[2]["start"] - 0.3, L[2]["start"])), ramp(t, m2[2] - 0.4, m2[2] - 0.1))
            cl = clap_pose(t, claps + [m1[1] + 0.2, m1[1] + 0.75])
            ang = 0.25 + (cl - 0.25) * armup
            cheer = ramp(t, m0[3], m0[3] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
            mattw(ctx, T, t, mo, left=max(ang, 0.25 + 2.0 * cheer), right=max(ang, 0.25 + 2.0 * cheer), hop=hop_at(t, m0[3], 14, 1.2), look=0.2 + 0.4 * (0 < pp < 1) * math.cos(pp * pi))
            for c_ in claps + [m1[1] + 0.2, m1[1] + 0.75]:
                burst(ctx, MX, 1150, bk(t, c_ + 0.05, 0.5), ORNG, 70)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[3], 16, 1.2) + 8 * beat(t, claps, 0.45), wave=(2.3 + 0.3 * beat(t, claps, 0.45)) if t > m2[2] else None)
    elif s in (5, 6):
        beach(ctx, T)
        ch = "B"
        if s == 5:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
            title2(ctx, t, TXT["letB"], LCOL[ch], TXT["yourturn"], YT, L[2]["start"])
            k = kfrom(t, m0[1], 0.5)
            retr = ramp(t, m1[0] - 0.2, m1[0] + 0.1)
            prog = [1 - retr + retr * seq(t, m1[0] + 0.1, 0.9), 1 - retr + retr * seq(t, m1[1] + 0.1, 0.7), 1 - retr + retr * seq(t, m1[1] + 0.8, 0.7)]
            ctx.save(); ctx.translate(LX, LBASE - LH / 2); sk = 0.55 + 0.45 * ease_out(k); ctx.scale(sk * pulse(t, m0[1], m0[1] + 1.0), sk); ctx.translate(-LX, -(LBASE - LH / 2))
            draw_letter(ctx, ch, LX, LBASE, LH, prog=prog, alpha=min(1, k * 1.6), ghost=retr * (1 - ramp(t, L[2]["start"] - 0.3, L[2]["start"])))
            ctx.restore()
            burst(ctx, LX, LBASE - LH / 2, bk(t, m0[1], 0.7), LCOL[ch], 220)
            for i, (a, d) in enumerate(((m1[0] + 0.1, 0.9), (m1[1] + 0.1, 0.7), (m1[1] + 0.8, 0.7))):
                if a <= t <= a + d: tracer(ctx, *stroke_point(ch, i, seq(t, a, d), LX, LBASE, LH), T)
            pill(ctx, 540, PILL_Y, TXT["tall_line"], LCOL[ch], kfrom(t, m1[0] + 0.3, 0.4) * (1 - ramp(t, m1[1] - 0.2, m1[1] + 0.1)), 54)
            pill(ctx, 540, PILL_Y, TXT["bumps"], LCOL[ch], kfrom(t, m1[1] + 0.3, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 54)
            pill(ctx, 540, PILL_Y, TXT["find"], YT, kfrom(t, m2[0] + 0.3, 0.4), 54)
            e2 = lend(sc, 2)
            for j, (bx_, by_) in enumerate(BUMPS):
                gk = ramp(t, e2 + j * 0.6, e2 + j * 0.6 + 0.4)
                glow(ctx, LX + bx_ * LH + 30, LBASE + by_ * LH, 70, gk * (0.6 + 0.4 * math.sin(T * 4 + j)), T, "#FFE066")
            ear_cue(ctx, 820, 800, kfrom(t, e2 + 0.05, 0.5), T)
            point = ramp(t, m2[1] - 0.2, m2[1] + 0.2)
            mattw(ctx, T, t, mo, right=0.25 + 1.75 * point, look=0.3)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 10, 1.0))
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
            title2(ctx, t, TXT["letB"], LCOL[ch], TXT["chantB"], LCOL[ch], L[1]["start"])
            base, h = letter_pos(t, L[1]["start"])
            draw_letter(ctx, ch, LX, base, h)
            for j, (bx_, by_) in enumerate(BUMPS):
                gk = kfrom(t, m0[j] - 0.05, 0.3) * (1 - ramp(t, L[1]["start"] - 0.4, L[1]["start"]))
                glow(ctx, LX + bx_ * h + 30, base + by_ * h, 75, gk, T, "#FFE066")
                burst(ctx, LX + bx_ * h + 30, base + by_ * h, bk(t, m0[j], 0.6), LCOL[ch], 110)
                if gk > 0: text(ctx, str(j + 1), LX + bx_ * h + 150, base + by_ * h + 30, 80 * (0.7 + 0.3 * gk), LCOL[ch])
            pill(ctx, 540, PILL_Y, TXT["bump1"], LCOL[ch], kfrom(t, m0[0], 0.35) * (1 - ramp(t, m0[1] - 0.2, m0[1])), 54)
            pill(ctx, 540, PILL_Y, TXT["bump2"], LCOL[ch], kfrom(t, m0[1], 0.35) * (1 - ramp(t, m0[2] - 0.2, m0[2])), 54)
            pill(ctx, 540, PILL_Y, TXT["found"], GREEN, kfrom(t, m0[2], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 58)
            if m0[2] < t < L[2]["start"]:
                floating_hearts(ctx, T, T0 + m0[2], 540, 1250, n=5); sparkles(ctx, T, T0 + m0[2], LX, LBASE - LH / 2, 230, n=8)
            # the chant: a beach ball bounces, then we jump up high and touch the ground
            bk0 = m2[0] - 0.2
            if t > bk0:
                ph = (t - bk0) / 0.55
                amp = 1 - 0.5 * ramp(t, m2[2], m2[3])
                by_ = 1450 - abs(math.sin(ph * pi)) * 230 * amp
                k = kfrom(t, bk0, 0.4)
                sq = 1 - 0.12 * max(0, 1 - abs(math.sin(ph * pi)) * 6)
                ctx.save(); ctx.translate(560, 1500); ellipse(ctx, 0, 0, 70 * (1 - 0.4 * (1450 - by_) / 230), 12); ctx.set_source_rgba(0, 0, 0, 0.12 * k); ctx.fill(); ctx.restore()
                draw_at(ctx, 560, by_, lambda c: (c.scale(1 / sq, sq), beach_ball(c, 58, T * 1.5)), 1.0, k)
            chant_pill(ctx, t, [(TXT["jump"], BLUE, m1[1], L[2]["start"]), (TXT["ball"], LCOL[ch], m2[0] + 0.2, m2[2] - 0.1), (TXT["jump"], BLUE, m2[2], sc["dur"] + 1)])
            jh = hop_at(t, m2[2] + 0.1, 46, 1.0) + hop_at(t, m1[1] + 0.2, 24, 0.9)
            down = ramp(t, m2[3] + 0.2, m2[3] + 0.6) * (1 - ramp(t, m2[3] + 2.0, m2[3] + 2.4))
            cheer = ramp(t, m0[2], m0[2] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
            up = ramp(t, m2[2] - 0.1, m2[2] + 0.2) * (1 - ramp(t, m2[3] - 0.1, m2[3] + 0.2))
            arms = 0.25 + 2.0 * max(cheer, up) - 0.2 * down
            mattw(ctx, T, t, mo, left=arms, right=arms, hop=jh + hop_at(t, m0[2], 14, 1.2), look=0.3)
            if down > 0:
                for x_ in (MX - 70, MX + 70):
                    burst(ctx, x_, 1490, bk(t, m2[3] + 0.4, 0.6), "#C9A45A", 50)
            bunny(ctx, BX, GROUND, BS, T, hop=jh * 1.1 + hop_at(t, m0[2], 16, 1.2) + 8 * beat(t, [m2[0], m2[1]], 0.5))
    elif s in (7, 8):
        beach(ctx, T)
        ch = "C"
        if s == 7:
            m1 = marks(sc, 1); m2 = marks(sc, 2)
            title2(ctx, t, TXT["letC"], LCOL[ch], TXT["yourturn"], YT, L[2]["start"])
            t_in = L[0]["start"] + 0.95
            k = kfrom(t, t_in, 0.5)
            retr = ramp(t, m1[0] - 0.2, m1[0] + 0.1)
            prog = [1 - retr + retr * seq(t, m1[0] + 0.1, 1.3)]
            smile = ramp(t, m1[1] + 0.2, m1[1] + 0.9) * (1 - ramp(t, L[2]["start"] - 0.4, L[2]["start"] + 0.2))
            ctx.save(); ctx.translate(LX, LBASE - LH / 2); sk = 0.55 + 0.45 * ease_out(k); ctx.scale(sk * pulse(t, t_in, t_in + 1.0), sk); ctx.translate(-LX, -(LBASE - LH / 2))
            draw_letter(ctx, ch, LX, LBASE, LH, prog=prog, alpha=min(1, k * 1.6), ghost=retr * (1 - ramp(t, m1[1], m1[1] + 0.3)), rot=-pi / 2 * ease(smile))
            ctx.restore()
            if smile > 0.6:   # two happy eyes above the smile
                for ex in (-62, 62):
                    ctx.new_path(); ellipse(ctx, LX + ex, LBASE - LH / 2 - 215, 20, 26 * blink(T, 0.4)); ctx.set_source_rgba(*hexc("#3A3348", (smile - 0.6) / 0.4)); ctx.fill()
            burst(ctx, LX, LBASE - LH / 2, bk(t, t_in, 0.7), LCOL[ch], 220)
            if m1[0] + 0.1 <= t <= m1[0] + 1.4: tracer(ctx, *stroke_point(ch, 0, seq(t, m1[0] + 0.1, 1.3), LX, LBASE, LH), T)
            pill(ctx, 540, PILL_Y, TXT["curve"], LCOL[ch], kfrom(t, m1[0] + 0.3, 0.4) * (1 - ramp(t, m1[1] - 0.2, m1[1] + 0.1)), 54)
            pill(ctx, 540, PILL_Y, TXT["smile"], PINK, kfrom(t, m1[1] + 0.6, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 56)
            pill(ctx, 540, PILL_Y, TXT["hand"], YT, kfrom(t, m2[1] + 0.2, 0.4), 54)
            hk = kfrom(t, m2[1], 0.5)
            pop(ctx, 880, 850, hk, 0.95 * (1 + 0.04 * math.sin(T * 3)), lambda c: hand_c(c, T))
            ear_cue(ctx, 290, 900, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
            up = ramp(t, m2[1] - 0.2, m2[1] + 0.2)
            mattw(ctx, T, t, mo, right=0.25 + 2.2 * up, look=0.3)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, t_in, 10, 1.0) + hop_at(t, m1[1] + 0.8, 12, 1.0))
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
            title2(ctx, t, TXT["letC"], LCOL[ch], TXT["chantC"], LCOL[ch], L[1]["start"])
            base, h = letter_pos(t, L[1]["start"])
            draw_letter(ctx, ch, LX, base, h, rot=0.0)
            hk = 1 - ramp(t, L[1]["start"] - 0.3, L[1]["start"] + 0.1)
            pop(ctx, 880, 850, hk, 0.95 * pulse(t, m0[1], m0[1] + 1.4), lambda c: hand_c(c, T))
            pill(ctx, 540, PILL_Y, TXT["hand"], LCOL[ch], kfrom(t, m0[0] + 0.2, 0.4) * (1 - ramp(t, m0[2] - 0.2, m0[2])), 54)
            pill(ctx, 540, PILL_Y, TXT["wonderful"], GREEN, kfrom(t, m0[2], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 58)
            if m0[2] < t < L[2]["start"]:
                floating_hearts(ctx, T, T0 + m0[2], 540, 1250, n=5); sparkles(ctx, T, T0 + m0[2], LX, LBASE - LH / 2, 230, n=8)
            # the chant: a sand castle builds itself, then we wave hello
            ck = seq(t, m2[0] - 0.1, m2[2] - m2[0] + 0.2)
            draw_at(ctx, 545, 1470, lambda c: castle(c, ck, T), 0.72, 1.0 if ck > 0 else 0)
            if ck >= 1: sparkles(ctx, T, T0 + m2[2] + 0.1, 545, 1300, 180, n=6)
            chant_pill(ctx, t, [(TXT["wave"], GREEN, m1[1], L[2]["start"]), (TXT["castle"], LCOL[ch], m2[0] + 0.2, m2[2] - 0.1), (TXT["wave"], GREEN, m2[2], sc["dur"] + 1)])
            wv = max(ramp(t, m1[1], m1[1] + 0.3) * (1 - ramp(t, L[2]["start"] - 0.3, L[2]["start"])), ramp(t, m2[2] - 0.2, m2[2] + 0.2))
            cheer = ramp(t, m0[2], m0[2] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
            hand_up = ramp(t, m0[0], m0[0] + 0.3) * (1 - ramp(t, m0[2] - 0.2, m0[2]))
            mattw(ctx, T, t, mo, wave_on=wv, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer + 2.0 * hand_up, hop=hop_at(t, m0[2], 14, 1.2), look=0.3)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[2], 16, 1.2), wave=(1.2 + 0.4 * math.sin(T * 7)) if wv > 0.5 else None)
            if t > m2[2]: floating_hearts(ctx, T, T0 + m2[2], 540, 1000, n=5, life=3.2)
    elif s in (9, 10):
        beach(ctx, T)
        if s == 9:
            m0 = marks(sc, 0); m1 = marks(sc, 1)
            title2(ctx, t, TXT["game_t"], PURP, TXT["yourturn"], YT, L[2]["start"])
            pop(ctx, ROW[0], CARD_Y, kfrom(t, m1[1] - 0.05, 0.45), 1.0 * pulse(t, m1[1], m1[1] + 0.9), lambda c: letter_card(c, "A"))
            wig = 0.06 * math.sin(T * 4) * ramp(t, m0[1], m0[1] + 0.5)
            ctx.save(); ctx.translate(ROW[1], CARD_Y); ctx.rotate(wig)
            pop(ctx, 0, 0, kfrom(t, m0[1], 0.45), 1.0, lambda c: q_card(c, T)); ctx.restore()
            pop(ctx, ROW[2], CARD_Y, kfrom(t, m1[2] - 0.05, 0.45), 1.0 * pulse(t, m1[2], m1[2] + 0.9), lambda c: letter_card(c, "C"))
            pill(ctx, 540, PILL_Y, TXT["hiding"], PURP, kfrom(t, m0[1] + 0.2, 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 52)
            ear_cue(ctx, 540, PILL_Y + 10, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
            point = ramp(t, L[2]["start"], L[2]["start"] + 0.4)
            mattw(ctx, T, t, mo, right=0.25 + 1.7 * point, look=0.3)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 10, 1.0))
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1)
            title2(ctx, t, TXT["game_t"], PURP, TXT["together"], PURP, L[1]["start"])
            pulses = [m1[1], m1[2], m1[3]]
            for i, ch in enumerate("ABC"):
                p = pulse(t, pulses[i], pulses[i] + 0.9)
                gk = kfrom(t, pulses[i], 0.3) * (1 - ramp(t, pulses[i] + 0.9, pulses[i] + 1.3))
                if gk > 0: glow(ctx, ROW[i], CARD_Y, 180, gk, T)
                if i == 1:
                    fl = ramp(t, m0[1] - 0.25, m0[1] + 0.25)
                    sx = abs(math.cos(fl * pi))
                    ctx.save(); ctx.translate(ROW[i], CARD_Y); ctx.scale(max(sx, 0.02) * p, p)
                    if fl < 0.5: q_card(ctx, T)
                    else: letter_card(ctx, "B")
                    ctx.restore()
                else:
                    pop(ctx, ROW[i], CARD_Y, 1.0, p, lambda c, ch=ch: letter_card(c, ch))
                burst(ctx, ROW[i], CARD_Y, bk(t, pulses[i], 0.6), LCOL[ch], 170)
            burst(ctx, ROW[1], CARD_Y, bk(t, m0[1] + 0.2, 0.7), LCOL["B"], 200)
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], ROW[1], CARD_Y, 200, n=8)
            pill(ctx, 540, PILL_Y, TXT["gotit"], GREEN, kfrom(t, m0[2], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 58)
            pill(ctx, 540, PILL_Y, TXT["hooray"], PINK, kfrom(t, L[2]["start"], 0.4), 60)
            if t > L[2]["start"]:
                floating_hearts(ctx, T, T0 + L[2]["start"], 540, 1250, n=6, life=3.2); sparkles(ctx, T, T0 + L[2]["start"], 540, 900, 330, n=8)
            cheer = max(ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)), ramp(t, L[2]["start"], L[2]["start"] + 0.4))
            mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer, hop=hop_at(t, m0[1], 14, 1.2) + hop_at(t, L[2]["start"], 18, 1.6) + 5 * beat(t, pulses, 0.45), look=0.3)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 14, 1.2) + hop_at(t, L[2]["start"], 20, 1.6) + 6 * beat(t, pulses, 0.45), wave=2.2 if cheer > 0.5 else None)
    elif s == 11:
        beach(ctx, T)
        dim(ctx, 0.35)
        title(ctx, TXT["rem_t"], t, GREEN)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        words = (TXT["airplane"], TXT["ball"], TXT["castle"])
        for i, ch in enumerate("ABC"):
            k = kfrom(t, m1[2 * i] - 0.1, 0.45); ik = kfrom(t, m1[2 * i + 1] - 0.1, 0.45)
            on = m1[2 * i] - 0.1 < t < (m1[2 * i + 2] - 0.1 if i < 2 else lend(sc, 1) + 0.3)
            if on: glow(ctx, ROW[i], 890, 200, 0.7, T)
            def d(c, ch=ch, i=i, ik=ik):
                w, h = 250, 400
                rrect(c, -w / 2, -h / 2, w, h, 34); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
                c.set_source_rgba(*hexc(LCOL[ch])); c.set_line_width(8); c.stroke()
                draw_letter(c, ch, 0, -45, 135)
                if ik > 0:
                    c.save(); c.translate(0, 50); sc_ = 0.6 + 0.4 * ease_out(ik); c.scale(sc_, sc_)
                    c.push_group()
                    if i == 0: c.scale(0.68, 0.68); airplane(c, T)
                    elif i == 1: beach_ball(c, 46, T * 0.8)
                    else: c.translate(0, 55); c.scale(0.27, 0.27); castle(c, 1.0, T)
                    c.pop_group_to_source(); c.paint_with_alpha(min(1, ik * 1.6)); c.restore()
                    c.push_group(); fit_text(c, words[i], 0, 165, 46, w - 30, LCOL[ch]); c.pop_group_to_source(); c.paint_with_alpha(min(1, ik * 1.6))
            pop(ctx, ROW[i], 890, k, 0.95 * pulse(t, m1[2 * i], m1[2 * i] + 0.9), d)
        cols = (ORNG, BLUE, GREEN)
        for j in range(3):
            pill(ctx, (330, 545, 760)[j], 1225, TXT["acts"][j], cols[j], kfrom(t, m2[j], 0.35), 48)
        claps = [m2[0] + 0.1, m2[0] + 0.55]
        armup = ramp(t, m2[0] - 0.2, m2[0]) * (1 - ramp(t, m2[1] - 0.2, m2[1]))
        ang = 0.25 + (clap_pose(t, claps, 0.4) - 0.25) * armup
        hm = hop_at(t, m2[1] + 0.05, 30, 0.9)
        mattw(ctx, T, t, mo, x=125, s=0.5, ground=GROUND + 40, left=ang, right=ang, hop=hm, wave_on=ramp(t, m2[2], m2[2] + 0.3))
        bunny(ctx, 940, GROUND + 40, 0.4, T, hop=hm + 4 * beat(t, m1[::2], 0.5), wave=(1.2 + 0.4 * math.sin(T * 7)) if t > m2[2] else None)
    elif s == 12:
        m0 = marks(sc, 0)
        fo = max(beat(t, [m0[1] + 0.1], 1.0), beat(t, [m0[2] + 0.1], 1.0))
        beach(ctx, T, warm=ramp(t, 0, 6) * 0.45, foam=fo)
        title2(ctx, t, TXT["title"], PURP, TXT["bye_t"], ORNG, L[1]["start"])
        for i, ch in enumerate("ABC"):
            y = 900 + 18 * math.sin(T * 1.8 + i * 1.2)
            draw_letter(ctx, ch, ROW[i], y + 100, 190, rot=0.1 * math.sin(T * 1.4 + i))
        pill(ctx, 540, PILL_Y, TXT["swish"], TEAL, kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 56)
        on = ramp(t, 0.2, 0.7)
        mattw(ctx, T, t, mo, wave_on=on, look=0.3)
        bunny(ctx, BX, GROUND, BS, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        if t > L[1]["start"]:
            floating_hearts(ctx, T, T0 + L[1]["start"], 540, 1250, n=5, life=3.5)
    caption(ctx, sc, t)
