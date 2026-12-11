"""Episode 18: Bedtime Routine with Matt — a "What comes next?" game in a cozy bedroom at night."""
from lib import *

TITLE = "Bedtime Routine with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format: a game. In a cozy bedroom at night, Matt and Bunny play "What comes
# next?" with five bedtime steps: bath, pajamas, brush teeth, story, hug.
# Each step is a big card that also fills one dot on the bedtime path.
# "Your turn" games: guess what comes after the bath (pajamas), guess what
# Bunny brings to bed (a book), and a "what's missing?" row of cards
# (brush teeth). Then the lights go off and the night light glows.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! The moon is up.|Let's play a bedtime game!"),
    (1, N, "And here comes Bunny!|It's almost bedtime."),
    (2, N, "Every night, we get ready for bed,|one step at a time."),
    (2, M, "Let's play What Comes Next!|Can you help me?"),
    (2, N, "There are five bedtime steps.|Let's find them!"),
    (3, N, "Step one is a warm bath.|Splash,|splash!"),
    (3, M, "Bubbles help me get clean!"),
    (3, N, "Bath time!|That's step one."),
    (4, N, "After the bath, we dry off with a fluffy towel."),
    (4, N, "Then we put on something soft and cozy."),
    (4, M, "Your turn!|What comes next?"),
    (5, N, "Let's see.|Pajamas!|Soft, cozy pajamas!|Great job!"),
    (5, M, "My pajamas have little stars!"),
    (5, N, "Pajamas!|That's step two."),
    (6, N, "Step three.|We brush our teeth."),
    (6, M, "Brush,|brush,|brush!|Up and down,|all around!"),
    (6, N, "Now our teeth are clean and bright!"),
    (7, N, "Bunny brings something to bed."),
    (7, N, "It has pages,|and pretty pictures inside."),
    (7, M, "Your turn!|What is it?"),
    (8, N, "Let's see.|A book!|Story time!|Great job!"),
    (8, M, "We read a story,|snuggled up in bed."),
    (8, N, "And step five,|a big goodnight hug!"),
    (8, M, "Goodnight, Bunny!"),
    (9, N, "Let's play again!|Look at the bedtime steps."),
    (9, N, "Bath,|pajamas,|hmm,|story,|hug."),
    (9, M, "Your turn!|What's missing?"),
    (10, N, "Let's see.|Brush teeth!|You found it!|Great job!"),
    (10, N, "Now, lights off.|Click!"),
    (10, M, "The night light glows.|Goodnight, stars!"),
    (11, N, "Let's remember!"),
    (11, N, "Bath,|pajamas,|brush teeth,|story,|and a hug!"),
    (11, M, "Then,|sweet dreams!"),
    (12, N, "Bunny is ready for sleep too."),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Bedtime Routine!", moon="The moon is up!", game_t="What Comes Next?", steps_t="5 Bedtime Steps",
    find="Let's find them!", help="Can you help?",
    words=["bath", "pajamas", "brush teeth", "story", "hug"],
    step_t=["Bath Time", "Pajamas", "Brush Teeth", "Story Time", "Goodnight Hug"],
    splash="Splash, splash!", towel="Dry off!", cozy="Soft and cozy...", yourturn="Your Turn!",
    whatnext="What comes next?", whatis="What is it?", pages="Pages and pictures",
    missing="What's missing?", great="Great job!", found="You found it!", stars="Little stars!",
    updown="Up and down!", bright="Clean and bright!", again="Play Again!",
    night="Goodnight, Bunny!", lights="Lights Off", glow="Goodnight, stars!",
    guess_t="Guess What?", rem_t="Let's Remember!", dreams="Sweet dreams!", bye_t="Bye-Bye, Friends!", step="Step",
)

COL = ["#3D8BD9", "#8E6BD1", "#2BB3A3", "#F28A2E", "#E85D8A"]      # card bands per step
TCOL = ["#2F78C4", "#7A55C2", "#1F9688", "#E0742A", "#D9467A"]     # text / outlines
PURP, ORNG, GREEN, PINK, YT, NAVY = "#7A55C2", "#E0742A", "#3FA34D", "#D9467A", "#D9517C", "#4B4F9C"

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
    tw = min(ctx.text_extents(w).x_advance, 640)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 640, col)

def pill(ctx, x, y, w, col, k, size=58):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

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

# ---------------- layout ----------------
MX, MS = 160, 0.7
BX, BS = 905, 0.52
CX, CY = 540, 900                 # big card centre
PILL_Y = 1165
PATH_Y = 1262
PATH_X = [540 + (i - 2) * 100 for i in range(5)]

def mattw(ctx, T, t, mo, x=None, s=None, ground=GROUND, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, ground, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

# ---------------- the cozy bedroom at night ----------------
SKY_STARS = [(110, 680), (180, 760), (290, 700), (250, 830), (140, 860), (300, 610)]
WALL_DOTS = [(int(x), int(y)) for x, y in zip(np.random.default_rng(31).uniform(20, 1060, 34), np.random.default_rng(32).uniform(640, 1360, 34))]
HANG = [(880, 300, 0.0), (965, 420, 1.3), (1040, 260, 2.1)]   # paper stars hanging from the ceiling

def moon_shape(c, x, y, r, sky):
    """Crescent moon (no face): a yellow circle with a bite of sky."""
    c.push_group()
    c.new_path(); c.arc(x, y, r, 0, 2 * pi); c.set_source_rgba(*hexc("#FFE58A")); c.fill()
    c.new_path(); c.arc(x + r * 0.45, y - r * 0.25, r * 0.85, 0, 2 * pi); c.set_source_rgba(*hexc(sky)); c.fill()
    c.pop_group_to_source(); c.paint()

def twinkle(ctx, T, pts, size=1.0, col="#FFF6C8", a=1.0):
    for i, (x, y) in enumerate(pts):
        k = 0.55 + 0.45 * math.sin(T * 2.2 + i * 1.7)
        star(ctx, x, y, 12 * size * (0.8 + 0.3 * k), 0.2 * i)
        ctx.set_source_rgba(*hexc(col, a * k)); ctx.fill()

def bedroom(ctx, T, dark=0.0, bed=True):
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc("#9AA2E0")[:3]); g.add_color_stop_rgb(1, *hexc("#D9CCF0")[:3])
    ctx.set_source(g); ctx.rectangle(0, 0, W, 1400); ctx.fill()
    # wallpaper: tiny soft dots and little moons
    for i, (x, y) in enumerate(WALL_DOTS):
        if 50 < x < 360 and 590 < y < 950: continue
        ctx.new_path(); ctx.arc(x, y, 6 if i % 3 else 9, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    # window with the night sky
    wx, wy, ww, wh = 70, 600, 280, 330
    rrect(ctx, wx, wy, ww, wh, 34)
    sg = cairo.LinearGradient(0, wy, 0, wy + wh)
    sg.add_color_stop_rgb(0, *hexc("#2E3A78")[:3]); sg.add_color_stop_rgb(1, *hexc("#5B66B4")[:3])
    ctx.set_source(sg); ctx.fill()
    ctx.save(); rrect(ctx, wx, wy, ww, wh, 34); ctx.clip()
    ctx.new_path(); ctx.arc(255, 690, 80, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", 0.15)); ctx.fill()
    moon_shape(ctx, 255, 690, 46, "#2E3A78")
    twinkle(ctx, T, SKY_STARS, 0.8)
    ctx.restore()
    rrect(ctx, wx, wy, ww, wh, 34); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(14); ctx.stroke()
    ctx.new_path(); ctx.move_to(wx + ww / 2, wy); ctx.line_to(wx + ww / 2, wy + wh); ctx.set_line_width(8); ctx.stroke()
    ctx.new_path(); ctx.move_to(wx, wy + wh / 2); ctx.line_to(wx + ww, wy + wh / 2); ctx.stroke()
    # soft curtains
    for x0, s_ in ((wx - 30, 1), (wx + ww + 30, -1)):
        ctx.new_path(); ctx.move_to(x0, wy - 40); ctx.line_to(x0 + s_ * 70, wy - 40)
        ctx.curve_to(x0 + s_ * 40, wy + 140, x0 + s_ * 80, wy + 260, x0 + s_ * 50, wy + wh + 40)
        ctx.line_to(x0, wy + wh + 40); ctx.close_path(); fs(ctx, "#F6B8C6", "#C9798C", 4)
    rrect(ctx, wx - 50, wy - 54, ww + 100, 18, 9); fs(ctx, "#C98B55")
    # paper stars hanging from the ceiling (right corner)
    for x, y, ph in HANG:
        sw = 0.08 * math.sin(T * 1.1 + ph)
        ex, ey = x + math.sin(sw) * (y - 150), y
        ctx.new_path(); ctx.move_to(x, 150); ctx.line_to(ex, ey - 26); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(3); ctx.stroke()
        star(ctx, ex, ey, 30, sw); fs(ctx, "#FFE58A", "#C99A10", 3)
    # floor and rug
    ctx.rectangle(0, 1400, W, H - 1400); ctx.set_source_rgba(*hexc("#D9A877")); ctx.fill()
    for y in (1480, 1580, 1700, 1830):
        ctx.rectangle(0, y, W, 5); ctx.set_source_rgba(*hexc("#C48F60")); ctx.fill()
    ctx.rectangle(0, 1392, W, 14); ctx.set_source_rgba(*hexc("#FFFFFF", 0.7)); ctx.fill()
    ellipse(ctx, 540, 1560, 470, 85); ctx.set_source_rgba(*hexc("#B9E3D8")); ctx.fill()
    ellipse(ctx, 540, 1560, 400, 64); ctx.set_source_rgba(*hexc("#D8F1EA")); ctx.fill()
    # Bunny's bed (right, behind Bunny)
    if bed:
        rrect(ctx, 790, 1150, 300, 270, 60); fs(ctx, "#C98B55")              # headboard
        rrect(ctx, 815, 1175, 250, 60, 30); ctx.set_source_rgba(*hexc("#E0A872")); ctx.fill()
        rrect(ctx, 760, 1300, 340, 150, 34); fs(ctx, "#9FD8FF", "#5C7FA0")   # blanket
        for i in range(4):
            star(ctx, 800 + i * 80, 1370 + (i % 2) * 22, 15, 0.2); ctx.set_source_rgba(*hexc("#FFF3B0")); ctx.fill()
        rrect(ctx, 810, 1250, 150, 64, 30); fs(ctx, "#FFFFFF", "#9C8E86", 4)  # pillow
    # little moon night light, low on the wall by Matt
    nl = 0.35 + 0.65 * dark
    ctx.new_path(); ctx.arc(330, 1330, 50 + 60 * dark, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", 0.18 + 0.2 * dark)); ctx.fill()
    rrect(ctx, 306, 1300, 48, 60, 14); fs(ctx, "#FFFFFF", "#9C8E86", 3)
    ctx.push_group(); moon_shape(ctx, 330, 1328, 18, "#FFFFFF"); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.6 + 0.4 * nl)
    if dark > 0:
        ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*hexc("#1E2460", 0.42 * dark)); ctx.fill()
        # the night light and window still glow softly
        for x, y, r in ((330, 1330, 190), (210, 765, 210)):
            rg = cairo.RadialGradient(x, y, 10, x, y, r)
            rg.add_color_stop_rgba(0, *hexc("#FFE9A0")[:3], 0.45 * dark); rg.add_color_stop_rgba(1, *hexc("#FFE9A0")[:3], 0)
            ctx.set_source(rg); ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); ctx.fill()
        twinkle(ctx, T, [(120, 300), (260, 200), (420, 330), (640, 240), (760, 360), (520, 1050), (180, 1050)], 1.0, "#FFF6C8", 0.8 * dark)

# ---------------- the bedtime things (centre at 0,0, about 240 wide) ----------------
def bath(c, T=0.0):
    for x in (-80, 80):
        c.new_path(); c.arc(x, 88, 14, 0, 2 * pi); fs(c, "#C9D3DC", "#6E8496", 3)
    # bubbles on top
    for i, (x, y, r) in enumerate(((-90, -10, 28), (-55, -30, 34), (-15, -18, 30), (25, -34, 32), (65, -16, 28), (95, -6, 22), (-30, -50, 22))):
        rr = r * (1 + 0.04 * math.sin(T * 3 + i))
        c.new_path(); c.arc(x, y, rr, 0, 2 * pi); fs(c, "#FFFFFF", "#9FC4E0", 3)
        c.new_path(); c.arc(x - rr * 0.35, y - rr * 0.35, rr * 0.22, 0, 2 * pi); c.set_source_rgba(*hexc("#BFE6FF", 0.9)); c.fill()
    # a little yellow toy duck floating
    ellipse(c, 45, -58, 30, 20); fs(c, "#FFD23F", "#C99A10", 3)
    c.new_path(); c.arc(60, -84, 16, 0, 2 * pi); fs(c, "#FFD23F", "#C99A10", 3)
    c.new_path(); c.move_to(74, -86); c.line_to(90, -80); c.line_to(74, -76); c.close_path(); c.set_source_rgba(*hexc("#F28A2E")); c.fill()
    c.new_path(); c.arc(63, -88, 3.5, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
    # tub
    rrect(c, -125, -10, 250, 100, 44); fs(c, "#FFFFFF", "#6E8496", 5)
    rrect(c, -135, -18, 270, 24, 12); fs(c, "#E8F2F8", "#6E8496", 4)
    rrect(c, -100, 20, 200, 12, 6); c.set_source_rgba(*hexc("#9FD8FF", 0.6)); c.fill()

def pajamas(c, T=0.0):
    PJ, PJL = "#B7A6F2", "#6A55B5"
    # pants
    c.new_path(); c.move_to(-60, 10); c.line_to(60, 10); c.line_to(70, 120); c.line_to(12, 120); c.line_to(0, 50)
    c.line_to(-12, 120); c.line_to(-70, 120); c.close_path(); fs(c, PJ, PJL, 4)
    # shirt
    c.new_path(); c.move_to(-40, -110); c.curve_to(-15, -95, 15, -95, 40, -110)
    c.line_to(110, -70); c.line_to(85, -25); c.line_to(62, -40); c.line_to(62, 30); c.line_to(-62, 30)
    c.line_to(-62, -40); c.line_to(-85, -25); c.line_to(-110, -70); c.close_path(); fs(c, PJ, PJL, 4)
    c.new_path(); c.move_to(-40, -110); c.curve_to(-15, -80, 15, -80, 40, -110); c.set_source_rgba(*hexc(PJL, 0.6)); c.set_line_width(4); c.stroke()
    for y in (-60, -25, 10):
        c.new_path(); c.arc(0, y, 6, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    for x, y, r in ((-35, -50, 13), (38, -10, 12), (-30, 5, 10), (35, -62, 9), (-38, 80, 11), (40, 95, 10), (82, -68, 8)):
        star(c, x, y, r, 0.2); c.set_source_rgba(*hexc("#FFE58A")); c.fill()

def toothbrush_icon(c, T=0.0, scrub=0.0):
    c.save(); c.translate(10 * scrub, 0); c.rotate(-0.55)
    rrect(c, -140, -14, 200, 28, 14); fs(c, "#2BB3A3", "#1F7F74", 4)        # handle
    rrect(c, 50, -18, 90, 36, 14); fs(c, "#E8F7F4", "#1F7F74", 4)           # head
    for i in range(6):
        rrect(c, 58 + i * 13, -48, 9, 34, 4); fs(c, "#FFFFFF", "#9FC4E0", 2)  # bristles
    c.new_path(); c.move_to(56, -56)
    for i in range(7):
        c.curve_to(62 + i * 12, -70, 66 + i * 12, -44, 72 + i * 12, -58)
    c.set_source_rgba(*hexc("#7FC6F0")); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.move_to(56, -56)
    for i in range(7):
        c.curve_to(62 + i * 12, -70, 66 + i * 12, -44, 72 + i * 12, -58)
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(5); c.stroke()
    c.restore()
    for i, (x, y) in enumerate(((-70, 70), (90, 60), (-100, -40))):
        k = 0.5 + 0.5 * math.sin(T * 4 + i * 2)
        star(c, x, y, 12 + 6 * k, 0); c.set_source_rgba(*hexc("#9FD8FF", 0.5 + 0.5 * k)); c.fill()

def book(c, T=0.0):
    rrect(c, -130, -86, 260, 176, 16); fs(c, "#F28A2E", "#A8521E", 4)          # cover behind
    for s_ in (-1, 1):
        c.new_path(); c.move_to(0, -70); c.curve_to(s_ * 40, -90, s_ * 90, -90, s_ * 120, -78)
        c.line_to(s_ * 120, 74); c.curve_to(s_ * 90, 62, s_ * 40, 62, 0, 82); c.close_path(); fs(c, "#FFFBF2", "#B39A80", 4)
    c.set_source_rgba(*hexc("#C9B8A6")); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for y in (-40, -16, 8, 32):
        c.new_path(); c.move_to(-100, y); c.line_to(-22, y + 4); c.stroke()
    # a little picture: a hill, a tree and a star
    c.new_path(); c.move_to(22, 40); c.curve_to(50, 10, 80, 10, 104, 34); c.line_to(104, 50); c.line_to(22, 50); c.close_path()
    c.set_source_rgba(*hexc("#8FD08A")); c.fill()
    c.new_path(); c.arc(70, -14, 18, 0, 2 * pi); c.set_source_rgba(*hexc("#5FBF6A")); c.fill()
    c.new_path(); c.rectangle(66, 2, 8, 20); c.set_source_rgba(*hexc("#A27A55")); c.fill()
    star(c, 40, -46, 12, 0.2); c.set_source_rgba(*hexc("#FFD23F")); c.fill()
    c.new_path(); c.move_to(0, -70); c.line_to(0, 82); c.set_source_rgba(*hexc("#B39A80")); c.set_line_width(4); c.stroke()

def hug(c, T=0.0):
    p = 1 + 0.05 * math.sin(T * 4)
    c.save(); c.scale(p, p)
    heart(c, -10, 0, 95); fs(c, "#FF8FA8", "#D9467A", 5)
    c.new_path(); c.arc(-48, -40, 16, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    c.restore()
    heart(c, 92, -78, 30); c.set_source_rgba(*hexc("#FFB3C6")); c.fill()
    heart(c, -100, 70, 22); c.set_source_rgba(*hexc("#FFB3C6")); c.fill()

def towel(c, T=0.0):
    rrect(c, -90, -70, 180, 140, 22); fs(c, "#9FD8FF", "#5C7FA0", 4)
    for y in (-30, 40):
        c.new_path(); c.rectangle(-90, y, 180, 12); c.set_source_rgba(1, 1, 1, 0.8); c.fill()

def moon_icon(c, T=0.0):
    c.new_path(); c.arc(0, 0, 110, 0, 2 * pi); c.set_source_rgba(*hexc("#4B5BA6")); c.fill()
    moon_shape(c, -10, 5, 70, "#4B5BA6")
    for i, (x, y) in enumerate(((50, -55), (65, 30), (20, 70))):
        star(c, x, y, 13, 0.3); c.set_source_rgba(*hexc("#FFF6C8", 0.7 + 0.3 * math.sin(T * 3 + i))); c.fill()

ICONS = [bath, pajamas, toothbrush_icon, book, hug]
ISC = [0.95, 1.0, 0.95, 1.0, 0.95]

# ---------------- cards ----------------
CW, CH = 360, 410
def card(c, i, T, q=False, icon_k=1.0, w=CW, h=CH, word=True, hint=None):
    """A bedtime step card centred at 0,0. q=True shows a big question mark instead."""
    col = "#D9517C" if q else COL[i]
    rrect(c, -w / 2, -h / 2, w, h, 36); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(9); c.stroke()
    c.save(); rrect(c, -w / 2, -h / 2, w, h, 36); c.clip()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h * 0.17); c.set_source_rgba(*hexc(col)); c.fill(); c.restore()
    s = w / CW
    lab = "?" if q else f"{TXT['step']} {i + 1}"
    fit_text(c, lab, 0, -h / 2 + h * 0.125, 46 * s, w - 30, "#FFFFFF")
    if q:
        if hint is not None:
            draw_at(c, 0, -5 * s, hint, 0.6 * s, 0.35)
        k = 1 + 0.06 * math.sin(T * 2 * pi * 0.8)
        c.save(); c.translate(0, 0); c.scale(k, k); text(c, "?", 0, 70 * s, 220 * s, "#D9517C"); c.restore()
    else:
        if icon_k > 0:
            c.save(); c.translate(0, -10 * s); sc_ = ISC[i] * s * (0.6 + 0.4 * ease_out(icon_k)); c.scale(sc_, sc_)
            c.push_group(); ICONS[i](c, T); c.pop_group_to_source(); c.paint_with_alpha(min(1, icon_k * 1.6)); c.restore()
        if word:
            fit_text(c, TXT["words"][i], 0, h / 2 - 34 * s, 50 * s, w - 40, TCOL[i])

def big_card(ctx, i, t, T, t_in, t_out=1e9, q=False, hint=None, y=CY, wob=0.0):
    k = kfrom(t, t_in, 0.5)
    a = 1 - ramp(t, t_out - 0.35, t_out)
    if k <= 0 or a <= 0: return
    glow(ctx, CX, y, 250, 0.35 * min(k, a), T, "#FFFFFF")
    pop(ctx, CX, y + 6 * math.sin(T * 1.5), k, 1.0 + 0.04 * wob, lambda c: card(c, i, T, q=q, hint=hint), a)

def flip_card(ctx, i, t, T, tf, hint=None, t_out=1e9):
    """A question card turns over to show step i at time tf."""
    a = 1 - ramp(t, t_out - 0.35, t_out)
    if a <= 0: return
    p = seq(t, tf, 0.5)
    sx = abs(math.cos(p * pi))
    q = p < 0.5
    glow(ctx, CX, CY, 250, 0.35 * a, T, "#FFE066" if not q else "#FFFFFF")
    ctx.save(); ctx.translate(CX, CY + 6 * math.sin(T * 1.5)); ctx.scale(max(sx, 0.02), 1)
    ctx.push_group(); card(ctx, i, T, q=q, hint=hint); ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def path(ctx, ks, T, hi=-1, alpha=1.0):
    if alpha <= 0: return
    ctx.push_group()
    ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(8); ctx.set_dash([4, 14]); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(PATH_X[0], PATH_Y); ctx.line_to(PATH_X[-1], PATH_Y); ctx.stroke(); ctx.set_dash([])
    for i in range(5):
        x = PATH_X[i]; k = ks[i]
        ctx.new_path(); ctx.arc(x, PATH_Y, 42, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.92); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc("#9C8E86", 0.8)); ctx.set_line_width(4); ctx.set_dash([10, 8]); ctx.stroke(); ctx.set_dash([])
        if k > 0:
            r = 40 * (1 + (0.1 * math.sin(T * 6) if i == hi else 0))
            ctx.new_path(); ctx.arc(x, PATH_Y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(COL[i], 0.25 * min(1, k * 1.5))); ctx.fill_preserve()
            ctx.set_source_rgba(*hexc(TCOL[i], min(1, k * 1.5))); ctx.set_line_width(5); ctx.stroke()
            draw_at(ctx, x, PATH_Y, lambda c, i=i: ICONS[i](c, T), 0.27 * (0.6 + 0.4 * ease_out(k)), min(1, k * 1.6))
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

def done_upto(n):
    return [1.0 if i < n else 0.0 for i in range(5)]

# ---------------- scenes ----------------
def step_scene(ctx, sc, t, T, mo, i, done_li, done_piece=0, extra=None):
    L = sc["lines"]
    bedroom(ctx, T)
    td = marks(sc, done_li)[done_piece]
    ks = done_upto(i); ks[i] = kfrom(t, td, 0.45)
    title(ctx, TXT["step_t"][i], t, TCOL[i])
    wob = extra(t) if extra else 0.0
    big_card(ctx, i, t, T, L[0]["start"] + 0.3, wob=wob)
    path(ctx, ks, T, hi=i if t > td else -1)
    burst(ctx, PATH_X[i], PATH_Y, bk(t, td, 0.6), COL[i], 70)
    if t > td: sparkles(ctx, T, T - t + td, PATH_X[i], PATH_Y, 70, n=6, life=1.8)
    point = ramp(t, L[0]["start"] + 0.2, L[0]["start"] + 0.6) * (1 - ramp(t, lend(sc, 0) + 0.3, lend(sc, 0) + 0.7))
    mattw(ctx, T, t, mo, right=0.25 + 1.4 * point, hop=hop_at(t, td, 12, 1.1), look=0.4)
    bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, td, 16, 1.2), wave=(1.5 + 0.3 * math.sin(T * 5)) if td < t < td + 1.6 else None)

ROW_X = [540 + (i - 2) * 172 for i in range(5)]
ROW_Y = 900

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    if s == 1:
        # hook: a big glowing moon pops up with twinkling stars, then floats into the window
        bedroom(ctx, T)
        title(ctx, TXT["title"], t, NAVY)
        mv = ease(seq(t, L[2]["start"], 1.2))
        mx, my, mr = lerp(540, 255, mv), lerp(890, 690, mv), lerp(150, 46, mv)
        k = kfrom(t, 0.05, 0.6) * (1 - ramp(t, L[2]["start"] + 1.0, L[2]["start"] + 1.25))
        if k > 0:
            def mdraw(c):
                c.new_path(); c.arc(0, 0, mr * 1.9, 0, 2 * pi); c.set_source_rgba(*hexc("#3A4590", 0.92)); c.fill()
                glow(c, 0, 0, mr * 1.6, 0.7, T, "#FFE58A")
                moon_shape(c, -mr * 0.1, 0, mr, "#3A4590")
            pop(ctx, mx, my, k, 1.0, mdraw)
            for j, (a, d) in enumerate(((0.3, 1.9), (1.4, 2.1), (2.6, 1.8), (3.7, 2.2), (4.8, 1.9), (5.7, 2.0))):
                kk = kfrom(t, 0.25 + j * 0.12, 0.4) * (1 - mv)
                if kk <= 0: continue
                x = mx + math.cos(a) * mr * d * 1.25; y = my + math.sin(a) * mr * d * 1.25
                star(ctx, x, y, (22 + 6 * math.sin(T * 4 + j)) * kk, T * 0.5 + j); fs(ctx, "#FFE58A", "#C99A10", 3)
        pill(ctx, 540, PILL_Y, TXT["moon"], NAVY, kfrom(t, L[1]["start"] + 0.2, 0.4) * (1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"] + 0.2)), 60)
        bk_ = L[2]["start"]
        bxx = lerp(1250, BX, ease_out((t - bk_) / 1.0)) if t > bk_ else 1300
        mattw(ctx, T, t, mo, wave_on=1.0 - 0.6 * ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.7), look=0.3)
        bunny(ctx, bxx, GROUND, BS, T, hop=hop_at(t, bk_, 22, 1.4))
    elif s == 2:
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        bedroom(ctx, T)
        title2(ctx, t, TXT["game_t"], PINK, TXT["steps_t"], NAVY, m2[0])
        # a stack of question cards fans out, one for each step
        fan = ease(seq(t, m1[0], 0.9))
        for j in range(5):
            k = kfrom(t, L[0]["start"] + 0.3 + j * 0.12, 0.45)
            a = (j - 2) * 0.16 * fan; dx = (j - 2) * 70 * fan
            ctx.save(); ctx.translate(CX + dx, CY + 30 + abs(j - 2) * 14 * fan); ctx.rotate(a)
            pop(ctx, 0, 0, k, 0.72, lambda c, j=j: card(c, j, T, q=True))
            ctx.restore()
        pill(ctx, 540, PILL_Y, TXT["help"], PINK, kfrom(t, m1[1], 0.4) * (1 - ramp(t, m2[0] - 0.3, m2[0])), 58)
        if t > m2[0]:
            pk = [kfrom(t, m2[0] + 0.3 + i * 0.2, 0.35) for i in range(5)]
            ctx.push_group(); path(ctx, [0.0] * 5, T); ctx.pop_group_to_source(); ctx.paint_with_alpha(kfrom(t, m2[0], 0.4))
            for i in range(5):
                if pk[i] > 0 and t < m2[1] + 0.5:
                    ctx.new_path(); ctx.arc(PATH_X[i], PATH_Y, 36 * pk[i], 0, 2 * pi)
                    ctx.set_source_rgba(*hexc(COL[i], 0.45 * pk[i] * (1 - ramp(t, m2[1], m2[1] + 0.5)))); ctx.fill()
            pill(ctx, 540, PILL_Y, TXT["find"], GREEN, kfrom(t, m2[1], 0.4), 58)
        mattw(ctx, T, t, mo, right=0.25 + 1.6 * ramp(t, m1[0] - 0.2, m1[0] + 0.3) * (1 - ramp(t, m2[0], m2[0] + 0.4)),
              left=0.25 + 1.2 * ramp(t, m1[1] - 0.2, m1[1] + 0.2) * (1 - ramp(t, m2[0], m2[0] + 0.4)), hop=hop_at(t, m1[0], 12, 1.0), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m1[1], 14, 1.2) + hop_at(t, m2[1], 12, 1.0),
              wave=(1.4 + 0.3 * math.sin(T * 5)) if m1[1] < t < m1[1] + 1.6 else None)
    elif s == 3:
        m0 = marks(sc, 0)
        step_scene(ctx, sc, t, T, mo, 0, 2, 1, extra=lambda tt: beat(tt, m0[1:3], 0.5))
        pill(ctx, 540, PILL_Y, TXT["splash"], COL[0], kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.2)), 58)
        for j, m in enumerate(m0[1:3]):           # splashes of bubbles
            if m < t < m + 2.2:
                for b in range(6):
                    p = (t - m - b * 0.08) / 2.0
                    if p <= 0 or p >= 1: continue
                    x = CX + (b - 2.5) * 55 + 20 * math.sin(p * 6 + b) + (j * 30 - 15)
                    y = CY - 60 - p * 330
                    ctx.new_path(); ctx.arc(x, y, 16 + (b % 3) * 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFFFFF", 0.85 * (1 - p))); ctx.fill_preserve()
                    ctx.set_source_rgba(*hexc("#9FC4E0", 0.9 * (1 - p))); ctx.set_line_width(3); ctx.stroke()
        pill(ctx, 540, PILL_Y, TXT["words"][0], TCOL[0], kfrom(t, marks(sc, 2)[0], 0.4), 62)
    elif s == 4:
        m2 = marks(sc, 2)
        bedroom(ctx, T)
        path(ctx, done_upto(1), T)
        title2(ctx, t, TXT["towel"], COL[0], TXT["yourturn"], YT, m2[0])
        # a fluffy towel, then the question card
        tk = kfrom(t, L[0]["start"] + 0.3, 0.5) * (1 - ramp(t, L[1]["start"] - 0.3, L[1]["start"] + 0.1))
        if tk > 0:
            glow(ctx, CX, CY, 230, 0.4 * tk, T, "#FFFFFF")
            draw_at(ctx, CX, CY + 8 * math.sin(T * 2), towel, 1.6 * (0.6 + 0.4 * ease_out(tk)), min(1, tk * 1.6), rot=0.08 * math.sin(T * 1.5))
        big_card(ctx, 1, t, T, L[1]["start"] - 0.1, q=True, hint=pajamas)
        pill(ctx, 540, PILL_Y, TXT["cozy"], COL[1], kfrom(t, L[1]["start"] + 0.5, 0.4) * (1 - ramp(t, m2[1] - 0.3, m2[1])), 58)
        pill(ctx, 540, PILL_Y, TXT["whatnext"], YT, kfrom(t, m2[1], 0.4), 58)
        ear_cue(ctx, 790, 760, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        point = ramp(t, m2[1] - 0.2, m2[1] + 0.2)
        mattw(ctx, T, t, mo, right=0.25 + 1.4 * point, look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[0]["start"], 10, 1.0))
    elif s == 5:
        m0 = marks(sc, 0); m2 = marks(sc, 2)
        bedroom(ctx, T)
        tf = m0[1] - 0.25
        ks = done_upto(1); ks[1] = kfrom(t, m2[1], 0.45)
        title2(ctx, t, TXT["yourturn"], YT, TXT["step_t"][1], TCOL[1], tf + 0.3)
        flip_card(ctx, 1, t, T, tf, hint=pajamas)
        path(ctx, ks, T, hi=1 if t > m2[1] else -1)
        burst(ctx, CX, CY, bk(t, tf + 0.25, 0.7), "#FFD45A", 230)
        burst(ctx, PATH_X[1], PATH_Y, bk(t, m2[1], 0.6), COL[1], 70)
        pill(ctx, 540, PILL_Y, TXT["words"][1], TCOL[1], kfrom(t, m0[1], 0.4) * (1 - ramp(t, m0[3] - 0.3, m0[3])), 62)
        pill(ctx, 540, PILL_Y, TXT["great"], GREEN, kfrom(t, m0[3], 0.4) * (1 - ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.1)), 60)
        pill(ctx, 540, PILL_Y, TXT["stars"], COL[1], kfrom(t, L[1]["start"] + 0.6, 0.4) * (1 - ramp(t, m2[0] - 0.3, m2[0])), 58)
        pill(ctx, 540, PILL_Y, TXT["words"][1], TCOL[1], kfrom(t, m2[0], 0.4), 62)
        if L[1]["start"] < t < lend(sc, 1) + 0.5: sparkles(ctx, T, T0 + L[1]["start"] + 0.5, CX, CY, 200, n=8, life=2.2)
        if m0[3] < t < m0[3] + 3: floating_hearts(ctx, T, T0 + m0[3], 540, 1120, n=5)
        cheer = ramp(t, m0[3], m0[3] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer, hop=hop_at(t, m0[3], 14, 1.3), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[3], 16, 1.3) + hop_at(t, m2[1], 12, 1.0), wave=2.2 if cheer > 0.5 else None)
    elif s == 6:
        m1 = marks(sc, 1)
        scrub = beat(t, m1[0:3], 0.5) + 0.6 * math.sin((t - m1[3]) * 9) * (m1[3] - 0.1 < t < lend(sc, 1))
        def wob(tt): return beat(tt, m1[0:3], 0.5)
        L_ = L
        bedroom(ctx, T)
        td = marks(sc, 2)[0]
        ks = done_upto(2); ks[2] = kfrom(t, td, 0.45)
        title(ctx, TXT["step_t"][2], t, TCOL[2])
        k = kfrom(t, L_[0]["start"] + 0.3, 0.5)
        if k > 0:
            glow(ctx, CX, CY, 250, 0.35 * k, T, "#FFFFFF")
            def d(c):
                rrect(c, -CW / 2, -CH / 2, CW, CH, 36); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
                c.set_source_rgba(*hexc(COL[2])); c.set_line_width(9); c.stroke()
                c.save(); rrect(c, -CW / 2, -CH / 2, CW, CH, 36); c.clip()
                c.new_path(); c.rectangle(-CW / 2, -CH / 2, CW, CH * 0.17); c.set_source_rgba(*hexc(COL[2])); c.fill(); c.restore()
                fit_text(c, f"{TXT['step']} 3", 0, -CH / 2 + CH * 0.125, 46, CW - 30, "#FFFFFF")
                c.save(); c.translate(0, -10); c.scale(ISC[2], ISC[2]); toothbrush_icon(c, T, scrub); c.restore()
                fit_text(c, TXT["words"][2], 0, CH / 2 - 34, 50, CW - 40, TCOL[2])
            pop(ctx, CX, CY + 6 * math.sin(T * 1.5), k, 1.0, d)
        path(ctx, ks, T, hi=2 if t > td else -1)
        burst(ctx, PATH_X[2], PATH_Y, bk(t, td, 0.6), COL[2], 70)
        for m in m1[0:3]:
            burst(ctx, CX + 60, CY - 60, bk(t, m, 0.5), "#9FD8FF", 90)
        pill(ctx, 540, PILL_Y, TXT["updown"], COL[2], kfrom(t, m1[3], 0.4) * (1 - ramp(t, td - 0.3, td)), 58)
        pill(ctx, 540, PILL_Y, TXT["bright"], TCOL[2], kfrom(t, td, 0.4), 58)
        if t > td: sparkles(ctx, T, T0 + td, CX, CY - 30, 180, n=8, life=2.2)
        brush_arm = 1.5 + 0.35 * math.sin(T * 12) * (m1[0] - 0.1 < t < lend(sc, 1))
        on = ramp(t, m1[0] - 0.3, m1[0]) * (1 - ramp(t, lend(sc, 1), lend(sc, 1) + 0.4))
        mattw(ctx, T, t, mo, right=0.25 + (brush_arm - 0.25) * on, hop=hop_at(t, td, 12, 1.1), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, td, 16, 1.2) + 4 * beat(t, m1, 0.45),
              wave=(1.6 + 0.4 * math.sin(T * 12)) if m1[0] - 0.1 < t < lend(sc, 1) else None)
    elif s == 7:
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        bedroom(ctx, T)
        path(ctx, done_upto(3), T)
        title2(ctx, t, TXT["guess_t"], ORNG, TXT["yourturn"], YT, m2[0])
        big_card(ctx, 3, t, T, L[0]["start"] + 0.2, q=True, hint=book)
        pill(ctx, 540, PILL_Y, TXT["pages"], ORNG, kfrom(t, m1[0], 0.4) * (1 - ramp(t, m2[1] - 0.3, m2[1])), 54)
        for j, m in enumerate(m1):
            if m < t < m + 2.5:
                floating = ease(seq(t, m, 1.2))
                for q_ in range(3):
                    x = 700 + q_ * 60 + j * 30; y = 1050 - floating * 160 - q_ * 30
                    rrect(ctx, x - 22, y - 28, 44, 56, 6); ctx.set_source_rgba(*hexc("#FFFBF2", 0.9 * (1 - ramp(t, m + 1.8, m + 2.5)))); ctx.fill_preserve()
                    ctx.set_source_rgba(*hexc("#B39A80", 0.8 * (1 - ramp(t, m + 1.8, m + 2.5)))); ctx.set_line_width(3); ctx.stroke()
        pill(ctx, 540, PILL_Y, TXT["whatis"], YT, kfrom(t, m2[1], 0.4), 60)
        ear_cue(ctx, 790, 760, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        point = ramp(t, m2[1] - 0.2, m2[1] + 0.2)
        mattw(ctx, T, t, mo, right=0.25 + 1.4 * point, look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[0]["start"], 14, 1.4), wave=(1.3 + 0.2 * math.sin(T * 4)) if L[0]["start"] < t < m1[0] else None)
    elif s == 8:
        m0 = marks(sc, 0); m2 = marks(sc, 2)
        bedroom(ctx, T)
        tf = m0[1] - 0.25
        th = m2[1]                                 # the hug card arrives
        tg = L[3]["start"]                         # the hug itself
        ks = done_upto(3); ks[3] = kfrom(t, m0[2], 0.45); ks[4] = kfrom(t, th + 0.4, 0.45)
        title2(ctx, t, TXT["step_t"][3], TCOL[3], TXT["step_t"][4], TCOL[4], th)
        flip_card(ctx, 3, t, T, tf, hint=book, t_out=th + 0.05)
        big_card(ctx, 4, t, T, th, t_out=tg + 0.2)
        burst(ctx, CX, CY, bk(t, tf + 0.25, 0.7), "#FFD45A", 230)
        hug_k = ramp(t, tg - 0.2, tg + 0.8)
        path(ctx, ks, T, hi=4 if t > th + 0.4 else (3 if t > m0[2] else -1), alpha=1 - hug_k)
        burst(ctx, PATH_X[3], PATH_Y, bk(t, m0[2], 0.6), COL[3], 70)
        burst(ctx, PATH_X[4], PATH_Y, bk(t, th + 0.4, 0.6), COL[4], 70)
        pill(ctx, 540, PILL_Y, TXT["words"][3], TCOL[3], kfrom(t, m0[1], 0.4) * (1 - ramp(t, m0[3] - 0.3, m0[3])), 62)
        pill(ctx, 540, PILL_Y, TXT["great"], GREEN, kfrom(t, m0[3], 0.4) * (1 - ramp(t, th - 0.3, th)), 60)
        pill(ctx, 540, PILL_Y, TXT["words"][4], TCOL[4], kfrom(t, th, 0.4) * (1 - ramp(t, tg - 0.3, tg)), 62)
        if m0[3] < t < m0[3] + 3: floating_hearts(ctx, T, T0 + m0[3], 540, 1120, n=5)
        # Matt and Bunny come together for a goodnight hug
        mxp = lerp(MX, 420, hug_k); bxp = lerp(BX, 640, hug_k)
        if t > tg:
            floating_hearts(ctx, T, T0 + tg + 0.4, 530, 1050, n=7, life=3.2)
            pill(ctx, 540, 780, TXT["night"], PINK, kfrom(t, tg + 0.3, 0.4), 60)
        cheer = ramp(t, m0[3], m0[3] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        arms = 0.25 + 2.0 * cheer + 0.9 * hug_k
        mattw(ctx, T, t, mo, x=mxp, left=0.25 + 2.0 * cheer, right=arms, hop=hop_at(t, m0[3], 14, 1.3), look=0.6 * hug_k + 0.4 * (1 - hug_k))
        bunny(ctx, bxp, GROUND, BS, T, flip=hug_k > 0.5, hop=hop_at(t, m0[3], 16, 1.3) + hop_at(t, tg, 10, 0.9),
              wave=(1.9 if hug_k > 0.5 else (2.2 if cheer > 0.5 else None)))
    elif s == 9:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        bedroom(ctx, T)
        title2(ctx, t, TXT["again"], NAVY, TXT["missing"], YT, m2[0])
        tq = L[0]["start"] + 0.3
        for i in range(5):
            k = kfrom(t, tq + i * 0.15, 0.45)
            q = (t > m1[0] - 0.4) and i == 2
            lit = beat(t, [m1[i]], 0.6)
            y = ROW_Y - 30 * lit
            if lit > 0.05: glow(ctx, ROW_X[i], y, 120, lit, T)
            pop(ctx, ROW_X[i], y, k, 1.0 + 0.06 * lit, lambda c, i=i, q=q: card(c, i, T, q=q, w=158, h=200, word=False))
        pill(ctx, 540, PILL_Y, TXT["missing"], YT, kfrom(t, m2[1], 0.4), 60)
        ear_cue(ctx, ROW_X[2], 712, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        point = ramp(t, m2[1] - 0.2, m2[1] + 0.2)
        mattw(ctx, T, t, mo, right=0.25 + 1.4 * point + 0.2 * beat(t, m1, 0.5), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[0], 12, 1.0) + 4 * beat(t, m1, 0.45))
    elif s == 10:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        dark = ease(seq(t, m1[1] - 0.05, 0.6))
        bedroom(ctx, T, dark=dark)
        title2(ctx, t, TXT["missing"], YT, TXT["lights"], NAVY, L[1]["start"])
        tf = m0[1] - 0.2
        out = 1 - ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.3)
        if out > 0:
            ctx.push_group()
            for i in range(5):
                if i == 2:
                    p = seq(t, tf, 0.5); sx = abs(math.cos(p * pi)); q = p < 0.5
                    lit = 1.0 if t > tf else 0.0
                    if lit: glow(ctx, ROW_X[i], ROW_Y - 30, 130, 0.8, T)
                    ctx.save(); ctx.translate(ROW_X[i], ROW_Y - 30 * lit); ctx.scale(max(sx, 0.02) * (1 + 0.1 * lit), 1 + 0.1 * lit)
                    card(ctx, i, T, q=q, w=158, h=200, word=False); ctx.restore()
                else:
                    draw_at(ctx, ROW_X[i], ROW_Y, lambda c, i=i: card(c, i, T, w=158, h=200, word=False))
            ctx.pop_group_to_source(); ctx.paint_with_alpha(out)
            burst(ctx, ROW_X[2], ROW_Y - 30, bk(t, tf + 0.25, 0.7), "#FFD45A", 140)
        pill(ctx, 540, PILL_Y, TXT["words"][2], TCOL[2], kfrom(t, m0[1], 0.4) * (1 - ramp(t, m0[2] - 0.3, m0[2])), 62)
        pill(ctx, 540, PILL_Y, TXT["found"], GREEN, kfrom(t, m0[2], 0.4) * (1 - ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.1)), 60)
        if m0[3] < t < m0[3] + 3: floating_hearts(ctx, T, T0 + m0[3], 540, 1120, n=5)
        # the light switch
        sw = m1[1]
        lk = kfrom(t, L[1]["start"], 0.4)
        if lk > 0:
            def switch(c):
                rrect(c, -60, -90, 120, 180, 26); fs(c, "#FFFFFF", "#9C8E86", 5)
                rrect(c, -22, -55, 44, 110, 16); fs(c, "#E8E2F4", "#9C8E86", 4)
                yy = -30 if t < sw else 30
                rrect(c, -18, yy - 22, 36, 44, 12); fs(c, "#B7A6F2", "#6A55B5", 4)
            pop(ctx, 600, 860, lk * (1 - ramp(t, L[2]["start"] + 0.6, L[2]["start"] + 1.0)), 1.0, switch)
            burst(ctx, 600, 860, bk(t, sw, 0.5), "#FFE58A", 130)
        pill(ctx, 540, PILL_Y, TXT["glow"], NAVY, kfrom(t, m2[1], 0.4), 58)
        cheer = ramp(t, m0[3], m0[3] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        point = ramp(t, L[2]["start"], L[2]["start"] + 0.3) * (1 - ramp(t, m2[1], m2[1] + 0.3))
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer + 1.3 * point, right=0.25 + 2.0 * cheer, wave_on=ramp(t, m2[1], m2[1] + 0.4),
              hop=hop_at(t, m0[3], 14, 1.3), look=-0.3 * point + 0.4 * (1 - point))
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[3], 16, 1.3), wave=2.2 if cheer > 0.5 else ((1.4 + 0.25 * math.sin(T * 5)) if t > m2[1] else None))
    elif s == 11:
        bedroom(ctx, T, dark=0.35)
        ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
        title(ctx, TXT["rem_t"], t, GREEN)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        pos = [(250, 820), (540, 820), (830, 820), (395, 1110), (685, 1110)]
        for i in range(5):
            x, y = pos[i]
            k = kfrom(t, m1[i] - 0.1, 0.45)
            on = (m1[i] - 0.1 < t < (m1[i + 1] - 0.1 if i < 4 else lend(sc, 1) + 0.3))
            if on: glow(ctx, x, y, 150, 0.6, T)
            pop(ctx, x, y, k, 1 + 0.1 * beat(t, [m1[i]], 0.5), lambda c, i=i: card(c, i, T, w=230, h=262), 1 - 0.6 * kfrom(t, m2[1] - 0.1, 0.5))
            burst(ctx, x, y, bk(t, m1[i], 0.6), COL[i], 140)
        dk = kfrom(t, m2[1] - 0.1, 0.5)
        if dk > 0:
            glow(ctx, 540, 960, 300, dk * 0.8, T, "#FFE58A")
            pop(ctx, 540, 960, dk, 1.25, lambda c: moon_icon(c, T))
            pill(ctx, 540, 1290, TXT["dreams"], NAVY, dk, 60)
            sparkles(ctx, T, T0 + m2[1], 540, 960, 200, n=8, life=2.6)
        mattw(ctx, T, t, mo, x=125, s=0.5, ground=GROUND + 60, right=0.25 + 0.3 * beat(t, m1, 0.5), hop=4 * beat(t, m1, 0.45))
        bunny(ctx, 950, GROUND + 60, 0.38, T, hop=4 * beat(t, m1, 0.5), wave=(1.2 + 0.4 * math.sin(T * 7)) if t > lend(sc, 1) else None)
    elif s == 12:
        bedroom(ctx, T, dark=0.55)
        title2(ctx, t, TXT["title"], NAVY, TXT["bye_t"], ORNG, L[1]["start"])
        pop(ctx, 600, 880, kfrom(t, 0.3, 0.6), 0.9, lambda c: moon_icon(c, T))
        on = ramp(t, 0.2, 0.7)
        mattw(ctx, T, t, mo, wave_on=on, look=0.3)
        bunny(ctx, BX, GROUND, BS, T, flip=True, wave=1.4 + 0.25 * math.sin(T * 2 * pi * 0.9))
        if t > L[1]["start"]:
            floating_hearts(ctx, T, T0 + L[1]["start"], 540, 1180, n=5, life=3.5)
    caption(ctx, sc, t)
