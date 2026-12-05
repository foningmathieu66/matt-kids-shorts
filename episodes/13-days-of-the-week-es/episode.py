"""Episodio 13 (español): Los Días de la Semana con Matt — un cuentito: Bunny espera el pícnic del sábado."""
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

TITLE = "Los Días de la Semana con Matt"
LANG = "es"
N, M = "ef_dora", "em_alex"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Same scenes, line indexes and "|" pieces as the English episode 13.
LINES = [
    (1, N, "¡Hola, amigos! Este es Matt."),
    (1, M, "¡Hola! ¡Hoy vamos a aprender los días de la semana!"),
    (1, N, "¡Y aquí viene Bunny!"),
    (2, N, "Bunny tiene una canasta de pícnic."),
    (2, M, "¡Nuestro pícnic es el sábado!"),
    (2, N, "Bunny pregunta,|¿ya es sábado?"),
    (2, M, "Todavía no, Bunny.|Tenemos que esperar."),
    (3, N, "Una semana tiene siete días.|¡Vamos a contarlos!"),
    (3, M, "Uno,|dos,|tres,|cuatro,|cinco,|seis,|¡siete!"),
    (4, N, "¡Matt tiene una idea!"),
    (4, M, "¡Hagamos un tren de la semana!|Un vagón para cada día."),
    (4, N, "Cada día,|Bunny pone una estrella en un vagón."),
    (5, N, "Hoy es lunes.|Bunny pinta un dibujo."),
    (5, M, "¡Lunes!|¡Una estrella!"),
    (5, N, "¿Ya es sábado?|¡Todavía no!"),
    (6, N, "Luego viene el martes.|Llueve.|¡Plic,|plac!"),
    (6, M, "¡Martes!|¡Dos estrellas!"),
    (6, N, "Después viene el miércoles.|Hacen una torre muy alta."),
    (6, M, "¡Miércoles!|¡Tres estrellas!"),
    (7, N, "El miércoles terminó.|¿Qué día viene después?"),
    (7, M, "¿Lo puedes decir?"),
    (8, N, "A ver.|¡Jueves!|¡Muy bien!"),
    (8, N, "El jueves,|hornean ricos panquecitos."),
    (8, M, "¡Jueves!|¡Cuatro estrellas!"),
    (9, N, "El viernes,|leen un cuento."),
    (9, M, "¡Viernes!|¡Cinco estrellas!"),
    (9, M, "¿Qué día viene después del viernes?"),
    (10, N, "A ver.|¡Sábado!|¡Día de pícnic!"),
    (10, M, "¡Hurra!|Esperamos,|¡día a día!"),
    (10, N, "¡Seis estrellas en el tren!"),
    (11, N, "Y luego viene el domingo,|un día tranquilo y acogedor."),
    (11, M, "¡Domingo!|¡Siete estrellas!"),
    (11, N, "Y la semana empieza otra vez,|¡con el lunes!"),
    (12, N, "¡Vamos a recordar!|Una semana tiene siete días."),
    (12, M, "¡Dilos conmigo!"),
    (12, N, "Lunes.|Martes.|Miércoles.|Jueves.|Viernes.|Sábado.|Domingo."),
    (13, N, "Día a día,|la semana da vueltas y vueltas."),
    (13, M, "¡Sigue aprendiendo, y recuerda ser amable! ¡Hasta la próxima!"),
]

# on-screen words
TXT = dict(
    title="¡Días de la Semana!", basket_t="¿Día de Pícnic?", sat="¡Sábado!", yet="¿Ya es sábado?", notyet="¡Todavía no!",
    seven_t="7 Días en una Semana", count=["1", "2", "3", "4", "5", "6", "7"], seven="¡7 días!",
    idea_t="¡El Tren de la Semana!", idea="¡Idea!", star_each="¡Una estrella al día!",
    short=["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"],
    days=["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"],
    paint="¡a pintar!", rain="¡plic, plac!", tower="¡una torre alta!", muffins="¡panquecitos!", story="¡un cuento!",
    stars=["¡1 estrella!", "¡2 estrellas!", "¡3 estrellas!", "¡4 estrellas!", "¡5 estrellas!", "¡6 estrellas!", "¡7 estrellas!"],
    next_t="¿Qué Día Sigue?", yourturn="¡Tu Turno!", great="¡Muy bien!",
    waiting="esperando con calma", picnic_t="¡Día de Pícnic!", hooray="¡Hurra!",
    cozy="tranquilo y acogedor", again="¡otra vez!",
    rem_t="¡Vamos a Recordar!", week7="7 días en una semana", bye_t="¡Adiós, Amigos!",
)

DAYC = ["#E8504A", "#F28A2E", "#F2C230", "#4DB35E", "#3D8BD9", "#8E6BD1", "#E86A9E"]   # car colours
DAYT = ["#D9443E", "#E0742A", "#C99A0E", "#3FA34D", "#3D8BD9", "#7E5BC4", "#D9517C"]   # text colours
RED = "#D9534A"
BLUE = "#3D8BD9"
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


# ---------------- layout ----------------
MX, MS = 175, 0.7
BX, BS = 900, 0.52
TRY = 1010            # bottom of the train wheels
ENG_X = 36            # engine left edge
CAR_W, CAR_STEP, CAR_X0 = 104, 110, 166
PROP = (540, 1300)    # where the day's activity sits

def car_cx(i):
    return CAR_X0 + i * CAR_STEP + CAR_W / 2

# ---------------- the living room ----------------
WALL_DOTS = [(int(x), int(y)) for x, y in zip(np.random.default_rng(21).uniform(30, 1050, 40), np.random.default_rng(22).uniform(620, 1360, 40))]

def window(ctx, T, mood="sun", rain=0.0):
    x, y, w, h = 745, 640, 205, 190
    # curtains behind the frame edges
    rrect(ctx, x - 22, y - 16, w + 44, h + 32, 20); fs(ctx, "#FFFFFF", "#B08A66", 5)
    ctx.save(); rrect(ctx, x, y, w, h, 12); ctx.clip()
    g = cairo.LinearGradient(0, y, 0, y + h)
    if mood == "evening":
        g.add_color_stop_rgb(0, *hexc("#F7B98A")[:3]); g.add_color_stop_rgb(1, *hexc("#FFE2B8")[:3])
    elif mood == "night":
        g.add_color_stop_rgb(0, *hexc("#3D4F8C")[:3]); g.add_color_stop_rgb(1, *hexc("#6C7FB8")[:3])
    else:
        g.add_color_stop_rgb(0, *hexc("#9FD3F5")[:3]); g.add_color_stop_rgb(1, *hexc("#DFF2FF")[:3])
    ctx.set_source(g); ctx.paint()
    if rain > 0:   # soft grey wash for a rainy day
        ctx.set_source_rgba(*hexc("#9AA6B5", 0.55 * rain)); ctx.paint()
    if mood == "night":
        ctx.new_path(); ctx.arc(x + 150, y + 60, 34, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF3C4")); ctx.fill()
        for i in range(6):
            sx = x + 20 + (i * 47) % 170; sy = y + 25 + (i * 61) % 140
            star(ctx, sx, sy, 7 + 3 * math.sin(T * 2 + i), 0); ctx.set_source_rgba(1, 1, 0.85, 0.9); ctx.fill()
    else:
        sunx, suny = x + 150, y + 60
        a_sun = 1 - rain
        if mood == "evening": suny = y + 140
        ctx.new_path(); ctx.arc(sunx, suny, 38, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A", a_sun)); ctx.fill()
        for i, (cx, cy, s) in enumerate(((x + 60, y + 90, 1.0), (x + 170, y + 150, 0.8))):
            cx = cx + ((T * 6 + i * 50) % 120) - 40
            ctx.set_source_rgba(*(hexc("#C9D1DB") if rain > 0.5 else (1, 1, 1, 0.95)))
            for dx, dy, r in ((0, 0, 28), (28, -12, 32), (58, 0, 28)):
                ctx.new_path(); ctx.arc(cx + dx * s, cy + dy * s, r * s, 0, 2 * pi); ctx.fill()
        if rain > 0:
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(4)
            for i in range(22):
                px = x + (i * 37) % w + 5
                py = y + ((T * 260 + i * 53) % (h + 40)) - 20
                ctx.new_path(); ctx.move_to(px, py); ctx.line_to(px - 4, py + 18)
                ctx.set_source_rgba(*hexc("#5C8FD6", 0.8 * rain)); ctx.stroke()
    ctx.restore()
    # window cross
    ctx.set_source_rgba(*hexc("#FFFFFF")); ctx.rectangle(x + w / 2 - 6, y, 12, h); ctx.fill()
    ctx.rectangle(x, y + h / 2 - 6, w, 12); ctx.fill()
    # curtains
    for side in (-1, 1):
        cx = x - 10 if side < 0 else x + w + 10
        ctx.new_path(); ctx.move_to(cx, y - 24)
        ctx.curve_to(cx - side * 50, y + 60, cx + side * 10, y + 150, cx - side * 40, y + h + 30)
        ctx.line_to(cx + side * 28, y + h + 30); ctx.line_to(cx + side * 28, y - 24); ctx.close_path()
        fs(ctx, "#F4A7B9", "#C9788C", 4)
    rrect(ctx, x - 60, y - 34, w + 120, 16, 8); fs(ctx, "#B08A66", "#8A6A4E", 3)

def room(ctx, T, mood="sun", rain=0.0, lamp=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1380)
    if mood in ("evening", "night"):
        g.add_color_stop_rgb(0, *hexc("#F6DCC0")[:3]); g.add_color_stop_rgb(1, *hexc("#F2CFAE")[:3])
    else:
        g.add_color_stop_rgb(0, *hexc("#FFF4E3")[:3]); g.add_color_stop_rgb(1, *hexc("#FCE6CB")[:3])
    ctx.set_source(g); ctx.paint()
    for i, (x, y) in enumerate(WALL_DOTS):
        ctx.new_path(); ctx.arc(x, y, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc(("#F7C9A8", "#CDE7D8", "#D8E3F7")[i % 3], 0.7)); ctx.fill()
    # framed heart picture
    rrect(ctx, 90, 650, 180, 150, 14); fs(ctx, "#FFFFFF", "#B08A66", 6)
    heart(ctx, 180, 722, 34); ctx.set_source_rgba(*hexc("#F28C9B")); ctx.fill()
    window(ctx, T, mood, rain)
    # floor
    ctx.new_path(); ctx.rectangle(0, 1380, W, H - 1380); ctx.set_source_rgba(*hexc("#E3B98C")); ctx.fill()
    ctx.set_source_rgba(*hexc("#C99D70", 0.6)); ctx.set_line_width(3)
    for y in (1450, 1560, 1690, 1830):
        ctx.new_path(); ctx.move_to(0, y); ctx.line_to(W, y); ctx.stroke()
    ctx.new_path(); ctx.rectangle(0, 1372, W, 14); ctx.set_source_rgba(*hexc("#FFFFFF", 0.85)); ctx.fill()
    ellipse(ctx, 540, 1520, 470, 80); ctx.set_source_rgba(*hexc("#9ED9CF", 0.75)); ctx.fill()
    ellipse(ctx, 540, 1520, 400, 60); ctx.set_source_rgba(*hexc("#BDE8E0", 0.75)); ctx.fill()
    # shelf for the week train
    rrect(ctx, 16, TRY, 960, 26, 8); fs(ctx, "#C48B5A", "#8A5E3A", 4)
    for bx in (80, 900):
        ctx.new_path(); ctx.move_to(bx, TRY + 26); ctx.line_to(bx + 30, TRY + 26); ctx.line_to(bx, TRY + 70); ctx.close_path()
        fs(ctx, "#B67C4C", "#8A5E3A", 3)
    if lamp > 0:   # warm lamp glow for a cozy evening
        for r, a in ((420, 0.12), (280, 0.16)):
            ctx.new_path(); ctx.arc(540, 1250, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD98A", a * lamp)); ctx.fill()

def meadow(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, 1000)
    g.add_color_stop_rgb(0, *hexc("#A9DBFA")[:3]); g.add_color_stop_rgb(1, *hexc("#EAF7FF")[:3])
    ctx.set_source(g); ctx.paint()
    for r, a in ((170, 0.12), (125, 0.2)):
        ctx.new_path(); ctx.arc(860, 700, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(860, 700, 85, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    for i, (x0, y, s) in enumerate(((120, 660, 0.9), (520, 760, 0.7))):
        x = (x0 + T * 8) % 1300 - 150
        ctx.set_source_rgba(1, 1, 1, 0.95)
        for dx, dy, r in ((0, 0, 50), (50, -22, 58), (104, 0, 50)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 960)
    ctx.curve_to(300, 900, 700, 930, 1080, 950); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(*hexc("#9AD88E")); ctx.fill()
    for tx, ty, s in ((120, 930, 1.0), (980, 940, 0.8)):
        rrect(ctx, tx - 16 * s, ty - 90 * s, 32 * s, 100 * s, 10); fs(ctx, "#9C6B45", "#6B4A3A", 3)
        for dx, dy, r in ((0, -150, 80), (-55, -110, 60), (55, -110, 60)):
            ctx.new_path(); ctx.arc(tx + dx * s, ty + dy * s, r * s, 0, 2 * pi); ctx.set_source_rgba(*hexc("#6DBB64")); ctx.fill()
    # toy track on the grass
    ctx.new_path(); ctx.rectangle(16, TRY + 2, 960, 10); ctx.set_source_rgba(*hexc("#A07850")); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1280, W, H - 1280); ctx.set_source_rgba(*hexc("#86CC7C")); ctx.fill()
    for i in range(18):
        x = 40 + (i * 131) % 1000; y = 1060 + (i * 89) % 220
        sway = math.sin(T * 1.3 + i) * 2
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + sway + 8 * math.cos(a), y + 8 * math.sin(a), 6, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(("#FFFFFF", "#FFD3E0", "#FFF3A0")[i % 3])); ctx.fill()
        ctx.new_path(); ctx.arc(x + sway, y, 5, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()

# ---------------- the week train ----------------
def engine(ctx, x, T, chug=0.0):
    y = TRY
    bob = math.sin(T * 8) * 2 * chug
    ctx.save(); ctx.translate(0, bob)
    rrect(ctx, x + 6, y - 84, 82, 64, 14); fs(ctx, "#2BB3A3")
    rrect(ctx, x + 64, y - 128, 52, 108, 12); fs(ctx, "#239C8E")
    rrect(ctx, x + 74, y - 116, 32, 30, 8); fs(ctx, "#DFF4FF", lw=3)
    rrect(ctx, x + 18, y - 120, 26, 40, 6); fs(ctx, "#4A4A5A")
    rrect(ctx, x + 10, y - 128, 42, 14, 6); fs(ctx, "#4A4A5A")
    rrect(ctx, x + 56, y - 140, 68, 16, 8); fs(ctx, "#E8504A")
    ctx.new_path(); ctx.arc(x + 4, y - 50, 12, 0, 2 * pi); fs(ctx, "#FFE27A", lw=3)
    ctx.restore()
    for wx, r in ((x + 30, 18), (x + 92, 18)):
        ctx.new_path(); ctx.arc(wx, y - r, r, 0, 2 * pi); fs(ctx, "#4A4A5A")
        ctx.new_path(); ctx.arc(wx, y - r, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD45A")); ctx.fill()
    # gentle puffs
    for i in range(3):
        p = ((T * 0.6 + i / 3) % 1)
        ctx.new_path(); ctx.arc(x + 31 + p * 50, y - 138 - p * 110, 14 + p * 22, 0, 2 * pi)
        ctx.set_source_rgba(1, 1, 1, 0.75 * (1 - p)); ctx.fill()

def sticker(ctx, x, y, r, T=0.0):
    star(ctx, x, y, r, math.sin(T * 2) * 0.08); fs(ctx, "#FFD45A", "#C9961A", 3)
    star(ctx, x - r * 0.12, y - r * 0.12, r * 0.35, 0); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

def car(ctx, i, T, label, starred=False, glow_k=0.0, scale=1.0, num=None, num_k=0.0):
    cx = car_cx(i); y = TRY
    if glow_k > 0:
        for r, a in ((95, 0.22), (72, 0.3)):
            ctx.new_path(); ctx.arc(cx, y - 60, r * (1 + 0.05 * math.sin(T * 5)), 0, 2 * pi)
            ctx.set_source_rgba(*hexc("#FFE066", a * glow_k)); ctx.fill()
    ctx.save(); ctx.translate(cx, y - 18); ctx.scale(scale, scale)
    rrect(ctx, -CAR_W / 2 + 4, -12, CAR_W - 8, 12, 4); ctx.set_source_rgba(*hexc("#4A4A5A")); ctx.fill()
    rrect(ctx, -CAR_W / 2, -94, CAR_W, 84, 16); fs(ctx, DAYC[i])
    rrect(ctx, -CAR_W / 2 + 8, -86, CAR_W - 16, 34, 10); ctx.set_source_rgba(1, 1, 1, 0.92); ctx.fill()
    fit_text(ctx, label, 0, -58, 32, CAR_W - 22, DAYT[i])
    if starred:
        sticker(ctx, 0, -30, 20, T + i)
    else:
        ctx.new_path(); ctx.arc(0, -30, 16, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    ctx.restore()
    for wx in (cx - 28, cx + 28):
        ctx.new_path(); ctx.arc(wx, y - 14, 14, 0, 2 * pi); fs(ctx, "#4A4A5A")
        ctx.new_path(); ctx.arc(wx, y - 14, 5, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD45A")); ctx.fill()
    ctx.set_source_rgba(*hexc("#4A4A5A")); ctx.set_line_width(6)
    ctx.new_path(); ctx.move_to(cx - CAR_W / 2 - 6, y - 30); ctx.line_to(cx - CAR_W / 2, y - 30); ctx.stroke()
    if num is not None and num_k > 0:
        def d(c):
            c.new_path(); c.arc(0, 0, 40, 0, 2 * pi); c.set_source_rgba(*hexc(DAYC[i])); c.fill_preserve()
            c.set_source_rgba(1, 1, 1, 1); c.set_line_width(6); c.stroke()
            text(c, num, 0, 17, 50, "#FFFFFF")
        pop(ctx, cx, y - 160, num_k, 1.0, d)

def train(ctx, T, t, sc, n_stars=0, glow=None, labels=None, dx=0.0, nums=None, pulses=None):
    """n_stars: stars already on the cars; glow: {car: k}; labels overrides; nums: list of (num, k)."""
    ctx.save(); ctx.translate(dx, 0)
    for i in range(7):
        lab = labels[i] if labels else TXT["short"][i]
        g = (glow or {}).get(i, 0.0)
        sc_ = (pulses or {}).get(i, 1.0)
        nm, nk = (nums[i] if nums else (None, 0.0))
        car(ctx, i, T, lab, starred=i < n_stars, glow_k=g, scale=sc_, num=nm, num_k=nk)
    engine(ctx, ENG_X, T, 1.0 if dx != 0 else 0.3)
    ctx.restore()

def star_fly(ctx, T, t, t0, i, src=(820, 1230), d=0.9):
    """A star sticker flies from Bunny onto car i, starting at t0."""
    if t < t0 or t > t0 + d: return
    x, y, p = fly(t, t0, d, src, (car_cx(i), TRY - 48), 160)
    sticker(ctx, x, y, 34 - 14 * p, T)

def stars_for(s):
    return {5: 0, 6: 1, 7: 3, 8: 3, 9: 4, 10: 5, 11: 6}.get(s, 0 if s < 5 else 7)

# ---------------- props ----------------
def basket(ctx, s=1.0, lid=0.0):
    ctx.save(); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(0, -40, 70, pi, 2 * pi); ctx.set_source_rgba(*hexc("#A8743F")); ctx.set_line_width(14); ctx.stroke()
    ctx.new_path(); ctx.move_to(-95, -45); ctx.line_to(95, -45); ctx.line_to(75, 50); ctx.line_to(-75, 50); ctx.close_path(); fs(ctx, "#D9A05B", "#8A5E3A", 5)
    ctx.set_source_rgba(*hexc("#B57E3E", 0.8)); ctx.set_line_width(4)
    for yy in (-15, 15):
        ctx.new_path(); ctx.move_to(-88, yy); ctx.line_to(88, yy); ctx.stroke()
    # checked cloth
    ctx.new_path(); ctx.move_to(-95, -45); ctx.line_to(95, -45); ctx.line_to(80, -20); ctx.line_to(-80, -20); ctx.close_path(); fs(ctx, "#F28C9B", "#C9788C", 3)
    ctx.restore()

def easel(ctx, k_paint):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc("#9C6B45")); ctx.set_line_width(14)
    for x0, x1 in ((-90, -130), (90, 130)):
        ctx.new_path(); ctx.move_to(x0, -200); ctx.line_to(x1, 150); ctx.stroke()
    rrect(ctx, -140, -240, 280, 220, 12); fs(ctx, "#FFFFFF", "#9C6B45", 6)
    # the painting appears: a sun and a rainbow
    if k_paint > 0:
        ctx.save(); rrect(ctx, -130, -230, 260, 200, 8); ctx.clip()
        cols = ("#E8504A", "#F28A2E", "#F2C230", "#4DB35E", "#3D8BD9")
        for j, c in enumerate(cols):
            kk = ramp(k_paint, j * 0.15, j * 0.15 + 0.4)
            if kk <= 0: continue
            ctx.new_path(); ctx.arc(0, -40, 110 - j * 16, pi, pi + pi * kk)
            ctx.set_source_rgba(*hexc(c)); ctx.set_line_width(15); ctx.stroke()
        ks = ramp(k_paint, 0.7, 1.0)
        ctx.new_path(); ctx.arc(85, -185, 28 * ks, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD45A")); ctx.fill()
        ctx.restore()
    ctx.new_path(); ctx.rectangle(-150, -22, 300, 14); ctx.set_source_rgba(*hexc("#9C6B45")); ctx.fill()

def brush(ctx, rot):
    ctx.save(); ctx.rotate(rot)
    ctx.new_path(); ctx.rectangle(-6, -80, 12, 80); fs(ctx, "#F2C230", lw=3)
    ctx.new_path(); ctx.move_to(-9, -80); ctx.line_to(9, -80); ctx.line_to(0, -110); ctx.close_path(); fs(ctx, "#3D8BD9", lw=3)
    ctx.restore()

def umbrella(ctx, k):
    ctx.save(); ctx.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -150); ctx.line_to(0, 40); ctx.curve_to(0, 70, -40, 70, -40, 40)
    ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.set_line_width(10); ctx.stroke()
    cols = ("#3D8BD9", "#F2C230", "#3D8BD9", "#F2C230")
    for j in range(4):
        a0 = pi + j * pi / 4; a1 = a0 + pi / 4
        ctx.new_path(); ctx.move_to(0, -150); ctx.arc(0, -150, 150, a0, a1); ctx.close_path(); fs(ctx, cols[j], lw=4)
    ctx.restore()

def boots(ctx):
    for bx in (-45, 45):
        rrect(ctx, bx - 22, -80, 44, 80, 12); fs(ctx, "#F2C230", "#B08A1A", 4)
        rrect(ctx, bx - 22, -18, 64 if bx > 0 else 64, 22, 10); fs(ctx, "#F2C230", "#B08A1A", 4)

def tower(ctx, T, ms, t):
    cols = ("#E8504A", "#3D8BD9", "#F2C230", "#4DB35E", "#8E6BD1")
    for j, c in enumerate(cols):
        t0 = ms[j] if j < len(ms) else ms[-1] + 0.4 * (j - len(ms) + 1)
        if t < t0: continue
        p = ease_out((t - t0) / 0.4)
        y = -j * 78 - 260 * (1 - p)
        block(ctx, 6 * math.sin(j * 1.7), y, 82, c, "", min(1, p * 2))

def muffin(ctx, x, y, s, top):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-40, -10); ctx.line_to(40, -10); ctx.line_to(30, 40); ctx.line_to(-30, 40); ctx.close_path(); fs(ctx, "#8EC9F0", "#5C8FB0", 4)
    if top > 0:
        ctx.save(); ctx.translate(0, -10); ctx.scale(1, top)
        ctx.new_path(); ctx.arc(0, 0, 44, pi, 2 * pi); ctx.close_path(); fs(ctx, "#C98A55", "#8A5E3A", 4)
        for dx, dy in ((-16, -18), (8, -28), (20, -10)):
            ctx.new_path(); ctx.arc(dx, dy, 5, 0, 2 * pi); ctx.set_source_rgba(*hexc("#5A3A2A")); ctx.fill()
        ctx.restore()
    ctx.restore()

def tray(ctx, t, ms):
    rrect(ctx, -200, 30, 400, 34, 14); fs(ctx, "#B8C2CC", "#7A8794", 4)
    for j, dx in enumerate((-120, 0, 120)):
        top = ramp(t, ms[0] + j * 0.5, ms[0] + j * 0.5 + 0.8)
        muffin(ctx, dx, -12, 1.2, max(0.25, top))

def book(ctx, T, k):
    o = 0.3 + 0.7 * k
    for side in (-1, 1):
        ctx.save(); ctx.scale(side * o if side < 0 else o, 1)
        ctx.new_path(); ctx.move_to(0, -10); ctx.curve_to(60, -40, 130, -40, 180, -20)
        ctx.line_to(180, 120); ctx.curve_to(130, 100, 60, 100, 0, 130); ctx.close_path()
        fs(ctx, "#FFFFFF", "#8A6A4E", 5)
        ctx.set_source_rgba(*hexc("#C9B8A8", 0.8)); ctx.set_line_width(4)
        for yy in (20, 45, 70):
            ctx.new_path(); ctx.move_to(30, yy); ctx.line_to(150, yy - 8); ctx.stroke()
        ctx.restore()
    ctx.new_path(); ctx.move_to(-190 * o, 125); ctx.line_to(0, 145); ctx.line_to(190 * o, 125); ctx.line_to(190 * o, 140); ctx.line_to(0, 160); ctx.line_to(-190 * o, 140); ctx.close_path()
    fs(ctx, "#3D8BD9", "#2A5F96", 4)
    if k > 0.6:
        for j in range(5):
            p = ((T * 0.4 + j / 5) % 1)
            sx = -120 + j * 60 + math.sin(T * 2 + j) * 10; sy = -40 - p * 160
            star(ctx, sx, sy, 12 + (j % 2) * 5, T + j)
            ctx.set_source_rgba(*hexc(("#FFD45A", "#FFB3C6", "#9FD8FF")[j % 3], 0.9 * math.sin(p * pi))); ctx.fill()

def blanket(ctx):
    ctx.save(); ctx.scale(1, 0.38)
    rrect(ctx, -340, -300, 680, 600, 40); ctx.set_source_rgba(*hexc("#FFFFFF")); ctx.fill()
    ctx.save(); rrect(ctx, -340, -300, 680, 600, 40); ctx.clip()
    for i in range(-6, 7):
        ctx.new_path(); ctx.rectangle(i * 56 - 14, -300, 28, 600); ctx.set_source_rgba(*hexc("#F28C9B", 0.55)); ctx.fill()
        ctx.new_path(); ctx.rectangle(-340, i * 56 - 14, 680, 28); ctx.set_source_rgba(*hexc("#F28C9B", 0.55)); ctx.fill()
    ctx.restore(); ctx.restore()

def sandwich(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-50, 20); ctx.line_to(50, 20); ctx.line_to(0, -50); ctx.close_path(); fs(ctx, "#F6D7A0", "#C49A5A", 4)
    ctx.new_path(); ctx.move_to(-44, 14); ctx.line_to(44, 14); ctx.set_source_rgba(*hexc("#7CC36F")); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()

def red_apple(ctx, x, y, r):
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); fs(ctx, "#E8504A")
    ctx.new_path(); ctx.move_to(x, y - r); ctx.line_to(x + 4, y - r - 16); ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.set_line_width(5); ctx.stroke()
    ellipse(ctx, x + 14, y - r - 10, 12, 6, -0.4); ctx.set_source_rgba(*hexc("#6DBB64")); ctx.fill()

def pillow_blanket(ctx, T):
    rrect(ctx, -170, -40, 340, 120, 50); fs(ctx, "#B9A6E8", "#7E5BC4", 5)
    ctx.set_source_rgba(1, 1, 1, 0.6)
    for j in range(5):
        ctx.new_path(); ctx.arc(-120 + j * 60, 20, 10, 0, 2 * pi); ctx.fill()
    rrect(ctx, -120, -110, 160, 90, 40); fs(ctx, "#FFF3D6", "#C9A86A", 4)

def question_mark(ctx, x, y, k, T):
    if k <= 0: return
    def d(c):
        text(c, "?", 0, 26, 76, YT)
    pop(ctx, x, y, k, 1 + 0.08 * math.sin(T * 2 * pi * 0.9), d)

def mattw(ctx, T, t, mo, x=MX, s=MS, ground=GROUND, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, ground, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def day_scene_pose(ctx, T, t, mo, sc, cheer_at, look=0.3):
    cheer = ramp(t, cheer_at, cheer_at + 0.4)
    mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer, hop=hop_at(t, cheer_at, 14, 1.4), look=look)
    return cheer

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    D = sc["dur"]
    mo = mouth_at(sc, t)
    ns = stars_for(s)
    if s == 1:
        room(ctx, T)
        # hook: the colourful week train rolls in along the shelf
        dx = -980 * (1 - ease_out(t / 1.6))
        train(ctx, T, t, sc, 0, dx=dx, glow={i: (1 - ramp(t, 2.2, 3.0)) * beat(t, [0.9 + i * 0.12], 0.8) for i in range(7)})
        title(ctx, TXT["title"], t, PURP)
        sparkles(ctx, T, sc["start"] + 1.5, 480, 920, 300, n=8)
        bk_ = L[2]["start"]
        bx = lerp(1250, BX, ease_out((t - bk_) / 1.0)) if t > bk_ else 1300
        mattw(ctx, T, t, mo, wave_on=1.0 - ramp(t, L[1]["start"] + 1.5, L[1]["start"] + 2.0) * 0.6, look=0.3)
        bunny(ctx, bx, GROUND, BS, T, hop=hop_at(t, bk_, 22, 1.4), wave=(1.2 + 0.3 * math.sin(T * 6)) if t > bk_ + 1.0 else None)
    elif s == 2:
        room(ctx, T)
        m0 = marks(sc, 0); m2 = marks(sc, 2)
        title2(ctx, t, TXT["basket_t"], ORNG, TXT["notyet"], TEAL, L[3]["start"])
        bk_ = kfrom(t, L[0]["start"] + 0.3, 0.6)
        pop(ctx, 700, 1440, bk_, 1.0, lambda c: basket(c, 0.95))
        pill(ctx, 560, 760, TXT["sat"], DAYT[5], kfrom(t, L[1]["start"] + 0.5, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 60)
        glow_sat = ramp(t, L[1]["start"] + 0.5, L[1]["start"] + 0.9) * (1 - ramp(t, L[3]["start"] + 1.0, L[3]["start"] + 1.5))
        train(ctx, T, t, sc, 0, glow={5: glow_sat})
        bubble(ctx, 680, 1120, TXT["yet"], kfrom(t, m2[1], 0.5) * (1 - ramp(t, L[3]["start"], L[3]["start"] + 0.3)), tail=1)
        pill(ctx, 560, 760, TXT["notyet"], TEAL, kfrom(t, L[3]["start"] + 0.2, 0.4), 60)
        shake = math.sin(T * 6) * 0.15 * ramp(t, L[3]["start"], L[3]["start"] + 0.3) * (1 - ramp(t, L[3]["start"] + 1.2, L[3]["start"] + 1.5))
        mattw(ctx, T, t, mo, right=0.25 + 1.0 * ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), look=0.4 + shake * 3)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m2[1], 16, 1.6))
    elif s == 3:
        room(ctx, T); dim(ctx, 0.15)
        title(ctx, TXT["seven_t"], t, PURP)
        m1 = marks(sc, 1)
        nums = [(TXT["count"][i], kfrom(t, m1[i] - 0.05, 0.35)) for i in range(7)]
        gl = {i: 1 - ramp(t, m1[i] + 0.6, m1[i] + 1.2) for i in range(7) if t > m1[i] - 0.05}
        pulses = {i: pulse(t, m1[i] - 0.05, m1[i] + 0.6) for i in range(7)}
        train(ctx, T, t, sc, 0, glow=gl, nums=nums, pulses=pulses)
        for i, m in enumerate(m1):
            burst(ctx, car_cx(i), TRY - 160, bk(t, m), DAYC[i], 60)
        e3 = lend(sc, 1) + 0.15
        pill(ctx, 540, 1200, TXT["seven"], PURP, kfrom(t, e3, 0.4), 70)
        if t > e3:
            sparkles(ctx, T, sc["start"] + e3, 540, 1180, 200, n=8)
        point = beat(t, [m - 0.15 for m in m1], 0.6)
        cheer = ramp(t, e3, e3 + 0.4)
        mattw(ctx, T, t, mo, right=0.25 + max(1.3 * point, 2.0 * cheer), left=0.25 + 2.0 * cheer, hop=hop_at(t, e3, 14, 1.6), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=5 * beat(t, m1, 0.5) + hop_at(t, e3 + 0.1, 12, 1.6), wave=2.2 if cheer > 0.5 else None)
    elif s == 4:
        room(ctx, T)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        title(ctx, TXT["idea_t"], t, TEAL)
        # the idea: a little lightbulb star above Matt
        ik = kfrom(t, L[0]["start"], 0.5) * (1 - ramp(t, L[1]["start"] + 1.0, L[1]["start"] + 1.4))
        if ik > 0:
            glow(ctx, MX + 200, 1100, 70, ik, T)
            pop(ctx, MX + 200, 1100, ik, 1.0, lambda c: sticker(c, 0, 0, 44, T))
        # a wave of light runs along the train: one car for every day
        gl = {i: beat(t, [m1[1] + 0.2 + i * 0.25], 0.7) for i in range(7)}
        train(ctx, T, t, sc, 0, glow=gl)
        pill(ctx, 560, 760, TXT["idea"], GOLD, kfrom(t, L[0]["start"] + 0.2, 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 60)
        pill(ctx, 560, 760, TXT["star_each"], GOLD, kfrom(t, m2[1], 0.4), 56)
        # a sheet of star stickers next to Bunny
        sk = kfrom(t, m2[1] - 0.2, 0.5)
        def sheet(c):
            rrect(c, -110, -80, 220, 160, 18); fs(c, "#FFFFFF", "#C9A86A", 5)
            for j in range(6):
                sticker(c, -66 + (j % 3) * 66, -36 + (j // 3) * 72, 24, T + j)
        pop(ctx, 560, 1290, sk, 1.0, sheet)
        point = ramp(t, m1[1], m1[1] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4))
        mattw(ctx, T, t, mo, right=0.25 + 1.5 * point, left=0.25 + 1.6 * ramp(t, L[0]["start"], L[0]["start"] + 0.3) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)), hop=hop_at(t, L[0]["start"], 14, 1.4), look=0.3)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m2[1], 14, 1.6), wave=2.0 if t > m2[1] + 0.3 else None)
    elif s == 5:
        room(ctx, T)
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        title(ctx, TXT["days"][0], t, DAYT[0])
        train(ctx, T, t, sc, 1 if t > m1[1] + 0.9 else 0, glow={0: kfrom(t, 0.3, 0.5)})
        pk = ramp(t, m0[1], m0[1] + 2.4)
        draw_at(ctx, PROP[0] - 20, PROP[1] + 85, lambda c: easel(c, pk), 0.9, kfrom(t, 0.3, 0.5))
        if m0[1] < t < m0[1] + 2.6:
            draw_at(ctx, PROP[0] + 120, PROP[1] + 10, lambda c: brush(c, 0.5 + 0.3 * math.sin(T * 6)), 1.0)
        pill(ctx, 560, 760, TXT["paint"], DAYT[0], kfrom(t, m0[1] + 0.2, 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 56)
        star_fly(ctx, T, t, m1[1], 0)
        burst(ctx, car_cx(0), TRY - 50, bk(t, m1[1] + 0.9), GOLD, 60)
        pill(ctx, 560, 760, TXT["stars"][0], GOLD, kfrom(t, m1[1] + 0.2, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 56)
        bubble(ctx, 680, 1095, TXT["yet"], kfrom(t, m2[0], 0.5) * (1 - ramp(t, m2[1] + 0.8, m2[1] + 1.2)), tail=1)
        pill(ctx, 560, 760, TXT["notyet"], TEAL, kfrom(t, m2[1], 0.4), 60)
        day_scene_pose(ctx, T, t, mo, sc, L[1]["start"])
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m1[1], 14, 1.4), wave=2.0 if m1[1] < t < m1[1] + 1.2 else None)
    elif s == 6:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2); m3 = marks(sc, 3)
        rain = ramp(t, m0[1] - 0.3, m0[1] + 0.3) * (1 - ramp(t, L[2]["start"] - 0.4, L[2]["start"] + 0.2))
        room(ctx, T, rain=rain)
        title2(ctx, t, TXT["days"][1], DAYT[1], TXT["days"][2], DAYT[2], L[2]["start"])
        n = 1 + (t > m1[1] + 0.9) + (t > m3[1] + 0.9)
        cur = 1 if t < L[2]["start"] else 2
        train(ctx, T, t, sc, n, glow={cur: 1.0 if t > 0.3 else kfrom(t, 0.0, 0.3)})
        # Tuesday: umbrella and rain boots
        uk = kfrom(t, m0[1], 0.5) * (1 - ramp(t, L[2]["start"] - 0.3, L[2]["start"] + 0.1))
        if uk > 0:
            draw_at(ctx, PROP[0] - 60, PROP[1] + 60, lambda c: umbrella(c, uk), 1.0, uk, rot=0.12 * math.sin(T * 1.5))
            draw_at(ctx, PROP[0] + 130, PROP[1] + 140, boots, 0.9, uk)
        pill(ctx, 560, 760, TXT["rain"], BLUE, kfrom(t, m0[2], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 52)
        for j, m in enumerate(m0[2:]):
            for q in range(3):
                dx_ = 380 + j * 280 + q * 50
                yy = 860 + 180 * ramp(t, m + q * 0.1, m + q * 0.1 + 0.8)
                a = (1 - ramp(t, m + 0.6, m + 0.9)) if t > m + q * 0.1 else 0
                if a > 0:
                    ctx.new_path(); ctx.move_to(dx_, yy - 20); ctx.curve_to(dx_ + 12, yy, dx_ + 10, yy + 12, dx_, yy + 12)
                    ctx.curve_to(dx_ - 10, yy + 12, dx_ - 12, yy, dx_, yy - 20); ctx.set_source_rgba(*hexc("#5C8FD6", a)); ctx.fill()
        star_fly(ctx, T, t, m1[1], 1)
        burst(ctx, car_cx(1), TRY - 50, bk(t, m1[1] + 0.9), GOLD, 60)
        pill(ctx, 560, 760, TXT["stars"][1], GOLD, kfrom(t, m1[1] + 0.2, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 56)
        # Wednesday: a tall block tower
        if t > L[2]["start"] - 0.2:
            draw_at(ctx, PROP[0], PROP[1] + 150, lambda c: tower(c, T, [m2[1] + 0.2 + j * 0.35 for j in range(5)], t), 1.0)
        pill(ctx, 560, 760, TXT["tower"], DAYT[2], kfrom(t, m2[1] + 0.3, 0.4) * (1 - ramp(t, L[3]["start"], L[3]["start"] + 0.3)), 56)
        star_fly(ctx, T, t, m3[1], 2)
        burst(ctx, car_cx(2), TRY - 50, bk(t, m3[1] + 0.9), GOLD, 60)
        pill(ctx, 560, 760, TXT["stars"][2], GOLD, kfrom(t, m3[1] + 0.2, 0.4), 56)
        cheer = max(ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), ramp(t, L[3]["start"], L[3]["start"] + 0.4))
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer, hop=hop_at(t, L[1]["start"], 12, 1.2) + hop_at(t, L[3]["start"], 12, 1.2), look=0.3)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m1[1], 14, 1.4) + hop_at(t, m3[1], 14, 1.4))
    elif s == 7:
        room(ctx, T); dim(ctx, 0.2)
        title2(ctx, t, TXT["next_t"], YT, TXT["yourturn"], YT, L[1]["start"])
        labels = list(TXT["short"]); labels[3] = "?"
        qk = kfrom(t, marks(sc, 0)[1], 0.5)
        train(ctx, T, t, sc, ns, glow={2: 1 - ramp(t, 0.5, 1.5), 3: qk}, labels=labels, pulses={3: 1 + 0.06 * math.sin(T * 2 * pi * 0.9) * qk})
        pill(ctx, 470, 1180, TXT["days"][2], DAYT[2], kfrom(t, 0.3, 0.4), 50)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ak = kfrom(t, marks(sc, 0)[1], 0.4)
        if ak > 0:
            ctx.new_path(); ctx.move_to(655, 1180); ctx.line_to(655 + 70 * ak, 1180)
            ctx.set_source_rgba(*hexc(YT, ak)); ctx.set_line_width(10); ctx.stroke()
            ctx.new_path(); ctx.move_to(655 + 70 * ak - 18, 1162); ctx.line_to(655 + 70 * ak + 4, 1180); ctx.line_to(655 + 70 * ak - 18, 1198)
            ctx.stroke()
            question_mark(ctx, 785, 1184, ak, T)
        ear_cue(ctx, 560, 770, kfrom(t, lend(sc, 1) + 0.05, 0.5), T)
        think = ramp(t, L[1]["start"], L[1]["start"] + 0.4)
        mattw(ctx, T, t, mo, right=0.25 + 1.0 * think, look=0.5)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[1]["start"] + 0.3, 8, 1.0))
    elif s == 8:
        room(ctx, T)
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        title2(ctx, t, TXT["days"][3], DAYT[3], TXT["days"][3], DAYT[3], 99)
        n = ns + (t > m2[1] + 0.9)
        train(ctx, T, t, sc, n, glow={3: kfrom(t, m0[1], 0.4)}, pulses={3: pulse(t, m0[1], m0[1] + 1.0)})
        burst(ctx, car_cx(3), TRY - 60, bk(t, m0[1]), DAYC[3], 70)
        pill(ctx, 560, 760, TXT["great"], GREEN, kfrom(t, m0[2], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 60)
        if t > m0[2]: floating_hearts(ctx, T, sc["start"] + m0[2], 560, 1150, n=5)
        tk = kfrom(t, L[1]["start"], 0.5)
        draw_at(ctx, PROP[0], PROP[1] + 70, lambda c: tray(c, t, m1), 1.0, tk)
        if t > m1[1] + 1.0:
            for j in range(3):   # gentle warm swirls over the muffins
                p = ((T * 0.5 + j / 3) % 1)
                ctx.new_path(); ctx.arc(PROP[0] - 120 + j * 120 + math.sin(T * 2 + j) * 8, PROP[1] - 10 - p * 90, 8 + p * 10, 0, 2 * pi)
                ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - p)); ctx.fill()
        pill(ctx, 560, 760, TXT["muffins"], ORNG, kfrom(t, m1[1], 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 56)
        star_fly(ctx, T, t, m2[1], 3)
        burst(ctx, car_cx(3), TRY - 50, bk(t, m2[1] + 0.9), GOLD, 60)
        pill(ctx, 560, 760, TXT["stars"][3], GOLD, kfrom(t, m2[1] + 0.2, 0.4), 56)
        cheer = max(ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)), ramp(t, L[2]["start"], L[2]["start"] + 0.4))
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer, hop=hop_at(t, m0[1], 14, 1.4) + hop_at(t, L[2]["start"], 12, 1.2), look=0.3)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 14, 1.4) + hop_at(t, m2[1], 12, 1.4), wave=2.2 if m0[1] < t < L[1]["start"] else None)
    elif s == 9:
        room(ctx, T, mood="sun")
        m0 = marks(sc, 0); m1 = marks(sc, 1); LQ = L[2]
        title2(ctx, t, TXT["days"][4], DAYT[4], TXT["yourturn"], YT, LQ["start"])
        n = ns + (t > m1[1] + 0.9)
        labels = list(TXT["short"])
        q = ramp(t, LQ["start"], LQ["start"] + 0.3)
        if q > 0.5: labels[5] = "?"
        train(ctx, T, t, sc, n, glow={4: kfrom(t, 0.3, 0.5) * (1 - q), 5: kfrom(t, LQ["start"] + 0.2, 0.5)})
        bk2 = kfrom(t, m0[1], 0.6) * (1 - q)
        draw_at(ctx, PROP[0], PROP[1] + 20, lambda c: book(c, T, bk2), 0.95, bk2)
        pill(ctx, 560, 760, TXT["story"], DAYT[4], kfrom(t, m0[1] + 0.2, 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 56)
        star_fly(ctx, T, t, m1[1], 4)
        burst(ctx, car_cx(4), TRY - 50, bk(t, m1[1] + 0.9), GOLD, 60)
        pill(ctx, 560, 760, TXT["stars"][4], GOLD, kfrom(t, m1[1] + 0.2, 0.4) * (1 - ramp(t, lend(sc, 1) + 0.1, lend(sc, 1) + 0.4)), 56)
        pill(ctx, 560, 760, TXT["waiting"], TEAL, kfrom(t, lend(sc, 1) + 0.2, 0.4) * (1 - q), 52)
        if lend(sc, 1) < t < LQ["start"] + 0.5:
            floating_hearts(ctx, T, sc["start"] + lend(sc, 1) + 0.1, BX - 80, 1150, n=4)
        if q > 0:
            pill(ctx, 480, 1180, TXT["days"][4], DAYT[4], q, 50)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.new_path(); ctx.move_to(655, 1180); ctx.line_to(725, 1180); ctx.set_source_rgba(*hexc(YT, q)); ctx.set_line_width(10); ctx.stroke()
            ctx.new_path(); ctx.move_to(707, 1162); ctx.line_to(729, 1180); ctx.line_to(707, 1198); ctx.stroke()
            question_mark(ctx, 785, 1184, q, T)
        ear_cue(ctx, 560, 770, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        cheer = ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, LQ["start"], LQ["start"] + 0.4))
        think = ramp(t, LQ["start"], LQ["start"] + 0.4)
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + max(2.0 * cheer, 1.0 * think), hop=hop_at(t, L[1]["start"], 12, 1.2), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m1[1], 14, 1.4))
    elif s == 10:
        meadow(ctx, T)
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        title2(ctx, t, TXT["picnic_t"], DAYT[5], TXT["picnic_t"], DAYT[5], 99)
        n = ns + (t > L[2]["start"] + 1.0)
        train(ctx, T, t, sc, n, glow={5: kfrom(t, m0[1], 0.4)}, pulses={5: pulse(t, m0[1], m0[1] + 1.0)})
        burst(ctx, car_cx(5), TRY - 60, bk(t, m0[1]), DAYC[5], 70)
        draw_at(ctx, 540, 1370, blanket, 1.0)
        bk_ = kfrom(t, m0[2] - 0.2, 0.5)
        pop(ctx, 640, 1340, bk_, 0.9, lambda c: basket(c, 1.0))
        pop(ctx, 420, 1380, kfrom(t, m0[2], 0.5), 1.0, lambda c: sandwich(c, 0, 0, 1.0))
        pop(ctx, 500, 1420, kfrom(t, m0[2] + 0.3, 0.5), 1.0, lambda c: (red_apple(c, 0, 0, 26), red_apple(c, 60, 10, 24)))
        pill(ctx, 560, 760, TXT["sat"], DAYT[5], kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 60)
        pill(ctx, 560, 760, TXT["hooray"], PINK, kfrom(t, m1[0], 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 64)
        star_fly(ctx, T, t, L[2]["start"] + 0.1, 5)
        burst(ctx, car_cx(5), TRY - 50, bk(t, L[2]["start"] + 1.0), GOLD, 60)
        pill(ctx, 560, 760, TXT["stars"][5], GOLD, kfrom(t, L[2]["start"] + 0.3, 0.4), 56)
        if t > m1[0]:
            sparkles(ctx, T, sc["start"] + m1[0], 540, 1150, 260, n=8)
            floating_hearts(ctx, T, sc["start"] + m1[0] + 0.2, 540, 1200, n=6)
        cheer = ramp(t, m1[0], m1[0] + 0.4)
        mattw(ctx, T, t, mo, left=0.25 + 2.1 * cheer, right=0.25 + 2.1 * cheer, hop=hop_at(t, m0[1], 14, 1.4) + hop_at(t, m1[0], 16, 1.8), look=0.3)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 18, 1.6) + hop_at(t, m1[0], 16, 1.8), wave=2.2 if cheer > 0.5 else None)
    elif s == 11:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        room(ctx, T, mood="evening", lamp=kfrom(t, 0.3, 0.8))
        title(ctx, TXT["days"][6], t, DAYT[6])
        n = ns + (t > m1[1] + 0.9)
        back = ramp(t, m2[1] - 0.2, m2[1] + 0.3)
        train(ctx, T, t, sc, n, glow={6: kfrom(t, 0.3, 0.5) * (1 - back), 0: back})
        draw_at(ctx, PROP[0], PROP[1] + 120, lambda c: pillow_blanket(c, T), 1.0, kfrom(t, m0[1] - 0.2, 0.5))
        pill(ctx, 560, 760, TXT["cozy"], DAYT[6], kfrom(t, m0[1] + 0.2, 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 52)
        star_fly(ctx, T, t, m1[1], 6)
        burst(ctx, car_cx(6), TRY - 50, bk(t, m1[1] + 0.9), GOLD, 60)
        pill(ctx, 560, 760, TXT["stars"][6], GOLD, kfrom(t, m1[1] + 0.2, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 56)
        # the week goes round: a soft arrow from Sunday back to Monday
        ak = kfrom(t, L[2]["start"] + 0.2, 0.9)
        if ak > 0:
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.new_path(); ctx.move_to(car_cx(6), TRY - 130)
            ctx.curve_to(car_cx(6), TRY - 230, car_cx(0) + 40, TRY - 230, car_cx(0) + 40, TRY - 130 - 0 * ak)
            ctx.set_source_rgba(*hexc(DAYT[0], 0.85 * ak)); ctx.set_line_width(10); ctx.set_dash([2, 22]); ctx.stroke(); ctx.set_dash([])
            pill(ctx, 480, 1160, TXT["days"][0], DAYT[0], kfrom(t, m2[1], 0.4), 56)
            pill(ctx, 750, 1160, TXT["again"], DAYT[0], kfrom(t, m2[1] + 0.3, 0.4), 56)
        cheer = ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4))
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer + 1.2 * ramp(t, m2[1], m2[1] + 0.4), hop=hop_at(t, L[1]["start"], 12, 1.2), look=0.3)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m1[1], 12, 1.4))
    elif s == 12:
        room(ctx, T); dim(ctx, 0.35)
        title(ctx, TXT["rem_t"], t, GREEN)
        m0 = marks(sc, 0); m2 = marks(sc, 2); EG = lend(sc, 2) + 0.2
        gl = {}; pulses = {}
        for i, m in enumerate(m2):
            nxt = m2[i + 1] if i + 1 < len(m2) else lend(sc, 2) + 0.4
            gl[i] = ramp(t, m - 0.1, m + 0.2) * (1 - ramp(t, nxt - 0.1, nxt + 0.2))
            pulses[i] = pulse(t, m - 0.1, nxt)
        if t > EG:
            gl = {i: 0.7 for i in range(7)}
        train(ctx, T, t, sc, 7, glow=gl, pulses=pulses)
        pill(ctx, 540, 760, TXT["week7"], PURP, kfrom(t, m0[1], 0.4) * (1 - ramp(t, m2[0] - 0.3, m2[0])), 52)
        for i, m in enumerate(m2):
            nxt = m2[i + 1] if i + 1 < len(m2) else lend(sc, 2) + 0.4
            a = kfrom(t, m - 0.1, 0.3) * (1 - ramp(t, nxt - 0.15, nxt + 0.05))
            pill(ctx, 540, 1230, TXT["days"][i], DAYT[i], a, 72)
        pill(ctx, 540, 1230, TXT["great"], GREEN, kfrom(t, EG, 0.4), 68)
        if t > EG: sparkles(ctx, T, sc["start"] + EG, 540, 1200, 220, n=8)
        ear_cue(ctx, 540, 770, kfrom(t, L[1]["start"] + 0.2, 0.4) * (1 - ramp(t, m2[0] - 0.3, m2[0])), T)
        hm = hop_at(t, EG, 14, 1.6)
        mattw(ctx, T, t, mo, x=125, s=0.5, ground=GROUND + 40, right=0.25 + 1.3 * ramp(t, L[1]["start"], L[1]["start"] + 0.4), hop=hm)
        bunny(ctx, 930, GROUND + 40, 0.4, T, hop=hm * 0.9 + 4 * beat(t, m2, 0.5))
    elif s == 13:
        room(ctx, T, mood="night", lamp=1.0)
        m0 = marks(sc, 0)
        title2(ctx, t, TXT["week7"], PURP, TXT["bye_t"], ORNG, L[1]["start"])
        # a light runs round and round the train
        k = int((T * 3) % 7)
        train(ctx, T, t, sc, 7, glow={k: 0.9})
        on = ramp(t, 0.2, 0.7)
        mattw(ctx, T, t, mo, x=MX, s=MS, wave_on=on)
        bunny(ctx, BX, GROUND, BS, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        if t > L[1]["start"]:
            floating_hearts(ctx, T, sc["start"] + L[1]["start"], 540, 1250, n=5, life=3.5)
            for i in range(10):
                p = ((T * 0.12 + i / 10) % 1)
                x = 120 + (i * 97) % 820 + math.sin(T + i) * 20
                y = 680 + p * 300
                star(ctx, x, y, 14 + (i % 3) * 5, T * 0.5 + i)
                ctx.set_source_rgba(*hexc(("#FFD45A", "#FFB3C6", "#9FD8FF")[i % 3], 0.85 * math.sin(p * pi))); ctx.fill()
    caption(ctx, sc, t)
