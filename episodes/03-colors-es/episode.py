"""Episodio 3 (español): Los Colores con Matt (rojo, azul, amarillo)."""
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

TITLE = "Los Colores con Matt"
LANG = "es"
N, M = "ef_dora", "em_alex"   # narrator, Matt (Spanish)
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Same scenes, line indexes and "|" pieces as the English episode 3.
LINES = [
    (1, N, "¡Hola, amigos! Este es Matt."),
    (1, M, "¡Hola! Hoy vamos a aprender tres colores:|rojo,|azul,|¡y amarillo!"),
    (1, N, "Bunny también está aquí para aprender con nosotros."),
    (2, N, "Nuestro primer color es el rojo. ¡Mira esta pintura roja!"),
    (2, N, "Una manzana roja y brillante,|y una pelota roja que rebota."),
    (2, N, "Aquí viene un carrito rojo.|¿Puedes señalar el carrito rojo?"),
    (3, N, "¡Sí, lo encontraste! El carrito es rojo."),
    (3, M, "¡Rojo, rojo, rojo! ¡Me encanta el rojo!"),
    (3, N, "Una fresa jugosa también es roja. ¡Mmm!"),
    (4, N, "Nuestro siguiente color es el azul. ¡Mira arriba! El cielo grande es azul."),
    (4, N, "Y aquí hay un pajarito azul. ¡Pío, pío!"),
    (4, N, "Bunny tiene dos globos.|¿Puedes encontrar el globo azul?"),
    (5, N, "¡Sí! Ese globo es azul. ¡Hurra!"),
    (5, M, "El azul es tranquilo y fresco, como el cielo."),
    (5, N, "¡Mira! Un barco azul navega en el estanque."),
    (5, N, "Se desliza despacito sobre el agua."),
    (6, N, "Nuestro tercer color es el amarillo. ¡El sol es amarillo y brillante!"),
    (6, N, "Un plátano amarillo,|y un patito amarillo y esponjoso."),
    (6, N, "Aquí hay una estrella amarilla.|¿Puedes decir amarillo con Matt?"),
    (7, M, "¡Amarillo!"),
    (7, N, "¡Muy bien! ¡Dijiste amarillo!"),
    (7, N, "Un girasol alto también es amarillo."),
    (7, M, "¡El amarillo me hace sonreír!"),
    (8, N, "¡Vamos a jugar a emparejar! Aquí hay tres canastas:|roja,|azul,|y amarilla."),
    (8, N, "¿Dónde va la manzana?|¡En la canasta roja!"),
    (9, N, "¿Dónde va el pajarito?|¡En la canasta azul!"),
    (9, N, "¿Y el plátano?|¡En la canasta amarilla!"),
    (9, M, "¡Lo logramos! Cada color tiene su casa."),
    (9, N, "Rojo, azul y amarillo. ¡Muy bien emparejado, amigos!"),
    (10, N, "Ahora busquemos colores en el jardín."),
    (10, N, "Una flor roja,|una flor azul,|¡y una flor amarilla!"),
    (10, M, "¡Cuántos colores bonitos!"),
    (10, N, "Vamos a oler las flores. ¡Mmm, qué rico!"),
    (11, N, "¡Vamos a recordar!|Rojo,|azul,|¡y amarillo!"),
    (11, N, "Los colores están por todas partes. ¿Qué colores ves hoy?"),
    (11, M, "¡Rojo, azul y amarillo! ¡Ya sé mis colores!"),
    (12, N, "¡Gracias por aprender los colores con Matt y Bunny!"),
    (12, M, "¡Sigue aprendiendo, y recuerda ser amable! ¡Hasta la próxima!"),
]

RED, BLUE, YEL = "#E8504A", "#3D8BD9", "#F7C531"
YEL_T = "#E0A100"   # darker yellow for text on white
TEAL = "#2BA597"

def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

def lend(sc, li):
    l = sc["lines"][li]; return l["start"] + l["dur"]

def kfrom(t, t0, d=0.45):
    return ease_out((t - t0) / d) if t >= t0 else 0.0

def pop(ctx, x, y, k, s, draw, alpha=1.0):
    """Draw `draw(ctx)` centred at x, y with a gentle grow-in."""
    if k <= 0: return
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

# ---------------- props (drawn around the origin) ----------------
def splat(col):
    def d(ctx):
        ctx.new_path()
        ctx.new_sub_path(); ctx.arc(0, 0, 95, 0, 2 * pi)
        for i in range(8):
            a = i * pi / 4 + 0.2
            r = 26 + (i % 3) * 7
            ctx.new_sub_path(); ctx.arc(math.cos(a) * 92, math.sin(a) * 92, r, 0, 2 * pi)
        for dx, dy, r in ((-60, 130, 14), (70, -125, 11), (125, 60, 10)):
            ctx.new_sub_path(); ctx.arc(dx, dy, r, 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col)); ctx.fill()
        ellipse(ctx, -35, -38, 26, 16, -0.5); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()
    return d

def apple(ctx, r=48):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -r * 0.8); ctx.line_to(4, -r * 1.25)
    ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.set_line_width(8); ctx.stroke()
    ellipse(ctx, r * 0.35, -r * 1.1, r * 0.32, r * 0.16, -0.5); fs(ctx, "#6CC36A")
    ctx.new_path(); ctx.arc(-r * 0.38, 0, r * 0.72, 0, 2 * pi); ctx.new_sub_path(); ctx.arc(r * 0.38, 0, r * 0.72, 0, 2 * pi)
    ctx.set_source_rgba(*hexc(RED)); ctx.fill()
    ellipse(ctx, 0, r * 0.05, r * 1.05, r * 0.85); fs(ctx, RED)
    ellipse(ctx, -r * 0.4, -r * 0.3, r * 0.18, r * 0.28, 0.4); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()

def car(ctx):
    """Origin at the bottom centre (wheels touch y=0)."""
    rrect(ctx, -68, -150, 136, 70, 28); fs(ctx, RED)
    rrect(ctx, -54, -136, 48, 42, 12); fs(ctx, "#CFEFFF", lw=3)
    rrect(ctx, 6, -136, 48, 42, 12); fs(ctx, "#CFEFFF", lw=3)
    rrect(ctx, -118, -98, 236, 68, 28); fs(ctx, RED)
    ctx.new_path(); ctx.arc(104, -70, 10, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A")); ctx.fill()
    for wx in (-66, 66):
        ctx.new_path(); ctx.arc(wx, -28, 28, 0, 2 * pi); fs(ctx, "#4A4A55")
        ctx.new_path(); ctx.arc(wx, -28, 11, 0, 2 * pi); ctx.set_source_rgba(*hexc("#C9C9D2")); ctx.fill()

def strawberry(ctx):
    ctx.new_path(); ctx.move_to(0, 85)
    ctx.curve_to(-95, 20, -85, -65, 0, -55); ctx.curve_to(85, -65, 95, 20, 0, 85); ctx.close_path()
    fs(ctx, RED)
    for sx, sy in ((-35, -20), (0, -25), (35, -20), (-45, 15), (-12, 10), (22, 12), (48, 15), (-20, 45), (15, 45), (0, 68)):
        ellipse(ctx, sx, sy, 4, 6); ctx.set_source_rgba(*hexc("#FFE58A")); ctx.fill()
    star(ctx, 0, -60, 42); fs(ctx, "#6CC36A", lw=3)

def balloon_body(ctx, col):
    ellipse(ctx, 0, 0, 72, 90); fs(ctx, col)
    ctx.new_path(); ctx.move_to(-12, 98); ctx.line_to(12, 98); ctx.line_to(0, 84); ctx.close_path(); fs(ctx, col)
    ellipse(ctx, -26, -34, 14, 26, 0.4); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()

def bird(ctx):
    ctx.new_path(); ctx.move_to(-55, -5); ctx.line_to(-100, -32); ctx.line_to(-92, 10); ctx.close_path(); fs(ctx, "#2F6FB5")
    ellipse(ctx, 0, 0, 62, 46); fs(ctx, BLUE)
    ellipse(ctx, 8, 14, 38, 24); ctx.set_source_rgba(*hexc("#BFE0FF")); ctx.fill()
    ctx.new_path(); ctx.arc(46, -36, 33, 0, 2 * pi); fs(ctx, BLUE)
    ctx.new_path(); ctx.move_to(74, -44); ctx.line_to(102, -36); ctx.line_to(74, -28); ctx.close_path(); fs(ctx, "#F7A033", lw=3)
    ctx.new_path(); ctx.arc(54, -42, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()
    ctx.new_path(); ctx.arc(52, -45, 2.5, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ellipse(ctx, -12, -6, 34, 20, -0.3); fs(ctx, "#2F6FB5", lw=3)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc("#F7A033")); ctx.set_line_width(5)
    for lx in (-10, 12):
        ctx.new_path(); ctx.move_to(lx, 44); ctx.line_to(lx, 62); ctx.stroke()

def boat(ctx):
    """Origin at the waterline centre."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -40); ctx.line_to(0, -160); ctx.set_source_rgba(*hexc("#8A5A3A")); ctx.set_line_width(8); ctx.stroke()
    ctx.new_path(); ctx.move_to(8, -155); ctx.line_to(8, -55); ctx.line_to(78, -60); ctx.close_path(); fs(ctx, "#FFFFFF")
    ctx.new_path(); ctx.move_to(-100, -45); ctx.line_to(100, -45); ctx.line_to(66, 6); ctx.line_to(-66, 6); ctx.close_path(); fs(ctx, BLUE)

def banana(ctx):
    ctx.new_path(); ctx.move_to(-90, -40)
    ctx.curve_to(-60, 50, 60, 50, 90, -40); ctx.curve_to(50, 10, -50, 10, -90, -40); ctx.close_path()
    fs(ctx, YEL)
    for x, y in ((-90, -40), (90, -40)):
        ctx.new_path(); ctx.arc(x, y, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#7A5A3A")); ctx.fill()

def duck(ctx):
    ellipse(ctx, 0, 0, 78, 52); fs(ctx, YEL)
    ctx.new_path(); ctx.arc(42, -58, 40, 0, 2 * pi); fs(ctx, YEL)
    ellipse(ctx, 84, -50, 24, 11); fs(ctx, "#F7A033", lw=3)
    ctx.new_path(); ctx.arc(52, -66, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()
    ctx.new_path(); ctx.arc(50, -69, 2.5, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ellipse(ctx, -12, -4, 36, 22, 0.25); fs(ctx, "#F2B21E", lw=3)

def bigstar(ctx):
    star(ctx, 0, 0, 105); fs(ctx, YEL, "#C98A00", 6)
    ellipse(ctx, -22, -30, 12, 20, 0.5); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

def basket(col):
    def d(ctx):
        ctx.new_path(); ctx.move_to(-82, -112); ctx.line_to(82, -112); ctx.line_to(62, 0); ctx.line_to(-62, 0); ctx.close_path()
        fs(ctx, col)
        ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(5)
        for y in (-80, -50, -20):
            ctx.new_path(); ctx.move_to(-78 + (y + 112) * 0.15, y); ctx.line_to(78 - (y + 112) * 0.15, y); ctx.stroke()
        rrect(ctx, -92, -124, 184, 24, 12); fs(ctx, col)
    return d

def flower(ctx, x, ground, col, k, T, i, size=1.0):
    if k <= 0: return
    g = ease_out(k)
    h = 170 * g * size
    sway = math.sin(T * 1.5 + i) * 4 * g
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(x, ground); ctx.curve_to(x, ground - h * 0.5, x + sway, ground - h * 0.7, x + sway, ground - h)
    ctx.set_source_rgba(*hexc("#4FA65A")); ctx.set_line_width(10 * size); ctx.stroke()
    ellipse(ctx, x + 20 * g * size, ground - h * 0.45, 24 * g * size, 11 * g * size, -0.5); ctx.set_source_rgba(*hexc("#6CC36A")); ctx.fill()
    cx, cy = x + sway, ground - h
    pr = 26 * g * size
    for j in range(6):
        a = j * pi / 3 + T * 0.2
        ctx.new_path(); ctx.arc(cx + pr * 1.1 * math.cos(a), cy + pr * 1.1 * math.sin(a), pr * 0.85, 0, 2 * pi); fs(ctx, col, lw=3)
    ctx.new_path(); ctx.arc(cx, cy, pr * 0.8, 0, 2 * pi); fs(ctx, "#FFF3C4" if col != YEL else "#8A5A3A", lw=3)

def sunflower(ctx, x, ground, k, T):
    if k <= 0: return
    g = ease_out(k); h = 330 * g
    sway = math.sin(T * 1.2) * 5 * g
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(x, ground); ctx.curve_to(x, ground - h * 0.5, x + sway, ground - h * 0.7, x + sway, ground - h)
    ctx.set_source_rgba(*hexc("#4FA65A")); ctx.set_line_width(14); ctx.stroke()
    for side in (-1, 1):
        ellipse(ctx, x + side * 34 * g, ground - h * 0.4, 36 * g, 15 * g, side * 0.5); ctx.set_source_rgba(*hexc("#6CC36A")); ctx.fill()
    cx, cy = x + sway, ground - h
    for j in range(12):
        a = j * pi / 6 + T * 0.1
        ellipse(ctx, cx + 62 * g * math.cos(a), cy + 62 * g * math.sin(a), 30 * g, 15 * g, a); fs(ctx, YEL, lw=3)
    ctx.new_path(); ctx.arc(cx, cy, 46 * g, 0, 2 * pi); fs(ctx, "#8A5A3A", lw=3)

def card(col, word, tcol):
    def d(ctx):
        rrect(ctx, -125, -160, 250, 320, 36); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.stroke()
        ctx.new_path(); ctx.arc(0, -40, 72, 0, 2 * pi); fs(ctx, col)
        ellipse(ctx, -24, -66, 14, 22, 0.5); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
        text(ctx, word, 0, 105, 56, tcol)
    return d

def table(ctx):
    for lx in (310, 750):
        rrect(ctx, lx, 1270, 26, 230, 8); fs(ctx, "#A86F42")
    rrect(ctx, 270, 1240, 540, 36, 14); fs(ctx, "#C98B55")

def matt_wave(ctx, sc, t, T, x, s, a, b):
    on = ramp(t, a, a + 0.5) * (1 - ramp(t, b, b + 0.5))
    matt(ctx, x, GROUND, s, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mouth_at(sc, t))

def hop_at(t, t0, amp=18, dur=1.6):
    if t < t0 or t > t0 + dur: return 0.0
    return abs(math.sin((t - t0) * pi / 0.5)) * amp * (1 - ramp(t, t0 + dur - 0.3, t0 + dur))

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    background(ctx, T)
    s = sc["scene"]; L = sc["lines"]
    D = sc["dur"]
    if s == 1:
        title(ctx, "¡Los Colores!", t, TEAL)
        mk = marks(sc, 1)
        for i, (col, x) in enumerate(((RED, 260), (BLUE, 540), (YEL, 820))):
            pop(ctx, x, 760 + math.sin(T * 1.4 + i) * 8, kfrom(t, mk[i + 1] - 0.1, 0.5), 0.72, splat(col))
        matt_wave(ctx, sc, t, T, 470, 1.0, 1.0, L[1]["start"] + 1.5)
        bk = kfrom(t, L[2]["start"] - 0.2, 0.6)
        if bk > 0:
            bunny(ctx, 860, GROUND, 0.78, T, hop=(1 - bk) * 0, wave=(1.2 + 0.3 * math.sin(T * 2 * pi * 0.8)) if t > L[2]["start"] + 0.3 else None)
    elif s in (2, 3):
        title(ctx, "Rojo", t, RED)
        if s == 2:
            q = marks(sc, 2)[1]
            splat_k = kfrom(t, L[0]["start"] + L[0]["dur"] * 0.55, 0.6)
            straw_k = 0
            apple_k = kfrom(t, marks(sc, 1)[0]); ball_k = kfrom(t, marks(sc, 1)[1])
            cx = 560 + 620 * (1 - ease(ramp(t, L[2]["start"] - 0.2, L[2]["start"] + 2.0)))
            wait = (q + 1.2, D + 1)
            hm = 0; hb = 0
        else:
            q = -1
            splat_k = 1 - ramp(t, L[2]["start"] - 0.4, L[2]["start"] + 0.1)
            straw_k = kfrom(t, L[2]["start"] + 0.2, 0.6)
            apple_k = ball_k = 1; cx = 560
            wait = (-1, L[0]["start"] + 0.2)
            hm = hop_at(t, L[1]["start"] + 0.2, 20, L[1]["dur"])
            hb = hop_at(t, L[0]["start"] + 0.4, 16, 1.4)
        if splat_k > 0:
            pop(ctx, 540, 780, 1, 1.0, splat(RED), alpha=splat_k if s == 3 else 1) if s == 3 else pop(ctx, 540, 780, splat_k, 1.0, splat(RED))
        pop(ctx, 540, 790 + math.sin(T * 1.3) * 6, straw_k, 1.15, strawberry)
        pop(ctx, 430, 1090, apple_k, 1.15, apple)
        pop(ctx, 650, 1090, ball_k, 1.0, lambda c: ball(c, 0, 0, 55, pi * 0.5 + 0.15 * math.sin(T * 1.2)))
        # road strip
        rrect(ctx, 330, GROUND - 22, 470, 44, 22); ctx.set_source_rgba(*hexc("#D9CBB4", 0.8)); ctx.fill()
        if s == 2 and t >= L[2]["start"] - 0.2 or s == 3:
            glow(ctx, cx, GROUND - 80, 150, RED, t, *wait)
            if s == 2 and wait[0] <= t:
                ps = pulse(t, *wait)
            elif s == 3 and t < wait[1]:
                ps = pulse(t, 0, wait[1])
            else:
                ps = 1.0
            ctx.save(); ctx.translate(cx, GROUND + 2); ctx.scale(0.95 * ps, 0.95 * ps); car(ctx); ctx.restore()
        if s == 3:
            sparkles(ctx, T, sc["start"] + L[0]["start"] + 0.3, cx, GROUND - 90, 170)
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + (1.2 if (s == 2 and t > q) else 0) * ramp(t, q, q + 0.5) * (1 - ramp(t, D - 0.6, D)) if s == 2 else 0.25,
             mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 885, GROUND, 0.78, T, hop=hb, wave=(1.3 if hb > 0 else None))
    elif s in (4, 5):
        title(ctx, "Azul", t, BLUE)
        # balloons held by Bunny
        paw = (895, 1355)
        bl = [(RED, 700, 880), (BLUE, 845, 820)]
        if s == 4:
            splat_k = kfrom(t, L[0]["start"] + 0.6, 0.6) * (1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"] + 0.3))
            sky_k = ramp(t, L[0]["start"] + 1.6, L[0]["start"] + 2.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.8))
            bird_k = kfrom(t, L[1]["start"], 1.0)
            bal_k = kfrom(t, L[2]["start"], 0.8)
            q = marks(sc, 2)[1] + 1.2
            wait = (q, D + 1)
            pond_k = boat_k = 0; hb = 0
        else:
            splat_k = sky_k = 0
            bird_k = 1 - ramp(t, L[2]["start"] - 0.6, L[2]["start"])
            bal_k = 1
            wait = (-1, L[0]["start"] + 0.2)
            pond_k = kfrom(t, L[2]["start"] - 0.3, 0.7)
            boat_k = kfrom(t, L[2]["start"] + 0.2, 0.7)
            hb = hop_at(t, L[0]["start"] + 0.4, 16, 1.6)
        if sky_k > 0:   # soft blue sky shimmer
            g = cairo.LinearGradient(0, 0, 0, 1200)
            g.add_color_stop_rgba(0, *hexc("#5FA8EE", 0.35 * sky_k)); g.add_color_stop_rgba(1, *hexc("#5FA8EE", 0))
            ctx.set_source(g); ctx.rectangle(0, 0, W, 1200); ctx.fill()
        pop(ctx, 470, 800, splat_k, 1.0, splat(BLUE))
        if bird_k > 0:
            bx = 470 + (1 - ease_out(min(1, bird_k))) * -400 if s == 4 else 470
            by = 1080 + math.sin(T * 2.4) * 6
            ctx.save(); ctx.push_group(); ctx.translate(bx, by); bird(ctx); ctx.pop_group_to_source()
            ctx.paint_with_alpha(min(1, bird_k * 1.5)); ctx.restore()
        if bal_k > 0:
            ctx.push_group()
            for i, (col, x, y) in enumerate(bl):
                yy = y + (1 - ease_out(min(1, bal_k))) * 300 + math.sin(T * 1.4 + i) * 10
                xx = x + math.sin(T * 0.9 + i * 2) * 8
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.new_path(); ctx.move_to(xx, yy + 95 * 1.0)
                ctx.curve_to(xx - 10, yy + 250, paw[0] - 30, paw[1] - 150, paw[0], paw[1])
                ctx.set_source_rgba(*hexc("#8A7F78")); ctx.set_line_width(4); ctx.stroke()
                if col == BLUE:
                    glow(ctx, xx, yy, 110, BLUE, t, *wait)
                    ps = pulse(t, *wait) if s == 4 else (pulse(t, 0, wait[1]) if t < wait[1] else 1)
                else:
                    ps = 1
                ctx.save(); ctx.translate(xx, yy); ctx.scale(ps, ps); balloon_body(ctx, col); ctx.restore()
                if col == BLUE and s == 5:
                    sparkles(ctx, T, sc["start"] + L[0]["start"] + 0.3, xx, yy, 140)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, bal_k * 1.6))
        if pond_k > 0:
            ellipse(ctx, 540, 1455, 230 * pond_k, 50 * pond_k); fs(ctx, "#8FD0F2", "#5FA8D8", 4)
            ctx.set_source_rgba(1, 1, 1, 0.6 * pond_k); ctx.set_line_width(4)
            for i, (rx, ry) in enumerate(((60, 10), (110, 18))):
                ctx.save(); ctx.translate(620, 1462); ctx.scale(1, ry / rx); ctx.new_path()
                ctx.arc(0, 0, rx * (1 + 0.05 * math.sin(T * 2 + i)), pi * 1.1, pi * 1.9); ctx.restore(); ctx.stroke()
        if boat_k > 0:
            bx = 470 + 120 * ramp(t, L[2]["start"] + 0.2, D) + math.sin(T * 1.5) * 4
            ctx.save(); ctx.translate(bx, 1450 + math.sin(T * 2.0) * 3); ctx.rotate(math.sin(T * 1.6) * 0.04)
            s2 = 0.85 * (0.6 + 0.4 * ease_out(boat_k)); ctx.scale(s2, s2)
            ctx.push_group(); boat(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, boat_k * 1.6)); ctx.restore()
        hm = hop_at(t, L[1]["start"] + 0.2, 0, 1) if s == 5 else 0
        up = ramp(t, L[0]["start"] + 1.8, L[0]["start"] + 2.6) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.6)) if s == 4 else 0
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + 2.3 * up, look=0.6 * up, mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 870, GROUND, 0.78, T, hop=hb)
    elif s in (6, 7):
        title(ctx, "Amarillo", t, YEL_T)
        if s == 6:
            sun_k = ramp(t, L[0]["start"] + 2.0, L[0]["start"] + 2.6) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.6))
            splat_k = kfrom(t, L[0]["start"] + 0.5, 0.6) * (1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"] + 0.3))
            ban_k = kfrom(t, marks(sc, 1)[0]); duck_k = kfrom(t, marks(sc, 1)[1])
            star_k = kfrom(t, L[2]["start"] + 0.1, 0.6)
            wait = (marks(sc, 2)[1] + 1.2, D + 1)
            flower_k = 0; hm = 0
        else:
            sun_k = splat_k = 0; ban_k = duck_k = star_k = 1
            wait = (-1, L[0]["start"] + 0.1)
            flower_k = ramp(t, L[2]["start"], L[2]["start"] + 1.8)
            hm = hop_at(t, L[3]["start"] + 0.1, 20, L[3]["dur"] + 0.3)
        if sun_k > 0:
            for r, a in ((260, 0.16), (210, 0.22)):
                ctx.new_path(); ctx.arc(900, 330, r * (1 + 0.04 * math.sin(T * 3)), 0, 2 * pi)
                ctx.set_source_rgba(*hexc("#FFE58A", a * sun_k)); ctx.fill()
        pop(ctx, 540, 790, splat_k, 1.0, splat(YEL))
        if star_k > 0:
            sy = 800 + math.sin(T * 1.2) * 8
            glow(ctx, 540, sy, 140, YEL, t, *wait)
            if s == 6:
                ps = pulse(t, *wait)
            else:
                ps = pulse(t, 0, wait[1]) if t < wait[1] else 1
            sk = star_k if s == 7 else star_k
            ctx.save(); ctx.translate(540, sy); ctx.rotate(math.sin(T * 0.8) * 0.06)
            sc2 = ps * (0.55 + 0.45 * ease_out(sk)) * (0.85 if s == 6 else 0.85 - 0.25 * ramp(t, L[2]["start"] - 0.4, L[2]["start"] + 0.4))
            ctx.scale(sc2, sc2); ctx.push_group(); bigstar(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, sk * 1.6)); ctx.restore()
            if s == 7:
                sparkles(ctx, T, sc["start"] + L[0]["start"] + 0.2, 540, sy, 160)
        bxy = (445, 1010) if s == 6 else (445 - 40 * ramp(t, L[2]["start"] - 0.4, L[2]["start"] + 0.4), 1010)
        pop(ctx, bxy[0], bxy[1], ban_k, 0.9, banana)
        pop(ctx, 700, 1020 + math.sin(T * 1.8) * 5, duck_k, 0.9, duck)
        sunflower(ctx, 545, GROUND - 20, flower_k, T)
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + 2.2 * ramp(t, L[3]["start"], L[3]["start"] + 0.4) if s == 7 else 0.25,
             mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 880, GROUND, 0.78, T, hop=hm * 0.9, wave=(1.3 if hm > 0 else None))
    elif s in (8, 9):
        title(ctx, "¡A Emparejar!", t, TEAL)
        table(ctx)
        bx = {RED: 385, BLUE: 540, YEL: 695}
        if s == 8:
            mk = marks(sc, 0)
            bk = {RED: kfrom(t, mk[1]), BLUE: kfrom(t, mk[2]), YEL: kfrom(t, mk[3])}
        else:
            bk = {RED: 1, BLUE: 1, YEL: 1}
        # items: start row y=820 in mixed order, each moves into its basket on the answer
        items_k = kfrom(t, L[0]["start"] + 0.3, 0.6) if s == 8 else 1
        def move(t0, sx, sy, ex, ey):
            p = ease(ramp(t, t0, t0 + 1.1))
            arc_y = -120 * math.sin(p * pi)
            return sx + (ex - sx) * p, sy + (ey - sy) * p + arc_y, p
        if s == 8:
            a_t = marks(sc, 1)[1]; b_t = c_t = 1e9
            a_q = (L[1]["start"], a_t)
            b_q = c_q = (-1, -1)
        else:
            a_t = -10; b_t = marks(sc, 0)[1]; c_t = marks(sc, 1)[1]
            a_q = (-1, -1); b_q = (L[0]["start"], b_t); c_q = (L[1]["start"], c_t)
        BY = 1240 - 70   # item resting height inside basket
        for col in (RED, BLUE, YEL):   # basket backs
            pop(ctx, bx[col], 1240, bk[col], 1.0, basket(col))
        ax, ay, ap = move(a_t, 700, 840, bx[RED], BY)
        brx, bry, bp = move(b_t, 380, 840, bx[BLUE], BY - 10)
        nx, ny, np_ = move(c_t, 540, 860, bx[YEL], BY + 10)
        def item(x, y, q, draw, sz):
            k = items_k
            if k <= 0: return
            ps = pulse(t, *q) if q[0] >= 0 else 1
            glow(ctx, x, y, 90, "#FFFFFF", t, *q)
            ctx.save(); ctx.translate(x, y + math.sin(T * 1.6 + x) * 4 * (y < 1000)); sc2 = sz * ps * (0.55 + 0.45 * ease_out(k))
            ctx.scale(sc2, sc2); ctx.push_group(); draw(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()
        item(ax, ay, a_q, apple, 1.0)
        item(brx, bry, b_q, bird, 0.8)
        item(nx, ny, c_q, banana, 0.75)
        # basket fronts (rim) so items sit inside
        for col in (RED, BLUE, YEL):
            if bk[col] <= 0: continue
            ctx.save(); ctx.translate(bx[col], 1240); sc2 = 0.55 + 0.45 * ease_out(bk[col]); ctx.scale(sc2, sc2)
            ctx.push_group()
            ctx.new_path(); ctx.move_to(-80, -70); ctx.line_to(80, -70); ctx.line_to(62, 0); ctx.line_to(-62, 0); ctx.close_path(); fs(ctx, col)
            ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(5)
            for y in (-45, -20):
                ctx.new_path(); ctx.move_to(-74 + (y + 70) * 0.2, y); ctx.line_to(74 - (y + 70) * 0.2, y); ctx.stroke()
            rrect(ctx, -88, -82, 176, 22, 11); fs(ctx, col)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, bk[col] * 1.6)); ctx.restore()
        for tt, col in ((a_t, RED), (b_t, BLUE), (c_t, YEL)):
            sparkles(ctx, T, sc["start"] + tt + 1.1, bx[col], 1120, 90, n=5, life=1.8)
        hm = hop_at(t, L[2]["start"] + 0.2, 20, L[2]["dur"]) if s == 9 else 0
        matt(ctx, 150, GROUND, 0.75, T, right=0.25 + (2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4) if s == 9 else 0),
             mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 905, GROUND, 0.7, T, hop=hm * 0.9, wave=(1.3 if hm > 0 else None))
        if s == 9:
            floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.5, 540, 1000, n=5)
    elif s == 10:
        title(ctx, "¡A Buscar Colores!", t, "#5CBF6A")
        mk = marks(sc, 1)
        cols = [(RED, 360, 0), (BLUE, 540, 1), (YEL, 720, 2), (RED, 450, 0), (BLUE, 630, 1), (YEL, 810, 2)]
        for i, (col, x, j) in enumerate(cols):
            if i < 3:
                k = ramp(t, mk[j] - 0.1, mk[j] + 0.9)
                glow(ctx, x, GROUND - 190, 70, col, t, mk[j], mk[j] + 1.4)
                flower(ctx, x, GROUND + 15, col, k, T, i, 1.1)
            else:
                k = ramp(t, L[2]["start"] - 0.3, L[2]["start"] + 0.9)
                flower(ctx, x, GROUND + 60, col, k, T, i, 0.7)
        hm = hop_at(t, L[2]["start"] + 0.1, 18, L[2]["dur"] + 0.4)
        matt(ctx, 170, GROUND, 0.82, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 905, GROUND, 0.72, T, hop=hm * 0.9, wave=(1.3 if hm > 0 else None))
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.4, 560, 1050, n=5)
    elif s == 11:
        title(ctx, "¡Vamos a Recordar!", t, TEAL)
        mk = marks(sc, 0)
        for i, (col, word, tc, x) in enumerate(((RED, "rojo", RED, 255), (BLUE, "azul", BLUE, 540), (YEL, "amarillo", YEL_T, 825))):
            pop(ctx, x, 830 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i + 1] - 0.1, 0.5), 0.95, card(col, word, tc))
        hm = hop_at(t, L[2]["start"] + 0.1, 16, L[2]["dur"])
        matt(ctx, 380, GROUND, 0.8, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 720, GROUND, 0.8, T, hop=hm * 0.9)
    elif s == 12:
        title(ctx, "¡Hasta la Próxima!", t, "#F08A3C")
        for i in range(12):
            p = ((T * 0.12 + i / 12) % 1)
            x = 80 + (i * 83) % 920 + math.sin(T + i) * 20
            y = 640 + p * 640
            star(ctx, x, y, 16 + (i % 3) * 5, T * 0.5 + i)
            ctx.set_source_rgba(*hexc((YEL, "#FF8FA8", "#9FD8FF")[i % 3], 0.85 * math.sin(p * pi))); ctx.fill()
        matt_wave(ctx, sc, t, T, 430, 1.0, 0.2, 99)
        bunny(ctx, 820, GROUND, 0.85, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
    caption(ctx, sc, t)
