"""Episode 33: Painting Colors with Matt — a tiny story in a cozy kitchen.
Second pass through lesson 3 (colors: red, blue, yellow). Episode 3 was an outdoor
lesson with examples; this one is a gentle story indoors. Bunny has a big white paper
on an easel at the kitchen table, but it has no colors yet. With three paint pots,
Matt paints a red balloon, Bunny paints a blue kite, and the children help find the
yellow pot for the sun (your turn). Then the brushes go home to their own color pots
(your turn: where does the blue brush go?), everyone names the colors in the picture,
and the picture goes on the fridge with a red, a blue and a yellow magnet.
The hook: a big red paint splash pops out of a red paint pot under the title,
with "What color is this?"."""
from lib import *

TITLE = "Painting Colors with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Your-turn answers open the next scene with "Let's see...",
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, let's learn three colors:|red,|blue,|and yellow!"),
    (1, N, "Let's paint with Matt and Bunny!"),
    (2, N, "Matt and Bunny are in the kitchen."),
    (2, N, "Bunny has a big white paper.|But it has no colors yet!"),
    (2, M, "Let's paint a happy picture for the fridge!"),
    (2, N, "Here are three paint pots.|Red,|blue,|and yellow!"),
    (3, N, "Here is the first paint pot.|It is red!"),
    (3, N, "Matt paints a big red balloon."),
    (3, M, "Red! Can you say red with me?"),
    (3, N, "Red! Great job, friends!"),
    (4, N, "The next pot is blue.|Blue!"),
    (4, N, "Bunny paints a blue kite.|Swish, swish!"),
    (4, M, "Blue, like the sky! Great painting, Bunny!"),
    (5, N, "Now the picture needs a sun."),
    (5, N, "Look at the paint pots.|Red,|blue,|yellow."),
    (5, N, "Which pot is yellow?|Your turn!"),
    (6, N, "Let's see...|This one!|The yellow pot!"),
    (6, N, "Matt paints a big yellow sun."),
    (6, M, "A yellow sun! Hooray!"),
    (7, N, "All done painting!|Now the brushes go home."),
    (7, N, "Each brush goes in its own color pot.|The red brush goes in the red pot."),
    (7, N, "Where does the blue brush go?|Your turn!"),
    (8, N, "Let's see...|In the blue pot!"),
    (8, N, "And the yellow brush|goes in the yellow pot!"),
    (8, M, "Great job! Every brush is home."),
    (9, N, "Let's look at our picture.|Say the colors with me!"),
    (9, N, "Red balloon,|blue kite,|yellow sun!"),
    (9, M, "Red, blue, and yellow. So pretty!"),
    (10, N, "Now the picture goes on the fridge."),
    (10, N, "Three magnets hold it.|Red,|blue,|yellow!"),
    (10, M, "We did it, Bunny! What a happy picture!"),
    (11, N, "Let's remember!"),
    (11, N, "Red,|blue,|and yellow!"),
    (11, N, "What red, blue, or yellow things can you see today?"),
    (11, M, "I know my colors!"),
    (12, N, "What a colorful day in the kitchen!"),
    (12, N, "Bunny loves the happy picture."),
    (12, N, "Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Red, Blue, Yellow!", q="?",
    hook="What color is this?", topic="Red, blue, yellow!",
    t_story="Painting Day", kitchen="In the kitchen", white="A big white paper", happy="Let's paint!",
    t_red="Red", red="Red!", great="Great job!", balloon="A red balloon", say_red="Say red!",
    t_blue="Blue", blue="Blue!", kite="A blue kite", swish="Swish, swish!", sky="Blue like the sky!",
    t_yellow="Yellow", needs_sun="It needs a sun!", which="Which pot is yellow?", yourturn="Your turn!",
    letssee="Let's see...", yellow="Yellow!", sun="A yellow sun", hooray="Hooray!",
    t_home="Brushes Go Home", done="All done painting!", own="Each brush to its pot",
    red_home="Red brush, red pot", where_blue="Where does blue go?",
    blue_pot="The blue pot!", yellow_brush="Yellow brush...", yellow_pot="The yellow pot!", home="Every brush is home!",
    t_pic="Our Picture", say="Say the colors!", r_ball="Red balloon", b_kite="Blue kite", y_sun="Yellow sun",
    pretty="So pretty!",
    t_fridge="On the Fridge", fridge="On the fridge!", magnets="Three magnets", didit="We did it!",
    rem_t="Let's Remember!", words=["Red", "Blue", "Yellow"], see="What can you see?", know="I know my colors!",
    bye_t="Bye-Bye, Friends!", colorful="A colorful day!", bye="Bye-bye, friends!", loves="Bunny loves it!",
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
COLS = [RED, BLUE, YEL]
WCOL = [RED, BLUE, GOLD]          # text color for each color word
MX, MS = 170, 0.7
BX, BS = 870, 0.5
CHEER = 2.5
PX = [400, 540, 680]              # paint pots on the table (red, blue, yellow)
TABLE_Y = 1340
PIC = (540, 945)                  # picture center on the easel
CORNER = (845, 860, 0.38)         # picture drying in the corner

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

# ---------------- the kitchen ----------------
def kitchen(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc("#FFF6E4")[:3]); g.add_color_stop_rgb(1, *hexc("#FDE7C8")[:3])
    ctx.set_source(g); ctx.paint()
    # soft wallpaper dots
    for i in range(9):
        for j in range(7):
            x = 60 + i * 120 + (60 if j % 2 else 0); y = 120 + j * 130
            ctx.new_path(); ctx.arc(x, y, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F6D6A8", 0.7)); ctx.fill()
    # upper cabinets (left)
    for x in (40, 200):
        rrect(ctx, x, 120, 150, 300, 18); fs(ctx, "#A8DCCF", "#6FA89A", 5)
        rrect(ctx, x + 18, 140, 114, 260, 12); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
        ctx.new_path(); ctx.arc(x + (125 if x == 40 else 25), 360, 9, 0, 2 * pi); fs(ctx, "#F2C96B", "#B98A3A", 3)
    # window (right) with blue sky and a cloud
    rrect(ctx, 830, 690, 215, 280, 20); fs(ctx, "#FFFFFF", "#C9A27A", 8)
    rrect(ctx, 846, 706, 183, 248, 12)
    sg = cairo.LinearGradient(0, 706, 0, 954)
    sg.add_color_stop_rgb(0, *hexc("#8FD3F5")[:3]); sg.add_color_stop_rgb(1, *hexc("#DFF4FF")[:3])
    ctx.set_source(sg); ctx.fill()
    ctx.save(); rrect(ctx, 846, 706, 183, 248, 12); ctx.clip()
    cx = 850 + (T * 8) % 260
    ctx.set_source_rgba(1, 1, 1, 0.95)
    for dx, dy, r in ((0, 0, 26), (26, -12, 30), (54, 0, 26)):
        ctx.new_path(); ctx.arc(cx + dx, 800 + dy, r, 0, 2 * pi); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(*hexc("#C9A27A")); ctx.set_line_width(8)
    ctx.move_to(937, 706); ctx.line_to(937, 954); ctx.move_to(846, 830); ctx.line_to(1029, 830); ctx.stroke()
    # shelf with jars and a little plant (left)
    rrect(ctx, 30, 905, 250, 18, 6); fs(ctx, "#C99A6B", "#8A6440", 4)
    rrect(ctx, 50, 830, 60, 75, 14); fs(ctx, "#FFFFFF", "#B9AFA6", 4)
    rrect(ctx, 46, 820, 68, 18, 8); fs(ctx, "#F6B8C6", "#B9AFA6", 3)
    rrect(ctx, 130, 845, 55, 60, 12); fs(ctx, "#FFFFFF", "#B9AFA6", 4)
    rrect(ctx, 126, 836, 63, 16, 7); fs(ctx, "#C9E7B8", "#B9AFA6", 3)
    rrect(ctx, 205, 860, 55, 45, 10); fs(ctx, "#E8A87C", "#A0643A", 4)
    for k in range(5):
        a = -pi / 2 + (k - 2) * 0.45 + 0.05 * math.sin(T * 1.5 + k)
        ellipse(ctx, 232 + 34 * math.cos(a), 852 + 34 * math.sin(a), 11, 22, a + pi / 2); fs(ctx, "#7FC97B", "#4E8F4A", 3)
    # backsplash tiles
    ctx.new_path(); ctx.rectangle(0, 1060, W, 150); ctx.set_source_rgba(*hexc("#FFFFFF", 0.75)); ctx.fill()
    ctx.set_source_rgba(*hexc("#E8D6BC", 0.9)); ctx.set_line_width(3)
    for x in range(0, W + 1, 60):
        ctx.move_to(x, 1060); ctx.line_to(x, 1210)
    for y in (1060, 1110, 1160, 1210):
        ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()
    # counter and lower cabinets
    rrect(ctx, -10, 1205, W + 20, 40, 10); fs(ctx, "#D8A878", "#9C7048", 5)
    ctx.new_path(); ctx.rectangle(0, 1245, W, 165); ctx.set_source_rgba(*hexc("#A8DCCF")); ctx.fill()
    for x in range(10, W, 180):
        rrect(ctx, x, 1262, 160, 135, 12); ctx.set_source_rgba(*hexc("#6FA89A", 0.6)); ctx.set_line_width(4); ctx.stroke()
        ctx.new_path(); ctx.arc(x + 80, 1285, 8, 0, 2 * pi); fs(ctx, "#F2C96B", "#B98A3A", 3)
    # floor
    ctx.new_path(); ctx.rectangle(0, 1405, W, H - 1405); ctx.set_source_rgba(*hexc("#F0D3A6")); ctx.fill()
    ctx.set_source_rgba(*hexc("#D9B07C", 0.8)); ctx.set_line_width(3)
    for y in (1405, 1500, 1610, 1740, 1880):
        ctx.move_to(0, y); ctx.line_to(W, y)
    for j, y in enumerate((1405, 1500, 1610, 1740)):
        for x in range(90 + (j % 2) * 140, W, 280):
            ctx.move_to(x, y); ctx.line_to(x, y + (95, 110, 130, 140)[j])
    ctx.stroke()

def table(ctx):
    for x in (330, 750):
        rrect(ctx, x - 14, TABLE_Y + 20, 28, 150, 10); fs(ctx, "#C98A4B", "#7A5230", 4)
    rrect(ctx, 290, TABLE_Y, 500, 34, 14); fs(ctx, "#E8A26A", "#9C6438", 5)

def easel(ctx):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for x0, x1 in ((380, 340), (700, 740)):
        ctx.move_to(x0, 1100); ctx.line_to(x1, TABLE_Y + 2)
        ctx.set_source_rgba(*hexc("#7A5230")); ctx.set_line_width(22); ctx.stroke()
        ctx.move_to(x0, 1100); ctx.line_to(x1, TABLE_Y + 2)
        ctx.set_source_rgba(*hexc("#C98A4B")); ctx.set_line_width(14); ctx.stroke()
    rrect(ctx, 300, 1168, 480, 22, 8); fs(ctx, "#C98A4B", "#7A5230", 4)

# ---------------- props ----------------
def pot(c, col):
    """A paint pot, bottom at (0, 0)."""
    rrect(c, -60, -122, 120, 122, 24); fs(c, "#FFFFFF", "#9C8E86", 5)
    c.save(); rrect(c, -60, -122, 120, 122, 24); c.clip()
    c.new_path(); c.rectangle(-70, -96, 140, 110); c.set_source_rgba(*hexc(col)); c.fill()
    c.restore()
    rrect(c, -66, -140, 132, 28, 12); fs(c, "#EDE6DD", "#9C8E86", 4)
    ellipse(c, 0, -126, 54, 9); c.set_source_rgba(*hexc(col)); c.fill()
    c.new_path(); c.arc(0, -52, 24, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    c.new_path(); c.arc(0, -52, 15, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill()
    rrect(c, -46, -112, 14, 70, 7); c.set_source_rgba(1, 1, 1, 0.35); c.fill()

def brush(c, col):
    """A paint brush, tip pointing down at (0, 8)."""
    rrect(c, -10, -235, 20, 160, 10); fs(c, "#C98A4B", "#7A5230", 4)
    rrect(c, -13, -88, 26, 36, 6); fs(c, "#C7CDD3", "#7D858C", 4)
    c.new_path(); c.move_to(-13, -54); c.curve_to(-16, -20, -6, 0, 0, 8); c.curve_to(6, 0, 16, -20, 13, -54); c.close_path()
    fs(c, col, "#4A3B35", 4)

def splat(c, col, r=120, T=0.0):
    c.set_source_rgba(*hexc(col))
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.fill()
    for i in range(8):
        a = i * 2 * pi / 8 + 0.3
        rr = r * (0.95 + 0.12 * (i % 3))
        c.new_path(); c.arc(rr * math.cos(a), rr * math.sin(a), r * (0.26 + 0.06 * (i % 2)), 0, 2 * pi); c.fill()
        c.new_path(); c.arc(r * 1.45 * math.cos(a + 0.35), r * 1.45 * math.sin(a + 0.35), r * 0.09, 0, 2 * pi); c.fill()
    ellipse(c, -r * 0.35, -r * 0.4, r * 0.22, r * 0.13, -0.6); c.set_source_rgba(1, 1, 1, 0.45); c.fill()

def balloon_art(c):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(390, 1030); c.curve_to(370, 1070, 415, 1100, 400, 1145)
    c.set_source_rgba(*hexc("#6B5A55")); c.set_line_width(5); c.stroke()
    c.new_path(); c.move_to(380, 1036); c.line_to(400, 1036); c.line_to(390, 1022); c.close_path(); c.set_source_rgba(*hexc(RED)); c.fill()
    ellipse(c, 390, 950, 66, 78); c.set_source_rgba(*hexc(RED)); c.fill()
    ellipse(c, 368, 918, 16, 26, 0.4); c.set_source_rgba(1, 1, 1, 0.45); c.fill()

def kite_art(c):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(685, 1040); c.curve_to(660, 1070, 720, 1100, 695, 1140)
    c.set_source_rgba(*hexc("#6B5A55")); c.set_line_width(5); c.stroke()
    for y, x in ((1072, 682), (1110, 705)):
        c.new_path(); c.move_to(x, y); c.line_to(x - 18, y - 12); c.line_to(x - 18, y + 12); c.close_path()
        c.move_to(x, y); c.line_to(x + 18, y - 12); c.line_to(x + 18, y + 12); c.close_path()
        c.set_source_rgba(*hexc(BLUE)); c.fill()
    c.new_path(); c.move_to(685, 852); c.line_to(747, 930); c.line_to(685, 1040); c.line_to(623, 930); c.close_path()
    c.set_source_rgba(*hexc(BLUE)); c.fill()
    c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(5)
    c.move_to(685, 852); c.line_to(685, 1040); c.move_to(623, 930); c.line_to(747, 930); c.stroke()

def sun_art(c):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc(YEL)); c.set_line_width(12)
    for i in range(8):
        a = i * pi / 4
        c.move_to(540 + 60 * math.cos(a), 815 + 60 * math.sin(a)); c.line_to(540 + 80 * math.cos(a), 815 + 80 * math.sin(a))
    c.stroke()
    c.new_path(); c.arc(540, 815, 48, 0, 2 * pi); c.set_source_rgba(*hexc(YEL)); c.fill()

ART = [(balloon_art, (390, 990, 170)), (kite_art, (685, 990, 175)), (sun_art, (540, 815, 95))]

def reveal(ctx, x, y, R, p, f):
    if p <= 0: return
    if p >= 1: f(ctx); return
    ctx.save(); ctx.new_path(); ctx.move_to(x, y); ctx.arc(x, y, R, -pi / 2, -pi / 2 + 2 * pi * p); ctx.close_path(); ctx.clip()
    f(ctx); ctx.restore()

def picture(ctx, T, ps, cx=PIC[0], cy=PIC[1], s=1.0, lit=(0, 0, 0), sun_hint=0.0):
    """ps: paint progress for (red balloon, blue kite, yellow sun)."""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-PIC[0], -PIC[1])
    rrect(ctx, 290, 717, 500, 455, 18); fs(ctx, "#FFFFFF", "#CDBFAF", 6)
    if sun_hint > 0:
        ctx.save(); ctx.set_dash([14, 14]); ctx.new_path(); ctx.arc(540, 815, 56, 0, 2 * pi)
        ctx.set_source_rgba(*hexc("#B9AFA6", sun_hint)); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
    for (f, (x, y, R)), p, l in zip(ART, ps, lit):
        if l > 0: glow(ctx, x, y - 20, R * 0.85, min(1, l), T, "#FFF2B8")
        reveal(ctx, x, y, R, p, f)
    ctx.restore()

def brush_at(ctx, x, y, col, alpha=1.0, rot=0.0, s=0.75):
    draw_at(ctx, x, y, lambda c: brush(c, col), s, alpha, rot)

def paint_brush(ctx, t, k, t0, d, from_x):
    """Brush rises out of pot from_x, paints element k around its center from t0 for d seconds."""
    x0, y0, R = ART[k][1]
    sx, sy = x0, y0 - 0.5 * R
    if t < t0 - 0.8: return
    col = COLS[k]
    if t < t0:
        p = ease(seq(t, t0 - 0.8, 0.8))
        x = lerp(from_x, sx, p); y = lerp(1220, sy, p) - 120 * math.sin(pi * p); a = 1.0
    elif t < t0 + d:
        q = (t - t0) / d; ang = -pi / 2 + 2 * pi * q
        x = x0 + 0.5 * R * math.cos(ang) + 6 * math.sin(t * 18); y = y0 + 0.5 * R * math.sin(ang); a = 1.0
    else:
        x = sx; y = sy - 60 * ease(seq(t, t0 + d, 0.6)); a = 1 - ramp(t, t0 + d, t0 + d + 0.6)
    brush_at(ctx, x, y, col, a, 0.3)

def pots(ctx, t, T, lit=(0, 0, 0), hops=(0, 0, 0), s=1.0, k=(1, 1, 1)):
    for j in range(3):
        if lit[j] > 0: glow(ctx, PX[j], TABLE_Y - 70, 110, min(1, lit[j]), T, "#FFF2B8")
        pop(ctx, PX[j], TABLE_Y + 2 - hops[j], k[j], s, lambda c, j=j: pot(c, COLS[j]))

# brushes going home: (color index, floating x) — mixed order
FLOAT = {0: 540, 1: 700, 2: 380}
def brush_home(ctx, t, T, j, t_fly, lit=0.0):
    """Brush j floats until t_fly, then flies into its pot (drawn before the pots)."""
    fx, fy = FLOAT[j], 1060 + 8 * math.sin(T * 2 + j)
    p = seq(t, t_fly - 0.3, 1.0) if t_fly is not None else 0.0
    e = ease(p)
    x = lerp(fx, PX[j], e); y = lerp(fy, TABLE_Y - 40, e) - 140 * math.sin(pi * min(1, e * 1.15))
    rot = 0.12 * math.sin(T * 1.6 + j) * (1 - e)
    if lit > 0: glow(ctx, x, y - 80, 95, min(1, lit), T, "#FFF2B8")
    brush_at(ctx, x, y, COLS[j], 1.0, rot, s=1.0)

def fridge(ctx, T):
    rrect(ctx, 350, 720, 380, 760, 40); fs(ctx, "#F4F7FA", "#9AA6B2", 7)
    ctx.move_to(356, 940); ctx.line_to(724, 940); ctx.set_source_rgba(*hexc("#9AA6B2")); ctx.set_line_width(6); ctx.stroke()
    for y, h in ((780, 120), (990, 200)):
        rrect(ctx, 690, y, 18, h, 9); fs(ctx, "#C7CDD3", "#7D858C", 4)
    rrect(ctx, 370, 740, 30, 180, 14); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()

FRIDGE_PIC = (528, 1190, 0.5)
MAG = [(420, 1072), (636, 1072), (528, 1306)]
def magnet(ctx, x, y, j, k, T):
    def d(c):
        c.new_path(); c.arc(0, 0, 24, 0, 2 * pi); fs(c, COLS[j], "#4A3B35", 4)
        c.new_path(); c.arc(-7, -8, 7, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    pop(ctx, x, y, k, 1.0, d)

def color_card(c, j, T):
    rrect(c, -105, -160, 210, 320, 36); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(COLS[j])); c.set_line_width(10); c.stroke()
    c.save(); c.translate(0, -45); splat(c, COLS[j], 52); c.restore()
    fit_text(c, TXT["words"][j], 0, 110, 62, 180, WCOL[j])

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big red paint splash pops out of the red pot; blue and yellow join
        m1 = marks(sc, 1); s1 = L[1]["start"]
        kitchen(ctx, T); table(ctx)
        k0 = kfrom(t, 0.05, 0.5)
        glow(ctx, 540, 900, 230, 0.5 + 0.2 * math.sin(T * 3), T, "#FFE3DC")
        pop(ctx, 540, 900 + 6 * math.sin(T * 2), k0, 1.0 + 0.08 * beat(t, [m1[1]], 0.8), lambda c: splat(c, RED, 120, T))
        for j, x in ((1, 300), (2, 780)):
            pop(ctx, x, 930 + 6 * math.sin(T * 2 + j), kfrom(t, m1[j + 1], 0.5), 0.62 * (1 + 0.1 * beat(t, [m1[j + 1]], 0.8)),
                lambda c, j=j: splat(c, COLS[j], 120, T))
        if t > 0.3: sparkles(ctx, T, T0 + 0.3, 540, 900, 220, n=8, life=2.0)
        brush_at(ctx, 600 + 10 * math.sin(T * 2), 1120 - 30 * ease_out(min(1, t / 0.6)), RED, 1.0, 0.35)
        pots(ctx, t, T, lit=(beat(t, [m1[1]], 0.9), beat(t, [m1[2]], 0.9), beat(t, [m1[3]], 0.9)),
             k=(k0, kfrom(t, m1[2] - 0.2, 0.5), kfrom(t, m1[3] - 0.2, 0.5)))
        title(ctx, TXT["title"], t, PURP)
        pills(ctx, t, [(TXT["hook"], RED, 0.15, s1 - 0.05), (TXT["topic"], PURP, s1, dur + 1)], y=660)
        mattw(ctx, T, mo, wave_on=1.0 - ramp(t, s1 + 0.6, s1 + 1.1), look=0.4)
        bunny_t(ctx, T, hop=hop_at(t, 0.9, 14, 1.2), wave=bwave(T) if t < 2.8 else None)
    elif s == 2:
        # the story begins: a white paper with no colors yet
        m1 = marks(sc, 1); s2 = L[2]["start"]
        kitchen(ctx, T); easel(ctx)
        pk = kfrom(t, 0.3, 0.6)
        pop(ctx, PIC[0], PIC[1], pk, 1.0, lambda c: picture(c, T, (0, 0, 0), 0, 0))
        if m1[1] - 0.1 < t < m1[1] + 2.2:
            q_cue(ctx, PIC[0], PIC[1], kfrom(t, m1[1], 0.4) * (1 - ramp(t, m1[1] + 1.8, m1[1] + 2.2)), T, 0.8)
        table(ctx)
        m3 = marks(sc, 3)
        pots(ctx, t, T, k=(kfrom(t, s2, 0.4), kfrom(t, s2 + 0.25, 0.4), kfrom(t, s2 + 0.5, 0.4)),
             lit=tuple(beat(t, [m3[j + 1]], 1.0) for j in range(3)), hops=tuple(hop_at(t, m3[j + 1] - 0.1, 14, 0.6) for j in range(3)))
        title(ctx, TXT["t_story"], t, TEAL)
        pills(ctx, t, [(TXT["kitchen"], TEAL, 0.3, m1[0] - 0.05), (TXT["white"], ORNG, m1[0], s2 - 0.05),
                       (TXT["happy"], GREEN, s2, m3[1] - 0.05), (TXT["words"][0], RED, m3[1], m3[2] - 0.05),
                       (TXT["words"][1], BLUE, m3[2], m3[3] - 0.05), (TXT["words"][2], GOLD, m3[3], dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.5, point=ramp(t, m1[0], m1[0] + 0.4) * (1 - ramp(t, s2, s2 + 0.3)),
              cheer=ramp(t, s2 + 0.2, s2 + 0.5) * (1 - ramp(t, s2 + 2.4, s2 + 2.8)))
        bunny_t(ctx, T, hop=hop_at(t, m1[0], 12, 1.2) + hop_at(t, s2, 12, 1.2))
    elif s == 3:
        # red: Matt paints a big red balloon
        m0 = marks(sc, 0); s1 = L[1]["start"]; d1 = L[1]["dur"]; s2 = L[2]["start"]
        kitchen(ctx, T); easel(ctx)
        pr = seq(t, s1 + 0.3, d1 + 0.6)
        picture(ctx, T, (pr, 0, 0), lit=(beat(t, [s2 + 0.3], 1.2), 0, 0))
        table(ctx)
        pots(ctx, t, T, lit=(beat(t, [m0[1]], 1.0) + 0.4 * (t > m0[1]) * (1 - ramp(t, s1 + 0.3, s1 + 0.8)), 0, 0),
             hops=(hop_at(t, m0[1] - 0.1, 16, 0.6), 0, 0))
        paint_brush(ctx, t, 0, s1 + 0.3, d1 + 0.6, PX[0])
        if t > s1 + d1 + 0.9: sparkles(ctx, T, T0 + s1 + d1 + 0.9, 390, 950, 140, n=6, life=2.0)
        title(ctx, TXT["t_red"], t, RED)
        pills(ctx, t, [(TXT["red"], RED, m0[1], s1 - 0.05), (TXT["balloon"], RED, s1, s2 - 0.05),
                       (TXT["say_red"], RED, s2, L[3]["start"] - 0.05), (TXT["great"], GREEN, L[3]["start"], dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.5, point=ramp(t, s1, s1 + 0.4) * (1 - ramp(t, s2, s2 + 0.3)),
              cheer=ramp(t, s2 + 0.2, s2 + 0.5))
        bunny_t(ctx, T, hop=hop_at(t, L[3]["start"], 12, 1.2))
    elif s == 4:
        # blue: Bunny paints a blue kite
        m0 = marks(sc, 0); m1 = marks(sc, 1); s1 = L[1]["start"]; d1 = L[1]["dur"]; s2 = L[2]["start"]
        kitchen(ctx, T); easel(ctx)
        pb = seq(t, s1 + 0.3, d1 + 0.6)
        picture(ctx, T, (1, pb, 0), lit=(0, beat(t, [s2 + 0.3], 1.2), 0))
        table(ctx)
        pots(ctx, t, T, lit=(0, beat(t, [m0[1]], 1.0) + 0.4 * (t > m0[1]) * (1 - ramp(t, s1 + 0.3, s1 + 0.8)), 0),
             hops=(0, hop_at(t, m0[0] + 0.6, 16, 0.6), 0))
        paint_brush(ctx, t, 1, s1 + 0.3, d1 + 0.6, PX[1])
        if t > s1 + d1 + 0.9: sparkles(ctx, T, T0 + s1 + d1 + 0.9, 685, 950, 140, n=6, life=2.0)
        title(ctx, TXT["t_blue"], t, BLUE)
        pills(ctx, t, [(TXT["blue"], BLUE, m0[0] + 0.4, s1 - 0.05), (TXT["kite"], BLUE, s1, m1[1] - 0.05),
                       (TXT["swish"], TEAL, m1[1], s2 - 0.05), (TXT["sky"], BLUE, s2, dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.6, cheer=ramp(t, s2 + 0.8, s2 + 1.1))
        bunny_t(ctx, T, hop=beat(t, m1[1:], 0.5) * 12 + hop_at(t, s2 + 1.5, 12, 1.2),
                wave=bwave(T) if s1 < t < s1 + d1 + 0.9 else None)
    elif s in (5, 6):
        kitchen(ctx, T); easel(ctx)
        title(ctx, TXT["t_yellow"], t if s == 5 else 5.0, GOLD)
        if s == 5:
            m1 = marks(sc, 2); e1 = L[2]["end"]; mp = marks(sc, 1)
            picture(ctx, T, (1, 1, 0), sun_hint=kfrom(t, 0.4, 0.6) * (0.6 + 0.3 * math.sin(T * 3)))
            table(ctx)
            wig = [hop_at(t, e1 + 0.3 + 0.6 * j, 10, 0.5) for j in range(3)]
            pots(ctx, t, T, hops=tuple(w + hop_at(t, mp[j + 1] - 0.1, 14, 0.6) for j, w in enumerate(wig)),
                 lit=tuple(beat(t, [mp[j + 1]], 1.0) for j in range(3)))
            q_cue(ctx, 540, 1105, kfrom(t, e1 + 0.1, 0.5), T, 0.75)
            pills(ctx, t, [(TXT["needs_sun"], GOLD, 0.4, mp[1] - 0.05), (TXT["words"][0], RED, mp[1], mp[2] - 0.05),
                           (TXT["words"][1], BLUE, mp[2], mp[3] - 0.05), (TXT["words"][2], GOLD, mp[3], m1[0] - 0.05), (TXT["which"], PINK, m1[0], m1[1] - 0.05),
                           (TXT["yourturn"], PINK, m1[1], dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, point=ramp(t, 0.5, 0.9) * (1 - ramp(t, m1[0], m1[0] + 0.3)))
            bunny_t(ctx, T, hop=hop_at(t, e1 + 0.2, 8, 1.2))
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; d1 = L[1]["dur"]; s2 = L[2]["start"]
            py = seq(t, s1 + 0.3, d1 + 0.6)
            picture(ctx, T, (1, 1, py), lit=(0, 0, beat(t, [s2 + 0.2], 1.2)), sun_hint=0.6 * (1 - ramp(t, s1 + 0.3, s1 + 0.8)))
            table(ctx)
            pots(ctx, t, T, lit=(0, 0, beat(t, [m0[1], m0[2]], 1.0) + 0.4 * (t > m0[1]) * (1 - ramp(t, s1 + 0.3, s1 + 0.8))),
                 hops=(0, 0, hop_at(t, m0[1] - 0.1, 18, 0.8)))
            q_cue(ctx, 540, 1105, 1.0 - ramp(t, 0.0, 0.5), T, 0.75)
            paint_brush(ctx, t, 2, s1 + 0.3, d1 + 0.6, PX[2])
            if t > s1 + d1 + 0.9: sparkles(ctx, T, T0 + s1 + d1 + 0.9, 540, 815, 150, n=8, life=2.0)
            pills(ctx, t, [(TXT["letssee"], PINK, 0.0, m0[1] - 0.05), (TXT["yellow"], GOLD, m0[1], s1 - 0.05),
                           (TXT["sun"], GOLD, s1, s2 - 0.05), (TXT["hooray"], GREEN, s2, dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, point=ramp(t, s1, s1 + 0.4) * (1 - ramp(t, s2, s2 + 0.3)),
                  cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.2))
            bunny_t(ctx, T, hop=hop_at(t, m0[1], 12, 1.0) + hop_at(t, s2, 12, 1.2))
    elif s in (7, 8):
        # the brushes go home to their own color pots
        kitchen(ctx, T)
        title(ctx, TXT["t_home"], t if s == 7 else 5.0, TEAL)
        if s == 7:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2); e2 = L[2]["end"]
            sh = ease(seq(t, 0.3, 1.0))
            easel_a = 1 - sh
            if easel_a > 0:
                ctx.push_group(); easel(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(easel_a)
            picture(ctx, T, (1, 1, 1), lerp(PIC[0], CORNER[0], sh), lerp(PIC[1], CORNER[1], sh), lerp(1.0, CORNER[2], sh))
            fly = {0: m1[1], 1: None, 2: None}
            for j in range(3):
                bk = kfrom(t, m0[1] + 0.2 * j, 0.5)
                if bk <= 0: continue
                ctx.push_group(); brush_home(ctx, t, T, j, fly[j], lit=beat(t, [m1[1]], 1.0) if j == 0 else (beat(t, [m2[0] + 0.3], 1.2) + 0.4 * (t > m2[0] + 0.3) if j == 1 else 0))
                ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, bk * 1.5))
            table(ctx)
            pots(ctx, t, T, lit=(beat(t, [m1[1] + 0.6], 1.0), 0, 0))
            q_cue(ctx, 860, 1110, kfrom(t, e2 + 0.1, 0.5), T, 0.7)
            pills(ctx, t, [(TXT["done"], GREEN, 0.3, m1[0] - 0.05), (TXT["own"], TEAL, m1[0], m1[1] - 0.05),
                           (TXT["red_home"], RED, m1[1], m2[0] - 0.05), (TXT["where_blue"], BLUE, m2[0], m2[1] - 0.05),
                           (TXT["yourturn"], PINK, m2[1], dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, 0.3, 0.6) * (1 - ramp(t, 1.8, 2.2)))
            bunny_t(ctx, T, hop=hop_at(t, m1[1] + 0.6, 10, 1.0))
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]
            picture(ctx, T, (1, 1, 1), *CORNER)
            fly = {0: -5.0, 1: m0[1], 2: m1[1]}
            for j in range(3):
                lit = beat(t, [m0[1]], 1.0) if j == 1 else (beat(t, [m1[0] + 0.2], 1.0) if j == 2 else 0)
                brush_home(ctx, t, T, j, fly[j], lit=lit + (0.4 * (1 - ramp(t, 0, 0.6)) if j == 1 else 0))
            table(ctx)
            pots(ctx, t, T, lit=(beat(t, [s2 + 0.3], 0.9), beat(t, [m0[1] + 0.6, s2 + 0.45], 0.9), beat(t, [m1[1] + 0.6, s2 + 0.6], 0.9)))
            q_cue(ctx, 860, 1110, 1.0 - ramp(t, 0.0, 0.5), T, 0.7)
            if t > s2: sparkles(ctx, T, T0 + s2, 540, 1220, 240, n=8, life=2.0)
            pills(ctx, t, [(TXT["letssee"], PINK, 0.0, m0[1] - 0.05), (TXT["blue_pot"], BLUE, m0[1], m1[0] - 0.05),
                           (TXT["yellow_brush"], GOLD, m1[0], m1[1] - 0.05), (TXT["yellow_pot"], GOLD, m1[1], s2 - 0.05),
                           (TXT["home"], GREEN, s2, dur + 1)], y=660)
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.2))
            bunny_t(ctx, T, hop=hop_at(t, m0[1] + 0.6, 12, 1.0) + hop_at(t, s2, 12, 1.2))
    elif s == 9:
        # name the colors in the picture
        m1 = marks(sc, 1); s1 = L[1]["start"]; s2 = L[2]["start"]
        kitchen(ctx, T)
        g = ease(seq(t, 0.2, 1.0))
        if g > 0:
            ctx.push_group(); easel(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(g)
        for j in range(3):
            brush_home(ctx, t, T, j, -5.0)
        lit = tuple(beat(t, [m1[j]], 1.2) + 0.5 * beat(t, [s2 + 0.2 + 0.25 * j], 0.6) for j in range(3))
        picture(ctx, T, (1, 1, 1), lerp(CORNER[0], PIC[0], g), lerp(CORNER[1], PIC[1], g), lerp(CORNER[2], 1.0, g), lit=lit)
        table(ctx)
        pots(ctx, t, T, lit=tuple(beat(t, [m1[j]], 1.0) for j in range(3)), hops=tuple(hop_at(t, m1[j] - 0.1, 12, 0.6) for j in range(3)))
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 940, 260, n=10, life=2.2)
        title(ctx, TXT["t_pic"], t, PURP)
        pills(ctx, t, [(TXT["say"], PURP, 0.3, m1[0] - 0.05), (TXT["r_ball"], RED, m1[0], m1[1] - 0.05),
                       (TXT["b_kite"], BLUE, m1[1], m1[2] - 0.05), (TXT["y_sun"], GOLD, m1[2], s2 - 0.05),
                       (TXT["pretty"], PINK, s2, dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.5, point=ramp(t, s1 - 0.3, s1) * (1 - ramp(t, s2, s2 + 0.3)), cheer=ramp(t, s2 + 0.2, s2 + 0.5))
        bunny_t(ctx, T, hop=beat(t, m1, 0.5) * 12)
    elif s == 10:
        # the picture goes on the fridge with three magnets
        m1 = marks(sc, 1); s2 = L[2]["start"]
        kitchen(ctx, T)
        fridge(ctx, T)
        p = ease(seq(t, 0.5, 1.4))
        x = lerp(PIC[0], FRIDGE_PIC[0], p); y = lerp(PIC[1], FRIDGE_PIC[1], p) - 120 * math.sin(pi * p)
        picture(ctx, T, (1, 1, 1), x, y, lerp(0.8, FRIDGE_PIC[2], p),
                lit=tuple(0.5 * beat(t, [s2 + 0.2 + 0.25 * j], 0.6) for j in range(3)))
        top = FRIDGE_PIC[1] - 228 * FRIDGE_PIC[2] * 1.0
        for j in range(3):
            if beat(t, [m1[j + 1]], 1.0) > 0: glow(ctx, *MAG[j], 50, beat(t, [m1[j + 1]], 1.0), T, "#FFF2B8")
            magnet(ctx, *MAG[j], j, kfrom(t, m1[j + 1] - 0.1, 0.4), T)
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 1150, 220, n=8, life=2.0)
        if t > s2 + 0.3: floating_hearts(ctx, T, T0 + s2 + 0.3, 540, 1000, n=5, life=3.0)
        title(ctx, TXT["t_fridge"], t, TEAL)
        pills(ctx, t, [(TXT["fridge"], TEAL, 0.3, m1[0] - 0.05), (TXT["magnets"], PURP, m1[0], m1[1] - 0.05),
                       (TXT["words"][0], RED, m1[1], m1[2] - 0.05), (TXT["words"][1], BLUE, m1[2], m1[3] - 0.05),
                       (TXT["words"][2], GOLD, m1[3], s2 - 0.05), (TXT["didit"], GREEN, s2, dur + 1)], y=660)
        mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.4))
        bunny_t(ctx, T, hop=beat(t, m1[1:], 0.5) * 10 + hop_at(t, s2, 12, 1.4))
    elif s == 11:
        # recap: three color cards
        m1 = marks(sc, 1); s2 = L[2]["start"]; s3 = L[3]["start"]
        kitchen(ctx, T)
        title(ctx, TXT["rem_t"], t, GREEN)
        CX = [300, 540, 780]
        for j in range(3):
            k = kfrom(t, m1[j] - 0.15, 0.45)
            lit = beat(t, [m1[j]], 0.9) + 0.5 * beat(t, [s3 + 0.2 + 0.2 * j], 0.5)
            if lit > 0: glow(ctx, CX[j], 930, 160, min(1, lit), T, "#FFF2B8")
            pop(ctx, CX[j], 930 + 6 * math.sin(T * 2 + j), k, 0.95 * (1 + 0.08 * min(1, lit)), lambda c, j=j: color_card(c, j, T))
        if s2 - 0.2 < t < s3:
            q_cue(ctx, 540, 1200, kfrom(t, s2, 0.4) * (1 - ramp(t, s3 - 0.4, s3)), T, 0.7)
        pills(ctx, t, [(TXT["rem_t"], GREEN, 0.3, m1[0] - 0.05), (TXT["words"][0], RED, m1[0], m1[1] - 0.05),
                       (TXT["words"][1], BLUE, m1[1], m1[2] - 0.05), (TXT["words"][2], GOLD, m1[2], s2 - 0.05),
                       (TXT["see"], PINK, s2, s3 - 0.05), (TXT["know"], GREEN, s3, dur + 1)], y=660)
        if t > s3: sparkles(ctx, T, T0 + s3, 540, 930, 320, n=10, life=2.2)
        mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s3, s3 + 0.3), hop=hop_at(t, s3, 10, 1.4))
        bunny_t(ctx, T, hop=beat(t, m1, 0.45) * 10 + hop_at(t, s3, 12, 1.4))
    else:
        # goodbye by the fridge with the happy picture
        s1 = L[2]["start"]; sl = L[1]["start"]
        kitchen(ctx, T)
        fridge(ctx, T)
        picture(ctx, T, (1, 1, 1), *FRIDGE_PIC)
        top = FRIDGE_PIC[1] - 228 * FRIDGE_PIC[2]
        for j in range(3):
            magnet(ctx, *MAG[j], j, 1.0, T)
        title(ctx, TXT["bye_t"], t, PINK)
        pills(ctx, t, [(TXT["colorful"], PURP, 0.3, sl - 0.05), (TXT["loves"], PINK, sl, s1 - 0.05), (TXT["bye"], PINK, s1, dur + 1)], y=660)
        floating_hearts(ctx, T, T0 + s1, 540, 1000, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 540, 1000, n=6, life=3.0)
        mattw(ctx, T, mo, wave_on=ramp(t, s1 - 0.3, s1), look=0.4)
        bunny_t(ctx, T, wave=bwave(T) if t > s1 - 0.3 else None, hop=hop_at(t, sl, 12, 1.4))
