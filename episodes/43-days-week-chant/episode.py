"""Episode 43: Days of the Week Chant — an original spoken chant with a move for every day,
on a windy kite hill by the sea. Seven kites, one for each day."""
from lib import *

TITLE = "Days of the Week Chant"
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format (43 mod 4 = 3): an original rhythmic chant with actions to copy
# (clap, tap, wave, touch the sky, jump, march, hug). Setting: a kite hill by the sea.
# Your-turn moments end scenes 6, 8 and 10; the answer opens the next scene.
N, M = "af_heart", "am_michael"   # narrator, Matt
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, let's learn the days of the week!"),
    (1, N, "Seven kites for seven days!"),
    (2, M, "A week has seven days.|Let's count the kites!"),
    (2, N, "One,|two,|three,|four,|five,|six,|seven!"),
    (3, M, "Let's say a chant!|Every day has a move."),
    (3, N, "Stand up and copy Matt.|Ready?|Let's go!"),
    (4, N, "The first day is Monday."),
    (4, M, "Monday,|Monday,|clap,|clap,|clap!"),
    (4, N, "Next comes Tuesday."),
    (4, M, "Tuesday,|Tuesday,|tap,|tap,|tap!"),
    (5, N, "Then comes Wednesday."),
    (5, M, "Wednesday,|Wednesday,|wave up high!"),
    (5, N, "Then comes Thursday."),
    (5, M, "Thursday,|Thursday,|touch the sky!"),
    (6, N, "Thursday is done.|What day comes next?"),
    (6, M, "Can you say it?"),
    (7, N, "Let's see.|Friday!|Great job!"),
    (7, M, "Friday,|Friday,|jump,|jump,|jump!"),
    (7, N, "Then comes Saturday."),
    (7, M, "Saturday,|Saturday,|march,|march,|march!"),
    (8, N, "Saturday is done.|What day comes after Saturday?"),
    (8, M, "Your turn!"),
    (9, N, "Let's see.|Sunday!|Well done!"),
    (9, M, "Sunday,|Sunday,|hug and rest."),
    (9, N, "Seven days,|and then the week starts again!"),
    (10, N, "Oh! The wind blew one kite away!|Which day is missing?"),
    (10, M, "Look carefully."),
    (11, N, "It's Wednesday!|You found it!"),
    (11, M, "Come back, Wednesday kite!|Now all seven kites fly together!"),
    (12, N, "Let's remember!"),
    (12, M, "Say them with me!"),
    (12, N, "Monday.|Tuesday.|Wednesday.|Thursday.|Friday.|Saturday.|Sunday."),
    (13, N, "Day by day,|the week goes round and round."),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so a translation only swaps TXT)
TXT = dict(
    title="Days of the Week!", kites7="7 kites, 7 days!",
    count_t="7 Days in a Week", count=["1", "2", "3", "4", "5", "6", "7"], seven="7 days!", great="Great counting!",
    chant_t="Chant Time!", copy="Copy Matt!", ready="Ready? Let's go!",
    short=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    days=["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
    moves=["clap!", "tap!", "wave!", "touch the sky!", "jump!", "march!", "hug & rest"],
    next_t="What Day Is Next?", yourturn="Your Turn!", greatjob="Great job!", welldone="Well done!",
    again="The week starts again!",
    miss_t="What's Missing?", look="Look carefully!", found="You found it!", all7="All 7 kites!",
    rem_t="Let's Remember!", week7="7 days in a week", sayit="Say them with me!",
    bye_t="Bye-Bye, Friends!", round="Round and round!",
)

DAYC = ["#E8504A", "#F28A2E", "#F2C230", "#4DB35E", "#3D8BD9", "#8E6BD1", "#E86A9E"]   # kite colours
DAYT = ["#D9443E", "#E0742A", "#C99A0E", "#3FA34D", "#2F78C4", "#7E5BC4", "#D9517C"]   # text colours
TEAL, PINK, PURP, ORNG, GOLD, BLUE, GREEN = "#1E9C8F", "#D9517C", "#8E6BD1", "#E0742A", "#E8A317", "#2F78C4", "#3FA34D"
YT = PINK   # your turn
MOVES = ["clap", "tap", "wave", "sky", "jump", "march", "hug"]

MX, MS = 270, 0.75
BX, BS = 800, 0.56
PEG = (540, 1335)        # where the kite strings meet the hill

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

def beat(t, ms, d=0.5):
    v = 0.0
    for m in ms:
        if m - 0.15 <= t <= m - 0.15 + d:
            v = max(v, math.sin((t - (m - 0.15)) / d * pi))
    return v

def fit_text(ctx, s, x, y, size, maxw, col):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    if w > maxw: size = size * maxw / w
    text(ctx, s, x, y, size, col)

def word_pill(ctx, w, col, size=58, maxw=760):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    tw = min(ctx.text_extents(w).x_advance, maxw)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, maxw, col)

def pill(ctx, x, y, w, col, k, size=58, maxw=760):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size, maxw); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def pills(ctx, t, items, y=960, size=62, x=540):
    """items: (label, color, t_in, t_out) shown one after another in the same spot."""
    for lab, col, a, b in items:
        pill(ctx, x, y, lab, col, kfrom(t, a, 0.4) * (1 - ramp(t, b - 0.25, b)), size)

def glow(ctx, x, y, r, k, T, col="#FFE066"):
    if k <= 0: return
    for rr, al in ((1.0, 0.22), (0.72, 0.32)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(T * 5)), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col, al * k)); ctx.fill()

def titles(ctx, t, items):
    """items: (label, color, t_on); each title replaces the one before it."""
    for i, (lab, col, a) in enumerate(items):
        b = items[i + 1][2] if i + 1 < len(items) else 1e9
        if not (a <= t < b): continue
        ctx.push_group(); title(ctx, lab, (t - a + 0.1) if a > 0 else 5.0, col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, b - 0.4, b))

def burst(ctx, x, y, k, col="#FFD45A", r=70):
    if k <= 0 or k >= 1: return
    for i in range(8):
        a = i * pi / 4 + 0.2
        r0 = r * (0.4 + 0.9 * ease_out(k)); r1 = r0 + 34 * (1 - k)
        ctx.new_path(); ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a))
        ctx.set_source_rgba(*hexc(col, 1 - k)); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def sparkles(ctx, T, t0, cx, cy, spread=150, n=6, life=2.4):
    if T < t0: return
    for i in range(n):
        tt = T - t0 - i * 0.15
        if tt < 0 or tt > life: continue
        p = tt / life
        a = i * 2 * pi / n + 0.3
        r = spread * (0.3 + 0.7 * ease_out(p))
        star(ctx, cx + r * math.cos(a), cy + r * math.sin(a) - 40 * p, 18 * (1 - p * 0.5), T * 2)
        ctx.set_source_rgba(*hexc(("#FFD45A", "#FFFFFF", "#FFB3C6")[i % 3], math.sin(p * pi))); ctx.fill()

# ---------------- the kite hill by the sea ----------------
HILLFLOWERS = [(int(x), int(y)) for x, y in zip(np.random.default_rng(43).uniform(30, 1050, 22), np.random.default_rng(44).uniform(1580, 1880, 22))]
def kite_hill(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, 1220)
    g.add_color_stop_rgb(0, *hexc("#A9DDFB")[:3]); g.add_color_stop_rgb(0.7, *hexc("#DDF1FB")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF0D9")[:3])
    ctx.set_source(g); ctx.paint()
    # soft sun (no face)
    for r, a in ((190, 0.10), (140, 0.18)):
        ctx.new_path(); ctx.arc(930, 360, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(930, 360, 90, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    # clouds drifting
    for x0, y, s, sp in ((120, 560, 0.9, 7), (760, 470, 0.7, 5), (460, 1040, 0.6, 6), (980, 1000, 0.8, 4)):
        x = (x0 + T * sp) % 1500 - 200
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # sea
    ctx.new_path(); ctx.rectangle(0, 1170, W, 200); ctx.set_source_rgba(*hexc("#7CC7E8")); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1170, W, 14); ctx.set_source_rgba(*hexc("#A8DDF2")); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(5)
    for i in range(9):
        x = (i * 140 + T * 12) % 1260 - 90; y = 1205 + (i % 3) * 30
        ctx.new_path(); ctx.arc(x, y, 18, pi * 1.15, pi * 1.85); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.stroke()
    # little sailboat far away
    bx = (120 + T * 9) % 1300 - 110; by = 1222 + math.sin(T * 1.5) * 3
    ctx.new_path(); ctx.move_to(bx - 38, by); ctx.line_to(bx + 38, by); ctx.line_to(bx + 26, by + 16); ctx.line_to(bx - 26, by + 16); ctx.close_path()
    ctx.set_source_rgba(*hexc("#C9774A")); ctx.fill()
    ctx.new_path(); ctx.move_to(bx, by - 4); ctx.line_to(bx, by - 62); ctx.line_to(bx + 34, by - 8); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    # grassy hill
    ctx.new_path(); ctx.move_to(0, 1290)
    ctx.curve_to(260, 1250, 520, 1300, 700, 1330); ctx.curve_to(860, 1355, 980, 1300, 1080, 1280)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#A9DCA0")); ctx.fill()
    # wooden fence on the hill
    for i in range(11):
        x = 20 + i * 104
        rrect(ctx, x, 1318, 20, 74, 8); fs(ctx, "#D9A46A", "#8A5A3A", lw=3)
    for y in (1336, 1366):
        rrect(ctx, 0, y, W, 13, 6); fs(ctx, "#E3B47E", "#8A5A3A", lw=3)
    # front meadow
    ctx.new_path(); ctx.move_to(0, 1440)
    ctx.curve_to(300, 1400, 700, 1420, 1080, 1450); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(*hexc("#7FC97B")); ctx.fill()
    for i, (x, y) in enumerate(HILLFLOWERS):
        c = ("#FFFFFF", "#FFD3E0", "#FFF3A0", "#CFE3FF")[i % 4]
        sway = math.sin(T * 1.4 + i) * 3
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + sway + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.new_path(); ctx.arc(x + sway, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()

def wind(ctx, T, k, y=700):
    """soft curly wind lines drifting right"""
    if k <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(7)
    for i in range(4):
        x = (i * 330 + T * 160) % 1400 - 200; yy = y + (i % 2) * 140 - 60
        ctx.new_path(); ctx.move_to(x - 120, yy); ctx.curve_to(x - 60, yy - 20, x, yy + 20, x + 50, yy)
        ctx.arc(x + 50, yy - 22, 22, pi / 2, pi * 2.1)
        ctx.set_source_rgba(1, 1, 1, 0.7 * k); ctx.stroke()

# ---------------- kites ----------------
def kite_shape(c, col, label, T=0.0, lsize=56, q=False):
    """diamond kite centred at 0,0 (about 190 x 290) with a bow tail"""
    # tail
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, 160)
    for j in range(1, 5):
        c.line_to(22 * math.sin(T * 3 + j * 1.3), 160 + j * 52)
    c.set_source_rgba(*hexc("#6B5A55", 0.8)); c.set_line_width(4); c.stroke()
    for j in range(1, 4):
        bx = 22 * math.sin(T * 3 + j * 1.3); by = 160 + j * 52
        bc = "#FFFFFF" if j % 2 else "#FFE27A"
        for d in (-1, 1):
            c.new_path(); c.move_to(bx, by); c.line_to(bx + d * 26, by - 14); c.line_to(bx + d * 26, by + 14); c.close_path(); fs(c, bc, lw=3)
    # diamond
    c.new_path(); c.move_to(0, -130); c.line_to(95, 0); c.line_to(0, 160); c.line_to(-95, 0); c.close_path()
    fs(c, col, lw=6)
    # lighter panels
    c.new_path(); c.move_to(0, -130); c.line_to(95, 0); c.line_to(0, 0); c.close_path(); c.set_source_rgba(1, 1, 1, 0.25); c.fill()
    c.new_path(); c.move_to(0, 160); c.line_to(-95, 0); c.line_to(0, 0); c.close_path(); c.set_source_rgba(1, 1, 1, 0.18); c.fill()
    c.set_line_width(4); c.set_source_rgba(*hexc("#4A3B35", 0.35))
    c.new_path(); c.move_to(0, -130); c.line_to(0, 160); c.stroke()
    c.new_path(); c.move_to(-95, 0); c.line_to(95, 0); c.stroke()
    if label:
        c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(lsize)
        w = c.text_extents(label).x_advance
        rrect(c, -w / 2 - 14, -lsize * 0.78 + 10, w + 28, lsize * 1.1, lsize * 0.4); c.set_source_rgba(1, 1, 1, 0.92); c.fill()
        text(c, label, 0, lsize * 0.2 + 8, lsize, "#3A3348" if q else "#3A3348")

def kite_at(ctx, x, y, col, label, T, s=1.0, rot=0.0, alpha=1.0, peg=PEG, string=True, lsize=56, q=False):
    if alpha <= 0: return
    if string and peg is not None:
        ctx.new_path(); ctx.move_to(x, y + 60 * s)
        ctx.curve_to(x + (peg[0] - x) * 0.2, y + 60 * s + (peg[1] - y) * 0.6, peg[0] - (peg[0] - x) * 0.3, peg[1] - 80, peg[0], peg[1])
        ctx.set_source_rgba(1, 1, 1, 0.75 * alpha); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.push_group(); kite_shape(ctx, col, label, T, lsize, q); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, alpha)); ctx.restore()

def sway(T, i):
    return 0.08 * math.sin(T * 1.5 + i * 0.9), 10 * math.sin(T * 1.2 + i * 1.1)

def arc_pos(i):
    return 120 + i * 140, 800 - 110 * math.sin(pi * i / 6)

def ghost_kite(ctx, x, y, s, T, k):
    """dashed outline where a kite is missing, with a question mark"""
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, -130); ctx.line_to(95, 0); ctx.line_to(0, 160); ctx.line_to(-95, 0); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.45 * k); ctx.fill_preserve()
    ctx.set_dash([18, 14]); ctx.set_line_width(7); ctx.set_source_rgba(*hexc(YT, k)); ctx.stroke(); ctx.set_dash([])
    p = 1 + 0.08 * math.sin(T * 5)
    ctx.scale(p, p); text(ctx, "?", 0, 38, 120, YT)
    ctx.restore()

# ---------------- week strip (top) ----------------
def week_strip(ctx, t, T, lit, hi=-1, q=-1, k=1.0, y=262):
    """7 day circles; lit = how many are lit; hi = the day glowing now; q = a day shown as '?'"""
    if k <= 0: return
    ctx.push_group()
    rrect(ctx, 30, y - 78, 1020, 156, 60); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    for i in range(7):
        x = 105 + i * 145
        on = i < lit
        r = 58 * (1 + (0.12 + 0.05 * math.sin(T * 6)) * (i == hi))
        if i == hi:
            ctx.new_path(); ctx.arc(x, y, r + 16, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE066", 0.7)); ctx.fill()
        ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi)
        if i == q:
            ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_dash([12, 9]); ctx.set_source_rgba(*hexc(YT)); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
            p = 1 + 0.1 * math.sin(T * 5); ctx.save(); ctx.translate(x, y); ctx.scale(p, p); text(ctx, "?", 0, 24, 70, YT); ctx.restore()
            continue
        fs(ctx, DAYC[i] if on else "#EDE7E1", "#4A3B35" if on else "#B8ADA6", lw=4)
        text(ctx, TXT["short"][i], x, y + 13, 38, "#FFFFFF" if on else "#A89E98")
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k)

# ---------------- action icons ----------------
def hand(c, x, y, rot=0.0, s=1.0, fingers=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if fingers:
        for fx, fl in ((-27, 40), (-9, 48), (9, 48), (27, 40)):
            ellipse(c, fx, -38 - fl * 0.5, 10, fl * 0.55); fs(c, SKIN, lw=4)
        ellipse(c, 38, 2, 10, 24, -0.8); fs(c, SKIN, lw=4)
    ellipse(c, 0, 0, 40, 44); fs(c, SKIN, lw=4)
    c.restore()

def up_arrow(c, x, y, col, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(0, -60); c.line_to(44, -10); c.line_to(16, -10); c.line_to(16, 50); c.line_to(-16, 50); c.line_to(-16, -10); c.line_to(-44, -10); c.close_path()
    fs(c, col, lw=4); c.restore()

def move_icon(c, kind, T, b=0.0):
    """icon drawn around 0,0 inside about +-110"""
    if kind == "clap":
        d = 46 - 30 * b
        hand(c, -d, 10, 0.35, 1.2); hand(c, d, 10, -0.35, 1.2)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(7); c.set_source_rgba(*hexc(GOLD, 0.4 + 0.6 * b))
        for a in (-2.4, -1.57, -0.74):
            c.new_path(); c.move_to(95 * math.cos(a), -20 + 95 * math.sin(a)); c.line_to(125 * math.cos(a), -20 + 125 * math.sin(a)); c.stroke()
    elif kind == "tap":
        # a knee (blue trousers) with a hand patting it
        c.new_path(); c.move_to(-95, 45); c.line_to(-15, -15); c.line_to(35, 70)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgba(*hexc("#4A3B35", 0.5)); c.set_line_width(66); c.stroke()
        c.new_path(); c.move_to(-95, 45); c.line_to(-15, -15); c.line_to(35, 70); c.set_source_rgba(*hexc("#3E5F8F")); c.set_line_width(58); c.stroke()
        hand(c, -15, -62 - 26 * (1 - b), 0.0, 0.85, fingers=True)
    elif kind == "wave":
        hand(c, 0, 20, 0.35 * math.sin(T * 7), 1.4)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(7); c.set_source_rgba(*hexc(GOLD))
        for r in (95, 120):
            c.new_path(); c.arc(0, 20, r, pi * 1.15, pi * 1.4); c.stroke()
            c.new_path(); c.arc(0, 20, r, pi * 1.6, pi * 1.85); c.stroke()
    elif kind == "sky":
        for dx, dy, r in ((-40, -60, 32), (0, -78, 40), (42, -60, 32), (0, -50, 30)):
            c.new_path(); c.arc(dx, dy, r, 0, 2 * pi); c.set_source_rgba(*hexc("#CDE9FB")); c.fill()
        up_arrow(c, -50, 45 - 14 * b, "#4FA3E0", 0.9); up_arrow(c, 50, 45 - 14 * b, "#4FA3E0", 0.9)
    elif kind == "jump":
        h = 40 * b
        for fx in (-32, 32):
            ellipse(c, fx, 40 - h, 28, 16); fs(c, "#6B4A3A", lw=4)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(7); c.set_source_rgba(*hexc(GOLD))
        for dx in (-50, 0, 50):
            c.new_path(); c.move_to(dx, 85); c.line_to(dx, 100); c.stroke()
        up_arrow(c, 0, -50 - 10 * b, "#7DD37A", 0.75)
    elif kind == "march":
        ph = math.sin(T * 2 * pi * 1.2)
        for i, fx in enumerate((-40, 40)):
            lift = max(0, ph if i == 0 else -ph) * 40
            rrect(c, fx - 22, -70 - lift, 44, 100, 16); fs(c, "#3E5F8F", lw=4)
            ellipse(c, fx + 6, 38 - lift, 36, 18); fs(c, "#6B4A3A", lw=4)
    elif kind == "hug":
        heart(c, 0, -10, 70 * (1 + 0.06 * math.sin(T * 4))); c.set_source_rgba(*hexc("#FF8FA8")); c.fill()
        text(c, "z", 80, -70, 44, "#8E6BD1"); text(c, "z", 108, -104, 34, "#8E6BD1")

def move_card(ctx, x, y, i, T, b, k, s=1.0):
    """white card with the move icon and its word"""
    def d(c):
        rrect(c, -170, -150, 340, 300, 46); c.set_source_rgba(1, 1, 1, 0.92); c.fill_preserve()
        c.set_source_rgba(*hexc(DAYC[i])); c.set_line_width(8); c.stroke()
        c.save(); c.translate(0, -30); move_icon(c, MOVES[i], T, b); c.restore()
        fit_text(c, TXT["moves"][i], 0, 118, 54, 300, DAYT[i])
    pop(ctx, x, y, k, s, d)

def day_name(ctx, i, k, y=975):
    pill(ctx, 540, y, TXT["days"][i], DAYT[i], k, size=92)

# ---------------- characters ----------------
def mattw(ctx, T, mo, left=0.25, right=0.25, hop=0.0, look=0.4, wave_on=0.0, x=MX, s=1.0):
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, MS * s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, hop=0.0, wave=None, x=BX, s=1.0):
    bunny(ctx, x, GROUND, BS * s, T, wave=wave, hop=hop, flip=True)

def bwave(T):
    return 2.3 + 0.3 * math.sin(T * 5)

def act_pose(kind, t, T, ms, a0, a1):
    """Matt's (left, right, hop) and Bunny's (hop, wave) for a move; ms = beat times; active in [a0, a1]"""
    on = ramp(t, a0 - 0.3, a0) * (1 - ramp(t, a1, a1 + 0.4))
    b = beat(t, ms)
    left = right = 0.25; hop = 0.0; bh = 0.0; bw = None
    if kind == "clap":
        left = right = lerp(0.25, -0.3, on); bh = 10 * b * on
    elif kind == "tap":
        per = max(0.0, math.sin((t - a0) * 2 * pi * 1.3)) if t > a0 else 0.0
        bb = max(b, per * on)
        left = right = lerp(0.25, 0.05 + 0.18 * (1 - bb), on); hop = -8 * bb * on; bh = 8 * bb * on
    elif kind == "wave":
        left = 0.25; right = lerp(0.25, wave_angle(T), on); bw = bwave(T) if on > 0.5 else None
    elif kind == "sky":
        up = pi * 0.76 + 0.05 * math.sin(T * 4)
        left = right = lerp(0.25, up, on); hop = 6 * on; bw = 2.6 if on > 0.5 else None; bh = 10 * on
    elif kind == "jump":
        hop = 42 * b * on; left = right = lerp(0.25, 0.9, b * on); bh = 36 * b * on
    elif kind == "march":
        ph = math.sin((t - a0) * 2 * pi * 1.2)
        left = 0.3 + 0.35 * ph * on; right = 0.3 - 0.35 * ph * on; hop = 10 * abs(ph) * on; bh = 12 * abs(ph) * on
    elif kind == "hug":
        left = right = lerp(0.25, -0.3, on)
    return left, right, hop, bh, bw, on

def front_hands(ctx, T, kind, b, on, hop=0.0, x=MX, s=1.0):
    """hands drawn over Matt's chest for clapping and the self-hug (his arms sit behind his body)"""
    if on <= 0.3 or kind not in ("clap", "hug"): return
    S = MS * s; bob = math.sin(T * 2.2) * 4
    ctx.save(); ctx.translate(x, GROUND - hop); ctx.scale(S, S); ctx.translate(0, bob)
    if kind == "clap":
        d = 62 - 40 * b
        for sx in (-1, 1):
            ellipse(ctx, sx * d, -262, 24, 30, sx * 0.3); fs(ctx, SKIN)
    else:
        sw = 0.05 * math.sin(T * 2)
        for sx in (-1, 1):
            ellipse(ctx, sx * 52, -265 + sx * 6, 25, 29, sw); fs(ctx, SKIN)
    ctx.restore()

# ---------------- one-day chant block ----------------
KX, KY, CX, CY = 300, 735, 775, 740
def day_block(ctx, t, T, i, n0, c0, c1, a_out, mo_line_start, ms):
    """kite + move card + day name for day i. n0: narrator intro start, c0/c1: chant line, a_out: time to fly away"""
    rise = ease_out(seq(t, n0 - 0.5, 0.9))
    away = ease(seq(t, a_out, 0.8))
    if rise <= 0 or away >= 1: return
    rot, bob = sway(T, i)
    x = KX + 260 * away; y = lerp(1150, KY, rise) - 700 * away + bob
    glow(ctx, x, y, 200, 0.6 * rise * (1 - away), T, "#FFF2B8")
    kite_at(ctx, x, y, DAYC[i], TXT["short"][i], T, 1.05, rot + 0.4 * away, alpha=1 - away, peg=(KX - 40, 1335), lsize=54)
    b = beat(t, ms[2:]) if len(ms) > 2 else 0.0
    move_card(ctx, CX, CY, i, T, b, kfrom(t, ms[2] - 0.3 if len(ms) > 2 else c0, 0.45) * (1 - away))
    day_name(ctx, i, kfrom(t, n0, 0.45) * (1 - ease(seq(t, a_out, 0.4))))
    if len(ms) > 2:
        for m in ms[2:]:
            burst(ctx, CX, CY - 30, seq(t, m - 0.05, 0.6), DAYC[i], 120)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    kite_hill(ctx, T)
    if s == 1:
        # hook: seven bright kites swoop in under the title
        s1 = L[1]["start"]; s2 = L[2]["start"]
        wind(ctx, T, 1 - ramp(t, 2.5, 3.5), 720)
        glow(ctx, 540, 780, 420, 0.7 * kfrom(t, 0.2, 0.5), T, "#FFF6C8")
        for i in range(7):
            x1, y1 = arc_pos(i)
            p = ease_out(seq(t, 0.05 + i * 0.1, 0.9))
            x = lerp(1250 - i * 40, x1, p); y = lerp(1250, y1, p) - math.sin(p * pi) * 160
            rot, bob = sway(T, i)
            kite_at(ctx, x, y + bob, DAYC[i], TXT["short"][i], T, 0.7, rot + (1 - p) * 0.8, alpha=min(1, p * 3), lsize=58)
        if t > 1.0: sparkles(ctx, T, T0 + 1.0, 540, 760, 360, n=10, life=2.0)
        titles(ctx, t, [(TXT["title"], TEAL, 0.0)])
        pills(ctx, t, [(TXT["kites7"], PURP, s2, dur + 1)], y=1000)
        mattw(ctx, T, mo, wave_on=1 - ramp(t, s1 + 1.0, s1 + 1.5), hop=hop_at(t, s2 + 0.2, 10, 1.0), look=0.5)
        bunny_t(ctx, T, hop=hop_at(t, 0.6, 14, 1.4) + hop_at(t, s2 + 0.3, 10, 1.0), wave=bwave(T) if t < 3.2 else None)
    elif s == 2:
        # count the kites one by one
        m1 = marks(sc, 1)
        titles(ctx, t, [(TXT["count_t"], TEAL, 0.0)])
        for i in range(7):
            x, y = arc_pos(i); rot, bob = sway(T, i)
            lit = t >= m1[i] - 0.1
            b = beat(t, [m1[i]], 0.7)
            if lit: glow(ctx, x, y, 110, 0.8, T, "#FFF2B8")
            kite_at(ctx, x, y + bob - 30 * b, DAYC[i], TXT["short"][i], T, 0.7 * (1 + 0.15 * b), rot, alpha=1.0 if lit else 0.55, lsize=58)
            def badge(c, i=i):
                c.new_path(); c.arc(0, 0, 44, 0, 2 * pi); fs(c, "#FFFFFF", DAYT[i], lw=7)
                text(c, TXT["count"][i], 0, 22, 62, DAYT[i])
            pop(ctx, x, y - 150, kfrom(t, m1[i] - 0.1, 0.4), 1.0, badge)
        pills(ctx, t, [(TXT["seven"], TEAL, m1[6] + 0.5, dur + 1)], y=1010)
        if t > m1[6]: sparkles(ctx, T, T0 + m1[6], 540, 740, 380, n=10, life=2.2)
        mattw(ctx, T, mo, look=0.5, right=0.25 + 0.9 * ramp(t, 0.3, 0.7) * (1 - ramp(t, L[0]["end"], L[0]["end"] + 0.4)),
              hop=hop_at(t, m1[6] + 0.3, 10, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, m1[6], 16, 1.4), wave=bwave(T) if t > m1[6] + 0.5 else None)
    elif s == 3:
        # chant time: every day has a move
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        titles(ctx, t, [(TXT["chant_t"], PURP, 0.0)])
        for i in range(7):
            x, y = arc_pos(i); rot, bob = sway(T, i)
            kite_at(ctx, x, y - 90 + bob, DAYC[i], "", T, 0.42, rot, alpha=0.6, lsize=58)
        for j, i in enumerate((0, 2, 4)):
            move_card(ctx, 225 + j * 280, 780, i, T, beat(t, [m0[1] + 0.6 + j * 0.6, m0[1] + 2.4 + j * 0.4]), kfrom(t, m0[1] + j * 0.35, 0.45) * (1 - ramp(t, m1[1] - 0.2, m1[1] + 0.2)), s=0.8)
        pills(ctx, t, [(TXT["copy"], TEAL, m1[0], m1[2] - 0.05)], y=990, size=70, x=580)
        pills(ctx, t, [(TXT["ready"], ORNG, m1[2], dur + 1)], y=790, size=80)
        if t > m1[2]: sparkles(ctx, T, T0 + m1[2], 540, 790, 320, n=10, life=2.0)
        mattw(ctx, T, mo, look=0.5, hop=hop_at(t, m1[2], 14, 1.4), wave_on=ramp(t, m1[0], m1[0] + 0.3) * (1 - ramp(t, m1[2] - 0.2, m1[2])))
        bunny_t(ctx, T, hop=hop_at(t, m1[1], 12, 1.0) + hop_at(t, m1[2], 16, 1.4))
    elif s in (4, 5, 7, 9):
        # two chant days per scene (Sunday alone in scene 9)
        cfg = {4: [(0, 0, 1, 2), (1, 2, 3, None)], 5: [(2, 0, 1, 2), (3, 2, 3, None)],
               7: [(4, 0, 1, 2), (5, 2, 3, None)], 9: [(6, 0, 1, None)]}[s]
        base = {4: 0, 5: 2, 7: 4, 9: 6}[s]
        pose = (0.25, 0.25, 0.0, 0.0, None, 0.0); pkind = ""; pbeat = 0.0
        hi = -1; lit = base
        for i, ln, lc, lnext in cfg:
            n0 = L[ln]["start"]
            if s == 7 and i == 4: n0 = marks(sc, 0)[1]
            if s == 9: n0 = marks(sc, 0)[1]
            c0 = L[lc]["start"]; c1 = lend(sc, lc)
            a_out = L[lnext]["start"] - 0.9 if lnext is not None else 1e9
            ms = marks(sc, lc)
            a1 = c1 + (0.6 if lnext is None else 0.2)
            if t >= n0 - 0.1: hi = i; lit = i + 1
            day_block(ctx, t, T, i, n0, c0, c1, a_out, c0, ms)
            p = act_pose(MOVES[i], t, T, ms[2:], ms[2] - 0.1 if MOVES[i] in ("clap", "tap", "jump", "march") else ms[2] - 0.2, a1)
            if p[5] > 0: pose = p; pkind = MOVES[i]; pbeat = beat(t, ms[2:])
        if s == 9 and t > L[2]["start"]:
            lit = 7
        week_strip(ctx, t, T, lit, hi=hi)
        if s == 7:
            m0 = marks(sc, 0)
            pills(ctx, t, [(TXT["greatjob"], GREEN, m0[2], L[1]["start"] + 1.0)], y=CY, x=CX, size=64)
            burst(ctx, 105 + 4 * 145, 262, seq(t, m0[1], 0.7), DAYC[4], 90)
        if s == 9:
            m0 = marks(sc, 0); s2 = L[2]["start"]
            pills(ctx, t, [(TXT["welldone"], GREEN, m0[2], L[1]["start"] + 1.0)], y=CY, x=CX, size=64)
            burst(ctx, 105 + 6 * 145, 262, seq(t, m0[1], 0.7), DAYC[6], 90)
            if t > s2:
                floating_hearts(ctx, T, T0 + lend(sc, 1) - 1.5, CX, CY - 60, n=4, life=2.6)
                # "the week starts again": Monday glows again
                k = kfrom(t, marks(sc, 2)[1], 0.5)
                ctx.push_group()
                ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9); ctx.set_source_rgba(*hexc(TEAL))
                ctx.new_path(); ctx.move_to(975, 330); ctx.curve_to(960, 420, 140, 420, 110, 345); ctx.stroke()
                ctx.new_path(); ctx.move_to(92, 372); ctx.line_to(108, 336); ctx.line_to(140, 362); ctx.stroke()
                ctx.pop_group_to_source(); ctx.paint_with_alpha(k)
                glow(ctx, 105, 262, 90, k * (0.6 + 0.3 * math.sin(T * 5)), T, "#FFE066")
        left, right, hop, bh, bw, on = pose
        mattw(ctx, T, mo, left=left, right=right, hop=hop, look=0.5)
        front_hands(ctx, T, pkind, pbeat, on, hop)
        bunny_t(ctx, T, hop=max(0.0, bh), wave=bw)
    elif s in (6, 8):
        # your turn: what day comes next?
        nxt = 4 if s == 6 else 6
        m0 = marks(sc, 0); s1 = L[1]["start"]
        week_strip(ctx, t, T, nxt, hi=-1, q=nxt if t > m0[1] - 0.2 else -1)
        prev = nxt - 1
        # the last kite waves goodbye, then a question kite floats up
        rot, bob = sway(T, prev)
        away = ease(seq(t, m0[1] - 0.6, 1.0))
        if away < 1:
            kite_at(ctx, KX + 260 * away, KY - 700 * away + bob, DAYC[prev], TXT["short"][prev], T, 1.05, rot + 0.4 * away, alpha=1 - away, peg=(KX - 40, 1335), lsize=54)
        day_name(ctx, prev, 1 - ramp(t, m0[1] - 0.8, m0[1] - 0.3))
        qk = kfrom(t, m0[1] - 0.1, 0.6)
        glow(ctx, 540, 760, 230, 0.7 * qk, T, "#FFE3EE")
        if qk > 0:
            kite_at(ctx, 540, lerp(1100, 720, qk) + 10 * math.sin(T * 1.3), "#FFFFFF", "", T, 1.2, 0.06 * math.sin(T * 1.5), alpha=qk, peg=(540, 1335))
            ctx.save(); ctx.translate(540, lerp(1100, 720, qk) + 10 * math.sin(T * 1.3)); p = 1 + 0.08 * math.sin(T * 5); ctx.scale(p, p)
            text(ctx, "?", 0, 55, 180, YT); ctx.restore()
        pills(ctx, t, [(TXT["next_t"], YT, m0[1], s1 - 0.05), (TXT["yourturn"], YT, s1, dur + 1)], y=990, size=62, x=590)
        # calm countdown dots during the pause
        for j in range(3):
            k = kfrom(t, lend(sc, 1) + 0.2 + j * 0.45, 0.3)
            if k > 0:
                ctx.new_path(); ctx.arc(470 + j * 70, 1100, 16 * k, 0, 2 * pi); ctx.set_source_rgba(*hexc(YT, 0.8)); ctx.fill()
        mattw(ctx, T, mo, look=0.5, right=0.25 + 0.75 * ramp(t, s1, s1 + 0.3), left=0.25)
        bunny_t(ctx, T, hop=hop_at(t, s1 + 0.1, 8, 1.0))
    elif s == 10:
        # game: the wind blew one kite away. Which day is missing?
        m0 = marks(sc, 0); s1 = L[1]["start"]
        titles(ctx, t, [(TXT["miss_t"], YT, 0.0)])
        wind(ctx, T, 1 - ramp(t, m0[1] - 0.5, m0[1]), 700)
        for i in range(7):
            x, y = arc_pos(i); rot, bob = sway(T, i)
            if i == 2:
                p = ease(seq(t, 0.6, 2.2))
                if p < 1:
                    kite_at(ctx, x + 900 * p, y - 650 * p + bob, DAYC[i], TXT["short"][i], T, 0.7, rot + p * 0.6, alpha=1 - p, lsize=58)
                ghost_kite(ctx, x, y, 0.7, T, ramp(t, m0[1] - 0.4, m0[1]))
                continue
            kite_at(ctx, x, y + bob, DAYC[i], TXT["short"][i], T, 0.7, rot, lsize=58)
        pills(ctx, t, [(TXT["look"], YT, s1, dur + 1)], y=990, size=70, x=580)
        for j in range(3):
            k = kfrom(t, lend(sc, 1) + 0.2 + j * 0.45, 0.3)
            if k > 0:
                ctx.new_path(); ctx.arc(470 + j * 70, 1100, 16 * k, 0, 2 * pi); ctx.set_source_rgba(*hexc(YT, 0.8)); ctx.fill()
        mattw(ctx, T, mo, look=0.5, left=0.25, right=0.25 + 0.6 * ramp(t, s1, s1 + 0.3))
        bunny_t(ctx, T, hop=hop_at(t, 0.8, 10, 1.2))
    elif s == 11:
        # answer: Wednesday! The kite comes back; all seven fly together
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        titles(ctx, t, [(TXT["miss_t"], YT, 0.0), (TXT["all7"], TEAL, m1[1] - 0.2)])
        back = ease_out(seq(t, s1, 1.6))
        for i in range(7):
            x, y = arc_pos(i); rot, bob = sway(T, i)
            dance = 16 * math.sin(T * 4 + i) * ramp(t, m1[1], m1[1] + 0.4)
            if i == 2:
                ghost_kite(ctx, x, y, 0.7, T, 1 - ramp(t, s1, s1 + 0.6))
                if back > 0:
                    kite_at(ctx, lerp(x + 700, x, back), lerp(y - 600, y, back) + bob + dance, DAYC[i], TXT["short"][i], T, 0.7, rot + (1 - back) * 0.6, alpha=min(1, back * 2), lsize=58)
                    if back >= 1: glow(ctx, x, y, 100, 0.6 * (1 - ramp(t, s1 + 2.5, s1 + 3.5)), T, "#FFF2B8")
                continue
            kite_at(ctx, x, y + bob + dance, DAYC[i], TXT["short"][i], T, 0.7, rot, lsize=58)
        pills(ctx, t, [(TXT["days"][2], DAYT[2], m0[0] + 0.3, m0[1] - 0.05), (TXT["found"], GREEN, m0[1], s1 + 1.2)], y=990, size=72, x=580)
        burst(ctx, arc_pos(2)[0], arc_pos(2)[1], seq(t, m0[0] + 0.3, 0.7), DAYC[2], 110)
        if t > m1[1]: sparkles(ctx, T, T0 + m1[1], 540, 760, 400, n=12, life=2.4)
        mattw(ctx, T, mo, look=0.5, wave_on=ramp(t, s1, s1 + 0.3) * (1 - ramp(t, m1[1] - 0.2, m1[1] + 0.2)),
              left=0.25 + 2.5 * ramp(t, m1[1], m1[1] + 0.4), right=0.25 + 2.5 * ramp(t, m1[1], m1[1] + 0.4) * (1 - ramp(t, s1, s1 + 0.3) * (1 - ramp(t, m1[1] - 0.2, m1[1] + 0.2))),
              hop=hop_at(t, m0[1], 12, 1.2) + hop_at(t, m1[1] + 0.3, 12, 1.6))
        bunny_t(ctx, T, hop=hop_at(t, m0[1], 16, 1.4) + hop_at(t, m1[1] + 0.3, 14, 1.6), wave=bwave(T) if t > s1 else None)
    elif s == 12:
        # recap: day cards one by one
        m0 = marks(sc, 0); s1 = L[1]["start"]; m2 = marks(sc, 2)
        titles(ctx, t, [(TXT["rem_t"], TEAL, 0.0)])
        pills(ctx, t, [(TXT["week7"], PURP, m0[0] + 0.8, m2[0] - 0.3)], y=760, size=70)
        for i in range(7):
            col = i // 4; row = i % 4
            x = 300 + col * 455; y = 665 + row * 100
            if col == 1: y += 50
            k = kfrom(t, m2[i] - 0.1, 0.4)
            def card(c, i=i):
                rrect(c, -205, -42, 410, 84, 42); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
                c.set_source_rgba(*hexc(DAYC[i])); c.set_line_width(7); c.stroke()
                c.save(); c.translate(-160, 0); c.scale(0.22, 0.22); kite_shape(c, DAYC[i], "", T); c.restore()
                fit_text(c, TXT["days"][i], 25, 20, 56, 300, DAYT[i])
            glow_k = beat(t, [m2[i]], 0.8)
            pop(ctx, x, y, k, 1.0 + 0.08 * glow_k, card)
        if t > m2[6]: sparkles(ctx, T, T0 + m2[6] + 0.3, 540, 820, 360, n=10, life=2.0)
        mattw(ctx, T, mo, look=0.5, right=0.25 + 1.0 * ramp(t, s1, s1 + 0.3) * (1 - ramp(t, lend(sc, 1), lend(sc, 1) + 0.4)),
              hop=4 * beat(t, m2, 0.5), s=0.92)
        bunny_t(ctx, T, hop=8 * beat(t, m2, 0.5), s=0.92)
    elif s == 13:
        # goodbye: the seven kites go round and round like a week wheel
        m0 = marks(sc, 0); s1 = L[1]["start"]
        titles(ctx, t, [(TXT["bye_t"], TEAL, 0.0)])
        k = kfrom(t, 0.2, 0.8)
        ang0 = T * 0.35
        for i in range(7):
            a = ang0 + i * 2 * pi / 7 - pi / 2
            x = 540 + 230 * math.cos(a) * k + (1 - k) * (arc_pos(i)[0] - 540)
            y = 790 + 190 * math.sin(a) * k + (1 - k) * (arc_pos(i)[1] - 790)
            rot, bob = sway(T, i)
            kite_at(ctx, x, y + bob, DAYC[i], TXT["short"][i], T, 0.5, rot, lsize=62)
        floating_hearts(ctx, T, T0 + s1 + 0.5, 540, 1050, n=5, life=3.0)
        mattw(ctx, T, mo, look=0.5, wave_on=ramp(t, s1 - 0.2, s1 + 0.2))
        bunny_t(ctx, T, wave=bwave(T) if t > s1 else None, hop=hop_at(t, s1 + 0.3, 10, 1.2))
