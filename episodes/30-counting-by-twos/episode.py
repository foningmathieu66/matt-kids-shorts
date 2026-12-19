"""Episode 30: Counting by Twos with Matt — a game episode in a sunny backyard.
A clothesline stretches across a sunny backyard with a white picket fence. The hook:
a big pair of striped socks swings onto the line with a glowing "2". Counting by
twos means counting two at a time: on a number board 2, 4, 6, 8 and 10 light up.
Then four little games: Sock Match (pairs of socks go up on the line: 2, 4, 6, and
the children count along), What's Missing? (rain boots on a shelf tagged 2, 4, ?, 8),
Hop by Twos (Bunny hops on the even stepping stones, then everyone jumps along),
and What Comes Next? (mittens on the line: 2, 4, 6, ... 8!). Ten little ducks walk
to the pond two by two, a recap with number cards, and a sunny goodbye."""
from lib import *

TITLE = "Counting by Twos with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Your-turn answers open the next scene with "Let's see...", so the scene change
# gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, let's count by twos!"),
    (1, N, "Look! Two cozy socks!|One pair makes two!"),
    (2, N, "To count by twos,|we count two at a time."),
    (2, N, "Two,|four,|six,|eight,|ten!"),
    (2, M, "Let's play some games!"),
    (3, N, "Game one: Sock match!|Socks come in pairs."),
    (3, N, "Let's hang them up.|Two,|four,|six!"),
    (3, M, "Six socks on the line!"),
    (4, N, "Your turn!|Count the socks by twos."),
    (4, N, "Two,|four,|six!|Great job!"),
    (5, N, "Game two: What's missing?"),
    (5, N, "Rain boots, two by two.|Two,|four,|hmm...|eight."),
    (5, N, "Which number is missing?|Your turn!"),
    (6, N, "Let's see...|Six!"),
    (6, N, "Two,|four,|six,|eight!"),
    (6, M, "You found it!"),
    (7, N, "Game three: Hop by twos!|Bunny hops on the stepping stones."),
    (7, N, "Two,|four,|six,|eight,|ten!"),
    (8, N, "Your turn!|Jump with Bunny!"),
    (8, N, "Two,|four,|six,|eight,|ten!|Great job!"),
    (8, M, "What a good jumper!"),
    (9, N, "Game four: What comes next?"),
    (9, N, "Mittens on the line.|Two,|four,|six..."),
    (9, N, "What comes next?|Your turn!"),
    (10, N, "Let's see...|Eight!"),
    (10, M, "Eight! And then, ten!"),
    (11, N, "Little ducks walk to the pond,|two by two."),
    (11, N, "Two,|four,|six,|eight,|ten!"),
    (11, M, "Ten little ducks! Quack, quack!"),
    (12, N, "Let's remember!|We count two at a time."),
    (12, N, "Two,|four,|six,|eight,|ten!"),
    (12, M, "Counting by twos! Hooray!"),
    (13, N, "Socks on the line,|swaying in the sun."),
    (13, N, "Bye-bye, friends!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Count by Twos", title2="Two at a Time", g1="Game one!", g2="Game two!", g3="Game three!", g4="Game four!", hook="How many socks?", topic="Let's count by twos!", twosocks="Two socks!",
    pair="One pair = 2", nums=[str(i) for i in range(1, 11)], q="?",
    bytwos="Count by twos", twoatatime="Two at a time!", games="Let's play!",
    game1_t="Sock Match!", pairs="Socks come in pairs", hang="Let's hang them up!", sixsocks="Six socks!",
    yourturn="Your Turn!", countsocks="Count by twos!", great="Great job!",
    game2_t="What's Missing?", boots="Rain boots, two by two", hmm="Hmm...", missing="Which number is missing?",
    letssee="Let's see...", six="Six!", found="You found it!",
    game3_t="Hop by Twos!", hop="Bunny hops on the stones", jump="Jump with Bunny!", jumper="Good jumping!",
    game4_t="What Comes Next?", mittens="Mittens on the line", next="What comes next?", eight="Eight!",
    thenten="And then, ten!",
    ducks_t="Two by Two", ducks="Ducks walk two by two", tenducks="Ten little ducks!", quack="Quack, quack!",
    rem_t="Let's Remember!", rem="Two at a time!", plus2="+2", hooray="Counting by twos! Hooray!",
    bye_t="Bye-Bye, Friends!", sockline="Socks on the line", sun="Swaying in the sun", bye="Bye-bye, friends!",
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

def titles(ctx, t, items):
    """items: (label, color, t_on); each title replaces the one before it."""
    for i, (lab, col, a) in enumerate(items):
        b = items[i + 1][2] if i + 1 < len(items) else 1e9
        if not (a <= t < b): continue
        ctx.push_group(); title(ctx, lab, (t - a + 0.1) if a > 0 else 5.0, col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, b - 0.4, b))

def q_cue(ctx, x, y, k, T, s=1.0):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 78, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(9); c.stroke()
        text(c, TXT["q"], 0, 38, 112, YT)
    glow(ctx, x, y, 130 * s, 0.6 * k, T, "#FFE3EC")
    pop(ctx, x, y, k, s * (1 + 0.06 * math.sin(T * 2 * pi * 0.9)), d)

def fly(ctx, t, t0, d, p0, p1, f, s0=1.0, s1=1.0, arc_h=220):
    p = seq(t, t0, d)
    if p <= 0: return 0.0
    e = ease(p)
    x = lerp(p0[0], p1[0], e); y = lerp(p0[1], p1[1], e) - arc_h * math.sin(pi * e)
    if p < 1: draw_at(ctx, x, y, f, lerp(s0, s1, e), 1.0)
    return p

# ---------------- colors and layout ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, TEAL, PURP, RED = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                      "#E89A12", "#1E9AA0", "#8A5CC8", "#E5533D")
NUMCOL = {2: RED, 4: ORNG, 6: GREEN, 8: BLUE, 10: PURP}
MX, MS = 170, 0.7
BX, BS = 870, 0.5
CHEER = 2.5   # arm angle for hands up

def mattw(ctx, T, mo, x=MX, s=MS, left=0.25, right=0.25, hop=0.0, look=0.0, wave_on=0.0, cheer=0.0):
    l = left + (CHEER - left) * cheer
    r = right + (CHEER - right) * cheer
    r = r + (wave_angle(T) - r) * wave_on
    matt(ctx, x, GROUND, s, T, left=l, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None):
    bunny(ctx, x, GROUND, s, T, wave=wave, hop=hop, flip=True)

def bwave(T):
    return 2.2 + 0.3 * math.sin(T * 5)

# ---------------- the backyard ----------------
_rng = np.random.default_rng(30)
GRASS_FL = [(int(x), int(y)) for x, y in zip(_rng.uniform(20, 1060, 24), _rng.uniform(1620, 1900, 24))]
POST_L, POST_R, LINE_Y, SAG = 60, 1020, 770, 40

def line_y(x):
    u = (x - 540) / 480
    return LINE_Y + SAG * (1 - u * u)

def backyard(ctx, T, rope=True):
    g = cairo.LinearGradient(0, 0, 0, 1300)
    g.add_color_stop_rgb(0, *hexc("#9FD8F7")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF5E0")[:3])
    ctx.set_source(g); ctx.paint()
    for r, a in ((150, 0.12), (110, 0.2)):
        ctx.new_path(); ctx.arc(120, 170, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(120, 170, 75, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    for x0, y, s, sp in ((200, 440, 0.8, 6), (820, 380, 0.7, 5), (520, 600, 0.55, 7)):
        x = (x0 + T * sp) % 1450 - 200
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # far hedge and a round tree
    ctx.new_path(); ctx.move_to(0, 1180)
    for i in range(12):
        ctx.curve_to(i * 95 + 20, 1120, i * 95 + 75, 1120, (i + 1) * 95, 1180)
    ctx.line_to(1080, 1300); ctx.line_to(0, 1300); ctx.close_path(); ctx.set_source_rgba(*hexc("#7CC36E")); ctx.fill()
    # picket fence
    for i in range(14):
        x = 10 + i * 78
        ctx.new_path(); ctx.move_to(x, 1340); ctx.line_to(x, 1190); ctx.line_to(x + 27, 1162); ctx.line_to(x + 54, 1190)
        ctx.line_to(x + 54, 1340); ctx.close_path(); fs(ctx, "#FFFDF7", "#C9BBA8", 4)
    for y in (1210, 1290):
        ctx.rectangle(0, y, W, 20); ctx.set_source_rgba(*hexc("#F3ECE0")); ctx.fill()
    # lawn
    ctx.new_path(); ctx.move_to(0, 1330); ctx.curve_to(300, 1300, 760, 1320, 1080, 1340)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#8FD07A")); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1560); ctx.curve_to(360, 1530, 700, 1560, 1080, 1540)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#7FC46B")); ctx.fill()
    for i, (x, y) in enumerate(GRASS_FL):
        c = ("#FFFFFF", "#FFD3E0", "#FFF3A0")[i % 3]
        sway = math.sin(T * 1.2 + i) * 2
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + sway + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.new_path(); ctx.arc(x + sway, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
    if rope:
        for px in (POST_L, POST_R):
            rrect(ctx, px - 16, LINE_Y - 30, 32, 1440 - LINE_Y + 30, 10); fs(ctx, "#B98A5E", "#7A5634", 4)
            rrect(ctx, px - 40, LINE_Y - 34, 80, 22, 8); fs(ctx, "#A87A50", "#7A5634", 4)
        ctx.new_path(); ctx.move_to(POST_L, LINE_Y)
        for i in range(1, 41):
            x = POST_L + i * (POST_R - POST_L) / 40
            ctx.line_to(x, line_y(x))
        ctx.set_source_rgba(*hexc("#FFFFFF")); ctx.set_line_width(7); ctx.stroke_preserve()
        ctx.set_source_rgba(*hexc("#B9AFA6", 0.6)); ctx.set_line_width(2); ctx.stroke()

def lawn_view(ctx, T):
    """the same backyard seen from a little higher: a wide lawn to play on"""
    g = cairo.LinearGradient(0, 0, 0, 860)
    g.add_color_stop_rgb(0, *hexc("#9FD8F7")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF5E0")[:3])
    ctx.set_source(g); ctx.paint()
    for r, a in ((150, 0.12), (110, 0.2)):
        ctx.new_path(); ctx.arc(120, 170, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(120, 170, 75, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    for x0, y, s, sp in ((200, 440, 0.7, 6), (820, 380, 0.6, 5)):
        x = (x0 + T * sp) % 1450 - 200
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 760)
    for i in range(16):
        ctx.curve_to(i * 70 + 15, 720, i * 70 + 55, 720, (i + 1) * 70, 760)
    ctx.line_to(1080, 860); ctx.line_to(0, 860); ctx.close_path(); ctx.set_source_rgba(*hexc("#7CC36E")); ctx.fill()
    for i in range(28):
        x = 4 + i * 39
        ctx.new_path(); ctx.move_to(x, 850); ctx.line_to(x, 785); ctx.line_to(x + 13, 772); ctx.line_to(x + 26, 785)
        ctx.line_to(x + 26, 850); ctx.close_path(); fs(ctx, "#FFFDF7", "#C9BBA8", 3)
    ctx.rectangle(0, 800, W, 10); ctx.set_source_rgba(*hexc("#F3ECE0")); ctx.fill()
    g = cairo.LinearGradient(0, 840, 0, H)
    g.add_color_stop_rgb(0, *hexc("#A2D98C")[:3]); g.add_color_stop_rgb(1, *hexc("#7FC46B")[:3])
    ctx.new_path(); ctx.move_to(0, 845); ctx.curve_to(360, 830, 720, 850, 1080, 840)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source(g); ctx.fill()
    for i, (x, y) in enumerate(GRASS_FL):
        c = ("#FFFFFF", "#FFD3E0", "#FFF3A0")[i % 3]
        sway = math.sin(T * 1.2 + i) * 2
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + sway + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.new_path(); ctx.arc(x + sway, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()

# ---------------- props ----------------
SOCKS = [("#E8504A", "#FFFFFF"), ("#2F78C4", "#FFD23F"), ("#3FA34D", "#FFFFFF"), ("#8A5CC8", "#FFB3C6"),
         ("#E0742A", "#7FE0D6")]

def sock_path(c):
    c.new_path(); c.move_to(-32, 0); c.line_to(32, 0); c.line_to(32, 108)
    c.curve_to(40, 126, 70, 122, 84, 140); c.curve_to(98, 160, 86, 184, 60, 184)
    c.line_to(-6, 184); c.curve_to(-36, 184, -36, 158, -32, 136); c.close_path()

def sock(c, col, stripe):
    sock_path(c); fs(c, col, "#4A3B35", 5)
    c.save(); sock_path(c); c.clip()
    for y in (16, 44, 72):
        c.rectangle(-40, y, 80, 13); c.set_source_rgba(*hexc(stripe)); c.fill()
    c.new_path(); c.arc(70, 165, 26, 0, 2 * pi); c.set_source_rgba(*hexc(stripe, 0.9)); c.fill()
    c.restore()
    sock_path(c); c.set_source_rgba(*hexc("#4A3B35", 0.55)); c.set_line_width(5); c.stroke()

def pin(c):
    rrect(c, -9, -20, 18, 36, 5); fs(c, "#E2B67C", "#8A6236", 3)

def mitten(c, col, cuff):
    c.save(); c.translate(-30, 92); c.rotate(-0.6)
    rrect(c, -14, -44, 28, 56, 14); fs(c, col, "#4A3B35", 5); c.restore()
    rrect(c, -34, 26, 68, 128, 34); fs(c, col, "#4A3B35", 5)
    ellipse(c, -12, 70, 8, 22, 0.1); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    rrect(c, -38, 0, 76, 36, 12); fs(c, cuff, "#4A3B35", 5)
    for i in range(4):
        c.new_path(); c.arc(-26 + i * 17.5, 18, 5, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.8); c.fill()

MITTENS = [("#E8504A", "#FFFFFF"), ("#F2B705", "#2F78C4"), ("#1E9AA0", "#FFD23F"), ("#D9467A", "#FFFFFF"),
           ("#3FA34D", "#FFD23F")]

def boot(c, col):
    c.new_path(); c.move_to(-34, -150); c.line_to(26, -150); c.line_to(26, -44)
    c.curve_to(30, -34, 62, -36, 66, -14); c.line_to(66, 0); c.line_to(-34, 0); c.close_path()
    fs(c, col, "#4A3B35", 5)
    rrect(c, -38, -158, 68, 22, 8); fs(c, col, "#4A3B35", 4)
    c.rectangle(-34, -10, 100, 10); c.set_source_rgba(*hexc("#4A3B35", 0.7)); c.fill()
    ellipse(c, -16, -100, 7, 30); c.set_source_rgba(1, 1, 1, 0.45); c.fill()

BOOTS = ["#F2C200", "#E8504A", "#2F78C4", "#3FA34D"]

def duck(c, T, seed=0):
    w = math.sin(T * 3 + seed) * 0.08
    c.save(); c.rotate(w)
    ellipse(c, 0, 0, 48, 32); fs(c, "#FFD84A", "#B88A10", 4)
    ellipse(c, -6, -2, 24, 15, -0.3); c.set_source_rgba(*hexc("#F7C21E")); c.fill()
    c.new_path(); c.move_to(-46, -6); c.line_to(-64, -20); c.line_to(-44, 6); c.close_path(); fs(c, "#FFD84A", "#B88A10", 3)
    c.new_path(); c.arc(30, -34, 24, 0, 2 * pi); fs(c, "#FFD84A", "#B88A10", 4)
    ellipse(c, 56, -30, 15, 7); fs(c, "#F28A1E", "#B85A10", 3)
    c.new_path(); c.arc(36, -40, 5, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
    c.new_path(); c.arc(34, -42, 1.8, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
    c.new_path(); c.arc(26, -28, 6, 0, 2 * pi); c.set_source_rgba(*hexc("#F28C9B", 0.5)); c.fill()
    c.restore()

def badge(c, s, col, r=56):
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(r * 0.14); c.stroke()
    fit_text(c, s, 0, r * 0.42, r * 1.2, r * 1.5, "#FFFFFF")

def num_badge(ctx, x, y, n, k, T, r=56, lit=0.0):
    if k <= 0: return
    col = NUMCOL.get(n, "#9A8FA8")
    if lit > 0: glow(ctx, x, y, r * 1.7, min(1, lit), T, "#FFF2B8")
    pop(ctx, x, y + 4 * math.sin(T * 2 + n), k, 1 + 0.12 * min(1, lit), lambda c: badge(c, TXT["nums"][n - 1], col, r))

def q_badge(ctx, x, y, k, T, r=56):
    if k <= 0: return
    glow(ctx, x, y, r * 1.8, 0.6 * k, T, "#FFE3EC")
    def d(c):
        c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(8); c.set_dash([14, 9]); c.stroke(); c.set_dash([])
        text(c, TXT["q"], 0, r * 0.45, r * 1.3, YT)
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

def hang_pair(ctx, cx, T, f, k, s=1.0, gap=46, seed=0, lit=0.0):
    """two items hanging from the clothesline at cx; k 0..1 drops them in from above"""
    if k <= 0: return
    e = ease_out(k)
    for j, dx in enumerate((-gap, gap)):
        x = cx + dx * s
        y = line_y(x) - 140 * (1 - e)
        sw = 0.05 * math.sin(T * 1.6 + seed + j * 0.7) + 0.1 * (1 - e) * math.sin(T * 9)
        if lit > 0:
            glow(ctx, x, y + 90 * s, 90 * s, min(1, lit) * 0.8, T, "#FFF2B8")
        draw_at(ctx, x, y - 4, f, s, min(1, k * 2), sw)
        draw_at(ctx, x, y, pin, s, min(1, k * 2))

def sock_f(i):
    return lambda c: sock(c, *SOCKS[i % 5])

def mitten_f(i):
    return lambda c: mitten(c, *MITTENS[i % 5])

def stone(c, s, lit, col):
    ellipse(c, 4, 8, 72, 52); c.set_source_rgba(0, 0, 0, 0.1); c.fill()
    ellipse(c, 0, 0, 72, 52)
    if lit > 0:
        fs(c, col, "#4A3B35", 5)
    else:
        fs(c, "#D8D2CA", "#8E857C", 5)
    ellipse(c, -22, -18, 22, 9, -0.2); c.set_source_rgba(1, 1, 1, 0.4); c.fill()
    fit_text(c, s, 0, 22, 62, 100, "#FFFFFF" if lit > 0 else "#7A7068")

STONES = [(205, 930), (370, 930), (535, 930), (700, 930), (865, 930),
          (330, 1075), (470, 1075), (610, 1075), (750, 1075), (890, 1075)]
BOARD = [(190, 820), (365, 820), (540, 820), (715, 820), (890, 820),
         (190, 975), (365, 975), (540, 975), (715, 975), (890, 975)]

def stones(ctx, t, T, lit_times, k=1.0):
    """lit_times: dict number -> time it lights"""
    for i, (x, y) in enumerate(STONES):
        n = i + 1
        lt = lit_times.get(n)
        lit = 1.0 if (lt is not None and t >= lt) else 0.0
        pulse = beat(t, [lt + 0.1], 0.6) if lt is not None else 0.0
        sz = 0.86 if y < 1000 else 0.84
        draw_at(ctx, x, y, lambda c, n=n, lit=lit: stone(c, TXT["nums"][n - 1], lit, NUMCOL.get(n, "#9A8FA8")),
                sz * k * (1 + 0.12 * pulse), min(1, k * 1.5))

def paw(c):
    c.new_path(); c.arc(0, 10, 22, 0, 2 * pi); fs(c, "#FFB3C6", "#C0507A", 4)
    for dx, dy in ((-22, -18), (0, -28), (22, -18)):
        c.new_path(); c.arc(dx, dy, 10, 0, 2 * pi); fs(c, "#FFB3C6", "#C0507A", 3)

def hopper(ctx, t, T, ms, start=(870, 1190)):
    """a pink paw print hops from stone to stone landing on 2, 4, 6, 8, 10 at the marks"""
    pts = [start] + [(STONES[n - 1][0], STONES[n - 1][1] - 70) for n in (2, 4, 6, 8, 10)]
    if t < ms[0] - 0.45:
        draw_at(ctx, pts[0][0], pts[0][1], paw, 1.0, kfrom(t, 0.2, 0.5))
        return
    for i in range(5):
        a = ms[i] - 0.45; b = ms[i]
        nxt = ms[i + 1] - 0.45 if i < 4 else 1e9
        if a <= t < b:
            p = ease((t - a) / 0.45)
            x = lerp(pts[i][0], pts[i + 1][0], p); y = lerp(pts[i][1], pts[i + 1][1], p) - 150 * math.sin(pi * p)
            draw_at(ctx, x, y, paw, 1.0); return
        if b <= t < nxt:
            sq = 1 + 0.15 * beat(t, [b + 0.1], 0.35)
            draw_at(ctx, pts[i + 1][0], pts[i + 1][1], paw, sq); return

def shelf(ctx):
    rrect(ctx, 225, 1030, 725, 30, 10); fs(ctx, "#C58E5A", "#7A5634", 4)
    for x in (265, 910):
        rrect(ctx, x - 12, 1058, 24, 70, 6); fs(ctx, "#A87A50", "#7A5634", 4)

BOOTX = [325, 490, 655, 820]

def boots_pair(ctx, cx, T, i, k, lit=0.0):
    if k <= 0: return
    if lit > 0: glow(ctx, cx, 950, 120, min(1, lit) * 0.8, T, "#FFF2B8")
    for j, dx in enumerate((-40, 34)):
        draw_at(ctx, cx + dx, 1032 - 40 * (1 - ease_out(k)), lambda c: boot(c, BOOTS[i]), 1.0, min(1, k * 2))

def pond(ctx, T):
    ellipse(ctx, 560, 1010, 400, 160); fs(ctx, "#8ED3F2", "#5AA8CC", 6)
    ellipse(ctx, 560, 1000, 340, 118); ctx.set_source_rgba(*hexc("#A9E1F7")); ctx.fill()
    for i in range(4):
        p = (T * 0.4 + i / 4) % 1.0
        ellipse(ctx, 400 + i * 90, 990 + (i % 2) * 40, 30 + 50 * p, 8 + 12 * p)
        ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - p)); ctx.set_line_width(3); ctx.stroke()
    for x, y in ((190, 930), (930, 1060)):
        for k in range(3):
            rrect(ctx, x - 6 + k * 14, y - 70 + k * 8, 10, 80 - k * 8, 5); ctx.set_source_rgba(*hexc("#5DAE4F")); ctx.fill()

DUCKX = [320, 450, 580, 710, 840]

def big_card(c, s, col):
    rrect(c, -72, -82, 144, 164, 30); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(9); c.stroke()
    fit_text(c, s, 0, 40, 110, 120, col)

def arrow_plus(c):
    c.new_path(); c.arc(0, 30, 60, pi * 1.15, pi * 1.85)
    c.set_source_rgba(*hexc(GOLD)); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ax, ay = 60 * math.cos(pi * 1.85), 30 + 60 * math.sin(pi * 1.85)
    c.new_path(); c.move_to(ax + 4, ay + 18); c.line_to(ax + 8, ay - 6); c.line_to(ax - 14, ay - 2); c.close_path()
    c.set_source_rgba(*hexc(GOLD)); c.fill()
    text(c, TXT["plus2"], 0, -24, 40, GOLD)

def jump_cue(c):
    c.new_path(); c.arc(0, 0, 100, 0, 2 * pi); c.set_source_rgba(*hexc(PINK)); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(10); c.stroke()
    c.new_path(); c.move_to(0, -62); c.line_to(44, -10); c.line_to(16, -10); c.line_to(16, 50); c.line_to(-16, 50)
    c.line_to(-16, -10); c.line_to(-44, -10); c.close_path(); c.set_source_rgba(1, 1, 1, 1); c.fill()

# ---------------- scenes ----------------
SOCKX3 = [370, 590, 810]
MITX5 = [150, 330, 510, 690, 870]
MITY = [205, 370, 535, 700, 865]

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big pair of striped socks swings onto the line, a glowing 2
        s1 = L[1]["start"]; m2 = marks(sc, 2)
        backyard(ctx, T)
        glow(ctx, 560, 990, 270, 0.55 + 0.2 * math.sin(T * 3), T, "#FFF2B8")
        hang_pair(ctx, 520, T, sock_f(0), kfrom(t, 0.0, 0.5), 1.8, 48, lit=0.0)
        num_badge(ctx, 545, 1230, 2, kfrom(t, 0.35, 0.45), T, 70, lit=0.6 + beat(t, m2, 0.8))
        sparkles(ctx, T, T0 + 0.15, 540, 930, 230, n=8, life=2.0)
        if t > m2[1]: sparkles(ctx, T, T0 + m2[1], 545, 1230, 160, n=8, life=2.0)
        title(ctx, TXT["title"], t, RED)
        pills(ctx, t, [(TXT["hook"], RED, 0.2, s1 - 0.05), (TXT["topic"], BLUE, s1, m2[0] - 0.05),
                       (TXT["twosocks"], RED, m2[0], m2[1] - 0.05), (TXT["pair"], GREEN, m2[1], dur + 1)], y=660)
        mattw(ctx, T, mo, wave_on=1.0 - ramp(t, s1 + 0.4, s1 + 0.9), look=0.4, hop=hop_at(t, m2[1], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 1.2, 14, 1.2) + hop_at(t, m2[1], 12, 1.0), wave=bwave(T) if t < 2.6 else None)
    elif s == 2:
        # a number board: 2, 4, 6, 8, 10 light up
        m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]
        backyard(ctx, T, rope=False)
        title(ctx, TXT["title2"], 5.0, BLUE)
        pills(ctx, t, [(TXT["bytwos"], BLUE, 0.3, m0[1] - 0.05), (TXT["twoatatime"], ORNG, m0[1], m1[0] - 0.05),
                       ("2, 4, 6, 8, 10", PURP, m1[0], s2 - 0.05), (TXT["games"], GREEN, s2, dur + 1)], y=660)
        ev = {2: m1[0], 4: m1[1], 6: m1[2], 8: m1[3], 10: m1[4]}
        for i, (x, y) in enumerate(BOARD):
            n = i + 1
            k = kfrom(t, 0.2 + 0.08 * i, 0.4)
            if n % 2 == 0:
                lit = 1.0 if t >= ev[n] - 0.1 else 0.0
                # during "two at a time" pairs pulse together
                pr = beat(t, [m0[1] + 0.25 * (i // 2)], 0.5)
                draw_at(ctx, x, y, lambda c, n=n, lit=lit: badge(c, TXT["nums"][n - 1], NUMCOL[n] if lit else "#B8AFC4", 74),
                        (0.6 + 0.4 * k) * (1 + 0.15 * beat(t, [ev[n]], 0.6) + 0.1 * pr), min(1, k * 1.6))
                if lit: glow(ctx, x, y, 90, 0.4 * beat(t, [ev[n]], 1.0), T, "#FFF2B8")
            else:
                pr = beat(t, [m0[1] + 0.25 * (i // 2)], 0.5)
                fade = 1 - 0.45 * ramp(t, m1[0] - 0.3, m1[0])
                draw_at(ctx, x, y, lambda c, n=n: badge(c, TXT["nums"][n - 1], "#C9C2D2", 58),
                        (0.6 + 0.4 * k) * (1 + 0.1 * pr), min(1, k * 1.6) * fade)
        mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s2, s2 + 0.4), hop=hop_at(t, s2 + 0.2, 10, 1.2))
        bunny_t(ctx, T, hop=beat(t, m1, 0.45) * 14)
    elif s in (3, 4):
        # Sock Match: pairs of socks go up on the line, 2, 4, 6
        backyard(ctx, T)
        if s == 3:
            m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]
            titles(ctx, t, [(TXT["game1_t"], RED, 0.0)])
            pills(ctx, t, [(TXT["g1"], RED, 0.3, m0[1] - 0.05), (TXT["pairs"], BLUE, m0[1], m1[0] - 0.05),
                           (TXT["hang"], GREEN, m1[0], m1[1] - 0.05), ("2", RED, m1[1], m1[2] - 0.05),
                           ("2, 4", ORNG, m1[2], m1[3] - 0.05), ("2, 4, 6", GREEN, m1[3], s2 - 0.05),
                           (TXT["sixsocks"], PURP, s2, dur + 1)], y=660)
            # a demo pair while "socks come in pairs"
            demo = kfrom(t, m0[1] - 0.2, 0.45) * (1 - ramp(t, m1[0] - 0.3, m1[0]))
            if demo > 0:
                glow(ctx, 560, 980, 160, 0.5 * demo, T, "#FFF2B8")
                hang_pair(ctx, 520, T, sock_f(3), demo, 1.6, 46)
            for j in range(3):
                k = kfrom(t, m1[j + 1] - 0.35, 0.5)
                hang_pair(ctx, SOCKX3[j], T, sock_f(j), k, 1.25, 40, seed=j, lit=beat(t, [m1[j + 1]], 0.8))
                num_badge(ctx, SOCKX3[j], 1095, 2 * (j + 1), kfrom(t, m1[j + 1], 0.4), T, 52, beat(t, [m1[j + 1]], 0.8))
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.2))
            bunny_t(ctx, T, hop=beat(t, m1[1:], 0.45) * 12)
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1)
            titles(ctx, t, [(TXT["yourturn"], YT, 0.0)])
            pills(ctx, t, [(TXT["yourturn"], YT, 0.2, m0[1] - 0.05), (TXT["countsocks"], BLUE, m0[1], m1[0] - 0.05),
                           ("2", RED, m1[0], m1[1] - 0.05), ("2, 4", ORNG, m1[1], m1[2] - 0.05),
                           ("2, 4, 6", GREEN, m1[2], m1[3] - 0.05), (TXT["great"], YT, m1[3], dur + 1)], y=660)
            for j in range(3):
                lit = beat(t, [m1[j]], 0.9)
                hang_pair(ctx, SOCKX3[j], T, sock_f(j), 1.0, 1.25, 40, seed=j, lit=lit)
                num_badge(ctx, SOCKX3[j], 1095, 2 * (j + 1), 1.0 if t > m1[j] - 0.1 else 0.0, T, 52, lit)
                if t < m1[j] - 0.1:
                    q_badge(ctx, SOCKX3[j], 1095, kfrom(t, 0.3 + 0.2 * j, 0.4) * 0.8, T, 44)
            if t > m1[3]: sparkles(ctx, T, T0 + m1[3], 560, 920, 260, n=10, life=2.2)
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, m1[3], m1[3] + 0.3), hop=beat(t, m1[:3], 0.45) * 10 + hop_at(t, m1[3], 10, 1.2))
            bunny_t(ctx, T, hop=beat(t, m1[:3], 0.45) * 12 + hop_at(t, m1[3], 12, 1.2))
    elif s in (5, 6):
        # What's Missing? rain boots on a shelf, tags 2, 4, ?, 8
        backyard(ctx, T, rope=False)
        shelf(ctx)
        if s == 5:
            s1 = L[1]["start"]; m1 = marks(sc, 1); m2 = marks(sc, 2)
            titles(ctx, t, [(TXT["game2_t"], BLUE, 0.0), (TXT["yourturn"], YT, m2[1])])
            pills(ctx, t, [(TXT["g2"], BLUE, 0.3, s1 - 0.05), (TXT["boots"], ORNG, s1, m1[1] - 0.05),
                           ("2", RED, m1[1], m1[2] - 0.05), ("2, 4", ORNG, m1[2], m1[3] - 0.05),
                           ("2, 4, ...", GREEN, m1[3], m1[4] - 0.05), ("2, 4, ?, 8", BLUE, m1[4], m2[0] - 0.05),
                           (TXT["missing"], YT, m2[0], dur + 1)], y=660)
            tag_t = [m1[1], m1[2], m1[3], m1[4]]
            for j in range(4):
                boots_pair(ctx, BOOTX[j], T, j, kfrom(t, 0.3 + 0.25 * j, 0.5), beat(t, [tag_t[j]], 0.8))
                if j == 2:
                    q_badge(ctx, BOOTX[j], 805, kfrom(t, m1[3] - 0.1, 0.4), T, 48)
                else:
                    num_badge(ctx, BOOTX[j], 805, 2 * (j + 1), kfrom(t, tag_t[j] - 0.1, 0.4), T, 48, beat(t, [tag_t[j]], 0.8))
            mattw(ctx, T, mo, look=0.5, left=0.25, right=0.25 + 0.9 * ramp(t, m2[0], m2[0] + 0.4))
            bunny_t(ctx, T, hop=beat(t, tag_t, 0.45) * 10)
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]
            titles(ctx, t, [(TXT["game2_t"], BLUE, 0.0)])
            pills(ctx, t, [(TXT["letssee"], BLUE, 0.2, m0[1] - 0.05), (TXT["six"], GREEN, m0[1], m1[0] - 0.05),
                           ("2", RED, m1[0], m1[1] - 0.05), ("2, 4", ORNG, m1[1], m1[2] - 0.05),
                           ("2, 4, 6", GREEN, m1[2], m1[3] - 0.05), ("2, 4, 6, 8", BLUE, m1[3], s2 - 0.05),
                           (TXT["found"], YT, s2, dur + 1)], y=660)
            for j in range(4):
                lit = beat(t, [m1[j]], 0.8) + (beat(t, [m0[1]], 1.2) if j == 2 else 0)
                boots_pair(ctx, BOOTX[j], T, j, 1.0, lit)
                if j == 2:
                    if t < m0[1] - 0.05:
                        q_badge(ctx, BOOTX[j], 805, 1.0, T, 48)
                    else:
                        num_badge(ctx, BOOTX[j], 805, 6, kfrom(t, m0[1] - 0.05, 0.4), T, 48, lit)
                else:
                    num_badge(ctx, BOOTX[j], 805, 2 * (j + 1), 1.0, T, 48, lit)
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], BOOTX[2], 860, 150, n=8, life=2.0)
            if t > s2: sparkles(ctx, T, T0 + s2, 560, 1000, 260, n=10, life=2.2)
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, m0[1], m0[1] + 0.3) * (1 - ramp(t, m1[0], m1[0] + 0.4)) + ramp(t, s2, s2 + 0.3),
                  hop=hop_at(t, m0[1], 10, 1.2) + hop_at(t, s2, 10, 1.2))
            bunny_t(ctx, T, hop=hop_at(t, m0[1], 14, 1.2) + beat(t, m1, 0.45) * 10, wave=bwave(T) if t > s2 else None)
    elif s in (7, 8):
        # Hop by Twos: stepping stones 1..10, a pink paw print hops on the even ones
        lawn_view(ctx, T)
        if s == 7:
            m0 = marks(sc, 0); m1 = marks(sc, 1)
            titles(ctx, t, [(TXT["game3_t"], PINK, 0.0)])
            pills(ctx, t, [(TXT["g3"], PINK, 0.3, m0[1] - 0.05), (TXT["hop"], ORNG, m0[1], m1[0] - 0.05),
                           ("2", RED, m1[0], m1[1] - 0.05), ("2, 4", ORNG, m1[1], m1[2] - 0.05),
                           ("2, 4, 6", GREEN, m1[2], m1[3] - 0.05), ("2, 4, 6, 8", BLUE, m1[3], m1[4] - 0.05),
                           ("2, 4, 6, 8, 10", PURP, m1[4], dur + 1)], y=660)
            stones(ctx, t, T, {2 * (j + 1): m1[j] for j in range(5)}, kfrom(t, 0.2, 0.5))
            hopper(ctx, t, T, m1)
            if t > m1[4]: sparkles(ctx, T, T0 + m1[4], 890, 980, 140, n=8, life=2.0)
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, m1[4], m1[4] + 0.3))
            bunny_t(ctx, T, hop=beat(t, m1, 0.5) * 30)
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]
            titles(ctx, t, [(TXT["yourturn"], YT, 0.0)])
            pills(ctx, t, [(TXT["yourturn"], YT, 0.2, m0[1] - 0.05), (TXT["jump"], PINK, m0[1], m1[0] - 0.05),
                           ("2", RED, m1[0], m1[1] - 0.05), ("2, 4", ORNG, m1[1], m1[2] - 0.05),
                           ("2, 4, 6", GREEN, m1[2], m1[3] - 0.05), ("2, 4, 6, 8", BLUE, m1[3], m1[4] - 0.05),
                           ("2, 4, 6, 8, 10", PURP, m1[4], m1[5] - 0.05), (TXT["great"], YT, m1[5], s2 - 0.05),
                           (TXT["jumper"], GREEN, s2, dur + 1)], y=660)
            cue = kfrom(t, m0[1] - 0.1, 0.4) * (1 - ramp(t, m1[0] - 0.3, m1[0]))
            if cue > 0:
                glow(ctx, 540, 930, 170, 0.6 * cue, T, "#FFF2B8")
                pop(ctx, 540, 930 - 20 * abs(math.sin(T * 4)), cue, 1.0, jump_cue)
            sk = kfrom(t, m1[0] - 0.6, 0.4)
            stones(ctx, t, T, {2 * (j + 1): m1[j] for j in range(5)}, sk)
            if sk > 0: hopper(ctx, t, T, m1)
            if t > m1[5]: sparkles(ctx, T, T0 + m1[5], 560, 930, 260, n=10, life=2.2)
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, m0[1], m0[1] + 0.3), hop=beat(t, m1[:5], 0.5) * 26 + hop_at(t, m0[1], 14, 1.0))
            bunny_t(ctx, T, hop=beat(t, m1[:5], 0.5) * 30 + hop_at(t, m0[1], 16, 1.0), wave=bwave(T) if t > s2 else None)
    elif s in (9, 10):
        # What Comes Next? mittens on the line: 2, 4, 6, ... 8! (and 10)
        backyard(ctx, T)
        if s == 9:
            s1 = L[1]["start"]; m1 = marks(sc, 1); m2 = marks(sc, 2)
            titles(ctx, t, [(TXT["game4_t"], TEAL, 0.0), (TXT["yourturn"], YT, m2[1])])
            pills(ctx, t, [(TXT["g4"], TEAL, 0.3, s1 - 0.05), (TXT["mittens"], ORNG, s1, m1[1] - 0.05),
                           ("2", RED, m1[1], m1[2] - 0.05), ("2, 4", ORNG, m1[2], m1[3] - 0.05),
                           ("2, 4, 6, ...", GREEN, m1[3], m2[0] - 0.05), (TXT["next"], YT, m2[0], dur + 1)], y=660)
            for j in range(3):
                k = kfrom(t, m1[j + 1] - 0.35, 0.5)
                hang_pair(ctx, MITY[j], T, mitten_f(j), k, 0.85, 46, seed=j, lit=beat(t, [m1[j + 1]], 0.8))
                num_badge(ctx, MITY[j], 1000, 2 * (j + 1), kfrom(t, m1[j + 1], 0.4), T, 44, beat(t, [m1[j + 1]], 0.8))
            if t > m1[3] + 0.3:
                q_badge(ctx, MITY[3], 905, kfrom(t, m1[3] + 0.3, 0.45), T, 60)
            mattw(ctx, T, mo, look=0.5, right=0.25 + 0.9 * ramp(t, m2[0], m2[0] + 0.4))
            bunny_t(ctx, T, hop=beat(t, m1[1:], 0.45) * 12)
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]
            titles(ctx, t, [(TXT["game4_t"], TEAL, 0.0)])
            pills(ctx, t, [(TXT["letssee"], TEAL, 0.2, m0[1] - 0.05), (TXT["eight"], BLUE, m0[1], s1 + 1.2),
                           (TXT["thenten"], PURP, s1 + 1.2, dur + 1)], y=660)
            for j in range(3):
                hang_pair(ctx, MITY[j], T, mitten_f(j), 1.0, 0.85, 46, seed=j)
                num_badge(ctx, MITY[j], 1000, 2 * (j + 1), 1.0, T, 44)
            q_badge(ctx, MITY[3], 905, 1.0 - ramp(t, m0[1] - 0.4, m0[1] - 0.05), T, 60)
            k8 = kfrom(t, m0[1] - 0.3, 0.5)
            hang_pair(ctx, MITY[3], T, mitten_f(3), k8, 0.85, 46, seed=3, lit=beat(t, [m0[1]], 1.0))
            num_badge(ctx, MITY[3], 1000, 8, kfrom(t, m0[1], 0.4), T, 44, beat(t, [m0[1]], 1.0))
            t10 = s1 + 1.2
            k10 = kfrom(t, t10 - 0.3, 0.5)
            hang_pair(ctx, MITY[4], T, mitten_f(4), k10, 0.85, 46, seed=4, lit=beat(t, [t10], 1.0))
            num_badge(ctx, MITY[4], 1000, 10, kfrom(t, t10, 0.4), T, 44, beat(t, [t10], 1.0))
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], MITY[3], 900, 140, n=8, life=2.0)
            if t > t10: sparkles(ctx, T, T0 + t10, MITY[4], 900, 140, n=8, life=2.0)
            mattw(ctx, T, mo, look=0.5, cheer=ramp(t, m0[1], m0[1] + 0.3), hop=hop_at(t, m0[1], 10, 1.2) + hop_at(t, t10, 10, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, m0[1], 14, 1.2) + hop_at(t, t10, 14, 1.0))
    elif s == 11:
        # ten little ducks walk to the pond, two by two
        m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]
        lawn_view(ctx, T)
        pond(ctx, T)
        titles(ctx, t, [(TXT["ducks_t"], GOLD, 0.0)])
        pills(ctx, t, [(TXT["ducks"], GOLD, 0.3, m1[0] - 0.05),
                       ("2", RED, m1[0], m1[1] - 0.05), ("2, 4", ORNG, m1[1], m1[2] - 0.05),
                       ("2, 4, 6", GREEN, m1[2], m1[3] - 0.05), ("2, 4, 6, 8", BLUE, m1[3], m1[4] - 0.05),
                       ("2, 4, 6, 8, 10", PURP, m1[4], s2 - 0.05), (TXT["tenducks"], GOLD, s2, s2 + 1.6),
                       (TXT["quack"], ORNG, s2 + 1.6, dur + 1)], y=660)
        # a demo pair waddles in while the line is read
        for j in range(5):
            tj = m1[j]
            p = seq(t, tj - 0.9, 0.9)
            if p <= 0: continue
            e = ease_out(p)
            x = lerp(1150, DUCKX[j], e)
            for r, y in enumerate((955, 1060)):
                bob = abs(math.sin(T * 6 + j + r)) * 8 * (1 - e) + 3 * math.sin(T * 2 + j + r)
                draw_at(ctx, x - 10 * r, y - bob, lambda c, j=j, r=r: duck(c, T, j + r * 0.5), 1.1)
            num_badge(ctx, DUCKX[j], 800, 2 * (j + 1), kfrom(t, tj, 0.4), T, 44, beat(t, [tj], 0.8))
        if t > s2: sparkles(ctx, T, T0 + s2, 560, 980, 300, n=10, life=2.2)
        mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.4))
        bunny_t(ctx, T, hop=beat(t, m1, 0.45) * 12)
    elif s == 12:
        # recap: number cards with +2 hops between them
        m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]
        backyard(ctx, T, rope=False)
        title(ctx, TXT["rem_t"], t, GREEN)
        pills(ctx, t, [(TXT["title"], GREEN, 0.3, m0[1] - 0.05), (TXT["rem"], ORNG, m0[1], m1[0] - 0.05),
                       ("2, 4, 6, 8, 10", PURP, m1[0], s2 - 0.05), (TXT["hooray"], GREEN, s2, dur + 1)], y=660, size=56)
        CX = [190, 365, 540, 715, 890]
        for j in range(5):
            n = 2 * (j + 1)
            k = kfrom(t, m1[j] - 0.1, 0.45)
            lit = beat(t, [m1[j]], 0.8) + 0.5 * beat(t, [s2 + 0.2 + 0.15 * j], 0.5)
            if lit > 0: glow(ctx, CX[j], 930, 110, min(1, lit), T, "#FFF2B8")
            pop(ctx, CX[j], 930 + 5 * math.sin(T * 2 + j), k, 1.1 * (1 + 0.08 * min(1, lit)), lambda c, n=n: big_card(c, TXT["nums"][n - 1], NUMCOL[n]), )
            if j > 0:
                pop(ctx, (CX[j] + CX[j - 1]) / 2, 805, kfrom(t, m1[j] - 0.3, 0.4), 0.85, arrow_plus)
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 930, 320, n=10, life=2.2)
        mattw(ctx, T, mo, look=0.5, cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.4))
        bunny_t(ctx, T, hop=beat(t, m1, 0.45) * 12 + hop_at(t, s2, 12, 1.4))
    else:
        # goodbye: five pairs of socks sway on the line in the sun
        m0 = marks(sc, 0); s1 = L[1]["start"]
        backyard(ctx, T)
        title(ctx, TXT["bye_t"], t, PINK)
        pills(ctx, t, [(TXT["sockline"], RED, 0.3, m0[1] - 0.05), (TXT["sun"], GOLD, m0[1], s1 - 0.05),
                       (TXT["bye"], PINK, s1, dur + 1)], y=660)
        for j in range(5):
            hang_pair(ctx, MITX5[j] - 10, T, sock_f(j), kfrom(t, 0.2 + 0.2 * j, 0.5), 0.82, 40, seed=j * 1.3)
        floating_hearts(ctx, T, T0 + s1, 540, 1150, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 540, 1150, n=6, life=3.0)
        mattw(ctx, T, mo, wave_on=ramp(t, s1 - 0.3, s1), look=0.4, hop=hop_at(t, m0[1], 10, 1.0))
        bunny_t(ctx, T, wave=bwave(T) if t > s1 - 0.3 else None, hop=hop_at(t, m0[1], 12, 1.0))
