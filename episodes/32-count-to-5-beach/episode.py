"""Episode 32: Count to 5 at the Beach — a lesson with examples, one number at a time.
Second pass through lesson 2 (counting 1 to 5). Episode 2 was a little story in the
meadow; this one is a clear lesson at a sunny beach: each number gets its own big
number card, a hand showing that many fingers, and a beach example: one sandcastle,
two buckets, three seashells (your turn first), four sailboats, five starfish.
Then practice: Matt writes 1 to 5 in the sand and Bunny hops on each number, a
"how many beach balls?" game (your turn), five jumps while five kites fly up,
a recap with number cards, and a golden goodbye by the sea.
The hook: a big striped beach ball bounces in under the title with the numbers 1-5."""
from lib import *

TITLE = "Count to 5 at the Beach"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Your-turn answers open the next scene with "Let's see...",
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, let's count from one to five at the beach!"),
    (1, N, "Count along with Matt and Bunny!"),
    (2, N, "Look! One big sandcastle."),
    (2, N, "One!|Can you hold up one finger?"),
    (2, M, "One sandcastle! Hooray!"),
    (3, N, "Bunny brings buckets.|One,|two!"),
    (3, N, "Two buckets!|Hold up two fingers."),
    (3, M, "One for me, and one for Bunny!"),
    (4, N, "Look! Pretty seashells on the sand.|They come in soft colors."),
    (4, N, "How many seashells?|Your turn!"),
    (5, N, "Let's see...|One,|two,|three!"),
    (5, N, "Three seashells!|Hold up three fingers."),
    (5, M, "Great counting, friends!"),
    (6, N, "Little sailboats float on the water."),
    (6, N, "Let's count them.|One,|two,|three,|four!"),
    (6, M, "Four sailboats! Hello, boats!"),
    (7, N, "Starfish are resting on the sand."),
    (7, N, "One,|two,|three,|four,|five!"),
    (7, N, "Five fingers make one whole hand!"),
    (8, N, "Matt writes numbers in the sand."),
    (8, N, "Bunny hops on each one.|One,|two,|three,|four,|five!"),
    (8, M, "Great hopping, Bunny!"),
    (9, N, "Beach balls are bouncing!|Bounce,|bounce,|bounce!"),
    (9, N, "How many beach balls?|Your turn!"),
    (10, N, "Let's see...|One,|two,|three,|four!"),
    (10, M, "Four beach balls! You did it!"),
    (10, N, "Can you hold up four fingers?"),
    (11, N, "Now jump with Matt, five times!"),
    (11, N, "One,|two,|three,|four,|five!"),
    (11, M, "Five big jumps! Look at the kites!"),
    (12, N, "Let's remember!"),
    (12, N, "One sandcastle,|two buckets,|three seashells,|four sailboats,|five starfish!"),
    (12, M, "We can count to five!"),
    (13, N, "What a happy day at the beach!"),
    (13, N, "Bye-bye, friends!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Count to 5!", nums=["1", "2", "3", "4", "5"], q="?",
    hook="Let's count!", topic="Count 1 to 5!",
    t1="Number One", castle="One sandcastle", finger1="Hold up 1 finger!",
    t2="Number Two", buckets="Buckets!", two_b="Two buckets", finger2="Hold up 2 fingers!", forus="One for each!",
    t3="Number Three", shells="Pretty seashells", howmany_s="How many seashells?", yourturn="Your turn!",
    letssee="Let's see...", three_s="Three seashells", finger3="Hold up 3 fingers!", great="Great counting!",
    t4="Number Four", boats="Little sailboats", count_them="Let's count them!", four_b="Four sailboats!",
    t5="Number Five", stars="Resting starfish", five_s="Five starfish!", hand="5 fingers = 1 hand!",
    t_sand="Numbers in the Sand", write="Matt writes 1 to 5", hops="Bunny hops!", hopping="Great hopping!",
    t_game="How Many?", balls="Bouncing beach balls!", howmany_b="How many beach balls?",
    four_balls="Four beach balls!", didit="You did it!", finger4="Hold up 4 fingers!",
    t_jump="Jump Five Times!", jump="Jump with Matt!", five_j="Five big jumps!",
    rem_t="Let's Remember!", rem="1, 2, 3, 4, 5", canwe="We can count to five!",
    bye_t="Bye-Bye, Friends!", happy="A happy beach day!", bye="Bye-bye, friends!",
)

# ---------------- small helpers ----------------
def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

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
    tw = min(ctx.text_extents(w).x_advance, 760)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 760, col)

def pill(ctx, x, y, w, col, k, size=58):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def pills(ctx, t, items, y=660, size=62, x=540):
    """items: (label, color, t_in, t_out) shown one after another in the same spot."""
    for lab, col, a, b in items:
        pill(ctx, x, y, lab, col, kfrom(t, a, 0.4) * (1 - ramp(t, b - 0.25, b)), size)

def glow(ctx, x, y, r, k, T, col="#FFE066"):
    if k <= 0: return
    for rr, al in ((1.0, 0.22), (0.72, 0.32)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(T * 5)), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col, al * k)); ctx.fill()

def q_cue(ctx, x, y, k, T, s=1.0):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 78, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(PINK)); c.set_line_width(9); c.stroke()
        text(c, TXT["q"], 0, 38, 112, PINK)
    glow(ctx, x, y, 130 * s, 0.6 * k, T, "#FFE3EC")
    pop(ctx, x, y, k, s * (1 + 0.06 * math.sin(T * 2 * pi * 0.9)), d)

# ---------------- colors and layout ----------------
RED, ORNG, GOLD, BLUE, PURP, PINK, GREEN, TEAL = ("#E5533D", "#E0742A", "#E8A512", "#2F78C4", "#8A5CC8",
                                                   "#D9467A", "#3FA34D", "#1E9AA0")
NUMCOL = [RED, ORNG, GOLD, BLUE, PURP]
MX, MS = 170, 0.7
BX, BS = 870, 0.5
CHEER = 2.5
SEA_TOP, SAND_TOP = 1000, 1200

def mattw(ctx, T, mo, x=MX, s=MS, left=0.25, right=0.25, hop=0.0, look=0.0, wave_on=0.0, cheer=0.0, point=0.0):
    l = left + (CHEER - left) * cheer
    r = right + (CHEER - right) * cheer
    r = r + (1.7 - r) * point            # right arm reaching toward the props
    r = r + (wave_angle(T) - r) * wave_on
    matt(ctx, x, GROUND, s, T, left=l, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None, ground=GROUND):
    bunny(ctx, x, ground, s, T, wave=wave, hop=hop, flip=True)

def bwave(T):
    return 2.2 + 0.3 * math.sin(T * 5)

# ---------------- the beach ----------------
_rng = np.random.default_rng(32)
PEBBLES = [(int(x), int(y), float(r)) for x, y, r in zip(_rng.uniform(20, 1060, 22), _rng.uniform(1560, 1900, 22), _rng.uniform(5, 11, 22))]

def beach(ctx, T, gold=0.0):
    g = cairo.LinearGradient(0, 0, 0, SEA_TOP)
    g.add_color_stop_rgb(0, *[lerp(a, b, gold) for a, b in zip(hexc("#8FD3F5")[:3], hexc("#F4B79A")[:3])])
    g.add_color_stop_rgb(1, *[lerp(a, b, gold) for a, b in zip(hexc("#E8F7FF")[:3], hexc("#FFE6B8")[:3])])
    ctx.set_source(g); ctx.paint()
    sy = 190
    for r, a in ((160, 0.12), (118, 0.2)):
        ctx.new_path(); ctx.arc(890, sy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(890, sy, 82, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A" if gold < 0.5 else "#FFC24A")); ctx.fill()
    for x0, y, s, sp in ((120, 420, 0.75, 6), (700, 360, 0.6, 5), (420, 880, 0.55, 7)):
        x = (x0 + T * sp) % 1450 - 200
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # sea
    sg = cairo.LinearGradient(0, SEA_TOP, 0, SAND_TOP + 40)
    sg.add_color_stop_rgb(0, *hexc("#3FA9D9")[:3]); sg.add_color_stop_rgb(1, *hexc("#7FD3E8")[:3])
    ctx.new_path(); ctx.rectangle(0, SEA_TOP, W, SAND_TOP + 60 - SEA_TOP); ctx.set_source(sg); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for row, y in enumerate((1040, 1090, 1145)):
        ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(5)
        for i in range(7):
            x = (i * 170 + T * (14 + row * 6) + row * 60) % 1250 - 90
            ctx.new_path(); ctx.arc(x, y + 12, 22, pi * 1.15, pi * 1.85); ctx.stroke()
    # sand with a soft foam edge that comes and goes
    sw = 10 * math.sin(T * 1.1)
    ctx.new_path(); ctx.move_to(0, SAND_TOP + sw)
    for i in range(9):
        x0 = i * 135
        ctx.curve_to(x0 + 40, SAND_TOP - 18 + sw, x0 + 95, SAND_TOP + 18 + sw, x0 + 135, SAND_TOP + sw)
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    ctx.new_path(); ctx.move_to(0, SAND_TOP + 16 + sw)
    for i in range(9):
        x0 = i * 135
        ctx.curve_to(x0 + 40, SAND_TOP + 2 + sw, x0 + 95, SAND_TOP + 30 + sw, x0 + 135, SAND_TOP + 16 + sw)
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    sd = cairo.LinearGradient(0, SAND_TOP, 0, H)
    sd.add_color_stop_rgb(0, *hexc("#F6E2B3")[:3]); sd.add_color_stop_rgb(1, *hexc("#EFCF91")[:3])
    ctx.set_source(sd); ctx.fill()
    for x, y, r in PEBBLES:
        ellipse(ctx, x, y, r * 1.3, r); ctx.set_source_rgba(*hexc("#D9B77A", 0.7)); ctx.fill()

# ---------------- props ----------------
def card(c, n, col):
    rrect(c, -85, -100, 170, 200, 36); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(10); c.stroke()
    fit_text(c, TXT["nums"][n - 1] if n else TXT["q"], 0, 52, 150, 140, col)

def num_card(ctx, x, y, n, k, T, lit=0.0, s=1.0):
    if k <= 0: return
    col = NUMCOL[n - 1] if n else PINK
    if lit > 0: glow(ctx, x, y, 170, min(1, lit), T, "#FFF2B8")
    pop(ctx, x, y + 5 * math.sin(T * 2), k, s * (1.0 + 0.1 * min(1, lit)), lambda c: card(c, n, col))

def badge(c, s, col, r=46):
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(r * 0.14); c.stroke()
    fit_text(c, s, 0, r * 0.42, r * 1.2, r * 1.5, "#FFFFFF")

def num_badge(ctx, x, y, n, k, T, r=46):
    if k <= 0: return
    pop(ctx, x, y + 4 * math.sin(T * 2 + n), k, 1.0, lambda c: badge(c, TXT["nums"][n - 1], NUMCOL[n - 1], r))

def hand(c, n):
    """A friendly open hand showing n fingers (index finger first, thumb last)."""
    c.new_path(); c.arc(0, 0, 118, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
    c.set_source_rgba(*hexc(NUMCOL[n - 1])); c.set_line_width(9); c.stroke()
    fx = [-36, -12, 12, 36]; fl = [92, 100, 92, 78]
    for i in range(4):
        up = i < n
        h = fl[i] if up else 30
        rrect(c, fx[i] - 12, 10 - h - 12, 24, h + 30, 12); fs(c, SKIN, "#7A5640", 4)
    # thumb
    if n >= 5:
        ellipse(c, -62, -2, 14, 34, 0.75); fs(c, SKIN, "#7A5640", 4)
    rrect(c, -50, -8, 100, 92, 34); fs(c, SKIN, "#7A5640", 4)
    if n < 5:
        ellipse(c, -16, 28, 30, 13, -0.15); fs(c, SKIN, "#7A5640", 4)

def hand_at(ctx, x, y, n, k, T, s=0.95):
    pop(ctx, x, y + 5 * math.sin(T * 2 + 1), k, s, lambda c: hand(c, n))

def sandcastle(c, T):
    for x, w, h in ((-95, 70, 150), (95, 70, 150)):
        c.rectangle(x - w / 2, -h, w, h); fs(c, "#F2C96B", "#B98A3A", 5)
        for j in range(3):
            c.rectangle(x - w / 2 + j * w / 3 + 2, -h - 20, w / 3 - 8, 22); fs(c, "#F2C96B", "#B98A3A", 4)
    c.rectangle(-75, -110, 150, 110); fs(c, "#F6D27A", "#B98A3A", 5)
    c.rectangle(-45, -210, 90, 110); fs(c, "#F2C96B", "#B98A3A", 5)
    for j in range(3):
        c.rectangle(-45 + j * 30 + 2, -230, 22, 22); fs(c, "#F2C96B", "#B98A3A", 4)
    c.new_path(); c.arc(0, -20, 26, pi, 2 * pi); c.line_to(26, 0); c.line_to(-26, 0); c.close_path(); fs(c, "#A8743A", "#7A5230", 4)
    c.move_to(0, -232); c.line_to(0, -320); c.set_source_rgba(*hexc("#7A5230")); c.set_line_width(6); c.stroke()
    fl = 6 * math.sin(T * 4)
    c.new_path(); c.move_to(0, -320); c.curve_to(30, -318 + fl, 50, -305 - fl, 70, -300 + fl); c.line_to(0, -280); c.close_path()
    fs(c, RED, "#8A2E22", 4)

def bucket(c, col, T=0.0):
    c.new_path(); c.arc(0, -120, 62, pi, 2 * pi); c.set_source_rgba(*hexc("#5A4A44", 0.8)); c.set_line_width(7); c.stroke()
    c.new_path(); c.move_to(-70, -125); c.line_to(70, -125); c.line_to(52, 0); c.line_to(-52, 0); c.close_path(); fs(c, col)
    rrect(c, -76, -138, 152, 26, 12); fs(c, col)
    c.rectangle(-58, -80, 116, 14); c.set_source_rgba(1, 1, 1, 0.55); c.fill()

def shell(c, col):
    c.new_path(); c.move_to(0, 0)
    for i in range(7):
        a0 = pi * (1.1 + i * 0.8 / 7); a1 = pi * (1.1 + (i + 1) * 0.8 / 7)
        c.line_to(78 * math.cos(a0), 78 * math.sin(a0))
        c.arc(0, 0, 82, a0, a1)
    c.close_path(); fs(c, col, "#A2645A", 5)
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(4)
    for i in range(1, 7):
        a = pi * (1.1 + i * 0.8 / 7)
        c.move_to(0, -2); c.line_to(70 * math.cos(a), 70 * math.sin(a)); c.stroke()
    rrect(c, -22, -8, 44, 20, 8); fs(c, col, "#A2645A", 4)

def sailboat(c, col, T=0.0):
    c.new_path(); c.move_to(-90, -20); c.line_to(90, -20); c.line_to(62, 30); c.line_to(-62, 30); c.close_path(); fs(c, col)
    c.move_to(0, -20); c.line_to(0, -200); c.set_source_rgba(*hexc("#6B4A3A")); c.set_line_width(7); c.stroke()
    c.new_path(); c.move_to(8, -195); c.line_to(8, -35); c.line_to(85, -35); c.close_path(); fs(c, "#FFFFFF")
    c.new_path(); c.move_to(-8, -170); c.line_to(-8, -35); c.line_to(-62, -35); c.close_path(); fs(c, "#FFF3C9")

def starfish(c, col):
    c.new_path()
    for i in range(10):
        a = -pi / 2 + i * pi / 5; rr = 70 if i % 2 == 0 else 34
        c.line_to(rr * math.cos(a), rr * math.sin(a))
    c.close_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND); fs(c, col, "#A0522D", 9)
    for i in range(5):
        a = -pi / 2 + i * 2 * pi / 5
        for d in (22, 42):
            c.new_path(); c.arc(d * math.cos(a), d * math.sin(a), 5, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.6); c.fill()

def beachball(c, r=80, rot=0.0, cols=("#E5533D", "#FFFFFF", "#2F78C4", "#FFFFFF", "#F2C230", "#FFFFFF")):
    c.save(); c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.clip()
    for i in range(6):
        c.new_path(); c.move_to(0, 0); c.arc(0, 0, r + 2, rot + i * pi / 3, rot + (i + 1) * pi / 3); c.close_path()
        c.set_source_rgba(*hexc(cols[i])); c.fill()
    c.restore()
    c.new_path(); c.arc(0, 0, r * 0.18, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(*hexc("#4A3B35", 0.55)); c.set_line_width(5); c.stroke()
    ellipse(c, -r * 0.4, -r * 0.45, r * 0.2, r * 0.12, -0.6); c.set_source_rgba(1, 1, 1, 0.55); c.fill()

BALLCOLS = [("#E5533D", "#FFFFFF", "#F2C230", "#FFFFFF", "#2F78C4", "#FFFFFF"),
            ("#3FA34D", "#FFFFFF", "#E0742A", "#FFFFFF", "#8A5CC8", "#FFFFFF"),
            ("#D9467A", "#FFFFFF", "#1E9AA0", "#FFFFFF", "#F2C230", "#FFFFFF"),
            ("#2F78C4", "#FFFFFF", "#E5533D", "#FFFFFF", "#3FA34D", "#FFFFFF")]

def kite(c, col, T, i):
    c.new_path(); c.move_to(0, -70); c.line_to(48, 0); c.line_to(0, 80); c.line_to(-48, 0); c.close_path(); fs(c, col)
    c.move_to(0, -70); c.line_to(0, 80); c.move_to(-48, 0); c.line_to(48, 0)
    c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(4); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, 80)
    for j in range(1, 6):
        c.line_to(12 * math.sin(T * 3 + j + i), 80 + j * 26)
    c.set_source_rgba(*hexc("#6B5A55")); c.set_line_width(4); c.stroke()
    for j in (2, 4):
        c.new_path(); c.arc(12 * math.sin(T * 3 + j + i), 80 + j * 26, 9, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill()

# example props for each number (used in the lesson scenes and the recap)
SHELLCOL = ["#FFC4CF", "#FFE1B0", "#E8D4FF"]
BUCKCOL = [RED, BLUE]
BOATCOL = [RED, ORNG, GREEN, BLUE]
STARCOL = ["#FF9A6B", "#FFB84D", "#FF8FA3", "#F7A35C", "#FFC266"]
KITECOL = [RED, ORNG, GOLD, BLUE, PURP]

def mini_icon(c, n, T):
    if n == 1: c.save(); c.translate(0, 70); c.scale(0.42, 0.42); sandcastle(c, T); c.restore()
    if n == 2:
        for j, x in enumerate((-32, 32)):
            c.save(); c.translate(x, 62); c.scale(0.36, 0.36); bucket(c, BUCKCOL[j]); c.restore()
    if n == 3:
        for j, x in enumerate((-46, 0, 46)):
            c.save(); c.translate(x, 34); c.scale(0.28, 0.28); shell(c, SHELLCOL[j]); c.restore()
    if n == 4:
        for j, (x, y) in enumerate(((-30, 0), (30, 0), (-30, 56), (30, 56))):
            c.save(); c.translate(x, y + 8); c.scale(0.18, 0.18); sailboat(c, BOATCOL[j]); c.restore()
    if n == 5:
        for j, (x, y) in enumerate(((-44, 0), (0, -6), (44, 0), (-22, 44), (22, 44))):
            c.save(); c.translate(x, y + 10); c.scale(0.24, 0.24); starfish(c, STARCOL[j]); c.restore()

def recap_card(c, n, T):
    col = NUMCOL[n - 1]
    rrect(c, -78, -150, 156, 290, 34); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(9); c.stroke()
    fit_text(c, TXT["nums"][n - 1], 0, -38, 120, 120, col)
    c.save(); c.translate(0, 20); mini_icon(c, n, T); c.restore()

# layout for the lesson scenes: number card left, hand right, props below
CARD = (330, 840)
HAND = (760, 840)

def lesson_top(ctx, t, T, n, t_card, t_hand, lit_ts=()):
    num_card(ctx, *CARD, n, kfrom(t, t_card, 0.5), T, lit=beat(t, list(lit_ts), 0.9))
    if t_hand is not None:
        hand_at(ctx, *HAND, n, kfrom(t, t_hand, 0.5), T)

SAND_X = [350, 465, 580, 695, 810]

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big striped beach ball bounces in, numbers 1-5 pop up around it
        s1 = L[1]["start"]
        beach(ctx, T)
        glow(ctx, 540, 1000, 250, 0.5 + 0.2 * math.sin(T * 3), T, "#FFF2B8")
        p = min(1.0, t / 1.1)
        by = 1010 - 160 * (1 - p) ** 2 * (1 if p < 1 else 0)
        by -= abs(math.sin(max(0, t - 1.1) * 2.6)) * 40 * math.exp(-max(0, t - 1.1) * 0.6)
        draw_at(ctx, 540, by, lambda c: beachball(c, 150, T * 0.8), 0.8 + 0.2 * ease_out(min(1, t / 0.5)), 1.0)
        for j in range(5):
            num_badge(ctx, 300 + j * 120, 800 - 30 * math.sin(pi * j / 4), j + 1, kfrom(t, s1 + 0.4 + 0.3 * j, 0.4), T, 48)
        sparkles(ctx, T, T0 + 0.6, 540, 1000, 220, n=8, life=2.0)
        title(ctx, TXT["title"], t, BLUE)
        pills(ctx, t, [(TXT["hook"], ORNG, 0.15, s1 - 0.05), (TXT["topic"], BLUE, s1, dur + 1)], y=660)
        mattw(ctx, T, mo, wave_on=1.0 - ramp(t, s1 + 0.6, s1 + 1.1), look=0.4)
        bunny_t(ctx, T, hop=hop_at(t, 1.1, 14, 1.2), wave=bwave(T) if t < 2.8 else None)
    elif s == 2:
        # number one: a sandcastle rises from the sand
        m1 = marks(sc, 1); s2 = L[2]["start"]
        beach(ctx, T)
        title(ctx, TXT["t1"], t, RED)
        lesson_top(ctx, t, T, 1, 0.4, m1[1], [m1[0], s2])
        g = ease_out(seq(t, 0.5, 1.0))
        if g > 0:
            ctx.save(); ctx.translate(560, 1290); ctx.scale(1.0, g); draw_at(ctx, 0, 0, lambda c: sandcastle(c, T), 1.15); ctx.restore()
        if t > 1.4: sparkles(ctx, T, T0 + 1.4, 560, 1100, 180, n=6, life=2.0)
        pills(ctx, t, [(TXT["castle"], RED, 0.6, m1[1] - 0.05), (TXT["finger1"], ORNG, m1[1], s2 - 0.05),
                       (TXT["castle"], RED, s2, dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.5, point=ramp(t, 0.6, 1.0) * (1 - ramp(t, m1[1], m1[1] + 0.3)),
              cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, m1[0], 12, 1.0) + hop_at(t, s2, 12, 1.2))
    elif s == 3:
        # number two: Bunny brings two buckets
        m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]
        beach(ctx, T)
        title(ctx, TXT["t2"], t, ORNG)
        lesson_top(ctx, t, T, 2, m0[2] + 0.1, m1[1], [m0[2], m1[0]])
        BXS = [450, 650]
        for j in range(2):
            tj = m0[j + 1] - 0.55
            p = seq(t, tj, 0.55)
            if p <= 0: continue
            e = ease(p)
            x = lerp(860, BXS[j], e); y = lerp(1280, 1300, e) - 200 * math.sin(pi * e)
            draw_at(ctx, x, y, lambda c, j=j: bucket(c, BUCKCOL[j]), 1.2)
            if p >= 1: num_badge(ctx, BXS[j], 1080, j + 1, kfrom(t, m0[j + 1], 0.4), T)
        pills(ctx, t, [(TXT["buckets"], ORNG, 0.3, m0[1] - 0.05), ("1, 2", ORNG, m0[1], m1[0] - 0.05),
                       (TXT["two_b"], ORNG, m1[0], m1[1] - 0.05), (TXT["finger2"], BLUE, m1[1], s2 - 0.05),
                       (TXT["forus"], GREEN, s2, dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s2, s2 + 0.3) * (1 - ramp(t, s2 + 1.6, s2 + 2.0)))
        bunny_t(ctx, T, hop=beat(t, m0[1:], 0.45) * 14, wave=bwave(T) if s2 < t < s2 + 2.0 else None)
    elif s in (4, 5):
        # number three: seashells on the sand, your turn first
        beach(ctx, T)
        title(ctx, TXT["t3"], t if s == 4 else 5.0, GOLD)
        SX = [440, 590, 740]
        cnt = marks(sc, 0)[1:] if s == 5 else []
        for j in range(3):
            k = kfrom(t, 0.5 + 0.35 * j, 0.5) if s == 4 else 1.0
            lit = beat(t, [cnt[j]], 0.9) if s == 5 else 0.0
            if s == 5 and t >= cnt[j] - 0.1: lit = max(lit, 0.35)
            if lit > 0: glow(ctx, SX[j], 1290, 110, min(1, lit), T, "#FFF2B8")
            pop(ctx, SX[j], 1320 + 4 * math.sin(T * 2 + j), k, 0.95 * (1 + 0.12 * beat(t, cnt[j:j + 1], 0.6)),
                lambda c, j=j: shell(c, SHELLCOL[j]))
            if s == 5: num_badge(ctx, SX[j], 1150, j + 1, kfrom(t, cnt[j], 0.4), T)
        if s == 4:
            m1 = marks(sc, 1); e1 = L[1]["end"]
            num_card(ctx, *CARD, 0, kfrom(t, m1[0], 0.5), T)
            q_cue(ctx, HAND[0], HAND[1], kfrom(t, e1 + 0.1, 0.5), T, 0.9)
            pills(ctx, t, [(TXT["shells"], GOLD, 0.4, m1[0] - 0.05), (TXT["howmany_s"], PINK, m1[0], m1[1] - 0.05),
                           (TXT["yourturn"], PINK, m1[1], dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, point=ramp(t, 0.6, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, e1 + 0.2, 8, 1.2))
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]
            num_card(ctx, *CARD, 0, 1.0 - ramp(t, m0[3] - 0.3, m0[3] - 0.05), T)
            num_card(ctx, *CARD, 3, kfrom(t, m0[3], 0.5), T, lit=beat(t, [m0[3], m1[0]], 0.9))
            hand_at(ctx, *HAND, 3, kfrom(t, m1[1], 0.5), T)
            q_cue(ctx, HAND[0], HAND[1], 1.0 - ramp(t, 0.0, 0.5), T, 0.9)
            pills(ctx, t, [(TXT["letssee"], PINK, 0.0, m0[1] - 0.05), ("1, 2, 3", GOLD, m0[1], m1[0] - 0.05),
                           (TXT["three_s"], GOLD, m1[0], m1[1] - 0.05), (TXT["finger3"], BLUE, m1[1], s2 - 0.05),
                           (TXT["great"], GREEN, s2, dur + 1)], y=660)
            if t > m0[3]: sparkles(ctx, T, T0 + m0[3], 560, 1260, 220, n=8, life=2.0)
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.2))
            bunny_t(ctx, T, hop=beat(t, m0[1:], 0.45) * 12 + hop_at(t, s2, 12, 1.2))
    elif s == 6:
        # number four: sailboats float in on the water
        m1 = marks(sc, 1); s2 = L[2]["start"]
        beach(ctx, T)
        title(ctx, TXT["t4"], t, BLUE)
        BXS = [360, 520, 680, 840]
        for j in range(4):
            p = seq(t, 0.4 + 0.45 * j, 1.6)
            if p <= 0: continue
            x = lerp(1250, BXS[j], ease_out(p)); y = 1125 + 6 * math.sin(T * 2.2 + j)
            draw_at(ctx, x, y, lambda c, j=j: sailboat(c, BOATCOL[j]), 0.8, 1.0, 0.04 * math.sin(T * 2 + j))
            if t >= m1[j + 1] - 0.1: glow(ctx, BXS[j], 1060, 80, 0.6 * beat(t, [m1[j + 1]], 1.0), T, "#FFF2B8")
            num_badge(ctx, BXS[j], 920, j + 1, kfrom(t, m1[j + 1], 0.4), T, 40)
        num_card(ctx, CARD[0], 785, 4, kfrom(t, m1[4] + 0.2, 0.5), T, lit=beat(t, [s2], 0.9), s=0.62)
        hand_at(ctx, HAND[0], 785, 4, kfrom(t, s2, 0.5), T, s=0.6)
        pills(ctx, t, [(TXT["boats"], BLUE, 0.4, m1[0] - 0.05), (TXT["count_them"], TEAL, m1[0], m1[1] - 0.05),
                       ("1, 2, 3, 4", BLUE, m1[1], s2 - 0.05), (TXT["four_b"], BLUE, s2, dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.6, wave_on=ramp(t, s2 + 0.5, s2 + 0.9))
        bunny_t(ctx, T, hop=beat(t, m1[1:], 0.45) * 12, wave=bwave(T) if t > s2 + 0.5 else None)
    elif s == 7:
        # number five: five starfish, and five fingers make a whole hand
        m1 = marks(sc, 1); s2 = L[2]["start"]
        beach(ctx, T)
        title(ctx, TXT["t5"], t, PURP)
        SP = [(370, 1300), (470, 1395), (570, 1300), (670, 1395), (765, 1300)]
        for j, (x, y) in enumerate(SP):
            k = kfrom(t, 0.4 + 0.25 * j, 0.5)
            lit = beat(t, [m1[j]], 0.9)
            if t >= m1[j] - 0.1: lit = max(lit, 0.3)
            if lit > 0: glow(ctx, x, y, 85, min(1, lit), T, "#FFF2B8")
            pop(ctx, x, y, k, 0.8 * (1 + 0.15 * beat(t, [m1[j]], 0.6)), lambda c, j=j: starfish(c, STARCOL[j]),)
            num_badge(ctx, x, y - 110, j + 1, kfrom(t, m1[j], 0.4), T, 38)
        num_card(ctx, *CARD, 5, kfrom(t, m1[4] + 0.1, 0.5), T, lit=beat(t, [s2], 0.9))
        hand_at(ctx, *HAND, 5, kfrom(t, s2, 0.5), T)
        if t > s2: glow(ctx, HAND[0], HAND[1], 150, 0.5 * beat(t, [s2 + 0.4], 1.5), T)
        pills(ctx, t, [(TXT["stars"], PURP, 0.4, m1[0] - 0.05), ("1, 2, 3, 4, 5", PURP, m1[0], s2 - 0.05),
                       (TXT["hand"], ORNG, s2, dur + 1)], y=660)
        if t > m1[4]: sparkles(ctx, T, T0 + m1[4], 580, 1320, 240, n=8, life=2.0)
        mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, m1[4], 12, 1.2))
    elif s == 8:
        # practice: Matt writes 1 to 5 in the sand, Bunny hops on each number
        e0 = L[0]["end"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        beach(ctx, T)
        title(ctx, TXT["t_sand"], t, TEAL)
        ys = 1520
        for j, x in enumerate(SAND_X):
            a = seq(t, 0.5 + j * (e0 - 0.3) / 5, 0.5)
            if a <= 0: continue
            lit = beat(t, [m1[j + 1]], 0.9)
            if t >= m1[j + 1] - 0.1: lit = max(lit, 0.3)
            ellipse(ctx, x, ys - 40, 52, 62); ctx.set_source_rgba(*hexc("#E6C98C", 0.8 * a)); ctx.fill()
            if lit > 0: glow(ctx, x, ys - 40, 75, min(1, lit), T, "#FFF2B8")
            ctx.push_group(); text(ctx, TXT["nums"][j], x, ys, 110, "#B07F3A"); ctx.pop_group_to_source(); ctx.paint_with_alpha(a * 0.9)
        # Bunny's path: start beside Matt's sand numbers, then one hop per count
        pts = [(930, GROUND, BS)] + [(x, 1405, 0.42) for x in SAND_X]
        pos = 0; p = 1.0
        for j in range(5):
            if t >= m1[j + 1] - 0.45: pos = j + 1; p = seq(t, m1[j + 1] - 0.45, 0.45)
        a0 = pts[pos - 1] if pos > 0 else pts[0]; a1 = pts[pos]
        e = ease(p) if pos > 0 else 1.0
        bx = lerp(a0[0], a1[0], e); bg = lerp(a0[1], a1[1], e); bs = lerp(a0[2], a1[2], e)
        bh = (220 if pos == 1 else 90) * math.sin(pi * e) if pos > 0 and p < 1 else 0
        bunny_t(ctx, T, x=bx, s=bs, ground=bg, hop=bh + hop_at(t, s2, 12, 1.2), wave=bwave(T) if t > s2 + 0.3 else None)
        pills(ctx, t, [(TXT["write"], TEAL, 0.4, m1[0] - 0.05), (TXT["hops"], GREEN, m1[0], s2 - 0.05),
                       (TXT["hopping"], GREEN, s2, dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.6, point=ramp(t, 0.4, 0.8) * (1 - ramp(t, e0, e0 + 0.4)),
              cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.2))
    elif s in (9, 10):
        # game: how many beach balls?
        beach(ctx, T)
        title(ctx, TXT["t_game"], t if s == 9 else 5.0, PINK)
        BXS = [405, 525, 645, 765]
        cnt = marks(sc, 0)[1:] if s == 10 else []
        for j in range(4):
            if s == 9:
                p = seq(t, 0.4 + 0.5 * j, 1.0)
                if p <= 0: continue
                y = 1280 - 600 * (1 - ease_out(p)) - abs(math.sin(T * 2.4 + j)) * 50
                k = 1.0
            else:
                y = 1280 - abs(math.sin(T * 2.4 + j)) * 50
            lit = beat(t, cnt[j:j + 1], 0.9) if s == 10 else 0.0
            if s == 10 and t >= cnt[j] - 0.1: lit = max(lit, 0.3)
            if lit > 0: glow(ctx, BXS[j], y, 95, min(1, lit), T, "#FFF2B8")
            ellipse(ctx, BXS[j], 1350, 50, 12); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.fill()
            draw_at(ctx, BXS[j], y, lambda c, j=j: beachball(c, 56, T * 0.9 + j, BALLCOLS[j]), 1.0 + 0.12 * beat(t, cnt[j:j + 1], 0.6))
            if s == 10: num_badge(ctx, BXS[j], 1110, j + 1, kfrom(t, cnt[j], 0.4), T, 42)
        if s == 9:
            m1 = marks(sc, 1); e1 = L[1]["end"]
            num_card(ctx, *CARD, 0, kfrom(t, m1[0], 0.5), T)
            q_cue(ctx, HAND[0], HAND[1], kfrom(t, e1 + 0.1, 0.5), T, 0.9)
            pills(ctx, t, [(TXT["balls"], PINK, 0.4, m1[0] - 0.05), (TXT["howmany_b"], PINK, m1[0], m1[1] - 0.05),
                           (TXT["yourturn"], PINK, m1[1], dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, point=ramp(t, m1[0], m1[0] + 0.4))
            bunny_t(ctx, T, hop=hop_at(t, 0.6, 10, 2.0))
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; s3 = L[2]["start"]
            num_card(ctx, *CARD, 0, 1.0 - ramp(t, m0[4] - 0.3, m0[4] - 0.05), T)
            num_card(ctx, *CARD, 4, kfrom(t, m0[4], 0.5), T, lit=beat(t, [m0[4], s1], 0.9))
            hand_at(ctx, *HAND, 4, kfrom(t, s3, 0.5), T)
            q_cue(ctx, HAND[0], HAND[1], 1.0 - ramp(t, 0.0, 0.5), T, 0.9)
            pills(ctx, t, [(TXT["letssee"], PINK, 0.0, m0[1] - 0.05), ("1, 2, 3, 4", BLUE, m0[1], s1 - 0.05),
                           (TXT["four_balls"], BLUE, s1, s1 + 1.6), (TXT["didit"], GREEN, s1 + 1.6, s3 - 0.05),
                           (TXT["finger4"], ORNG, s3, dur + 1)], y=660)
            if t > m0[4]: sparkles(ctx, T, T0 + m0[4], 590, 1250, 240, n=8, life=2.0)
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s1, s1 + 0.3), hop=hop_at(t, s1, 10, 1.4))
            bunny_t(ctx, T, hop=beat(t, m0[1:], 0.45) * 12 + hop_at(t, s1, 12, 1.4))
    elif s == 11:
        # jump five times: a kite flies up with every jump
        m1 = marks(sc, 1); s2 = L[2]["start"]
        beach(ctx, T)
        title(ctx, TXT["t_jump"], t, GREEN)
        KX = [330, 450, 570, 690, 810]
        KY = [900, 840, 880, 830, 890]
        for j in range(5):
            p = seq(t, m1[j] - 0.1, 1.2)
            if p <= 0: continue
            e = ease_out(p)
            x = KX[j] + 10 * math.sin(T * 1.5 + j); y = lerp(1300, KY[j], e) + 10 * math.sin(T * 1.8 + j)
            draw_at(ctx, x, y, lambda c, j=j: kite(c, KITECOL[j], T, j), 0.75, 1.0, 0.15 * math.sin(T * 1.3 + j))
            num_badge(ctx, x, y - 95, j + 1, kfrom(t, m1[j], 0.4), T, 36)
        jumps = sum(hop_at(t, m - 0.15, 40, 0.5) for m in m1)
        pills(ctx, t, [(TXT["jump"], GREEN, 0.4, m1[0] - 0.05), ("1, 2, 3, 4, 5", GREEN, m1[0], s2 - 0.05),
                       (TXT["five_j"], GREEN, s2, dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.4, cheer=ramp(t, m1[0] - 0.4, m1[0]), hop=jumps)
        bunny_t(ctx, T, hop=sum(hop_at(t, m - 0.05, 34, 0.5) for m in m1))
    elif s == 12:
        # recap: number cards with their beach examples
        m1 = marks(sc, 1); s2 = L[2]["start"]
        beach(ctx, T)
        title(ctx, TXT["rem_t"], t, GREEN)
        CX = [225, 385, 545, 705, 865]
        for j in range(5):
            k = kfrom(t, m1[j] - 0.15, 0.45)
            lit = beat(t, [m1[j]], 0.9) + 0.5 * beat(t, [s2 + 0.2 + 0.15 * j], 0.5)
            y = 855 + (45 if j % 2 else 0)
            if lit > 0: glow(ctx, CX[j], y, 130, min(1, lit), T, "#FFF2B8")
            pop(ctx, CX[j], y + 5 * math.sin(T * 2 + j), k, 0.85 * (1 + 0.08 * min(1, lit)), lambda c, n=j + 1: recap_card(c, n, T))
        pills(ctx, t, [(TXT["rem_t"], GREEN, 0.3, m1[0] - 0.05), (TXT["rem"], PURP, m1[0], s2 - 0.05),
                       (TXT["canwe"], GREEN, s2, dur + 1)], y=660)
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 930, 320, n=10, life=2.2)
        mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.4))
        bunny_t(ctx, T, hop=beat(t, m1, 0.45) * 10 + hop_at(t, s2, 12, 1.4))
    else:
        # goodbye: a golden beach, the sandcastle and the boats, waving friends
        s1 = L[1]["start"]; s2 = L[2]["start"]
        beach(ctx, T, gold=ramp(t, 0.0, 3.0) * 0.8)
        title(ctx, TXT["bye_t"], t, PINK)
        for j, x in enumerate((420, 700)):
            draw_at(ctx, x + 8 * math.sin(T * 0.6 + j), 1110 + 5 * math.sin(T * 2 + j), lambda c, j=j: sailboat(c, BOATCOL[j + 1]), 0.6, 1.0, 0.04 * math.sin(T * 2 + j))
        draw_at(ctx, 560, 1300, lambda c: sandcastle(c, T), 0.8)
        for j, x in enumerate((380, 740)):
            pop(ctx, x, 1400, 1.0, 0.7, lambda c, j=j: starfish(c, STARCOL[j]))
        pills(ctx, t, [(TXT["happy"], ORNG, 0.3, s1 - 0.05), (TXT["bye"], PINK, s1, dur + 1)], y=660)
        floating_hearts(ctx, T, T0 + s1, 560, 1000, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 560, 1000, n=6, life=3.0)
        mattw(ctx, T, mo, wave_on=ramp(t, s1 - 0.3, s1), look=0.4)
        bunny_t(ctx, T, wave=bwave(T) if t > s1 - 0.3 else None)
