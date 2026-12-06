"""Episode 16: Counting 6 to 10 with Matt — a lesson with examples in a cozy kitchen."""
from lib import *

TITLE = "Counting 6 to 10 with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format: a lesson with examples, in a warm kitchen. We count to five, then
# "one more" each time: six cupcakes, seven strawberries, eight cookies, nine
# cups, ten fingers. "Your turn" moments: count the strawberries, hold up ten
# fingers, and count the pancakes as they land on Bunny's stack. After six
# we "count on" from five. The big number always shows how many so far.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, let's count from six,|all the way to ten!"),
    (1, N, "And here comes Bunny!"),
    (2, N, "We already know how to count to five."),
    (2, M, "One,|two,|three,|four,|five!"),
    (2, N, "Now, let's keep going!"),
    (3, N, "Look!|Five cupcakes on a tray."),
    (3, N, "Here comes one more.|Now we have six!"),
    (3, M, "Let's count them!|One,|two,|three,|four,|five,|six!"),
    (4, N, "Bunny brings a bowl of strawberries."),
    (4, N, "Six strawberries,|and one more!"),
    (4, M, "Your turn!|How many now?|Count with me!"),
    (5, N, "Let's see.|Six,|seven!|Seven strawberries!|Great job!"),
    (6, N, "Matt bakes some cookies."),
    (6, M, "Five cookies,|six,|seven,|eight!"),
    (6, N, "Eight yummy cookies!"),
    (7, N, "Now, Bunny sets out some cups."),
    (7, N, "Count on with me!|Five,|six,|seven,|eight,|nine!"),
    (7, M, "Nine cups!|Nine comes after eight."),
    (8, N, "Here is our biggest number.|Ten!"),
    (8, M, "We have ten fingers!|Five on this hand,|and five on this hand."),
    (8, M, "Your turn!|Hold up your ten fingers!"),
    (9, N, "Let's see.|Ten fingers!|Wiggle, wiggle!"),
    (9, N, "Now, let's play a game!|Bunny is making pancakes."),
    (9, M, "Count them as they land!"),
    (10, N, "One,|two,|three,|four,|five,|six,|seven,|eight,|nine,|ten!"),
    (10, M, "Ten pancakes!|What a tall stack!"),
    (10, N, "Hooray!"),
    (11, N, "Let's remember!"),
    (11, N, "Six,|seven,|eight,|nine,|ten!"),
    (11, M, "Cupcakes,|strawberries,|cookies,|cups,|and pancakes!"),
    (12, N, "Bunny waves goodbye too."),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so the French version can swap them)
TXT = dict(
    title="6, 7, 8, 9, 10!", count5_t="Count to 5", keep="Let's keep going!", onemore="one more!",
    nums=["six", "seven", "eight", "nine", "ten"],
    six_t="Six", seven_t="Seven", eight_t="Eight", nine_t="Nine", ten_t="Ten",
    yourturn="Your Turn!", howmany="How many?", great="Great job!", yummy="Mmm!", after="9 comes after 8",
    hands=["five", "five"], fingers="Hold up 10 fingers!", tenf="10 fingers!", wiggle="wiggle, wiggle!",
    game_t="Pancake Game", count_land="Count them!", tall="What a tall stack!", hooray="Hooray!",
    rem_t="Let's Remember!", bye_t="Bye-Bye, Friends!",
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
NCOL = {6: "#E8504A", 7: "#F28A2E", 8: "#3FA34D", 9: "#3D8BD9", 10: "#8E6BD1"}
SMALLCOL = ["#E8504A", "#F28A2E", "#E8B317", "#3FA34D", "#3D8BD9"]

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

def dim(ctx, a=0.35):
    ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()

# ---------------- layout ----------------
MX, MS = 160, 0.7
BX, BS = 905, 0.52
NUM_X, NUM_Y = 540, 860          # the big running number (baseline)
WORD_Y = 960                     # number word under it
TABLE_TOP, TABLE_FRONT = 1140, 1262
ROW_BACK, ROW_FRONT = 1165, 1255  # object bottoms on the table
COLS5 = [356 + i * 92 for i in range(5)]

def mattw(ctx, T, t, mo, x=None, s=None, ground=GROUND, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, ground, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

# ---------------- the kitchen ----------------
def kitchen(ctx, T, evening=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc("#FFF4E3")[:3]); g.add_color_stop_rgb(1, *hexc("#FFE2C2")[:3])
    ctx.set_source(g); ctx.paint()
    # soft wallpaper stripes and dots
    for i in range(12):
        ctx.new_path(); ctx.rectangle(i * 95 + 20, 0, 40, 1400); ctx.set_source_rgba(*hexc("#FFD9B0", 0.25)); ctx.fill()
    # window (right, behind Bunny) with a garden view
    wx, wy, ww, wh = 800, 985, 230, 175
    rrect(ctx, wx - 16, wy - 16, ww + 32, wh + 32, 26); fs(ctx, "#FFFFFF", "#C89A6A", 5)
    ctx.save(); rrect(ctx, wx, wy, ww, wh, 16); ctx.clip()
    sky = cairo.LinearGradient(0, wy, 0, wy + wh)
    top = mixc("#A8DBFA", "#F7B98A", evening); bot = mixc("#E9F7FF", "#FFE0B8", evening)
    sky.add_color_stop_rgb(0, *top); sky.add_color_stop_rgb(1, *bot); ctx.set_source(sky); ctx.paint()
    ctx.new_path(); ctx.arc(wx + 165, wy + 55 + 40 * evening, 30, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    cx = wx + (T * 8) % 300 - 60
    ctx.set_source_rgba(1, 1, 1, 0.9)
    for dx, dy, r in ((0, 0, 26), (28, -12, 32), (58, 0, 26)):
        ctx.new_path(); ctx.arc(cx + dx, wy + 70 + dy, r * 0.7, 0, 2 * pi); ctx.fill()
    ctx.new_path(); ctx.move_to(wx, wy + wh - 45); ctx.curve_to(wx + 80, wy + wh - 80, wx + 160, wy + wh - 60, wx + ww, wy + wh - 70)
    ctx.line_to(wx + ww, wy + wh); ctx.line_to(wx, wy + wh); ctx.close_path(); ctx.set_source_rgba(*hexc("#8FD08A")); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(*hexc("#C89A6A")); ctx.set_line_width(10)
    ctx.new_path(); ctx.move_to(wx + ww / 2, wy); ctx.line_to(wx + ww / 2, wy + wh); ctx.stroke()
    ctx.new_path(); ctx.move_to(wx, wy + wh / 2); ctx.line_to(wx + ww, wy + wh / 2); ctx.stroke()
    # little curtains
    for side in (0, 1):
        x0 = wx - 30 if side == 0 else wx + ww + 30
        d = 1 if side == 0 else -1
        ctx.new_path(); ctx.move_to(x0, wy - 30); ctx.line_to(x0 + d * 65, wy - 30)
        ctx.curve_to(x0 + d * 45, wy + 60, x0 + d * 25, wy + 110, x0 + d * 10, wy + 140); ctx.line_to(x0, wy + 140); ctx.close_path()
        fs(ctx, "#F6B8C6", "#D98AA0", 4)
    rrect(ctx, wx - 40, wy - 44, ww + 80, 22, 10); fs(ctx, "#C89A6A", "#9A6A40", 3)
    # sill with a small plant
    rrect(ctx, wx - 26, wy + wh + 12, ww + 52, 24, 8); fs(ctx, "#FFFFFF", "#C89A6A", 4)
    px, py = wx + 50, wy + wh + 12
    ctx.new_path(); ctx.move_to(px - 26, py - 44); ctx.line_to(px + 26, py - 44); ctx.line_to(px + 20, py); ctx.line_to(px - 20, py); ctx.close_path(); fs(ctx, "#E0742A", "#A8521E", 3)
    for a in (-0.6, 0.0, 0.6):
        ellipse(ctx, px + 26 * math.sin(a), py - 70, 13, 28, a); fs(ctx, "#5FBF6A", "#3E8F49", 3)
    # hanging hearts garland at top-right
    for i in range(5):
        x = 640 + i * 90; y = 150 + 22 * math.sin(i * 1.1)
        heart(ctx, x, y + 3 * math.sin(T * 1.5 + i), 18); ctx.set_source_rgba(*hexc(("#FFB3C6", "#FFD45A", "#9FD8FF")[i % 3], 0.85)); ctx.fill()
    # floor: wooden boards
    ctx.new_path(); ctx.rectangle(0, 1380, W, H - 1380); ctx.set_source_rgba(*hexc("#EBC999")); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1370, W, 22); ctx.set_source_rgba(*hexc("#FFFFFF")); ctx.fill()
    ctx.set_source_rgba(*hexc("#D9B07E")); ctx.set_line_width(4)
    for i, y in enumerate((1470, 1580, 1700, 1830)):
        ctx.new_path(); ctx.move_to(0, y); ctx.line_to(W, y); ctx.stroke()
        for j in range(4):
            x = (j * 300 + (i % 2) * 150) % W
            ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x, y + 100); ctx.stroke()
    # rug
    ellipse(ctx, 540, 1640, 470, 110); ctx.set_source_rgba(*hexc("#BFE3C8", 0.85)); ctx.fill()
    ellipse(ctx, 540, 1640, 400, 82); ctx.set_source_rgba(*hexc("#FFFFFF", 0.35)); ctx.set_line_width(8); ctx.stroke()
    if evening > 0:
        ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*hexc("#FFB37A", 0.12 * evening)); ctx.fill()

def mixc(c1, c2, p):
    a = hexc(c1); b = hexc(c2); return tuple(a[i] + (b[i] - a[i]) * p for i in range(3))

def table(ctx):
    for x in (320, 760):
        rrect(ctx, x - 16, TABLE_FRONT, 32, 1495 - TABLE_FRONT, 10); fs(ctx, "#B97F4A", "#7A4E2A", 4)
    ctx.new_path(); ctx.move_to(315, TABLE_TOP); ctx.line_to(765, TABLE_TOP); ctx.line_to(805, TABLE_FRONT); ctx.line_to(275, TABLE_FRONT); ctx.close_path()
    fs(ctx, "#E3AD72", "#7A4E2A", 4)
    rrect(ctx, 270, TABLE_FRONT - 4, 540, 34, 10); fs(ctx, "#C98C55", "#7A4E2A", 4)
    # a checked cloth runner
    ctx.save(); ctx.new_path(); ctx.move_to(470, TABLE_TOP); ctx.line_to(610, TABLE_TOP); ctx.line_to(625, TABLE_FRONT); ctx.line_to(455, TABLE_FRONT); ctx.close_path(); ctx.clip()
    for i in range(8):
        for j in range(5):
            if (i + j) % 2 == 0:
                ctx.new_path(); ctx.rectangle(450 + i * 22, TABLE_TOP + j * 25, 22, 25); ctx.set_source_rgba(*hexc("#F28C9B", 0.35)); ctx.fill()
    ctx.restore()

# ---------------- props (drawn with the bottom centre at 0,0) ----------------
def cupcake(c, col="#F6B8C6"):
    c.new_path(); c.move_to(-34, -46); c.line_to(34, -46); c.line_to(26, 0); c.line_to(-26, 0); c.close_path(); fs(c, "#7EC8E3", "#3D8BA9", 3)
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(4)
    for x in (-16, 0, 16):
        c.new_path(); c.move_to(x * 1.2, -44); c.line_to(x, -2); c.stroke()
    for dx, dy, r in ((-22, -54, 20), (22, -54, 20), (0, -58, 24), (-10, -76, 18), (10, -76, 18), (0, -92, 14)):
        c.new_path(); c.arc(dx, dy, r, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill()
    c.new_path(); c.arc(0, -108, 10, 0, 2 * pi); fs(c, "#E8504A", "#9A2E2A", 3)
    for i, (x, y) in enumerate(((-18, -62), (14, -70), (2, -84), (20, -55))):
        rrect(c, x - 5, y - 2, 10, 4, 2); c.set_source_rgba(*hexc(("#FFD45A", "#3D8BD9", "#3FA34D", "#FFFFFF")[i])); c.fill()

def strawberry(c):
    c.new_path(); c.move_to(0, 0)
    c.curve_to(-40, -20, -42, -70, -20, -80); c.curve_to(-8, -86, 8, -86, 20, -80); c.curve_to(42, -70, 40, -20, 0, 0); c.close_path()
    fs(c, "#E8504A", "#9A2E2A", 3)
    for x, y in ((-14, -60), (10, -64), (-4, -44), (16, -40), (-18, -34), (2, -22), (-2, -70)):
        ellipse(c, x, y, 2.5, 4); c.set_source_rgba(*hexc("#FFE38A")); c.fill()
    for a in (-0.9, -0.3, 0.3, 0.9):
        ellipse(c, 16 * math.sin(a), -86, 7, 15, a); fs(c, "#5FBF6A", "#3E8F49", 2)
    ellipse(c, -12, -64, 6, 10, 0.3); c.set_source_rgba(1, 1, 1, 0.35); c.fill()

def cookie(c):
    ellipse(c, 0, -34, 38, 34); fs(c, "#E3B072", "#9A6A40", 3)
    ellipse(c, 0, -34, 30, 26); c.set_source_rgba(*hexc("#EDC08A")); c.fill()
    for x, y in ((-14, -44), (10, -50), (16, -26), (-6, -22), (2, -36)):
        ellipse(c, x, y, 6, 5); c.set_source_rgba(*hexc("#6B4A3A")); c.fill()

def cup(c, col="#3D8BD9"):
    c.new_path(); c.arc(30, -42, 16, -pi / 2, pi / 2); c.set_source_rgba(*hexc("#4A3B35", 0.5)); c.set_line_width(12); c.stroke()
    c.new_path(); c.arc(30, -42, 16, -pi / 2, pi / 2); c.set_source_rgba(*hexc(col)); c.set_line_width(7); c.stroke()
    rrect(c, -32, -78, 64, 78, 16); fs(c, col, "#4A3B35", 3)
    ellipse(c, 0, -76, 30, 7); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    heart(c, 0, -42, 11); c.set_source_rgba(1, 1, 1, 0.85); c.fill()

def pancake(c, top=False):
    ellipse(c, 0, -12, 92, 22); fs(c, "#D9954A", "#9A6A40", 3)
    ellipse(c, 0, -18, 86, 16); c.set_source_rgba(*hexc("#F2C07A")); c.fill()
    if top:
        rrect(c, -18, -38, 36, 18, 5); fs(c, "#FFE38A", "#C9A45A", 2)

def plate(c):
    ellipse(c, 0, 0, 120, 24); fs(c, "#FFFFFF", "#9C8E86", 3)
    ellipse(c, 0, -3, 90, 15); c.set_source_rgba(*hexc("#EEF6FB")); c.fill()

def tray(c):
    rrect(c, -230, -10, 460, 22, 10); fs(c, "#C9CED6", "#7E8792", 3)

def bowl(c):
    c.new_path(); c.move_to(-240, -70); c.curve_to(-230, 10, 230, 10, 240, -70); c.close_path(); fs(c, "#FFFFFF", "#9C8E86", 4)
    c.new_path(); c.move_to(-200, -40); c.curve_to(-150, -10, 150, -10, 200, -40); c.set_source_rgba(*hexc("#3D8BD9", 0.5)); c.set_line_width(8); c.stroke()

def hand(c, n_up, wig=0.0, T=0.0, mirror=False):
    """An open hand, palm towards us, with n_up fingers raised (thumb last)."""
    LINE = "#8A5A3A"
    c.save()
    if mirror: c.scale(-1, 1)
    rrect(c, -40, -20, 80, 70, 20); fs(c, SKIN, LINE, 4)          # wrist
    fx = (-48, -24, 2, 28)
    for i in range(4):
        up = max(0.0, min(1.0, n_up - i))
        L = lerp(30, 105 - abs(i - 1.5) * 12, up)
        a = (0.12 * math.sin(T * 9 + i * 1.3) * wig) if up > 0.9 else 0
        c.save(); c.translate(fx[i] + 12, -120); c.rotate(a + (i - 1.5) * 0.06)
        rrect(c, -13, -L, 26, L + 30, 13); fs(c, SKIN, LINE, 4)
        ellipse(c, 0, -L + 10, 7, 6); c.set_source_rgba(*hexc("#F6D0B8")); c.fill()
        c.restore()
    up = max(0.0, min(1.0, n_up - 4))
    c.save(); c.translate(52, -60); c.rotate(lerp(-0.2, 0.75, up) + 0.1 * math.sin(T * 9) * wig * up)
    rrect(c, -14, -78, 28, 92, 14); fs(c, SKIN, LINE, 4); c.restore()
    rrect(c, -62, -150, 124, 150, 44); fs(c, SKIN, LINE, 4)        # palm
    c.set_source_rgba(*hexc(LINE, 0.25)); c.set_line_width(3)
    c.new_path(); c.arc(-10, -40, 30, pi * 1.1, pi * 1.6); c.stroke()
    c.restore()

PROPS = {"cupcake": lambda c, i: cupcake(c, ("#F6B8C6", "#FFE38A", "#BFE3C8", "#C8B8F2", "#FFC9A0", "#9FD8FF")[i % 6]),
         "strawberry": lambda c, i: strawberry(c),
         "cookie": lambda c, i: cookie(c),
         "cup": lambda c, i: cup(c, ("#E8504A", "#F28A2E", "#E8B317", "#3FA34D", "#3D8BD9", "#8E6BD1", "#D9517C", "#1E9C8F", "#F28C9B")[i % 9])}

def slot(i, n):
    """Position of object i (0-based) when there are n on the table: five at the back, the rest in front."""
    if i < 5:
        return COLS5[i], ROW_BACK
    m = n - 5
    xs = [540 + (j - (m - 1) / 2) * 92 for j in range(m)]
    return xs[i - 5], ROW_FRONT

def objects(ctx, kind, n, t, T, appear, counted, glow_on=True, extra_from=None):
    """Draw n objects. appear[i] = time it pops in; counted[i] = time it is counted (hop + glow)."""
    for i in range(n):
        x, y = slot(i, n)
        a = appear[i] if i < len(appear) else 0.0
        if extra_from is not None and i == n - 1 and a > 0:
            # the "one more" slides in from Bunny's side
            p = ease_out(seq(t, a, 0.9))
            if p <= 0: continue
            x = lerp(BX - 60, x, p); y = y - 120 * math.sin(p * pi)
            k = 1.0
        else:
            k = kfrom(t, a, 0.45)
            if k <= 0: continue
        cm = counted[i] if i < len(counted) else None
        h = 0.0; on = 0.0
        if cm is not None and t >= cm - 0.05:
            h = 16 * math.sin(min(1, (t - cm + 0.05) / 0.4) * pi) if t < cm + 0.35 else 0.0
            on = 1.0
        if glow_on and on:
            glow(ctx, x, y - 45, 58, 0.55, T)
        draw_at(ctx, x, y - h, lambda c, i=i: PROPS[kind](c, i), 0.55 + 0.45 * ease_out(k), min(1, k * 1.6))

def count_now(t, ms):
    return sum(1 for m in ms if t >= m - 0.05)

def big_number(ctx, n, t, ms, col=None, y=NUM_Y, size=200, alpha=1.0):
    """The running number in the middle; it pops on each count."""
    if n <= 0 or alpha <= 0: return
    last = max([m for m in ms if t >= m - 0.05], default=-9)
    p = 1 + 0.18 * math.sin(min(1, (t - last + 0.05) / 0.45) * pi) if t < last + 0.4 else 1.0
    col = col or NCOL.get(n, SMALLCOL[(n - 1) % 5])
    ctx.save(); ctx.translate(NUM_X, y - size * 0.35); ctx.scale(p, p)
    ctx.push_group()
    ctx.new_path(); ctx.arc(0, 0, size * 0.62, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.stroke()
    text(ctx, str(n), 0, size * 0.35, size, col)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha); ctx.restore()

def number_word(ctx, n, t, t0, t1=1e9):
    if n < 6: return
    pill(ctx, NUM_X, WORD_Y + 10, TXT["nums"][n - 6], NCOL[n], kfrom(t, t0, 0.4) * (1 - ramp(t, t1 - 0.3, t1)), 52)

def digit_tile(c, n, col, w=150, h=180):
    rrect(c, -w / 2, -h / 2, w, h, 30); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(8); c.stroke()
    fit_text(c, str(n), 0, 45, 130, w - 24, col)

CONF = [(np.random.default_rng(11).uniform(60, 1020, 26)), np.random.default_rng(12).uniform(0, 1, 26)]
def confetti(ctx, t, a=1.0):
    for i in range(26):
        x = CONF[0][i] + 30 * math.sin(t * 1.5 + i)
        y = -40 + ((t * 170 + CONF[1][i] * 1700) % 1500) + 150
        if 400 < y < 620 and 80 < x < 1000:  # keep the caption area clean
            continue
        ctx.save(); ctx.translate(x, y); ctx.rotate(t * 2 + i)
        rrect(ctx, -11, -5, 22, 10, 4); ctx.set_source_rgba(*hexc(SMALLCOL[i % 5], 0.85 * a)); ctx.fill(); ctx.restore()

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    if s == 1:
        # hook: bright digits 6..10 bounce in under the title with confetti
        kitchen(ctx, T)
        table(ctx)
        confetti(ctx, T, ramp(t, 0.0, 0.5))
        title(ctx, TXT["title"], t, PURP)
        m1 = marks(sc, 1)
        xs = (215, 378, 540, 702, 865)
        for i, n in enumerate(range(6, 11)):
            k = kfrom(t, 0.1 + i * 0.22, 0.5)
            y = 860 + 14 * math.sin(T * 2.2 + i)
            pp = 1.0 + 0.15 * (beat(t, [m1[0] + 1.0], 0.6) if n == 6 else 0) + 0.15 * (beat(t, [m1[1] + 1.2], 0.6) if n == 10 else 0)
            pop(ctx, xs[i], y, k, 0.92 * pp, lambda c, n=n: digit_tile(c, n, NCOL[n]))
            burst(ctx, xs[i], y, bk(t, 0.1 + i * 0.22, 0.7), NCOL[n], 120)
        # five cupcakes already on the table, a sixth waiting
        for i in range(6):
            x = 360 + i * 72
            draw_at(ctx, x, 1180 + (i % 2) * 70, lambda c, i=i: PROPS["cupcake"](c, i), 0.8, kfrom(t, 0.6 + i * 0.12, 0.4))
        bk_ = L[2]["start"]
        bxx = lerp(1250, BX, ease_out((t - bk_) / 1.0)) if t > bk_ else 1300
        mattw(ctx, T, t, mo, wave_on=1.0 - 0.6 * ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.7), look=0.3)
        bunny(ctx, bxx, GROUND, BS, T, hop=hop_at(t, bk_, 22, 1.4), wave=(1.2 + 0.3 * math.sin(T * 6)) if t > bk_ + 1.0 else None)
    elif s == 2:
        kitchen(ctx, T)
        table(ctx)
        title(ctx, TXT["count5_t"], t, ORNG)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        out = ramp(t, m2[0] + 0.2, m2[0] + 0.8)
        xs = [290 + i * 125 for i in range(5)]
        for i in range(5):
            k = kfrom(t, m1[i] - 0.05, 0.4)
            def d(c, i=i):
                star(c, 0, 0, 72); fs(c, SMALLCOL[i], "#4A3B35", 4)
                text(c, str(i + 1), 0, 22, 62, "#FFFFFF")
            pop(ctx, xs[i], lerp(900, 790, out), k, lerp(1.0, 0.8, out) * (1 + 0.12 * beat(t, [m1[i]], 0.45)), d)
            burst(ctx, xs[i], 900, bk(t, m1[i], 0.6), SMALLCOL[i], 90)
        pill(ctx, 540, 1060, TXT["keep"], PURP, kfrom(t, m2[0], 0.4), 56)
        # ghost tiles 6..10 waiting their turn
        for j, n in enumerate(range(6, 11)):
            kk = kfrom(t, m2[0] + 0.9 + j * 0.25, 0.4)
            pop(ctx, 290 + j * 125, 960, kk * 0.8, 0.55, lambda c, n=n: digit_tile(c, n, NCOL[n]), alpha=0.75)
        mattw(ctx, T, t, mo, right=0.25 + 1.8 * ramp(t, m1[0] - 0.3, m1[0]) * (1 - ramp(t, m1[4] + 0.6, m1[4] + 1.0)), hop=hop_at(t, m1[4], 12, 0.8), look=0.3)
        bunny(ctx, BX, GROUND, BS, T, hop=6 * beat(t, m1, 0.45) + hop_at(t, m2[0] + 0.9, 16, 1.4))
    elif s == 3:
        kitchen(ctx, T)
        table(ctx)
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        title2(ctx, t, TXT["six_t"], NCOL[6], TXT["six_t"], NCOL[6], 999)
        draw_at(ctx, 540, ROW_BACK + 8, tray, 1.0, kfrom(t, m0[1] - 0.1, 0.4))
        appear = [m0[1] + i * 0.15 for i in range(5)] + [m1[0] + 0.2]
        counted = m2[1:7]
        objects(ctx, "cupcake", 6, t, T, appear, counted, extra_from=True)
        n = count_now(t, counted)
        if t < counted[0] - 0.05 and t > m1[1]:
            big_number(ctx, 6, t, [m1[1]], NCOL[6])
        else:
            big_number(ctx, n, t, counted)
        pill(ctx, 540, WORD_Y + 10, TXT["onemore"], ORNG, kfrom(t, m1[0] + 0.4, 0.4) * (1 - ramp(t, m1[1] - 0.2, m1[1])), 52)
        number_word(ctx, 6, t, m1[1], counted[0])
        if n == 6: number_word(ctx, 6, t, counted[5])
        if t > counted[5]: sparkles(ctx, T, T0 + counted[5], 540, 1150, 260, n=8)
        point = ramp(t, m2[0], m2[0] + 0.3)
        mattw(ctx, T, t, mo, right=0.25 + 1.6 * point, hop=hop_at(t, counted[5], 14, 1.2), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m1[0], 12, 1.0) + hop_at(t, counted[5], 16, 1.2), wave=(1.4 + 0.3 * math.sin(T * 4)) if m1[0] < t < m1[0] + 1.2 else None)
    elif s in (4, 5):
        kitchen(ctx, T)
        table(ctx)
        draw_at(ctx, 540, ROW_FRONT + 16, lambda c: (c.scale(1.0, 2.3), bowl(c)), 1.0, 1.0 if s == 5 else kfrom(t, L[0]["start"] + 0.3, 0.5))
        if s == 4:
            m1 = marks(sc, 1); m2 = marks(sc, 2)
            title2(ctx, t, TXT["seven_t"], NCOL[7], TXT["yourturn"], YT, L[2]["start"])
            appear = [L[0]["start"] + 0.6 + i * 0.15 for i in range(6)] + [m1[1] + 0.1]
            objects(ctx, "strawberry", 7, t, T, appear, [], extra_from=True)
            big_number(ctx, 6, t, [m1[0]], NCOL[6], alpha=kfrom(t, m1[0], 0.4) * (1 - ramp(t, m1[1], m1[1] + 0.3)))
            pill(ctx, 540, WORD_Y + 10, TXT["onemore"], ORNG, kfrom(t, m1[1] + 0.3, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 52)
            pill(ctx, 540, WORD_Y + 10, TXT["howmany"], YT, kfrom(t, m2[1], 0.4), 56)
            ear_cue(ctx, 540, 820, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
            point = ramp(t, m2[2], m2[2] + 0.3)
            mattw(ctx, T, t, mo, right=0.25 + 1.6 * point, look=0.4)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[0]["start"], 14, 1.2), wave=(1.4 + 0.3 * math.sin(T * 4)) if m1[1] < t < m1[1] + 1.2 else None)
        else:
            m0 = marks(sc, 0)
            title(ctx, TXT["seven_t"], t + 1.0, NCOL[7])
            counted = [m0[1]] * 6 + [m0[2]]
            objects(ctx, "strawberry", 7, t, T, [0.0] * 7, counted)
            n = count_now(t, counted)
            big_number(ctx, n, t, counted)
            if n == 7: number_word(ctx, 7, t, m0[2], m0[4])
            pill(ctx, 540, WORD_Y + 10, TXT["great"], GREEN, kfrom(t, m0[4], 0.4), 58)
            if t > m0[3]:
                floating_hearts(ctx, T, T0 + m0[3], 540, 1150, n=5); sparkles(ctx, T, T0 + m0[2], 540, 1150, 260, n=8)
            cheer = ramp(t, m0[4], m0[4] + 0.4)
            mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer + 0.3 * beat(t, counted, 0.4) * (1 - cheer), hop=hop_at(t, m0[4], 14, 1.4), look=0.4)
            bunny(ctx, BX, GROUND, BS, T, hop=5 * beat(t, counted, 0.4) + hop_at(t, m0[4], 16, 1.4), wave=2.2 if cheer > 0.5 else None)
    elif s == 6:
        kitchen(ctx, T)
        table(ctx)
        m1 = marks(sc, 1)
        title(ctx, TXT["eight_t"], t, NCOL[8])
        appear = [L[0]["start"] + 0.5 + i * 0.18 for i in range(8)]
        counted = [m1[0]] * 5 + m1[1:4]
        objects(ctx, "cookie", 8, t, T, appear, counted)
        # warm little wisps over the cookies
        w0 = L[0]["start"] + 1.2
        if w0 - 0.3 < t < m1[0] + 0.3:
            a = ramp(t, w0 - 0.3, w0) * (1 - ramp(t, m1[0] - 0.3, m1[0] + 0.3))
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(7)
            for j, x in enumerate((420, 540, 660)):
                ctx.new_path()
                for q in range(12):
                    yy = 1050 - q * 10 - (T * 30 % 20); xx = x + 12 * math.sin(q * 0.6 + T * 3 + j)
                    (ctx.move_to if q == 0 else ctx.line_to)(xx, yy)
                ctx.set_source_rgba(1, 1, 1, 0.75 * a); ctx.stroke()
            pill(ctx, 540, WORD_Y + 10, TXT["yummy"], ORNG, a, 54)
        n = count_now(t, counted)
        big_number(ctx, n, t, counted)
        if n == 8:
            number_word(ctx, 8, t, counted[7])
            sparkles(ctx, T, T0 + counted[7], 540, 1150, 260, n=8)
        count_arm = ramp(t, counted[0] - 0.3, counted[0]) * (1 - ramp(t, counted[7] + 0.6, counted[7] + 1.0))
        mattw(ctx, T, t, mo, right=0.25 + 1.5 * count_arm + 0.15 * beat(t, counted, 0.4), hop=hop_at(t, counted[7], 12, 1.0), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=4 * beat(t, counted, 0.4), wave=(2.0 + 0.3 * math.sin(T * 5)) if t > L[2]["start"] else None)
    elif s == 7:
        kitchen(ctx, T)
        table(ctx)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        title(ctx, TXT["nine_t"], t, NCOL[9])
        appear = [L[0]["start"] + 0.5 + i * 0.2 for i in range(9)]
        counted = [m1[1]] * 5 + m1[2:6]
        objects(ctx, "cup", 9, t, T, appear, counted)
        n = count_now(t, counted)
        big_number(ctx, n, t, counted)
        if n == 9:
            number_word(ctx, 9, t, counted[8], m2[1])
            pill(ctx, 540, WORD_Y + 10, TXT["after"], NCOL[9], kfrom(t, m2[1], 0.4), 50)
            sparkles(ctx, T, T0 + counted[8], 540, 1150, 260, n=8)
        mattw(ctx, T, t, mo, right=0.25 + 0.2 * beat(t, counted, 0.4), hop=hop_at(t, m2[0], 12, 1.0), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[0]["start"], 14, 1.2) + 4 * beat(t, counted, 0.4), wave=(1.3 + 0.3 * math.sin(T * 5)) if L[0]["start"] + 0.3 < t < L[0]["start"] + 1.8 else None)
    elif s in (8, 9):
        kitchen(ctx, T)
        if s == 8:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
            title2(ctx, t, TXT["ten_t"], NCOL[10], TXT["yourturn"], YT, L[2]["start"])
            k10 = kfrom(t, m0[1] - 0.05, 0.5)
            big_number(ctx, 10, t, [m0[1]], NCOL[10], y=860, size=200, alpha=k10)
            burst(ctx, NUM_X, 790, bk(t, m0[1], 0.7), NCOL[10], 180)
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], NUM_X, 800, 220, n=8)
            hk = kfrom(t, L[1]["start"] - 0.2, 0.5)
            nl = 5 * ramp(t, m1[1] - 0.1, m1[1] + 0.9)
            nr = 5 * ramp(t, m1[2] - 0.1, m1[2] + 0.9)
            draw_at(ctx, 420, 1290, lambda c: hand(c, nl, 0, T, mirror=True), 0.95, hk)
            draw_at(ctx, 660, 1290, lambda c: hand(c, nr, 0, T), 0.95, hk)
            for x, mk, j in ((420, m1[1], 0), (660, m1[2], 1)):
                pill(ctx, x, 1372, TXT["hands"][j], (ORNG, BLUE)[j], kfrom(t, mk + 0.2, 0.4), 44)
            pill(ctx, 540, WORD_Y + 10, TXT["fingers"], YT, kfrom(t, m2[1], 0.4), 50)
            ear_cue(ctx, 860, 830, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
            up = ramp(t, m2[1] - 0.2, m2[1] + 0.2)
            mattw(ctx, T, t, mo, left=0.25 + 2.3 * up, right=0.25 + 2.3 * up + 0.1 * math.sin(T * 6) * up, look=0.3)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 14, 1.2), wave=(2.4 + 0.2 * math.sin(T * 6)) if t > lend(sc, 2) else None)
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
            g_on = ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.3)
            title2(ctx, t, TXT["ten_t"], NCOL[10], TXT["game_t"], ORNG, L[1]["start"])
            hands_a = 1 - g_on
            wig = ramp(t, m0[2] - 0.2, m0[2]) * (1 - ramp(t, lend(sc, 0) + 0.3, lend(sc, 0) + 0.6))
            big_number(ctx, 10, t, [m0[1]], NCOL[10], y=860, size=200, alpha=hands_a)
            draw_at(ctx, 420, 1290, lambda c: hand(c, 5, wig, T, mirror=True), 0.95, hands_a)
            draw_at(ctx, 660, 1290, lambda c: hand(c, 5, wig, T), 0.95, hands_a)
            pill(ctx, 540, WORD_Y + 10, TXT["tenf"], GREEN, kfrom(t, m0[1], 0.4) * (1 - ramp(t, m0[2] - 0.2, m0[2])), 58)
            pill(ctx, 540, WORD_Y + 10, TXT["wiggle"], ORNG, kfrom(t, m0[2], 0.4) * (1 - ramp(t, L[1]["start"] - 0.3, L[1]["start"])), 54)
            if m0[1] < t < L[1]["start"] + 0.5:
                floating_hearts(ctx, T, T0 + m0[1], 540, 1150, n=5)
            # the game is set up: a table, a plate and Bunny's pan
            fade = g_on
            if fade > 0:
                ctx.push_group(); table(ctx); draw_at(ctx, 540, 1205, plate, 1.0, 1.0)
                ctx.pop_group_to_source(); ctx.paint_with_alpha(fade)
                pill(ctx, 540, WORD_Y - 120, TXT["count_land"], ORNG, kfrom(t, L[2]["start"] + 0.3, 0.4), 54)
            mattw(ctx, T, t, mo, left=0.25 + 2.3 * hands_a, right=0.25 + 2.3 * hands_a + 0.25 * wig, hop=hop_at(t, m0[1], 12, 1.2), look=0.3)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 14, 1.2) + hop_at(t, m1[1], 10, 1.0), wave=(1.6 + 0.3 * math.sin(T * 4)) if t > m1[1] else None)
            if t > m1[1]:
                draw_at(ctx, BX - 95, 1270 + 4 * math.sin(T * 3), lambda c: pan(c), 0.9, kfrom(t, m1[1], 0.5))
    elif s == 10:
        kitchen(ctx, T)
        table(ctx)
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        title(ctx, TXT["game_t"], t + 1.0, ORNG)
        draw_at(ctx, 540, 1205, plate, 1.0, 1.0)
        counted = m0
        for i in range(10):
            land = counted[i]
            if t < land - 0.55: continue
            p = ease(seq(t, land - 0.55, 0.5))
            sx, sy = BX - 95, 1240
            ex, ey = 540, 1200 - i * 24
            x = lerp(sx, ex, p); y = lerp(sy, ey, p) - 260 * math.sin(p * pi)
            sq = 1 - 0.15 * max(0, 1 - abs(t - land) / 0.15) if t >= land - 0.05 else 1.0
            draw_at(ctx, x, y, lambda c, i=i: (c.scale(1 / sq, sq), pancake(c, top=(i == 9))), 1.0, 1.0)
        n = count_now(t, counted)
        big_number(ctx, n, t, counted, y=850, size=190)
        if n == 10: number_word(ctx, 10, t, counted[9], m1[1])
        pill(ctx, 540, 1345, TXT["tall"], NCOL[10], kfrom(t, m1[1], 0.4) * (1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"])), 52)
        pill(ctx, 540, 1345, TXT["hooray"], PINK, kfrom(t, L[2]["start"], 0.4), 60)
        if t > counted[9]:
            sparkles(ctx, T, T0 + counted[9], 540, 1000, 260, n=8)
        if t > L[2]["start"]:
            floating_hearts(ctx, T, T0 + L[2]["start"], 540, 1150, n=6, life=3.2)
        flip = beat(t, [c_ - 0.45 for c_ in counted], 0.4)
        mattw(ctx, T, t, mo, right=0.25 + 0.3 * beat(t, counted, 0.4), left=0.25 + 2.0 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), hop=hop_at(t, L[2]["start"], 16, 1.6), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, wave=1.0 + 0.9 * flip if t < counted[9] + 0.3 else 2.2, hop=hop_at(t, L[2]["start"], 18, 1.6))
        if t < counted[9] + 0.6:
            draw_at(ctx, BX - 95, 1270 - 18 * flip, lambda c: pan(c), 0.9, 1.0, rot=-0.25 * flip)
    elif s == 11:
        kitchen(ctx, T)
        dim(ctx, 0.35)
        title(ctx, TXT["rem_t"], t, GREEN)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        xs = (190, 360, 530, 700, 870)
        icons = [lambda c: cupcake(c, "#F6B8C6"), strawberry, cookie, lambda c: cup(c, "#3D8BD9"),
                 lambda c: (pancake(c), c.translate(0, -24), pancake(c, top=True))]
        for i, n in enumerate(range(6, 11)):
            k = kfrom(t, m1[i] - 0.1, 0.45); ik = kfrom(t, m2[i] - 0.1, 0.45)
            on = (m2[i] - 0.1 < t < (m2[i + 1] - 0.1 if i < 4 else lend(sc, 2) + 0.3))
            if on: glow(ctx, xs[i], 850, 120, 0.7, T)
            def d(c, i=i, n=n, ik=ik):
                w, h = 150, 300
                rrect(c, -w / 2, -h / 2, w, h, 28); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
                c.set_source_rgba(*hexc(NCOL[n])); c.set_line_width(8); c.stroke()
                fit_text(c, str(n), 0, -20, 120, w - 24, NCOL[n])
                if ik > 0:
                    c.save(); c.translate(0, 120); s_ = (0.55 + 0.45 * ease_out(ik)) * (0.62 if i == 4 else 0.85); c.scale(s_, s_)
                    c.push_group(); icons[i](c); c.pop_group_to_source(); c.paint_with_alpha(min(1, ik * 1.6)); c.restore()
            pp = 1 + 0.1 * beat(t, [m1[i], m2[i]], 0.5)
            pop(ctx, xs[i], 850, k, pp, d)
            burst(ctx, xs[i], 850, bk(t, m1[i], 0.6), NCOL[n], 120)
        pill(ctx, 540, 1110, "6  7  8  9  10", PURP, kfrom(t, lend(sc, 1) + 0.1, 0.4) * (1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"])), 56)
        mattw(ctx, T, t, mo, x=125, s=0.5, ground=GROUND + 40, right=0.25 + 0.3 * beat(t, m2, 0.5), hop=4 * beat(t, m1, 0.45))
        bunny(ctx, 940, GROUND + 40, 0.4, T, hop=4 * beat(t, m1, 0.5), wave=(1.2 + 0.4 * math.sin(T * 7)) if t > lend(sc, 2) else None)
    elif s == 12:
        m0 = marks(sc, 0)
        kitchen(ctx, T, evening=ramp(t, 0, 6) * 0.6)
        table(ctx)
        title2(ctx, t, TXT["title"], PURP, TXT["bye_t"], ORNG, L[1]["start"])
        draw_at(ctx, 540, 1205, plate, 1.0, 1.0)
        for i in range(10):
            draw_at(ctx, 540, 1200 - i * 24, lambda c, i=i: pancake(c, top=(i == 9)), 1.0, 1.0)
        xs = (215, 378, 540, 702, 865)
        for i, n in enumerate(range(6, 11)):
            y = 820 + 16 * math.sin(T * 1.8 + i * 1.2)
            draw_at(ctx, xs[i], y, lambda c, n=n: digit_tile(c, n, NCOL[n]), 0.7, 1.0, rot=0.08 * math.sin(T * 1.4 + i))
        on = ramp(t, 0.2, 0.7)
        mattw(ctx, T, t, mo, wave_on=on, look=0.3)
        bunny(ctx, BX, GROUND, BS, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        if t > L[1]["start"]:
            floating_hearts(ctx, T, T0 + L[1]["start"], 540, 1050, n=5, life=3.5)
    caption(ctx, sc, t)

def pan(c):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(60, -10); c.line_to(150, -30); c.set_source_rgba(*hexc("#4A3B35", 0.6)); c.set_line_width(22); c.stroke()
    c.new_path(); c.move_to(60, -10); c.line_to(150, -30); c.set_source_rgba(*hexc("#8A6A4A")); c.set_line_width(16); c.stroke()
    ellipse(c, 0, 0, 80, 22); fs(c, "#5A6470", "#2E343A", 4)
    ellipse(c, 0, -4, 66, 14); c.set_source_rgba(*hexc("#7E8792")); c.fill()
