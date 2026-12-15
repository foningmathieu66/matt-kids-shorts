"""Episode 26: Saying Sorry with Matt — a guessing game in a cozy playroom on a rainy day.
The Oops Game: watch a little oops, then guess what to say. Bunny bumps Matt's block
tower, Matt's paint drop lands on Bunny's sun, Bunny grabs the ball without asking.
Each time: "I'm sorry!", then they make it better (build again together, turn the
drop into a blue flower, give the ball back and take turns). Then ways to make up
(hug, high five, play together), a recap, and a rainbow in the window."""
from lib import *
import lib as _lib
def ball(ctx, *a):
    ctx.new_path(); _lib.ball(ctx, *a)

TITLE = "Saying Sorry with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn|how to say sorry!"),
    (1, N, "Saying sorry helps|a friend feel better."),
    (2, N, "It's a rainy day.|Matt and Bunny play inside."),
    (2, M, "Let's play the Oops Game!"),
    (2, N, "Watch the oops.|Then guess what to say!"),
    (3, N, "Oops number one!|Matt builds a tall tower."),
    (3, N, "Bunny hops by...|bump!|The blocks tumble down."),
    (3, N, "Your turn!|What can Bunny say?"),
    (4, N, "Hmm...|I'm sorry!|Great guess!"),
    (4, N, "Bunny says,|I'm sorry, Matt!"),
    (4, M, "That's okay, Bunny!"),
    (4, N, "They build it again,|together!"),
    (5, N, "Here is how to say sorry.|Look at your friend.|Say, I'm sorry.|Help make it better."),
    (5, N, "Your turn!|Say it with Matt!"),
    (5, M, "I'm sorry!"),
    (6, N, "Oops number two!|Matt and Bunny paint pictures."),
    (6, N, "Matt shakes his brush...|plip!|A blue drop lands on Bunny's sun."),
    (6, N, "Your turn!|What can Matt say?"),
    (7, N, "Let's see...|I'm sorry!|Yes!"),
    (7, M, "I'm sorry, Bunny!|Let me help."),
    (7, N, "Matt helps make it better.|The drop becomes a blue flower!"),
    (8, N, "Oops number three!|Matt is rolling the red ball."),
    (8, N, "Bunny grabs the ball|without asking."),
    (8, N, "Your turn!|What can Bunny say and do?"),
    (9, N, "Hmm...|I'm sorry!|And give it back.|Wonderful!"),
    (9, N, "Now they take turns.|Roll to Bunny.|Roll to Matt."),
    (9, M, "Friends again!"),
    (10, N, "After sorry, we make up!|We can hug,|high five,|or play together."),
    (10, N, "Your turn!|Give yourself a big hug!|Now, a high five!"),
    (10, N, "Great job!"),
    (11, N, "Let's remember!|Look at your friend.|Say, I'm sorry.|Help make it better."),
    (11, M, "Then we make up!"),
    (12, N, "Look! The rain stopped.|A rainbow!"),
    (12, N, "Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Saying Sorry!", hook="Oops! What do we say?", sorry="I'm sorry!", better="Sorry helps friends",
    rainy="A rainy day", inside="Play inside!", game_t="The Oops Game", game="Let's play!",
    watch="Watch the oops", guess="Guess what to say!",
    oops1_t="Oops 1", build="A tall tower!", hops="Bunny hops by...", bump="Bump!", tumble="The blocks fall down",
    yourturn="Your Turn!", whatbunny="What can Bunny say?",
    great_t="Great Guess!", great_t2="Great Job!", hmm="Hmm...", greatguess="Great guess!", sorrymatt="I'm sorry, Matt!", okay="That's okay, Bunny!",
    again="Build it again!", together="Together!",
    how_t="How to Say Sorry", steps=["Look at your friend", "Say I'm sorry", "Help make it better"],
    short=["Look", "Say sorry", "Help"], sayit="Say it with Matt!",
    oops2_t="Oops 2", paint="Let's paint!", shake="Shake, shake...", plip="Plip!", drop="A drop on the sun!",
    whatmatt="What can Matt say?", seeit="Let's see...", yes="Yes!", sorrybunny="I'm sorry, Bunny!", help="Let me help!",
    better2="Make it better", flower="A blue flower!",
    oops3_t="Oops 3", roll="Roll, roll!", grab="Bunny grabs the ball", noask="Without asking",
    whatdo="Say and do?", giveback="Give it back", wonderful="Wonderful!",
    turns_t="Take Turns", turns="Take turns", tobunny="Roll to Bunny", tomatt="Roll to Matt", friends="Friends again!",
    makeup_t="Let's Make Up!", makeup1="After sorry, make up!", ways=["Hug", "High five", "Play together"],
    hugyou="Give a big hug!", five="High five!", great="Great job!",
    rem_t="Let's Remember!", makeup="Then we make up!",
    bye_t="Bye-Bye, Friends!", stopped="The rain stopped!", rainbow="A rainbow!", bye="Bye-bye, friends!",
    sorry_word="Sorry!",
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

def titles(ctx, t, items):
    """items: (label, color, t_on); each title replaces the one before it."""
    for i, (lab, col, a) in enumerate(items):
        b = items[i + 1][2] if i + 1 < len(items) else 1e9
        if not (a <= t < b): continue
        ctx.push_group(); title(ctx, lab, (t - a + 0.1) if a > 0 else 5.0, col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, b - 0.4, b))

def beat_hop(t, ms, amp=12):
    return amp * beat(t, ms, 0.45)

def q_cue(ctx, x, y, k, T):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 78, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(9); c.stroke()
        text(c, "?", 0, 38, 112, YT)
    glow(ctx, x, y, 130, 0.6 * k, T, "#FFE3EC")
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

def burst(ctx, x, y, k, col="#FFD45A", r=70):
    if k <= 0 or k >= 1: return
    for i in range(8):
        a = i * pi / 4 + 0.2
        r0 = r * (0.4 + 0.9 * ease_out(k)); r1 = r0 + 34 * (1 - k)
        ctx.new_path(); ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a))
        ctx.set_source_rgba(*hexc(col, 1 - k)); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def say_bubble(ctx, x, y, label, k, col, tail=-1):
    """speech bubble from a character (colored text)"""
    bubble(ctx, x, y, label, k, tail=tail, tcol=col)

# ---------------- colors and layout ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, TEAL, BROWN, PURP, CORAL, RED = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                                  "#E89A12", "#1E9AA0", "#9A5B2E", "#8A5CC8", "#E0606E", "#E0483F")
MX, MS = 170, 0.7
BX, BS = 870, 0.5
CX = 540
STEPCOL = [BLUE, PINK, GREEN]
WAYCOL = [CORAL, PURP, ORNG]

def mattw(ctx, T, t, mo, x=None, s=None, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def matt_hand(x, right, hop=0.0, s=MS):
    """screen position of Matt's right hand for a given arm angle (ignores the tiny bob)"""
    ex = 78 + math.sin(right) * 150; ey = -310 + math.cos(right) * 150
    return x + ex * s, GROUND - hop + ey * s

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None):
    bunny(ctx, x, GROUND, s, T, wave=wave, hop=hop, flip=True)

# ---------------- the playroom on a rainy day ----------------
_rng = np.random.default_rng(26)
DROPS = [(float(x), float(y), float(sp)) for x, y, sp in zip(_rng.uniform(170, 920, 46), _rng.uniform(0, 1, 46), _rng.uniform(0.8, 1.3, 46))]
WIN = (170, 160, 740, 380)      # glass: x, y, w, h

def playroom(ctx, T, rain=1.0, rainbow=0.0):
    # wall
    g = cairo.LinearGradient(0, 0, 0, 1330)
    g.add_color_stop_rgb(0, *hexc("#FFEBDC")[:3]); g.add_color_stop_rgb(1, *hexc("#FFD9C2")[:3])
    ctx.set_source(g); ctx.new_path(); ctx.rectangle(0, 0, W, 1340); ctx.fill()
    for i in range(9):
        for j in range(14):
            x = 60 + i * 125 + (62 if j % 2 else 0); y = 60 + j * 95
            ctx.new_path(); ctx.arc(x, y, 7, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    # window
    x, y, w, h = WIN
    rrect(ctx, x - 28, y - 28, w + 56, h + 56, 34); fs(ctx, "#D89A66", "#8A5A35", 5)
    ctx.save(); rrect(ctx, x, y, w, h, 16); ctx.clip()
    g = cairo.LinearGradient(0, y, 0, y + h)
    top = [lerp(a, b, rainbow) for a, b in zip(hexc("#AFC6DC")[:3], hexc("#8FD3F7")[:3])]
    bot = [lerp(a, b, rainbow) for a, b in zip(hexc("#DCE7F1")[:3], hexc("#E8F7FF")[:3])]
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); ctx.set_source(g); ctx.paint()
    if rainbow > 0:
        ctx.new_path(); ctx.arc(860, 230, 70 + 30 * rainbow, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A", rainbow)); ctx.fill()
        cols = ["#FF6B6B", "#FFA94D", "#FFE066", "#69DB7C", "#4DABF7", "#9775FA"]
        for i, c in enumerate(cols):
            ctx.new_path(); ctx.arc(540, 600, 330 - i * 24, pi, pi + pi * ease(rainbow))
            ctx.set_source_rgba(*hexc(c, 0.9)); ctx.set_line_width(24); ctx.stroke()
    # soft clouds
    for cx0, cy, s, sp in ((250, 240, 1.0, 6), (620, 200, 0.85, 4), (900, 300, 0.7, 5)):
        cx_ = (cx0 + T * sp) % 1000 + 80
        ctx.set_source_rgba(1, 1, 1, 0.85 - 0.25 * rain * (1 - rainbow))
        for dx, dy, r in ((0, 0, 50), (50, -22, 60), (105, 0, 50), (50, 14, 50)):
            ctx.new_path(); ctx.arc(cx_ + dx * s, cy + dy * s, r * s, 0, 2 * pi); ctx.fill()
    if rain > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx, dy, sp in DROPS:
            p = (dy + T * 0.55 * sp) % 1.0
            yy = y - 30 + p * (h + 60); xx = dx - p * 30
            ctx.new_path(); ctx.move_to(xx, yy); ctx.line_to(xx - 6, yy + 26)
            ctx.set_source_rgba(*hexc("#6E9CC8", 0.75 * rain)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    ctx.new_path(); ctx.rectangle(x + w / 2 - 9, y, 18, h); ctx.set_source_rgba(*hexc("#D89A66")); ctx.fill()
    ctx.new_path(); ctx.rectangle(x, y + h / 2 - 9, w, 18); ctx.fill()
    rrect(ctx, x - 50, y + h + 20, w + 100, 30, 12); fs(ctx, "#E6AE7C", "#8A5A35", 4)
    # curtains
    for side in (-1, 1):
        cx_ = 540 + side * 445
        ctx.new_path(); ctx.move_to(cx_ - 70, 110); ctx.line_to(cx_ + 70, 110)
        ctx.curve_to(cx_ + 60, 300, cx_ + 20 * side + 30, 480, cx_ + 55, 600)
        ctx.curve_to(cx_ + 20, 615, cx_ - 20, 615, cx_ - 55, 600)
        ctx.curve_to(cx_ - 30 + 20 * side, 480, cx_ - 60, 300, cx_ - 70, 110); ctx.close_path()
        fs(ctx, "#F7A6B8", "#B5566E", 5)
        for k in (-30, 0, 30):
            ctx.new_path(); ctx.move_to(cx_ + k, 125); ctx.line_to(cx_ + k * 1.2, 590)
            ctx.set_source_rgba(*hexc("#E0788F", 0.5)); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, 40, 96, 1000, 22, 11); fs(ctx, "#B9875A", "#7A5230", 4)
    # floor
    ctx.new_path(); ctx.rectangle(0, 1320, W, 24); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    g = cairo.LinearGradient(0, 1344, 0, H)
    g.add_color_stop_rgb(0, *hexc("#E4B47E")[:3]); g.add_color_stop_rgb(1, *hexc("#D49C62")[:3])
    ctx.new_path(); ctx.rectangle(0, 1344, W, H - 1344); ctx.set_source(g); ctx.fill()
    for i, yy in enumerate((1400, 1480, 1580, 1700, 1840)):
        ctx.new_path(); ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.set_source_rgba(*hexc("#B47E48", 0.45)); ctx.set_line_width(4); ctx.stroke()
    # round rug
    for i, (c, s) in enumerate((("#8FD0C9", 1.0), ("#FFF1C9", 0.82), ("#F7B8C8", 0.64), ("#FFF1C9", 0.46))):
        ellipse(ctx, 540, 1580, 520 * s, 150 * s); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    # toy box behind Bunny, a plant behind Matt
    for i, (c, x, y) in enumerate((("#69DB7C", 975, 1262), ("#4DABF7", 1015, 1255), ("#FF8FA8", 1045, 1268))):
        ctx.new_path(); ctx.arc(x, y, 26, 0, 2 * pi); fs(ctx, c, "#4A3B35", 3)
    rrect(ctx, 935, 1260, 150, 140, 16); fs(ctx, "#F2B544", "#B07A20", 5)
    star(ctx, 1010, 1330, 30, 0); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    for i, a in enumerate((-0.5, -0.15, 0.2, 0.55)):
        ctx.save(); ctx.translate(45, 1280); ctx.rotate(a); ellipse(ctx, 0, -70, 22, 62); fs(ctx, "#5CB85C", "#2E7D32", 4); ctx.restore()
    ctx.new_path(); ctx.move_to(5, 1280); ctx.line_to(85, 1280); ctx.line_to(75, 1380); ctx.line_to(15, 1380); ctx.close_path()
    fs(ctx, "#E07A5F", "#9E4A33", 5)

# ---------------- props ----------------
BCOL = ["#E8504A", "#3E9BE0", "#F5C431", "#4CB860", "#9A6BD8"]
BSYM = ["star", "circle", "heart", "tri", "star"]
BSIZE = 118
TOWER_X = 540
FALLEN = [(360, 1610, 0.25), (470, 1660, -0.35), (630, 1625, 0.6), (740, 1675, -0.25), (560, 1720, 1.4)]

def toy_block(c, col, sym):
    s = BSIZE
    rrect(c, -s / 2, -s, s, s, 16); fs(c, col, "#4A3B35", 5)
    rrect(c, -s / 2 + 12, -s + 12, s - 24, s - 24, 10); c.set_source_rgba(1, 1, 1, 0.18); c.fill()
    c.set_source_rgba(1, 1, 1, 0.95)
    if sym == "star": star(c, 0, -s / 2, 34, 0); c.fill()
    elif sym == "circle": c.new_path(); c.arc(0, -s / 2, 28, 0, 2 * pi); c.fill()
    elif sym == "heart": heart(c, 0, -s / 2 - 4, 28); c.fill()
    else:
        c.new_path(); c.move_to(0, -s / 2 - 30); c.line_to(30, -s / 2 + 24); c.line_to(-30, -s / 2 + 24); c.close_path(); c.fill()

def block_tower(ctx, T, built=5.0, fall=0.0, wob=0.0, x0=TOWER_X):
    """built: how many blocks are stacked (fractional = the next one dropping in);
    fall 0 = standing, 1 = all blocks resting on the rug"""
    for i in range(5):
        k = max(0.0, min(1.0, built - i))
        if k <= 0: continue
        rx = x0 + wob * 6 * (i + 1) * math.sin(T * 9); ry = GROUND - 8 - i * BSIZE
        rot0 = wob * 0.03 * (i + 1) * math.sin(T * 9)
        ry -= (1 - ease_out(k)) * 260
        # fall: top blocks go first
        fp = ease(max(0.0, min(1.0, fall * 1.5 - (4 - i) * 0.12)))
        fx, fy, fr = FALLEN[i]
        x = lerp(rx, fx, fp); y = lerp(ry, fy, fp) - math.sin(fp * pi) * 90
        r = lerp(rot0, fr, fp)
        draw_at(ctx, x, y, lambda c, i=i: toy_block(c, BCOL[i], BSYM[i]), 1.0, min(1, k * 2), r)

def brush(c, col="#3E7FD8"):
    """paint brush; (0,0) = where the hand holds it, tip points up-right"""
    c.save(); c.rotate(-0.7)
    rrect(c, -8, -20, 16, 90, 8); fs(c, "#E8A04A", "#9A5B2E", 4)
    rrect(c, -10, -46, 20, 30, 6); fs(c, "#C9D1DA", "#6E7580", 4)
    c.new_path(); c.move_to(-10, -46); c.curve_to(-12, -80, -2, -96, 0, -100); c.curve_to(2, -96, 12, -80, 10, -46); c.close_path()
    fs(c, col, "#1F4E8E", 3)
    c.restore()

def easel(c, paper):
    """easel standing on the floor at (0,0); paper(c) draws on a 240x250 sheet centered at (0,-400)"""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for x0, x1 in ((-40, -130), (40, 130), (0, 0)):
        c.new_path(); c.move_to(x0 * 0.6, -560); c.line_to(x1, 0)
        c.set_source_rgba(*hexc("#8A5A35")); c.set_line_width(20 if x0 else 14); c.stroke()
        c.new_path(); c.move_to(x0 * 0.6, -560); c.line_to(x1, 0)
        c.set_source_rgba(*hexc("#C98B5A")); c.set_line_width(12 if x0 else 8); c.stroke()
    rrect(c, -150, -268, 300, 24, 8); fs(c, "#C98B5A", "#8A5A35", 4)
    rrect(c, -125, -530, 250, 270, 10); fs(c, "#FFFFFF", "#8A7A70", 5)
    c.save(); c.translate(0, -395); paper(c); c.restore()

def sun_pic(c, T):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(10):
        a = i * pi / 5 + 0.1
        c.new_path(); c.move_to(-10 + 62 * math.cos(a), -10 + 62 * math.sin(a)); c.line_to(-10 + 90 * math.cos(a), -10 + 90 * math.sin(a))
        c.set_source_rgba(*hexc("#F7B733")); c.set_line_width(10); c.stroke()
    c.new_path(); c.arc(-10, -10, 50, 0, 2 * pi); fs(c, "#FFD93D", "#E09A1A", 5)
    c.new_path(); c.move_to(-110, 100); c.curve_to(-60, 80, 40, 90, 110, 100)
    c.set_source_rgba(*hexc("#69DB7C")); c.set_line_width(14); c.stroke()

DROP_AT = (58, -48)   # where the blue drop lands on Bunny's paper (paper coords)

def blue_spot(c, k, flower=0.0, T=0.0):
    """the blue paint drop; flower 0..1 grows it into a blue flower"""
    x, y = DROP_AT
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if flower > 0:
        st = ease(min(1, flower * 1.6))
        c.new_path(); c.move_to(x, y + 10); c.curve_to(x + 6, y + 50 * st, x - 4, y + 90 * st, x + 2, y + 128 * st)
        c.set_source_rgba(*hexc("#3FA34D")); c.set_line_width(9); c.stroke()
        if st > 0.6:
            ellipse(c, x + 20, y + 92, 18 * (st - 0.6) / 0.4, 9 * (st - 0.6) / 0.4, -0.5); c.set_source_rgba(*hexc("#4CB860")); c.fill()
        pk = ease(max(0, min(1, flower * 1.6 - 0.5)))
        for i in range(6 if pk > 0.01 else 0):
            a = i * pi / 3 + 0.3
            ellipse(c, x + 26 * pk * math.cos(a), y + 26 * pk * math.sin(a), 17 * pk, 12 * pk, a)
            c.set_source_rgba(*hexc("#4D8FE8")); c.fill()
    if k > 0:
        s = ease_out(k)
        c.new_path()
        for i in range(13):
            a = i * 2 * pi / 12
            r = (24 + 6 * math.sin(i * 2.7)) * s
            c.line_to(x + r * math.cos(a), y + r * math.sin(a))
        c.close_path(); c.set_source_rgba(*hexc("#2F6FD0")); c.fill()
        if flower > 0.6:
            c.new_path(); c.arc(x, y, 10, 0, 2 * pi); c.set_source_rgba(*hexc("#FFD93D")); c.fill()

def tree_pic(c, k):
    if k <= 0: return
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, 100); c.line_to(0, 100 - 90 * min(1, k * 2))
    c.set_source_rgba(*hexc("#9A5B2E")); c.set_line_width(18); c.stroke()
    kk = max(0, (k - 0.4) / 0.6)
    for dx, dy, r in ((0, -40, 55), (-40, -10, 42), (40, -10, 42)):
        c.new_path(); c.arc(dx, dy, r * ease_out(kk), 0, 2 * pi); c.set_source_rgba(*hexc("#4CB860")); c.fill()
    for dx, dy in ((-20, -30), (25, -45), (10, 0)):
        if kk > 0.9:
            c.new_path(); c.arc(dx, dy, 9, 0, 2 * pi); c.set_source_rgba(*hexc("#E8504A")); c.fill()

# --- icons for the sorry steps and the make-up ways ---
def icon_eye(c, T=0.0):
    b = 1.0 if (T % 3.3) > 0.16 else 0.15
    for ox in (-52, 52):
        c.save(); c.translate(ox, 0); c.scale(0.6, 0.6 * b)
        c.new_path(); c.move_to(-84, 0); c.curve_to(-40, -58, 40, -58, 84, 0); c.curve_to(40, 58, -40, 58, -84, 0); c.close_path()
        fs(c, "#FFFFFF", "#3A3348", 8)
        c.new_path(); c.arc(0, 0, 34, 0, 2 * pi); c.set_source_rgba(*hexc("#4F86D6")); c.fill()
        c.new_path(); c.arc(0, 0, 16, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
        c.new_path(); c.arc(-9, -11, 8, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
        c.restore()

def icon_say(c, T=0.0):
    rrect(c, -92, -60, 184, 100, 44)
    c.move_to(-40, 36); c.line_to(-62, 74); c.line_to(-8, 38); c.close_path()
    fs(c, "#FFF0F5", PINK, 6)
    rrect(c, -88, -56, 176, 92, 40); c.set_source_rgba(*hexc("#FFF0F5")); c.fill()
    fit_text(c, TXT["sorry_word"], 0, 4, 46, 160, PINK)

def icon_help(c, T=0.0):
    heart(c, 0, 6, 62); fs(c, "#FF8FA8", "#C04A6A", 6)
    ellipse(c, -26, -22, 12, 18, -0.5); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    for i, (x, y) in enumerate(((-78, -48), (74, -56), (82, 40))):
        star(c, x, y, 16 + 4 * math.sin(T * 3 + i), T * 0.5 + i); c.set_source_rgba(*hexc("#FFD45A")); c.fill()

def mini_friends(c, T=0.0):
    """two tiny friends hugging: a teal-shirt kid and a white bunny"""
    c.new_path(); c.arc(-34, 40, 40, pi, 2 * pi); c.line_to(6, 80); c.line_to(-74, 80); c.close_path(); fs(c, "#2BB3A3", "#1E7F74", 4)
    c.new_path(); c.arc(-34, -20, 34, 0, 2 * pi); fs(c, SKIN, SKIN_D, 4)
    c.new_path(); c.arc(-34, -34, 32, pi * 1.05, pi * 1.95); c.set_source_rgba(*hexc("#3B2A20")); c.set_line_width(16); c.stroke()
    for ex in (24, 50):
        ellipse(c, ex, -60, 9, 26, (ex - 37) * 0.012); fs(c, "#FBF8F4", "#9C8E86", 3)
    ellipse(c, 37, 46, 34, 36); fs(c, "#FBF8F4", "#9C8E86", 4)
    c.new_path(); c.arc(37, -14, 30, 0, 2 * pi); fs(c, "#FBF8F4", "#9C8E86", 4)
    for ex, ey in ((-46, -22), (-22, -22), (29, -16), (45, -16)):
        c.new_path(); c.arc(ex, ey, 4, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(-4, 30); c.curve_to(14, 24, 40, 30, 58, 40); c.set_source_rgba(*hexc(SKIN)); c.set_line_width(12); c.stroke()
    c.new_path(); c.move_to(70, 40); c.curve_to(40, 50, 10, 46, -10, 40); c.set_source_rgba(*hexc("#FBF8F4")); c.set_line_width(12); c.stroke()

def icon_hug(c, T=0.0):
    draw_at(c, 0, 14, mini_friends, 1.0)
    heart(c, 0, -76, 18); c.set_source_rgba(*hexc("#FF7A9A")); c.fill()

def hand(c):
    """an open hand, palm facing us, fingers up"""
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for i, (x, h) in enumerate(((-36, 70), (-12, 84), (12, 84), (36, 70))):
        rrect(c, x - 11, -20 - h, 22, h + 20, 11); fs(c, SKIN, SKIN_D, 4)
    c.save(); c.translate(-46, 10); c.rotate(-0.8); rrect(c, -11, -60, 22, 64, 11); fs(c, SKIN, SKIN_D, 4); c.restore()
    rrect(c, -50, -36, 100, 96, 40); fs(c, SKIN, SKIN_D, 4)

def icon_five(c, T=0.0):
    draw_at(c, -46, 30, hand, 0.72, 1.0, 0.35)
    draw_at(c, 46, 30, lambda cc: (cc.scale(-1, 1), hand(cc)), 0.72, 1.0, -0.35)
    star(c, 0, -78, 20, T); c.set_source_rgba(*hexc("#FFD45A")); c.fill()

def icon_play(c, T=0.0):
    draw_at(c, 40, 62, lambda cc: toy_block(cc, "#4CB860", "star"), 0.75)
    ball(c, -38, 20, 44, T * 0.8)

STEP_ICONS = [icon_eye, icon_say, icon_help]
WAY_ICONS = [icon_hug, icon_five, icon_play]

def icon_card(c, f, col, T, r=150, lit=0.0):
    c.new_path(); c.arc(6, 10, r, 0, 2 * pi); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(10 + 4 * lit); c.stroke()
    draw_at(c, 0, 0, lambda cc: f(cc, T), r / 125)

def label_tag(ctx, x, y, s, col, k, maxw=250, size=40):
    def d(c):
        c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        w = min(c.text_extents(s).x_advance, maxw) + 30
        rrect(c, -w / 2, -30, w, 60, 30); c.set_source_rgba(1, 1, 1, 0.93); c.fill()
        fit_text(c, s, 0, 14, size, maxw, col)
    pop(ctx, x, y, k, 1.0, d)

def card_row(ctx, t, T, icons, cols, marks_in, t_row, xs=(220, 540, 860), y=860, r=150, rs=0.62, labels=None):
    """cards pop in big at the center one by one, then slide into a row"""
    for j, f in enumerate(icons):
        a = marks_in[j] - 0.15
        k = kfrom(t, a, 0.5)
        if k <= 0: continue
        nxt = (marks_in[j + 1] - 0.2) if j + 1 < len(icons) else t_row
        mv = ease(seq(t, nxt, 0.6))
        x = lerp(540, xs[j], mv); yy = lerp(960, y, mv); sc = lerp(1.0, rs, mv)
        if mv < 1: glow(ctx, x, yy, (r + 50) * sc, (1 - mv) * k, T, "#FFF2B8")
        pop(ctx, x, yy, k, sc, lambda c, j=j, f=f: icon_card(c, f, cols[j], T, r, 1 - mv))
        if labels and mv > 0.5:
            label_tag(ctx, x, yy + r * sc + 42, labels[j], cols[j], (mv - 0.5) * 2)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big rainbow block tower wobbles; "Oops! What do we say?"
        m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        playroom(ctx, T)
        k = kfrom(t, 0.0, 0.5)
        glow(ctx, 540, 1200, 330, 0.8 * k, T, "#FFF2B8")
        wob = 0.6 + 0.4 * math.sin(T * 1.3)
        block_tower(ctx, T, built=5.0 * min(1, 0.4 + 0.6 * k), wob=wob)
        sparkles(ctx, T, T0 + 0.1, 540, 1100, 280, n=10, life=2.2)
        if t > 4.2: sparkles(ctx, T, T0 + 4.2, 540, 1050, 260, n=8, life=2.2)
        title(ctx, TXT["title"], t, PINK)
        pills(ctx, t, [(TXT["hook"], ORNG, 0.2, m1[1] - 0.05), (TXT["sorry"], PINK, m1[1], s2 - 0.05),
                       (TXT["better"], GREEN, s2 + 0.3, dur + 1)], y=650)
        if t > s2: floating_hearts(ctx, T, T0 + s2 + 0.3, 540, 900, n=5, life=2.6)
        mattw(ctx, T, t, mo, wave_on=(1.0 - ramp(t, L[1]["start"] + 0.4, L[1]["start"] + 0.9)), look=0.3,
              hop=hop_at(t, m1[1], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 0.3, 14, 1.2), wave=2.2 + 0.3 * math.sin(T * 5) if t < 2.8 else None)
    elif s == 2:
        # a rainy day; the Oops Game: watch the oops, then guess what to say
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
        playroom(ctx, T)
        titles(ctx, t, [(TXT["rainy"], BLUE, 0.0), (TXT["game_t"], ORNG, s1)])
        pills(ctx, t, [(TXT["rainy"], BLUE, 0.3, m0[1] - 0.05), (TXT["inside"], TEAL, m0[1], s1 - 0.05),
                       (TXT["game"], ORNG, s1, s2 - 0.05), (TXT["watch"], PURP, s2, m2[1] - 0.05),
                       (TXT["guess"], PINK, m2[1], dur + 1)], y=650)
        # rain glow on the window, then three "oops" props pop up around a big question mark
        if t < s1: glow(ctx, 540, 350, 260, 0.35 * kfrom(t, 0.3, 0.6), T, "#DDEBFF")
        gk = kfrom(t, s1, 0.5)
        if gk > 0:
            q_cue(ctx, 540, 960, gk, T)
            pos = [(300, 1050), (540, 1210), (780, 1050)]
            props = [lambda c: toy_block(c, BCOL[0], "star"), lambda c: (c.translate(0, 40), brush(c)), lambda c: ball(c, 0, -10, 56, T)]
            for j, (px, py) in enumerate(pos):
                pk = kfrom(t, s1 + 0.4 + j * 0.35, 0.45)
                pop(ctx, px, py + 6 * math.sin(T * 2 + j), pk, 1.0, props[j])
        mattw(ctx, T, t, mo, look=0.4, right=0.25 + 1.8 * ramp(t, s1, s1 + 0.3) * (1 - ramp(t, s2, s2 + 0.3)),
              hop=hop_at(t, s1, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, s1 + 0.2, 14, 1.2))
    elif s == 3:
        # oops 1: Matt builds a tall tower; Bunny hops by... bump! The blocks tumble down
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        playroom(ctx, T)
        titles(ctx, t, [(TXT["oops1_t"], ORNG, 0.0), (TXT["yourturn"], YT, s2)])
        pills(ctx, t, [(TXT["build"], ORNG, m0[1], s1 - 0.05), (TXT["hops"], PURP, s1, m1[1] - 0.05),
                       (TXT["bump"], ORNG, m1[1], m1[2] - 0.05), (TXT["tumble"], BLUE, m1[2], s2 - 0.05),
                       (TXT["yourturn"], YT, s2, m2[1] - 0.05), (TXT["whatbunny"], PINK, m2[1], dur + 1)], y=650)
        built = 5.0 * seq(t, 0.3, m0[1] + 1.2)
        fall = ease(seq(t, m1[1], 1.1))
        wob = ramp(t, m1[1] - 0.05, m1[1]) * (1 - ramp(t, m1[1] + 0.2, m1[1] + 0.3))
        block_tower(ctx, T, built=built, fall=0.0 if fall <= 0 else fall, wob=wob)
        burst(ctx, 640, 1100, seq(t, m1[1], 0.7), "#FFB347", 90)
        q_cue(ctx, 540, 960, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        bxp = lerp(BX, 700, ease(seq(t, s1 + 0.1, m1[1] - s1 - 0.1)))
        hopb = abs(math.sin((t - s1) * pi / 0.45)) * 26 if s1 < t < m1[1] else 0.0
        build_arm = 0.25 + 0.9 * (0.5 + 0.5 * math.sin(T * 6)) * ramp(t, 0.3, 0.6) * (1 - ramp(t, m0[1] + 1.0, m0[1] + 1.4))
        mattw(ctx, T, t, mo, look=0.5, right=build_arm, hop=hop_at(t, m1[1] + 0.1, 12, 0.8))
        bunny_t(ctx, T, x=bxp, hop=hopb + hop_at(t, m1[1], 10, 0.8))
    elif s == 4:
        # "I'm sorry!" Bunny says sorry, Matt says it's okay, and they build the tower again together
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; s3 = L[3]["start"]; m3 = marks(sc, 3)
        playroom(ctx, T)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[1]), (TXT["together"], TEAL, s3)])
        pills(ctx, t, [(TXT["hmm"], YT, 0.2, m0[1] - 0.05), (TXT["sorry"], PINK, m0[1], m0[2] - 0.05),
                       (TXT["greatguess"], GREEN, m0[2], s1 - 0.05), (TXT["sorrymatt"], PINK, s1, s2 - 0.05),
                       (TXT["okay"], TEAL, s2, s3 - 0.05), (TXT["again"], ORNG, s3, m3[1] - 0.05),
                       (TXT["together"], GREEN, m3[1], dur + 1)], y=650)
        q_cue(ctx, 540, 960, 1 - ramp(t, m0[1] - 0.3, m0[1]), T)
        if t > m0[2]: sparkles(ctx, T, T0 + m0[2], 540, 960, 200, n=8, life=1.8)
        rb = ease(seq(t, s3 + 0.2, 2.4))
        block_tower(ctx, T, built=5.0, fall=1.0 - rb)
        if t > m3[1] + 0.3:
            sparkles(ctx, T, T0 + m3[1] + 0.3, 540, 1100, 240, n=10, life=2.2)
            floating_hearts(ctx, T, T0 + m3[1] + 0.4, 540, 1000, n=6, life=2.6)
        bxp = lerp(700, BX, ease(seq(t, s3, 1.0)))
        okay = ramp(t, s2, s2 + 0.3) * (1 - ramp(t, s3, s3 + 0.3))
        helpm = (0.5 + 0.5 * math.sin(T * 6)) * ramp(t, s3, s3 + 0.3) * (1 - ramp(t, s3 + 2.6, s3 + 3.0))
        mattw(ctx, T, t, mo, look=0.6, right=0.25 + 1.5 * okay + 0.9 * helpm, left=0.25 + 1.5 * okay,
              hop=hop_at(t, m0[2], 10, 1.0) + hop_at(t, m3[1], 12, 1.2))
        bunny_t(ctx, T, x=bxp, hop=hop_at(t, m0[1], 10, 0.8) + hop_at(t, m3[1], 14, 1.2),
                wave=(2.2 + 0.25 * math.sin(T * 5)) if s1 < t < s2 + 0.4 else None)
        say_bubble(ctx, bxp - 40, 1085, TXT["sorrymatt"], kfrom(t, s1, 0.4) * (1 - ramp(t, s2 + 0.3, s2 + 0.6)), PINK, tail=1)
    elif s == 5:
        # how to say sorry: look at your friend, say I'm sorry, help make it better
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        playroom(ctx, T)
        block_tower(ctx, T, x0=TOWER_X, built=0.0)
        titles(ctx, t, [(TXT["how_t"], PURP, 0.0), (TXT["yourturn"], YT, s1)])
        items = [(TXT["how_t"], PURP, 0.3, m0[1] - 0.05)]
        for j in range(3):
            b = m0[j + 2] - 0.05 if j < 2 else s1 - 0.05
            items.append((TXT["steps"][j], STEPCOL[j], m0[j + 1] - 0.1, b))
        items += [(TXT["yourturn"], YT, s1, m1[1] - 0.05), (TXT["sayit"], PINK, m1[1], s2 - 0.05), (TXT["sorry"], PINK, s2, dur + 1)]
        pills(ctx, t, items, y=650)
        card_row(ctx, t, T, STEP_ICONS, STEPCOL, m0[1:4], s1 - 0.2, labels=TXT["short"])
        lk = ramp(t, m0[1] - 0.1, m0[1] + 0.3) * (1 - ramp(t, m0[2], m0[2] + 0.3))
        say_bubble(ctx, 440, 1120, TXT["sorry"], kfrom(t, s2, 0.4), PINK, tail=-1)
        if t > s2 + 0.5: floating_hearts(ctx, T, T0 + s2 + 0.5, 540, 1180, n=5, life=2.4)
        help_ = (0.5 + 0.5 * math.sin(T * 5)) * ramp(t, m0[3] - 0.1, m0[3] + 0.3) * (1 - ramp(t, s1 - 0.3, s1))
        mattw(ctx, T, t, mo, look=0.3 + 0.6 * lk, right=0.25 + 0.8 * help_ + 1.2 * beat(t, [s2], 1.2),
              hop=beat_hop(t, m0[1:4], 8) + hop_at(t, s2, 10, 1.0))
        bunny_t(ctx, T, hop=beat_hop(t, m0[1:4], 8) + hop_at(t, s2 + 0.4, 12, 1.0))
    elif s == 6:
        # oops 2: painting; Matt shakes his brush... plip! A blue drop lands on Bunny's sun
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        playroom(ctx, T)
        titles(ctx, t, [(TXT["oops2_t"], ORNG, 0.0), (TXT["yourturn"], YT, s2)])
        pills(ctx, t, [(TXT["paint"], TEAL, m0[1] - 0.1, s1 - 0.05), (TXT["shake"], PURP, s1, m1[1] - 0.05),
                       (TXT["plip"], BLUE, m1[1], m1[2] - 0.05), (TXT["drop"], BLUE, m1[2], s2 - 0.05),
                       (TXT["yourturn"], YT, s2, m2[1] - 0.05), (TXT["whatmatt"], PINK, m2[1], dur + 1)], y=650)
        tk = seq(t, 0.4, s1 - 0.2)
        ek = kfrom(t, 0.0, 0.5)
        draw_at(ctx, 405, GROUND + 10, lambda c: easel(c, lambda cc: tree_pic(cc, tk)), 0.95, ek)
        land = m1[1] + 0.05
        draw_at(ctx, 690, GROUND + 10, lambda c: easel(c, lambda cc: (sun_pic(cc, T), blue_spot(cc, kfrom(t, land, 0.25)))), 0.95, ek)
        # brush in Matt's hand; shake, then the drop flies
        shake = math.sin(T * 14) * 0.25 * ramp(t, s1, s1 + 0.2) * (1 - ramp(t, m1[1] - 0.1, m1[1] + 0.1))
        paintm = 0.35 * (0.5 + 0.5 * math.sin(T * 5)) * ramp(t, 0.4, 0.7) * (1 - ramp(t, s1 - 0.3, s1))
        ra = 1.05 + paintm + shake
        hx, hy = matt_hand(MX, ra)
        mattw(ctx, T, t, mo, look=0.5, right=ra, hop=hop_at(t, land + 0.1, 10, 0.8))
        draw_at(ctx, hx, hy, brush, 1.1)
        fp = seq(t, m1[1] - 0.45, 0.5)
        if 0 < fp < 1:
            x0, y0 = hx + 60, hy - 70
            x1, y1 = 690 + DROP_AT[0] * 0.95, GROUND + 10 + (-395 + DROP_AT[1]) * 0.95
            x = lerp(x0, x1, fp); y = lerp(y0, y1, fp) - math.sin(fp * pi) * 200
            ctx.new_path(); ctx.arc(x, y, 20, 0, 2 * pi); ctx.set_source_rgba(*hexc("#2F6FD0")); ctx.fill()
        burst(ctx, 690 + DROP_AT[0] * 0.95, GROUND + 10 + (-395 + DROP_AT[1]) * 0.95, seq(t, land, 0.6), "#4D8FE8", 40)
        q_cue(ctx, 545, 800, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        bunny_t(ctx, T, hop=hop_at(t, land, 12, 0.8))
    elif s == 7:
        # "I'm sorry, Bunny! Let me help." — the drop becomes a blue flower
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        playroom(ctx, T)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[1]), (TXT["better2"], GREEN, s2)])
        pills(ctx, t, [(TXT["seeit"], YT, 0.2, m0[1] - 0.05), (TXT["sorry"], PINK, m0[1], m0[2] - 0.05),
                       (TXT["yes"], GREEN, m0[2], s1 - 0.05), (TXT["sorrybunny"], PINK, s1, m1[1] - 0.05),
                       (TXT["help"], TEAL, m1[1], s2 - 0.05), (TXT["better2"], GREEN, s2, m2[1] - 0.05),
                       (TXT["flower"], BLUE, m2[1], dur + 1)], y=650)
        q_cue(ctx, 545, 800, 1 - ramp(t, m0[1] - 0.3, m0[1]), T)
        fl = seq(t, m2[1] - 0.6, 2.0)
        draw_at(ctx, 405, GROUND + 10, lambda c: easel(c, lambda cc: tree_pic(cc, 1.0)), 0.95)
        draw_at(ctx, 690, GROUND + 10, lambda c: easel(c, lambda cc: (sun_pic(cc, T), blue_spot(cc, 1.0, fl, T))), 0.95)
        fx, fy = 690 + DROP_AT[0] * 0.95, GROUND + 10 + (-395 + DROP_AT[1]) * 0.95
        if t > m0[2]: sparkles(ctx, T, T0 + m0[2], 545, 820, 160, n=6, life=1.6)
        if fl > 0.4:
            glow(ctx, fx, fy, 90, 0.7 * ramp(fl, 0.4, 0.7), T, "#DDEBFF")
            sparkles(ctx, T, T0 + m2[1] + 0.3, fx, fy + 40, 110, n=8, life=2.0)
            floating_hearts(ctx, T, T0 + m2[1] + 0.6, 540, 1100, n=5, life=2.4)
        paint = 0.35 * (0.5 + 0.5 * math.sin(T * 5)) * ramp(t, m1[1], m1[1] + 0.3) * (1 - ramp(t, m2[1] + 1.4, m2[1] + 1.8))
        ra = 1.05 + paint
        hx, hy = matt_hand(MX, ra)
        mattw(ctx, T, t, mo, look=0.6, right=ra, hop=hop_at(t, m2[1] + 0.8, 12, 1.2))
        draw_at(ctx, hx, hy, brush, 1.1)
        say_bubble(ctx, MX + 200, 930, TXT["sorrybunny"], kfrom(t, s1, 0.4) * (1 - ramp(t, m1[1] + 0.5, m1[1] + 0.8)), PINK, tail=-1)
        bunny_t(ctx, T, hop=hop_at(t, m2[1] + 0.8, 14, 1.2), wave=(2.2 + 0.3 * math.sin(T * 5)) if t > m2[1] + 0.8 else None)
    elif s == 8:
        # oops 3: Matt rolls the red ball; Bunny grabs it without asking
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        playroom(ctx, T)
        titles(ctx, t, [(TXT["oops3_t"], ORNG, 0.0), (TXT["yourturn"], YT, s2)])
        pills(ctx, t, [(TXT["roll"], RED, m0[1] - 0.1, s1 - 0.05), (TXT["grab"], PURP, s1, m1[1] - 0.05),
                       (TXT["noask"], ORNG, m1[1], s2 - 0.05), (TXT["yourturn"], YT, s2, m2[1] - 0.05),
                       (TXT["whatdo"], PINK, m2[1], dur + 1)], y=650)
        rx = 420 + 110 * math.sin(T * 1.6)
        gp = ease(seq(t, s1 + 0.2, 0.9))
        bx_hold, by_hold = BX - 10, GROUND - 95
        x = lerp(rx, bx_hold, gp); y = lerp(GROUND - 30, by_hold, gp) - math.sin(gp * pi) * 120
        q_cue(ctx, 540, 960, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        roll_arm = 0.25 + 0.6 * (0.5 + 0.5 * math.sin(T * 1.6)) * (1 - gp)
        mattw(ctx, T, t, mo, look=0.5, right=roll_arm, hop=hop_at(t, s1 + 1.0, 10, 0.8))
        bunny_t(ctx, T, hop=hop_at(t, s1 + 0.6, 12, 0.8), wave=2.6 if gp > 0.6 else None)
        ball(ctx, x, y, 58, -x / 58)
    elif s == 9:
        # "I'm sorry!" and give it back; then they take turns rolling the ball. Friends again!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        playroom(ctx, T)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[1]), (TXT["turns_t"], TEAL, s1)])
        pills(ctx, t, [(TXT["hmm"], YT, 0.2, m0[1] - 0.05), (TXT["sorry"], PINK, m0[1], m0[2] - 0.05),
                       (TXT["giveback"], TEAL, m0[2], m0[3] - 0.05), (TXT["wonderful"], GREEN, m0[3], s1 - 0.05),
                       (TXT["turns"], TEAL, s1, m1[1] - 0.05), (TXT["tobunny"], PURP, m1[1], m1[2] - 0.05),
                       (TXT["tomatt"], BLUE, m1[2], s2 - 0.05), (TXT["friends"], PINK, s2, dur + 1)], y=650)
        q_cue(ctx, 540, 960, 1 - ramp(t, m0[1] - 0.3, m0[1]), T)
        HOLD = (BX - 10, GROUND - 95); MSPOT = (330, GROUND - 30); BSPOT = (760, GROUND - 30)
        g1 = ease(seq(t, m0[2], 1.1)); g2 = ease(seq(t, m1[1], 1.2)); g3 = ease(seq(t, m1[2], 1.2))
        if g1 < 1:
            x = lerp(HOLD[0], MSPOT[0], g1); y = lerp(HOLD[1], MSPOT[1], g1) - math.sin(g1 * pi) * 40
        elif g2 < 1 or t < m1[2]:
            x = lerp(MSPOT[0], BSPOT[0], g2); y = MSPOT[1]
        else:
            x = lerp(BSPOT[0], MSPOT[0], g3); y = MSPOT[1]
        if t > m0[3]: sparkles(ctx, T, T0 + m0[3], 540, 960, 200, n=8, life=1.8)
        if t > s2:
            floating_hearts(ctx, T, T0 + s2, 540, 1100, n=6, life=2.6)
            sparkles(ctx, T, T0 + s2 + 0.2, 540, 1000, 240, n=10, life=2.2)
        push_m = beat(t, [m1[2] + 0.1], 0.7)
        mattw(ctx, T, t, mo, look=0.6, right=0.25 + 0.7 * beat(t, [m1[1] + 0.1], 0.7) + 0.6 * push_m + 1.6 * ramp(t, s2, s2 + 0.3),
              left=0.25 + 1.6 * ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 12, 1.4) + hop_at(t, m0[3], 10, 0.8))
        bunny_t(ctx, T, hop=hop_at(t, s2, 14, 1.4) + hop_at(t, m1[1] + 1.0, 10, 0.8),
                wave=2.6 if t < m0[2] else ((2.2 + 0.3 * math.sin(T * 6)) if t > s2 else None))
        say_bubble(ctx, BX - 60, 1110, TXT["sorry"], kfrom(t, m0[1], 0.4) * (1 - ramp(t, m0[3], m0[3] + 0.3)), PINK, tail=1)
        ball(ctx, x, y, 58, -x / 58)
    elif s == 10:
        # making up: hug, high five, play together; your turn: big hug, high five
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        playroom(ctx, T)
        titles(ctx, t, [(TXT["makeup_t"], CORAL, 0.0), (TXT["yourturn"], YT, s1), (TXT["great_t2"], GREEN, s2)])
        items = [(TXT["makeup1"], CORAL, 0.3, m0[1] - 0.05)]
        for j in range(3):
            b = m0[j + 2] - 0.05 if j < 2 else s1 - 0.05
            items.append((TXT["ways"][j], WAYCOL[j], m0[j + 1] - 0.1, b))
        items += [(TXT["yourturn"], YT, s1, m1[1] - 0.05), (TXT["hugyou"], CORAL, m1[1], m1[2] - 0.05),
                  (TXT["five"], PURP, m1[2], s2 - 0.05), (TXT["great"], GREEN, s2, dur + 1)]
        pills(ctx, t, items, y=650)
        rowk = 1 - ramp(t, s1 - 0.3, s1)
        if rowk > 0:
            ctx.push_group()
            card_row(ctx, t, T, WAY_ICONS, WAYCOL, m0[1:4], s1 + 5)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(rowk)
        # your turn: the hug card, then the high-five card, big in the middle
        for j, (a, b) in ((0, (m1[1] - 0.1, m1[2] - 0.1)), (1, (m1[2] - 0.1, s2 + 0.2))):
            k = kfrom(t, a, 0.45) * (1 - ramp(t, b - 0.2, b))
            if k > 0:
                glow(ctx, 540, 960, 200, k * (0.6 + 0.4 * math.sin(T * 4)), T, "#FFF2B8")
                pop(ctx, 540, 960, k, 0.9 + 0.04 * math.sin(T * 2 * pi * 0.9), lambda c, j=j: icon_card(c, WAY_ICONS[j], WAYCOL[j], T, 150))
        if t > s2:
            sparkles(ctx, T, T0 + s2, 540, 960, 220, n=10, life=2.2)
            floating_hearts(ctx, T, T0 + s2 + 0.2, 540, 1150, n=6, life=2.4)
        # Matt and Bunny hug when "hug" is named, high five, then play
        hug = ramp(t, m0[1] - 0.2, m0[1] + 0.4) * (1 - ramp(t, m0[2] - 0.4, m0[2]))
        five = ramp(t, m0[2] - 0.1, m0[2] + 0.3) * (1 - ramp(t, m0[3] - 0.3, m0[3]))
        five2 = ramp(t, m1[2] - 0.1, m1[2] + 0.3) * (1 - ramp(t, s2 + 0.4, s2 + 0.8))
        bxp = lerp(BX, 360, hug)
        mxp = lerp(MX, 230, hug)
        if hug > 0.05: floating_hearts(ctx, T, T0 + m0[1], 300, 1000, n=4, life=2.0)
        f = max(five, five2)
        mattw(ctx, T, t, mo, x=mxp, look=0.6, right=0.25 + 0.9 * hug + 2.3 * f, left=0.25 + 0.4 * hug,
              hop=hop_at(t, s2, 12, 1.4) + beat_hop(t, [m0[2]], 10))
        bunny_t(ctx, T, x=bxp, wave=2.5 if f > 0.5 else ((2.2 + 0.3 * math.sin(T * 6)) if t > s2 else None),
                hop=hop_at(t, s2, 14, 1.4) + beat_hop(t, [m0[2], m0[3]], 10))
        if f > 0.5: sparkles(ctx, T, T0 + (m0[2] if five > 0.5 else m1[2]), 560, 1120, 90, n=6, life=1.2)
        pk = ramp(t, m0[3] - 0.1, m0[3] + 0.3) * (1 - ramp(t, s1 - 0.3, s1))
        if pk > 0:
            bxx = 540 + 150 * math.sin(T * 1.8)
            draw_at(ctx, 0, 0, lambda c: ball(c, bxx, GROUND - 30, 58, -bxx / 58), 1.0, pk)
    elif s == 11:
        # recap: three badges one by one, then a heart badge for making up
        m0 = marks(sc, 0); s1 = L[1]["start"]
        playroom(ctx, T)
        title(ctx, TXT["rem_t"], t, PINK)
        PX = [(180, 895), (415, 805), (655, 805), (862, 895)]
        icons = STEP_ICONS + [icon_hug]; cols = STEPCOL + [CORAL]
        labs = TXT["short"] + [TXT["ways"][0]]
        ins = [m0[1], m0[2], m0[3], s1]
        for j in range(4):
            k = kfrom(t, ins[j] - 0.1, 0.45)
            if k <= 0: continue
            lit = beat(t, [ins[j] + 0.2], 0.9) + 0.3 * ramp(t, s1, s1 + 0.4)
            x, y0 = PX[j]; y = y0 + 6 * math.sin(T * 2 + j)
            if lit > 0: glow(ctx, x, y, 120, min(1, lit), T, "#FFF2B8")
            pop(ctx, x, y, k, 0.66 + 0.04 * min(1, lit), lambda c, j=j: icon_card(c, icons[j], cols[j], T, 150, min(1, lit)))
            label_tag(ctx, x, y0 + 140, labs[j], cols[j], k, maxw=200)
        items = [(TXT["rem_t"], PINK, 0.3, m0[1] - 0.15)]
        items += [(TXT["steps"][j], STEPCOL[j], m0[j + 1] - 0.1, (m0[j + 2] - 0.05) if j < 2 else s1 - 0.05) for j in range(3)]
        items.append((TXT["makeup"], CORAL, s1, dur + 1))
        pills(ctx, t, items, y=650)
        if t > s1: floating_hearts(ctx, T, T0 + s1, 540, 1200, n=5, life=2.4)
        mattw(ctx, T, t, mo, look=0.4, left=0.25 + 1.9 * ramp(t, s1, s1 + 0.3), right=0.25 + 1.9 * ramp(t, s1, s1 + 0.3),
              hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, m0[1:4], 10))
        bunny_t(ctx, T, hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, m0[1:4], 10))
    else:
        # goodbye: the rain stops and a rainbow fills the window
        m0 = marks(sc, 0); s1 = L[1]["start"]
        rb = ease(seq(t, m0[1] - 0.4, 1.4))
        playroom(ctx, T, rain=1 - ease(seq(t, 0.2, 1.2)), rainbow=rb)
        block_tower(ctx, T)
        glow(ctx, 540, 1200, 260, 0.5, T, "#FFE9A8")
        title(ctx, TXT["bye_t"], t, PINK)
        pills(ctx, t, [(TXT["stopped"], BLUE, 0.3, m0[1] - 0.05), (TXT["rainbow"], PURP, m0[1], s1 - 0.05),
                       (TXT["bye"], PINK, s1, dur + 1)], y=650)
        if t > m0[1]: sparkles(ctx, T, T0 + m0[1] + 0.3, 540, 420, 300, n=10, life=2.4)
        floating_hearts(ctx, T, T0 + s1, 540, 1050, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 540, 1050, n=6, life=3.0)
        mattw(ctx, T, t, mo, wave_on=ramp(t, s1 - 0.3, s1), look=0.4, hop=hop_at(t, m0[1], 10, 1.0))
        bunny_t(ctx, T, wave=(2.2 + 0.3 * math.sin(T * 5)) if t > s1 - 0.3 else None, hop=hop_at(t, m0[1], 12, 1.0))
