"""Episode 23: The Four Seasons with Matt — an original season chant with actions.
One big tree on a park hill changes through the year: pink blossoms in spring,
green leaves and red apples in summer, orange leaves in fall, snowy branches in
winter. Each season has a four-line chant and an action to copy (wiggle fingers
up, clap, twirl like a leaf, hug yourself: brrr!). A season wheel shows the
seasons going round. Then a guessing game: Bunny's pictures (a snowman, a sand
pail at the beach): what season is it?"""
from lib import *

TITLE = "The Four Seasons with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn|the four seasons!"),
    (1, N, "Let's say a season chant!"),
    (2, N, "Every year has four seasons."),
    (2, N, "Spring,|summer,|fall,|and winter."),
    (2, M, "Round and round they go!"),
    (3, N, "First comes spring!"),
    (3, N, "Spring, spring,|flowers grow.|Raindrops fall,|soft and slow."),
    (3, N, "Your turn!|Wiggle your fingers up!"),
    (4, N, "Grow, grow, grow!|Great job!"),
    (4, N, "Next comes summer!"),
    (4, N, "Summer, summer,|hot and bright.|Sunny days|and warm sunlight."),
    (4, N, "Your turn!|Clap in the sunshine!"),
    (5, N, "Clap, clap, clap!|Wonderful!"),
    (5, N, "Then comes fall!"),
    (5, N, "Fall, fall,|leaves come down.|Red and orange,|yellow, brown."),
    (5, N, "Your turn!|Twirl like a leaf!"),
    (6, N, "Twirl, twirl!|Lovely!"),
    (6, N, "And then comes winter!"),
    (6, N, "Winter, winter,|snowflakes fall.|Cozy mittens,|warm for all."),
    (6, N, "Your turn!|Hug yourself,|and say brrr!"),
    (7, N, "Brrr!|So cozy!"),
    (7, M, "Then spring comes back again!"),
    (7, N, "Round and round we go!"),
    (8, N, "Spring, flowers!|Summer, sun!|Fall, leaves!|Winter, snow!"),
    (8, N, "Your turn!|Say it with me!|Spring,|summer,|fall,|winter!"),
    (9, N, "Let's play a guessing game!"),
    (9, N, "Bunny has a picture.|A snowman!"),
    (9, N, "Your turn!|What season is it?"),
    (10, N, "Hmm...|Winter!|Great job!"),
    (10, N, "Next one.|A sand pail at the beach!"),
    (10, N, "Your turn!|What season is it?"),
    (11, N, "Let's see...|Summer!|Wonderful!"),
    (11, M, "You know your seasons!"),
    (12, N, "Let's remember!"),
    (12, N, "Spring,|summer,|fall,|and winter."),
    (12, M, "You did great today!"),
    (13, N, "Bye-bye, seasons!|Bye-bye, friends!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Four Seasons!", hook="What season is it?", four="The four seasons!", chant="Season chant!",
    year="One year, four seasons", seasons=["Spring", "Summer", "Fall", "Winter"], round="Round and round!",
    spring_c=["Spring, spring,", "flowers grow.", "Raindrops fall,", "soft and slow."],
    summer_c=["Summer, summer,", "hot and bright.", "Sunny days", "and warm sunlight."],
    fall_c=["Fall, fall,", "leaves come down.", "Red and orange,", "yellow, brown."],
    winter_c=["Winter, winter,", "snowflakes fall.", "Cozy mittens,", "warm for all."],
    yourturn="Your Turn!", wiggle="Wiggle your fingers up!", grow="Grow, grow, grow!", great_t="Great Job!",
    great="Great job!", clap="Clap in the sunshine!", clap3="Clap, clap, clap!", wonderful="Wonderful!",
    twirl="Twirl like a leaf!", twirl2="Twirl, twirl!", lovely="Lovely!", hug="Hug yourself!", brrr="Brrr!",
    cozy="So cozy!", back="Spring comes back!",
    pairs=["Spring, flowers!", "Summer, sun!", "Fall, leaves!", "Winter, snow!"], saywith="Say it with me!",
    together_t="All Together!",
    game_t="Guessing Game!", picture="Bunny's picture", snowman="A snowman!", which="What season?",
    winter_ans="Winter!", next="Next one!", pail="A sand pail!", summer_ans="Summer!", know="You know your seasons!",
    rem_t="Let's Remember!", did="You did great!", bye_t="Bye-Bye, Friends!", bye="Bye-bye, seasons!",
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
    tw = min(ctx.text_extents(w).x_advance, 600)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 600, col)

PILL_X, PILL_Y = 520, 690

def pill(ctx, x, y, w, col, k, size=58):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def pills(ctx, t, items, y=None, size=58, x=None):
    """items: (label, color, t_in, t_out) shown one after another in the same spot."""
    y = PILL_Y if y is None else y; x = PILL_X if x is None else x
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
def titles(ctx, t, items):
    """items: (label, color, t_on); each title replaces the one before it."""
    for i, (lab, col, a) in enumerate(items):
        b = items[i + 1][2] if i + 1 < len(items) else 1e9
        if not (a <= t < b): continue
        ctx.push_group(); title(ctx, lab, (t - a + 0.1) if a > 0 else 5.0, col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, b - 0.4, b))


# ---------------- colors ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, RED = "#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C", "#E89A12", "#D9483B"
SCOL = ["#D9467A", "#E89A12", "#E0742A", "#2F78C4"]      # spring, summer, fall, winter (text/borders)
WED = ["#FFC9DC", "#FFE78F", "#FFC48F", "#CFE7FF"]       # light wedge fills

# ---------------- layout ----------------
MX, MS = 170, 0.7
BX, BS = 880, 0.5
TX, TY = 540, 900          # tree canopy center
TBASE = 1395               # trunk base on the hill
WX, WY, WR = 540, 935, 250  # season wheel

def mattw(ctx, T, t, mo, x=None, s=None, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None, spin=None):
    """Bunny faces left (toward the middle). spin: turn phase in radians for a gentle twirl."""
    if spin is None:
        bunny(ctx, x, GROUND, s, T, wave=wave, hop=hop, flip=True); return
    cx = math.cos(spin)
    sx = max(abs(cx), 0.12) * (1 if cx >= 0 else -1)
    ctx.save(); ctx.translate(x, 0); ctx.scale(abs(sx), 1); ctx.translate(-x, 0)
    bunny(ctx, x, GROUND, s, T, wave=wave, hop=hop, flip=(sx > 0)); ctx.restore()

# ---------------- season icons ----------------
def flower_icon(c, T=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, 20); c.curve_to(-4, 45, 4, 60, 0, 80); c.set_source_rgba(*hexc("#3E8A35")); c.set_line_width(9); c.stroke()
    ellipse(c, 18, 58, 20, 9, -0.5); fs(c, "#6CC85A", "#2E7A2E", 3)
    for k in range(5):
        a = k * 2 * pi / 5 - pi / 2 + 0.1 * math.sin(T * 2)
        c.new_path(); c.arc(28 * math.cos(a), -10 + 28 * math.sin(a), 22, 0, 2 * pi); fs(c, "#FF8FB8", "#C04878", 3)
    c.new_path(); c.arc(0, -10, 17, 0, 2 * pi); fs(c, "#FFD23F", "#E89A12", 3)

def sun_icon(c, T=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(10):
        a = i * pi / 5 + T * 0.4
        c.new_path(); c.move_to(48 * math.cos(a), 48 * math.sin(a)); c.line_to(68 * math.cos(a), 68 * math.sin(a))
        c.set_source_rgba(*hexc("#FFB627")); c.set_line_width(10); c.stroke()
    c.new_path(); c.arc(0, 0, 40, 0, 2 * pi); fs(c, "#FFD23F", "#E89A12", 4)

def leaf_shape(c, col="#F08A3C", line="#B0521A", s=1.0, vein=True):
    c.save(); c.scale(s, s)
    c.new_path(); c.move_to(0, -52); c.curve_to(30, -40, 46, -4, 0, 44); c.curve_to(-46, -4, -30, -40, 0, -52); c.close_path()
    fs(c, col, line, 4)
    if vein:
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc(line, 0.7)); c.set_line_width(3.5)
        c.new_path(); c.move_to(0, -40); c.line_to(0, 62); c.stroke()
        for y, d in ((-18, 1), (-18, -1), (6, 1), (6, -1)):
            c.new_path(); c.move_to(0, y + 12); c.line_to(d * 18, y); c.stroke()
    c.restore()

def leaf_icon(c, T=0.0):
    c.save(); c.rotate(0.35 + 0.08 * math.sin(T * 2)); leaf_shape(c, s=1.05); c.restore()

def flake(c, r, col="#5AA9E6", lw=7):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc(col)); c.set_line_width(lw)
    for i in range(6):
        a = i * pi / 3
        ca, sa = math.cos(a), math.sin(a)
        c.new_path(); c.move_to(0, 0); c.line_to(r * ca, r * sa); c.stroke()
        for f in (0.55,):
            bx, by = r * f * ca, r * f * sa
            for d in (-1, 1):
                b = a + d * 0.7
                c.new_path(); c.move_to(bx, by); c.line_to(bx + r * 0.3 * math.cos(b), by + r * 0.3 * math.sin(b)); c.stroke()

def flake_icon(c, T=0.0):
    c.save(); c.rotate(T * 0.3); flake(c, 56); c.restore()

ICONS = [flower_icon, sun_icon, leaf_icon, flake_icon]

def mitten(c, T=0.0, col="#E8504A"):
    c.new_path(); c.move_to(-34, 40); c.line_to(-36, -10); c.curve_to(-38, -62, 30, -66, 32, -10); c.line_to(34, 40); c.close_path(); fs(c, col, "#8E2B26", 4)
    ellipse(c, -40, -2, 15, 24, -0.4); fs(c, col, "#8E2B26", 4)
    rrect(c, -40, 30, 80, 30, 10); fs(c, "#FFFFFF", "#9C8E86", 4)
    for x in (-24, 0, 24):
        c.new_path(); c.arc(x, -20, 5, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.8); c.fill()

def clap_icon(c, T=0.0):
    k = abs(math.sin(T * pi * 2.2))
    for d in (-1, 1):
        c.save(); c.translate(d * (10 + 22 * k), 0); c.rotate(d * (0.25 + 0.2 * k))
        ellipse(c, 0, 10, 26, 34); fs(c, "#F2C29A", "#B07A55", 3)
        for j, fy in enumerate((-30, -22, -14)):
            ellipse(c, -d * (8 - j * 6), fy - 10, 8, 16); fs(c, "#F2C29A", "#B07A55", 3)
        c.restore()
    if k < 0.3:
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc(GOLD)); c.set_line_width(6)
        for a in (-2.3, -1.57, -0.85):
            c.new_path(); c.move_to(56 * math.cos(a), -20 + 56 * math.sin(a)); c.line_to(76 * math.cos(a), -20 + 76 * math.sin(a)); c.stroke()

def wiggle_icon(c, T=0.0):
    for d in (-1, 1):
        c.save(); c.translate(d * 34, 0); c.rotate(d * 0.15 + 0.15 * math.sin(T * 9 + d))
        rrect(c, -10, 20, 20, 50, 9); fs(c, "#F2C29A", "#B07A55", 3)
        ellipse(c, 0, 14, 26, 24); fs(c, "#F2C29A", "#B07A55", 3)
        for j, fx in enumerate((-16, -5, 6, 17)):
            ellipse(c, fx, -14 - 4 * math.sin(T * 12 + j), 6, 15); fs(c, "#F2C29A", "#B07A55", 3)
        c.restore()

def swirl_icon(c, T=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path()
    for i in range(60):
        a = i / 60 * 1.7 * 2 * pi; r = 8 + i * 0.75
        c.line_to(r * math.cos(a), r * math.sin(a))
    c.set_source_rgba(*hexc(ORNG)); c.set_line_width(7); c.stroke()
    c.save(); c.rotate(T * 1.5); c.translate(52, 0); leaf_shape(c, s=0.38, vein=False); c.restore()

def hug_icon(c, T=0.0):
    c.save(); c.translate(0, 4 * math.sin(T * 3))
    heart(c, 0, 4, 40); fs(c, "#FF8FA8", "#C04878", 4)
    c.restore()
    for d in (-1, 1):
        c.save(); c.translate(d * 62, -30); flake(c, 16, "#5AA9E6", 4); c.restore()

CUE = dict(wiggle=wiggle_icon, clap=clap_icon, twirl=swirl_icon, hug=hug_icon)

def action_cue(ctx, x, y, k, T, kind, col):
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 78, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(col)); c.set_line_width(8); c.stroke()
        draw_at(c, 0, 4, lambda cc: CUE[kind](cc, T), 0.9)
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

# ---------------- cards and the season wheel ----------------
def card(c, label, icon, col, T, w=200, h=220, qmark=False):
    rrect(c, -w / 2 + 6, -h / 2 + 9, w, h, 30); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 30); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(8); c.stroke()
    if qmark:
        text(c, "?", 0, 45, 140, YT); return
    c.save(); rrect(c, -w / 2, -h / 2, w, h, 30); c.clip()
    c.new_path(); c.rectangle(-w / 2, h / 2 - h * 0.25, w, h * 0.25); c.set_source_rgba(*hexc(col)); c.fill(); c.restore()
    fit_text(c, label, 0, h / 2 - h * 0.075, 44 * h / 220, w - 24, "#FFFFFF")
    draw_at(c, 0, -h * 0.13, lambda cc: icon(cc, T), 0.85 * h / 220)

def wheel(ctx, T, cx, cy, R, rot=0.0, appear=(1, 1, 1, 1), lit=(0, 0, 0, 0), alpha=1.0):
    if alpha <= 0: return
    ctx.push_group()
    ctx.new_path(); ctx.arc(cx + 8, cy + 12, R + 10, 0, 2 * pi); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.fill()
    ctx.new_path(); ctx.arc(cx, cy, R + 10, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    for i in range(4):
        k = appear[i]
        if k <= 0: continue
        a0 = -pi / 2 + i * pi / 2 + rot
        r = R * (0.5 + 0.5 * ease_out(k)) * (1 + 0.05 * lit[i])
        ctx.push_group()
        ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r, a0 + 0.02, a0 + pi / 2 - 0.02); ctx.close_path()
        ctx.set_source_rgba(*hexc(WED[i])); ctx.fill_preserve()
        if lit[i] > 0:
            ctx.set_source_rgba(1, 1, 1, 0.35 * lit[i]); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(SCOL[i])); ctx.set_line_width(7); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
        am = a0 + pi / 4
        ix, iy = cx + r * 0.56 * math.cos(am), cy + r * 0.56 * math.sin(am)
        draw_at(ctx, ix, iy - 22 * r / R, lambda c, i=i: ICONS[i](c, T), 0.62 * r / R * (1 + 0.15 * lit[i]))
        fit_text(ctx, TXT["seasons"][i], ix, iy + 62 * r / R, 40 * r / R, 140 * r / R, SCOL[i])
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6))
    # hub with a little round-and-round arrow
    ctx.new_path(); ctx.arc(cx, cy, R * 0.17, 0, 2 * pi); fs(ctx, "#FFFFFF", "#9C8E86", 5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ra = R * 0.1; s0 = T * 1.2
    ctx.new_path(); ctx.arc(cx, cy, ra, s0, s0 + 1.5 * pi); ctx.set_source_rgba(*hexc(GREEN)); ctx.set_line_width(7); ctx.stroke()
    ex, ey = cx + ra * math.cos(s0 + 1.5 * pi), cy + ra * math.sin(s0 + 1.5 * pi)
    tang = s0 + 1.5 * pi + pi / 2
    ctx.new_path(); ctx.move_to(ex + 11 * math.cos(tang), ey + 11 * math.sin(tang))
    ctx.line_to(ex + 9 * math.cos(tang + 2.3), ey + 9 * math.sin(tang + 2.3)); ctx.line_to(ex + 9 * math.cos(tang - 2.3), ey + 9 * math.sin(tang - 2.3))
    ctx.close_path(); ctx.set_source_rgba(*hexc(GREEN)); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

# ---------------- the park world ----------------
SKY = [("#BDE5FF", "#FFEFF5"), ("#8ED2FF", "#FFF4D0"), ("#BCD9EF", "#FCE2C4"), ("#C7D8E8", "#F3F7FB")]
HILL1 = ["#A8DE92", "#97D677", "#DCC173", "#F4F8FC"]
HILL2 = ["#80CB6F", "#5FBB4E", "#CDA24D", "#E3ECF5"]
CL = [(0, -40, 112), (-125, 12, 96), (125, 2, 100), (-72, -132, 92), (72, -140, 96), (0, 72, 92), (-182, -70, 72), (182, -82, 76), (0, -205, 70)]
rng = np.random.default_rng(23)
BLOSS = [(TX + x, TY + y) for x, y in zip(rng.uniform(-230, 230, 70), rng.uniform(-260, 140, 70))
         if any(math.hypot(x - cx, y - cy) < r * 0.85 for cx, cy, r in CL)]
APPLES = [(-110, 40), (95, 50), (-30, -110), (150, -60), (40, 80), (-160, -40), (60, -190)]
BRANCHES = [((540, 1120), (420, 960)), ((420, 960), (350, 880)), ((420, 960), (430, 840)), ((540, 1080), (660, 930)),
            ((660, 930), (730, 860)), ((660, 930), (640, 800)), ((540, 1060), (545, 760)), ((545, 860), (470, 760)), ((545, 840), (610, 720))]
GROUND_SPOTS = [(int(x), int(y)) for x, y in zip(np.random.default_rng(5).uniform(40, 1040, 22), np.random.default_rng(6).uniform(1575, 1870, 22))]
LEAVES = [(rng.uniform(60, 1020), rng.uniform(0, 1), rng.uniform(0, 6.3), ("#F08A3C", "#E5532E", "#F7C548", "#B9783E")[i % 4]) for i in range(14)]
FLAKES = [(rng.uniform(0, 1080), rng.uniform(0, 1), rng.uniform(6, 13), rng.uniform(0, 6.3)) for _ in range(46)]

def clouds(ctx, T, col=(1, 1, 1, 0.92), n=3):
    for x0, y, s, sp in ((150, 640, 0.9, 8), (760, 700, 0.75, 6), (430, 780, 0.6, 7))[:n]:
        x = (x0 + T * sp) % 1400 - 160
        ctx.set_source_rgba(*col)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()

def tree(ctx, T, s, bloom=1.0, grow=1.0):
    sw = math.sin(T * 1.0) * 3
    # trunk and branches
    ctx.new_path(); ctx.move_to(498, TBASE); ctx.curve_to(520, 1300, 522, 1180, 526, 1060); ctx.line_to(556, 1060)
    ctx.curve_to(560, 1180, 562, 1300, 584, TBASE); ctx.close_path(); fs(ctx, "#8A5A3A", "#5A3A24", 5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for (x0, y0), (x1, y1) in BRANCHES:
        w = 22 if y0 > 1000 else 13
        ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1 + sw * (1060 - y1) / 300, y1)
        ctx.set_source_rgba(*hexc("#7A4E30")); ctx.set_line_width(w); ctx.stroke()
        if s == 3 and abs(x1 - x0) > abs(y1 - y0) * 0.5:   # soft snow on the sloping branches
            ctx.new_path(); ctx.move_to(x0, y0 - w * 0.45); ctx.line_to(x1 + sw * (1060 - y1) / 300, y1 - w * 0.45)
            ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(w * 0.55); ctx.stroke()
    if s == 3: return
    cols = {0: ("#A8DE8C", "#86CC70"), 1: ("#56B84A", "#3E9C3A")}
    for i, (cx, cy, r) in enumerate(CL):
        if s == 2 and i in (5, 8): continue
        if s == 2:
            col = ("#F08A3C", "#E5532E", "#F7C548")[i % 3]; dk = "#C0602A"
        else:
            col, dk = cols[s]
        rr = r * (0.4 + 0.6 * grow)
        ctx.new_path(); ctx.arc(TX + cx + sw, TY + cy + 10, rr, 0, 2 * pi); ctx.set_source_rgba(*hexc(dk)); ctx.fill()
        ctx.new_path(); ctx.arc(TX + cx + sw, TY + cy, rr, 0, 2 * pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    if s == 0 and bloom > 0:
        for j, (x, y) in enumerate(BLOSS):
            k = max(0.0, min(1.0, bloom * 1.6 - j / len(BLOSS) * 0.6))
            if k <= 0: continue
            for q in range(5):
                a = q * 2 * pi / 5 + j
                ctx.new_path(); ctx.arc(x + sw + 10 * k * math.cos(a), y + 10 * k * math.sin(a), 8 * k, 0, 2 * pi)
                ctx.set_source_rgba(*hexc("#FFB6CF" if j % 3 else "#FFFFFF")); ctx.fill()
            ctx.new_path(); ctx.arc(x + sw, y, 4 * k, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
    if s == 1:
        for ax, ay in APPLES:
            ctx.new_path(); ctx.arc(TX + ax + sw, TY + ay, 20, 0, 2 * pi); fs(ctx, "#E8504A", "#8E2B26", 3)
            ctx.new_path(); ctx.arc(TX + ax + sw - 6, TY + ay - 7, 5, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

def tulip(ctx, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(0, -40); ctx.set_source_rgba(*hexc("#3E8A35")); ctx.set_line_width(5); ctx.stroke()
    ellipse(ctx, 8, -14, 10, 5, -0.6); ctx.set_source_rgba(*hexc("#5DB35A")); ctx.fill()
    ctx.new_path(); ctx.move_to(-14, -52); ctx.line_to(-7, -40); ctx.line_to(0, -52); ctx.line_to(7, -40); ctx.line_to(14, -52)
    ctx.curve_to(16, -30, -16, -30, -14, -52); ctx.close_path(); fs(ctx, col, "#8E2B4A", 2)
    ctx.restore()

def pumpkin(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for dx, rx in ((-26, 26), (26, 26), (0, 30)):
        ellipse(ctx, dx, -32, rx, 32); fs(ctx, "#F08A3C", "#B0521A", 4)
    rrect(ctx, -5, -74, 10, 18, 4); fs(ctx, "#6B8E3A", "#3E5A20", 3)
    ctx.restore()

def snowman(c, T=0.0, s=1.0):
    c.save(); c.scale(s, s)
    for y, r in ((60, 70), (-30, 54)):
        c.new_path(); c.arc(0, y, r, 0, 2 * pi); fs(c, "#FFFFFF", "#9FB6CC", 5)
    c.new_path(); c.arc(0, -112, 42, 0, 2 * pi); fs(c, "#FFFFFF", "#9FB6CC", 5)
    # scarf
    rrect(c, -46, -82, 92, 20, 10); fs(c, "#E8504A", "#8E2B26", 3)
    rrect(c, 14, -72, 20, 52, 8); fs(c, "#E8504A", "#8E2B26", 3)
    for y in (-40, 0, 40):
        c.new_path(); c.arc(0, y, 6, 0, 2 * pi); c.set_source_rgba(*hexc("#4A4650")); c.fill()
    for ex in (-14, 14):
        c.new_path(); c.arc(ex, -122, 5.5, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
    c.new_path(); c.move_to(0, -112); c.line_to(30, -106); c.line_to(0, -102); c.close_path(); c.set_source_rgba(*hexc("#F08A3C")); c.fill()
    for i in range(5):
        a = pi * (0.25 + 0.125 * i)
        c.new_path(); c.arc(20 * math.cos(a), -110 + 18 * math.sin(a), 2.8, 0, 2 * pi); c.set_source_rgba(*hexc("#4A4650")); c.fill()
    # stick arms
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc("#7A4E30")); c.set_line_width(6)
    for d in (-1, 1):
        c.new_path(); c.move_to(d * 48, -36); c.line_to(d * 100, -70 + 6 * math.sin(T * 2 + d)); c.stroke()
    c.restore()

def butterfly(ctx, x, y, s, T, col):
    f = 0.35 + 0.65 * abs(math.sin(T * 7))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for d in (-1, 1):
        ellipse(ctx, d * 16 * f, -8, 16 * f, 20, d * 0.3); fs(ctx, col, "#8E2B4A", 2)
        ellipse(ctx, d * 12 * f, 12, 11 * f, 13, -d * 0.3); fs(ctx, col, "#8E2B4A", 2)
    ellipse(ctx, 0, 0, 4, 18); ctx.set_source_rgba(*hexc("#4A3B35")); ctx.fill()
    ctx.restore()

def world(ctx, T, s, bloom=1.0, rain=0.0, show_tree=True, grow=1.0, snowman_k=1.0):
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc(SKY[s][0])[:3]); g.add_color_stop_rgb(1, *hexc(SKY[s][1])[:3])
    ctx.set_source(g); ctx.paint()
    clouds(ctx, T, (1, 1, 1, 0.92) if s != 3 else (0.97, 0.98, 1, 0.95), 2 if s == 1 else 3)
    if s in (0, 1, 2):
        sx, sy, r = (925, 705, 64) if s != 2 else (930, 760, 56)
        glow(ctx, sx, sy, r * (2.4 if s == 1 else 1.8), 0.8 if s == 1 else 0.5, T, "#FFE58A" if s != 2 else "#FFD08A")
        ctx.new_path(); ctx.arc(sx, sy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A" if s != 2 else "#FFC15A")); ctx.fill()
    # hills
    ctx.new_path(); ctx.move_to(0, 1310)
    ctx.curve_to(250, 1220, 420, 1250, 540, 1300); ctx.curve_to(700, 1250, 930, 1210, 1080, 1290)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc(HILL1[s])); ctx.fill()
    if show_tree: tree(ctx, T, s, bloom, grow)
    ctx.new_path(); ctx.move_to(0, 1420)
    ctx.curve_to(300, 1375, 700, 1395, 1080, 1430); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(*hexc(HILL2[s])); ctx.fill()
    # ground details
    for i, (x, y) in enumerate(GROUND_SPOTS):
        if s == 0:
            tulip(ctx, x, y + 40, 1.5, ("#FF8FB8", "#FFD23F", "#C9A6FF")[i % 3])
        elif s == 1:
            sway = math.sin(T * 1.2 + i) * 2
            for k in range(5):
                a = k * 2 * pi / 5
                ctx.new_path(); ctx.arc(x + sway + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi)
                ctx.set_source_rgba(*hexc(("#FFFFFF", "#FFD3E0", "#FFF3A0")[i % 3])); ctx.fill()
            ctx.new_path(); ctx.arc(x + sway, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
        elif s == 2:
            ctx.save(); ctx.translate(x, y); ctx.rotate(i * 1.3); leaf_shape(ctx, ("#F08A3C", "#E5532E", "#F7C548", "#B9783E")[i % 4], "#9A4A1A", 0.32, False); ctx.restore()
        else:
            ellipse(ctx, x, y, 40, 12); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    if s == 2:
        pumpkin(ctx, 330, 1452, 0.75); pumpkin(ctx, 700, 1440, 0.6)
    if s == 3 and snowman_k > 0:
        draw_at(ctx, 700, 1360, lambda c: snowman(c, T), 0.55, snowman_k)
    # moving bits
    if s == 0 and rain > 0:
        x0 = 300; clouds_x = [(x0, 650)]
        for cx, cy in clouds_x:
            ctx.set_source_rgba(1, 1, 1, rain)
            for dx, dy, r in ((0, 0, 50), (50, -22, 60), (105, 0, 50), (50, 14, 50)):
                ctx.new_path(); ctx.arc(cx - 50 + dx, cy + dy, r, 0, 2 * pi); ctx.fill()
            for i in range(9):
                p = ((T * 0.7 + i * 0.37) % 1.0)
                x = cx - 70 + (i * 37) % 150; y = cy + 50 + p * 340
                ctx.new_path(); ctx.move_to(x, y - 14); ctx.curve_to(x + 10, y, x + 8, y + 10, x, y + 10); ctx.curve_to(x - 8, y + 10, x - 10, y, x, y - 14)
                ctx.close_path(); ctx.set_source_rgba(*hexc("#5BB0F0", 0.85 * rain * math.sin(p * pi))); ctx.fill()
    if s == 1:
        butterfly(ctx, 330 + 60 * math.sin(T * 0.6), 1180 + 40 * math.sin(T * 1.1), 0.9, T, "#FF9EC4")
        butterfly(ctx, 760 + 50 * math.sin(T * 0.5 + 2), 1130 + 30 * math.sin(T * 0.9 + 1), 0.8, T + 0.3, "#9FD8FF")
    if s == 2:
        for x0, p0, ph, col in LEAVES:
            p = (T * 0.09 + p0) % 1.0
            x = x0 + 50 * math.sin(T * 0.8 + ph); y = 620 + p * 950
            ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(T * 1.3 + ph) * 0.9)
            ctx.push_group(); leaf_shape(ctx, col, "#9A4A1A", 0.42, False); ctx.pop_group_to_source(); ctx.paint_with_alpha(math.sin(p * pi) ** 0.5)
            ctx.restore()
    if s == 3:
        for x0, p0, r, ph in FLAKES:
            p = (T * 0.06 + p0) % 1.0
            x = x0 + 25 * math.sin(T * 0.7 + ph); y = 160 + p * 1760
            a = 0.95 * math.sin(p * pi) ** 0.3
            ctx.new_path(); ctx.arc(x, y, r * 0.85, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
            ctx.set_source_rgba(*hexc("#9FB6CC", 0.6 * a)); ctx.set_line_width(2); ctx.stroke()

def world_mix(ctx, T, a, b, p, **kw):
    """Crossfade from season a to season b (p from 0 to 1)."""
    if p <= 0: world(ctx, T, a, **kw); return
    if p >= 1: world(ctx, T, b, **kw); return
    world(ctx, T, a, **kw)
    ctx.push_group(); world(ctx, T, b, **kw); ctx.pop_group_to_source(); ctx.paint_with_alpha(ease(p))

def chant_pills(ctx, t, words, ms, end, col, y=650):
    items = []
    for j in range(4):
        b = ms[j + 1] - 0.05 if j < 3 else end
        items.append((words[j], col, ms[j] - 0.1, b))
    pills(ctx, t, items, y=y, size=76, x=540)

def beat_hop(t, ms, amp=12):
    return amp * beat(t, ms, 0.45)

PIC_X, PIC_Y = 540, 900

def picture(ctx, T, k, which, rev, glowk=0.0):
    """Bunny's framed picture. which: 'snow' or 'pail'; rev: 0 = '?' cover, 1 = picture shown."""
    if k <= 0: return
    def d(c):
        rrect(c, -205, -185, 410, 370, 30); fs(c, "#F2C58A", "#8A5A2B", 8)
        rrect(c, -180, -160, 360, 320, 18); c.set_source_rgba(1, 1, 1, 1); c.fill()
        c.save(); rrect(c, -180, -160, 360, 320, 18); c.clip()
        if which == "snow":
            g = cairo.LinearGradient(0, -160, 0, 160); g.add_color_stop_rgb(0, *hexc("#CFE2F2")[:3]); g.add_color_stop_rgb(1, *hexc("#F4F8FC")[:3])
            c.set_source(g); c.paint()
            ellipse(c, 0, 150, 260, 70); c.set_source_rgba(1, 1, 1, 1); c.fill()
            for i in range(14):
                c.new_path(); c.arc(-160 + (i * 53) % 320, -140 + (i * 89) % 230, 5, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
            draw_at(c, 0, 60, lambda cc: snowman(cc, T), 0.82)
        else:
            c.new_path(); c.rectangle(-180, -160, 360, 140); c.set_source_rgba(*hexc("#8ED2FF")); c.fill()
            c.new_path(); c.rectangle(-180, -40, 360, 60); c.set_source_rgba(*hexc("#4FA6E8")); c.fill()
            for i in range(4):
                c.new_path(); c.arc(-140 + i * 90, -22, 20, pi, 2 * pi); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(5); c.stroke()
            c.new_path(); c.rectangle(-180, 10, 360, 160); c.set_source_rgba(*hexc("#F7DFA0")); c.fill()
            c.new_path(); c.arc(120, -110, 34, 0, 2 * pi); c.set_source_rgba(*hexc("#FFD95A")); c.fill()
            # pail and shovel
            c.new_path(); c.move_to(-70, 10); c.line_to(50, 10); c.line_to(34, 120); c.line_to(-54, 120); c.close_path(); fs(c, "#E8504A", "#8E2B26", 5)
            rrect(c, -78, 0, 136, 20, 8); fs(c, "#F06A5A", "#8E2B26", 4)
            c.new_path(); c.arc(-10, 10, 62, pi * 1.05, pi * 1.95); c.set_source_rgba(*hexc("#8E2B26")); c.set_line_width(6); c.stroke()
            star(c, -10, 70, 22); c.set_source_rgba(*hexc("#FFD45A")); c.fill()
            c.save(); c.translate(100, 70); c.rotate(0.5)
            rrect(c, -7, -90, 14, 90, 6); fs(c, "#FFD23F", "#C9821A", 3)
            c.new_path(); c.move_to(-24, 0); c.line_to(24, 0); c.line_to(16, 46); c.curve_to(6, 58, -6, 58, -16, 46); c.close_path(); fs(c, "#FFD23F", "#C9821A", 3)
            c.restore()
        c.restore()
        if rev < 1:
            c.push_group()
            rrect(c, -180, -160, 360, 320, 18); c.set_source_rgba(*hexc("#FFE4EE")); c.fill()
            text(c, "?", 0, 60, 190, YT)
            c.pop_group_to_source(); c.paint_with_alpha(1 - ease(rev))
    if glowk > 0: glow(ctx, PIC_X, PIC_Y, 300, glowk, T)
    pop(ctx, PIC_X, PIC_Y + 6 * math.sin(T * 2), k, 1.0, d)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: the tree flips through the seasons while the season wheel spins in
        m1 = marks(sc, 1); s2 = L[2]["start"]
        cyc = [0, 1, 2, 3, 0]
        i = min(int(t / 0.85), 4); p = ramp(t, i * 0.85 + 0.55, i * 0.85 + 0.85) if i < 4 else 0
        world_mix(ctx, T, cyc[i], cyc[min(i + 1, 4)], p)
        k = kfrom(t, 0.0, 0.9)
        rot = -2 * pi * (1 - ease_out(seq(t, 0.0, 1.6))) + 0.05 * math.sin(T)
        glow(ctx, WX, WY, 330, 0.6 * k, T, "#FFFFFF")
        ctx.save(); ctx.translate(WX, WY); s_ = 0.4 + 0.6 * k; ctx.scale(s_, s_); ctx.translate(-WX, -WY)
        wheel(ctx, T, WX, WY, WR, rot, lit=[beat(t, [0.3 + 0.85 * j], 0.8) for j in range(4)], alpha=min(1, k * 1.5))
        ctx.restore()
        sparkles(ctx, T, T0 + 0.3, WX, WY, 260, n=8, life=1.8)
        title(ctx, TXT["title"], t, GREEN)
        pills(ctx, t, [(TXT["hook"], YT, 0.3, m1[1] - 0.05), (TXT["four"], GREEN, m1[1], s2 - 0.05),
                       (TXT["chant"], PINK, s2 + 0.1, dur + 1)], y=650)
        mattw(ctx, T, t, mo, wave_on=1.0 - 0.7 * ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.7), look=0.3,
              hop=hop_at(t, s2 + 0.2, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, 0.4, 14, 1.2) + hop_at(t, s2 + 0.2, 12, 1.2), wave=2.2 + 0.3 * math.sin(T * 5) if t < 2.4 or t > s2 else None)
    elif s == 2:
        m1 = marks(sc, 1); s2 = L[2]["start"]
        world(ctx, T, 0, show_tree=False)
        appear = [kfrom(t, m1[j] - 0.1, 0.5) for j in range(4)]
        lit = [beat(t, [m1[j] + 0.2], 0.9) for j in range(4)]
        rot = 2 * pi * ease(seq(t, s2 + 0.1, 2.4))
        wheel(ctx, T, WX, WY, WR, rot, appear, lit, alpha=kfrom(t, 0.1, 0.5))
        for j in range(4):
            if 0 < appear[j] < 1: sparkles(ctx, T, T0 + m1[j], WX, WY, 220, n=5, life=1.2)
        title(ctx, TXT["year"] if t < m1[0] - 0.2 else TXT["title"], t if t < m1[0] - 0.2 else t - m1[0] + 0.3, GREEN)
        items = [(TXT["seasons"][j], SCOL[j], m1[j] - 0.1, (m1[j + 1] - 0.05) if j < 3 else s2 - 0.05) for j in range(4)]
        items.append((TXT["round"], GREEN, s2 + 0.1, dur + 1))
        pills(ctx, t, items, y=640, size=66, x=540)
        mattw(ctx, T, t, mo, look=0.4, right=0.25 + 2.3 * ramp(t, s2, s2 + 0.4) * (1 - ramp(t, dur - 1.2, dur - 0.6)), hop=beat_hop(t, m1))
        bunny_t(ctx, T, hop=beat_hop(t, m1), spin=2 * pi * ease(seq(t, s2 + 0.1, 2.4)) if t > s2 else None)
    elif s == 3:
        # spring: blossoms open, tulips, a soft rain cloud; your turn: wiggle fingers up
        m1 = marks(sc, 1); m2 = marks(sc, 2); s2 = L[2]["start"]
        bloom = ease(seq(t, m1[1] - 0.3, 1.8)) * 0.6 + 0.4 * ease(seq(t, s2 + 1.0, 3.0))
        rain = ramp(t, m1[2] - 0.4, m1[2]) * (1 - ramp(t, m1[3] + 1.6, m1[3] + 2.4))
        world(ctx, T, 0, bloom=0.15 + 0.85 * bloom, rain=rain)
        titles(ctx, t, [(TXT["seasons"][0], SCOL[0], 0.0), (TXT["yourturn"], YT, s2)])
        if t < s2 - 0.1:
            chant_pills(ctx, t, TXT["spring_c"], m1, s2 - 0.1, SCOL[0])
            pills(ctx, t, [(TXT["seasons"][0] + "!", SCOL[0], 0.5, m1[0] - 0.05)], y=660, size=66, x=540)
        else:
            pills(ctx, t, [(TXT["wiggle"], YT, m2[1] - 0.1, dur + 1)], y=660, size=58, x=540)
            action_cue(ctx, 540, 1130, kfrom(t, m2[1], 0.5), T, "wiggle", YT)
        up = ramp(t, m2[1], m2[1] + 0.5)
        wig = 0.15 * math.sin(T * 9) * up
        mattw(ctx, T, t, mo, look=0.4, left=0.25 + 2.35 * up + wig, right=0.25 + 2.35 * up - wig, hop=beat_hop(t, m1))
        bunny_t(ctx, T, hop=beat_hop(t, m1), wave=(2.4 + 0.25 * math.sin(T * 9)) if up > 0.5 else None)
    elif s == 4:
        # "Grow, grow, grow!" then summer: green leaves, red apples, a big warm sun; your turn: clap
        m0 = marks(sc, 0); s1 = L[1]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]; m3 = marks(sc, 3)
        p = ramp(t, s1 - 0.2, s1 + 0.8)
        world_mix(ctx, T, 0, 1, p, grow=1.0)
        if t < s1: sparkles(ctx, T, T0 + 0.3, TX, TY, 230, n=8, life=2.0)
        titles(ctx, t, [(TXT["great_t"], GREEN, 0.0), (TXT["seasons"][1], SCOL[1], s1), (TXT["yourturn"], YT, s3)])
        if t < s1:
            pills(ctx, t, [(TXT["grow"], SCOL[0], 0.3, m0[1] - 0.05), (TXT["great"], GREEN, m0[1], s1 - 0.05)], y=660, size=66, x=540)
        elif t < s3 - 0.1:
            pills(ctx, t, [(TXT["seasons"][1] + "!", SCOL[1], s1, m2[0] - 0.05)], y=660, size=66, x=540)
            chant_pills(ctx, t, TXT["summer_c"], m2, s3 - 0.1, SCOL[1])
        else:
            pills(ctx, t, [(TXT["clap"], YT, m3[1] - 0.1, dur + 1)], y=660, size=58, x=540)
            action_cue(ctx, 540, 1130, kfrom(t, m3[1], 0.5), T, "clap", GOLD)
        up = 1 - ramp(t, m0[1], m0[1] + 0.5)
        wig = 0.15 * math.sin(T * 9) * up
        clap = ramp(t, m3[1], m3[1] + 0.4)
        sw = abs(math.sin(T * pi * 2.2)) * clap
        mattw(ctx, T, t, mo, look=0.4, left=0.25 + 2.35 * up + wig + 1.4 * sw, right=0.25 + 2.35 * up - wig + 1.4 * sw,
              hop=beat_hop(t, m2) + hop_at(t, m0[1], 10, 1.0))
        bunny_t(ctx, T, hop=beat_hop(t, m2) + hop_at(t, m0[1], 10, 1.0), wave=(2.0 + 0.5 * sw) if clap > 0.5 else None)
    elif s == 5:
        # clapping, then fall: orange leaves come down; your turn: twirl like a leaf
        m0 = marks(sc, 0); s1 = L[1]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]; m3 = marks(sc, 3)
        p = ramp(t, s1 - 0.2, s1 + 0.8)
        world_mix(ctx, T, 1, 2, p)
        titles(ctx, t, [(TXT["great_t"], GREEN, 0.0), (TXT["seasons"][2], SCOL[2], s1), (TXT["yourturn"], YT, s3)])
        if t < s1:
            pills(ctx, t, [(TXT["clap3"], GOLD, 0.3, m0[1] - 0.05), (TXT["wonderful"], GREEN, m0[1], s1 - 0.05)], y=660, size=66, x=540)
            for j in range(3):
                tj = 0.75 + j * 0.42
                pop(ctx, 330 + j * 210, 1080, kfrom(t, tj, 0.3) * (1 - ramp(t, m0[1] + 0.6, m0[1] + 1.0)), 0.9, lambda c: clap_icon(c, T))
        elif t < s3 - 0.1:
            pills(ctx, t, [(TXT["seasons"][2] + "!", SCOL[2], s1, m2[0] - 0.05)], y=660, size=66, x=540)
            chant_pills(ctx, t, TXT["fall_c"], m2, s3 - 0.1, SCOL[2])
        else:
            pills(ctx, t, [(TXT["twirl"], YT, m3[1] - 0.1, dur + 1)], y=660, size=58, x=540)
            action_cue(ctx, 540, 1130, kfrom(t, m3[1], 0.5), T, "twirl", ORNG)
        sw = abs(math.sin(T * pi * 2.2)) * (1 - ramp(t, m0[1] - 0.2, m0[1] + 0.3))
        arms = ramp(t, m3[1], m3[1] + 0.5)
        mattw(ctx, T, t, mo, look=0.4 * math.sin(T * 1.5) if arms > 0 else 0.4, left=0.25 + 1.4 * sw + 1.3 * arms, right=0.25 + 1.4 * sw + 1.3 * arms,
              hop=beat_hop(t, m2))
        spin = 2 * pi * 0.45 * max(0.0, t - m3[1]) if t > m3[1] else None
        bunny_t(ctx, T, hop=beat_hop(t, m2), spin=spin)
    elif s == 6:
        # twirling, then winter: snow on the branches, a snowman; your turn: hug yourself, brrr!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]; m3 = marks(sc, 3)
        p = ramp(t, s1 - 0.2, s1 + 0.8)
        world_mix(ctx, T, 2, 3, p, snowman_k=ramp(t, s1 + 0.6, s1 + 1.2))
        titles(ctx, t, [(TXT["great_t"], GREEN, 0.0), (TXT["seasons"][3], SCOL[3], s1), (TXT["yourturn"], YT, s3)])
        if t < s1:
            pills(ctx, t, [(TXT["twirl2"], ORNG, 0.3, m0[1] - 0.05), (TXT["lovely"], GREEN, m0[1], s1 - 0.05)], y=660, size=66, x=540)
        elif t < s3 - 0.1:
            pills(ctx, t, [(TXT["seasons"][3] + "!", SCOL[3], s1, m2[0] - 0.05)], y=660, size=66, x=540)
            chant_pills(ctx, t, TXT["winter_c"], m2, s3 - 0.1, SCOL[3])
            k = kfrom(t, m2[2], 0.5) * (1 - ramp(t, s3 - 0.4, s3))
            pop(ctx, 370, 1080, k, 1.4, lambda c: mitten(c, T, "#E8504A"))
            pop(ctx, 710, 1080, k, 1.4, lambda c: (c.scale(-1, 1), mitten(c, T, "#5AA9E6")))
        else:
            pills(ctx, t, [(TXT["hug"], YT, m3[1] - 0.1, m3[2] + 0.3), (TXT["brrr"], BLUE, m3[2] + 0.3, dur + 1)], y=660, size=62, x=540)
            action_cue(ctx, 540, 1130, kfrom(t, m3[1], 0.5), T, "hug", BLUE)
        arms0 = 1 - ramp(t, m0[1], m0[1] + 0.5)
        shiv = ramp(t, m3[2], m3[2] + 0.3)
        jit = 2.5 * math.sin(T * 30) * shiv
        mattw(ctx, T, t, mo, x=MX + jit, look=0.4, left=0.25 + 1.3 * arms0 - 0.3 * shiv, right=0.25 + 1.3 * arms0 - 0.3 * shiv, hop=beat_hop(t, m2))
        spin = 2 * pi * (0.9 + 0.45 * t) if t < m0[1] else None
        bunny_t(ctx, T, x=BX + jit * 0.6, hop=beat_hop(t, m2), spin=spin)
    elif s == 7:
        # brrr, so cozy! Then spring comes back and the wheel goes round
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]
        p = ramp(t, s1 + 0.2, s1 + 1.2)
        world_mix(ctx, T, 3, 0, p, show_tree=True)
        if t > s1 + 0.3: sparkles(ctx, T, T0 + s1 + 0.3, TX, TY, 230, n=8, life=2.0)
        titles(ctx, t, [(TXT["great_t"], GREEN, 0.0), (TXT["seasons"][0], SCOL[0], s1)])
        pills(ctx, t, [(TXT["brrr"], BLUE, 0.3, m0[1] - 0.05), (TXT["cozy"], PINK, m0[1], s1 - 0.05),
                       (TXT["back"], SCOL[0], s1, s2 - 0.05), (TXT["round"], GREEN, s2, dur + 1)], y=660, size=66, x=540)
        if t < s1: floating_hearts(ctx, T, T0 + m0[1], 540, 1150, n=5, life=2.2)
        wk = kfrom(t, s2 - 0.3, 0.6)
        if wk > 0:
            ctx.save(); ctx.translate(WX, WY + 20); ctx.scale(0.55 + 0.25 * wk, 0.55 + 0.25 * wk); ctx.translate(-WX, -WY)
            wheel(ctx, T, WX, WY, WR, 2 * pi * ease(seq(t, s2, 2.0)), lit=[beat(t, [s2 + 0.4 * j], 0.6) for j in range(4)], alpha=wk)
            ctx.restore()
        shiv = 1 - ramp(t, m0[1], m0[1] + 0.3)
        jit = 2.5 * math.sin(T * 30) * shiv
        mattw(ctx, T, t, mo, x=MX + jit, look=0.4, left=0.25 - 0.3 * shiv + 2.0 * ramp(t, s1, s1 + 0.4) * (1 - ramp(t, s2, s2 + 0.4)),
              hop=hop_at(t, s2, 12, 1.4))
        bunny_t(ctx, T, x=BX + jit * 0.6, hop=hop_at(t, s2, 12, 1.4), spin=2 * pi * ease(seq(t, s2, 2.0)) if t > s2 else None)
    elif s == 8:
        # all together: four cards in an arch light up with each pair
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        world(ctx, T, 1, show_tree=False)
        titles(ctx, t, [(TXT["together_t"], GREEN, 0.0), (TXT["yourturn"], YT, s1)])
        PX = [168, 388, 608, 828]; PY = [880, 880, 880, 880]
        for j in range(4):
            k = kfrom(t, m0[j] - 0.15, 0.45)
            lit = beat(t, [m0[j] + 0.2], 0.9) + beat(t, [m1[2 + j] + 0.2], 0.9)
            if lit > 0: glow(ctx, PX[j], PY[j], 150, min(1, lit), T)
            pop(ctx, PX[j], PY[j] + 5 * math.sin(T * 2 + j) - 30 * beat(t, [m1[2 + j]], 0.5), k, 1.0 + 0.08 * min(1, lit),
                lambda c, j=j: card(c, TXT["seasons"][j], ICONS[j], SCOL[j], T, 184, 230))
        items = [(TXT["pairs"][j], SCOL[j], m0[j] - 0.1, (m0[j + 1] - 0.05) if j < 3 else s1 - 0.05) for j in range(4)]
        items += [(TXT["saywith"], YT, m1[1] - 0.1, m1[2] - 0.05)]
        items += [(TXT["seasons"][j] + "!", SCOL[j], m1[2 + j] - 0.1, (m1[3 + j] - 0.05) if j < 3 else dur + 1) for j in range(4)]
        pills(ctx, t, items, y=650, size=66, x=540)
        if t > m1[5] + 0.5: floating_hearts(ctx, T, T0 + m1[5] + 0.5, 540, 1200, n=5, life=2.2)
        hp = beat_hop(t, m0 + m1[2:], 14)
        mattw(ctx, T, t, mo, x=150, s=0.62, look=0.4, left=0.25 + 2.0 * beat(t, m1[2:], 0.5), right=0.25 + 2.0 * beat(t, m0, 0.5), hop=hp)
        bunny_t(ctx, T, x=900, s=0.46, hop=hp, wave=2.2 if beat(t, m0 + m1[2:], 0.5) > 0.3 else None)
    elif s == 9:
        # guessing game: Bunny's picture of a snowman (it is spring in the park)
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        world(ctx, T, 0)
        titles(ctx, t, [(TXT["game_t"], PINK, 0.0), (TXT["yourturn"], YT, s2)])
        picture(ctx, T, kfrom(t, m1[0] - 0.1, 0.5), "snow", seq(t, m1[1] - 0.2, 0.5))
        if 0 < seq(t, m1[1] - 0.2, 0.5) < 1: sparkles(ctx, T, T0 + m1[1] - 0.2, PIC_X, PIC_Y, 220, n=8, life=1.4)
        pills(ctx, t, [(TXT["picture"], PINK, m1[0], m1[1] - 0.05), (TXT["snowman"], BLUE, m1[1], s2 - 0.05),
                       (TXT["which"], YT, m2[1] - 0.1, dur + 1)], y=650, size=60, x=540)
        ear_cue(ctx, 540, 1180, kfrom(t, m2[1] + 0.3, 0.5), T)
        mattw(ctx, T, t, mo, look=0.5, hop=hop_at(t, 0.3, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, 0.3, 12, 1.2) + hop_at(t, m1[0], 10, 0.8))
    elif s == 10:
        # "Winter!" — the park turns snowy; then the next picture: a sand pail at the beach
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        world_mix(ctx, T, 0, 3, ramp(t, m0[1] - 0.1, m0[1] + 0.7))
        ear_cue(ctx, 540, 1180, 1 - ramp(t, m0[1] - 0.3, m0[1]), T)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[1]), (TXT["game_t"], PINK, s1), (TXT["yourturn"], YT, s2)])
        flip = seq(t, s1 + 0.1, 0.6)
        if flip < 0.5:
            picture(ctx, T, 1.0 - 2 * flip, "snow", 1.0, glowk=0.7 * beat(t, [m0[1] + 0.2], 1.4))
        else:
            picture(ctx, T, kfrom(t, s1 + 0.4, 0.5), "pail", seq(t, m1[1] - 0.2, 0.5))
        if t > m0[1]: sparkles(ctx, T, T0 + m0[1], PIC_X, PIC_Y, 230, n=8, life=1.8)
        pills(ctx, t, [(TXT["winter_ans"], BLUE, m0[1], m0[2] - 0.05), (TXT["great"], GREEN, m0[2], s1 - 0.05),
                       (TXT["next"], PINK, s1 + 0.1, m1[1] - 0.05), (TXT["pail"], RED, m1[1], s2 - 0.05),
                       (TXT["which"], YT, m2[1] - 0.1, dur + 1)], y=650, size=62, x=540)
        ear_cue(ctx, 540, 1180, kfrom(t, m2[1] + 0.3, 0.5), T)
        mattw(ctx, T, t, mo, look=0.5, hop=hop_at(t, m0[2], 12, 1.2), right=0.25 + 2.3 * beat(t, [m0[2]], 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[2], 12, 1.2) + hop_at(t, s1 + 0.3, 10, 0.8))
    elif s == 11:
        # "Summer!" — warm sun comes out
        m0 = marks(sc, 0); s1 = L[1]["start"]
        world_mix(ctx, T, 3, 1, ramp(t, m0[1] - 0.1, m0[1] + 0.7))
        ear_cue(ctx, 540, 1180, 1 - ramp(t, m0[1] - 0.3, m0[1]), T)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[1])])
        picture(ctx, T, 1.0, "pail", 1.0, glowk=0.7 * beat(t, [m0[1] + 0.2], 1.4))
        if t > m0[1]: sparkles(ctx, T, T0 + m0[1], PIC_X, PIC_Y, 230, n=8, life=1.8)
        pills(ctx, t, [(TXT["summer_ans"], GOLD, m0[1], m0[2] - 0.05), (TXT["wonderful"], GREEN, m0[2], s1 - 0.05),
                       (TXT["know"], PINK, s1, dur + 1)], y=650, size=62, x=540)
        if t > s1: floating_hearts(ctx, T, T0 + s1, 540, 1200, n=5, life=2.2)
        mattw(ctx, T, t, mo, look=0.5, hop=hop_at(t, m0[2], 12, 1.2), left=0.25 + 2.0 * ramp(t, s1, s1 + 0.3))
        bunny_t(ctx, T, hop=hop_at(t, m0[2], 12, 1.2) + hop_at(t, s1, 10, 1.0), wave=2.2 + 0.3 * math.sin(T * 5) if t > s1 else None)
    elif s == 12:
        m1 = marks(sc, 1); s2 = L[2]["start"]
        world(ctx, T, 0, show_tree=False)
        title(ctx, TXT["rem_t"], t, PINK)
        appear = [kfrom(t, m1[j] - 0.1, 0.5) for j in range(4)]
        lit = [beat(t, [m1[j] + 0.2], 0.9) + 0.4 * ramp(t, s2, s2 + 0.4) for j in range(4)]
        wheel(ctx, T, WX, WY, WR, 0.04 * math.sin(T), appear, [min(1, x) for x in lit], alpha=1.0)
        for j in range(4):
            if 0 < appear[j] < 1: sparkles(ctx, T, T0 + m1[j], WX, WY, 230, n=5, life=1.2)
        items = [(TXT["seasons"][j], SCOL[j], m1[j] - 0.1, (m1[j + 1] - 0.05) if j < 3 else s2 - 0.05) for j in range(4)]
        items.append((TXT["did"], GREEN, s2, dur + 1))
        pills(ctx, t, items, y=640, size=66, x=540)
        if t > s2: floating_hearts(ctx, T, T0 + s2, 540, 1220, n=5, life=2.4)
        mattw(ctx, T, t, mo, look=0.5, left=0.25 + 2.0 * ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 12, 1.4) + beat_hop(t, m1, 10))
        bunny_t(ctx, T, hop=hop_at(t, s2, 12, 1.4) + beat_hop(t, m1, 10))
    else:
        m0 = marks(sc, 0)
        world(ctx, T, 0, bloom=1.0)
        title(ctx, TXT["bye_t"], t, PINK)
        pills(ctx, t, [(TXT["bye"], SCOL[0], 0.5, m0[1] - 0.05)], y=660, size=62, x=540)
        floating_hearts(ctx, T, T0 + 0.6, 540, 1150, n=6, life=3.0)
        if t > 3.6: floating_hearts(ctx, T, T0 + 3.6, 540, 1150, n=6, life=3.0)
        if t < m0[1] + 1.5: sparkles(ctx, T, T0 + m0[0] + 0.2, TX, TY, 200, n=7, life=1.8)
        mattw(ctx, T, t, mo, wave_on=1.0, look=0.4, hop=hop_at(t, 0.5, 10, 1.0))
        bunny_t(ctx, T, wave=2.2 + 0.3 * math.sin(T * 5), hop=hop_at(t, m0[1], 12, 1.0))
