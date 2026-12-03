"""Episode 8: Farm Animal Sounds with Matt — a lesson with examples on the farm."""
from lib import *

TITLE = "Farm Animal Sounds with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format: lesson with examples. Each "your turn" question ends a scene,
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi there! Today, let's visit the farm, and learn animal sounds!"),
    (1, N, "Bunny is coming, too!"),
    (2, N, "Welcome to the farm! Many animals live here."),
    (2, M, "Shh. Let's listen carefully."),
    (2, N, "Every animal has its own sound."),
    (3, N, "This is a cow."),
    (3, N, "Cows give us milk."),
    (3, N, "The cow says,|moo,|moo!"),
    (3, M, "Moo! Can you say moo, too?"),
    (4, N, "Great mooing! Now look, a pink pig!"),
    (4, N, "Pigs are pink, with a curly tail."),
    (4, N, "The pig says,|oink,|oink!"),
    (4, M, "Oink, oink! The pig loves the mud."),
    (5, N, "Here is a duck, on the pond."),
    (5, N, "The duck says,|quack,|quack!"),
    (5, M, "Quack! The duck can swim."),
    (5, N, "Can you flap your arms,|like a duck?"),
    (6, N, "Great flapping! Here is a fluffy sheep."),
    (6, N, "Sheep have soft, woolly coats."),
    (6, N, "The sheep says,|baa,|baa!"),
    (6, M, "So soft and fluffy!"),
    (6, N, "Can you say baa,|like a sheep?"),
    (7, N, "Great job! This is a hen, with her little chicks."),
    (7, N, "The hen says,|cluck, cluck!|The chicks say,|peep, peep!"),
    (7, M, "Peep, peep! So tiny!"),
    (8, N, "And here is a tall horse."),
    (8, N, "Horses love to eat hay and apples."),
    (8, N, "The horse says,|neigh!"),
    (8, M, "The horse can trot,|trot,|trot!"),
    (9, N, "Let's play a game! Listen carefully."),
    (9, M, "I'm ready!"),
    (9, N, "Who says,|quack, quack?"),
    (10, N, "Yes!|The duck says quack! Great job!"),
    (10, N, "Who says,|oink, oink?"),
    (11, N, "Yes!|The pig says oink!"),
    (11, M, "You know so many animal sounds!"),
    (12, N, "Let's remember!|Cow, moo!|Pig, oink!|Duck, quack!"),
    (12, N, "Sheep, baa!|Hen, cluck!|Horse, neigh!"),
    (12, M, "Great job, friends!"),
    (13, N, "Thank you for visiting the farm with Matt and Bunny!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

RED = "#D9534A"
BLUE = "#3D8BD9"
GREEN = "#3FA34D"
PINK = "#D9517C"
ORNG = "#E0742A"
GOLD = "#E8A317"
PURP = "#8E6BD1"
BROWN = "#9A6034"
YT = "#D9517C"     # your turn

MX, MS = 200, 0.72      # Matt in animal scenes
BX, BS = 900, 0.52      # Bunny in animal scenes
AX = 600                # featured animal

# ---------------- small helpers ----------------
def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

def lend(sc, li):
    l = sc["lines"][li]; return l["start"] + l["dur"]

def piece(sc, li, i):
    """(start, end) of piece i of line li."""
    mk = marks(sc, li)
    end = mk[i + 1] - 0.5 if i + 1 < len(mk) else lend(sc, li)
    return mk[i], end

def kfrom(t, t0, d=0.45):
    return ease_out((t - t0) / d) if t >= t0 else 0.0

def pop(ctx, x, y, k, s, draw, alpha=1.0):
    if k <= 0 or alpha <= 0: return
    sc = s * (0.55 + 0.45 * ease_out(k))
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group(); draw(ctx); ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(1, k * 1.6) * alpha); ctx.restore()

def pulse(t, a, b):
    if a <= t < b:
        return 1 + 0.08 * math.sin(2 * pi * 1.0 * (t - a)) * ramp(t, a, a + 0.3)
    return 1.0

def talk_in(t, spans, speed=3.2):
    """Soft open-close mouth while any span is active."""
    for a, b in spans:
        if a - 0.05 <= t <= b + 0.1:
            env = ramp(t, a - 0.05, a + 0.08) * (1 - ramp(t, b - 0.05, b + 0.1))
            return env * (0.55 + 0.45 * math.sin((t - a) * 2 * pi * speed))
    return 0.0

def hop_at(t, t0, amp=18, dur=1.6):
    if t < t0 or t > t0 + dur: return 0.0
    return abs(math.sin((t - t0) * pi / 0.5)) * amp * (1 - ramp(t, t0 + dur - 0.3, t0 + dur))

def draw_at(ctx, x, y, f, s=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.push_group(); f(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha); ctx.restore()

def fit_text(ctx, s, x, y, size, maxw, col):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    if w > maxw: size = size * maxw / w
    text(ctx, s, x, y, size, col)

def poly(ctx, pts):
    ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.close_path()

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

def music_notes(ctx, T, t0, x, y, col, n=3, life=1.6):
    """Little floating notes for an animal sound."""
    if T < t0: return
    for i in range(n):
        tt = T - t0 - i * 0.3
        if tt < 0 or tt > life: continue
        p = tt / life
        xx = x - p * 60 - i * 30 + math.sin(tt * 4 + i) * 10; yy = y - p * 130
        a = math.sin(p * pi) * 0.9
        ctx.new_path(); ellipse(ctx, xx, yy, 13, 10, -0.3); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
        ctx.rectangle(xx + 10, yy - 40, 5, 40); ctx.fill()

# ---------------- faces ----------------
def eyes(ctx, pts, r, T, seed=0.0):
    b = blink(T, seed)
    for x, y in pts:
        ellipse(ctx, x, y, r, r * 1.25 * b); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()
        if b > 0.5:
            ctx.new_path(); ctx.arc(x - r * 0.35, y - r * 0.45, r * 0.38, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()

def blush(ctx, pts, r):
    for x, y in pts:
        ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F28C9B", 0.45)); ctx.fill()

def smile_or_talk(ctx, x, y, w, talk, line="#7A3A33"):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if talk > 0.06:
        ellipse(ctx, x, y + 2, w * 0.55, 4 + w * 0.5 * talk); ctx.set_source_rgba(*hexc("#8A3B3B")); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(line)); ctx.set_line_width(4); ctx.stroke()
    else:
        ctx.new_path(); ctx.arc(x, y - w * 0.45, w * 0.7, pi * 0.25, pi * 0.75)
        ctx.set_source_rgba(*hexc(line)); ctx.set_line_width(5); ctx.stroke()

# ---------------- animals (feet at y=0, facing left) ----------------
def cow(ctx, T, talk=0.0):
    W_, LN = "#FFFFFF", "#6E625C"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    sw = math.sin(T * 2.0) * 0.12
    ctx.new_path(); ctx.move_to(150, -215); ctx.curve_to(200, -190, 185 + sw * 40, -130, 190 + sw * 60, -95)
    ctx.set_source_rgba(*hexc(LN)); ctx.set_line_width(9); ctx.stroke()
    ellipse(ctx, 190 + sw * 60, -88, 14, 20); ctx.set_source_rgba(*hexc("#5A4A44")); ctx.fill()
    for lx in (60, -115):       # back legs
        rrect(ctx, lx, -135, 38, 135, 16); fs(ctx, "#EDE7E2", LN, 4)
        rrect(ctx, lx, -24, 38, 24, 9); ctx.set_source_rgba(*hexc("#6B5550")); ctx.fill()
    ellipse(ctx, 0, -190, 168, 100); fs(ctx, W_, LN)
    ctx.save(); ellipse(ctx, 0, -190, 166, 98); ctx.clip()
    for x, y, rx, ry in ((45, -215, 48, 36), (-55, -148, 34, 26), (118, -150, 32, 42), (-15, -268, 32, 20)):
        ellipse(ctx, x, y, rx, ry, 0.3); ctx.set_source_rgba(*hexc("#4A3B35")); ctx.fill()
    ctx.restore()
    ellipse(ctx, 30, -100, 34, 20); fs(ctx, "#F7B9B0", "#D98A8A", 3)   # udder
    for lx in (-85, 30):        # front legs
        rrect(ctx, lx, -125, 38, 125, 16); fs(ctx, W_, LN, 4)
        rrect(ctx, lx, -24, 38, 24, 9); ctx.set_source_rgba(*hexc("#6B5550")); ctx.fill()
    hx, hy = -165, -280 + talk * 4
    # horns and ears
    for d in (-1, 1):
        ctx.new_path(); ctx.move_to(hx + d * 30, hy - 62); ctx.curve_to(hx + d * 40, hy - 100, hx + d * 58, hy - 100, hx + d * 60, hy - 92)
        ctx.curve_to(hx + d * 55, hy - 80, hx + d * 50, hy - 70, hx + d * 48, hy - 58); ctx.close_path(); fs(ctx, "#FFF1C9", "#B8A27A", 3)
        ellipse(ctx, hx + d * 85, hy - 30, 38, 17, d * -0.35); fs(ctx, W_, LN, 4)
        ellipse(ctx, hx + d * 88, hy - 30, 22, 8, d * -0.35); ctx.set_source_rgba(*hexc("#F7B9B0")); ctx.fill()
    ellipse(ctx, hx, hy, 76, 80); fs(ctx, W_, LN)
    ctx.save(); ellipse(ctx, hx, hy, 74, 78); ctx.clip()
    ellipse(ctx, hx + 40, hy - 55, 32, 24); ctx.set_source_rgba(*hexc("#4A3B35")); ctx.fill(); ctx.restore()
    eyes(ctx, [(hx - 28, hy - 18), (hx + 28, hy - 18)], 12, T, 0.7)
    blush(ctx, [(hx - 56, hy + 12), (hx + 56, hy + 12)], 14)
    ellipse(ctx, hx, hy + 42, 60, 38); fs(ctx, "#F7C4BB", "#D98A8A", 4)
    for d in (-1, 1):
        ellipse(ctx, hx + d * 22, hy + 30, 7, 10); ctx.set_source_rgba(*hexc("#C77F77")); ctx.fill()
    smile_or_talk(ctx, hx, hy + 60, 26, talk)
    # collar and bell
    ctx.new_path(); ctx.arc(hx + 5, hy + 30, 72, pi * 0.3, pi * 0.62); ctx.set_source_rgba(*hexc("#3D8BD9")); ctx.set_line_width(10); ctx.stroke()
    ctx.new_path(); ctx.arc(hx + 30, hy + 108, 17, 0, 2 * pi); fs(ctx, "#FFD45A", "#B8862A", 4)

def pig(ctx, T, talk=0.0):
    P, PD, LN = "#F9B9C8", "#F290A8", "#B06A7A"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(165, -160, 16, pi * 0.9, pi * 2.6 + math.sin(T * 3) * 0.3)
    ctx.set_source_rgba(*hexc(PD)); ctx.set_line_width(8); ctx.stroke()
    for lx in (55, -105):
        rrect(ctx, lx, -70, 40, 70, 16); fs(ctx, PD, LN, 4)
    ellipse(ctx, 10, -135, 158, 102); fs(ctx, P, LN)
    ellipse(ctx, 40, -175, 70, 30, -0.2); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    for lx in (-70, 30):
        rrect(ctx, lx, -62, 40, 62, 16); fs(ctx, P, LN, 4)
        rrect(ctx, lx, -16, 40, 16, 7); ctx.set_source_rgba(*hexc("#C97D8C")); ctx.fill()
    hx, hy = -130, -200 + talk * 4
    for d in (-1, 1):
        poly(ctx, [(hx + d * 30, hy - 62), (hx + d * 78, hy - 108), (hx + d * 72, hy - 38)]); fs(ctx, P, LN, 4)
        poly(ctx, [(hx + d * 42, hy - 62), (hx + d * 70, hy - 90), (hx + d * 66, hy - 50)]); ctx.set_source_rgba(*hexc(PD)); ctx.fill()
    ctx.new_path(); ctx.arc(hx, hy, 82, 0, 2 * pi); fs(ctx, P, LN)
    eyes(ctx, [(hx - 30, hy - 22), (hx + 30, hy - 22)], 11, T, 1.9)
    blush(ctx, [(hx - 56, hy + 18), (hx + 56, hy + 18)], 14)
    ellipse(ctx, hx, hy + 14, 38, 27); fs(ctx, PD, LN, 4)
    for d in (-1, 1):
        ellipse(ctx, hx + d * 13, hy + 14, 7, 10); ctx.set_source_rgba(*hexc("#B0566C")); ctx.fill()
    smile_or_talk(ctx, hx, hy + 58, 24, talk)

def duck(ctx, T, talk=0.0, flap=0.0, float_=False):
    Wh, LN, OR = "#FFFFFF", "#8A9AA6", "#F7A23B"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if not float_:
        for fx in (-25, 30):
            ctx.new_path(); ctx.move_to(fx, -50); ctx.line_to(fx, -8); ctx.set_source_rgba(*hexc(OR)); ctx.set_line_width(9); ctx.stroke()
            poly(ctx, [(fx - 26, 0), (fx + 6, -14), (fx + 14, 0)]); fs(ctx, OR, "#C8742A", 3)
    poly(ctx, [(95, -120), (160, -165), (130, -90)]); fs(ctx, Wh, LN, 4)
    ellipse(ctx, 10, -100, 118, 70); fs(ctx, Wh, LN)
    # wing (flaps up)
    ctx.save(); ctx.translate(-10, -125); ctx.rotate(-0.15 - flap * 0.9)
    ellipse(ctx, 50, 22, 62, 36, 0.15); fs(ctx, "#EEF2F5", LN, 4)
    for i in range(3):
        ctx.new_path(); ctx.arc(70 + i * 18, 28, 18, pi * 0.2, pi * 0.8); ctx.set_source_rgba(*hexc(LN, 0.5)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    ellipse(ctx, -60, -150, 42, 50); ctx.set_source_rgba(*hexc(Wh)); ctx.fill()
    hx, hy = -72, -215 + talk * 3
    ctx.new_path(); ctx.arc(hx, hy, 62, 0, 2 * pi); fs(ctx, Wh, LN)
    ctx.new_path(); ctx.arc(hx, hy, 62, pi * 0.62, pi * 0.9); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(10); ctx.stroke()
    # little tuft
    ctx.new_path(); ctx.move_to(hx - 4, hy - 60); ctx.curve_to(hx - 10, hy - 85, hx + 14, hy - 90, hx + 12, hy - 72)
    ctx.set_source_rgba(*hexc(LN)); ctx.set_line_width(5); ctx.stroke()
    eyes(ctx, [(hx - 24, hy - 14), (hx + 24, hy - 14)], 10, T, 2.6)
    blush(ctx, [(hx - 44, hy + 16), (hx + 44, hy + 16)], 11)
    op = talk * 16
    ellipse(ctx, hx, hy + 32 + op, 30, 11); fs(ctx, "#F08A2E", "#C8742A", 3)
    if op > 1:
        ellipse(ctx, hx, hy + 26 + op * 0.5, 22, op * 0.45); ctx.set_source_rgba(*hexc("#8A3B3B")); ctx.fill()
    ellipse(ctx, hx, hy + 20, 38, 14); fs(ctx, OR, "#C8742A", 3)
    ellipse(ctx, hx - 12, hy + 15, 9, 3); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

def sheep(ctx, T, talk=0.0):
    F, LN, FACE, LEG = "#FFFDF7", "#B8ABA2", "#D9C2B2", "#6B5F64"
    for lx in (-100, -45, 35, 90):
        rrect(ctx, lx, -95, 28, 95, 12); fs(ctx, LEG, "#4A3B35", 3)
    bumps = [(math.cos(a) * 150, -160 + math.sin(a) * 92) for a in [i * 2 * pi / 14 for i in range(14)]]
    for x, y in bumps:
        ctx.new_path(); ctx.arc(x, y, 44, 0, 2 * pi); fs(ctx, F, LN, 4)
    ellipse(ctx, 0, -160, 152, 94); ctx.set_source_rgba(*hexc(F)); ctx.fill()
    for i in range(6):
        ctx.new_path(); ctx.arc(-70 + i * 30, -150 + (i % 2) * 30, 16, pi * 1.1, pi * 1.9)
        ctx.set_source_rgba(*hexc(LN, 0.45)); ctx.set_line_width(3); ctx.stroke()
    hx, hy = -150, -215 + talk * 4
    for d in (-1, 1):
        ellipse(ctx, hx + d * 68, hy - 4, 34, 14, d * -0.25); fs(ctx, FACE, "#9C8270", 4)
    ellipse(ctx, hx, hy, 58, 68); fs(ctx, FACE, "#9C8270")
    for i, (dx, dy) in enumerate(((-34, -60), (-10, -74), (16, -70), (36, -56), (2, -52))):
        ctx.new_path(); ctx.arc(hx + dx, hy + dy, 24, 0, 2 * pi); fs(ctx, F, LN, 3)
    eyes(ctx, [(hx - 22, hy - 8), (hx + 22, hy - 8)], 10, T, 0.3)
    blush(ctx, [(hx - 38, hy + 18), (hx + 38, hy + 18)], 11)
    ellipse(ctx, hx, hy + 22, 10, 7); ctx.set_source_rgba(*hexc("#8A5A55")); ctx.fill()
    smile_or_talk(ctx, hx, hy + 44, 20, talk)

def hen(ctx, T, talk=0.0):
    B, BD, LN = "#F2A65A", "#D9803A", "#A8602A"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for fx in (-25, 25):
        ctx.new_path(); ctx.move_to(fx, -40); ctx.line_to(fx, 0); ctx.set_source_rgba(*hexc("#F0B23A")); ctx.set_line_width(8); ctx.stroke()
        for d in (-1, 0, 1):
            ctx.new_path(); ctx.move_to(fx, 0); ctx.line_to(fx + d * 14 - 6, 6); ctx.stroke()
    for i, a in enumerate((-0.9, -0.5, -0.1)):
        ellipse(ctx, 95 + i * 8, -170 + i * 20, 22, 62, a); fs(ctx, ("#B9532A", "#D9803A", "#B9532A")[i], LN, 3)
    ctx.new_path(); ctx.arc(10, -115, 98, 0, 2 * pi); fs(ctx, B, LN)
    ellipse(ctx, 40, -110, 55, 38, -0.2); fs(ctx, BD, LN, 3)
    hx, hy = -55, -210 + talk * 3
    for dx, dy in ((-20, -54), (0, -64), (20, -54)):
        ctx.new_path(); ctx.arc(hx + dx, hy + dy, 17, 0, 2 * pi); fs(ctx, "#E0473F", "#A8302A", 3)
    ctx.new_path(); ctx.arc(hx, hy, 56, 0, 2 * pi); fs(ctx, B, LN)
    eyes(ctx, [(hx - 22, hy - 10), (hx + 22, hy - 10)], 10, T, 3.1)
    blush(ctx, [(hx - 38, hy + 16), (hx + 38, hy + 16)], 10)
    op = talk * 12
    poly(ctx, [(hx - 13, hy + 10), (hx + 13, hy + 10), (hx, hy + 24)]); fs(ctx, "#F7C23B", "#C8942A", 3)
    if op > 1:
        poly(ctx, [(hx - 11, hy + 14 + op), (hx + 11, hy + 14 + op), (hx, hy + 26 + op)]); fs(ctx, "#F7C23B", "#C8942A", 3)
    ellipse(ctx, hx + 4, hy + 36 + op, 8, 11); ctx.set_source_rgba(*hexc("#E0473F")); ctx.fill()

def chick(ctx, T, talk=0.0, seed=0.0):
    Y, LN = "#FFE066", "#C8A23A"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for fx in (-10, 10):
        ctx.new_path(); ctx.move_to(fx, -14); ctx.line_to(fx, 0); ctx.set_source_rgba(*hexc("#F0A23A")); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -48, 38, 0, 2 * pi); fs(ctx, Y, LN, 3)
    ctx.new_path(); ctx.move_to(-4, -84); ctx.curve_to(-8, -100, 8, -102, 6, -88); ctx.set_source_rgba(*hexc(LN)); ctx.set_line_width(3); ctx.stroke()
    ellipse(ctx, 18, -40, 16, 11, -0.3); fs(ctx, "#FFD23A", LN, 2)
    eyes(ctx, [(-13, -56), (13, -56)], 6, T, seed)
    op = talk * 7
    poly(ctx, [(-8, -44), (8, -44), (0, -36)]); ctx.set_source_rgba(*hexc("#F08A2E")); ctx.fill()
    if op > 1:
        poly(ctx, [(-7, -42 + op), (7, -42 + op), (0, -34 + op)]); ctx.set_source_rgba(*hexc("#F08A2E")); ctx.fill()

def horse(ctx, T, talk=0.0, trot=0.0):
    H_, HD, MANE, LN = "#C68A5A", "#A8703F", "#5A3A28", "#6B4630"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    sw = math.sin(T * 2.2) * 0.1
    ctx.new_path(); ctx.move_to(160, -265); ctx.curve_to(220, -250, 200 + sw * 50, -170, 210 + sw * 80, -120)
    ctx.set_source_rgba(*hexc(MANE)); ctx.set_line_width(26); ctx.stroke()
    lifts = [trot * max(0, math.sin(T * 2 * pi * 2.0 + p)) * 22 for p in (0, pi, pi, 0)]
    for i, lx in enumerate((-90, 85)):      # back-side legs
        ll = lifts[i * 2 + 1]
        rrect(ctx, lx, -180 - ll, 34, 180, 14); fs(ctx, HD, LN, 4)
        rrect(ctx, lx, -24 - ll, 34, 24, 8); ctx.set_source_rgba(*hexc("#4A3B35")); ctx.fill()
    ellipse(ctx, 0, -235, 168, 82); fs(ctx, H_, LN)
    for i, lx in enumerate((-120, 55)):
        ll = lifts[i * 2]
        rrect(ctx, lx, -180 - ll, 36, 180, 14); fs(ctx, H_, LN, 4)
        rrect(ctx, lx, -24 - ll, 36, 24, 8); ctx.set_source_rgba(*hexc("#4A3B35")); ctx.fill()
    poly(ctx, [(-150, -260), (-185, -390), (-120, -420), (-60, -280)]); ctx.set_source_rgba(*hexc(H_)); ctx.fill()
    ctx.new_path(); ctx.move_to(-185, -390); ctx.line_to(-150, -262); ctx.set_source_rgba(*hexc(LN, 0.55)); ctx.set_line_width(5); ctx.stroke()
    for i in range(6):
        ctx.new_path(); ctx.arc(-118 + i * 11, -405 + i * 24, 22, 0, 2 * pi); ctx.set_source_rgba(*hexc(MANE)); ctx.fill()
    hx, hy = -165, -440 + talk * 4
    for d in (-1, 1):
        poly(ctx, [(hx + d * 18, hy - 60), (hx + d * 36, hy - 112), (hx + d * 48, hy - 50)]); fs(ctx, H_, LN, 4)
    ellipse(ctx, hx, hy, 58, 74); fs(ctx, H_, LN)
    for dx, dy in ((-14, -70), (6, -76), (22, -66)):
        ctx.new_path(); ctx.arc(hx + dx, hy + dy, 18, 0, 2 * pi); ctx.set_source_rgba(*hexc(MANE)); ctx.fill()
    poly(ctx, [(hx - 8, hy - 40), (hx + 8, hy - 40), (hx, hy - 14)]); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    eyes(ctx, [(hx - 26, hy - 18), (hx + 26, hy - 18)], 11, T, 1.4)
    ellipse(ctx, hx, hy + 48, 48, 34); fs(ctx, "#EBCBA8", LN, 4)
    blush(ctx, [(hx - 46, hy + 14), (hx + 46, hy + 14)], 11)
    for d in (-1, 1):
        ellipse(ctx, hx + d * 18, hy + 40, 6, 9); ctx.set_source_rgba(*hexc("#8A5A40")); ctx.fill()
    smile_or_talk(ctx, hx, hy + 66, 20, talk)

def draw_hens(ctx, T, talk=0.0, peep=0.0):
    hen(ctx, T, talk)
    for i, (x, s) in enumerate(((150, 0.95), (225, 0.85), (-170, 0.9))):
        ctx.save(); ctx.translate(x, -hop_scalar(T, i) ); ctx.scale(s, s); chick(ctx, T, peep * (0.8 + 0.2 * i), 0.5 * i); ctx.restore()

def hop_scalar(T, i):
    return abs(math.sin(T * 2.0 + i * 1.3)) * 4

ANIMALS = {"cow": cow, "pig": pig, "duck": duck, "sheep": sheep, "hen": hen, "horse": horse}
SOUNDS = {"cow": "Moo!", "pig": "Oink!", "duck": "Quack!", "sheep": "Baa!", "hen": "Cluck!", "horse": "Neigh!"}
ACOL = {"cow": BLUE, "pig": PINK, "duck": GOLD, "sheep": PURP, "hen": ORNG, "horse": BROWN}
# icon fit inside a card: (scale, dx, dy)
ICON = {"cow": (0.4, 22), "pig": (0.48, 18), "duck": (0.56, 0), "sheep": (0.46, 16),
        "hen": (0.42, -18), "horse": (0.29, 0)}

# ---------------- farm scenery ----------------
def sky(ctx, T, top="#9ED6F7", bot="#FFF3D9", sun=True):
    g = cairo.LinearGradient(0, 0, 0, 1450)
    g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3])
    ctx.set_source(g); ctx.paint()
    if sun:
        for r, a in ((190, 0.10), (140, 0.18)):
            ctx.new_path(); ctx.arc(930, 700, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
        ctx.new_path(); ctx.arc(930, 700, 92, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    for x0, y, s, sp in ((120, 700, 0.9, 8), (620, 640, 0.7, 6), (380, 900, 0.6, 7)):
        x = (x0 + T * sp) % 1400 - 180
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()

def hills(ctx, c1="#B5E0A4", c2="#86CC7E"):
    ctx.new_path(); ctx.move_to(0, 1260)
    ctx.curve_to(260, 1150, 480, 1180, 640, 1250); ctx.curve_to(800, 1170, 960, 1150, 1080, 1220)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc(c1)); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1420); ctx.curve_to(300, 1370, 700, 1390, 1080, 1420)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc(c2)); ctx.fill()

GRASS = [(int(x), int(y)) for x, y in zip(np.random.default_rng(11).uniform(20, 1060, 30), np.random.default_rng(12).uniform(1560, 1890, 30))]
def tufts(ctx, T):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, (x, y) in enumerate(GRASS):
        sw = math.sin(T * 1.3 + i) * 3
        ctx.set_source_rgba(*hexc("#5FB25C")); ctx.set_line_width(5)
        for d in (-1, 0, 1):
            ctx.new_path(); ctx.move_to(x + d * 8, y); ctx.line_to(x + d * 14 + sw, y - 22 - (d == 0) * 8); ctx.stroke()
        if i % 4 == 0:
            for k in range(5):
                a = k * 2 * pi / 5
                ctx.new_path(); ctx.arc(x + 22 + 7 * math.cos(a), y - 12 + 7 * math.sin(a), 6, 0, 2 * pi)
                ctx.set_source_rgba(*hexc(("#FFFFFF", "#FFF3A0", "#FFD3E0")[i % 3])); ctx.fill()
            ctx.new_path(); ctx.arc(x + 22, y - 12, 5, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()

def barn(ctx, x, y, s=1.0):
    """Red barn, origin at bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    poly(ctx, [(-190, 0), (-190, -250), (-120, -340), (0, -400), (120, -340), (190, -250), (190, 0)]); fs(ctx, "#D9534A", "#8A3B33", 6)
    for i in range(7):
        ctx.rectangle(-190, -230 + i * 33, 380, 3); ctx.set_source_rgba(*hexc("#B8433B", 0.6)); ctx.fill()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.new_path(); ctx.move_to(-205, -238); ctx.line_to(-128, -345); ctx.line_to(0, -410); ctx.line_to(128, -345); ctx.line_to(205, -238)
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(18); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -300, 40, 0, 2 * pi); fs(ctx, "#FFF1C9", "#8A3B33", 5)
    ctx.new_path(); ctx.move_to(0, -340); ctx.line_to(0, -260); ctx.move_to(-40, -300); ctx.line_to(40, -300)
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(7); ctx.stroke()
    rrect(ctx, -90, -175, 180, 175, 6); ctx.set_source_rgba(*hexc("#B8433B")); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(11)
    for x0 in (-90, 0):
        ctx.new_path(); ctx.rectangle(x0 + 5, -170, 85, 165); ctx.stroke()
        ctx.new_path(); ctx.move_to(x0 + 5, -170); ctx.line_to(x0 + 90, -5); ctx.move_to(x0 + 90, -170); ctx.line_to(x0 + 5, -5); ctx.stroke()
    ctx.restore()

def fence(ctx, y, x0=-20, x1=1100, col="#E9C08E", line="#9A6A3F"):
    for ry in (y - 92, y - 46):
        rrect(ctx, x0, ry, x1 - x0, 20, 8); fs(ctx, col, line, 4)
    x = x0 + 30
    while x < x1:
        rrect(ctx, x, y - 120, 30, 120, 8); fs(ctx, col, line, 4)
        x += 150

def hay(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -80, -90, 160, 90, 20); fs(ctx, "#F2CF6B", "#B8962F", 5)
    ctx.set_source_rgba(*hexc("#D8B048")); ctx.set_line_width(4)
    for i in range(5):
        ctx.new_path(); ctx.move_to(-65 + i * 32, -78); ctx.line_to(-60 + i * 32, -12); ctx.stroke()
    for dx in (-40, 40):
        ctx.rectangle(dx - 4, -90, 8, 90); ctx.set_source_rgba(*hexc("#C9573A", 0.8)); ctx.fill()
    ctx.restore()

def tree(ctx, x, y, s=1.0, apples=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -22, -170, 44, 170, 14); fs(ctx, "#A8703F", "#6B4630", 4)
    for dx, dy, r in ((0, -270, 105), (-80, -210, 75), (80, -215, 78), (0, -190, 80)):
        ctx.new_path(); ctx.arc(dx, dy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#5BB55A")); ctx.fill()
    if apples:
        for dx, dy in ((-50, -260), (40, -300), (70, -210), (-20, -200)):
            ctx.new_path(); ctx.arc(dx, dy, 13, 0, 2 * pi); fs(ctx, "#E8504A", "#A8302A", 3)
    ctx.restore()

def pond(ctx, T, cx, cy, rx, ry):
    ellipse(ctx, cx, cy, rx + 14, ry + 8); ctx.set_source_rgba(*hexc("#B8DDA0")); ctx.fill()
    ellipse(ctx, cx, cy, rx, ry); ctx.set_source_rgba(*hexc("#7CC6EE")); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(4):
        x = cx - rx * 0.6 + i * rx * 0.4 + math.sin(T * 0.8 + i) * 12; y = cy - ry * 0.3 + (i % 2) * ry * 0.5
        ctx.new_path(); ctx.move_to(x - 30, y); ctx.line_to(x + 30, y); ctx.stroke()
    for x, y in ((cx - rx * 0.7, cy + ry * 0.2), (cx + rx * 0.65, cy - ry * 0.25)):
        ctx.new_path(); ctx.move_to(x, y); ctx.arc(x, y, 30, 0.4, 2 * pi - 0.1); ctx.close_path(); ctx.set_source_rgba(*hexc("#4FA352")); ctx.fill()
    ctx.new_path(); ctx.arc(cx + rx * 0.65 + 8, cy - ry * 0.25 - 6, 9, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFB3C6")); ctx.fill()
    # reeds
    for i, x in enumerate((cx + rx * 0.85, cx + rx * 0.92, cx - rx * 0.95)):
        ctx.new_path(); ctx.move_to(x, cy); ctx.line_to(x + math.sin(T + i) * 4, cy - 150 - i * 15)
        ctx.set_source_rgba(*hexc("#4FA352")); ctx.set_line_width(6); ctx.stroke()
        ellipse(ctx, x + math.sin(T + i) * 4, cy - 150 - i * 15, 9, 24); ctx.set_source_rgba(*hexc("#9A6034")); ctx.fill()

def mud(ctx, cx, cy, rx, ry):
    ellipse(ctx, cx, cy, rx, ry); ctx.set_source_rgba(*hexc("#A87A52")); ctx.fill()
    ellipse(ctx, cx - rx * 0.2, cy - ry * 0.25, rx * 0.5, ry * 0.3); ctx.set_source_rgba(*hexc("#BE9168")); ctx.fill()
    for dx, dy, r in ((0.5, 0.1, 14), (-0.6, 0.2, 10), (0.2, -0.3, 8)):
        ctx.new_path(); ctx.arc(cx + rx * dx, cy + ry * dy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#8E6440")); ctx.fill()

def coop(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150, -230, 300, 230, 14); fs(ctx, "#FFE19A", "#B8962F", 5)
    for i in range(5):
        ctx.rectangle(-150, -200 + i * 40, 300, 3); ctx.set_source_rgba(*hexc("#E0C070", 0.8)); ctx.fill()
    poly(ctx, [(-185, -220), (0, -350), (185, -220)]); fs(ctx, "#3D8BD9", "#28609A", 5)
    rrect(ctx, -50, -140, 100, 140, 40); ctx.set_source_rgba(*hexc("#8A6A3F")); ctx.fill()
    heart(ctx, 0, -280, 22); ctx.set_source_rgba(*hexc("#FFB3C6")); ctx.fill()
    ctx.restore()

def stable_bg(ctx, T):
    sky(ctx, T, "#A8D8F2", "#FFF0D8")
    hills(ctx, "#C2E3A6", "#8FCF7F")
    tree(ctx, 960, 1330, 0.9)
    fence(ctx, 1440, col="#FFFFFF", line="#9C8E86")
    tufts(ctx, T)

def milk_bottle(ctx):
    rrect(ctx, -45, -60, 90, 140, 26); fs(ctx, "#FFFFFF", "#8A9AA6")
    rrect(ctx, -26, -100, 52, 50, 12); fs(ctx, "#FFFFFF", "#8A9AA6", 4)
    rrect(ctx, -30, -112, 60, 22, 9); fs(ctx, "#3D8BD9", "#28609A", 4)
    rrect(ctx, -45, -10, 90, 50, 0); ctx.set_source_rgba(*hexc("#3D8BD9", 0.85)); ctx.fill()
    heart(ctx, 0, 14, 14); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    rrect(ctx, -30, -46, 12, 30, 6); ctx.set_source_rgba(*hexc("#DDEFFF")); ctx.fill()

def apple(ctx, x, y):
    ctx.new_path(); ctx.arc(x, y, 34, 0, 2 * pi); fs(ctx, "#E8504A", "#A8302A")
    ctx.new_path(); ctx.move_to(x, y - 30); ctx.line_to(x + 4, y - 50); ctx.set_source_rgba(*hexc("#6B4630")); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, x + 18, y - 44, 14, 7, -0.4); ctx.set_source_rgba(*hexc("#5BB55A")); ctx.fill()
    ellipse(ctx, x - 12, y - 12, 7, 11, 0.4); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()

# ---------------- cards and bubbles ----------------
def sound_bubble(ctx, x, y, word, k, col, tail=1, size=96):
    """Big speech bubble with an animal sound. tail=+1 points down-right, -1 down-left."""
    if k <= 0: return
    sc = 0.6 + 0.4 * ease_out(k)
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(word).x_advance + 90; h = size + 70
    ctx.push_group()
    poly(ctx, [(tail * 10, h / 2 - 6), (tail * 70, h / 2 + 60), (tail * 70, h / 2 - 6)])
    ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(8); ctx.stroke()
    rrect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(8); ctx.stroke()
    poly(ctx, [(tail * 14, h / 2 - 12), (tail * 62, h / 2 + 44), (tail * 66, h / 2 - 12)]); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    text(ctx, word, 0, size * 0.36, size, col)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def word_pill(ctx, w, col, size=58):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    tw = min(ctx.text_extents(w).x_advance, 440)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 440, col)

def animal_icon(ctx, name, T, talk=0.0):
    s, dx = ICON[name]
    ctx.save(); ctx.translate(dx, 0); ctx.scale(s, s)
    if name == "hen":
        draw_hens(ctx, T, talk)
    else:
        ANIMALS[name](ctx, T, talk)
    ctx.restore()

def card(name, T, label=None, w=250, h=270, col=None, talk=0.0, glow=0.0):
    col = col or ACOL[name]
    def d(ctx):
        if glow > 0:
            rrect(ctx, -w / 2 - 18, -h / 2 - 18, w + 36, h + 36, 50); ctx.set_source_rgba(*hexc("#FFE066", 0.7 * glow)); ctx.fill()
        rrect(ctx, -w / 2, -h / 2, w, h, 36); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.stroke()
        ctx.save(); rrect(ctx, -w / 2 + 8, -h / 2 + 8, w - 16, h - 16, 30); ctx.clip()
        ctx.translate(0, h / 2 - (74 if label else 28)); animal_icon(ctx, name, T, talk); ctx.restore()
        if label:
            fit_text(ctx, label, 0, h / 2 - 24, 50, w - 30, col)
    return d

def ear_cue(ctx, x, y, k, T):
    """Soft 'listen / your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 70, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(8); c.stroke()
        text(c, "?", 0, 32, 100, YT)
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

# ---------------- common animal scene ----------------
def animal_scene(ctx, sc, t, T, name, mo, sound_li, bg, scale, ax=AX, ground=GROUND, bub=(640, 830), tail=1,
                 extra_talk=None, matt_kw=None, bunny_kw=None, pill_li=0, name_word=None):
    L = sc["lines"]
    bg(ctx, T)
    mk = marks(sc, sound_li)
    spans = [piece(sc, sound_li, i) for i in range(1, len(mk))]
    talk = talk_in(t, spans) if extra_talk is None else extra_talk
    hop = sum(hop_at(t, a, 10, 0.5) for a, b in spans)
    # the animal fades in near the start
    ak = kfrom(t, 0.05, 0.6)
    ctx.push_group()
    ctx.save(); ctx.translate(ax, ground - hop); ctx.scale(scale * (0.9 + 0.1 * ak), scale * (0.9 + 0.1 * ak))
    if name == "hen":
        draw_hens(ctx, T, talk)
    elif name == "duck":
        duck(ctx, T, talk, flap=0.0)
    else:
        ANIMALS[name](ctx, T, talk)
    ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, ak * 1.5))
    # name pill
    nk = kfrom(t, L[pill_li]["start"] - 0.1, 0.5)
    if nk > 0:
        ctx.save(); ctx.translate(320, 715); ctx.scale(0.7 + 0.3 * nk, 0.7 + 0.3 * nk)
        ctx.push_group(); word_pill(ctx, name_word or name, ACOL[name], 82); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, nk * 1.6)); ctx.restore()
    # sound bubble: grows on each sound, stays up after
    if t >= spans[0][0] - 0.1:
        k = kfrom(t, spans[0][0] - 0.1, 0.4)
        bump = 1 + 0.08 * sum(math.sin(min(1, max(0, (t - a) / 0.35)) * pi) for a, b in spans[1:])
        ctx.save(); ctx.translate(*bub); ctx.scale(bump, bump)
        sound_bubble(ctx, 0, 0, SOUNDS[name], k, ACOL[name], tail); ctx.restore()
        for a, b in spans:
            music_notes(ctx, T, sc["start"] + a, bub[0] + 170, bub[1] - 40, ACOL[name])
    mkw = dict(mouth=mo); mkw.update(matt_kw or {})
    matt(ctx, MX, GROUND, MS, T, **mkw)
    bkw = dict(); bkw.update(bunny_kw or {})
    bunny(ctx, BX, GROUND, BS, T, **bkw)
    return spans

def your_turn_tail(sc, li):
    return lend(sc, li) + 0.2

# ---------------- backgrounds per scene ----------------
def bg_barnyard(ctx, T):
    sky(ctx, T)
    hills(ctx)
    barn(ctx, 300, 1430, 0.85)
    hay(ctx, 600, 1440, 0.9)
    fence(ctx, 1450, x0=520)
    tufts(ctx, T)

def bg_meadow(ctx, T):
    sky(ctx, T, "#A6DCF8", "#FFF6E0")
    hills(ctx, "#BFE6A8", "#8AD07F")
    barn(ctx, 980, 1250, 0.45)
    tree(ctx, 110, 1300, 0.8)
    tufts(ctx, T)

def bg_mud(ctx, T):
    sky(ctx, T, "#B3E0F6", "#FFF1DC")
    hills(ctx, "#C8E6A4", "#93CF7A")
    fence(ctx, 1330, col="#E9C08E")
    mud(ctx, 600, 1500, 330, 70)
    tufts(ctx, T)

def bg_pond(ctx, T):
    sky(ctx, T, "#9FD9F5", "#F2FAF0", sun=True)
    hills(ctx, "#B5E0A4", "#86CC7E")
    tree(ctx, 980, 1290, 0.7, apples=False)
    pond(ctx, T, 600, 1470, 360, 95)
    tufts(ctx, T)

def bg_hill(ctx, T):
    sky(ctx, T, "#B9E3FA", "#FFF7E6")
    ctx.new_path(); ctx.move_to(0, 1200); ctx.curve_to(300, 1060, 700, 1080, 1080, 1180)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#C6EAA9")); ctx.fill()
    for x, y in ((180, 1170), (860, 1150)):
        ctx.save(); ctx.translate(x, y); ctx.scale(0.22, 0.22); sheep(ctx, 0.0); ctx.restore()
    ctx.new_path(); ctx.move_to(0, 1420); ctx.curve_to(300, 1380, 700, 1395, 1080, 1420)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#8FD080")); ctx.fill()
    tufts(ctx, T)

def bg_coop(ctx, T):
    sky(ctx, T, "#FFE1C6", "#FFF6E4", sun=True)
    hills(ctx, "#D2E8A8", "#A3D47F")
    coop(ctx, 880, 1420, 0.75)
    fence(ctx, 1450, x0=-20, x1=640, col="#FFFFFF", line="#9C8E86")
    tufts(ctx, T)
    for i, (x, y) in enumerate(((300, 1600), (360, 1640), (700, 1620), (760, 1660), (560, 1700))):
        ellipse(ctx, x, y, 7, 4, i); ctx.set_source_rgba(*hexc("#E8C46A")); ctx.fill()

def bg_game(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#BDE8F7")[:3]); g.add_color_stop_rgb(0.6, *hexc("#FFF0D8")[:3]); g.add_color_stop_rgb(1, *hexc("#FFE6C8")[:3])
    ctx.set_source(g); ctx.paint()
    for i in range(7):
        a = i * pi / 7 + 0.15
        ctx.new_path(); ctx.move_to(540, 900); ctx.arc(540, 900, 950, a - 0.07, a + 0.07); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    ctx.rectangle(0, 1440, W, H - 1440); ctx.set_source_rgba(*hexc("#A6D98F")); ctx.fill()
    ctx.rectangle(0, 1432, W, 14); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    tufts(ctx, T)

def bg_sunset(ctx, T):
    sky(ctx, T + 30, "#F9C3A8", "#FFF1D6", sun=False)
    for r, a in ((200, 0.12), (150, 0.2)):
        ctx.new_path(); ctx.arc(820, 1150, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD27A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(820, 1150, 100, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFC25A")); ctx.fill()
    hills(ctx, "#B8D99A", "#8CC97A")
    barn(ctx, 720, 1330, 0.5)
    fence(ctx, 1440, col="#E9C08E")
    tufts(ctx, T)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    D = sc["dur"]
    mo = mouth_at(sc, t)
    if s == 1:
        bg_barnyard(ctx, T)
        title(ctx, "Farm Animal Sounds", t, RED)
        # hook: a big friendly cow pops up and says Moo right away
        ck = kfrom(t, 0.1, 0.55)
        talk = 0.6 + 0.4 * math.sin(t * 2 * pi * 3) if 0.45 < t < 1.3 else 0.0
        pop(ctx, 700, GROUND + 10, ck, 1.08, lambda c: cow(c, T, talk))
        bk = kfrom(t, 0.45, 0.45)
        sound_bubble(ctx, 640, 820, "Moo!", bk, BLUE, 1, 110)
        if t > 0.5: music_notes(ctx, T, sc["start"] + 0.5, 820, 790, BLUE)
        on = ramp(t, 0.15, 0.5) * (1 - ramp(t, lend(sc, 1) - 0.2, lend(sc, 1) + 0.3))
        matt(ctx, 220, GROUND, 0.8, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo)
        bk2 = kfrom(t, L[2]["start"] - 0.2, 0.7)
        if bk2 > 0:
            ctx.push_group(); bunny(ctx, 950, GROUND, 0.5, T, wave=wave_angle(T, 0.8), hop=hop_at(t, L[2]["start"], 16, 1.4))
            ctx.pop_group_to_source(); ctx.paint_with_alpha(bk2)
    elif s == 2:
        sky(ctx, T)
        hills(ctx)
        barn(ctx, 1010, 1300, 0.6)
        # animals peek over the fence one by one
        for i, (nm, x, sc_, yy) in enumerate((("sheep", 430, 0.66, 1375), ("pig", 640, 0.66, 1365), ("cow", 840, 0.6, 1385))):
            pk = ramp(t, L[0]["start"] + 0.6 + i * 0.5, L[0]["start"] + 1.2 + i * 0.5)
            up = (1 - ease_out(pk)) * 160
            ctx.save(); ctx.rectangle(0, 0, W, 1360); ctx.clip()
            ctx.save(); ctx.translate(x, yy + up + math.sin(T * 1.5 + i) * 4); ctx.scale(sc_, sc_)
            ANIMALS[nm](ctx, T, 0.0); ctx.restore(); ctx.restore()
        fence(ctx, 1460)
        tufts(ctx, T)
        title(ctx, "Welcome to the Farm!", t, GREEN)
        # Matt cups his ear to listen
        lk = ramp(t, L[1]["start"], L[1]["start"] + 0.5)
        matt(ctx, 170, GROUND + 60, 0.75, T, right=0.25 + 2.55 * lk, mouth=mo)
        if lk > 0.5:
            for i in range(3):
                p = ((T * 0.8 + i / 3) % 1)
                ctx.new_path(); ctx.arc(330, 1060, 30 + p * 60, -0.6, 0.6)
                ctx.set_source_rgba(*hexc(PURP, 0.6 * math.sin(p * pi) * lk)); ctx.set_line_width(6); ctx.stroke()
        bunny(ctx, 960, GROUND + 60, 0.5, T, hop=hop_at(t, L[2]["start"] + 0.3, 14, 1.2))
        # three sound bubbles pop as the narrator says "its own sound"
        for i, (nm, x, y) in enumerate((("sheep", 400, 960), ("pig", 640, 880), ("cow", 850, 960))):
            k = kfrom(t, L[2]["start"] + 0.5 + i * 0.4, 0.4)
            sound_bubble(ctx, x, y, SOUNDS[nm], k, ACOL[nm], 1, 64)
    elif s == 3:
        spans = animal_scene(ctx, sc, t, T, "cow", mo, 2, bg_meadow, 1.08, ax=640, bub=(610, 800),
                             matt_kw=dict(right=0.25 + 2.3 * ramp(t, L[3]["start"] + 1.0, L[3]["start"] + 1.4)))
        mk_ = kfrom(t, L[1]["start"] - 0.1, 0.5) * (1 - ramp(t, L[2]["start"] + 0.8, L[2]["start"] + 1.2))
        pop(ctx, 330, 900 + math.sin(T * 1.4) * 6, mk_, 1.0, milk_bottle)
        if t >= L[3]["start"] + 1.0:
            title(ctx, "Your Turn!", t - L[3]["start"] - 0.9, YT)
            ear_cue(ctx, 330, 1000, kfrom(t, your_turn_tail(sc, 3) - 0.3, 0.5), T)
        else:
            title(ctx, "The Cow", t, BLUE)
    elif s == 4:
        tail_on = ramp(t, L[3]["start"] + 1.4, L[3]["start"] + 2.0)
        spans = animal_scene(ctx, sc, t, T, "pig", mo, 2, bg_mud, 1.18, ax=630, ground=1490, bub=(620, 860),
                             matt_kw=dict(hop=hop_at(t, L[3]["start"], 12, 1.2)))
        glk = ramp(t, L[1]["start"] + 0.8, L[1]["start"] + 1.2) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4))
        if glk > 0:
            for rr, al in ((70, 0.25), (48, 0.35)):
                ctx.new_path(); ctx.arc(630 + 165 * 1.18, 1490 - 160 * 1.18, rr * (1 + 0.06 * math.sin(T * 6)), 0, 2 * pi)
                ctx.set_source_rgba(*hexc("#FFE066", al * glk)); ctx.fill()
        title(ctx, "The Pig", t, PINK)
        # little mud splashes when the pig is happy
        for i in range(5):
            p = ((T * 0.9 + i / 5) % 1)
            x = 450 + i * 90; y = 1490 - math.sin(p * pi) * 60
            ctx.new_path(); ctx.arc(x + p * 20, y, 9, 0, 2 * pi); ctx.set_source_rgba(*hexc("#8E6440", 0.8 * tail_on * math.sin(p * pi))); ctx.fill()
    elif s == 5:
        bg_pond(ctx, T)
        mk = marks(sc, 1)
        spans = [piece(sc, 1, i) for i in range(1, len(mk))]
        talk = talk_in(t, spans)
        fl_on = t >= marks(sc, 3)[0]
        flap = (0.5 + 0.5 * math.sin(T * 2 * pi * 1.4)) if fl_on else 0.0
        ak = kfrom(t, 0.05, 0.6)
        bobw = math.sin(T * 1.6) * 6
        ctx.push_group()
        ctx.save(); ctx.translate(600, 1470 + bobw); ctx.scale(1.15, 1.15)
        ctx.save(); ctx.rectangle(-400, -400, 800, 400 - 6); ctx.clip()
        duck(ctx, T, talk, flap=flap, float_=True); ctx.restore(); ctx.restore()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, ak * 1.5))
        for i in range(3):   # ripples
            p = ((T * 0.5 + i / 3) % 1)
            ellipse(ctx, 610, 1472, 120 + p * 120, 16 + p * 14); ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - p)); ctx.set_line_width(4); ctx.stroke()
        nk = kfrom(t, L[0]["start"] - 0.1, 0.5)
        if nk > 0:
            ctx.save(); ctx.translate(320, 715); ctx.scale(0.7 + 0.3 * nk, 0.7 + 0.3 * nk)
            ctx.push_group(); word_pill(ctx, "duck", GOLD, 82); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, nk * 1.6)); ctx.restore()
        if t >= spans[0][0] - 0.1:
            k = kfrom(t, spans[0][0] - 0.1, 0.4)
            bump = 1 + 0.08 * sum(math.sin(min(1, max(0, (t - a) / 0.35)) * pi) for a, b in spans[1:])
            ctx.save(); ctx.translate(620, 880); ctx.scale(bump, bump); sound_bubble(ctx, 0, 0, "Quack!", k, GOLD, 1); ctx.restore()
            for a, b in spans:
                music_notes(ctx, T, sc["start"] + a, 790, 840, GOLD)
        # Matt and Bunny flap along on the grass
        fa = 1.25 + 0.45 * math.sin(T * 2 * pi * 1.4) if fl_on else None
        ml = 0.25 if fa is None else fa
        matt(ctx, MX, GROUND + 60, MS, T, left=ml, right=ml, mouth=mo)
        bunny(ctx, BX, GROUND + 60, BS, T, wave=(1.0 + 0.5 * math.sin(T * 2 * pi * 1.4)) if fl_on else None)
        if fl_on:
            title(ctx, "Your Turn!", t - marks(sc, 3)[0] + 0.1, YT)
        else:
            title(ctx, "The Duck", t, GOLD)
    elif s == 6:
        spans = animal_scene(ctx, sc, t, T, "sheep", mo, 2, bg_hill, 1.15, ax=650, bub=(600, 860),
                             matt_kw=dict(right=0.25 + 1.0 * ramp(t, L[3]["start"], L[3]["start"] + 0.4) * (1 - ramp(t, L[4]["start"], L[4]["start"] + 0.4))))
        title2(ctx, t, "The Sheep", PURP, "Your Turn!", YT, L[4]["start"])
        if t > L[3]["start"]:
            floating_hearts(ctx, T, sc["start"] + L[3]["start"] + 0.2, 650, 1150, n=5)
        ear_cue(ctx, 330, 1000, kfrom(t, your_turn_tail(sc, 4) - 0.3, 0.5), T)
    elif s == 7:
        bg_coop(ctx, T)
        mk = marks(sc, 1)
        hen_sp = [piece(sc, 1, 1)]; chick_sp = [piece(sc, 1, 3)]
        ak = kfrom(t, 0.05, 0.6)
        ctx.push_group()
        ctx.save(); ctx.translate(560, GROUND); ctx.scale(1.15, 1.15)
        hen(ctx, T, talk_in(t, hen_sp))
        for i, (x, s_) in enumerate(((150, 0.95), (235, 0.85), (-180, 0.9))):
            ck = kfrom(t, L[0]["start"] + 1.2 + i * 0.3, 0.5)
            ctx.save(); ctx.translate(x, -hop_scalar(T, i) - hop_at(t, chick_sp[0][0], 10, 1.0)); ctx.scale(s_ * (0.6 + 0.4 * ck), s_ * (0.6 + 0.4 * ck))
            ctx.push_group(); chick(ctx, T, talk_in(t, chick_sp, 4.0), 0.5 * i); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, ck * 1.6)); ctx.restore()
        ctx.restore()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, ak * 1.5))
        nk = kfrom(t, L[0]["start"] - 0.1, 0.5)
        if nk > 0:
            ctx.save(); ctx.translate(330, 715); ctx.scale(0.7 + 0.3 * nk, 0.7 + 0.3 * nk)
            ctx.push_group(); word_pill(ctx, "hen and chicks", ORNG, 70); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, nk * 1.6)); ctx.restore()
        k1 = kfrom(t, hen_sp[0][0] - 0.1, 0.4) * (1 - ramp(t, chick_sp[0][0] - 0.5, chick_sp[0][0] - 0.1))
        sound_bubble(ctx, 520, 870, "Cluck!", k1, ORNG, 1)
        if k1 > 0: music_notes(ctx, T, sc["start"] + hen_sp[0][0], 700, 830, ORNG)
        k2 = kfrom(t, chick_sp[0][0] - 0.1, 0.4)
        sound_bubble(ctx, 680, 1000, "Peep!", k2, GOLD, 1, 80)
        if k2 > 0: music_notes(ctx, T, sc["start"] + chick_sp[0][0], 820, 980, GOLD)
        matt(ctx, MX, GROUND, MS, T, mouth=mo, hop=hop_at(t, L[2]["start"], 12, 1.2))
        bunny(ctx, BX + 10, GROUND, BS, T)
        title(ctx, "The Hen", t, ORNG)
    elif s == 8:
        trot = ramp(t, L[3]["start"], L[3]["start"] + 0.4)
        mk2 = marks(sc, 3)
        spans = animal_scene(ctx, sc, t, T, "horse", mo, 2, stable_bg, 0.98, ax=650, bub=(720, 800), tail=-1,
                             extra_talk=talk_in(t, [piece(sc, 2, 1)]),
                             matt_kw=dict(hop=sum(hop_at(t, m, 12, 0.5) for m in mk2)))
        title(ctx, "The Horse", t, BROWN)
        fk = kfrom(t, L[1]["start"] - 0.1, 0.5) * (1 - ramp(t, L[2]["start"] + 0.6, L[2]["start"] + 1.0))
        pop(ctx, 320, 930 + math.sin(T * 1.4) * 6, fk, 1.45, lambda c: (hay(c, 0, 60, 0.8), apple(c, 95, 40)))
        if trot > 0:
            for i, m in enumerate(mk2):
                k = kfrom(t, m - 0.1, 0.35)
                if k > 0:
                    ctx.save(); ctx.translate(165 + i * 150, 925); ctx.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
                    ctx.push_group(); word_pill(ctx, "trot", BROWN, 50); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()
    elif s in (9, 10, 11):
        bg_game(ctx, T)
        if s == 9:
            title2(ctx, t, "Who Says It?", GREEN, "Your Turn!", YT, marks(sc, 2)[1] + 0.3)
            names = ("cow", "duck", "pig"); ans = None; qli = 2
        elif s == 10:
            title2(ctx, t, "The Duck!", GOLD, "Your Turn!", YT, marks(sc, 1)[1] + 0.3)
            names = ("sheep", "pig", "hen"); qli = 1
        else:
            title(ctx, "The Pig!", t, PINK)
            names = ("sheep", "pig", "hen"); qli = None
        # question bubble with the sound
        if qli is not None:
            mkq = marks(sc, qli)
            word = "Quack, quack?" if s == 9 else "Oink, oink?"
            qk = kfrom(t, mkq[1] - 0.1, 0.4)
            ps = pulse(t, lend(sc, qli) + 0.2, D + 1)
            ctx.save(); ctx.translate(560, 705); ctx.scale(ps, ps)
            sound_bubble(ctx, 0, 0, word, qk, YT, -1, 80); ctx.restore()
        # the answer from the scene before glows big at the start of 10 and 11
        if s == 10:
            ak = kfrom(t, marks(sc, 0)[1] - 0.2, 0.5) * (1 - ramp(t, L[1]["start"] - 0.4, L[1]["start"]))
            pop(ctx, 560, 800, ak, 1.25, card("duck", T, "Quack!", talk=talk_in(t, [(marks(sc, 0)[1], marks(sc, 0)[1] + 1.2)]), glow=1.0))
            if ak > 0: sparkles(ctx, T, sc["start"] + marks(sc, 0)[1], 560, 800, 200)
        if s == 11:
            ak = kfrom(t, marks(sc, 0)[1] - 0.2, 0.5)
            pop(ctx, 560, 820, ak, 1.25, card("pig", T, "Oink!", talk=talk_in(t, [(marks(sc, 0)[1], marks(sc, 0)[1] + 1.2)]), glow=1.0))
            if ak > 0: sparkles(ctx, T, sc["start"] + marks(sc, 0)[1], 560, 820, 200)
            floating_hearts(ctx, T, sc["start"] + L[1]["start"] + 0.2, 560, 1250, n=5)
        else:
            cards_on = L[0]["start"] + 0.4 if s == 9 else L[1]["start"] - 0.2
            for i, nm in enumerate(names):
                x = 210 + i * 300
                k = kfrom(t, cards_on + i * 0.35, 0.5)
                if s == 10 and t < L[1]["start"] - 0.2: k = 0
                wiggle = 1 + (0.05 * math.sin(T * 2 * pi * 0.8 + i) if t > lend(sc, 1) + 0.2 else 0)
                pop(ctx, x, 995 + math.sin(T * 1.3 + i) * 6, k, 0.95 * wiggle, card(nm, T, nm))
        if s == 9:
            hm = hop_at(t, L[1]["start"], 14, 1.0)
            ra = ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4))
        elif s == 11:
            hm = hop_at(t, L[-1]["start"] + 0.1, 16, 1.4)
            ra = ramp(t, L[-1]["start"], L[-1]["start"] + 0.4)
        else:
            hm = 0.0; ra = 0.0
        matt(ctx, 150, GROUND, 0.6, T, mouth=mo, hop=hm, right=0.25 + 2.2 * ra)
        bunny(ctx, 920, GROUND, 0.46, T, hop=hm * 0.8)
    elif s == 12:
        bg_game(ctx, T)
        title(ctx, "Let's Remember!", t, GREEN)
        mk = marks(sc, 0); mk2 = marks(sc, 1)
        items = [("cow", mk[1]), ("pig", mk[2]), ("duck", mk[3]), ("sheep", mk2[0]), ("hen", mk2[1]), ("horse", mk2[2])]
        for i, (nm, m) in enumerate(items):
            x = 270 + (i % 3) * 270; y = 760 + (i // 3) * 280
            k = kfrom(t, m - 0.1, 0.5)
            nxt = items[i + 1][1] - 0.1 if i + 1 < len(items) else lend(sc, 1) + 0.3
            ps = pulse(t, m - 0.1, nxt)
            pop(ctx, x, y + math.sin(T * 1.3 + i) * 5, k, 0.95 * ps, card(nm, T, SOUNDS[nm], w=250, h=260,
                talk=talk_in(t, [(m + 0.35, min(nxt, m + 1.0))])))
        hm = hop_at(t, L[2]["start"] + 0.1, 16, L[2]["dur"] + 0.4)
        matt(ctx, 120, GROUND, 0.52, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mo, hop=hm)
        bunny(ctx, 920, GROUND, 0.46, T, hop=hm * 0.9)
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, 560, 1350, n=5)
    elif s == 13:
        bg_sunset(ctx, T)
        title(ctx, "Bye-Bye, Farm!", t, RED)
        for i, (nm, x, s_) in enumerate((("pig", 480, 0.56), ("sheep", 660, 0.52))):
            ctx.save(); ctx.rectangle(0, 0, W, 1365); ctx.clip()
            ctx.save(); ctx.translate(x, 1395 + math.sin(T * 1.5 + i) * 4); ctx.scale(s_, s_); ANIMALS[nm](ctx, T, 0.0); ctx.restore()
            ctx.restore()
        fence(ctx, 1450, x0=360, x1=820, col="#E9C08E")
        on = ramp(t, 0.2, 0.7)
        matt(ctx, 250, GROUND + 40, 0.9, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo)
        bunny(ctx, 860, GROUND + 40, 0.62, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        floating_hearts(ctx, T, sc["start"] + L[1]["start"], 560, 1250, n=5, life=3.5)
    caption(ctx, sc, t)
