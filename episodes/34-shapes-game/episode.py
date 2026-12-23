"""Episode 34: The Shape Game at the Playground — a game episode.
Second pass through lesson 4 (shapes: circle, square, triangle). Episode 4 was an outdoor
lesson with examples, a shape sorter and a shape house; this one is a game at a playground
with three rounds: "I spy" (find the circle among a ball, a box and a flag), "Peekaboo"
(a shape hides behind a bush and shows its corners one by one: guess the square), and
"What's missing?" (Bunny hides one of three shapes on the bench: the triangle).
Then Bunny hops on big chalk shapes, the children draw shapes in the air with Matt,
a recap with shape cards, and goodbye.
The hook: a big red circle bounces into view under the title with "What shape is this?",
then a blue square and a yellow triangle pop in."""
from lib import *

TITLE = "The Shape Game with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Your-turn answers open the next scene with "Let's see...",
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, let's play a shape game!|Circle,|square,|and triangle!"),
    (1, N, "Let's play at the playground!"),
    (2, N, "Matt and Bunny are at the playground."),
    (2, N, "Here are our three shapes."),
    (2, N, "A circle is round.|A square has four sides.|A triangle has three sides."),
    (2, M, "Let's play I spy with shapes!"),
    (3, N, "I spy something round.|It has no corners at all."),
    (3, N, "Here is a ball,|a box,|and a flag."),
    (3, N, "Which one is a circle?|Your turn!"),
    (4, N, "Let's see...|The ball!|The ball is a circle!"),
    (4, M, "Round and round! Great job, friends!"),
    (5, N, "Now a shape is hiding behind the bush!"),
    (5, N, "Peekaboo! I see one corner,|two,|three,|four corners!"),
    (5, N, "It has four sides.|What shape is it?|Your turn!"),
    (6, N, "Let's see...|Peekaboo!|It's a square!"),
    (6, M, "A big blue square! Hooray!"),
    (7, N, "Bunny puts three shapes on the bench.|Circle,|square,|triangle."),
    (7, N, "Close your eyes!|Bunny hides one shape."),
    (7, N, "Open your eyes!|Which shape is missing?|Your turn!"),
    (8, N, "Let's see...|The triangle!|Bunny has the triangle!"),
    (8, M, "Three sides and three corners! You found it!"),
    (9, N, "Look! Big chalk shapes on the ground!"),
    (9, N, "Bunny, hop on the circle!|Hop!"),
    (9, N, "Now hop on the triangle!|Hop!"),
    (9, N, "And now the square!|Hop!"),
    (9, M, "Great hopping, Bunny!"),
    (10, N, "Now it's your turn to play!"),
    (10, N, "Draw a circle in the air.|Round,|and round!"),
    (10, N, "Now draw a triangle.|One,|two,|three!"),
    (10, M, "Super drawing, friends!"),
    (11, N, "Let's remember!"),
    (11, N, "Circle,|square,|and triangle!"),
    (11, N, "What shapes can you find today?"),
    (11, M, "I know my shapes!"),
    (12, N, "What a fun shape game at the playground!"),
    (12, N, "Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="The Shape Game!", q="?",
    hook="What shape is this?", topic="Circle, square, triangle!",
    t_park="At the Playground", park="The playground!", three="Our three shapes",
    words=["Circle", "Square", "Triangle"], c_round="A circle is round", s_four="Four sides",
    t_three="Three sides", ispy="Let's play I spy!",
    t_spy="I Spy", spy="I spy... round!", nocorner="No corners!", items=["Ball", "Box", "Flag"],
    which_c="Which is a circle?", yourturn="Your turn!",
    letssee="Let's see...", ball="The ball!", ball_c="A circle!", great="Great job!",
    t_peek="Peekaboo!", hiding="A shape is hiding!", corners="Four corners!", nums=["1", "2", "3", "4"],
    four_sides="Four sides!", what="What shape is it?", peekaboo="Peekaboo!", square="A square!", hooray="Hooray!",
    t_miss="What's Missing?", bench="Three shapes", close="Close your eyes!", shh="Shh...",
    open="Open your eyes!", missing="Which is missing?", tri="The triangle!", bunny_has="Bunny has it!",
    found="You found it!",
    t_hop="Chalk Hop", chalk="Chalk shapes!", hop="Hop!", hop_c="Hop on the circle!", hop_t="Hop on the triangle!",
    hop_s="Now the square!", great_hop="Great hopping!",
    t_air="Draw in the Air", yourplay="Your turn to play!", draw_c="Draw a circle", round="Round and round!",
    draw_t="Draw a triangle", super="Super drawing!",
    rem_t="Let's Remember!", find="What shapes can you find?", know="I know my shapes!",
    bye_t="Bye-Bye, Friends!", fun="A fun shape game!", bye="Bye-bye, friends!",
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
RED, BLUE, YEL, GOLD = "#E5533D", "#2F78C4", "#F2C230", "#D99A00"
PINK, GREEN, TEAL, PURP, ORNG = "#D9467A", "#3FA34D", "#1E9AA0", "#8A5CC8", "#E0742A"
SCOL = [RED, BLUE, YEL]
WCOL = [RED, BLUE, GOLD]          # text color for each shape word
MX, MS = 170, 0.7
BX, BS = 870, 0.5
CHEER = 2.5
PAVE = 1300                       # top edge of the play path

def mattw(ctx, T, mo, x=MX, s=MS, left=0.25, right=0.25, hop=0.0, look=0.0, wave_on=0.0, cheer=0.0, point=0.0):
    l = left + (CHEER - left) * cheer
    r = right + (CHEER - right) * cheer
    r = r + (1.7 - r) * point
    r = r + (wave_angle(T) - r) * wave_on
    matt(ctx, x, GROUND, s, T, left=l, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None, ground=GROUND):
    bunny(ctx, x, ground, s, T, wave=wave, hop=hop, flip=True)

def bwave(T):
    return 2.2 + 0.3 * math.sin(T * 5)

# ---------------- the shapes ----------------
def circ(c, r, col, lw=6):
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); fs(c, col, "#4A3B35", lw)
    ellipse(c, -r * 0.38, -r * 0.42, r * 0.2, r * 0.12, -0.6); c.set_source_rgba(1, 1, 1, 0.45); c.fill()

def squ(c, a, col, lw=6):
    rrect(c, -a / 2, -a / 2, a, a, a * 0.08); fs(c, col, "#4A3B35", lw)
    rrect(c, -a / 2 + a * 0.1, -a / 2 + a * 0.1, a * 0.14, a * 0.45, a * 0.06); c.set_source_rgba(1, 1, 1, 0.3); c.fill()

def tri_path(c, a):
    h = a * math.sqrt(3) / 2
    c.new_path(); c.move_to(0, -2 * h / 3); c.line_to(a / 2, h / 3); c.line_to(-a / 2, h / 3); c.close_path()

def tri(c, a, col, lw=6):
    c.set_line_join(cairo.LINE_JOIN_ROUND); tri_path(c, a); fs(c, col, "#4A3B35", lw)
    c.new_path(); c.move_to(-a * 0.12, -a * 0.18); c.line_to(-a * 0.26, a * 0.08)
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(a * 0.06); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def shape(c, j, size, col=None):
    col = col or SCOL[j]
    if j == 0: circ(c, size / 2, col)
    elif j == 1: squ(c, size, col)
    else: tri(c, size * 1.18, col)

def shape_at(ctx, x, y, j, size, k=1.0, s=1.0, alpha=1.0):
    pop(ctx, x, y, k, s, lambda c: shape(c, j, size), alpha)

# ---------------- the playground ----------------
TREES = [(40, 1150, 95), (230, 1120, 110), (440, 1160, 85), (650, 1130, 100), (860, 1150, 95), (1060, 1120, 100)]
FLW = [(int(x), int(y)) for x, y in zip(np.random.default_rng(11).uniform(30, 1050, 22), np.random.default_rng(12).uniform(1580, 1880, 22))]

def playground(ctx, T, swing=True, slide=True):
    g = cairo.LinearGradient(0, 0, 0, 1250)
    g.add_color_stop_rgb(0, *hexc("#B8E2FF")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF3DC")[:3])
    ctx.set_source(g); ctx.paint()
    # sun (no face)
    for r, a in ((140, 0.12), (105, 0.2)):
        ctx.new_path(); ctx.arc(985, 175, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(985, 175, 72, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    # drifting clouds
    for x0, y, s, sp in ((120, 560, 0.9, 8), (640, 500, 0.75, 6), (380, 820, 0.65, 7), (900, 760, 0.8, 5)):
        x = (x0 + T * sp) % 1500 - 200
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # trees behind the fence
    for i, (x, y, r) in enumerate(TREES):
        rrect(ctx, x - 16, y, 32, 110, 10); fs(ctx, "#A0714A", "#6E4A2E", 4)
        for dx, dy, rr in ((0, -30, r), (-r * 0.55, 10, r * 0.7), (r * 0.55, 10, r * 0.7)):
            ctx.new_path(); ctx.arc(x + dx + 2 * math.sin(T * 0.8 + i), y + dy, rr, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(("#86C77A", "#79BE72")[i % 2])); ctx.fill()
    # grass
    ctx.new_path(); ctx.move_to(0, 1235); ctx.curve_to(300, 1215, 760, 1225, 1080, 1240)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#8ED081")); ctx.fill()
    # little picket fence
    for x in range(-10, W + 40, 52):
        ctx.new_path(); ctx.move_to(x, 1250); ctx.line_to(x, 1185); ctx.line_to(x + 17, 1165); ctx.line_to(x + 34, 1185)
        ctx.line_to(x + 34, 1250); ctx.close_path(); fs(ctx, "#FFFDF7", "#C9BBA8", 3)
    rrect(ctx, -10, 1196, W + 20, 14, 5); fs(ctx, "#FFFDF7", "#C9BBA8", 3)
    if slide:
        # slide tower on the left
        for x in (40, 200):
            rrect(ctx, x - 12, 900, 24, 400, 10); fs(ctx, "#F2A65A", "#A86A2E", 4)
        rrect(ctx, 20, 1010, 200, 26, 10); fs(ctx, "#9ED3E6", "#5E9AAE", 4)
        ctx.new_path(); ctx.move_to(10, 905); ctx.line_to(120, 820); ctx.line_to(230, 905); ctx.close_path()
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); fs(ctx, "#7CC6A8", "#4E8F74", 5)
        ctx.new_path(); ctx.move_to(205, 1020); ctx.curve_to(260, 1060, 270, 1220, 360, 1270)
        ctx.line_to(372, 1238); ctx.curve_to(300, 1200, 290, 1050, 222, 1000); ctx.close_path(); fs(ctx, "#B79AE0", "#7A5FA8", 4)
    if swing:
        # swing set on the right
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for x0, x1 in ((800, 840), (1050, 1010)):
            ctx.move_to(x0, 1290); ctx.line_to(x1, 900); ctx.set_source_rgba(*hexc("#5E9AAE")); ctx.set_line_width(22); ctx.stroke()
            ctx.move_to(x0, 1290); ctx.line_to(x1, 900); ctx.set_source_rgba(*hexc("#9ED3E6")); ctx.set_line_width(14); ctx.stroke()
        rrect(ctx, 820, 888, 210, 22, 10); fs(ctx, "#9ED3E6", "#5E9AAE", 4)
        a = 0.16 * math.sin(T * 1.6)
        ctx.save(); ctx.translate(925, 900); ctx.rotate(a)
        ctx.set_source_rgba(*hexc("#8A8A8A")); ctx.set_line_width(4)
        ctx.move_to(-40, 0); ctx.line_to(-40, 210); ctx.move_to(40, 0); ctx.line_to(40, 210); ctx.stroke()
        rrect(ctx, -55, 205, 110, 20, 8); fs(ctx, "#F28C8C", "#A8504F", 4)
        ctx.restore()
    # play path
    ctx.new_path(); ctx.move_to(-20, PAVE + 10); ctx.curve_to(300, PAVE - 10, 760, PAVE - 10, 1100, PAVE + 10)
    ctx.line_to(1100, 1470); ctx.curve_to(760, 1490, 300, 1490, -20, 1470); ctx.close_path(); fs(ctx, "#F1E6D2", "#CDBB9C", 5)
    # flowers in the front grass
    for i, (x, y) in enumerate(FLW):
        c = ("#FFFFFF", "#FFD3E0", "#FFF3A0")[i % 3]
        sw = math.sin(T * 1.2 + i) * 2
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + sw + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.new_path(); ctx.arc(x + sw, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()

# ---------------- props ----------------
PB = 1335                          # bottom of the props on the path
PROPX = [400, 600, 772]            # ball, box, flag
PS = 1.15
def ball_prop(c):
    c.new_path(); ball(c, 0, -95, 95, 0.4)

def box_prop(c):
    rrect(c, -95, -190, 190, 190, 14); fs(c, BLUE, "#4A3B35", 6)
    c.set_source_rgba(1, 1, 1, 0.28); c.set_line_width(8)
    for y in (-130, -70):
        c.move_to(-80, y); c.line_to(80, y)
    c.stroke()
    rrect(c, -78, -176, 22, 80, 8); c.set_source_rgba(1, 1, 1, 0.25); c.fill()

def flag_prop(c, T):
    rrect(c, -8, -345, 16, 345, 8); fs(c, "#C7CDD3", "#7D858C", 4)
    c.new_path(); c.arc(0, -352, 14, 0, 2 * pi); fs(c, "#F2C96B", "#B98A3A", 3)
    w = 6 * math.sin(T * 3)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); c.move_to(8, -335); c.curve_to(60, -330 + w, 110, -300 + w, 165, -262 + w * 0.5)
    c.curve_to(110, -225 - w, 60, -195 - w, 8, -190); c.close_path(); fs(c, YEL, "#4A3B35", 6)

PROP_C = [(PROPX[0], PB - 95 * PS, 0), (PROPX[1], PB - 95 * PS, 1), (PROPX[2] + 60 * PS, PB - 262 * PS, 2)]   # centers for highlights

def props(ctx, t, T, k=(1, 1, 1), lit=(0, 0, 0), hops=(0, 0, 0), alpha=1.0):
    fns = [ball_prop, box_prop, lambda c: flag_prop(c, T)]
    for j in range(3):
        if lit[j] > 0:
            x, y, _ = PROP_C[j]; glow(ctx, x, y, 150, min(1, lit[j]), T, "#FFF2B8")
        pop(ctx, PROPX[j], PB - hops[j], k[j], PS, fns[j], alpha)

def dashed_shape(ctx, x, y, j, size, k, col):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.set_dash([18, 14])
    if j == 0: ctx.new_path(); ctx.arc(0, 0, size / 2, 0, 2 * pi)
    elif j == 1: rrect(ctx, -size / 2, -size / 2, size, size, size * 0.08)
    else: tri_path(ctx, size * 1.18)
    ctx.set_source_rgba(*hexc(col, k)); ctx.set_line_width(9); ctx.stroke(); ctx.restore()

def label_tag(ctx, x, y, s, col, k, size=44):
    if k <= 0: return
    def d(c):
        c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        w = c.text_extents(s).x_advance + 40
        rrect(c, -w / 2, -size * 0.85, w, size * 1.3, size * 0.6); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(col)); c.set_line_width(5); c.stroke()
        text(c, s, 0, size * 0.2, size, col)
    pop(ctx, x, y, k, 1.0, d)

# ---------------- the bush (peekaboo) ----------------
SQ = (540, 1080, 420)
BLOBS = [(0, 0, 170), (-140, 40, 120), (140, 40, 120), (-90, -110, 120), (90, -110, 120), (0, -150, 115),
         (-170, -40, 95), (170, -40, 95), (0, 110, 120), (-120, 120, 95), (120, 120, 95)]
def bush(c, T):
    for dx, dy, r in BLOBS:
        c.new_path(); c.arc(dx, dy, r, 0, 2 * pi); c.set_source_rgba(*hexc("#3F8A44", 0.7)); c.set_line_width(10); c.stroke()
    for dx, dy, r in BLOBS:
        c.new_path(); c.arc(dx, dy, r, 0, 2 * pi); c.set_source_rgba(*hexc("#6DBE6A")); c.fill()
    for i, (dx, dy) in enumerate(((-120, -80), (60, -150), (130, 60), (-60, 90), (20, -30))):
        c.new_path(); c.arc(dx, dy, 34, pi * 1.1, pi * 1.9); c.set_source_rgba(*hexc("#93D68E")); c.set_line_width(9); c.stroke()
    for i, (dx, dy) in enumerate(((-150, 10), (100, -60), (-30, 140), (150, 110))):
        c.new_path(); c.arc(dx, dy, 11, 0, 2 * pi); c.set_source_rgba(*hexc(("#FFD3E0", "#FFFFFF")[i % 2])); c.fill()

def bush_at(ctx, T, k=1.0, wig=0.0, alpha=1.0, s=0.84):
    x, y, _ = SQ
    ctx.save(); ctx.translate(x, y); ctx.rotate(wig)
    ctx.translate(-x, -y)
    pop(ctx, x, y, k, s, lambda c: bush(c, T), alpha); ctx.restore()

CORNERS = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
def hidden_square(ctx, T, ks, pulse=(0, 0, 0, 0)):
    x, y, a = SQ
    for j, (sx, sy) in enumerate(CORNERS):
        k = ks[j]
        if k <= 0: continue
        dy = (1 - ease_out(k)) * 40
        ctx.save(); ctx.new_path(); ctx.rectangle(x + (0 if sx > 0 else -a), y + (0 if sy > 0 else -a), a, a); ctx.clip()
        ctx.translate(x, y + dy * (1 if sy > 0 else -1) * -1)
        ctx.push_group(); squ(ctx, a, BLUE); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.5)); ctx.restore()

def corner_glow(ctx, T, j, k):
    if k <= 0: return
    x, y, a = SQ; sx, sy = CORNERS[j]
    glow(ctx, x + sx * (a / 2 - 20), y + sy * (a / 2 - 20), 70, k, T, "#FFF2B8")

def corner_num(ctx, j, k):
    if k <= 0: return
    x, y, a = SQ; sx, sy = CORNERS[j]
    def d(c):
        c.new_path(); c.arc(0, 0, 40, 0, 2 * pi); fs(c, "#FFFFFF", "#2F78C4", 6)
        text(c, TXT["nums"][j], 0, 18, 52, BLUE)
    pop(ctx, x + sx * (a / 2 - 42), y + sy * (a / 2 - 42), k, 1.0, d)

# ---------------- the bench (what's missing?) ----------------
SEAT = 1205
BSH = [(382, SEAT - 97, 190), (572, SEAT - 90, 175), (762, SEAT - 58, 165)]
def bench(ctx):
    for x in (270, 810):
        rrect(ctx, x - 14, SEAT + 20, 28, 105, 8); fs(ctx, "#8A6440", "#5E4128", 4)
    for y in (1015, 1065):
        rrect(ctx, 235, y, 610, 26, 10); fs(ctx, "#E8A26A", "#9C6438", 4)
    for x in (265, 815):
        rrect(ctx, x - 12, 1000, 24, 210, 8); fs(ctx, "#C98A4B", "#7A5230", 4)
    rrect(ctx, 220, SEAT, 640, 30, 12); fs(ctx, "#E8A26A", "#9C6438", 5)

def bench_shapes(ctx, t, T, k=(1, 1, 1), lit=(0, 0, 0), hops=(0, 0, 0), alpha=(1, 1, 1)):
    for j in range(3):
        x, y, sz = BSH[j]
        if lit[j] > 0: glow(ctx, x, y, 135, min(1, lit[j]), T, "#FFF2B8")
        shape_at(ctx, x, y - hops[j], j, sz, k[j], 1.0, alpha[j])

def veil(ctx, k, T):
    """A soft cloud puff over the bench while the children close their eyes."""
    if k <= 0: return
    ctx.push_group()
    for i, (dx, dy, r) in enumerate(((-210, 20, 120), (-90, -40, 140), (50, -20, 150), (190, 10, 130), (-150, 90, 110), (10, 90, 130), (170, 90, 110))):
        ctx.new_path(); ctx.arc(540 + dx + 6 * math.sin(T * 1.5 + i), 1130 + dy, r, 0, 2 * pi)
        ctx.set_source_rgba(*hexc("#F4F0FF")); ctx.fill()
    for i in range(3):
        star(ctx, 380 + i * 160, 1080 + 30 * (i % 2), 18, T * 0.5 + i); ctx.set_source_rgba(*hexc("#C9B8F0")); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k * 0.97)

# ---------------- chalk shapes (hop game) ----------------
CH = [(330, 1390, 0, 235), (562, 1392, 1, 200), (800, 1392, 2, 215)]
def chalk(ctx, j, x, y, size, T, lit=0.0, k=1.0):
    if k <= 0: return
    col = SCOL[j]
    if lit > 0:
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.5); glow(ctx, 0, 0, size * 0.75, min(1, lit), T, "#FFF2B8"); ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.5)
    ctx.push_group()
    for w, a, c in ((26, 0.35, col), (14, 0.95, col)):
        if j == 0: ctx.new_path(); ctx.arc(0, 0, size / 2, 0, 2 * pi)
        elif j == 1: rrect(ctx, -size / 2, -size / 2, size, size, 12)
        else: ctx.set_line_join(cairo.LINE_JOIN_ROUND); tri_path(ctx, size * 1.18)
        ctx.set_source_rgba(*hexc(c, a)); ctx.set_line_width(w); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.5)); ctx.restore()

def hop_path(t, hops, start=(BX, GROUND, BS)):
    """hops: list of (t_jump, (x, ground, s)). Returns x, ground, s, height."""
    cur = start
    for tj, dst in hops:
        d = 0.7
        if t < tj: return cur + (0.0,)
        if t < tj + d:
            p = (t - tj) / d; e = ease(p)
            return (lerp(cur[0], dst[0], e), lerp(cur[1], dst[1], e), lerp(cur[2], dst[2], e), math.sin(pi * p) * 170)
        cur = dst
    return cur + (0.0,)

# ---------------- air drawing ----------------
AIR = (540, 990)
def trail_circle(ctx, p, T, alpha=1.0, r=185):
    if p <= 0 or alpha <= 0: return
    x, y = AIR
    a0 = -pi / 2
    ctx.push_group()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, a in ((44, 0.25), (22, 1.0)):
        ctx.new_path(); ctx.arc(x, y, r, a0, a0 + 2 * pi * min(1, p))
        ctx.set_source_rgba(*hexc(RED, a)); ctx.set_line_width(w); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    if p < 1:
        a = a0 + 2 * pi * p
        star(ctx, x + r * math.cos(a), y + r * math.sin(a), 34, T * 3); fs(ctx, "#FFE066", "#D99A00", 4)

TRI_V = [(540, 990 - 230), (540 + 230, 990 + 170), (540 - 230, 990 + 170)]
def trail_tri(ctx, ps, T, alpha=1.0, nums=(0, 0, 0)):
    if alpha <= 0: return
    ctx.push_group(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    tips = []
    for j in range(3):
        p = min(1, ps[j])
        if p <= 0: continue
        (x0, y0), (x1, y1) = TRI_V[j], TRI_V[(j + 1) % 3]
        xe, ye = lerp(x0, x1, p), lerp(y0, y1, p)
        for w, a in ((44, 0.25), (22, 1.0)):
            ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(xe, ye)
            ctx.set_source_rgba(*hexc(GOLD, a)); ctx.set_line_width(w); ctx.stroke()
        if 0 < ps[j] < 1: tips.append((xe, ye))
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    for j in range(3):
        if nums[j] <= 0: continue
        (x0, y0), (x1, y1) = TRI_V[j], TRI_V[(j + 1) % 3]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        ox, oy = mx - 540, my - 1050
        n = math.hypot(ox, oy); mx += ox / n * 70; my += oy / n * 70
        def d(c, j=j):
            c.new_path(); c.arc(0, 0, 42, 0, 2 * pi); fs(c, "#FFFFFF", GOLD, 6)
            text(c, TXT["nums"][j], 0, 19, 56, GOLD)
        pop(ctx, mx, my, nums[j] * alpha, 1.0, d)
    for xe, ye in tips:
        star(ctx, xe, ye, 34, T * 3); fs(ctx, "#FFE066", "#D99A00", 4)

def shape_card(c, j, T):
    rrect(c, -110, -165, 220, 330, 36); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(SCOL[j] if j != 2 else GOLD)); c.set_line_width(10); c.stroke()
    c.save(); c.translate(0, -45 + (12 if j == 2 else 0)); shape(c, j, 120); c.restore()
    fit_text(c, TXT["words"][j], 0, 115, 54, 190, WCOL[j])

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big red circle bounces in; the square and the triangle pop in on Matt's words
        m1 = marks(sc, 1); s1 = L[1]["start"]
        playground(ctx, T)
        k0 = kfrom(t, 0.0, 0.45)
        b = abs(math.sin(t * pi / 0.55)) * 110 * (1 - ramp(t, 0.5, 1.9))
        glow(ctx, 540, 980, 230, 0.5 + 0.2 * math.sin(T * 3), T, "#FFE3DC")
        shape_at(ctx, 540, 990 - b, 0, 300, k0, 1.0 + 0.08 * beat(t, [m1[1]], 0.8))
        for j, (x, y) in ((1, (250, 850)), (2, (835, 860))):
            lit = beat(t, [m1[j + 1]], 0.9)
            if lit > 0: glow(ctx, x, y, 120, lit, T, "#FFF2B8")
            shape_at(ctx, x, y + 6 * math.sin(T * 2 + j), j, 150, kfrom(t, m1[j + 1] - 0.1, 0.5), 1 + 0.1 * lit)
        if t > 0.3: sparkles(ctx, T, T0 + 0.3, 540, 990, 220, n=8, life=2.0)
        title(ctx, TXT["title"], t, PURP)
        pills(ctx, t, [(TXT["hook"], RED, 0.15, s1 - 0.05), (TXT["topic"], PURP, s1, dur + 1)], y=660)
        mattw(ctx, T, mo, wave_on=1.0 - ramp(t, s1 + 0.6, s1 + 1.1), look=0.4)
        bunny_t(ctx, T, hop=hop_at(t, 0.9, 14, 1.2), wave=bwave(T) if t < 2.8 else None)
    elif s == 2:
        # meet the three shapes
        s1 = L[1]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]
        playground(ctx, T)
        CX = [370, 580, 795]
        for j in range(3):
            k = kfrom(t, s1 + 0.3 + 0.3 * j, 0.45)
            lit = beat(t, [m2[j] + 0.3], 1.6)
            if lit > 0: glow(ctx, CX[j], 920, 140, min(1, lit), T, "#FFF2B8")
            shape_at(ctx, CX[j], 925 + 6 * math.sin(T * 2 + j) - 25 * lit, j, 175, k)
            label_tag(ctx, CX[j], 1095, TXT["words"][j], WCOL[j], k)
        title(ctx, TXT["t_park"], t, TEAL)
        pills(ctx, t, [(TXT["park"], TEAL, 0.3, s1 - 0.05), (TXT["three"], PURP, s1, m2[0] - 0.05),
                       (TXT["c_round"], RED, m2[0], m2[1] - 0.05), (TXT["s_four"], BLUE, m2[1], m2[2] - 0.05),
                       (TXT["t_three"], GOLD, m2[2], s3 - 0.05), (TXT["ispy"], GREEN, s3, dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s3 + 0.2, s3 + 0.5))
        bunny_t(ctx, T, hop=hop_at(t, 0.5, 12, 1.2) + hop_at(t, s3 + 0.3, 12, 1.2))
    elif s in (3, 4):
        playground(ctx, T)
        title(ctx, TXT["t_spy"], t if s == 3 else 5.0, ORNG)
        if s == 3:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2); e2 = L[2]["end"]
            wig = [hop_at(t, e2 + 0.3 + 0.6 * j, 10, 0.5) for j in range(3)]
            props(ctx, t, T, k=tuple(kfrom(t, m1[j] - 0.2, 0.45) for j in range(3)),
                  lit=tuple(beat(t, [m1[j] + 0.2], 1.0) for j in range(3)),
                  hops=tuple(w + hop_at(t, m1[j], 14, 0.6) for j, w in enumerate(wig)))
            for j in range(3):
                x, y, _ = PROP_C[j]
                label_tag(ctx, PROPX[j] + (8 if j == 2 else 0), PB + 60, TXT["items"][j], ("#C0392B", BLUE, GOLD)[j], kfrom(t, m1[j], 0.4))
            q_cue(ctx, 580, 880, kfrom(t, e2 + 0.1, 0.5), T, 0.8)
            pills(ctx, t, [(TXT["spy"], ORNG, 0.3, m0[1] - 0.05), (TXT["nocorner"], RED, m0[1], m1[0] - 0.05),
                           (TXT["which_c"], PINK, m2[0], m2[1] - 0.05), (TXT["yourturn"], PINK, m2[1], dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, point=ramp(t, m1[0], m1[0] + 0.4) * (1 - ramp(t, m2[0], m2[0] + 0.3)))
            bunny_t(ctx, T, x=910, hop=hop_at(t, e2 + 0.2, 8, 1.2))
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]
            k_ans = ramp(t, m0[1] - 0.1, m0[1] + 0.3)
            props(ctx, t, T, lit=(beat(t, [m0[1]], 1.2) + 0.5 * k_ans, 0, 0), hops=(hop_at(t, m0[1] - 0.1, 24, 1.0) + hop_at(t, s1 + 0.2, 16, 1.2), 0, 0),
                  alpha=1.0)
            dashed_shape(ctx, PROP_C[0][0], PROP_C[0][1] - hop_at(t, m0[1] - 0.1, 24, 1.0) - hop_at(t, s1 + 0.2, 16, 1.2), 0, 262, kfrom(t, m0[2], 0.5), RED)
            for j in range(3):
                label_tag(ctx, PROPX[j] + (8 if j == 2 else 0), PB + 60, TXT["items"][j], ("#C0392B", BLUE, GOLD)[j], 1.0 if j == 0 else 1 - 0.6 * k_ans)
            q_cue(ctx, 580, 880, 1.0 - ramp(t, 0.0, 0.5), T, 0.8)
            if t > m0[2]: sparkles(ctx, T, T0 + m0[2], PROP_C[0][0], PROP_C[0][1], 150, n=6, life=2.0)
            pills(ctx, t, [(TXT["letssee"], PINK, 0.0, m0[1] - 0.05), (TXT["ball"], RED, m0[1], m0[2] - 0.05),
                           (TXT["ball_c"], RED, m0[2], s1 - 0.05), (TXT["great"], GREEN, s1, dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, point=ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, s1, s1 + 0.3)), cheer=ramp(t, s1 + 0.2, s1 + 0.5))
            bunny_t(ctx, T, x=910, hop=hop_at(t, m0[1], 12, 1.0) + hop_at(t, s1 + 0.5, 12, 1.2))
    elif s in (5, 6):
        playground(ctx, T, swing=False)
        title(ctx, TXT["t_peek"], t if s == 5 else 5.0, BLUE)
        if s == 5:
            m1 = marks(sc, 1); m2 = marks(sc, 2); e2 = L[2]["end"]
            cm = [m1[0] + 1.25, m1[1], m1[2], m1[3]]   # "one corner" lands about here
            ks = [kfrom(t, cm[j] - 0.15, 0.5) for j in range(4)]
            hidden_square(ctx, T, ks)
            for j in range(4): corner_glow(ctx, T, j, beat(t, [cm[j]], 1.0))
            wig = 0.03 * math.sin(T * 9) * (beat(t, [0.9, 2.0], 1.2) + beat(t, [e2 + 0.4], 1.2))
            bush_at(ctx, T, k=kfrom(t, 0.1, 0.5), wig=wig)
            for j in range(4): corner_num(ctx, j, ks[j])
            q_cue(ctx, 540, 1080, kfrom(t, e2 + 0.1, 0.5), T, 0.6)
            pills(ctx, t, [(TXT["hiding"], GREEN, 0.3, m1[0] - 0.05), (TXT["peekaboo"], PURP, m1[0], cm[0] - 0.05),
                           (TXT["corners"], BLUE, cm[0], m2[0] - 0.05), (TXT["four_sides"], BLUE, m2[0], m2[1] - 0.05),
                           (TXT["what"], PINK, m2[1], m2[2] - 0.05), (TXT["yourturn"], PINK, m2[2], dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, point=ramp(t, 0.4, 0.8) * (1 - ramp(t, m2[0], m2[0] + 0.3)))
            bunny_t(ctx, T, hop=beat(t, cm, 0.5) * 10)
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]
            open_k = ease(seq(t, m0[1] - 0.1, 0.8))
            hidden_square(ctx, T, (1, 1, 1, 1))
            x, y, a = SQ
            if open_k > 0:
                glow(ctx, x, y, 260, beat(t, [m0[2]], 1.4) + 0.3 * open_k, T, "#FFF2B8")
            bush_at(ctx, T, wig=0.04 * math.sin(T * 9) * beat(t, [m0[1] - 0.4], 0.8), alpha=1 - open_k, s=0.84 + 0.15 * open_k)
            for j in range(4): corner_num(ctx, j, 1 - open_k)
            q_cue(ctx, 540, 1080, (1.0 - ramp(t, 0.0, 0.5)), T, 0.6)
            if t > m0[2]: sparkles(ctx, T, T0 + m0[2], x, y, 260, n=8, life=2.0)
            if t > s1 + 0.3: sparkles(ctx, T, T0 + s1 + 0.3, x, y, 280, n=8, life=2.0)
            label_tag(ctx, x, y, TXT["words"][1], BLUE, kfrom(t, m0[2], 0.5), size=60)
            pills(ctx, t, [(TXT["letssee"], PINK, 0.0, m0[1] - 0.05), (TXT["peekaboo"], PURP, m0[1], m0[2] - 0.05),
                           (TXT["square"], BLUE, m0[2], s1 - 0.05), (TXT["hooray"], GREEN, s1, dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s1, s1 + 0.3), hop=hop_at(t, s1, 10, 1.2))
            bunny_t(ctx, T, hop=hop_at(t, m0[2], 12, 1.0) + hop_at(t, s1, 12, 1.2))
    elif s in (7, 8):
        playground(ctx, T, slide=False)
        bench(ctx)
        title(ctx, TXT["t_miss"], t if s == 7 else 5.0, PURP)
        if s == 7:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2); e2 = L[2]["end"]
            vk = ramp(t, m1[0] - 0.2, m1[0] + 0.4) * (1 - ramp(t, m2[0] - 0.2, m2[0] + 0.4))
            gone = 1 - ramp(t, m1[1], m1[1] + 0.6)
            bench_shapes(ctx, t, T, k=(kfrom(t, m0[1] - 0.2, 0.45), kfrom(t, m0[2] - 0.2, 0.45), kfrom(t, m0[3] - 0.2, 0.45)),
                         lit=tuple(beat(t, [m0[j + 1]], 1.0) for j in range(3)),
                         hops=tuple(hop_at(t, m0[j + 1] - 0.1, 14, 0.6) for j in range(3)), alpha=(1, 1, gone))
            veil(ctx, vk, T)
            q_cue(ctx, BSH[2][0], BSH[2][1], kfrom(t, m2[1], 0.5), T, 0.6)
            pills(ctx, t, [(TXT["bench"], PURP, 0.3, m0[1] - 0.05), (TXT["words"][0], RED, m0[1], m0[2] - 0.05),
                           (TXT["words"][1], BLUE, m0[2], m0[3] - 0.05), (TXT["words"][2], GOLD, m0[3], m1[0] - 0.05),
                           (TXT["close"], PURP, m1[0], m1[1] - 0.05), (TXT["shh"], PURP, m1[1], m2[0] - 0.05),
                           (TXT["open"], TEAL, m2[0], m2[1] - 0.05), (TXT["missing"], PINK, m2[1], m2[2] - 0.05),
                           (TXT["yourturn"], PINK, m2[2], dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, point=ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, m1[0], m1[0] + 0.3)))
            bunny_t(ctx, T, hop=hop_at(t, m2[0] + 0.3, 8, 1.2))
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; e1 = L[1]["end"]
            back = ease(seq(t, e1 + 0.2, 1.0))
            bench_shapes(ctx, t, T, alpha=(1, 1, 0))
            q_cue(ctx, BSH[2][0], BSH[2][1], 1.0 - ramp(t, 0.0, 0.5), T, 0.6)
            # Bunny holds up the triangle, then it goes back to the bench
            hx, hy = 850, 1060
            x = lerp(hx, BSH[2][0], back); y = lerp(hy, BSH[2][1], back) - 120 * math.sin(pi * back)
            tk = kfrom(t, m0[1] - 0.1, 0.5)
            lit = beat(t, [m0[2] + 0.2], 1.2) + beat(t, [s1 + 0.4], 1.2)
            if lit > 0 and tk > 0: glow(ctx, x, y, 120, min(1, lit), T, "#FFF2B8")
            shape_at(ctx, x, y + 6 * math.sin(T * 2) * (1 - back), 2, 165 * lerp(0.9, 1.0, back), tk, 1 + 0.08 * min(1, lit))
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], hx, hy, 140, n=6, life=2.0)
            if t > e1 + 1.2: sparkles(ctx, T, T0 + e1 + 1.2, 540, 1120, 260, n=8, life=2.0)
            pills(ctx, t, [(TXT["letssee"], PINK, 0.0, m0[1] - 0.05), (TXT["tri"], GOLD, m0[1], m0[2] - 0.05),
                           (TXT["bunny_has"], PINK, m0[2], s1 - 0.05), (TXT["t_three"], GOLD, s1, s1 + 2.0),
                           (TXT["found"], GREEN, s1 + 2.0, dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s1, s1 + 0.3), hop=hop_at(t, s1, 10, 1.2))
            bunny_t(ctx, T, wave=bwave(T) if m0[1] - 0.2 < t < e1 + 0.2 else None, hop=hop_at(t, m0[1], 12, 1.0))
    elif s == 9:
        # Bunny hops on the big chalk shapes
        m1 = marks(sc, 1); m2 = marks(sc, 2); m3 = marks(sc, 3); s4 = L[4]["start"]
        playground(ctx, T)
        land = [m1[1] - 0.3, m3[1] - 0.3, m2[1] - 0.3]    # circle, square, triangle jump times
        for j in range(3):
            x, y, jj, sz = CH[j]
            lit = beat(t, [land[j] + 0.7], 1.2) + 0.5 * beat(t, [s4 + 0.2 + 0.2 * j], 0.6)
            chalk(ctx, jj, x, y, sz, T, lit=lit, k=kfrom(t, 0.3 + 0.35 * j, 0.5))
        bx, bg, bs, bh = hop_path(t, [(land[0], (330, 1400, 0.44)), (land[2], (800, 1402, 0.44)),
                                      (land[1], (562, 1404, 0.44)), (s4 + 1.6, (BX, GROUND, BS))])
        if t > s4: sparkles(ctx, T, T0 + s4, 562, 1300, 260, n=8, life=2.0)
        title(ctx, TXT["t_hop"], t, GREEN)
        pills(ctx, t, [(TXT["chalk"], TEAL, 0.3, m1[0] - 0.05), (TXT["hop_c"], RED, m1[0], m1[1] - 0.05), (TXT["hop"], RED, m1[1], m2[0] - 0.05),
                       (TXT["hop_t"], GOLD, m2[0], m2[1] - 0.05), (TXT["hop"], GOLD, m2[1], m3[0] - 0.05),
                       (TXT["hop_s"], BLUE, m3[0], m3[1] - 0.05), (TXT["hop"], BLUE, m3[1], s4 - 0.05),
                       (TXT["great_hop"], GREEN, s4, dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.5, point=ramp(t, 0.3, 0.7) * (1 - ramp(t, m1[0], m1[0] + 0.3)), cheer=ramp(t, s4, s4 + 0.3))
        bunny_t(ctx, T, x=bx, s=bs, ground=bg, hop=bh)
    elif s == 10:
        # draw shapes in the air with Matt
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]
        playground(ctx, T)
        pc = seq(t, m1[1] - 0.2, (m1[2] - m1[1]) + 1.4)
        trail_circle(ctx, pc, T, alpha=1 - ramp(t, s2 - 0.3, s2 + 0.2))
        if 0.98 < pc and t < s2: label_tag(ctx, 540, 990, TXT["words"][0], RED, kfrom(t, m1[1] + (m1[2] - m1[1]) + 1.3, 0.4))
        ps = [seq(t, m2[j + 1] - 0.25, 0.75) for j in range(3)]
        trail_tri(ctx, ps, T, nums=tuple(kfrom(t, m2[j + 1], 0.4) for j in range(3)))
        if t > s3: label_tag(ctx, 540, 1060, TXT["words"][2], GOLD, kfrom(t, s3, 0.4))
        if t > s3: sparkles(ctx, T, T0 + s3, 540, 1010, 260, n=8, life=2.0)
        if t < s1: q_cue(ctx, 540, 990, kfrom(t, 0.4, 0.5) * (1 - ramp(t, s1 - 0.4, s1)), T, 0.7)
        title(ctx, TXT["t_air"], t, RED)
        pills(ctx, t, [(TXT["yourplay"], PINK, 0.3, s1 - 0.05), (TXT["draw_c"], RED, s1, m1[1] - 0.05),
                       (TXT["round"], RED, m1[1], s2 - 0.05), (TXT["draw_t"], GOLD, s2, s3 - 0.05),
                       (TXT["super"], GREEN, s3, dur + 1)], y=660)
        draw = ramp(t, s1, s1 + 0.4) * (1 - ramp(t, s3, s3 + 0.3))
        mattw(ctx, T, mo, look=0.5, right=0.25 + (CHEER - 0.25) * draw + 0.25 * math.sin(T * 4) * draw,
              cheer=ramp(t, s3, s3 + 0.3), hop=hop_at(t, s3, 10, 1.2))
        bunny_t(ctx, T, wave=bwave(T) if s1 < t < s3 else None, hop=hop_at(t, s3, 12, 1.2))
    elif s == 11:
        # recap: three shape cards
        m1 = marks(sc, 1); s2 = L[2]["start"]; s3 = L[3]["start"]
        playground(ctx, T)
        title(ctx, TXT["rem_t"], t, GREEN)
        CX = [370, 590, 810]
        for j in range(3):
            k = kfrom(t, m1[j] - 0.15, 0.45)
            lit = beat(t, [m1[j]], 0.9) + 0.5 * beat(t, [s3 + 0.2 + 0.2 * j], 0.5)
            if lit > 0: glow(ctx, CX[j], 925, 160, min(1, lit), T, "#FFF2B8")
            pop(ctx, CX[j], 925 + 6 * math.sin(T * 2 + j), k, 0.95 * (1 + 0.08 * min(1, lit)), lambda c, j=j: shape_card(c, j, T))
        if s2 - 0.2 < t < s3:
            q_cue(ctx, 590, 1180, kfrom(t, s2, 0.4) * (1 - ramp(t, s3 - 0.4, s3)), T, 0.6)
        pills(ctx, t, [(TXT["rem_t"], GREEN, 0.3, m1[0] - 0.05), (TXT["words"][0], RED, m1[0], m1[1] - 0.05),
                       (TXT["words"][1], BLUE, m1[1], m1[2] - 0.05), (TXT["words"][2], GOLD, m1[2], s2 - 0.05),
                       (TXT["find"], PINK, s2, s3 - 0.05), (TXT["know"], GREEN, s3, dur + 1)], y=660)
        if t > s3: sparkles(ctx, T, T0 + s3, 540, 960, 320, n=10, life=2.2)
        mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s3, s3 + 0.3), hop=hop_at(t, s3, 10, 1.4))
        bunny_t(ctx, T, hop=beat(t, m1, 0.45) * 10 + hop_at(t, s3, 12, 1.4))
    else:
        # goodbye at the playground bench with the three shapes
        s1 = L[1]["start"]
        playground(ctx, T, slide=False)
        bench(ctx)
        bench_shapes(ctx, t, T, hops=tuple(beat(t, [0.6 + 0.3 * j, s1 + 0.2 + 0.3 * j], 0.6) * 14 for j in range(3)))
        title(ctx, TXT["bye_t"], t, PINK)
        pills(ctx, t, [(TXT["fun"], PURP, 0.3, s1 - 0.05), (TXT["bye"], PINK, s1, dur + 1)], y=660)
        floating_hearts(ctx, T, T0 + s1, 540, 1000, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 540, 1000, n=6, life=3.0)
        mattw(ctx, T, mo, wave_on=ramp(t, s1 - 0.3, s1), look=0.4)
        bunny_t(ctx, T, wave=bwave(T) if t > s1 - 0.3 else None, hop=hop_at(t, 0.5, 12, 1.4))
