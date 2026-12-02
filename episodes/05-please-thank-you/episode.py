"""Episode 5: Please and Thank You with Matt."""
from lib import *

TITLE = "Please and Thank You with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# "Your turn" questions end a scene; the answer opens the next scene in the same setting,
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi there! Today, let's learn two kind words:|please,|and thank you!"),
    (1, N, "Bunny is here to learn with us, too."),
    (2, N, "When we ask for something, we say please."),
    (2, M, "Bunny, may I have an apple, please?"),
    (2, N, "Bunny gives Matt a shiny red apple."),
    (2, M, "Mmm, it looks so yummy!"),
    (3, N, "When someone gives us something, we say thank you."),
    (3, M, "Thank you, Bunny!"),
    (3, N, "Bunny smiles. Kind words make friends happy!"),
    (3, N, "Saying thank you is a way to show we care."),
    (4, N, "Matt wants to draw a picture. Bunny has the crayons."),
    (4, M, "I would love to draw a big yellow sun!"),
    (4, N, "What can Matt say?|Can you say please?"),
    (5, M, "May I use the crayons, please?"),
    (5, N, "Yes! You said please! Great job!"),
    (5, N, "Matt draws a happy yellow sun."),
    (5, M, "Thank you, Bunny!"),
    (6, N, "Look! Bunny picks a pretty flower for Matt."),
    (6, M, "Ooh, it smells so sweet!"),
    (6, N, "What can Matt say now?|Can you say thank you?"),
    (7, M, "Thank you, Bunny! What a pretty flower!"),
    (7, N, "Wonderful! You said thank you!"),
    (7, N, "Bunny is happy, and Matt is happy, too!"),
    (8, N, "Oh! Bunny's ball rolled away. Matt brings it back."),
    (8, N, "Bunny says,|thank you, Matt!"),
    (8, M, "You're welcome, Bunny!"),
    (8, N, "When someone says thank you, we can say, you're welcome!"),
    (9, N, "At snack time, we use kind words, too."),
    (9, M, "May I have some water, please?"),
    (9, M, "Thank you, Bunny!"),
    (9, N, "Please and thank you, at snack time and every time!"),
    (10, N, "Let's play a word game!"),
    (10, N, "Here are two cards:|please,|and thank you."),
    (10, N, "When we ask for something,|which word do we say?"),
    (11, N, "Please!|We say please when we ask."),
    (11, N, "And when someone helps us,|we say,|thank you!"),
    (11, M, "I know my kind words!"),
    (12, N, "Let's remember!|Please,|thank you,|and you're welcome!"),
    (12, N, "Who will you say thank you to today?"),
    (12, M, "Kind words make everyone smile!"),
    (13, N, "Thank you for learning with Matt and Bunny!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

TEAL = "#2BA597"
PL = "#7B5FD1"     # please (purple)
TY = "#E0742A"     # thank you (orange)
YW = "#3FA35A"     # you're welcome (green)
YT = "#D9517C"     # your turn (pink)

MX, MS = 185, 0.85     # Matt's usual place and size
BX, BS = 880, 0.78     # Bunny's usual place and size

def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

def lend(sc, li):
    l = sc["lines"][li]; return l["start"] + l["dur"]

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

def glow(ctx, x, y, r, col, t, a, b):
    if not (a <= t < b): return
    k = ramp(t, a, a + 0.4) * (1 - ramp(t, b - 0.3, b))
    for rr, al in ((1.35, 0.14), (1.15, 0.2)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(2 * pi * (t - a))), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col, al * k)); ctx.fill()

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

def hop_at(t, t0, amp=18, dur=1.6):
    if t < t0 or t > t0 + dur: return 0.0
    return abs(math.sin((t - t0) * pi / 0.5)) * amp * (1 - ramp(t, t0 + dur - 0.3, t0 + dur))

def matt_hand(x, s, T, ang, hop=0.0):
    """Where Matt's right hand (viewer's right) is for arm angle `ang`."""
    bob = math.sin(T * 2.2) * 4
    return x + (78 + math.sin(ang) * 150) * s, GROUND - hop + (-310 + bob + math.cos(ang) * 150) * s

def bunny_paw(x, s, T, w, hop=0.0):
    """Paw of Bunny's raised arm when drawn with flip=True (arm reaches toward Matt)."""
    bob = math.sin(T * 2.2 + 1.3) * 4
    return x - (78 + 78 * math.sin(w)) * s, GROUND - hop + (-185 + bob + 78 * math.cos(w)) * s

def arc_path(p, a, b, lift=130):
    p = ease(p)
    return a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p - lift * math.sin(p * pi)

def bub(ctx, x, y, label, t, a, b, tail=-1, color="#FFFFFF", tcol="#3A3348"):
    """Speech bubble shown from a to b with a soft fade."""
    if t < a or t > b + 0.4: return
    k = ramp(t, a, a + 0.5); out = 1 - ramp(t, b, b + 0.4)
    ctx.push_group(); bubble(ctx, x, y, label, k, tail, color, tcol); ctx.pop_group_to_source(); ctx.paint_with_alpha(out)

def title2(ctx, t, a_label, a_col, b_label, b_col, t_switch):
    if t < t_switch:
        ctx.push_group(); title(ctx, a_label, t, a_col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, t_switch - 0.4, t_switch))
    else:
        title(ctx, b_label, t - t_switch + 0.1, b_col)

def poly(ctx, pts):
    ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.close_path()

def shine(ctx, x, y, rx, ry):
    ellipse(ctx, x, y, rx, ry, 0.5); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()

# ---------------- props (drawn around the origin) ----------------
def apple(ctx, r=46):
    ctx.new_path(); ctx.move_to(0, -r * 0.7)
    ctx.curve_to(r * 0.6, -r * 1.15, r * 1.25, -r * 0.6, r * 1.05, r * 0.2)
    ctx.curve_to(r * 0.9, r * 0.9, r * 0.35, r * 1.05, 0, r * 0.9)
    ctx.curve_to(-r * 0.35, r * 1.05, -r * 0.9, r * 0.9, -r * 1.05, r * 0.2)
    ctx.curve_to(-r * 1.25, -r * 0.6, -r * 0.6, -r * 1.15, 0, -r * 0.7); ctx.close_path()
    fs(ctx, "#E8504A", lw=5)
    shine(ctx, -r * 0.45, -r * 0.3, r * 0.14, r * 0.26)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -r * 0.7); ctx.line_to(r * 0.08, -r * 1.15)
    ctx.set_source_rgba(*hexc("#7A4A2A")); ctx.set_line_width(r * 0.14); ctx.stroke()
    ellipse(ctx, r * 0.35, -r * 1.05, r * 0.3, r * 0.14, -0.4); fs(ctx, "#6CC25C", lw=3)

def basket(ctx):
    for i, (x, y) in enumerate(((-45, -42), (0, -58), (45, -42))):
        ctx.save(); ctx.translate(x, y); apple(ctx, 34); ctx.restore()
    ctx.new_path(); ctx.move_to(-95, -40); ctx.line_to(95, -40); ctx.line_to(75, 45); ctx.line_to(-75, 45); ctx.close_path()
    fs(ctx, "#C98B55", lw=5)
    ctx.set_source_rgba(*hexc("#A86F42", 0.7)); ctx.set_line_width(5)
    for y in (-15, 12):
        ctx.new_path(); ctx.move_to(-88 + (y + 40) * 0.2, y); ctx.line_to(88 - (y + 40) * 0.2, y); ctx.stroke()

CRAYONS = ("#E8504A", "#3D8BD9", "#F7C531", "#5CBF6A")
def crayon(ctx, col, ln=110):
    rrect(ctx, -14, -ln / 2, 28, ln, 8); fs(ctx, col, lw=4)
    poly(ctx, [(-14, -ln / 2 + 4), (0, -ln / 2 - 30), (14, -ln / 2 + 4)]); fs(ctx, col, lw=4)
    ctx.rectangle(-14, -ln / 2 + 22, 28, 12); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()

def crayon_box(ctx):
    for i, c in enumerate(CRAYONS):
        ctx.save(); ctx.translate(-48 + i * 32, -78); crayon(ctx, c, 90); ctx.restore()
    rrect(ctx, -80, -70, 160, 110, 14); fs(ctx, "#4AA3DF", lw=5)
    star(ctx, 0, -15, 26); fs(ctx, "#FFE066", "#C98A00", 3)

def flower(ctx, col="#FF9EC0", s=1.0):
    ctx.save(); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(6, 40, -6, 80, 0, 120)
    ctx.set_source_rgba(*hexc("#4FA64A")); ctx.set_line_width(10); ctx.stroke()
    ellipse(ctx, 18, 70, 22, 10, -0.5); fs(ctx, "#6CC25C", lw=3)
    for k in range(6):
        a = k * pi / 3
        ellipse(ctx, 28 * math.cos(a), 28 * math.sin(a), 22, 16, a); fs(ctx, col, lw=4)
    ctx.new_path(); ctx.arc(0, 0, 17, 0, 2 * pi); fs(ctx, "#FFD45A", lw=4)
    ctx.restore()

def cup(ctx, col="#5DB8F0"):
    ctx.new_path(); ctx.move_to(-38, -50); ctx.line_to(38, -50); ctx.line_to(30, 40); ctx.line_to(-30, 40); ctx.close_path()
    fs(ctx, col, lw=5)
    ctx.new_path(); ctx.move_to(-33, -32); ctx.line_to(33, -32); ctx.line_to(30, -20); ctx.line_to(-30, -20); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    ellipse(ctx, 0, -50, 38, 9); ctx.set_source_rgba(*hexc("#CFEFFF")); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#4A3B35", 0.55)); ctx.set_line_width(4); ctx.stroke()

def cookie(ctx, r=40):
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); fs(ctx, "#E2B072", lw=4)
    for x, y in ((-0.4, -0.35), (0.3, -0.45), (-0.45, 0.25), (0.15, 0.1), (0.45, 0.35)):
        ellipse(ctx, x * r, y * r, r * 0.11, r * 0.09); ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.fill()

def smile_icon(ctx, col, r=30):
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); fs(ctx, "#FFE066", "#C98A00", 4)
    for ex in (-r * 0.35, r * 0.35):
        ellipse(ctx, ex, -r * 0.18, r * 0.1, r * 0.16); ctx.set_source_rgba(*hexc("#4A3B35")); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(0, r * 0.05, r * 0.5, pi * 0.2, pi * 0.8)
    ctx.set_source_rgba(*hexc("#4A3B35")); ctx.set_line_width(4); ctx.stroke()

def icon(ctx, kind, col):
    if kind == "star": star(ctx, 0, 0, 38, 0); fs(ctx, "#FFE066", "#C98A00", 4)
    elif kind == "heart": heart(ctx, 0, 0, 34); fs(ctx, "#FF8FA8", "#C9566E", 4)
    else: smile_icon(ctx, col)

def fit_text(ctx, s, x, y, size, maxw, col):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    if w > maxw: size = size * maxw / w
    text(ctx, s, x, y, size, col)

def card(words, col, kind, w=300, h=230):
    def d(ctx):
        rrect(ctx, -w / 2, -h / 2, w, h, 36); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.stroke()
        ctx.save(); ctx.translate(0, -h / 2 + 62); icon(ctx, kind, col); ctx.restore()
        if len(words) == 1:
            fit_text(ctx, words[0], 0, h / 2 - 50, 58, w - 40, col)
        else:
            fit_text(ctx, words[0], 0, h / 2 - 82, 46, w - 40, col)
            fit_text(ctx, words[1], 0, h / 2 - 32, 46, w - 40, col)
    return d

PLEASE = (["please"], PL, "star")
THANKS = (["thank you"], TY, "heart")
WELCOME = (["you're", "welcome"], YW, "smile")

# ---------------- settings ----------------
def table(ctx, x0=360, x1=760, y=1300):
    for lx in (x0 + 30, x1 - 56):
        rrect(ctx, lx, y + 20, 26, 1500 - y - 20, 8); fs(ctx, "#A86F42")
    rrect(ctx, x0, y, x1 - x0, 34, 14); fs(ctx, "#C98B55")

def easel(ctx, cx=640, cy=815, w=320, h=260):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    rrect(ctx, cx - w / 2 - 14, cy - h / 2 - 14, w + 28, h + 28, 18); fs(ctx, "#C98B55")
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 10); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    for tx in (cx - w / 2 + 20, cx + w / 2 - 20):
        ctx.save(); ctx.translate(tx, cy - h / 2 - 4); ctx.rotate(0.6 if tx < cx else -0.6)
        ctx.rectangle(-22, -9, 44, 18); ctx.set_source_rgba(*hexc("#FFE9A8", 0.9)); ctx.fill(); ctx.restore()

def sun_drawing(ctx, cx, cy, p_circle, p_rays, p_fill, p_grass, T):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    r = 62
    if p_fill > 0:
        ctx.new_path(); ctx.arc(cx, cy - 20, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE066", p_fill)); ctx.fill()
    if p_circle > 0:
        ctx.new_path(); ctx.arc(cx, cy - 20, r, -pi / 2, -pi / 2 + 2 * pi * p_circle)
        ctx.set_source_rgba(*hexc("#F2B705")); ctx.set_line_width(10); ctx.stroke()
    for i in range(8):
        k = ramp(p_rays, i / 8, (i + 1) / 8)
        if k <= 0: continue
        a = i * pi / 4
        x0, y0 = cx + (r + 14) * math.cos(a), cy - 20 + (r + 14) * math.sin(a)
        x1, y1 = cx + (r + 14 + 28 * k) * math.cos(a), cy - 20 + (r + 14 + 28 * k) * math.sin(a)
        ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1, y1)
        ctx.set_source_rgba(*hexc("#F2B705")); ctx.set_line_width(9); ctx.stroke()
    if p_fill > 0.5:
        a = ramp(p_fill, 0.5, 1)
        for ex in (-20, 20):
            ellipse(ctx, cx + ex, cy - 30, 6, 9); ctx.set_source_rgba(*hexc("#4A3B35", a)); ctx.fill()
        ctx.new_path(); ctx.arc(cx, cy - 18, 24, pi * 0.2, pi * 0.8)
        ctx.set_source_rgba(*hexc("#4A3B35", a)); ctx.set_line_width(5); ctx.stroke()
    if p_grass > 0:
        ctx.new_path(); ctx.move_to(cx - 140, cy + 112)
        n = 12
        for i in range(int(n * p_grass) + 1):
            x = cx - 140 + i * 280 / n
            ctx.line_to(x, cy + 112 - (16 if i % 2 else 0))
        ctx.set_source_rgba(*hexc("#5CBF6A")); ctx.set_line_width(8); ctx.stroke()

def garden(ctx, T, k=1.0):
    if k <= 0: return
    ctx.push_group()
    for x, y, c, s in ((660, 1440, "#FF9EC0", 0.8), (735, 1470, "#FFD45A", 0.7), (620, 1490, "#B9A2F0", 0.65),
                       (300, 1480, "#FFB27A", 0.6), (980, 1470, "#9FD8FF", 0.65)):
        ctx.save(); ctx.translate(x, y - 120 * s + math.sin(T * 1.2 + x) * 2); flower(ctx, c, s); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k)

def tree(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -24, -220, 48, 220, 14); fs(ctx, "#A86F42")
    for dx, dy, r in ((0, -300, 110), (-85, -240, 80), (85, -240, 80), (0, -210, 90)):
        ctx.new_path(); ctx.arc(dx, dy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#6DBE6A")); ctx.fill()
    for dx, dy in ((-40, -320), (50, -280), (-70, -230), (30, -210)):
        ctx.new_path(); ctx.arc(dx, dy, 13, 0, 2 * pi); ctx.set_source_rgba(*hexc("#E8504A")); ctx.fill()
    ctx.restore()

def blanket(ctx):
    ctx.save()
    poly(ctx, [(120, 1420), (960, 1420), (1040, 1600), (40, 1600)])
    ctx.set_source_rgba(*hexc("#F6C7CF")); ctx.fill_preserve(); ctx.clip()
    ctx.set_source_rgba(1, 1, 1, 0.55)
    for i in range(12):
        x = 40 + i * 90
        poly(ctx, [(x + 40 - (i * 4), 1420), (x + 75 - (i * 4), 1420), (x + 60, 1600), (x + 20, 1600)]); ctx.fill()
    for y in (1450, 1520):
        ctx.rectangle(0, y, 1080, 28); ctx.fill()
    ctx.restore()

def rug(ctx, col="#F6D7C3"):
    ellipse(ctx, 540, 1490, 420, 55); ctx.set_source_rgba(*hexc(col, 0.9)); ctx.fill()
    ellipse(ctx, 540, 1490, 380, 42); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(5); ctx.stroke()

def draw_at(ctx, x, y, f, s=1.0, alpha=1.0):
    if alpha <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group(); f(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha); ctx.restore()

# ---------------- scenes ----------------
HOLD = 1.25   # Matt's arm angle when holding something out in front

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    background(ctx, T)
    s = sc["scene"]; L = sc["lines"]
    D = sc["dur"]
    mo = mouth_at(sc, t)
    if s == 1:
        title(ctx, "Please & Thank You", t, TEAL)
        mk = marks(sc, 1)
        pop(ctx, 300, 760 + math.sin(T * 1.4) * 8, kfrom(t, mk[1] - 0.1, 0.5), 0.95, card(*PLEASE))
        pop(ctx, 680, 760 + math.sin(T * 1.4 + 1) * 8, kfrom(t, mk[2] - 0.1, 0.5), 0.95, card(*THANKS))
        on = ramp(t, 1.0, 1.5) * (1 - ramp(t, L[1]["start"] + 1.5, L[1]["start"] + 2.0))
        matt(ctx, 380, GROUND, 0.95, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo)
        bk = kfrom(t, L[1]["start"] + 1.0, 0.8)
        if bk > 0:
            ctx.push_group()
            bunny(ctx, 820, GROUND, 0.8, T, wave=(1.2 + 0.3 * math.sin(T * 2 * pi * 0.8)) if t > L[2]["start"] else None)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(bk)
    elif s == 2:
        title(ctx, "Please", t, PL)
        tree(ctx, 900, 1330, 0.9)
        ck = kfrom(t, L[0]["start"] + 1.0, 0.6) * (1 - ramp(t, L[1]["start"] - 0.3, L[1]["start"] + 0.2))
        pop(ctx, 540, 780 + math.sin(T * 1.3) * 6, ck, 1.05, card(*PLEASE))
        bub(ctx, 340, 860, "please?", t, L[1]["start"] + 0.3, L[2]["start"] + 0.3)
        draw_at(ctx, 700, 1450, basket, 0.95)
        g0 = L[2]["start"] + 0.2
        gw = ramp(t, g0, g0 + 0.5)
        give = ramp(t, g0 + 0.5, g0 + 2.0)
        mr = HOLD * ramp(t, g0 + 0.6, g0 + 1.3)
        matt(ctx, MX, GROUND, MS, T, right=0.25 + (mr - 0.25 if mr > 0.25 else 0), mouth=mo)
        bw = 0.6 + 0.7 * gw * (1 - ramp(t, g0 + 2.0, g0 + 2.6))
        bunny(ctx, BX, GROUND, BS, T, wave=bw if gw > 0 else None, flip=True)
        if gw > 0:
            p0 = bunny_paw(BX, BS, T, bw); p1 = matt_hand(MX, MS, T, max(0.25, mr))
            x, y = arc_path(give, p0, (p1[0], p1[1] - 30))
            draw_at(ctx, x, y, apple, 0.85)
            sparkles(ctx, T, sc["start"] + g0 + 2.0, p1[0], p1[1] - 40, 70, n=5, life=1.6)
    elif s == 3:
        title(ctx, "Thank You", t, TY)
        tree(ctx, 900, 1330, 0.9)
        draw_at(ctx, 700, 1450, basket, 0.95)
        ck = kfrom(t, L[0]["start"] + 1.4, 0.6) * (1 - ramp(t, L[1]["start"] - 0.3, L[1]["start"] + 0.2))
        pop(ctx, 540, 780 + math.sin(T * 1.3) * 6, ck, 1.05, card(*THANKS))
        bub(ctx, 360, 860, "thank you!", t, L[1]["start"] + 0.2, L[2]["start"] + 1.0)
        hb = hop_at(t, L[2]["start"] + 0.2, 16, 1.6)
        matt(ctx, MX, GROUND, MS, T, right=HOLD, mouth=mo)
        hx, hy = matt_hand(MX, MS, T, HOLD)
        draw_at(ctx, hx, hy - 30, apple, 0.85)
        bunny(ctx, BX, GROUND, BS, T, hop=hb, wave=(1.3 + 0.2 * math.sin(T * 5)) if hb > 0 else None)
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.3, 600, 1120, n=5)
    elif s in (4, 5):
        if s == 4:
            title2(ctx, t, "Drawing Time", TEAL, "Your Turn!", YT, L[2]["start"])
        else:
            title(ctx, "Please!", t, PL)
        rug(ctx, "#D6E6F7")
        easel(ctx)
        table(ctx)
        if s == 4:
            bx = 660
            wait = (lend(sc, 2) + 0.2, D + 1)
            glow(ctx, bx, 1240, 110, "#FFFFFF", t, *wait)
            draw_at(ctx, bx, 1290, crayon_box, pulse(t, *wait))
            matt(ctx, MX, GROUND, MS, T, mouth=mo, look=0.4 * ramp(t, L[0]["start"] + 1.5, L[0]["start"] + 2.2))
            bunny(ctx, BX, GROUND, BS, T)
            qk = kfrom(t, marks(sc, 2)[1], 0.5)
            if qk > 0:
                ctx.save(); ctx.translate(330, 880); ps = pulse(t, *wait); ctx.scale(ps, ps)
                bubble(ctx, 0, 0, "?", qk); ctx.restore()
        else:
            sparkles(ctx, T, sc["start"] + L[1]["start"] + 0.2, 560, 1130, 120)
            mv = ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 1.4)
            bx = 660 - 200 * mv
            draw_at(ctx, bx, 1290, crayon_box, 1.0)
            # yellow crayon floats up and draws the sun
            d0 = L[2]["start"]; d1 = lend(sc, 2) + 0.3
            pc = ramp(t, d0, d0 + 1.2); pr = ramp(t, d0 + 1.2, d0 + 2.2); pf = ramp(t, d1 - 0.3, d1 + 0.5)
            pg = ramp(t, d1 + 0.3, d1 + 1.4)
            cx, cy = 640, 815
            sun_drawing(ctx, cx, cy, pc, pr, pf, pg, T)
            fly = ramp(t, d0 - 0.9, d0)
            back = ramp(t, lend(sc, 3) - 0.2, lend(sc, 3) + 0.6)
            if fly > 0 and back < 1:
                if pc < 1:
                    a = -pi / 2 + 2 * pi * pc; tip = (cx + 62 * math.cos(a), cy - 20 + 62 * math.sin(a))
                elif pr < 1:
                    a = pr * 2 * pi; tip = (cx + 96 * math.cos(a), cy - 20 + 96 * math.sin(a))
                elif pg < 1 and pg > 0:
                    tip = (cx - 140 + 280 * pg, cy + 108)
                else:
                    tip = (cx + 90, cy + 60)
                start = (bx - 16, 1200)
                x, y = arc_path(fly, start, tip, 60)
                ctx.save(); ctx.translate(x + 22, y - 48); ctx.rotate(0.45)
                ctx.push_group(); crayon(ctx, "#F7C531", 100); ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - back); ctx.restore()
            hb = hop_at(t, L[1]["start"] + 0.1, 16, 1.4)
            matt(ctx, MX, GROUND, MS, T, mouth=mo, hop=hb, look=0.4 * ramp(t, d0, d0 + 0.5))
            bw = 1.3 + 0.2 * math.sin(T * 4) if t > L[3]["start"] + 0.2 else None
            bunny(ctx, BX, GROUND, BS, T, hop=hb * 0.9, wave=bw)
            bub(ctx, 300, 870, "please?", t, L[0]["start"] + 0.2, L[1]["start"] + 0.6)
            bub(ctx, 290, 870, "thank you!", t, L[3]["start"] + 0.1, D)
            floating_hearts(ctx, T, sc["start"] + L[3]["start"] + 0.3, 600, 1150, n=5)
    elif s in (6, 7):
        if s == 6:
            title2(ctx, t, "A Pretty Flower", "#D9558E", "Your Turn!", YT, L[2]["start"])
        else:
            title(ctx, "Thank You!", t, TY)
        tree(ctx, 860, 1300, 0.8)
        garden(ctx, T)
        if s == 6:
            g0 = L[0]["start"] + 0.8
            gw = ramp(t, g0, g0 + 0.5)
            give = ramp(t, g0 + 0.6, g0 + 2.2)
            mr = HOLD * ramp(t, g0 + 0.8, g0 + 1.5)
            matt(ctx, MX, GROUND, MS, T, right=max(0.25, mr), mouth=mo)
            bw = 0.6 + 0.7 * gw * (1 - ramp(t, g0 + 2.2, g0 + 2.8))
            bunny(ctx, BX, GROUND, BS, T, wave=bw if gw > 0 else None, flip=True)
            p0 = bunny_paw(BX, BS, T, bw); p1 = matt_hand(MX, MS, T, max(0.25, mr))
            if gw > 0:
                x, y = arc_path(give, p0, (p1[0], p1[1] - 55))
            else:
                x, y = p0[0] + 10, p0[1] - 55
            wait = (lend(sc, 2) + 0.2, D + 1)
            glow(ctx, x, y, 75, "#FFE3EE", t, *wait)
            draw_at(ctx, x, y, lambda c: flower(c, "#FF9EC0", 0.8), pulse(t, *wait), alpha=ramp(t, g0 - 0.6, g0))
            qk = kfrom(t, marks(sc, 2)[1], 0.5)
            if qk > 0:
                ctx.save(); ctx.translate(330, 880); ps = pulse(t, *wait); ctx.scale(ps, ps)
                bubble(ctx, 0, 0, "?", qk); ctx.restore()
        else:
            bub(ctx, 360, 880, "thank you!", t, L[0]["start"] + 0.1, L[1]["start"] + 0.8)
            hb = hop_at(t, L[1]["start"] + 0.1, 16, 1.6)
            matt(ctx, MX, GROUND, MS, T, right=HOLD, mouth=mo, hop=hb)
            hx, hy = matt_hand(MX, MS, T, HOLD, hb)
            draw_at(ctx, hx, hy - 55, lambda c: flower(c, "#FF9EC0", 0.8))
            bunny(ctx, BX, GROUND, BS, T, hop=hb * 0.9, wave=(1.3 + 0.2 * math.sin(T * 4)) if hb > 0 else None)
            sparkles(ctx, T, sc["start"] + L[1]["start"] + 0.2, 540, 950, 140)
            floating_hearts(ctx, T, sc["start"] + L[0]["start"] + 0.6, 560, 1150, n=5)
    elif s == 8:
        title2(ctx, t, "Bunny's Ball", "#3D8BD9", "You're Welcome", YW, L[2]["start"] - 0.2)
        rug(ctx, "#E6F2D6")
        # ball rolls away, Matt picks it up and hands it back
        r0, r1 = L[0]["start"] + 0.3, L[0]["start"] + 2.0
        pick = (r1 + 0.3, r1 + 0.9)
        g0 = r1 + 1.3; g1 = g0 + 1.4
        mr = HOLD * ramp(t, pick[0], pick[1]) if t < g1 else HOLD * (1 - ramp(t, g1 + 0.2, g1 + 0.8))
        hb = hop_at(t, L[2]["start"] + 0.2, 14, 1.4)
        matt(ctx, MX, GROUND, MS, T, right=max(0.25, mr), mouth=mo, hop=hb)
        bw_on = ramp(t, g0 - 0.4, g0) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.6))
        bw = 0.6 + 0.7 * bw_on
        bunny(ctx, BX, GROUND, BS, T, wave=bw if t > g0 - 0.4 else None, flip=True, hop=hb * 0.8)
        ground_y = 1442
        if t < pick[0]:
            p = ease(ramp(t, r0, r1)); x = 760 - 380 * p
            ball(ctx, x, ground_y, 52, -(760 - x) / 52)
        elif t < g0:
            p = ramp(t, pick[0], pick[1]); hx, hy = matt_hand(MX, MS, T, max(0.25, mr))
            x = 380 + (hx - 380) * ease(p); y = ground_y + (hy - 40 - ground_y) * ease(p)
            ball(ctx, x, y, 52, -380 / 52)
        else:
            p = ramp(t, g0, g1)
            hx, hy = matt_hand(MX, MS, T, HOLD); bx, by = bunny_paw(BX, BS, T, bw, hb * 0.8)
            x, y = arc_path(p, (hx, hy - 40), (bx, by - 40), 160)
            ball(ctx, x, y, 52, -380 / 52 - p * 3)
            if p >= 1:
                sparkles(ctx, T, sc["start"] + g1, bx, by - 40, 70, n=5, life=1.6)
        bub(ctx, 700, 1000, "thank you!", t, marks(sc, 1)[1] - 0.1, L[2]["start"] + 0.2, tail=1)
        bub(ctx, 370, 880, "you're welcome!", t, L[2]["start"] + 0.1, L[3]["start"] + 0.2)
        pop(ctx, 540, 760 + math.sin(T * 1.3) * 6, kfrom(t, L[3]["start"] + 0.6, 0.5), 0.9, card(*WELCOME))
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.4, 560, 1150, n=5)
    elif s == 9:
        title(ctx, "Snack Time", t, "#E8504A")
        blanket(ctx)
        draw_at(ctx, 540, 1470, lambda c: (cookie(c, 34), c.translate(70, 6), cookie(c, 30)), 1.0)
        g0 = L[1]["start"] + 0.4
        gw = ramp(t, g0, g0 + 0.5)
        give = ramp(t, g0 + 0.6, g0 + 2.0)
        mr = HOLD * ramp(t, g0 + 0.8, g0 + 1.5)
        hb = hop_at(t, L[3]["start"] + 0.2, 14, 1.6)
        matt(ctx, MX, GROUND, MS, T, right=max(0.25, mr), mouth=mo, hop=hb)
        bw = 0.6 + 0.7 * gw * (1 - ramp(t, g0 + 2.0, g0 + 2.6))
        bunny(ctx, BX, GROUND, BS, T, wave=bw if gw > 0 else None, flip=True, hop=hb * 0.8)
        p0 = bunny_paw(BX, BS, T, bw); p1 = matt_hand(MX, MS, T, max(0.25, mr), hb)
        if gw > 0:
            x, y = arc_path(give, p0, (p1[0], p1[1] - 40), 90)
        else:
            x, y = 720, 1430
        draw_at(ctx, x, y, cup)
        bub(ctx, 340, 880, "please?", t, L[1]["start"] + 0.2, L[2]["start"] - 0.1)
        bub(ctx, 360, 880, "thank you!", t, L[2]["start"] + 0.1, L[3]["start"] + 0.6)
        if t > L[3]["start"]:
            pop(ctx, 330, 760, kfrom(t, L[3]["start"] + 0.2, 0.5), 0.8, card(*PLEASE))
            pop(ctx, 710, 760, kfrom(t, L[3]["start"] + 1.0, 0.5), 0.8, card(*THANKS))
    elif s in (10, 11):
        title(ctx, "Kind Word Game", t, TEAL)
        rug(ctx)
        cards = ((300, PLEASE), (720, THANKS))
        if s == 10:
            mk = marks(sc, 1)
            wait = (lend(sc, 2) + 0.2, D + 1)
            for i, (x, c) in enumerate(cards):
                ps = 1 + (pulse(t, *wait) - 1) * (1 if i == 0 else -1)
                pop(ctx, x, 800 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i + 1] - 0.1, 0.5), ps, card(*c))
            qk = kfrom(t, marks(sc, 2)[1], 0.5)
            if qk > 0:
                ctx.save(); ctx.translate(540, 1080); ps = pulse(t, *wait); ctx.scale(ps, ps)
                bubble(ctx, 0, 0, "?", qk); ctx.restore()
            matt(ctx, MX, GROUND, MS, T, mouth=mo)
            bunny(ctx, BX, GROUND, BS, T)
        else:
            m1 = marks(sc, 1)
            for i, (x, c) in enumerate(cards):
                on = (0, L[1]["start"]) if i == 0 else (m1[2] - 0.1, D + 1)
                glow(ctx, x, 800, 150, c[1], t, *on)
                ps = pulse(t, *on) if on[0] <= t < on[1] else 0.92
                pop(ctx, x, 800 + math.sin(T * 1.3 + i) * 6, 1, ps, card(*c))
            sparkles(ctx, T, sc["start"] + 0.3, 300, 800, 150)
            sparkles(ctx, T, sc["start"] + m1[2], 720, 800, 150)
            hb = hop_at(t, L[2]["start"] + 0.1, 20, L[2]["dur"] + 0.3)
            matt(ctx, MX, GROUND, MS, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mo, hop=hb)
            bunny(ctx, BX, GROUND, BS, T, hop=hb * 0.9, wave=(1.3 if hb > 0 else None))
            floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.3, 540, 1100, n=5)
    elif s == 12:
        title(ctx, "Let's Remember!", t, TEAL)
        mk = marks(sc, 0)
        for i, (c, x) in enumerate(((PLEASE, 200), (THANKS, 510), (WELCOME, 820))):
            pop(ctx, x, 800 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i + 1] - 0.1, 0.5), 0.92, card(*c, w=280, h=240))
        hm = hop_at(t, L[2]["start"] + 0.1, 16, L[2]["dur"])
        matt(ctx, 380, GROUND, 0.8, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mo, hop=hm)
        bunny(ctx, 720, GROUND, 0.8, T, hop=hm * 0.9)
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.3, 550, 1000, n=5)
    elif s == 13:
        title(ctx, "See You Next Time!", t, "#F08A3C")
        for i in range(12):
            p = ((T * 0.12 + i / 12) % 1)
            x = 80 + (i * 83) % 860 + math.sin(T + i) * 20
            y = 660 + p * 620
            a = 0.85 * math.sin(p * pi)
            if i % 2:
                heart(ctx, x, y, 20); ctx.set_source_rgba(*hexc(("#FF8FA8", "#FFB3C6")[i % 4 // 2], a)); ctx.fill()
            else:
                star(ctx, x, y, 22, T * 0.4 + i); ctx.set_source_rgba(*hexc(("#FFD45A", "#9FD8FF")[i % 4 // 2], a)); ctx.fill()
        on = ramp(t, 0.2, 0.7)
        matt(ctx, 430, GROUND, 1.0, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo)
        bunny(ctx, 800, GROUND, 0.85, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
    caption(ctx, sc, t)
