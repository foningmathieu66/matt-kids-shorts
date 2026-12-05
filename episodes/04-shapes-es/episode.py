"""Episodio 4 (español): Las Figuras con Matt (círculo, cuadrado, triángulo)."""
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

TITLE = "Las Figuras con Matt"
LANG = "es"
N, M = "ef_dora", "em_alex"   # narrator, Matt (Spanish)
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Same scenes, line indexes and "|" pieces as the English episode 4.
# "Your turn" questions end a scene; the answer opens the next scene in the same setting,
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "¡Hola, amigos! Este es Matt."),
    (1, M, "¡Hola! Hoy vamos a aprender tres figuras:|el círculo,|el cuadrado,|¡y el triángulo!"),
    (2, N, "Nuestra primera figura es el círculo. Es redondo y no tiene esquinas."),
    (2, N, "Dibujemos un círculo en el aire.|¡Vuelta,|y vuelta,|y vuelta!"),
    (3, N, "Una pelota es un círculo,|una galleta es un círculo,|¡y un reloj también es un círculo!"),
    (3, N, "Aquí hay tres figuras.|¿Puedes señalar el círculo?"),
    (4, N, "¡Sí! ¡Ese es el círculo!"),
    (4, N, "Nuestra siguiente figura es el cuadrado. Tiene cuatro lados.|Uno,|dos,|tres,|¡cuatro!"),
    (5, N, "Una ventana,|un regalo,|¡y un bloque de juguete son cuadrados!"),
    (5, M, "Los cuadrados tienen cuatro lados rectos."),
    (5, N, "¿Puedes contar los lados del cuadrado con Matt?"),
    (6, M, "Uno,|dos,|tres,|¡cuatro!"),
    (6, N, "¡Cuatro lados! ¡Qué bien cuentas!"),
    (6, N, "Nuestra tercera figura es el triángulo. Tiene tres lados.|Uno,|dos,|¡tres!"),
    (7, N, "Un triángulo tiene tres esquinas puntiagudas.|Uno,|dos,|¡tres!"),
    (7, N, "Una rebanada de pizza,|un gorro de fiesta,|¡y la vela de un barquito!"),
    (7, N, "¿Puedes decir triángulo con Matt?"),
    (8, M, "¡Triángulo!"),
    (8, N, "¡Muy bien! ¡Dijiste triángulo!"),
    (8, M, "¡Tres lados y tres esquinas!"),
    (9, N, "¡Juguemos con las figuras! Esta caja tiene tres huecos:|un círculo,|un cuadrado,|y un triángulo."),
    (9, N, "¿Dónde va el círculo?|¡En el hueco redondo!"),
    (10, N, "¿Dónde va el cuadrado?|¡En el hueco cuadrado!"),
    (10, N, "¿Y el triángulo?|¡En el hueco de triángulo!"),
    (10, M, "¡Lo logramos! ¡Todas las figuras caben!"),
    (11, N, "¡Miren! Construyamos una casita con figuras."),
    (11, N, "Un cuadrado para la casa,|un triángulo para el techo,|¡y un círculo para la ventana!"),
    (11, M, "¡Qué casita tan feliz!"),
    (12, N, "¡Vamos a recordar!|Círculo,|cuadrado,|¡y triángulo!"),
    (12, N, "¿Qué figuras puedes encontrar hoy?"),
    (12, M, "¡Círculo, cuadrado, triángulo! ¡Ya sé las figuras!"),
    (13, N, "¡Gracias por aprender las figuras con Matt y Bunny!"),
    (13, M, "¡Sigue aprendiendo, y recuerda ser amable! ¡Hasta la próxima!"),
]

CIR, SQU, TRI = "#EF6F6C", "#4A90D9", "#F5B82E"
TRI_T = "#D99A00"   # darker yellow for text on white
TEAL = "#2BA597"
BADGE_T = "#3A3348"

def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

def lend(sc, li):
    l = sc["lines"][li]; return l["start"] + l["dur"]

def kfrom(t, t0, d=0.45):
    return ease_out((t - t0) / d) if t >= t0 else 0.0

def pop(ctx, x, y, k, s, draw, alpha=1.0):
    """Draw `draw(ctx)` centred at x, y with a gentle grow-in."""
    if k <= 0 or alpha <= 0: return
    sc = s * (0.55 + 0.45 * ease_out(k))
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group(); draw(ctx); ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(1, k * 1.6) * alpha); ctx.restore()

def pulse(t, a, b):
    """Soft breathing scale while waiting for children to answer."""
    if a <= t < b:
        return 1 + 0.08 * math.sin(2 * pi * 1.0 * (t - a)) * ramp(t, a, a + 0.3)
    return 1.0

def glow(ctx, x, y, r, col, t, a, b):
    if not (a <= t < b): return
    k = ramp(t, a, a + 0.4) * (1 - ramp(t, b - 0.3, b))
    for rr, al in ((1.35, 0.12), (1.15, 0.18)):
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

def matt_wave(ctx, sc, t, T, x, s, a, b):
    on = ramp(t, a, a + 0.5) * (1 - ramp(t, b, b + 0.5))
    matt(ctx, x, GROUND, s, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mouth_at(sc, t))

# ---------------- shapes (drawn around the origin) ----------------
def shine(ctx, x, y, rx, ry):
    ellipse(ctx, x, y, rx, ry, 0.5); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()

def square_pts(a):
    return [(-a, -a), (a, -a), (a, a), (-a, a)]          # sides: top, right, bottom, left

def tri_pts(s):
    return [(-s * 1.05, s * 0.78), (0, -s * 1.0), (s * 1.05, s * 0.78)]   # sides: left, right, bottom

def circ(col, r):
    def d(ctx):
        ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); fs(ctx, col, lw=6)
        shine(ctx, -r * 0.38, -r * 0.42, r * 0.16, r * 0.26)
    return d

def sq(col, a):
    def d(ctx):
        rrect(ctx, -a, -a, 2 * a, 2 * a, max(8, a * 0.08)); fs(ctx, col, lw=6)
        shine(ctx, -a * 0.6, -a * 0.6, a * 0.14, a * 0.24)
    return d

def poly(ctx, pts):
    ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.close_path()

def tri(col, s):
    def d(ctx):
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        poly(ctx, tri_pts(s)); fs(ctx, col, lw=6)
        shine(ctx, -s * 0.25, s * 0.05, s * 0.1, s * 0.2)
    return d

def shape(kind, col=None, size=None):
    if kind == "c": return circ(col or CIR, size or 90)
    if kind == "s": return sq(col or SQU, size or 80)
    return tri(col or TRI, size or 95)

def badge(ctx, x, y, n, col, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); s = 0.6 + 0.4 * ease_out(k); ctx.scale(s, s)
    ctx.push_group()
    ctx.new_path(); ctx.arc(0, 0, 36, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.97); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(6); ctx.stroke()
    text(ctx, str(n), 0, 17, 46, BADGE_T)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def side_hi(ctx, cx, cy, pts, times, t, col, fade=1.0):
    """Light up side i (pts[i] -> pts[i+1]) at times[i] and put a number badge beside it."""
    n = len(pts)
    gx = sum(p[0] for p in pts) / n; gy = sum(p[1] for p in pts) / n
    for i, ti in enumerate(times):
        k = kfrom(t, ti, 0.4) * fade
        if k <= 0: continue
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(cx + x1, cy + y1); ctx.line_to(cx + x2, cy + y2)
        ctx.set_source_rgba(1, 1, 1, 0.85 * k); ctx.set_line_width(24); ctx.stroke()
        ctx.new_path(); ctx.move_to(cx + x1, cy + y1); ctx.line_to(cx + x2, cy + y2)
        ctx.set_source_rgba(*hexc("#FFE066", k)); ctx.set_line_width(12); ctx.stroke()
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        nx, ny = mx - gx, my - gy; ln = math.hypot(nx, ny) or 1
        badge(ctx, cx + mx + nx / ln * 66, cy + my + ny / ln * 66, i + 1, col, k)

def corner_hi(ctx, cx, cy, pts, times, t, T, col):
    n = len(pts); gx = sum(p[0] for p in pts) / n; gy = sum(p[1] for p in pts) / n
    for i, ti in enumerate(times):
        k = kfrom(t, ti, 0.4)
        if k <= 0: continue
        x, y = pts[i]
        star(ctx, cx + x, cy + y, 30 * (0.6 + 0.4 * k) * (1 + 0.06 * math.sin(T * 4 + i)), T * 0.5 + i)
        fs(ctx, "#FFE066", "#C98A00", 4)
        nx, ny = x - gx, y - gy; ln = math.hypot(nx, ny) or 1
        badge(ctx, cx + x + nx / ln * 62, cy + y + ny / ln * 62, i + 1, col, k)

# ---------------- props (drawn around the origin) ----------------
def cookie(ctx):
    ctx.new_path(); ctx.arc(0, 0, 80, 0, 2 * pi); fs(ctx, "#E2B072")
    for x, y in ((-30, -28), (25, -35), (-40, 20), (10, 8), (38, 30), (-8, 45), (48, -5)):
        ellipse(ctx, x, y, 9, 7, x * 0.02); ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.fill()
    shine(ctx, -30, -45, 12, 18)

def clock(ctx):
    ctx.new_path(); ctx.arc(0, 0, 82, 0, 2 * pi); fs(ctx, CIR, lw=6)
    ctx.new_path(); ctx.arc(0, 0, 64, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc("#4A3B35")); ctx.set_line_width(5)
    for i in range(12):
        a = i * pi / 6
        ctx.new_path(); ctx.move_to(52 * math.cos(a), 52 * math.sin(a)); ctx.line_to(58 * math.cos(a), 58 * math.sin(a)); ctx.stroke()
    ctx.set_line_width(7)
    ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(0, -40); ctx.stroke()
    ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(28, 10); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, 7, 0, 2 * pi); ctx.fill()

def window(ctx):
    rrect(ctx, -82, -82, 164, 164, 10); fs(ctx, SQU, lw=6)
    rrect(ctx, -64, -64, 128, 128, 6); ctx.set_source_rgba(*hexc("#CFEFFF")); ctx.fill()
    ctx.set_source_rgba(*hexc(SQU)); ctx.rectangle(-6, -64, 12, 128); ctx.fill(); ctx.rectangle(-64, -6, 128, 12); ctx.fill()
    ellipse(ctx, -36, -36, 10, 18, 0.5); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()

def present(ctx):
    rrect(ctx, -78, -70, 156, 156, 10); fs(ctx, "#5DB8F0", lw=6)
    ctx.set_source_rgba(*hexc("#F28CB1")); ctx.rectangle(-12, -70, 24, 156); ctx.fill(); ctx.rectangle(-78, -2, 156, 24); ctx.fill()
    for sgn in (-1, 1):
        ellipse(ctx, sgn * 30, -86, 30, 18, sgn * 0.35); fs(ctx, "#F28CB1", lw=4)
    ctx.new_path(); ctx.arc(0, -80, 12, 0, 2 * pi); fs(ctx, "#E86F9D", lw=4)

def toyblock(ctx):
    block(ctx, 0, 80, 160, "#7BC67B", "A")

def pizza(ctx):
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    poly(ctx, [(-78, -62), (78, -62), (0, 92)]); fs(ctx, "#FFD86B", lw=5)
    rrect(ctx, -88, -84, 176, 34, 16); fs(ctx, "#D9954A", lw=5)
    for x, y in ((-28, -25), (24, -18), (0, 28)):
        ctx.new_path(); ctx.arc(x, y, 13, 0, 2 * pi); ctx.set_source_rgba(*hexc("#E8504A")); ctx.fill()

def party_hat(ctx):
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    poly(ctx, [(-72, 80), (0, -88), (72, 80)]); fs(ctx, "#9B7BD9", lw=5)
    for x, y, c in ((-20, 40, "#FFE066"), (22, 10, "#FFB3C6"), (0, -30, "#9FD8FF"), (35, 58, "#9FD8FF"), (-38, 66, "#FFB3C6")):
        ctx.new_path(); ctx.arc(x, y, 9, 0, 2 * pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.new_path(); ctx.arc(0, -96, 18, 0, 2 * pi); fs(ctx, "#FFE066", lw=4)

def sailboat(ctx):
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, 40); ctx.line_to(0, -110); ctx.set_source_rgba(*hexc("#8A5A3A")); ctx.set_line_width(8); ctx.stroke()
    poly(ctx, [(8, -105), (8, 30), (82, 30)]); fs(ctx, TRI, lw=5)
    poly(ctx, [(-90, 44), (90, 44), (62, 86), (-62, 86)]); fs(ctx, "#E8504A", lw=5)

def card(kind, col, word, tcol):
    def d(ctx):
        rrect(ctx, -125, -160, 250, 320, 36); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.stroke()
        ctx.save(); ctx.translate(0, -40); shape(kind, col, {"c": 72, "s": 64, "t": 74}[kind])(ctx); ctx.restore()
        text(ctx, word, 0, 105, 50, tcol)
    return d

def mountains(ctx, k, T):
    if k <= 0: return
    ctx.push_group()
    for x, w, h, c in ((620, 240, 330, "#B9C6EC"), (860, 200, 260, "#C7D2F2"), (380, 180, 220, "#C7D2F2")):
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        top = 1440 - h
        poly(ctx, [(x - w, 1440), (x, top), (x + w, 1440)]); fs(ctx, c, "#8D9BC8", 4)
        poly(ctx, [(x - w * 0.24, top + h * 0.24), (x, top), (x + w * 0.24, top + h * 0.24), (x + w * 0.08, top + h * 0.2), (x - w * 0.1, top + h * 0.26)])
        ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k)

def rug(ctx, col="#F6D7C3"):
    ellipse(ctx, 540, 1490, 420, 55); ctx.set_source_rgba(*hexc(col, 0.9)); ctx.fill()
    ellipse(ctx, 540, 1490, 380, 42); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(5); ctx.stroke()

def table(ctx):
    for lx in (310, 750):
        rrect(ctx, lx, 1270, 26, 230, 8); fs(ctx, "#A86F42")
    rrect(ctx, 270, 1240, 540, 36, 14); fs(ctx, "#C98B55")

# shape sorter box: front face with three holes
BOX = dict(x=315, y=1150, w=450, h=300)
HOLES = {"c": (405, 1260), "s": (540, 1260), "t": (675, 1265)}
def sorter(ctx, t, hl):
    x, y, w, h = BOX["x"], BOX["y"], BOX["w"], BOX["h"]
    ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + 40, y - 50); ctx.line_to(x + w + 40, y - 50); ctx.line_to(x + w, y); ctx.close_path()
    fs(ctx, "#E9B97A")
    ctx.new_path(); ctx.move_to(x + w, y); ctx.line_to(x + w + 40, y - 50); ctx.line_to(x + w + 40, y + h - 50); ctx.line_to(x + w, y + h); ctx.close_path()
    fs(ctx, "#C98B55")
    rrect(ctx, x, y, w, h, 18); fs(ctx, "#DDA463")
    for kind, (hx, hy) in HOLES.items():
        col = {"c": CIR, "s": SQU, "t": TRI}[kind]
        k = hl.get(kind, 0)
        ctx.save(); ctx.translate(hx, hy)
        if k > 0:
            ctx.save(); ctx.scale(1.3, 1.3); ctx.push_group(); shape(kind, col, {"c": 46, "s": 40, "t": 48}[kind])(ctx)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(k); ctx.restore()
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        if kind == "c": ctx.new_path(); ctx.arc(0, 0, 46, 0, 2 * pi)
        elif kind == "s": rrect(ctx, -40, -40, 80, 80, 6)
        else: poly(ctx, tri_pts(48))
        ctx.set_source_rgba(*hexc("#5A3A28", 0.85)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
        ctx.restore()

def house(ctx, t, T, ks):
    """ks: (wall, roof, window) appear progress; pieces drop gently from above."""
    kw, kr, kc = ks
    def drop(k):
        return -260 * (1 - ease_out(k)) if k < 1 else 0
    if kw > 0:
        ctx.save(); ctx.translate(540, 1300 + drop(kw)); ctx.push_group()
        rrect(ctx, -160, -160, 320, 320, 12); fs(ctx, SQU, lw=6)
        rrect(ctx, 50, 30, 70, 130, 12); fs(ctx, "#C98B55", lw=4)
        ctx.new_path(); ctx.arc(66, 100, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE066")); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, kw * 2)); ctx.restore()
    if kr > 0:
        ctx.save(); ctx.translate(540, 1050 + drop(kr)); ctx.push_group()
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        poly(ctx, [(-205, 95), (0, -125), (205, 95)]); fs(ctx, TRI, lw=6)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, kr * 2)); ctx.restore()
    if kc > 0:
        ctx.save(); ctx.translate(460, 1250 + drop(kc)); ctx.push_group()
        ctx.new_path(); ctx.arc(0, 0, 52, 0, 2 * pi); fs(ctx, CIR, lw=5)
        ctx.new_path(); ctx.arc(0, 0, 38, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF3C4")); ctx.fill()
        ctx.set_source_rgba(*hexc(CIR)); ctx.rectangle(-4, -38, 8, 76); ctx.fill(); ctx.rectangle(-38, -4, 76, 8); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, kc * 2)); ctx.restore()

def title2(ctx, t, a_label, a_col, b_label, b_col, t_switch):
    """First banner, then a soft switch to the second banner at t_switch."""
    if t < t_switch:
        ctx.push_group(); title(ctx, a_label, t, a_col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, t_switch - 0.4, t_switch))
    else:
        title(ctx, b_label, t - t_switch + 0.1, b_col)

# ---------------- scenes ----------------
ROW = [("s", 300), ("c", 540), ("t", 780)]   # three-shape row for "point to the circle"
ROW_Y = 820

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    background(ctx, T)
    s = sc["scene"]; L = sc["lines"]
    D = sc["dur"]
    if s == 1:
        title(ctx, "Las Figuras con Matt", t, TEAL)
        mk = marks(sc, 1)
        for i, (kind, x) in enumerate((("c", 260), ("s", 540), ("t", 800))):
            pop(ctx, x, 770 + math.sin(T * 1.4 + i) * 8, kfrom(t, mk[i + 1] - 0.1, 0.5), 1.0, shape(kind))
        matt_wave(ctx, sc, t, T, 450, 1.0, 1.0, L[1]["start"] + 1.5)
        bk = kfrom(t, L[1]["start"] + 1.0, 0.8)
        if bk > 0:
            ctx.push_group()
            bunny(ctx, 850, GROUND, 0.78, T, wave=(1.2 + 0.3 * math.sin(T * 2 * pi * 0.8)) if t > lend(sc, 1) else None)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(bk)
    elif s == 2:
        title(ctx, "Círculo", t, CIR)
        cx, cy, r = 560, 880, 170
        t0 = L[0]["start"] + 0.4
        kt = ramp(t, t0, t0 + 2.4)
        fill = ramp(t, t0 + 2.3, t0 + 2.9)
        if kt > 0:
            ctx.save(); ctx.translate(cx, cy); ctx.push_group(); circ(CIR, r)(ctx); ctx.pop_group_to_source()
            ctx.paint_with_alpha(fill); ctx.restore()
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.new_path(); ctx.arc(cx, cy, r, -pi / 2, -pi / 2 + 2 * pi * kt)
            ctx.set_source_rgba(*hexc(CIR)); ctx.set_line_width(16); ctx.stroke()
            if kt < 1:
                a = -pi / 2 + 2 * pi * kt
                star(ctx, cx + r * math.cos(a), cy + r * math.sin(a), 24, T); fs(ctx, "#FFE066", "#C98A00", 3)
        # drawing in the air: a sparkle travels round and round
        a0 = L[1]["start"] + 0.2; a1 = lend(sc, 1) + 0.6
        air = ramp(t, a0, a0 + 0.5) * (1 - ramp(t, a1, a1 + 0.5))
        if air > 0:
            for j in range(10):
                tt = t - j * 0.07
                a = -pi / 2 + 2 * pi * 0.42 * max(0, tt - a0)
                ctx.new_path(); star(ctx, cx + (r + 70) * math.cos(a), cy + (r + 70) * math.sin(a), 22 - j * 1.6, T + j)
                ctx.set_source_rgba(*hexc(("#FFD45A", "#FFB3C6", "#9FD8FF")[j % 3], air * (1 - j / 10))); ctx.fill()
        swing = air * (0.5 * math.sin(2 * pi * 0.42 * (t - a0)))
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + air * 1.9 + swing, mouth=mouth_at(sc, t), look=0.4 * air)
        bunny(ctx, 880, GROUND, 0.78, T, wave=(1.4 + swing * 0.8) if air > 0.2 else None)
    elif s == 3:
        title(ctx, "Círculo", t, CIR)
        mk = marks(sc, 0)
        out = 1 - ramp(t, L[1]["start"] - 0.4, L[1]["start"] + 0.1)
        for i, (draw, x) in enumerate(((lambda c: (c.new_path(), ball(c, 0, 0, 80, pi * 0.5 + 0.15 * math.sin(T * 1.2))), 270),
                                       (cookie, 540), (clock, 805))):
            pop(ctx, x, 820 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i] + 0.15, 0.5), 1.0, draw, alpha=out)
        rk = kfrom(t, L[1]["start"] + 0.1, 0.6)
        q = marks(sc, 1)[1]
        wait = (q + 1.4, D + 1)
        for kind, x in ROW:
            if kind == "c":
                glow(ctx, x, ROW_Y, 105, CIR, t, *wait)
                ps = pulse(t, *wait)
            else:
                ps = 1
            pop(ctx, x, ROW_Y, rk, ps, shape(kind))
        mp = ramp(t, q, q + 0.5)
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + 1.3 * mp, mouth=mouth_at(sc, t))
        bunny(ctx, 880, GROUND, 0.78, T)
    elif s == 4:
        title2(ctx, t, "Círculo", CIR, "Cuadrado", SQU, L[1]["start"])
        sw = ramp(t, L[1]["start"] - 0.3, L[1]["start"] + 0.9)
        big = (540, 900)
        for kind, x in ROW:
            if kind == "s":
                xx = x + (big[0] - x) * sw; yy = ROW_Y + (big[1] - ROW_Y) * sw
                a = 80 + 80 * sw
                ctx.save(); ctx.translate(xx, yy); sq(SQU, a)(ctx); ctx.restore()
            else:
                al = 1 - ramp(t, L[1]["start"] - 0.4, L[1]["start"] + 0.2)
                ps = pulse(t, 0, L[0]["start"] + 0.2) if kind == "c" else 1
                pop(ctx, x, ROW_Y, 1, ps, shape(kind), alpha=al)
        sparkles(ctx, T, sc["start"] + L[0]["start"] + 0.2, 540, ROW_Y, 140)
        mk = marks(sc, 1)
        side_hi(ctx, big[0], big[1], square_pts(160), mk[1:], t, SQU)
        hb = hop_at(t, L[0]["start"] + 0.2, 16, 1.4)
        matt(ctx, 185, GROUND, 0.85, T, mouth=mouth_at(sc, t), hop=hb)
        bunny(ctx, 880, GROUND, 0.78, T, hop=hb, wave=(1.3 if hb > 0 else None))
    elif s == 5:
        title(ctx, "Cuadrado", t, SQU)
        rug(ctx, "#D6E6F7")
        mk = marks(sc, 0)
        out = 1 - ramp(t, L[2]["start"] - 0.4, L[2]["start"] + 0.1)
        for i, (draw, x) in enumerate(((window, 300), (present, 540), (toyblock, 780))):
            pop(ctx, x, 830 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i] + 0.15, 0.5), 1.0, draw, alpha=out)
        sk = kfrom(t, L[2]["start"] + 0.1, 0.6)
        wait = (lend(sc, 2) + 0.3, D + 1)
        glow(ctx, 540, 900, 200, SQU, t, *wait)
        pop(ctx, 540, 900, sk, pulse(t, *wait), sq(SQU, 160))
        hm = hop_at(t, L[1]["start"] + 0.1, 16, L[1]["dur"])
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + 1.3 * ramp(t, L[2]["start"], L[2]["start"] + 0.5),
             mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 880, GROUND, 0.78, T)
    elif s == 6:
        title2(ctx, t, "Cuadrado", SQU, "Triángulo", TRI_T, L[2]["start"])
        big = (540, 900)
        out = 1 - ramp(t, L[2]["start"] - 0.4, L[2]["start"] + 0.2)
        if out > 0:
            ctx.push_group()
            ctx.save(); ctx.translate(*big); sq(SQU, 160)(ctx); ctx.restore()
            side_hi(ctx, big[0], big[1], square_pts(160), marks(sc, 0), t, SQU)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(out)
        sparkles(ctx, T, sc["start"] + L[1]["start"] + 0.1, 540, 900, 200)
        tk = kfrom(t, L[2]["start"] + 0.1, 0.7)
        pop(ctx, big[0], big[1] + 20, tk, 1.0, tri(TRI, 180))
        side_hi(ctx, big[0], big[1] + 20, tri_pts(180), marks(sc, 2)[1:], t, TRI_T)
        count = ramp(t, L[0]["start"], L[0]["start"] + 0.4) * (1 - ramp(t, lend(sc, 0), lend(sc, 0) + 0.4))
        hb = hop_at(t, L[1]["start"] + 0.1, 16, 1.6)
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + 1.4 * count + 0.15 * count * math.sin(T * 5), mouth=mouth_at(sc, t), hop=hb)
        bunny(ctx, 880, GROUND, 0.78, T, hop=hb, wave=(1.3 if hb > 0 else None))
    elif s == 7:
        title(ctx, "Triángulo", t, TRI_T)
        big = (575, 900)
        out = 1 - ramp(t, L[1]["start"] - 0.5, L[1]["start"])
        back = kfrom(t, L[2]["start"] + 0.1, 0.6)
        wait = (lend(sc, 2) + 0.3, D + 1)
        if out > 0:
            ctx.push_group()
            ctx.save(); ctx.translate(*big); tri(TRI, 160)(ctx); ctx.restore()
            corner_hi(ctx, big[0], big[1], tri_pts(160), marks(sc, 0)[1:], t, T, TRI_T)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(out)
        mk = marks(sc, 1)
        out2 = 1 - ramp(t, L[2]["start"] - 0.4, L[2]["start"] + 0.1)
        for i, (draw, x) in enumerate(((pizza, 290), (party_hat, 540), (sailboat, 790))):
            pop(ctx, x, 860 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i] + 0.15, 0.5), 1.0, draw, alpha=out2)
        glow(ctx, big[0], big[1], 190, TRI, t, *wait)
        pop(ctx, big[0], big[1], back, pulse(t, *wait), tri(TRI, 170))
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + 1.3 * ramp(t, L[2]["start"], L[2]["start"] + 0.5), mouth=mouth_at(sc, t))
        bunny(ctx, 905, GROUND, 0.76, T)
    elif s == 8:
        title(ctx, "Triángulo", t, TRI_T)
        mountains(ctx, ramp(t, L[1]["start"] + 0.5, L[1]["start"] + 1.5), T)
        big = (540, 900)
        ctx.save(); ctx.translate(*big); s2 = pulse(t, 0, L[0]["start"] + 0.3); ctx.scale(s2, s2); tri(TRI, 170)(ctx); ctx.restore()
        sparkles(ctx, T, sc["start"] + L[0]["start"] + 0.3, big[0], big[1], 190)
        if t > L[2]["start"]:
            side_hi(ctx, big[0], big[1], tri_pts(170), [L[2]["start"] + 0.2, L[2]["start"] + 0.45, L[2]["start"] + 0.7], t, TRI_T)
        hm = hop_at(t, L[0]["start"], 20, 1.4)
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + 2.2 * ramp(t, L[0]["start"], L[0]["start"] + 0.3) * (1 - ramp(t, L[1]["start"] + 0.5, L[1]["start"] + 1)),
             mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 880, GROUND, 0.78, T, hop=hm * 0.9, wave=(1.3 if hm > 0 else None))
        floating_hearts(ctx, T, sc["start"] + L[1]["start"], 540, 1120, n=5)
    elif s in (9, 10):
        title(ctx, "Juego de Figuras", t, TEAL)
        rug(ctx)
        if s == 9:
            mk = marks(sc, 0)
            hl = {k: kfrom(t, mk[i + 1]) * (1 - ramp(t, mk[i + 1] + 1.2, mk[i + 1] + 1.8)) for i, k in enumerate("cst")}
            pk = kfrom(t, L[0]["start"] + 0.4, 0.6)
            times = {"c": marks(sc, 1)[1], "s": 1e9, "t": 1e9}
            qs = {"c": (L[1]["start"], marks(sc, 1)[1])}
        else:
            hl = {}; pk = 1
            times = {"c": -10, "s": marks(sc, 0)[1], "t": marks(sc, 1)[1]}
            qs = {"s": (L[0]["start"], marks(sc, 0)[1]), "t": (L[1]["start"], marks(sc, 1)[1])}
        sorter(ctx, t, hl)
        start = {"t": (310, 860), "c": (770, 850), "s": (540, 880)}
        size = {"c": 46, "s": 40, "t": 48}
        for kind in "tcs":
            t0 = times[kind]
            p = ease(ramp(t, t0, t0 + 1.0))
            sx, sy = start[kind]; ex, ey = HOLES[kind]
            x = sx + (ex - sx) * p; y = sy + (ey - sy) * p - 110 * math.sin(p * pi)
            sink = ramp(t, t0 + 0.9, t0 + 1.4)
            if sink >= 1: continue
            q = qs.get(kind, (-1, -1))
            glow(ctx, x, y, 80, "#FFFFFF", t, *q)
            ps = pulse(t, *q) if q[0] >= 0 else 1
            bob = math.sin(T * 1.6 + sx) * 5 * (1 - p)
            sc2 = ps * (1.9 - 0.75 * p)
            ctx.save(); ctx.translate(x, y + bob); ctx.scale(sc2, sc2)
            ctx.push_group(); shape(kind, None, size[kind])(ctx); ctx.pop_group_to_source()
            ctx.paint_with_alpha(min(1, pk * 1.6) * (1 - sink)); ctx.restore()
            sparkles(ctx, T, sc["start"] + t0 + 1.0, ex, ey, 80, n=5, life=1.8)
        hm = hop_at(t, L[2]["start"] + 0.1, 20, L[2]["dur"]) if s == 10 else 0
        matt(ctx, 150, GROUND, 0.75, T, right=0.25 + (2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4) if s == 10 else 0),
             mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 905, GROUND, 0.7, T, hop=hm * 0.9, wave=(1.3 if hm > 0 else None))
        if s == 10:
            floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.3, 540, 1000, n=5)
    elif s == 11:
        title(ctx, "Casita de Figuras", t, "#5CBF6A")
        mk = marks(sc, 1)
        ks = (kfrom(t, mk[0] + 0.1, 0.8), kfrom(t, mk[1] + 0.1, 0.8), kfrom(t, mk[2] + 0.1, 0.8))
        # dotted outline hints where the house will be
        hint = ramp(t, L[0]["start"] + 0.5, L[0]["start"] + 1.2) * (1 - ramp(t, mk[0], mk[0] + 0.5))
        if hint > 0:
            ctx.set_dash([18, 14]); ctx.set_line_width(6); ctx.set_source_rgba(1, 1, 1, 0.9 * hint)
            rrect(ctx, 380, 1140, 320, 320, 12); ctx.stroke()
            poly(ctx, [(335, 1145), (540, 925), (745, 1145)]); ctx.stroke(); ctx.set_dash([])
        house(ctx, t, T, ks)
        for i, (x, y) in enumerate(((540, 1300), (540, 1050), (460, 1250))):
            sparkles(ctx, T, sc["start"] + mk[i] + 0.9, x, y, 110, n=5, life=1.8)
        hm = hop_at(t, L[2]["start"] + 0.1, 18, L[2]["dur"] + 0.3)
        matt(ctx, 170, GROUND, 0.8, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 905, GROUND, 0.72, T, hop=hm * 0.9, wave=(1.3 if hm > 0 else None))
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.3, 560, 900, n=5)
    elif s == 12:
        title(ctx, "¡Vamos a recordar!", t, TEAL)
        mk = marks(sc, 0)
        for i, (kind, col, word, tc, x) in enumerate((("c", CIR, "círculo", CIR, 255), ("s", SQU, "cuadrado", SQU, 540), ("t", TRI, "triángulo", TRI_T, 825))):
            pop(ctx, x, 840 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i + 1] - 0.1, 0.5), 0.95, card(kind, col, word, tc))
        hm = hop_at(t, L[2]["start"] + 0.1, 16, L[2]["dur"])
        matt(ctx, 380, GROUND, 0.8, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 720, GROUND, 0.8, T, hop=hm * 0.9)
    elif s == 13:
        title(ctx, "¡Hasta la próxima!", t, "#F08A3C")
        for i in range(12):
            p = ((T * 0.12 + i / 12) % 1)
            x = 80 + (i * 83) % 860 + math.sin(T + i) * 20
            y = 660 + p * 620
            kind = "cst"[i % 3]
            ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(T * 0.6 + i) * 0.3)
            ctx.push_group(); shape(kind, None, {"c": 20, "s": 17, "t": 21}[kind])(ctx); ctx.pop_group_to_source()
            ctx.paint_with_alpha(0.85 * math.sin(p * pi)); ctx.restore()
        matt_wave(ctx, sc, t, T, 430, 1.0, 0.2, 99)
        bunny(ctx, 800, GROUND, 0.85, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
    caption(ctx, sc, t)
