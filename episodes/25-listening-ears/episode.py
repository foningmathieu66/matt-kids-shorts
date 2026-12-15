"""Episode 25: Listening Ears with Matt — a tiny gentle story at the beach.
Matt and Bunny want to build a sandcastle, but Bunny is busy humming and digging
and does not hear Matt's idea. Her tall sand pile tumbles down (oops!), so they use
listening ears: eyes look, mouth quiet, ears listen, body still. Bunny listens to
Matt's steps (fill the bucket, flip it, a shell on top) and the castle stands tall.
Then everyone listens to the beach (waves, a friendly seagull) and plays Listen and Do."""
from lib import *

TITLE = "Listening Ears with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we use|our listening ears!"),
    (1, N, "Listening ears help us|hear and learn."),
    (2, N, "Matt and Bunny are at the beach!|They want to build a sandcastle."),
    (2, M, "Bunny, I have an idea!"),
    (2, N, "But Bunny is busy humming|and digging.|She does not hear Matt."),
    (3, N, "Bunny piles the sand high...|higher...|Oops!|It tumbles down."),
    (3, N, "Bunny needs a plan."),
    (3, M, "Let's use our listening ears!"),
    (4, N, "Listening ears are easy!|Eyes look.|Mouth quiet.|Ears listen.|Body still."),
    (4, N, "Now Bunny is ready to listen!"),
    (5, N, "Your turn!|Eyes look at Matt.|Mouth quiet, shh.|Hands by your ears.|Body still."),
    (5, N, "Great job!|You are ready to listen."),
    (6, N, "Now Bunny listens to Matt."),
    (6, M, "First, fill the bucket with sand."),
    (6, N, "Bunny listens...|and fills the bucket!"),
    (6, M, "Next, flip it over!"),
    (6, N, "Flip!|A tall sand tower!"),
    (7, M, "Now, put a shell on top."),
    (7, N, "Bunny listens again.|A shell on top!"),
    (7, N, "The sandcastle is ready!|Listening helped them work together."),
    (7, M, "We did it together!"),
    (8, N, "Shh...|Let's listen to the beach."),
    (8, N, "Your turn!|What do you hear?"),
    (9, N, "Swish, swoosh!|The waves!"),
    (9, N, "Caw, caw!|A friendly seagull!"),
    (9, N, "Great listening!"),
    (10, N, "Let's play Listen and Do!|Listen carefully."),
    (10, N, "Hands up high!|Great!|Wave hello!|Great!"),
    (11, N, "Your turn!|Jump, jump!|Hop like a bunny!|Now, body still!"),
    (11, N, "You have great listening ears!"),
    (12, N, "Let's remember!"),
    (12, N, "Eyes look.|Mouth quiet.|Ears listen.|Body still."),
    (12, M, "Thank you for listening!"),
    (13, N, "Bye-bye, beach!|Bye-bye, friends!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Listening Ears!", hook="What do you hear?", ears="Listening ears!", hear="Hear and learn",
    beach_t="At the Beach", idea_t="Matt's Idea", beach="We're at the beach!", build="Let's build a sandcastle!",
    idea="I have an idea!", hum="Hum, hum...", dig="Dig, dig...", nothear="Bunny doesn't hear",
    oops_t="Oops!", plan_t="Need a Plan!", high="High...", higher="Higher...", oops="Oops!", tumble="It tumbles down",
    plan="Bunny needs a plan", useears="Let's use listening ears!",
    how_t="Listening Ears", easy="It's easy!",
    steps=["Eyes look", "Mouth quiet", "Ears listen", "Body still"],
    yourturn="Your Turn!", turn=["Eyes look at Matt", "Mouth quiet, shh", "Hands by your ears", "Body still"],
    great_t="Great Job!", great="Great job!", ready="Ready to listen!",
    listen_t="Bunny Listens", listens="Bunny listens to Matt", fill="Fill the bucket", fills="Bunny fills it!",
    flip="Flip it over!", flip2="Flip!", tower="A tall sand tower!",
    shell_t="A Shell on Top", ready_t="Ready!", shelltop="A shell on top!", again="Bunny listens again",
    castle="The sandcastle is ready!", together="We did it together!",
    hush_t="Shh...", shh="Shh...", beachsounds="Listen to the beach", whathear="What do you hear?",
    sounds_t="Beach Sounds", swish="Swish, swoosh!", waves="The waves!", caw="Caw, caw!", gull="A friendly seagull!",
    greatl="Great listening!",
    game_t="Listen and Do!", carefully="Listen carefully", up="Hands up high!", wave="Wave hello!",
    jump="Jump, jump!", hop="Hop like a bunny!", still="Body still!", bready="Bunny is ready!", greatears="Great listening ears!",
    rem_t="Let's Remember!", thanks="Thank you for listening!",
    bye_t="Bye-Bye, Friends!", bye="Bye-bye, beach!",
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
    tw = min(ctx.text_extents(w).x_advance, 700)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 700, col)

def pill(ctx, x, y, w, col, k, size=58):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def pills(ctx, t, items, y=660, size=62, x=540):
    """items: (label, color, t_in, t_out) shown one after another in the same spot."""
    for lab, col, a, b in items:
        pill(ctx, x, y, lab, col, kfrom(t, a, 0.4) * (1 - ramp(t, b - 0.25, b)), size)

def ear_cue(ctx, x, y, k, T):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 66, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(8); c.stroke()
        text(c, "?", 0, 32, 96, YT)
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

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

# ---------------- colors and layout ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, TEAL, BROWN, PURP, CORAL = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                             "#E89A12", "#1E9AA0", "#9A5B2E", "#8A5CC8", "#E0606E")
MX, MS = 170, 0.7
BX, BS = 870, 0.5
CX, CG = 540, 1490          # sandcastle spot (center of the sand)
SC = 1.35                   # sandcastle / bucket size
EARS = pi - 0.6             # Matt's "hands by your ears" arm angle
SAND, SAND_D, SAND_L = "#F1D39A", "#C9A063", "#F8E3B8"
STEPCOL = [BLUE, PINK, PURP, GREEN]

def mattw(ctx, T, t, mo, x=None, s=None, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None):
    bunny(ctx, x, GROUND, s, T, wave=wave, hop=hop, flip=True)

def ear_glow(ctx, T, k, x=BX, s=BS, hop=0.0):
    """soft glow around Bunny's long ears while she listens"""
    glow(ctx, x, GROUND - hop - 455 * s, 120, k, T, "#FFE9A8")

# ---------------- the beach ----------------
BCLOUDS = [(100, 560, 0.9, 7), (640, 470, 0.75, 5), (380, 820, 0.6, 6), (900, 720, 0.8, 4)]
_rng = np.random.default_rng(25)
SPECKS = [(float(x), float(y)) for x, y in zip(_rng.uniform(20, 1060, 70), _rng.uniform(1330, 1900, 70))]

def shore_y(x, T, swell):
    return 1268 + 10 * math.sin(x * 0.012 + T * 0.8) + 14 * math.sin(T * 0.9) * (1 + swell)

def beach(ctx, T, swell=0.0, warm=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1020)
    g.add_color_stop_rgb(0, *hexc("#8FD3F7")[:3]); g.add_color_stop_rgb(1, *hexc("#EAF8FF")[:3])
    ctx.set_source(g); ctx.paint()
    if warm > 0:
        g = cairo.LinearGradient(0, 300, 0, 1020)
        g.add_color_stop_rgba(0, 1.0, 0.80, 0.62, 0.0); g.add_color_stop_rgba(1, 1.0, 0.72, 0.52, 0.55 * warm)
        ctx.new_path(); ctx.rectangle(0, 0, W, 1020); ctx.set_source(g); ctx.fill()
    for r, a in ((200, 0.10), (150, 0.18)):
        ctx.new_path(); ctx.arc(900, 330, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(900, 330, 100, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    for x0, y, s, sp in BCLOUDS:
        x = (x0 + T * sp) % 1500 - 200
        ctx.set_source_rgba(1, 1, 1, 0.92)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # sea
    g = cairo.LinearGradient(0, 1010, 0, 1300)
    g.add_color_stop_rgb(0, *hexc("#4FB3E3")[:3]); g.add_color_stop_rgb(1, *hexc("#2C8FC7")[:3])
    ctx.new_path(); ctx.rectangle(0, 1010, W, 320); ctx.set_source(g); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1008, W, 6); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    # a tiny sailboat far away
    bx = (150 + T * 7) % 1300 - 120
    ctx.new_path(); ctx.move_to(bx - 26, 1030); ctx.line_to(bx + 26, 1030); ctx.line_to(bx + 18, 1042); ctx.line_to(bx - 18, 1042)
    ctx.close_path(); ctx.set_source_rgba(*hexc("#E8504A")); ctx.fill()
    ctx.new_path(); ctx.move_to(bx, 1028); ctx.line_to(bx, 982); ctx.line_to(bx + 24, 1024); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    # gentle wave crests
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, y in enumerate((1065, 1120, 1180, 1235)):
        sp = (18 + i * 8) * (1 + 1.4 * swell); amp = 1 + 0.6 * swell
        off = (T * sp + i * 70) % 140
        for k in range(-1, 9):
            x = k * 140 + off - 70
            ctx.new_path(); ctx.arc(x, y + 6 * amp, 26 * amp, pi * 1.15, pi * 1.85)
            ctx.set_source_rgba(1, 1, 1, 0.45 + 0.1 * i); ctx.set_line_width(6); ctx.stroke()
    # sand with a foamy shoreline
    def shore_path(dy=0):
        ctx.new_path(); ctx.move_to(0, shore_y(0, T, swell) + dy)
        for x in range(0, W + 41, 40):
            ctx.line_to(x, shore_y(x, T, swell) + dy)
    shore_path(-14); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    shore_path(4); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#E3C283")); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1330)
    for x in range(0, W + 41, 40):
        ctx.line_to(x, 1322 + 8 * math.sin(x * 0.02))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc(SAND)); ctx.fill()
    for i, (x, y) in enumerate(SPECKS):
        ctx.new_path(); ctx.arc(x, y, 3 + (i % 3), 0, 2 * pi); ctx.set_source_rgba(*hexc(SAND_D, 0.35)); ctx.fill()
    # beach umbrella behind Bunny
    ctx.new_path(); ctx.move_to(1000, 1560); ctx.line_to(1010, 990)
    ctx.set_source_rgba(*hexc("#8A6A4A")); ctx.set_line_width(14); ctx.stroke()
    ctx.save(); ctx.translate(1010, 1010)
    ctx.new_path(); ctx.move_to(-200, 0); ctx.curve_to(-170, -120, 170, -120, 200, 0)
    for k in range(6):   # scalloped edge
        x0 = 200 - k * 66.7
        ctx.curve_to(x0 - 10, 22, x0 - 56, 22, x0 - 66.7, 0)
    ctx.close_path(); ctx.save(); ctx.clip()
    for k in range(6):
        ctx.new_path(); ctx.move_to(0, -140); ctx.line_to(-200 + k * 66.7, 40); ctx.line_to(-200 + (k + 1) * 66.7, 40); ctx.close_path()
        ctx.set_source_rgba(*hexc("#F26B5B" if k % 2 == 0 else "#FFF6EA")); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.move_to(-200, 0); ctx.curve_to(-170, -120, 170, -120, 200, 0)
    ctx.set_source_rgba(*hexc("#4A3B35", 0.45)); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -92, 12, 0, 2 * pi); fs(ctx, "#F26B5B", lw=4)
    ctx.restore()
    # little beach treasures
    draw_at(ctx, 100, 1730, lambda c: starfish(c, T), 0.8)
    draw_at(ctx, 420, 1800, lambda c: shell(c, T, "#FFC9A8"), 0.32, 1.0, 0.3)
    draw_at(ctx, 720, 1690, lambda c: shell(c, T, "#C9D8FF"), 0.26, 1.0, -0.4)

def starfish(c, T=0.0):
    star(c, 0, 0, 52, 0.2); c.set_line_join(cairo.LINE_JOIN_ROUND); fs(c, "#FF9F43", "#C86A1E", 5)
    for i in range(5):
        a = 0.2 - pi / 2 + i * 2 * pi / 5
        for rr in (14, 28):
            c.new_path(); c.arc(rr * math.cos(a), rr * math.sin(a), 4, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.7); c.fill()

# ---------------- props ----------------
def shell(c, T=0.0, col="#FF9AA2"):
    """a scallop seashell, about 220 wide; (0,0) is the middle of its base"""
    n, R = 7, 120
    a0, span = -pi * 0.9, pi * 0.8
    def outline():
        c.new_path(); c.move_to(0, 40)
        for k in range(71):
            a = a0 + span * k / 70
            bump = abs(math.sin((a - a0) / (span / n) * pi))
            r = R + 12 * bump
            c.line_to(r * math.cos(a), 40 + r * math.sin(a))
        c.close_path()
    outline()
    g = cairo.LinearGradient(0, -90, 0, 40)
    g.add_color_stop_rgb(0, *hexc(col)[:3]); g.add_color_stop_rgb(1, *hexc("#FFE1CC")[:3])
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*hexc("#C85A6E", 0.8)); c.set_line_width(6); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(1, n):
        a = a0 + span * i / n
        c.new_path(); c.move_to(0, 36); c.line_to(R * 0.95 * math.cos(a), 40 + R * 0.95 * math.sin(a))
        c.set_source_rgba(*hexc("#D9707E", 0.6)); c.set_line_width(5); c.stroke()
    rrect(c, -36, 30, 72, 30, 12); g = cairo.LinearGradient(0, 30, 0, 60)
    g.add_color_stop_rgb(0, *hexc(col)[:3]); g.add_color_stop_rgb(1, *hexc("#FFE1CC")[:3]); c.set_source(g); c.fill_preserve()
    c.set_source_rgba(*hexc("#C85A6E", 0.8)); c.set_line_width(5); c.stroke()
    ellipse(c, -40, -30, 16, 30, -0.5); c.set_source_rgba(1, 1, 1, 0.35); c.fill()

def sound_waves(c, k, T, col=BLUE, side=1, r0=60):
    if k <= 0: return
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(3):
        p = ((T * 0.8 + i / 3) % 1.0)
        r = r0 + p * 90
        c.new_path(); c.arc(0, 0, r, -0.5 if side > 0 else pi - 0.5, 0.5 if side > 0 else pi + 0.5)
        c.set_source_rgba(*hexc(col, k * 0.8 * math.sin(p * pi))); c.set_line_width(10); c.stroke()

def bucket(c, fill=0.0, T=0.0, handle=True):
    """sand bucket; (0,0) = middle of its bottom. 150 wide at the rim, 140 tall"""
    if handle:
        c.new_path(); c.arc(0, -128, 82, pi * 1.05, pi * 1.95)
        c.set_source_rgba(*hexc("#5B6B7A")); c.set_line_width(8); c.stroke()
    c.new_path(); c.move_to(-58, 0); c.line_to(58, 0); c.line_to(75, -140); c.line_to(-75, -140); c.close_path()
    fs(c, "#3E9BE0", "#1F5E8E", 6)
    c.new_path(); c.move_to(-66, -70); c.line_to(66, -70); c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(10); c.stroke()
    star(c, 0, -40, 22, 0); c.set_source_rgba(*hexc("#FFD45A")); c.fill()
    rrect(c, -84, -152, 168, 24, 10); fs(c, "#2F86C9", "#1F5E8E", 5)
    ellipse(c, 0, -152, 74, 14); c.set_source_rgba(*hexc("#1B4E78")); c.fill()
    if fill > 0:
        ellipse(c, 0, -152 + 6 * (1 - fill), 70 * (0.55 + 0.45 * fill), 12 * (0.55 + 0.45 * fill)); c.set_source_rgba(*hexc(SAND)); c.fill()
        if fill > 0.85:
            k = (fill - 0.85) / 0.15
            c.new_path(); c.move_to(-70, -152); c.curve_to(-50, -152 - 40 * k, 50, -152 - 40 * k, 70, -152); c.close_path()
            fs(c, SAND, SAND_D, 4)

def tower(c, T=0.0):
    """sand tower made by the bucket; (0,0) = middle of its bottom"""
    for x in (-50, 0, 50):
        rrect(c, x - 15, -166, 30, 34, 8); fs(c, "#EDC57A", "#B88A45", 4)
    c.new_path(); c.move_to(-76, 0); c.line_to(76, 0); c.line_to(60, -144); c.line_to(-60, -144); c.close_path()
    fs(c, "#EDC57A", "#B88A45", 5)
    for y in (-48, -96):
        c.new_path(); c.move_to(-70 + (-y) * 0.11, y); c.line_to(70 - (-y) * 0.11, y)
        c.set_source_rgba(*hexc("#B88A45", 0.45)); c.set_line_width(5); c.stroke()
    rrect(c, -18, -46, 36, 46, 18); c.set_source_rgba(*hexc("#B88A45", 0.55)); c.fill()

def mound(c, w=110, h=60):
    c.new_path(); c.move_to(-w, 0); c.curve_to(-w * 0.7, -h, w * 0.7, -h, w, 0); c.close_path(); fs(c, "#EDC57A", "#B88A45", 4)

def pile(c, h, slump, wob, T):
    H = (60 + 300 * h) * (1 - 0.8 * slump); Wd = 120 + 30 * h + 260 * slump
    c.save(); c.rotate(0.09 * math.sin(T * 11) * wob)
    c.new_path(); c.move_to(-Wd / 2, 0)
    c.curve_to(-Wd / 2 + 8, -H * 0.55, -Wd * 0.22, -H, 0, -H)
    c.curve_to(Wd * 0.22, -H, Wd / 2 - 8, -H * 0.55, Wd / 2, 0); c.close_path()
    fs(c, "#EDC57A", "#B88A45", 5)
    for i, (fx, fy) in enumerate(((-0.2, 0.3), (0.15, 0.55), (-0.05, 0.75), (0.22, 0.2))):
        c.new_path(); c.arc(fx * Wd, -fy * H, 6, 0, 2 * pi); c.set_source_rgba(*hexc("#B88A45", 0.5)); c.fill()
    c.restore()

def puffs(ctx, x, y, k):
    if k <= 0 or k >= 1: return
    for i in range(7):
        a = pi + i * pi / 6
        r = 60 + 120 * ease_out(k)
        ctx.new_path(); ctx.arc(x + r * math.cos(a) * 1.4, y + r * math.sin(a) * 0.5, 16 + 10 * (1 - k), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(SAND_L, 0.9 * (1 - k))); ctx.fill()

def spade(c, T=0.0):
    rrect(c, -9, -170, 18, 150, 9); fs(c, "#F2B544", "#B07A20", 4)
    rrect(c, -24, -190, 48, 26, 12); fs(c, "#F2B544", "#B07A20", 4)
    c.new_path(); c.move_to(-34, -26); c.line_to(34, -26); c.curve_to(34, 20, 10, 40, 0, 44); c.curve_to(-10, 40, -34, 20, -34, -26)
    c.close_path(); fs(c, "#E8504A", "#9E2E2A", 5)

def note(c, col):
    ellipse(c, 0, 0, 17, 12, -0.4); c.set_source_rgba(*hexc(col)); c.fill()
    c.new_path(); c.move_to(14, -4); c.line_to(14, -58); c.curve_to(30, -50, 34, -36, 28, -24)
    c.set_source_rgba(*hexc(col)); c.set_line_width(6); c.stroke()

def bulb(c, T=0.0):
    for i in range(8):
        a = i * pi / 4 + T * 0.4
        c.new_path(); c.move_to(62 * math.cos(a), -10 + 62 * math.sin(a)); c.line_to(84 * math.cos(a), -10 + 84 * math.sin(a))
        c.set_source_rgba(*hexc("#FFC93C")); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.arc(0, -14, 44, 0, 2 * pi); fs(c, "#FFF1A8", "#E3B53A", 6)
    rrect(c, -20, 26, 40, 30, 8); fs(c, "#B9C2CC", "#6E7580", 4)
    c.new_path(); c.arc(-14, -28, 10, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.8); c.fill()

def flag(c, k, T=0.0):
    c.new_path(); c.move_to(0, 0); c.line_to(0, -110 * k); c.set_source_rgba(*hexc("#8A6A4A")); c.set_line_width(7); c.stroke()
    if k > 0.6:
        f = (k - 0.6) / 0.4; wv = 6 * math.sin(T * 5)
        c.new_path(); c.move_to(0, -110); c.curve_to(30, -110 + wv, 50, -100 - wv, 74 * f, -92); c.line_to(0, -72); c.close_path()
        c.set_source_rgba(*hexc("#F26B5B")); c.fill()

def seagull(c, T):
    f = math.sin(T * 8) * 0.55
    c.save(); c.translate(-6, -8); c.rotate(-0.9 + f); ellipse(c, 0, -34, 16, 42); fs(c, "#C9D3DC", "#7C8794", 4); c.restore()
    ellipse(c, 0, 0, 62, 30); fs(c, "#FFFFFF", "#7C8794", 5)
    c.new_path(); c.move_to(-56, -4); c.line_to(-90, -18); c.line_to(-88, 10); c.close_path(); fs(c, "#C9D3DC", "#7C8794", 4)
    c.new_path(); c.arc(52, -22, 26, 0, 2 * pi); fs(c, "#FFFFFF", "#7C8794", 5)
    c.new_path(); c.move_to(74, -24); c.line_to(104, -16); c.line_to(74, -10); c.close_path(); fs(c, "#FFB347", "#C47A1A", 3)
    c.new_path(); c.arc(60, -28, 5, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
    c.new_path(); c.arc(58, -30, 2, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
    c.save(); c.translate(6, -8); c.rotate(-1.1 - f); ellipse(c, 0, -36, 17, 44); fs(c, "#E3E9EF", "#7C8794", 4); c.restore()

# --- the four listening-ear icons ---
def icon_eye(c, T=0.0):
    b = 1.0 if (T % 3.3) > 0.16 else 0.15
    c.save(); c.scale(1, b)
    c.new_path(); c.move_to(-84, 0); c.curve_to(-40, -58, 40, -58, 84, 0); c.curve_to(40, 58, -40, 58, -84, 0); c.close_path()
    fs(c, "#FFFFFF", "#3A3348", 7)
    c.new_path(); c.arc(0, 0, 34, 0, 2 * pi); c.set_source_rgba(*hexc("#4F86D6")); c.fill()
    c.new_path(); c.arc(0, 0, 16, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
    c.new_path(); c.arc(-9, -11, 8, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
    c.restore()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for x, a in ((-40, -0.5), (0, 0.0), (40, 0.5)):
        c.new_path(); c.move_to(x, -44 * b); c.line_to(x + 14 * math.sin(a), -44 * b - 20)
        c.set_source_rgba(*hexc("#3A3348")); c.set_line_width(6); c.stroke()

def icon_quiet(c, T=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(-62, 6); c.curve_to(-30, 34, 30, 34, 62, 6)
    c.set_source_rgba(*hexc("#C0485A")); c.set_line_width(16); c.stroke()
    rrect(c, -16, -82, 32, 118, 16); fs(c, SKIN, SKIN_D, 5)
    ellipse(c, 0, -70, 10, 7); c.set_source_rgba(1, 1, 1, 0.6); c.fill()

def icon_ear(c, T=0.0, waves=True):
    c.new_path(); c.move_to(-10, -78); c.curve_to(56, -84, 66, -10, 34, 26); c.curve_to(18, 44, 22, 70, -6, 78)
    c.curve_to(-30, 84, -40, 60, -34, 44); c.curve_to(-48, 10, -60, -70, -10, -78); c.close_path()
    fs(c, "#F2B28E", "#B07A55", 6)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(-14, -46); c.curve_to(26, -52, 32, -4, 6, 14); c.curve_to(-8, 26, -6, 40, -16, 46)
    c.set_source_rgba(*hexc("#C98663")); c.set_line_width(8); c.stroke()
    if waves:
        c.save(); c.translate(-50, 0); sound_waves(c, 1.0, T, BLUE, side=-1, r0=50); c.restore()

def icon_still(c, T=0.0):
    c.new_path(); c.arc(0, -56, 28, 0, 2 * pi); fs(c, SKIN, SKIN_D, 5)
    rrect(c, -10, -82, 20, 12, 6); c.set_source_rgba(*hexc("#3B2A20")); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sx in (-1, 1):
        c.new_path(); c.move_to(sx * 30, -18); c.line_to(sx * 36, 30); c.set_source_rgba(*hexc(SKIN)); c.set_line_width(14); c.stroke()
        c.new_path(); c.move_to(sx * 14, 40); c.line_to(sx * 16, 80); c.set_source_rgba(*hexc("#3E5F8F")); c.set_line_width(18); c.stroke()
    rrect(c, -32, -28, 64, 74, 22); fs(c, "#2BB3A3", "#1E7F74", 5)
    for sx in (-1, 1):
        c.new_path(); c.move_to(sx * 66, -30); c.line_to(sx * 66, 50); c.set_source_rgba(*hexc(GREEN, 0.7)); c.set_line_width(8); c.stroke()

ICONS = [icon_eye, icon_quiet, icon_ear, icon_still]

def hand(c):
    """an open hand, palm facing us, fingers up"""
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for i, (x, h) in enumerate(((-36, 70), (-12, 84), (12, 84), (36, 70))):
        rrect(c, x - 11, -20 - h, 22, h + 20, 11); fs(c, SKIN, SKIN_D, 4)
    c.save(); c.translate(-46, 10); c.rotate(-0.8); rrect(c, -11, -60, 22, 64, 11); fs(c, SKIN, SKIN_D, 4); c.restore()
    rrect(c, -50, -36, 100, 96, 40); fs(c, SKIN, SKIN_D, 4)

def icon_card(c, j, T, r=170, lit=0.0, waves=True):
    c.new_path(); c.arc(6, 10, r, 0, 2 * pi); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
    c.set_source_rgba(*hexc(STEPCOL[j])); c.set_line_width(10 + 4 * lit); c.stroke()
    draw_at(c, 0, 0, lambda cc: (icon_ear(cc, T, waves) if j == 2 else ICONS[j](cc, T)), r / 120)

def castle(ctx, T, base=1.0, shell_k=1.0, flag_k=1.0, side=1.0):
    """the finished sandcastle at the castle spot"""
    ctx.save(); ctx.translate(CX, CG); ctx.scale(SC, SC); ctx.translate(-CX, -CG)
    _castle(ctx, T, base, shell_k, flag_k, side)
    ctx.restore()

def _castle(ctx, T, base, shell_k, flag_k, side):
    if side > 0:
        draw_at(ctx, CX - 130, CG, lambda c: mound(c, 70, 50), 0.6 + 0.4 * side, side)
        draw_at(ctx, CX + 130, CG, lambda c: mound(c, 70, 50), 0.6 + 0.4 * side, side)
    if base > 0:
        draw_at(ctx, CX, CG, lambda c: tower(c, T), 1.0, base)
    if flag_k > 0:
        draw_at(ctx, CX + 50, CG - 166, lambda c: flag(c, flag_k, T), 1.0)
    if shell_k > 0:
        draw_at(ctx, CX - 4, CG - 182, lambda c: shell(c, T), 0.42, shell_k)

def hands_on_ears(k):
    """arm angle that blends Matt's resting arms into 'hands by ears'"""
    return 0.25 + (EARS - 0.25) * k

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big, glowing pink seashell pops in with sound waves; title on top
        m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        beach(ctx, T)
        k = kfrom(t, 0.0, 0.6)
        glow(ctx, 540, 900, 270, 0.9 * k, T, "#FFE9A8")
        ctx.save(); ctx.translate(540 + 240, 880); sound_waves(ctx, k, T, BLUE, side=1, r0=40); ctx.restore()
        ctx.save(); ctx.translate(540 - 240, 880); sound_waves(ctx, k, T, BLUE, side=-1, r0=40); ctx.restore()
        draw_at(ctx, 540, 900 + 8 * math.sin(T * 2.2), lambda c: shell(c, T), (0.6 + 0.4 * k) * 1.8, min(1, k * 1.6), 0.06 * math.sin(T * 1.4))
        sparkles(ctx, T, T0 + 0.15, 540, 880, 240, n=10, life=2.2)
        if t > 4.0: sparkles(ctx, T, T0 + 4.0, 540, 880, 220, n=8, life=2.2)
        title(ctx, TXT["title"], t, CORAL)
        pills(ctx, t, [(TXT["hook"], BLUE, 0.3, m1[1] - 0.05), (TXT["ears"], CORAL, m1[1], s2 - 0.05),
                       (TXT["hear"], PURP, m2[1] - 0.1, dur + 1)], y=640)
        e = ramp(t, m1[1], m1[1] + 0.5) * (1 - ramp(t, s2 + 0.5, s2 + 1.0))
        mattw(ctx, T, t, mo, wave_on=(1.0 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), look=0.3,
              left=hands_on_ears(e), right=hands_on_ears(e))
        bunny_t(ctx, T, hop=hop_at(t, 0.4, 14, 1.2), wave=2.2 + 0.3 * math.sin(T * 5) if t < 2.6 else None)
        ear_glow(ctx, T, 0.7 * e)
    elif s == 2:
        # at the beach; Matt has an idea, but Bunny is busy humming and digging
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
        beach(ctx, T)
        titles(ctx, t, [(TXT["beach_t"], TEAL, 0.0), (TXT["idea_t"], GOLD, s1)])
        pills(ctx, t, [(TXT["beach"], TEAL, 0.3, m0[1] - 0.05), (TXT["build"], BROWN, m0[1], s1 - 0.05),
                       (TXT["idea"], GOLD, s1, s2 - 0.05), (TXT["hum"], PURP, s2, m2[1] - 0.05),
                       (TXT["dig"], BROWN, m2[1], m2[2] - 0.05), (TXT["nothear"], BLUE, m2[2], dur + 1)], y=640)
        # the bucket and a dream castle bubble while the plan is named
        dk = kfrom(t, m0[1], 0.5) * (1 - ramp(t, s1 - 0.3, s1))
        if dk > 0:
            def dream(c):
                c.new_path(); c.arc(0, 0, 150, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill_preserve()
                c.set_source_rgba(*hexc(BROWN, 0.6)); c.set_line_width(6); c.stroke()
                draw_at(c, 0, 80, lambda cc: (mound(cc, 90, 40), tower(cc, T)), 0.7)
                draw_at(c, 40, -45, lambda cc: flag(cc, 1.0, T), 0.7)
            pop(ctx, 540, 900, dk, 1.0, dream)
        draw_at(ctx, 420, CG, lambda c: bucket(c, 0.0, T), 1.05, kfrom(t, 0.2, 0.5))
        # Matt's idea: a glowing light bulb
        bk_ = kfrom(t, s1, 0.5) * (1 - ramp(t, s2 + 0.6, s2 + 1.2))
        if bk_ > 0:
            glow(ctx, MX + 40, 930, 110, bk_, T)
            pop(ctx, MX + 40, 930, bk_, 0.9 + 0.04 * math.sin(T * 4), lambda c: bulb(c, T))
        # Bunny digs with a spade; sand flicks up; little humming notes float by
        dig = ramp(t, s2 - 0.5, s2)
        ph = (T * 2.2) % 1.0
        sy = -30 * math.sin(ph * pi) * dig
        draw_at(ctx, 720, CG + 20 + sy, lambda c: spade(c, T), 0.75, 1.0, -0.5 + 0.25 * math.sin(ph * 2 * pi) * dig)
        if dig > 0:
            for i in range(4):
                p = (ph + i * 0.25) % 1.0
                ctx.new_path(); ctx.arc(690 - 60 * p - i * 8, CG - 30 - 120 * math.sin(p * pi), 7, 0, 2 * pi)
                ctx.set_source_rgba(*hexc(SAND_D, 0.9 * math.sin(p * pi))); ctx.fill()
        nk = ramp(t, s2, s2 + 0.4)
        if nk > 0:
            for i in range(3):
                p = ((T * 0.45) + i / 3) % 1.0
                draw_at(ctx, BX + 40 - 60 * p + 20 * math.sin(p * 6 + i), 1150 - 220 * p,
                        lambda c, i=i: note(c, (PURP, PINK, BLUE)[i]), 1.2, nk * math.sin(p * pi))
        call = ramp(t, s1, s1 + 0.3) * (1 - ramp(t, s2 - 0.3, s2))
        mattw(ctx, T, t, mo, look=0.5, right=0.25 + 1.6 * call, hop=hop_at(t, s1, 10, 1.0))
        bunny_t(ctx, T, hop=abs(math.sin(T * 4.4)) * 8 * dig)
    elif s == 3:
        # the tall sand pile wobbles and tumbles down; Bunny needs a plan; listening ears!
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]
        beach(ctx, T)
        titles(ctx, t, [(TXT["oops_t"], ORNG, 0.0), (TXT["plan_t"], BLUE, s1)])
        pills(ctx, t, [(TXT["high"], BROWN, 0.3, m0[1] - 0.05), (TXT["higher"], BROWN, m0[1], m0[2] - 0.05),
                       (TXT["oops"], ORNG, m0[2], m0[3] - 0.05), (TXT["tumble"], ORNG, m0[3], s1 - 0.05),
                       (TXT["plan"], BLUE, s1, s2 - 0.05), (TXT["useears"], CORAL, s2, dur + 1)], y=640)
        h = 0.45 * ease(seq(t, 0.2, m0[1] - 0.2)) + 0.55 * ease(seq(t, m0[1], m0[2] - m0[1] - 0.3))
        wob = ramp(t, m0[2] - 0.6, m0[2] - 0.2) * (1 - ramp(t, m0[2], m0[2] + 0.1))
        sl = ease_out(seq(t, m0[2], 0.6))
        draw_at(ctx, 600, CG, lambda c: pile(c, h, sl, wob, T), 1.0)
        puffs(ctx, 600, CG - 20, seq(t, m0[2], 1.2))
        draw_at(ctx, 395, CG, lambda c: bucket(c, 0.0, T), 1.0)
        ek = kfrom(t, s2, 0.5)
        if ek > 0:
            glow(ctx, 540, 930, 170, ek, T, "#FFE9A8")
            pop(ctx, 540, 930, ek, 1.0, lambda c: icon_card(c, 2, T, 130))
        e = ramp(t, s2 + 0.2, s2 + 0.7)
        mattw(ctx, T, t, mo, look=0.4, left=hands_on_ears(e), right=hands_on_ears(e), hop=hop_at(t, s2, 10, 1.0))
        surprise = hop_at(t, m0[2], 20, 1.0)
        bunny_t(ctx, T, hop=surprise + hop_at(t, s2 + 0.6, 10, 1.0), wave=2.4 if t > s1 + 0.3 and t < s2 else None)
        ear_glow(ctx, T, 0.8 * e, hop=hop_at(t, s2 + 0.6, 10, 1.0))
    elif s == 4:
        # how listening ears work: four big icons, one at a time, then a row of all four
        m0 = marks(sc, 0)
        beach(ctx, T)
        castle(ctx, T, base=0.0, shell_k=0.0, flag_k=0.0, side=0.0)
        title(ctx, TXT["how_t"], t, PURP)
        s1 = L[1]["start"]
        items = [(TXT["easy"], PURP, 0.3, m0[1] - 0.05)]
        for j in range(4):
            b = m0[j + 2] - 0.05 if j < 3 else s1 - 0.05
            items.append((TXT["steps"][j], STEPCOL[j], m0[j + 1] - 0.1, b))
        items.append((TXT["bready"], CORAL, s1, dur + 1))
        pills(ctx, t, items, y=640)
        if t > s1 + 0.4: sparkles(ctx, T, T0 + s1 + 0.4, 540, 800, 330, n=10, life=2.2)
        RX = [210, 420, 630, 840]
        for j in range(4):
            a = m0[j + 1] - 0.15
            k = kfrom(t, a, 0.5)
            if k <= 0: continue
            nxt = m0[j + 2] - 0.15 if j < 3 else s1 - 0.2
            mv = ease(seq(t, nxt, 0.6))
            x = 540 + (RX[j] - 540) * mv; y = 960 + (790 - 960) * mv; r = 1.0 - 0.55 * mv
            if mv < 1: glow(ctx, x, y, 210 * r, (1 - mv) * k, T, "#FFF2B8")
            pop(ctx, x, y, k, r, lambda c, j=j: icon_card(c, j, T, 170, 1 - mv))
        st = [m0[i] for i in range(1, 5)]
        mattw(ctx, T, t, mo, look=0.4, hop=beat_hop(t, st, 8),
              left=hands_on_ears(ramp(t, m0[3] - 0.1, m0[3] + 0.3) * (1 - ramp(t, m0[4] - 0.1, m0[4] + 0.3))),
              right=hands_on_ears(ramp(t, m0[3] - 0.1, m0[3] + 0.3) * (1 - ramp(t, m0[4] - 0.1, m0[4] + 0.3))))
        bunny_t(ctx, T, hop=beat_hop(t, st, 8) + hop_at(t, s1 + 0.2, 14, 1.2), wave=2.3 + 0.3 * math.sin(T * 5) if t > s1 else None)
        ear_glow(ctx, T, max(0.8 * ramp(t, m0[3] - 0.1, m0[3] + 0.3) * (1 - ramp(t, m0[4] - 0.1, m0[4] + 0.3)), 0.8 * ramp(t, s1, s1 + 0.4)),
                 hop=hop_at(t, s1 + 0.2, 14, 1.2))
    elif s == 5:
        # your turn: do each step with Matt (soft pulsing card shows the step)
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        beach(ctx, T)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, s1)])
        items = [(TXT["yourturn"], YT, 0.3, m0[1] - 0.05)]
        for j in range(4):
            b = m0[j + 2] - 0.05 if j < 3 else s1 - 0.05
            items.append((TXT["turn"][j], STEPCOL[j], m0[j + 1] - 0.1, b))
        items += [(TXT["great"], GREEN, s1, m1[1] - 0.05), (TXT["ready"], CORAL, m1[1], dur + 1)]
        pills(ctx, t, items, y=640)
        for j in range(4):
            a = m0[j + 1] - 0.15; b = (m0[j + 2] - 0.15) if j < 3 else s1 - 0.1
            k = kfrom(t, a, 0.45) * (1 - ramp(t, b - 0.2, b + 0.1))
            if k > 0:
                glow(ctx, 540, 940, 190, k * (0.6 + 0.4 * math.sin(T * 4)), T, "#FFF2B8")
                pop(ctx, 540, 940, k, 0.85 + 0.04 * math.sin(T * 2 * pi * 0.9), lambda c, j=j: icon_card(c, j, T, 160))
        if t > s1:
            sparkles(ctx, T, T0 + s1, 540, 940, 200, n=10, life=2.2)
            floating_hearts(ctx, T, T0 + s1 + 0.3, 540, 1150, n=5, life=2.4)
        look = 0.9 * ramp(t, m0[1] - 0.1, m0[1] + 0.3)
        e = ramp(t, m0[3] - 0.1, m0[3] + 0.3) * (1 - ramp(t, s1 - 0.2, s1 + 0.2))
        cheer = ramp(t, s1, s1 + 0.3)
        mattw(ctx, T, t, mo, look=0.3 + 0.2 * look, left=hands_on_ears(e) + 1.5 * cheer, right=hands_on_ears(e) + 1.5 * cheer,
              hop=hop_at(t, s1, 14, 1.4))
        bunny_t(ctx, T, hop=hop_at(t, s1, 14, 1.4), wave=2.2 + 0.3 * math.sin(T * 5) if t > s1 else None)
        ear_glow(ctx, T, 0.8 * e)
    elif s == 6:
        # Bunny listens: fill the bucket, flip it over, a tall sand tower
        s1 = L[1]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]; m4 = marks(sc, 4)
        beach(ctx, T)
        titles(ctx, t, [(TXT["listen_t"], BLUE, 0.0)])
        pills(ctx, t, [(TXT["listens"], BLUE, 0.3, s1 - 0.05), (TXT["fill"], TEAL, s1, m2[1] - 0.05),
                       (TXT["fills"], TEAL, m2[1], s3 - 0.05), (TXT["flip"], ORNG, s3, m4[0] - 0.05),
                       (TXT["flip2"], ORNG, m4[0], m4[1] - 0.05), (TXT["tower"], BROWN, m4[1], dur + 1)], y=640)
        fill = ease(seq(t, m2[1] - 0.2, 1.8))
        fp = ease(seq(t, m4[0] - 0.1, 0.9))       # flip
        rv = ease(seq(t, m4[1] - 0.2, 0.9))        # lift the bucket off
        if rv > 0:
            draw_at(ctx, CX, CG, lambda c: tower(c, T), SC, min(1, rv * 1.5))
            sparkles(ctx, T, T0 + m4[1], CX, CG - 90, 160, n=8, life=1.8)
        lift = math.sin(fp * pi) * 140 + rv * 260
        def bk(c):
            c.translate(0, -76); c.rotate(pi * fp); c.translate(0, 76)
            bucket(c, fill, T, handle=fp < 0.05)
        draw_at(ctx, CX, CG - lift, bk, SC, 1 - ramp(rv, 0.4, 1.0))
        # the spade scoops sand into the bucket
        sc_on = ramp(t, m2[1] - 0.3, m2[1]) * (1 - ramp(t, m2[1] + 1.8, m2[1] + 2.2))
        ph = (T * 2.4) % 1.0
        if sc_on > 0:
            draw_at(ctx, CX + 170, CG - 175 - 50 * math.sin(ph * pi), lambda c: spade(c, T), 0.8, sc_on, -0.9)
            for i in range(4):
                p = (ph + i * 0.25) % 1.0
                ctx.new_path(); ctx.arc(CX + 150 - 130 * p, CG - 250 + 60 * p * p, 8, 0, 2 * pi)
                ctx.set_source_rgba(*hexc(SAND_D, sc_on * math.sin(p * pi))); ctx.fill()
        talk = max(ramp(t, s1, s1 + 0.3) * (1 - ramp(t, L[1]["start"] + L[1]["dur"], L[1]["start"] + L[1]["dur"] + 0.3)),
                   ramp(t, s3, s3 + 0.3) * (1 - ramp(t, s3 + L[3]["dur"], s3 + L[3]["dur"] + 0.3)))
        mattw(ctx, T, t, mo, look=0.5, right=0.25 + 1.3 * talk, hop=hop_at(t, m4[1], 12, 1.2))
        lis = 0.8 * ramp(t, 0.3, 0.8) * (1 - ramp(t, m4[1], m4[1] + 0.6))
        bunny_t(ctx, T, hop=hop_at(t, m4[1], 14, 1.2) + abs(math.sin(T * 5)) * 6 * sc_on)
        ear_glow(ctx, T, lis)
    elif s == 7:
        # a shell on top; side mounds and a flag pop in; the sandcastle is ready
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]
        beach(ctx, T)
        titles(ctx, t, [(TXT["shell_t"], CORAL, 0.0), (TXT["ready_t"], GREEN, s2)])
        pills(ctx, t, [(TXT["shelltop"], CORAL, 0.3, s1 - 0.05), (TXT["again"], BLUE, s1, m1[1] - 0.05),
                       (TXT["shelltop"], CORAL, m1[1], s2 - 0.05), (TXT["castle"], GREEN, s2, s3 - 0.05),
                       (TXT["together"], PINK, s3, dur + 1)], y=640)
        fly = ease(seq(t, m1[1] - 0.2, 1.0))
        side = kfrom(t, s2, 0.5); fk = ease_out(seq(t, s2 + 0.3, 0.8))
        castle(ctx, T, base=1.0, shell_k=1.0 if fly >= 1 else 0.0, flag_k=fk, side=side)
        if fly < 1:
            x0, y0 = BX - 100, 1260; x1, y1 = CX - 4 * SC, CG - 182 * SC
            x = x0 + (x1 - x0) * fly; y = y0 + (y1 - y0) * fly - math.sin(fly * pi) * 180
            sk = kfrom(t, 0.2, 0.5)
            if sk > 0:
                if t < m1[1]: glow(ctx, x, y - 20, 90, sk * 0.8, T, "#FFE9A8")
                draw_at(ctx, x, y, lambda c: shell(c, T), (0.42 + 0.25 * (1 - fly)) * SC, sk)
        if t > m1[1] + 0.8: sparkles(ctx, T, T0 + m1[1] + 0.8, CX, CG - 200, 140, n=8, life=1.8)
        if t > s2:
            sparkles(ctx, T, T0 + s2 + 0.2, CX, CG - 150, 220, n=10, life=2.4)
            floating_hearts(ctx, T, T0 + s3, 540, 1150, n=5, life=2.6)
        lis = 0.8 * ramp(t, s1, s1 + 0.4) * (1 - ramp(t, m1[1] + 0.4, m1[1] + 0.8))
        cheer = ramp(t, s3, s3 + 0.3)
        mattw(ctx, T, t, mo, look=0.5, right=0.25 + 1.3 * ramp(t, 0.3, 0.6) * (1 - ramp(t, s1 - 0.3, s1)) + 1.6 * cheer,
              left=0.25 + 1.6 * cheer, hop=hop_at(t, s2, 12, 1.4) + hop_at(t, s3, 12, 1.4))
        bunny_t(ctx, T, hop=hop_at(t, s2, 14, 1.4) + hop_at(t, s3, 14, 1.4), wave=2.3 + 0.3 * math.sin(T * 6) if t > s3 else None)
        ear_glow(ctx, T, lis)
    elif s == 8:
        # shh... listen to the beach. Your turn: what do you hear? (soft ? cue and a quiet pause)
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        beach(ctx, T, swell=0.3)
        castle(ctx, T)
        titles(ctx, t, [(TXT["hush_t"], TEAL, 0.0), (TXT["yourturn"], YT, s1)])
        pills(ctx, t, [(TXT["shh"], TEAL, 0.3, m0[1] - 0.05), (TXT["beachsounds"], TEAL, m0[1], s1 - 0.05),
                       (TXT["yourturn"], YT, s1, m1[1] - 0.05), (TXT["whathear"], BLUE, m1[1], dur + 1)], y=640)
        ek = kfrom(t, 0.3, 0.5) * (1 - ramp(t, m1[1] - 0.3, m1[1]))
        if ek > 0:
            glow(ctx, 540, 930, 170, ek * 0.8, T, "#FFE9A8")
            pop(ctx, 540, 930, ek, 0.95 + 0.03 * math.sin(T * 3), lambda c: icon_card(c, 2, T, 130))
        ear_cue(ctx, 540, 930, kfrom(t, m1[1], 0.5), T)
        e = ramp(t, 0.3, 0.8)
        mattw(ctx, T, t, mo, look=0.2, left=hands_on_ears(e), right=hands_on_ears(e))
        bunny_t(ctx, T)
        ear_glow(ctx, T, 0.8 * e)
    elif s == 9:
        # the sounds: big waves (swish, swoosh) and a friendly seagull flying past
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        sw = beat(t, [m0[0], m0[0] + 1.2, m0[1]], 1.6)
        beach(ctx, T, swell=0.4 + 1.0 * sw)
        castle(ctx, T)
        titles(ctx, t, [(TXT["sounds_t"], TEAL, 0.0)])
        pills(ctx, t, [(TXT["swish"], BLUE, m0[0] - 0.1, m0[1] - 0.05), (TXT["waves"], BLUE, m0[1], s1 - 0.05),
                       (TXT["caw"], GOLD, s1 - 0.1, m1[1] - 0.05), (TXT["gull"], GOLD, m1[1], s2 - 0.05),
                       (TXT["greatl"], GREEN, s2, dur + 1)], y=640)
        # wave icon while waves are named
        wk = kfrom(t, m0[0], 0.4) * (1 - ramp(t, s1 - 0.4, s1))
        if wk > 0:
            def wave_icon(c):
                c.new_path(); c.arc(0, 0, 130, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
                c.set_source_rgba(*hexc(BLUE)); c.set_line_width(10); c.stroke()
                c.set_line_cap(cairo.LINE_CAP_ROUND)
                for i, y in enumerate((-30, 20)):
                    c.new_path()
                    for k in range(41):
                        x = -90 + k * 4.5
                        c.line_to(x, y + 18 * math.sin(x * 0.05 + T * 4 + i))
                    c.set_source_rgba(*hexc(("#2C8FC7", "#4FB3E3")[i])); c.set_line_width(14); c.stroke()
            pop(ctx, 540, 900, wk, 1.0, wave_icon)
        # seagull flies in from the right, glides, and leaves to the left
        gp = seq(t, s1 - 0.6, dur - s1 + 0.6)
        if 0 < gp < 1:
            gx = 1200 - 1500 * gp; gy = 880 + 60 * math.sin(gp * 2 * pi)
            draw_at(ctx, gx, gy, lambda c: (c.scale(-1, 1), seagull(c, T)), 1.7)
        mattw(ctx, T, t, mo, look=0.3 + 0.3 * math.sin(T), left=hands_on_ears(ramp(t, 0.2, 0.6) * (1 - ramp(t, s2, s2 + 0.3))) + 1.5 * ramp(t, s2, s2 + 0.3),
              right=hands_on_ears(ramp(t, 0.2, 0.6) * (1 - ramp(t, s2, s2 + 0.3))) + 1.5 * ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, s2, 14, 1.2), wave=2.3 + 0.3 * math.sin(T * 6) if t > m1[1] else None)
        ear_glow(ctx, T, 0.7 * ramp(t, 0.2, 0.6) * (1 - ramp(t, s2, s2 + 0.3)))
    elif s == 10:
        # game: Listen and Do — hands up high, wave hello
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        beach(ctx, T)
        castle(ctx, T)
        titles(ctx, t, [(TXT["game_t"], ORNG, 0.0)])
        pills(ctx, t, [(TXT["game_t"], ORNG, 0.3, m0[1] - 0.05), (TXT["carefully"], BLUE, m0[1], s1 - 0.05),
                       (TXT["up"], PURP, m1[0] - 0.1, m1[1] - 0.05), (TXT["great"], GREEN, m1[1], m1[2] - 0.05),
                       (TXT["wave"], PINK, m1[2] - 0.1, m1[3] - 0.05), (TXT["great"], GREEN, m1[3], dur + 1)], y=640)
        ek = kfrom(t, m0[1] - 0.1, 0.5) * (1 - ramp(t, s1 - 0.3, s1))
        if ek > 0:
            pop(ctx, 540, 930, ek, 0.9, lambda c: icon_card(c, 2, T, 130))
        upk = ramp(t, m1[0], m1[0] + 0.35) * (1 - ramp(t, m1[2] - 0.3, m1[2]))
        for i, (a_, b_) in enumerate(((m1[0] - 0.1, m1[2] - 0.2), (m1[2] - 0.1, dur + 1))):
            hk = kfrom(t, a_, 0.45) * (1 - ramp(t, b_ - 0.3, b_))
            if hk > 0:
                glow(ctx, 540, 930, 160, hk * 0.7, T, "#FFF2B8")
                rot = 0.0 if i == 0 else 0.35 * math.sin(T * 2 * pi * 1.2)
                pop(ctx, 540, 930 - (20 * abs(math.sin(T * 3)) if i == 0 else 0), hk, 1.0,
                    lambda c, i=i, rot=rot: (c.new_path(), c.arc(0, 0, 130, 0, 2 * pi), c.set_source_rgba(1, 1, 1, 0.95), c.fill_preserve(),
                                             c.set_source_rgba(*hexc((PURP, PINK)[i])), c.set_line_width(10), c.stroke(),
                                             draw_at(c, 0, 10, lambda cc: hand(cc), 1.0, 1.0, rot)))
        wv = ramp(t, m1[2], m1[2] + 0.3)
        if t > m1[1]: sparkles(ctx, T, T0 + m1[1], 540, 950, 170, n=6, life=1.6)
        if t > m1[3]: sparkles(ctx, T, T0 + m1[3], 540, 950, 170, n=6, life=1.6)
        mattw(ctx, T, t, mo, look=0.3, left=0.25 + 2.05 * upk, right=0.25 + 2.05 * upk, wave_on=wv)
        bunny_t(ctx, T, wave=(2.6 if upk > 0.5 else (2.2 + 0.35 * math.sin(T * 6) if wv > 0.5 else None)),
                hop=beat_hop(t, [m1[1], m1[3]], 10))
    elif s == 11:
        # your turn: jump, jump! hop like a bunny! great listening ears
        m0 = marks(sc, 0); s1 = L[1]["start"]
        beach(ctx, T)
        castle(ctx, T)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, s1)])
        pills(ctx, t, [(TXT["yourturn"], YT, 0.3, m0[1] - 0.05), (TXT["jump"], PURP, m0[1], m0[2] - 0.05),
                       (TXT["hop"], PINK, m0[2], m0[3] - 0.05), (TXT["still"], GREEN, m0[3], s1 - 0.05),
                       (TXT["greatears"], GREEN, s1, dur + 1)], y=640)
        j1 = hop_at(t, m0[1], 40, 1.3); j2 = hop_at(t, m0[2] + 0.2, 26, min(2.0, m0[3] - m0[2] - 0.1))
        sk = kfrom(t, m0[3] - 0.1, 0.45) * (1 - ramp(t, s1 - 0.3, s1))
        if sk > 0:
            glow(ctx, 540, 950, 170, sk * 0.7, T, "#FFF2B8")
            pop(ctx, 540, 950, sk, 0.85, lambda c: icon_card(c, 3, T, 130))
        for i, mm in enumerate((m0[1], m0[2] + 0.2)):
            k = kfrom(t, mm, 0.3) * (1 - ramp(t, mm + 1.0, mm + 1.3))
            if k > 0:
                draw_at(ctx, 540, 960 - 30 * abs(math.sin((t - mm) * pi / 0.5)), lambda c, i=i: (
                    star(c, 0, 0, 90, T * 0.5), fs(c, ("#FFD45A", "#FFB3C6")[i], "#C89A2A")), 1.0, k)
        if t > s1:
            sparkles(ctx, T, T0 + s1, 540, 950, 220, n=10, life=2.2)
            floating_hearts(ctx, T, T0 + s1 + 0.2, 540, 1150, n=6, life=2.6)
        mattw(ctx, T, t, mo, look=0.3, hop=j1 + j2 + hop_at(t, s1, 10, 1.0), left=0.25 + 1.6 * ramp(t, s1, s1 + 0.3),
              right=0.25 + 1.6 * ramp(t, s1, s1 + 0.3))
        bunny_t(ctx, T, hop=j1 + j2 * 1.4 + hop_at(t, s1, 10, 1.0), wave=2.2 + 0.3 * math.sin(T * 5) if t > s1 else None)
    elif s == 12:
        # recap: four round badges in a row, one by one, each with its word
        m1 = marks(sc, 1); s2 = L[2]["start"]
        beach(ctx, T)
        castle(ctx, T)
        title(ctx, TXT["rem_t"], t, PINK)
        PX = [(180, 895), (415, 805), (655, 805), (862, 895)]
        for j in range(4):
            k = kfrom(t, m1[j] - 0.1, 0.45)
            if k <= 0: continue
            lit = beat(t, [m1[j] + 0.2], 0.9) + 0.3 * ramp(t, s2, s2 + 0.4)
            x, y0 = PX[j]; y = y0 + 6 * math.sin(T * 2 + j)
            if lit > 0: glow(ctx, x, y, 120, min(1, lit), T, "#FFF2B8")
            pop(ctx, x, y, k, 1.0 + 0.06 * min(1, lit), lambda c, j=j: icon_card(c, j, T, 98, min(1, lit), waves=False))
            def lab(c, j=j):
                c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(42)
                w = min(c.text_extents(TXT["steps"][j]).x_advance, 210) + 30
                rrect(c, -w / 2, -31, w, 62, 31); c.set_source_rgba(1, 1, 1, 0.92); c.fill()
                fit_text(c, TXT["steps"][j], 0, 14, 42, 210, STEPCOL[j])
            pop(ctx, x, y0 + 128, k, 1.0, lab)
        items = [(TXT["steps"][j], STEPCOL[j], m1[j] - 0.1, (m1[j + 1] - 0.05) if j < 3 else s2 - 0.05) for j in range(4)]
        items.insert(0, (TXT["rem_t"], PINK, 0.3, m1[0] - 0.15))
        items.append((TXT["thanks"], CORAL, s2, dur + 1))
        pills(ctx, t, items, y=640)
        if t > s2: floating_hearts(ctx, T, T0 + s2, 540, 1200, n=5, life=2.4)
        mattw(ctx, T, t, mo, look=0.4, left=0.25 + 1.9 * ramp(t, s2, s2 + 0.3), right=0.25 + 1.9 * ramp(t, s2, s2 + 0.3),
              hop=hop_at(t, s2, 12, 1.4) + beat_hop(t, m1, 10))
        bunny_t(ctx, T, hop=hop_at(t, s2, 12, 1.4) + beat_hop(t, m1, 10))
    else:
        # goodbye at a warm golden beach
        m0 = marks(sc, 0)
        beach(ctx, T)
        castle(ctx, T)
        glow(ctx, CX, CG - 120, 200, 0.5, T, "#FFE9A8")
        title(ctx, TXT["bye_t"], t, PINK)
        pills(ctx, t, [(TXT["bye"], TEAL, 0.5, m0[1] - 0.05)], y=640)
        floating_hearts(ctx, T, T0 + 0.6, 540, 1050, n=6, life=3.0)
        if t > 3.6: floating_hearts(ctx, T, T0 + 3.6, 540, 1050, n=6, life=3.0)
        mattw(ctx, T, t, mo, wave_on=1.0, look=0.4, hop=hop_at(t, 0.5, 10, 1.0))
        bunny_t(ctx, T, wave=2.2 + 0.3 * math.sin(T * 5), hop=hop_at(t, m0[1], 12, 1.0))
