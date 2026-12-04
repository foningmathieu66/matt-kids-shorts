"""Episodio 12 (español): Frutas Saludables con Matt — una lección con ejemplos en una cocina soleada."""
from lib import *

# Spanish: Matt's voice is em_alex, so move his mouth for that voice
ENV = {}
def mouth_at(sc, t):
    for l in sc["lines"]:
        if l["voice"] != M: continue
        if l["start"] <= t <= l["end"]:
            if l["file"] not in ENV:
                a, sr = sf.read(os.path.join(WORK, l["file"]))
                hop = sr // FPS
                e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
                ENV[l["file"]] = np.clip(e / (np.percentile(e, 90) + 1e-6), 0, 1)
            e = ENV[l["file"]]; i = int((t - l["start"]) * FPS)
            return float(e[min(i, len(e) - 1)])
    return 0.0

TITLE = "Frutas Saludables con Matt"
LANG = "es"
N, M = "ef_dora", "em_alex"   # narrator, Matt (Spanish)
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Same scenes, line count and "|" pieces as the English episode 12.
LINES = [
    (1, N, "¡Hola, amigos! Este es Matt."),
    (1, M, "¡Hola! ¡Hoy vamos a aprender sobre las frutas saludables!"),
    (1, N, "¡Y aquí viene Bunny!"),
    (2, N, "¡Miren!|¡Un tazón grande de frutas!"),
    (2, M, "Las frutas son ricas,|¡y nos ayudan a crecer fuertes!"),
    (2, N, "Vamos a conocerlas,|una por una."),
    (3, N, "Esta es una manzana.|Es roja,|redonda,|¡y crujiente!"),
    (3, M, "¡Vamos a ver adentro!|¡Pop!"),
    (3, N, "¡Miren! Una estrellita de semillas."),
    (4, N, "Este es un plátano.|Es amarillo,|largo,|y suave por dentro."),
    (4, M, "Primero, lo pelamos.|¡Pela,|pela,|pela!"),
    (5, N, "Aquí hay una fruta redonda.|¡Su nombre es igual a su color!"),
    (5, M, "¿Qué fruta es esta?"),
    (6, N, "A ver.|¡Una naranja!|¡Muy bien!"),
    (6, N, "Las naranjas son dulces|y jugosas."),
    (6, M, "¡A exprimir!|¡Mmm, jugo de naranja!"),
    (7, N, "Estas son fresas.|Son pequeñas,|rojas,|y dulces."),
    (7, N, "¿Puedes ver las semillitas?"),
    (7, M, "¡Me encantan las fresas!"),
    (8, N, "Las uvas crecen en racimos.|¡Vamos a contarlas con Matt!"),
    (8, M, "Una,|dos,|tres,|cuatro,|¡cinco uvas!"),
    (8, N, "¡Muy bien contado!"),
    (9, N, "Aquí hay una fruta grande.|Es verde por fuera."),
    (9, M, "¿De qué color es por dentro?"),
    (10, N, "A ver.|¡Roja, con semillitas negras!"),
    (10, M, "¡Es una sandía!|¡Muy jugosa!"),
    (10, N, "¡Muy bien, amigos!"),
    (11, N, "¡Ahora, hagamos un plato de frutas!"),
    (11, N, "Manzana roja.|Plátano amarillo.|Naranja en gajos.|Uvas moradas."),
    (11, M, "¡Un arcoíris de frutas!|¡Qué rico!"),
    (12, N, "¡Vamos a recordar!|Las frutas nos ayudan a crecer sanos y fuertes."),
    (12, N, "Manzana.|Plátano.|Naranja.|Fresa.|Uvas.|Sandía."),
    (12, M, "¿Qué fruta te gusta más?"),
    (13, N, "Lava tu fruta,|¡y disfruta una rica merienda!"),
    (13, M, "¡Sigue aprendiendo, y recuerda ser amable! ¡Hasta la próxima!"),
]

# on-screen words
TXT = dict(
    title="¡Frutas Saludables!", bowl_t="Un Tazón de Frutas", yummy="¡ricas!", strong="¡fuertes!",
    apple_t="Manzana", apple_w=["roja", "redonda", "¡crujiente!"], pop="¡pop!", star="¡estrella de semillas!",
    banana_t="Plátano", banana_w=["amarillo", "largo", "suave"], peel="¡pela!",
    guess_t="¿Qué Fruta Es?", yourturn="¡Tu Turno!", same="¡su nombre es su color!",
    orange_t="¡Naranja!", orange="¡naranja!", orange_w=["dulces", "jugosas"], juice="¡jugo de naranja!", great="¡Muy bien!",
    straw_t="Fresas", straw_w=["pequeñas", "rojas", "dulces"], seeds="¡semillitas!",
    grapes_t="Uvas", count=["1", "2", "3", "4", "5"], great_count="¡Muy bien contado!",
    melon_q="Una Fruta Grande", green="verde por fuera", inside="¿por dentro?",
    melon_t="¡Sandía!", red="¡roja!", seeds2="semillas negras", melon="¡sandía!",
    plate_t="Un Plato de Frutas", plate_w=["rojo", "amarillo", "naranja", "morado"], rainbow="¡Un arcoíris de frutas!", yum="¡Qué rico!",
    rem_t="¡Vamos a Recordar!", healthy="¡Sanos y fuertes!",
    cards=["Manzana", "Plátano", "Naranja", "Fresa", "Uvas", "Sandía"],
    wash_t="¡Lava tu Fruta!", bye_t="¡Adiós, Amigos!",
)

RED = "#D9534A"
BLUE = "#3D8BD9"
YEL = "#E3A21A"
GREEN = "#3FA34D"
PINK = "#D9517C"
ORNG = "#E0742A"
GOLD = "#E8A317"
PURP = "#8E6BD1"
TEAL = "#1E9C8F"
YT = "#D9517C"      # your turn

# ---------------- small helpers ----------------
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

def lerp(a, b, p):
    return a + (b - a) * p

def fly(t, t0, d, a, b, lift=140):
    p = ease((t - t0) / d) if d > 0 else 1.0
    if t < t0: p = 0.0
    return a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p - lift * math.sin(p * pi), p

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

def fade_in(ctx, k, f):
    if k <= 0: return
    ctx.push_group(); f(); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k))

def dim(ctx, a=0.35):
    ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()

# ---------------- the kitchen ----------------
def kwindow(ctx, T, warm=False):
    x, y, w, h = 90, 690, 260, 270
    rrect(ctx, x - 14, y - 14, w + 28, h + 28, 24); fs(ctx, "#FFFFFF", "#9C7A5A", 5)
    ctx.save(); rrect(ctx, x, y, w, h, 14); ctx.clip()
    g = cairo.LinearGradient(0, y, 0, y + h)
    if warm:
        g.add_color_stop_rgb(0, *hexc("#F6A98B")[:3]); g.add_color_stop_rgb(1, *hexc("#FFE0B0")[:3])
    else:
        g.add_color_stop_rgb(0, *hexc("#8FD0F7")[:3]); g.add_color_stop_rgb(1, *hexc("#E4F6FF")[:3])
    ctx.set_source(g); ctx.paint()
    ctx.new_path(); ctx.arc(x + 70, y + (190 if warm else 75), 38, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFB86A" if warm else "#FFD95A")); ctx.fill()
    cx = x - 100 + ((T * 10) % (w + 200))
    ctx.set_source_rgba(1, 1, 1, 0.92)
    for dx, dy, r in ((0, 0, 24), (26, -12, 30), (54, 0, 24)):
        ctx.new_path(); ctx.arc(cx + dx, y + 140 + dy, r, 0, 2 * pi); ctx.fill()
    # little apple tree outside
    ctx.new_path(); ctx.rectangle(x + 180, y + 190, 16, 80); ctx.set_source_rgba(*hexc("#9C6B45")); ctx.fill()
    ctx.new_path(); ctx.arc(x + 188, y + 175, 52, 0, 2 * pi); ctx.set_source_rgba(*hexc("#7CC36E")); ctx.fill()
    for dx, dy in ((-20, -10), (18, 8), (2, -32), (26, -22)):
        ctx.new_path(); ctx.arc(x + 188 + dx, y + 175 + dy, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#E8504A")); ctx.fill()
    ctx.new_path(); ctx.move_to(x, y + h); ctx.curve_to(x + 80, y + h - 40, x + 170, y + h - 30, x + w, y + h - 50)
    ctx.line_to(x + w, y + h); ctx.close_path(); ctx.set_source_rgba(*hexc("#9BD48C" if not warm else "#C9C98A")); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(10)
    ctx.new_path(); ctx.move_to(x + w / 2, y); ctx.line_to(x + w / 2, y + h); ctx.stroke()
    ctx.new_path(); ctx.move_to(x, y + h / 2); ctx.line_to(x + w, y + h / 2); ctx.stroke()
    # gingham valance
    ctx.save(); rrect(ctx, x - 30, y - 40, w + 60, 62, 18); ctx.clip()
    ctx.new_path(); ctx.rectangle(x - 30, y - 40, w + 60, 62); ctx.set_source_rgba(*hexc("#FFFFFF")); ctx.fill()
    for i in range(0, 12):
        ctx.new_path(); ctx.rectangle(x - 30 + i * 30, y - 40, 15, 62); ctx.set_source_rgba(*hexc("#F28C9B", 0.55)); ctx.fill()
    for j in range(0, 4):
        ctx.new_path(); ctx.rectangle(x - 30, y - 40 + j * 31, w + 60, 15); ctx.set_source_rgba(*hexc("#F28C9B", 0.35)); ctx.fill()
    ctx.restore()

def wall_shelf(ctx, T):
    x0, y = 700, 900
    rrect(ctx, x0, y, 300, 22, 8); fs(ctx, "#C98B5B", "#8A5A3A", 4)
    for bx in (x0 + 40, x0 + 260):
        ctx.new_path(); ctx.move_to(bx, y + 22); ctx.line_to(bx, y + 60); ctx.line_to(bx + 30, y + 22); ctx.close_path()
        ctx.set_source_rgba(*hexc("#B57A4B")); ctx.fill()
    # jars
    for i, (jx, col) in enumerate(((x0 + 50, "#F7C948"), (x0 + 120, "#F28C9B"))):
        rrect(ctx, jx - 28, y - 82, 56, 82, 14); fs(ctx, "#EAF6FB", "#7FA9BF", 4)
        rrect(ctx, jx - 22, y - 50, 44, 44, 10); ctx.set_source_rgba(*hexc(col, 0.85)); ctx.fill()
        rrect(ctx, jx - 30, y - 96, 60, 20, 8); fs(ctx, ("#E8504A", "#3D8BD9")[i], "#4A3B35", 3)
    # plant pot
    rrect(ctx, x0 + 200, y - 70, 70, 70, 14); fs(ctx, "#E9A15A", "#8A5A3A", 4)
    for a in (-0.7, -0.2, 0.3, 0.8):
        ellipse(ctx, x0 + 235 + 40 * math.sin(a), y - 95 - 26 * math.cos(a), 16, 34, a + math.sin(T * 1.2) * 0.04)
        ctx.set_source_rgba(*hexc("#79BE6C")); ctx.fill()

def counter(ctx, warm=False):
    # backsplash tiles
    ctx.new_path(); ctx.rectangle(0, 1040, W, 200); ctx.set_source_rgba(*hexc("#E8F5F1")); ctx.fill()
    ctx.set_source_rgba(*hexc("#B9DCD2")); ctx.set_line_width(3)
    for y in (1090, 1140, 1190):
        ctx.new_path(); ctx.move_to(0, y); ctx.line_to(W, y); ctx.stroke()
    for i, y0 in enumerate((1040, 1090, 1140, 1190)):
        for k in range(12):
            x = k * 100 + (50 if i % 2 else 0)
            ctx.new_path(); ctx.move_to(x, y0); ctx.line_to(x, y0 + 50); ctx.stroke()
    # counter top
    rrect(ctx, -20, 1228, W + 40, 44, 12); fs(ctx, "#E3B783", "#9C6B45", 4)
    ctx.new_path(); ctx.rectangle(0, 1238, W, 8); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    # cabinets
    g = cairo.LinearGradient(0, 1270, 0, H)
    g.add_color_stop_rgb(0, *hexc("#9FD3C7")[:3]); g.add_color_stop_rgb(1, *hexc("#86C2B5")[:3])
    ctx.set_source(g); ctx.rectangle(0, 1270, W, H - 1270); ctx.fill()
    for i in range(4):
        x = 20 + i * 265
        rrect(ctx, x, 1300, 245, 560, 22); ctx.set_source_rgba(*hexc("#B6E0D6")); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc("#6FA89B", 0.7)); ctx.set_line_width(4); ctx.stroke()
        ctx.new_path(); ctx.arc(x + (215 if i % 2 == 0 else 30), 1420, 12, 0, 2 * pi); fs(ctx, "#F2D27A", "#9C7A3A", 3)
    # floor strip
    ctx.new_path(); ctx.rectangle(0, 1870, W, 50); ctx.set_source_rgba(*hexc("#D9B48A")); ctx.fill()

def kitchen(ctx, T, warm=False):
    g = cairo.LinearGradient(0, 0, 0, 1240)
    if warm:
        g.add_color_stop_rgb(0, *hexc("#FFD9B0")[:3]); g.add_color_stop_rgb(1, *hexc("#FFEFD6")[:3])
    else:
        g.add_color_stop_rgb(0, *hexc("#FFF0B8")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF8E2")[:3])
    ctx.set_source(g); ctx.paint()
    # soft wallpaper of little lemons-dots
    for j, y in enumerate(range(200, 1040, 120)):
        for x in range(40 + (60 if j % 2 else 0), 1080, 120):
            ctx.new_path(); ctx.arc(x, y, 9, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7D77A", 0.45)); ctx.fill()
    kwindow(ctx, T, warm)
    wall_shelf(ctx, T)
    counter(ctx, warm)

# ---------------- fruits ----------------
LN = "#4A3B35"
def apple_path(ctx, r):
    ctx.new_path(); ctx.move_to(0, -0.7 * r)
    ctx.curve_to(0.5 * r, -1.1 * r, 1.15 * r, -0.75 * r, 1.0 * r, 0.05 * r)
    ctx.curve_to(0.9 * r, 0.85 * r, 0.35 * r, 1.05 * r, 0, 0.85 * r)
    ctx.curve_to(-0.35 * r, 1.05 * r, -0.9 * r, 0.85 * r, -1.0 * r, 0.05 * r)
    ctx.curve_to(-1.15 * r, -0.75 * r, -0.5 * r, -1.1 * r, 0, -0.7 * r); ctx.close_path()

def apple(ctx, r, col="#E8504A"):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -0.65 * r); ctx.line_to(0.08 * r, -1.1 * r)
    ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.set_line_width(max(3, 0.1 * r)); ctx.stroke()
    ellipse(ctx, 0.34 * r, -1.0 * r, 0.27 * r, 0.12 * r, -0.5); fs(ctx, "#6CC36A", lw=max(2, r * 0.04))
    apple_path(ctx, r); fs(ctx, col, lw=max(2, r * 0.05))
    ellipse(ctx, -0.48 * r, -0.3 * r, 0.14 * r, 0.25 * r, 0.4); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()

def apple_half(ctx, r, side):
    """One half of an opened apple showing the inside (side -1 left, 1 right)."""
    ctx.save()
    ctx.new_path(); ctx.rectangle(0 if side > 0 else -2 * r, -1.3 * r, 2 * r, 2.6 * r); ctx.clip()
    apple_path(ctx, r); fs(ctx, "#E8504A", lw=max(2, r * 0.05))
    ctx.save(); ctx.translate(0, 0.08 * r); ctx.scale(0.86, 0.84); apple_path(ctx, r); ctx.restore()
    ctx.set_source_rgba(*hexc("#FFF3D6")); ctx.fill()
    star(ctx, 0, 0.08 * r, 0.32 * r, 0); ctx.set_source_rgba(*hexc("#F5DFA8")); ctx.fill()
    for i in range(5):
        a = -pi / 2 + i * 2 * pi / 5
        ellipse(ctx, 0.2 * r * math.cos(a), 0.08 * r + 0.2 * r * math.sin(a), 0.05 * r, 0.09 * r, a + pi / 2)
        ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.fill()
    ctx.restore()
    if side > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(0.02 * r, -0.66 * r); ctx.line_to(0.08 * r, -1.1 * r)
        ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.set_line_width(max(3, 0.1 * r)); ctx.stroke()
        ellipse(ctx, 0.34 * r, -1.0 * r, 0.27 * r, 0.12 * r, -0.5); fs(ctx, "#6CC36A", lw=max(2, r * 0.04))

def apple_open(ctx, r, k):
    g = 0.45 * r * ease(k)
    ctx.save(); ctx.translate(-g, 0); ctx.rotate(-0.12 * k)
    if k > 0: apple_half(ctx, r, -1)
    ctx.restore()
    ctx.save(); ctx.translate(g, 0); ctx.rotate(0.12 * k)
    if k > 0: apple_half(ctx, r, 1)
    ctx.restore()
    if k <= 0: apple(ctx, r)

YB, YBD = "#FFD84D", "#C99A1E"
def banana_lying(ctx, s):
    ctx.new_path(); ctx.move_to(-s, -0.12 * s)
    ctx.curve_to(-0.5 * s, 0.55 * s, 0.5 * s, 0.55 * s, s, -0.18 * s)
    ctx.curve_to(0.55 * s, 0.22 * s, -0.5 * s, 0.22 * s, -s, -0.12 * s); ctx.close_path()
    fs(ctx, YB, lw=max(2, s * 0.04))
    ctx.new_path(); ctx.move_to(-0.6 * s, 0.22 * s); ctx.curve_to(-0.2 * s, 0.4 * s, 0.3 * s, 0.38 * s, 0.6 * s, 0.18 * s)
    ctx.set_source_rgba(*hexc(YBD, 0.45)); ctx.set_line_width(max(2, s * 0.03)); ctx.stroke()
    ctx.new_path(); ctx.arc(-s, -0.12 * s, 0.06 * s, 0, 2 * pi); ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.fill()
    rrect(ctx, s - 0.04 * s, -0.3 * s, 0.1 * s, 0.16 * s, 0.03 * s); ctx.set_source_rgba(*hexc("#7A6A3A")); ctx.fill()

def banana_peel(ctx, s, p1=0.0, p2=0.0, p3=0.0):
    """Standing banana, origin at its middle. p1/p2 open the side peels, p3 folds the front peel down."""
    lw = max(2, s * 0.03)
    hy = 0.18 * s     # hinge height
    # bottom (still in peel)
    ctx.new_path(); ctx.move_to(-0.26 * s, hy - 0.02 * s); ctx.line_to(0.26 * s, hy - 0.02 * s)
    ctx.curve_to(0.27 * s, 0.6 * s, 0.18 * s, 0.9 * s, 0.03 * s, 1.0 * s)
    ctx.curve_to(-0.15 * s, 0.9 * s, -0.27 * s, 0.6 * s, -0.26 * s, hy - 0.02 * s); ctx.close_path(); fs(ctx, YB, lw=lw)
    ctx.new_path(); ctx.arc(0.03 * s, 1.0 * s, 0.05 * s, 0, 2 * pi); ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.fill()
    # the fruit inside
    ctx.new_path(); ctx.move_to(-0.2 * s, hy); ctx.curve_to(-0.22 * s, -0.4 * s, -0.16 * s, -0.8 * s, 0, -0.88 * s)
    ctx.curve_to(0.16 * s, -0.8 * s, 0.22 * s, -0.4 * s, 0.2 * s, hy); ctx.close_path(); fs(ctx, "#FFF4C8", "#C9A86A", lw)
    for dy in (-0.5, -0.2):
        ctx.new_path(); ctx.move_to(0, dy * s); ctx.line_to(0, (dy + 0.18) * s); ctx.set_source_rgba(*hexc("#E8D49A")); ctx.set_line_width(lw); ctx.stroke()
    def flap(c, side):
        c.new_path(); c.move_to(0, hy); c.line_to(side * 0.27 * s, hy)
        c.curve_to(side * 0.29 * s, -0.3 * s, side * 0.22 * s, -0.8 * s, side * 0.02 * s, -1.0 * s)
        c.line_to(0, -1.0 * s); c.close_path(); fs(c, YB, lw=lw)
    for side, p in ((-1, p1), (1, p2)):
        ctx.save(); ctx.translate(side * 0.27 * s, hy); ctx.rotate(side * 2.5 * ease(p)); ctx.translate(-side * 0.27 * s, -hy)
        flap(ctx, side); ctx.restore()
    # front peel (narrow) folding down
    q = ease(p3)
    top = lerp(-0.98 * s, hy, q)
    if q < 0.999:
        ctx.new_path(); ctx.move_to(-0.11 * s, hy); ctx.curve_to(-0.12 * s, top + 0.3 * (hy - top), -0.08 * s, top, 0, top)
        ctx.curve_to(0.08 * s, top, 0.12 * s, top + 0.3 * (hy - top), 0.11 * s, hy); ctx.close_path(); fs(ctx, YB, lw=lw)
    if q > 0.001:
        L = (hy - top)
        ctx.new_path(); ctx.move_to(-0.11 * s, hy); ctx.line_to(-0.1 * s, hy + L * 0.75); ctx.curve_to(-0.06 * s, hy + L * 0.85, 0.06 * s, hy + L * 0.85, 0.1 * s, hy + L * 0.75)
        ctx.line_to(0.11 * s, hy); ctx.close_path(); fs(ctx, "#F2C230", lw=lw)
    # stem cap (only while closed)
    if p1 < 0.05 and p2 < 0.05:
        rrect(ctx, -0.06 * s, -1.14 * s, 0.12 * s, 0.18 * s, 0.04 * s); ctx.set_source_rgba(*hexc("#7A6A3A")); ctx.fill()

def orange(ctx, r):
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); fs(ctx, "#F59A2B", lw=max(2, r * 0.04))
    for i in range(14):
        a = i * 2.4; rr = r * (0.25 + 0.6 * ((i * 37) % 10) / 10)
        ctx.new_path(); ctx.arc(rr * math.cos(a), rr * math.sin(a), r * 0.025, 0, 2 * pi); ctx.set_source_rgba(*hexc("#D9781A", 0.6)); ctx.fill()
    ellipse(ctx, -0.42 * r, -0.4 * r, 0.14 * r, 0.24 * r, 0.6); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    ctx.new_path(); ctx.arc(0, -0.95 * r, 0.06 * r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#7A8A3A")); ctx.fill()
    ellipse(ctx, 0.25 * r, -1.05 * r, 0.26 * r, 0.11 * r, -0.4); fs(ctx, "#6CC36A", lw=max(2, r * 0.04))

def orange_half(ctx, r):
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); fs(ctx, "#F59A2B", lw=max(2, r * 0.04))
    ctx.new_path(); ctx.arc(0, 0, r * 0.88, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF1D0")); ctx.fill()
    for i in range(8):
        a0 = i * pi / 4 + 0.06; a1 = (i + 1) * pi / 4 - 0.06
        ctx.new_path(); ctx.move_to(0.1 * r * math.cos((a0 + a1) / 2), 0.1 * r * math.sin((a0 + a1) / 2))
        ctx.arc(0, 0, r * 0.8, a0, a1); ctx.close_path(); ctx.set_source_rgba(*hexc("#FFB347")); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r * 0.1, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF1D0")); ctx.fill()

def orange_slice(ctx, r):
    """A half-moon slice, flat side up."""
    ctx.new_path(); ctx.arc(0, 0, r, 0, pi); ctx.close_path(); fs(ctx, "#F59A2B", lw=max(2, r * 0.05))
    ctx.new_path(); ctx.arc(0, 0, r * 0.84, 0, pi); ctx.close_path(); ctx.set_source_rgba(*hexc("#FFB347")); ctx.fill()
    for i in range(1, 4):
        a = i * pi / 4
        ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(r * 0.82 * math.cos(a), r * 0.82 * math.sin(a))
        ctx.set_source_rgba(*hexc("#FFF1D0")); ctx.set_line_width(max(2, r * 0.05)); ctx.stroke()

def strawberry(ctx, r, seed_glow=0.0):
    ctx.new_path(); ctx.move_to(0, 1.0 * r)
    ctx.curve_to(-0.9 * r, 0.45 * r, -1.0 * r, -0.5 * r, -0.55 * r, -0.7 * r)
    ctx.curve_to(-0.2 * r, -0.85 * r, 0.2 * r, -0.85 * r, 0.55 * r, -0.7 * r)
    ctx.curve_to(1.0 * r, -0.5 * r, 0.9 * r, 0.45 * r, 0, 1.0 * r); ctx.close_path()
    fs(ctx, "#E8424F", lw=max(2, r * 0.05))
    for j, y in enumerate((-0.4, -0.05, 0.3, 0.62)):
        wv = (0.62, 0.66, 0.5, 0.25)[j]
        n = (4, 4, 3, 2)[j]
        for i in range(n):
            x = -wv + (2 * wv) * (i + 0.5) / n
            ellipse(ctx, x * r, y * r, 0.045 * r * (1 + 0.6 * seed_glow), 0.07 * r * (1 + 0.6 * seed_glow))
            ctx.set_source_rgba(*hexc("#FFE27A")); ctx.fill()
    ellipse(ctx, -0.45 * r, -0.25 * r, 0.1 * r, 0.2 * r, 0.3); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    for i in range(5):
        a = -pi / 2 + (i - 2) * 0.55
        ellipse(ctx, 0.36 * r * math.cos(a + pi / 2) * 1.0, -0.78 * r + 0.06 * r * abs(i - 2), 0.26 * r, 0.1 * r, (i - 2) * 0.45)
        ctx.set_source_rgba(*hexc("#5DB65A")); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -0.82 * r); ctx.line_to(0.04 * r, -1.05 * r); ctx.set_source_rgba(*hexc("#4E9A4A")); ctx.set_line_width(max(3, 0.08 * r)); ctx.stroke()

GRAPE_POS = [(-1.05, 0.0), (0.0, -0.1), (1.05, 0.0), (-0.52, 0.92), (0.52, 0.92)]
def grapes(ctx, r, lit=None, T=0.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -0.9 * r); ctx.curve_to(0.05 * r, -1.3 * r, 0.2 * r, -1.5 * r, 0.35 * r, -1.6 * r)
    ctx.set_source_rgba(*hexc("#7A5A3A")); ctx.set_line_width(max(3, 0.12 * r)); ctx.stroke()
    ellipse(ctx, 0.55 * r, -1.25 * r, 0.42 * r, 0.2 * r, -0.4); fs(ctx, "#6CC36A", lw=max(2, r * 0.04))
    for i, (gx, gy) in enumerate(GRAPE_POS):
        lk = lit[i] if lit else 0.0
        if lk > 0:
            ctx.new_path(); ctx.arc(gx * r, gy * r, r * (0.68 + 0.04 * math.sin(T * 6)), 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE066", 0.55 * lk)); ctx.fill()
        ctx.new_path(); ctx.arc(gx * r, gy * r, 0.54 * r, 0, 2 * pi); fs(ctx, "#8E5AC8" if lk < 0.5 else "#9E6AD8", lw=max(2, r * 0.05))
        ellipse(ctx, gx * r - 0.18 * r, gy * r - 0.2 * r, 0.1 * r, 0.16 * r, 0.5); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

def melon_whole(ctx, r):
    ellipse(ctx, 0, 0, 1.25 * r, r); fs(ctx, "#4FA84A", lw=max(2, r * 0.04))
    ctx.save(); ellipse(ctx, 0, 0, 1.25 * r, r); ctx.clip()
    for i in range(-3, 4):
        ctx.new_path(); ctx.move_to(i * 0.36 * r, -r)
        ctx.curve_to(i * 0.42 * r + 0.1 * r, -0.4 * r, i * 0.42 * r - 0.1 * r, 0.4 * r, i * 0.36 * r, r)
        ctx.set_source_rgba(*hexc("#2E7D32", 0.8)); ctx.set_line_width(0.12 * r); ctx.stroke()
    ctx.restore()
    ellipse(ctx, -0.55 * r, -0.45 * r, 0.25 * r, 0.12 * r, -0.5); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()

MELON_SEEDS = [(-0.45, 0.25), (-0.15, 0.45), (0.15, 0.45), (0.45, 0.25), (0.0, 0.22), (-0.3, 0.12), (0.3, 0.12)]
def melon_slice(ctx, r, seeds=1.0):
    """A half-round slice, flat side up, origin at the middle of the flat side."""
    ctx.new_path(); ctx.arc(0, 0, r, 0, pi); ctx.close_path(); fs(ctx, "#4FA84A", lw=max(2, r * 0.04))
    ctx.new_path(); ctx.arc(0, 0, r * 0.9, 0, pi); ctx.close_path(); ctx.set_source_rgba(*hexc("#E9F7D8")); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r * 0.83, 0, pi); ctx.close_path(); ctx.set_source_rgba(*hexc("#F2546A")); ctx.fill()
    if seeds > 0:
        for sx, sy in MELON_SEEDS:
            ellipse(ctx, sx * r, sy * r, 0.035 * r * seeds, 0.06 * r * seeds); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()

def juice_glass(ctx, fill):
    ctx.new_path(); ctx.move_to(-55, -170); ctx.line_to(-45, 0); ctx.line_to(45, 0); ctx.line_to(55, -170); ctx.close_path()
    ctx.set_source_rgba(*hexc("#EAF6FB", 0.8)); ctx.fill()
    if fill > 0:
        top = -160 * fill
        ctx.new_path(); ctx.move_to(-46 - 8 * fill, top); ctx.line_to(-45, 0); ctx.line_to(45, 0); ctx.line_to(46 + 8 * fill, top); ctx.close_path()
        ctx.set_source_rgba(*hexc("#FFA53A")); ctx.fill()
    ctx.new_path(); ctx.move_to(-55, -170); ctx.line_to(-45, 0); ctx.line_to(45, 0); ctx.line_to(55, -170)
    ctx.set_source_rgba(*hexc("#7FA9BF")); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.move_to(-30, -140); ctx.line_to(-26, -30); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(7); ctx.stroke()

def bowl_back(ctx):
    ellipse(ctx, 0, -120, 200, 34); ctx.set_source_rgba(*hexc("#5A8FC9")); ctx.fill()

def bowl_front(ctx):
    ctx.new_path(); ctx.move_to(-200, -120); ctx.curve_to(-190, -20, -110, 0, 0, 0); ctx.curve_to(110, 0, 190, -20, 200, -120)
    ctx.curve_to(120, -96, -120, -96, -200, -120); ctx.close_path(); fs(ctx, "#7EB6EC", "#3F6F9F", 5)
    ctx.save(); ctx.new_path(); ctx.move_to(-200, -120); ctx.curve_to(-190, -20, -110, 0, 0, 0); ctx.curve_to(110, 0, 190, -20, 200, -120); ctx.close_path(); ctx.clip()
    for i in range(-4, 5):
        ctx.new_path(); ctx.arc(i * 45, -60, 9, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    ctx.restore()

def bowl_fruits(ctx, T, jig=None):
    """Fruit inside the bowl, origin at bowl base. jig: dict name->hop."""
    j = jig or {}
    items = [("grapes", -95, -175), ("banana", 20, -170), ("orange", 110, -150), ("apple", -40, -125), ("straw", 65, -112)]
    for name, x, y in items:
        h = j.get(name, 0.0)
        if name == "grapes": draw_at(ctx, x, y - h, lambda c: grapes(c, 34), 1.0)
        elif name == "banana": draw_at(ctx, x, y - h, lambda c: banana_lying(c, 95), 1.0, rot=-0.25)
        elif name == "orange": draw_at(ctx, x, y - h, lambda c: orange(c, 56), 1.0)
        elif name == "apple": draw_at(ctx, x, y - h, lambda c: apple(c, 58), 1.0)
        else: draw_at(ctx, x, y - h, lambda c: strawberry(c, 40), 1.0, rot=0.2)

def full_bowl(ctx, T, jig=None):
    bowl_back(ctx); bowl_fruits(ctx, T, jig); bowl_front(ctx)

def plate(ctx):
    ellipse(ctx, 0, 0, 330, 86); fs(ctx, "#FFFFFF", "#9C8E86", 5)
    ellipse(ctx, 0, 0, 250, 60); ctx.set_source_rgba(*hexc("#F3EEE8")); ctx.fill()
    ctx.save(); ellipse(ctx, 0, 0, 330, 86); ctx.clip()
    for i in range(16):
        a = i * 2 * pi / 16
        ctx.new_path(); ctx.arc(292 * math.cos(a), 74 * math.sin(a), 9, 0, 2 * pi); ctx.set_source_rgba(*hexc("#7EB6EC", 0.8)); ctx.fill()
    ctx.restore()

def board(ctx):
    rrect(ctx, -230, -40, 460, 48, 20); fs(ctx, "#E9C08E", "#9C6B45", 5)
    ctx.new_path(); ctx.arc(205, -16, 10, 0, 2 * pi); ctx.set_source_rgba(*hexc("#9C6B45")); ctx.fill()

def drops(ctx, T, x, y, k):
    if k <= 0: return
    for i in range(7):
        p = ((T * 0.9 + i / 7) % 1)
        dx = x + (i - 3) * 34 + math.sin(i * 2.1) * 8
        dy = y + p * 170
        a = math.sin(p * pi) * k
        ctx.new_path(); ctx.move_to(dx, dy - 16); ctx.curve_to(dx + 10, dy - 2, dx + 10, dy + 10, dx, dy + 10)
        ctx.curve_to(dx - 10, dy + 10, dx - 10, dy - 2, dx, dy - 16); ctx.close_path()
        ctx.set_source_rgba(*hexc("#6EC3F0", 0.85 * a)); ctx.fill()

def card(draw_item, label, col, w=250, h=220):
    def d(ctx):
        rrect(ctx, -w / 2, -h / 2, w, h, 34); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.stroke()
        ctx.save(); ctx.translate(0, -16); ctx.scale(0.92, 0.92); draw_item(ctx); ctx.restore()
        fit_text(ctx, label, 0, h / 2 - 24, 42, w - 30, col)
    return d

# ---------------- layout ----------------
MX, MS = 175, 0.7
BX, BS = 900, 0.52
SP = (560, 930)        # spotlight for the fruit of the moment
BOWL = (560, 1258)

def spot(ctx, k, T, col="#FFFFFF"):
    if k <= 0: return
    ctx.new_path(); ctx.arc(SP[0], SP[1], 250 * (0.8 + 0.2 * k), 0, 2 * pi); ctx.set_source_rgba(*hexc(col, 0.55 * k)); ctx.fill()
    ctx.new_path(); ctx.arc(SP[0], SP[1], 210 * (0.8 + 0.2 * k), 0, 2 * pi); ctx.set_source_rgba(*hexc(col, 0.6 * k)); ctx.fill()

def mattw(ctx, T, t, mo, x=MX, s=MS, ground=GROUND, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, ground, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def word_row(ctx, t, words, ms, cols, y=1165, size=40, k_out=1.0):
    n = len(words); xs = [605 + (i - (n - 1) / 2) * 225 for i in range(n)]
    for i, (w, m) in enumerate(zip(words, ms)):
        pill(ctx, xs[i], y, w, cols[i % len(cols)], kfrom(t, m, 0.35) * k_out, size)

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    D = sc["dur"]
    mo = mouth_at(sc, t)
    if s == 1:
        kitchen(ctx, T)
        # hook: fruits tumble into the bowl
        draw_at(ctx, BOWL[0], BOWL[1], bowl_back, 1.0)
        falls = [("grapes", 0.0, (300, 700), (-95, -175)), ("banana", 0.12, (800, 680), (20, -170)),
                 ("orange", 0.24, (420, 640), (110, -150)), ("apple", 0.36, (700, 640), (-40, -125)), ("straw", 0.5, (560, 620), (65, -112))]
        for name, t0, a, b in falls:
            dst = (BOWL[0] + b[0], BOWL[1] + b[1])
            x, y, p = fly(t, t0, 1.0, a, dst, -80)
            sp = 1.5 - 0.5 * p
            rot = (1 - p) * 2.0
            f = {"grapes": lambda c: grapes(c, 34), "banana": lambda c: banana_lying(c, 95), "orange": lambda c: orange(c, 56),
                 "apple": lambda c: apple(c, 58), "straw": lambda c: strawberry(c, 40)}[name]
            draw_at(ctx, x, y, f, sp, min(1, (t - t0) * 6 + 0.01) if t >= t0 else 0, rot=rot + (-0.25 if name == "banana" else 0))
            if p >= 1: sparkles(ctx, T, sc["start"] + t0 + 1.0, dst[0], dst[1] - 30, 70, n=4, life=1.4)
        draw_at(ctx, BOWL[0], BOWL[1], bowl_front, 1.0)
        sparkles(ctx, T, sc["start"] + 0.1, 560, 1000, 200, n=8, life=2.2)
        title(ctx, TXT["title"], t, GREEN)
        on = ramp(t, 0.05, 0.35) * (1 - ramp(t, lend(sc, 1) - 0.2, lend(sc, 1) + 0.3))
        mattw(ctx, T, t, mo, wave_on=on)
        k2 = kfrom(t, L[2]["start"] - 0.2, 0.7)
        fade_in(ctx, k2, lambda: bunny(ctx, BX, GROUND, BS, T, wave=wave_angle(T, 0.8), hop=hop_at(t, L[2]["start"], 16, 1.4)))
    elif s == 2:
        kitchen(ctx, T)
        title(ctx, TXT["bowl_t"], t, BLUE)
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        glow(ctx, BOWL[0], BOWL[1] - 150, 280, ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), T)
        jig = {}
        names = ["apple", "banana", "orange", "straw", "grapes"]
        for i, nm in enumerate(names):
            t0 = m2[1] + i * 0.35
            if t0 <= t <= t0 + 0.6: jig[nm] = math.sin((t - t0) / 0.6 * pi) * 40
        draw_at(ctx, BOWL[0], BOWL[1] - 20, lambda c: full_bowl(c, T, jig), 1.35)
        pill(ctx, 400, 860, TXT["yummy"], PINK, kfrom(t, m1[0] + 0.5, 0.4), 60)
        sk = kfrom(t, m1[1] + 0.6, 0.4)
        pill(ctx, 700, 960, TXT["strong"], TEAL, sk, 60)
        if t > m1[0] + 0.5: floating_hearts(ctx, T, sc["start"] + m1[0] + 0.5, 400, 820, n=4)
        if t > m1[1] + 0.6: sparkles(ctx, T, sc["start"] + m1[1] + 0.6, 700, 930, 120, n=6)
        flex = ramp(t, m1[1] + 0.3, m1[1] + 0.7) * (1 - ramp(t, lend(sc, 1) + 0.3, lend(sc, 1) + 0.7))
        point = ramp(t, m0[1] - 0.2, m0[1] + 0.2) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        mattw(ctx, T, t, mo, left=0.25 + 2.2 * flex, right=0.25 + max(1.3 * point, 2.2 * flex), hop=hop_at(t, m1[1] + 0.3, 10, 1.0))
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 12, 1.2), wave=1.6 if flex > 0.5 else None)
    elif s == 3:
        kitchen(ctx, T); dim(ctx, 0.25)
        title(ctx, TXT["apple_t"], t, RED)
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        spot(ctx, kfrom(t, 0.2, 0.5), T)
        draw_at(ctx, SP[0], 1250, board, 1.0)
        ok = ramp(t, m1[1] - 0.1, m1[1] + 0.35)
        ak = kfrom(t, L[0]["start"] - 0.1, 0.6)
        def ap(c):
            apple_open(c, 150, ok)
        wob = 0.06 * math.sin(T * 3) * (1 - ok)
        pop(ctx, SP[0], SP[1] + 10, ak, 1.0, lambda c: draw_at(c, 0, 0, ap, 1.0, rot=wob))
        word_row(ctx, t, TXT["apple_w"], m0[1:], (RED, ORNG, GOLD), k_out=1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        for m in m0[1:]:
            burst(ctx, SP[0], SP[1], bk(t, m), GOLD, 190)
        burst(ctx, SP[0], SP[1], bk(t, m1[1], 0.8), GOLD, 210)
        pill(ctx, 560, 1165, TXT["pop"], RED, kfrom(t, m1[1], 0.3) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 60)
        if t > L[2]["start"]:
            glow(ctx, SP[0] - 0.45 * 150 + 0, SP[1] + 22, 70, ramp(t, L[2]["start"], L[2]["start"] + 0.4), T)
            glow(ctx, SP[0] + 0.45 * 150, SP[1] + 22, 70, ramp(t, L[2]["start"], L[2]["start"] + 0.4), T)
            sparkles(ctx, T, sc["start"] + L[2]["start"] + 0.3, SP[0], SP[1], 150, n=6)
            pill(ctx, 560, 1165, TXT["star"], GOLD, kfrom(t, L[2]["start"] + 0.6, 0.4), 56)
        point = ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.2) * (1 - ramp(t, lend(sc, 1), lend(sc, 1) + 0.4))
        mattw(ctx, T, t, mo, right=0.25 + 1.4 * point, hop=hop_at(t, m1[1], 12, 1.0), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[2]["start"] + 0.3, 12, 1.2) + 6 * beat(t, m0[1:], 0.5))
    elif s == 4:
        kitchen(ctx, T); dim(ctx, 0.25)
        title(ctx, TXT["banana_t"], t, YEL)
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        spot(ctx, kfrom(t, 0.2, 0.5), T, "#FFF6C8")
        draw_at(ctx, SP[0], 1250, board, 1.0)
        ps = [ramp(t, m - 0.1, m + 0.5) for m in m1[1:]]
        bk_ = kfrom(t, L[0]["start"] - 0.1, 0.6)
        # long: banana stretches a little on "long"
        stretch = 1 + 0.12 * beat(t, [m0[2]], 0.8)
        pop(ctx, SP[0], SP[1] + 10, bk_, 1.0, lambda c: (c.save(), c.scale(1, stretch), draw_at(c, 0, 0, lambda c2: banana_peel(c2, 165, *ps), 1.0, rot=0.12), c.restore()))
        word_row(ctx, t, TXT["banana_w"], m0[1:], (YEL, ORNG, PINK), k_out=1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        for i, m in enumerate(m1[1:]):
            pill(ctx, 395 + i * 210, 1165, TXT["peel"], (YEL, ORNG, GOLD)[i], kfrom(t, m, 0.3), 44)
            burst(ctx, SP[0], SP[1] - 60, bk(t, m + 0.3), GOLD, 120)
        if t > m1[3] + 0.5:
            sparkles(ctx, T, sc["start"] + m1[3] + 0.5, SP[0], SP[1] - 80, 140, n=6)
        peelarm = beat(t, [m - 0.15 for m in m1[1:]], 0.6)
        point = ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.2)
        mattw(ctx, T, t, mo, right=0.25 + 1.2 * point + 0.5 * peelarm, left=0.25 + 0.6 * peelarm, look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=6 * beat(t, m1[1:], 0.5) + hop_at(t, m1[3] + 0.6, 12, 1.2))
    elif s == 5:
        kitchen(ctx, T); dim(ctx, 0.25)
        title2(ctx, t, TXT["guess_t"], ORNG, TXT["yourturn"], YT, L[1]["start"])
        m0 = marks(sc, 0)
        spot(ctx, kfrom(t, 0.2, 0.5), T, "#FFE9CC")
        draw_at(ctx, SP[0], 1250, board, 1.0)
        ok = kfrom(t, L[0]["start"] - 0.1, 0.6)
        bob = math.sin(T * 2) * 8
        pop(ctx, SP[0], SP[1] + 10 + bob, ok, 1.0, lambda c: orange(c, 150))
        # colour swatch on "same as its color"
        swk = kfrom(t, m0[1] + 0.3, 0.5)
        if swk > 0:
            def sw(c):
                c.new_path(); c.arc(0, 0, 56, 0, 2 * pi); fs(c, "#F59A2B")
                for i in range(3):
                    c.new_path(); c.arc(-22 + i * 22, -14 + (i % 2) * 22, 9, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
            pop(ctx, 820, 760, swk, 1.0 + 0.05 * math.sin(T * 3), sw, alpha=1 - ramp(t, lend(sc, 1) - 0.2, lend(sc, 1) + 0.1))
        pill(ctx, 560, 1165, TXT["same"], ORNG, swk * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 50)
        ear_cue(ctx, 820, 760, kfrom(t, lend(sc, 1) + 0.05, 0.5), T)
        think = ramp(t, L[1]["start"], L[1]["start"] + 0.4)
        mattw(ctx, T, t, mo, right=0.25 + 1.0 * think, look=0.5)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[0] + 0.3, 8, 1.0))
    elif s == 6:
        kitchen(ctx, T); dim(ctx, 0.25)
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        title2(ctx, t, TXT["orange_t"], ORNG, TXT["great"], GREEN, m0[2])
        spot(ctx, 1.0, T, "#FFE9CC")
        draw_at(ctx, SP[0], 1250, board, 1.0)
        # orange moves aside, a half appears; then the juice glass fills
        mv = ramp(t, L[1]["start"] - 0.3, L[1]["start"] + 0.4)
        draw_at(ctx, lerp(SP[0], 420, mv), lerp(SP[1] + 10, 1060, mv), lambda c: orange(c, 150), lerp(1.0, 0.6, mv))
        hk = kfrom(t, L[1]["start"] + 0.1, 0.5)
        squeeze = beat(t, [m2[0]], 0.7)
        pop(ctx, 690, 900, hk, 0.95 * (1 - 0.12 * squeeze), lambda c: orange_half(c, 120))
        jf = ramp(t, m2[0] + 0.1, m2[1] + 0.4)
        if t > L[2]["start"] - 0.4:
            draw_at(ctx, 690, 1235, lambda c: juice_glass(c, jf), 1.0, kfrom(t, L[2]["start"] - 0.4, 0.5))
        pill(ctx, 560, 1165, TXT["orange"], ORNG, kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"] - 0.3, L[1]["start"] + 0.1)), 64)
        if L[1]["start"] - 0.3 > t > m0[1]:
            sparkles(ctx, T, sc["start"] + m0[1], SP[0], SP[1], 190, n=8)
        for i, (w, m) in enumerate(zip(TXT["orange_w"], m1)):
            pill(ctx, 380 + i * 360, 700, w, (PINK, BLUE)[i], kfrom(t, m, 0.35) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 54)
        if t > m2[1]:
            pill(ctx, 560, 700, TXT["juice"], ORNG, kfrom(t, m2[1] + 0.4, 0.4), 54)
            floating_hearts(ctx, T, sc["start"] + m2[1] + 0.3, 690, 1000, n=4)
        hop = hop_at(t, m0[1], 16, 1.6)
        sq = beat(t, [m2[0]], 0.7)
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * ramp(t, m0[2] - 0.2, m0[2] + 0.2) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)) + 1.0 * sq,
              right=0.25 + 2.0 * ramp(t, m0[2] - 0.2, m0[2] + 0.2) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)) + 1.0 * sq, hop=hop)
        bunny(ctx, BX, GROUND, BS, T, hop=hop * 0.9, wave=2.2 if m0[2] < t < L[1]["start"] + 0.3 else None)
    elif s == 7:
        kitchen(ctx, T); dim(ctx, 0.25)
        title(ctx, TXT["straw_t"], t, RED)
        m0 = marks(sc, 0)
        spot(ctx, kfrom(t, 0.2, 0.5), T, "#FFE1E6")
        draw_at(ctx, SP[0], 1250, board, 1.0)
        zoom = ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.5) * (1 - ramp(t, L[2]["start"] + 0.2, L[2]["start"] + 0.7))
        sg = ramp(t, L[1]["start"] + 0.5, L[1]["start"] + 1.0) * (1 - ramp(t, L[2]["start"] + 0.2, L[2]["start"] + 0.7))
        pos = [(-130, 40, 0.35), (0, -10, 0.0), (130, 40, -0.3)]
        for i, (dx, dy, r) in enumerate(pos):
            k = kfrom(t, (L[0]["start"] if i == 1 else m0[1] - 0.2 + i * 0.1), 0.5)
            if i == 1:
                sz = lerp(1.0, 2.0, zoom)
                pop(ctx, SP[0] + dx, SP[1] + dy + 40 * zoom, k, sz, lambda c: draw_at(c, 0, 0, lambda c2: strawberry(c2, 70, sg), 1.0, rot=0.0))
            else:
                pop(ctx, SP[0] + dx, SP[1] + dy, k, 1.0, lambda c, r=r: draw_at(c, 0, 0, lambda c2: strawberry(c2, 62), 1.0, rot=r), alpha=1 - zoom)
        word_row(ctx, t, TXT["straw_w"], m0[1:], (BLUE, RED, PINK), k_out=1 - ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.2))
        if t > L[1]["start"] + 0.5:
            sparkles(ctx, T, sc["start"] + L[1]["start"] + 0.5, SP[0], SP[1] + 30, 170, n=6)
            pill(ctx, 560, 1165, TXT["seeds"], GOLD, kfrom(t, L[1]["start"] + 0.6, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 56)
        if t > L[2]["start"]:
            floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.1, 330, 1050, n=6)
        hug = ramp(t, L[2]["start"], L[2]["start"] + 0.4)
        mattw(ctx, T, t, mo, left=0.25 + 1.9 * hug, right=0.25 + 1.9 * hug, hop=hop_at(t, L[2]["start"] + 0.2, 12, 1.4), look=0.3)
        bunny(ctx, BX, GROUND, BS, T, hop=6 * beat(t, m0[1:], 0.5) + hop_at(t, L[2]["start"] + 0.3, 10, 1.2))
    elif s == 8:
        kitchen(ctx, T); dim(ctx, 0.25)
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        title2(ctx, t, TXT["grapes_t"], PURP, TXT["great_count"], GREEN, L[2]["start"])
        spot(ctx, kfrom(t, 0.2, 0.5), T, "#EFE4FF")
        draw_at(ctx, SP[0], 1250, board, 1.0)
        lit = [ramp(t, m - 0.05, m + 0.25) for m in m1]
        gk = kfrom(t, L[0]["start"] - 0.1, 0.6)
        R = 120
        pop(ctx, SP[0], SP[1] + 20, gk, 1.0, lambda c: grapes(c, R, lit, T))
        for i, m in enumerate(m1):
            gx, gy = GRAPE_POS[i]
            pk = kfrom(t, m, 0.3)
            if pk > 0:
                ctx.save(); ctx.translate(SP[0] + gx * R, SP[1] + 20 + gy * R); ctx.scale(0.7 + 0.3 * pk, 0.7 + 0.3 * pk)
                ctx.push_group(); fit_text(ctx, TXT["count"][i], 0, 20, 60, 80, "#FFFFFF"); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, pk * 1.6)); ctx.restore()
            burst(ctx, SP[0] + gx * R, SP[1] + 20 + gy * R, bk(t, m), GOLD, 70)
        if t > L[2]["start"]:
            sparkles(ctx, T, sc["start"] + L[2]["start"], SP[0], SP[1], 200, n=8)
            floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, SP[0], 1150, n=5)
        point = beat(t, [m - 0.15 for m in m1], 0.6)
        cheer = ramp(t, L[2]["start"], L[2]["start"] + 0.4)
        mattw(ctx, T, t, mo, right=0.25 + max(1.4 * point, 2.1 * cheer), left=0.25 + 2.1 * cheer, hop=hop_at(t, L[2]["start"], 14, 1.6), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=5 * beat(t, m1, 0.5) + hop_at(t, L[2]["start"] + 0.1, 12, 1.6), wave=2.2 if cheer > 0.5 else None)
    elif s == 9:
        kitchen(ctx, T); dim(ctx, 0.25)
        title2(ctx, t, TXT["melon_q"], GREEN, TXT["yourturn"], YT, L[1]["start"])
        m0 = marks(sc, 0)
        spot(ctx, kfrom(t, 0.2, 0.5), T, "#E2F5DC")
        mk = kfrom(t, L[0]["start"] - 0.1, 0.7)
        rock = 0.05 * math.sin(T * 2.4)
        pop(ctx, SP[0], SP[1] + 60, mk, 1.0, lambda c: draw_at(c, 0, 0, lambda c2: melon_whole(c2, 170), 1.0, rot=rock))
        pill(ctx, 560, 1210, TXT["green"], GREEN, kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 52)
        ik = kfrom(t, L[1]["start"] + 0.3, 0.4)
        pill(ctx, 560, 1210, TXT["inside"], YT, ik, 56)
        ear_cue(ctx, 820, 720, kfrom(t, lend(sc, 1) + 0.05, 0.5), T)
        think = ramp(t, L[1]["start"], L[1]["start"] + 0.4)
        mattw(ctx, T, t, mo, right=0.25 + 1.0 * think, look=0.5)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[0] + 0.3, 8, 1.0))
    elif s == 10:
        kitchen(ctx, T); dim(ctx, 0.25)
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        title2(ctx, t, TXT["melon_t"], GREEN, TXT["great"], GREEN, L[2]["start"])
        spot(ctx, 1.0, T, "#E2F5DC")
        op = ramp(t, m0[1] - 0.1, m0[1] + 0.4)
        sk = ramp(t, m0[1] + 0.6, m0[1] + 1.2)
        if op < 1:
            draw_at(ctx, SP[0], SP[1] + 60, lambda c: melon_whole(c, 170), 1.0 - 0.15 * op, 1 - op)
        if op > 0:
            g = 120 * op
            draw_at(ctx, SP[0] - 0, SP[1] - 40 + g * 0.3, lambda c: melon_slice(c, 210, sk), 0.7 + 0.3 * op, op)
        glow(ctx, SP[0], SP[1] + 30, 200, ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), T, "#FFC2CC")
        pill(ctx, 420, 1210, TXT["red"], RED, kfrom(t, m0[1] + 0.2, 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 56)
        pill(ctx, 700, 1210, TXT["seeds2"], "#4A3B35", kfrom(t, m0[1] + 1.0, 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 48)
        pill(ctx, 560, 1210, TXT["melon"], GREEN, kfrom(t, m1[0] + 0.3, 0.4), 60)
        if t > m0[1]: sparkles(ctx, T, sc["start"] + m0[1], SP[0], SP[1], 220, n=8)
        if t > L[2]["start"]: floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.1, SP[0], 1100, n=6)
        hop = hop_at(t, m0[1], 16, 1.6) + hop_at(t, L[2]["start"], 14, 1.6)
        cheer = ramp(t, L[2]["start"], L[2]["start"] + 0.4)
        mattw(ctx, T, t, mo, left=0.25 + 2.1 * cheer, right=0.25 + max(1.2 * ramp(t, L[1]["start"], L[1]["start"] + 0.4), 2.1 * cheer), hop=hop)
        bunny(ctx, BX, GROUND, BS, T, hop=hop * 0.9, wave=2.2 if cheer > 0.5 else None)
    elif s == 11:
        kitchen(ctx, T)
        title(ctx, TXT["plate_t"], t, TEAL)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        PL = (590, 1185)
        # soft rainbow behind the plate
        rk = kfrom(t, m2[0], 0.8)
        if rk > 0:
            cols = ("#F28C9B", "#FFB86A", "#FFE27A", "#9ED98C", "#8EC9F0", "#B9A6E8")
            for i, c in enumerate(cols):
                ctx.new_path(); ctx.arc(PL[0], PL[1] - 30, 380 - i * 34, pi, 2 * pi)
                ctx.set_source_rgba(*hexc(c, 0.75 * rk)); ctx.set_line_width(32); ctx.stroke()
        draw_at(ctx, PL[0], PL[1], plate, 0.85)
        dests = [(-175, -20), (-55, -30), (65, -25), (180, -25)]
        srcs = [(300, 720), (500, 680), (680, 700), (850, 760)]
        for i, m in enumerate(m1):
            x, y, p = fly(t, m - 0.3, 0.7, srcs[i], (PL[0] + dests[i][0], PL[1] + dests[i][1]), 120)
            if t < m - 0.3: continue
            f = [lambda c: (draw_at(c, -26, 0, lambda c2: apple_half(c2, 52, -1), 1.0), draw_at(c, 26, 0, lambda c2: apple_half(c2, 52, 1), 1.0)),
                 lambda c: banana_lying(c, 95),
                 lambda c: (draw_at(c, -30, -5, lambda c2: orange_slice(c2, 50), 1.0, rot=-0.2), draw_at(c, 30, 0, lambda c2: orange_slice(c2, 50), 1.0, rot=0.2)),
                 lambda c: grapes(c, 32)][i]
            draw_at(ctx, x, y - (30 if i == 3 else 0), f, 1.0, min(1, (t - m + 0.3) * 5))
            if p >= 1: sparkles(ctx, T, sc["start"] + m + 0.4, PL[0] + dests[i][0], PL[1] - 60, 60, n=4, life=1.3)
            pill(ctx, srcs[i][0] if i < 3 else 820, 900 if i % 2 == 0 else 1000, TXT["plate_w"][i], (RED, YEL, ORNG, PURP)[i],
                 kfrom(t, m, 0.35) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 50)
        if t > m2[0]:
            pill(ctx, 560, 760, TXT["rainbow"], PINK, kfrom(t, m2[0] + 0.1, 0.4), 52)
        if t > m2[1]:
            pill(ctx, 560, 880, TXT["yum"], GREEN, kfrom(t, m2[1], 0.4), 60)
            floating_hearts(ctx, T, sc["start"] + m2[1], 560, 1050, n=6)
        point = beat(t, [m - 0.2 for m in m1], 0.6)
        cheer = ramp(t, L[2]["start"], L[2]["start"] + 0.4)
        mattw(ctx, T, t, mo, right=0.25 + max(1.4 * point, 2.1 * cheer), left=0.25 + 2.1 * cheer, hop=hop_at(t, m2[1], 14, 1.6))
        bunny(ctx, BX, GROUND, BS, T, hop=5 * beat(t, m1, 0.5) + hop_at(t, m2[1], 12, 1.6), wave=2.2 if cheer > 0.5 else None)
    elif s == 12:
        kitchen(ctx, T); dim(ctx, 0.4)
        title(ctx, TXT["rem_t"], t, GREEN)
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        pill(ctx, 540, 715, TXT["healthy"], TEAL, kfrom(t, m0[1], 0.4), 50)
        items = [(lambda c: apple(c, 62), RED), (lambda c: draw_at(c, 0, 0, lambda c2: banana_lying(c2, 90), 1.0, rot=-0.2), YEL),
                 (lambda c: orange(c, 62), ORNG), (lambda c: strawberry(c, 60), PINK),
                 (lambda c: draw_at(c, 0, 10, lambda c2: grapes(c2, 40), 1.0), PURP), (lambda c: draw_at(c, 0, -30, lambda c2: melon_slice(c2, 95), 1.0), GREEN)]
        xs = (215, 490, 765)
        for i, (fn, col) in enumerate(items):
            x = xs[i % 3]; y = 860 if i < 3 else 1095
            m = m1[i]
            k = kfrom(t, m - 0.1, 0.5)
            nxt = m1[i + 1] - 0.1 if i + 1 < len(m1) else lend(sc, 1) + 0.3
            pop(ctx, x, y + math.sin(T * 1.3 + i) * 5, k, 0.98 * pulse(t, m - 0.1, nxt), card(fn, TXT["cards"][i], col))
        hm = hop_at(t, L[2]["start"] + 0.1, 14, L[2]["dur"] + 0.4)
        mattw(ctx, T, t, mo, x=125, s=0.5, ground=GROUND + 40, right=0.25 + 1.3 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), hop=hm)
        bunny(ctx, 930, GROUND + 40, 0.4, T, hop=hm * 0.9)
        if t > L[2]["start"]:
            ear_cue(ctx, 700, 1400, kfrom(t, lend(sc, 2) - 0.3, 0.5), T)
    elif s == 13:
        kitchen(ctx, T, warm=True)
        m0 = marks(sc, 0)
        title2(ctx, t, TXT["wash_t"], BLUE, TXT["bye_t"], ORNG, L[1]["start"])
        # a little bowl of fruit gets a gentle rinse of water drops
        draw_at(ctx, BOWL[0], BOWL[1], lambda c: full_bowl(c, T), 1.15)
        drops(ctx, T, BOWL[0], 900, ramp(t, m0[0], m0[0] + 0.4) * (1 - ramp(t, m0[1], m0[1] + 0.5)))
        if t > m0[1]:
            sparkles(ctx, T, sc["start"] + m0[1], BOWL[0], 1050, 200, n=8)
        on = ramp(t, 0.2, 0.7)
        mattw(ctx, T, t, mo, x=170, s=0.75, ground=GROUND + 40, wave_on=on)
        bunny(ctx, 900, GROUND + 40, 0.56, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        if t > L[1]["start"]:
            floating_hearts(ctx, T, sc["start"] + L[1]["start"], 560, 1000, n=5, life=3.5)
            for i in range(10):
                p = ((T * 0.12 + i / 10) % 1)
                x = 120 + (i * 97) % 820 + math.sin(T + i) * 20
                y = 680 + p * 420
                star(ctx, x, y, 14 + (i % 3) * 5, T * 0.5 + i)
                ctx.set_source_rgba(*hexc(("#FFD45A", "#FFB3C6", "#9FD8FF")[i % 3], 0.85 * math.sin(p * pi))); ctx.fill()
    caption(ctx, sc, t)
