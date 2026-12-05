"""Episodio 14 (español): El Clima con Matt — un juego de adivinar el clima en el patio."""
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

TITLE = "El Clima con Matt"
LANG = "es"
N, M = "ef_dora", "em_alex"   # narrator, Matt
# Same scenes, line indexes and "|" pieces as the English episode 14.
LINES = [
    (1, N, "¡Hola, amigos! Este es Matt."),
    (1, M, "¡Hola! ¡Hoy vamos a jugar un juego del clima!"),
    (1, N, "¡Y aquí viene Bunny!"),
    (2, N, "El clima es lo que pasa en el cielo, afuera."),
    (2, M, "¡Puede estar soleado,|lluvioso,|o con viento!"),
    (2, N, "¡Miremos el cielo,|y adivinemos el clima!"),
    (3, N, "Miren arriba, amigos.|El cielo está azul y brillante."),
    (3, N, "El sol se siente calientito en la cara."),
    (3, M, "¿Cómo está el clima?|¿Puedes decirlo?"),
    (4, N, "A ver.|¡Soleado!|¡Muy bien!"),
    (4, M, "En un día soleado,|me pongo mi sombrero."),
    (4, N, "¡Las flores se abren para saludar!"),
    (5, N, "¡Oh!|Vienen nubes grises."),
    (5, N, "Plic,|ploc,|plic,|ploc."),
    (5, M, "¿Y ahora cómo está el clima?|¿Puedes adivinar?"),
    (6, N, "A ver.|¡Lluvioso!|¡Lo lograste!"),
    (6, M, "En un día lluvioso,|usamos un paraguas,|¡y botas de lluvia!"),
    (6, N, "Bunny salpica un poquito.|¡Chip,|chap!"),
    (7, N, "La lluvia se detiene.|Ahora, escucha."),
    (7, N, "¡Fiuu,|fiuu!|Las hojas están bailando."),
    (7, M, "¿Cómo está el clima?|¿Qué piensas tú?"),
    (8, N, "A ver.|¡Con viento!|¡Muy bien!"),
    (8, M, "En un día con viento,|¡volamos una cometa!"),
    (8, N, "¡Arriba,|arriba,|arriba va!"),
    (8, M, "¡Mira qué alto vuela!"),
    (9, N, "¡Ahora, juguemos a emparejar!"),
    (9, N, "Es un día lluvioso.|¿Qué necesitamos?"),
    (9, M, "¡Señálalo!"),
    (10, N, "A ver.|¡El paraguas!|¡Bien hecho!"),
    (10, N, "¿Un día soleado?|¡El sombrero!|¿Un día con viento?|¡La cometa!"),
    (10, M, "¡Los emparejaste todos!"),
    (10, N, "¡Un aplauso para ti!|¡Plas,|plas,|plas!"),
    (11, N, "¡Vamos a recordar!"),
    (11, N, "Soleado,|calientito y brillante.|Lluvioso,|mojado y con gotitas.|Con viento,|¡fiuu!"),
    (11, M, "¡Podemos divertirnos con cualquier clima!"),
    (12, N, "¡Miren!|¡El sol y la lluvia hicieron un arcoíris!"),
    (12, M, "¡Sigue aprendiendo, y recuerda ser amable! ¡Hasta la próxima!"),
]

# on-screen words
TXT = dict(
    title="¿Cómo está el clima?", kinds_t="Sol, Lluvia, Viento",
    sunny="Soleado", rainy="Lluvioso", windy="Con viento",
    sunny_x="¡Soleado!", rainy_x="¡Lluvioso!", windy_x="¡Con viento!",
    guess="¡A adivinar!", guess_t="¡Adivina el clima!", yourturn="¡Tu turno!",
    bright="azul y brillante", warm="sol calientito", great="¡Muy bien!", gotit="¡Lo lograste!",
    sunhat="sombrero", flowers="¡Hola, flores!", clouds="nubes grises", drip="¡plic, ploc!",
    umbrella="paraguas", boots="botas de lluvia", splash="¡chip, chap!",
    listen="Escucha...", whoosh="¡fiuu, fiuu!", leaves="hojas que bailan", kite="cometa", up="¡arriba, arriba!",
    match_t="¡A emparejar!", rainy_day="¿Un día lluvioso?", need="¿Qué necesitamos?", welldone="¡Bien hecho!",
    matched="¡Todo emparejado!", clap="¡plas, plas, plas!", rem_t="¡Vamos a recordar!",
    rem=["calientito y brillante", "mojado y con gotitas", "¡fiuu!"], every="¡Diversión con todo clima!",
    rainbow_t="¡Un arcoíris!", bye_t="¡Adiós, amigos!",
)

RED = "#D9534A"
BLUE = "#3D8BD9"
GREEN = "#3FA34D"
PINK = "#D9517C"
ORNG = "#E0742A"
GOLD = "#E8A317"
PURP = "#8E6BD1"
TEAL = "#1E9C8F"
YT = "#D9517C"      # your turn
SUNC, RAINC, WINDC = "#E8A317", "#3D7FD0", "#1E9C8F"   # colour of each kind of weather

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


def mattw(ctx, T, t, mo, x=None, s=None, ground=GROUND, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, ground, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def matt_hand(T, ang, x=None, s=None, hop=0.0, ground=GROUND):
    """Where Matt's right hand (viewer's right) is, for arm angle ang."""
    x = MX if x is None else x; s = MS if s is None else s
    bob = math.sin(T * 2.2) * 4
    ex = 78 + math.sin(ang) * 150; ey = -310 + math.cos(ang) * 150 + bob
    return x + s * ex, ground - hop + s * ey

# ---------------- layout ----------------
MX, MS = 175, 0.7
BX, BS = 890, 0.52
SUN = (870, 725)
CARD_Y = 845          # big answer card
PILL_Y = 1075         # word pills
PROP = (520, 1330)    # props between Matt and Bunny
ROW = (250, 540, 830)  # three cards in a row

# ---------------- the back yard ----------------
def mixc(c1, c2, p):
    a = hexc(c1); b = hexc(c2); return tuple(a[i] + (b[i] - a[i]) * p for i in range(3))

_r = np.random.default_rng(14)
DROPS = [(float(x), float(y), float(s)) for x, y, s in zip(_r.uniform(0, 1100, 70), _r.uniform(0, 1000, 70), _r.uniform(0.8, 1.2, 70))]
LEAVES = [(float(a), float(b), i) for i, (a, b) in enumerate(zip(_r.uniform(0, 1300, 14), _r.uniform(660, 1300, 14)))]
FLOWERS = [(40 + i * 82 + (i % 2) * 18, 1335 + (i % 3) * 14) for i in range(13)]
FCOL = ("#FF8FA8", "#FFFFFF", "#FFD45A", "#B9A6E8")
RAINBOW = ("#E8504A", "#F28A2E", "#F2C230", "#4DB35E", "#3D8BD9", "#8E6BD1")

def sun_shape(ctx, x, y, r, T, a=1.0, glow_k=0.0):
    if a <= 0 or r <= 0: return
    for rr, al in ((2.1, 0.10 + 0.08 * glow_k), (1.6, 0.16 + 0.1 * glow_k)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.04 * glow_k * math.sin(T * 4)), 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", al * a)); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(r * 0.16)
    for i in range(12):
        an = T * 0.25 + i * pi / 6
        ctx.new_path(); ctx.move_to(x + r * 1.2 * math.cos(an), y + r * 1.2 * math.sin(an))
        ctx.line_to(x + r * 1.5 * math.cos(an), y + r * 1.5 * math.sin(an))
        ctx.set_source_rgba(*hexc("#FFC93C", a)); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(x - r * 0.3, y - r * 0.3, r * 0.35, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.fill()

def puff(ctx, x, y, s, col, a=1.0):
    ctx.set_source_rgba(*hexc(col, a))
    for dx, dy, r in ((0, 0, 55), (55, -28, 68), (118, 0, 58), (60, 18, 60)):
        ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()

def tree(ctx, T, wind):
    lean = 0.05 * wind + (0.015 + 0.05 * wind) * math.sin(T * (1.1 + 2.2 * wind))
    ctx.save(); ctx.translate(990, 1300); ctx.rotate(-0.02 + lean * 0.6)
    rrect(ctx, -26, -300, 52, 300, 16); fs(ctx, "#9C6B45", "#6B4A3A", 4)
    ctx.translate(0, -300); ctx.rotate(lean * 0.8)
    for dx, dy, r, c in ((-80, 10, 85, "#5DAE57"), (80, 10, 85, "#5DAE57"), (0, -60, 120, "#6DBB64"), (-60, -110, 70, "#7CC873"), (60, -100, 70, "#7CC873")):
        ctx.new_path(); ctx.arc(dx, dy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    for dx, dy in ((-50, -40), (40, -20), (0, -120), (70, -70)):
        ctx.new_path(); ctx.arc(dx, dy, 13, 0, 2 * pi); ctx.set_source_rgba(*hexc("#E8504A")); ctx.fill()
    ctx.restore()

def leaf(ctx, x, y, rot, col, a):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path(); ctx.move_to(-22, 0); ctx.curve_to(-10, -16, 10, -16, 22, 0); ctx.curve_to(10, 16, -10, 16, -22, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.new_path(); ctx.move_to(-18, 0); ctx.line_to(18, 0); ctx.set_source_rgba(*hexc("#3F7A3A", 0.6 * a)); ctx.set_line_width(2.5); ctx.stroke()
    ctx.restore()

def wind_lines(ctx, T, a, y0=700, n=4):
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9)
    for i in range(n):
        p = (T * 0.45 + i / n) % 1
        x = -200 + p * 1500; y = y0 + i * 130 + math.sin(T + i) * 12
        al = a * 0.7 * math.sin(p * pi)
        ctx.new_path(); ctx.move_to(x, y); ctx.curve_to(x + 90, y - 30, x + 170, y + 30, x + 260, y)
        ctx.curve_to(x + 310, y - 20, x + 320, y - 60, x + 285, y - 62)
        ctx.set_source_rgba(1, 1, 1, al); ctx.stroke()

def rainbow_arcs(ctx, k, cx=540, cy=1250, r0=470, a=1.0):
    if k <= 0: return
    ctx.set_line_width(30)
    for j, c in enumerate(RAINBOW):
        ctx.new_path(); ctx.arc(cx, cy, r0 - j * 30, pi, pi + pi * min(1, k))
        ctx.set_source_rgba(*hexc(c, 0.85 * a)); ctx.stroke()

def rain_layer(ctx, T, rain):
    if rain <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(5)
    for i, (x0, y0, s) in enumerate(DROPS):
        y = 600 + (y0 + T * 520 * s) % 1000
        x = x0 - (y - 600) * 0.12
        ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x - 4, y + 26)
        ctx.set_source_rgba(*hexc("#5C8FD6", 0.7 * rain)); ctx.stroke()

def yard(ctx, T, sun=1.0, sun_s=1.0, sun_glow=0.0, cloud=0.0, rain=0.0, wind=0.0, rainbow=0.0, bloom=1.0, puddle=0.0, rainbow_a=1.0):
    g = cairo.LinearGradient(0, 0, 0, 1300)
    g.add_color_stop_rgb(0, *mixc("#9FD5F7", "#9AA6B6", cloud)); g.add_color_stop_rgb(1, *mixc("#EAF7FF", "#D9DEE5", cloud))
    ctx.set_source(g); ctx.paint()
    sun_shape(ctx, SUN[0], SUN[1], 72 * sun_s, T, sun * (1 - 0.92 * cloud), sun_glow)
    # little white clouds drifting
    for i, (x0, y, s) in enumerate(((60, 700, 0.75), (520, 640, 0.6))):
        x = (x0 + T * (10 + 60 * wind)) % 1400 - 220
        puff(ctx, x, y, s, "#FFFFFF", 0.95 * (1 - cloud))
    rainbow_arcs(ctx, rainbow if rainbow_a > 0 else 0, a=rainbow_a)
    # gray rain clouds slide in from the left
    if cloud > 0:
        for i, (x1, y, s) in enumerate(((60, 690, 1.25), (420, 650, 1.1), (720, 700, 1.3))):
            x = x1 - (1 - ease(cloud)) * (1100 + i * 120)
            puff(ctx, x, y, s, ("#B9C2CE", "#AEB8C5", "#C2CAD4")[i], 0.97)
    # far hills
    ctx.new_path(); ctx.move_to(0, 1190); ctx.curve_to(260, 1110, 520, 1130, 700, 1180); ctx.curve_to(850, 1130, 980, 1120, 1080, 1160)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*mixc("#A9DCA0", "#97BFA0", cloud * 0.6), 1); ctx.fill()
    tree(ctx, T, wind)
    # white picket fence
    for i in range(13):
        x = 10 + i * 86
        ctx.new_path(); ctx.move_to(x, 1300); ctx.line_to(x, 1175); ctx.line_to(x + 22, 1150); ctx.line_to(x + 44, 1175); ctx.line_to(x + 44, 1300); ctx.close_path()
        fs(ctx, "#FFFFFF", "#B8A898", 4)
    for y in (1195, 1265):
        rrect(ctx, 0, y, W, 20, 6); fs(ctx, "#FFFFFF", "#B8A898", 4)
    # lawn
    ctx.new_path(); ctx.move_to(0, 1300); ctx.curve_to(300, 1285, 700, 1290, 1080, 1300); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(*mixc("#86CC7C", "#77B07A", cloud * 0.6), 1); ctx.fill()
    ellipse(ctx, 540, 1560, 600, 110); ctx.set_source_rgba(*hexc("#9AD88E", 0.6)); ctx.fill()
    # flowers along the fence: they open with the sunshine and bend in the wind
    for i, (x, y) in enumerate(FLOWERS):
        bend = (math.sin(T * 1.3 + i) * 3) + wind * (14 + 6 * math.sin(T * 4 + i))
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(x, y + 60); ctx.curve_to(x, y + 30, x + bend * 0.5, y + 15, x + bend, y)
        ctx.set_source_rgba(*hexc("#4E9A4A")); ctx.set_line_width(6); ctx.stroke()
        pr = 4 + 8 * bloom; pd = 4 + 9 * bloom
        for k in range(5):
            a = k * 2 * pi / 5 + i
            ctx.new_path(); ctx.arc(x + bend + pd * math.cos(a), y + pd * math.sin(a), pr, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(FCOL[i % 4])); ctx.fill()
        ctx.new_path(); ctx.arc(x + bend, y, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
    if puddle > 0:
        ellipse(ctx, BX, 1505, 175 * puddle, 34 * puddle); ctx.set_source_rgba(*hexc("#7FB2E8", 0.85)); ctx.fill()
        ellipse(ctx, BX - 40, 1498, 60 * puddle, 9 * puddle); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    # wind: dancing leaves and soft swirls
    if wind > 0:
        for (x0, y0, i) in LEAVES:
            x = (x0 + T * (240 + 30 * (i % 3))) % 1400 - 160
            y = y0 + math.sin(T * 2.2 + i) * 40
            leaf(ctx, x, y, T * 3 + i, ("#7CC873", "#F2C230", "#F28A2E")[i % 3], wind)
        wind_lines(ctx, T, wind)
    rain_layer(ctx, T, rain)

# ---------------- props & icons ----------------
def sun_icon(c, T=0.0, r=46):
    sun_shape(c, 0, 0, r, T, 1.0, 0.0)

def rain_icon(c, T=0.0, s=1.0):
    c.save(); c.scale(s, s)
    puff(c, -62, -10, 0.62, "#9FB0C6")
    for j, dx in enumerate((-35, 0, 35)):
        p = ((T * 0.9 + j / 3) % 1)
        y = 40 + p * 40
        c.new_path(); c.move_to(dx, y - 14); c.curve_to(dx + 9, y, dx + 8, y + 9, dx, y + 9); c.curve_to(dx - 8, y + 9, dx - 9, y, dx, y - 14)
        c.set_source_rgba(*hexc("#3D7FD0", 1 - p * 0.6)); c.fill()
    c.restore()

def wind_icon(c, T=0.0, s=1.0):
    c.save(); c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(12)
    wob = math.sin(T * 3) * 6
    for j, (y, L) in enumerate(((-40, 110), (0, 140), (40, 90))):
        x0 = -70 + wob * (j - 1)
        c.new_path(); c.move_to(x0, y); c.line_to(x0 + L - 30, y)
        c.curve_to(x0 + L, y, x0 + L + 5, y - 32, x0 + L - 22, y - 34)
        c.set_source_rgba(*hexc(("#3FA8C9", "#1E9C8F", "#5FC0D8")[j])); c.stroke()
    c.restore()

ICONS = {"sunny": sun_icon, "rainy": rain_icon, "windy": wind_icon}
KCOL = {"sunny": SUNC, "rainy": RAINC, "windy": WINDC}

def sun_hat(c, T=0.0):
    ellipse(c, 0, 18, 125, 34); fs(c, "#F4D58D", "#B8913E", 4)
    c.new_path(); c.arc(0, 18, 68, pi, 2 * pi); c.close_path(); fs(c, "#F7DD9F", "#B8913E", 4)
    c.save(); c.new_path(); c.arc(0, 18, 68, pi, 2 * pi); c.close_path(); c.clip()
    c.new_path(); c.rectangle(-70, -6, 140, 18); c.set_source_rgba(*hexc("#F28C9B")); c.fill(); c.restore()
    c.new_path(); c.arc(40, 2, 13, 0, 2 * pi); c.set_source_rgba(*hexc("#FFFFFF")); c.fill()
    c.new_path(); c.arc(40, 2, 6, 0, 2 * pi); c.set_source_rgba(*hexc("#F7B733")); c.fill()

def umbrella(c, k=1.0, T=0.0):
    c.save(); c.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, -150); c.line_to(0, 40); c.curve_to(0, 70, -40, 70, -40, 40)
    c.set_source_rgba(*hexc("#6B4A3A")); c.set_line_width(10); c.stroke()
    cols = ("#E8504A", "#F2C230", "#E8504A", "#F2C230")
    for j in range(4):
        a0 = pi + j * pi / 4; a1 = a0 + pi / 4
        c.new_path(); c.move_to(0, -150); c.arc(0, -150, 150, a0, a1); c.close_path(); fs(c, cols[j], lw=4)
    c.new_path(); c.arc(0, -300, 9, 0, 2 * pi); c.set_source_rgba(*hexc("#6B4A3A")); c.fill()
    c.restore()

def boots(c, T=0.0):
    for bx in (-45, 45):
        rrect(c, bx - 22, -80, 44, 80, 12); fs(c, "#F2C230", "#B08A1A", 4)
        rrect(c, bx - 22, -18, 64, 22, 10); fs(c, "#F2C230", "#B08A1A", 4)

def kite(c, T=0.0, tail=1.0):
    c.save(); c.rotate(0.12 * math.sin(T * 2.4))
    pts = ((0, -80), (55, 0), (0, 95), (-55, 0))
    cols = ("#E8504A", "#3D8BD9", "#F2C230", "#4DB35E")
    for j in range(4):
        a = pts[j]; b = pts[(j + 1) % 4]
        c.new_path(); c.move_to(0, 0); c.line_to(*a); c.line_to(*b); c.close_path(); c.set_source_rgba(*hexc(cols[j])); c.fill()
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); c.set_source_rgba(*hexc("#4A3B35", 0.55)); c.set_line_width(5); c.stroke()
    c.new_path(); c.move_to(0, -80); c.line_to(0, 95); c.move_to(-55, 0); c.line_to(55, 0); c.set_line_width(3); c.stroke()
    # wavy tail with little bows
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, 95)
    for j in range(1, 9):
        c.line_to(math.sin(T * 5 + j) * 14 * tail, 95 + j * 22 * tail)
    c.set_source_rgba(*hexc("#4A3B35", 0.6)); c.set_line_width(4); c.stroke()
    for j in (3, 6):
        x = math.sin(T * 5 + j) * 14 * tail; y = 95 + j * 22 * tail
        for sd in (-1, 1):
            c.new_path(); c.move_to(x, y); c.line_to(x + sd * 18, y - 10); c.line_to(x + sd * 18, y + 10); c.close_path()
            c.set_source_rgba(*hexc(("#F28C9B", "#8E6BD1")[j % 2])); c.fill()
    c.restore()

ITEMS = {"sunhat": sun_hat, "umbrella": lambda c, T=0.0: umbrella(c, 1.0, T), "kite": kite}

def wcard(ctx, x, y, kind, label, k, T, s=1.0, glow_k=0.0, w=240, h=270):
    """A weather card: icon on top, word below."""
    if k <= 0: return
    if glow_k > 0: glow(ctx, x, y, 190 * s, glow_k, T)
    col = KCOL[kind]
    def d(c):
        rrect(c, -w / 2, -h / 2, w, h, 34); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
        c.set_source_rgba(*hexc(col)); c.set_line_width(8); c.stroke()
        c.save(); c.translate(0, -35); ICONS[kind](c, T); c.restore()
        fit_text(c, label, 0, h / 2 - 32, 50, w - 30, col)
    pop(ctx, x, y, k, s, d)

def icard(ctx, x, y, item, label, k, T, s=1.0, glow_k=0.0, col=PURP, w=240, h=270):
    """An item card for the matching game."""
    if k <= 0: return
    if glow_k > 0: glow(ctx, x, y, 190 * s, glow_k, T)
    def d(c):
        rrect(c, -w / 2, -h / 2, w, h, 34); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
        c.set_source_rgba(*hexc(col)); c.set_line_width(8); c.stroke()
        c.save(); c.translate(0, -30)
        if item == "umbrella": c.translate(0, 70); c.scale(0.55, 0.55); umbrella(c, 1.0, T)
        elif item == "kite": c.scale(0.62, 0.62); c.translate(0, -40); kite(c, T, 0.6)
        else: c.scale(0.8, 0.8); sun_hat(c, T)
        c.restore()
        fit_text(c, label, 0, h / 2 - 32, 46, w - 30, col)
    pop(ctx, x, y, k, s, d)

def big_drop(ctx, x, y, a, s=1.0):
    if a <= 0: return
    ctx.new_path(); ctx.move_to(x, y - 34 * s); ctx.curve_to(x + 22 * s, y, x + 20 * s, y + 22 * s, x, y + 22 * s)
    ctx.curve_to(x - 20 * s, y + 22 * s, x - 22 * s, y, x, y - 34 * s); ctx.set_source_rgba(*hexc("#3D7FD0", a)); ctx.fill()
    ctx.new_path(); ctx.arc(x - 7 * s, y + 4 * s, 5 * s, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.fill()

def splash(ctx, T, t, t0, x, y):
    if t < t0 or t > t0 + 0.9: return
    p = (t - t0) / 0.9
    for i in range(6):
        a = pi + (i + 0.5) * pi / 6
        dx = math.cos(a) * 110 * p; dy = math.sin(a) * 90 * math.sin(p * pi)
        ctx.new_path(); ctx.arc(x + dx, y + dy, 10 * (1 - p * 0.5), 0, 2 * pi); ctx.set_source_rgba(*hexc("#7FB2E8", 1 - p)); ctx.fill()

def dashed(ctx, x0, y0, x1, y1, col, k):
    if k <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9); ctx.set_dash([2, 20])
    ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k)
    ctx.set_source_rgba(*hexc(col, 0.9)); ctx.stroke(); ctx.set_dash([])

def answer(ctx, sc, t, T, kind, li=0):
    """Scenes that open with "Let's see. <Answer>! Great job!"."""
    m = marks(sc, li)
    gk = kfrom(t, m[1], 0.5)
    wcard(ctx, 540, CARD_Y, kind, TXT[kind + "_x"], gk, T, 1.15 * pulse(t, m[1], m[1] + 1.2), glow_k=gk * (1 - ramp(t, m[2] + 0.8, m[2] + 1.4)))
    burst(ctx, 540, CARD_Y, bk(t, m[1], 0.7), KCOL[kind], 190)
    if t > m[1]: sparkles(ctx, T, (T - t) + m[1], 540, CARD_Y, 200, n=8)
    return m

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t   # scene start, in episode time
    if s == 1:
        # hook: a rainbow paints itself across the sky and the sun pops out
        yard(ctx, T, sun_s=kfrom(t, 0.0, 0.7), sun_glow=1.0, rainbow=ramp(t, 0.1, 1.3))
        title(ctx, TXT["title"], t, BLUE)
        for i, kind in enumerate(("sunny", "rainy", "windy")):
            k = kfrom(t, 0.5 + i * 0.3, 0.5) * (1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"] + 0.3))
            pop(ctx, 330 + i * 210, 960 + 10 * math.sin(T * 2 + i), k, 1.0, lambda c, kd=kind: ICONS[kd](c, T))
        sparkles(ctx, T, T0 + 0.9, 540, 900, 320, n=8)
        bk_ = L[2]["start"]
        bx = lerp(1250, BX, ease_out((t - bk_) / 1.0)) if t > bk_ else 1300
        mattw(ctx, T, t, mo, wave_on=1.0 - ramp(t, L[1]["start"] + 1.5, L[1]["start"] + 2.0) * 0.6, look=0.3)
        bunny(ctx, bx, GROUND, BS, T, hop=hop_at(t, bk_, 22, 1.4), wave=(1.2 + 0.3 * math.sin(T * 6)) if t > bk_ + 1.0 else None)
    elif s == 2:
        yard(ctx, T)
        title(ctx, TXT["kinds_t"], t, PURP)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        for i, kind in enumerate(("sunny", "rainy", "windy")):
            wcard(ctx, ROW[i], CARD_Y, kind, TXT[kind], kfrom(t, m1[i] - 0.05, 0.45), T, 0.92 * pulse(t, m1[i], m1[i] + 0.9))
        pill(ctx, 540, PILL_Y + 40, TXT["guess"], YT, kfrom(t, m2[1], 0.4), 58)
        point = ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4))
        mattw(ctx, T, t, mo, right=0.25 + 1.6 * point, left=0.25 + 1.2 * ramp(t, m2[1], m2[1] + 0.4), look=0.3)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m2[1], 14, 1.4), wave=2.0 if t > m2[1] + 0.3 else None)
    elif s == 3:
        m0 = marks(sc, 0)
        glowk = ramp(t, m0[1], m0[1] + 1.0)
        yard(ctx, T, sun_s=1.0 + 0.25 * glowk, sun_glow=glowk)
        title2(ctx, t, TXT["guess_t"], SUNC, TXT["yourturn"], YT, L[2]["start"])
        pill(ctx, 540, PILL_Y, TXT["bright"], BLUE, kfrom(t, m0[1] + 0.2, 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 56)
        pill(ctx, 540, PILL_Y, TXT["warm"], SUNC, kfrom(t, L[1]["start"] + 0.2, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 56)
        # warm sun rays reaching down to Matt and Bunny
        rk = ramp(t, L[1]["start"], L[1]["start"] + 0.6)
        if rk > 0:
            for i in range(5):
                a = 0.55 * rk * (0.6 + 0.4 * math.sin(T * 2 + i))
                ctx.new_path(); ctx.move_to(SUN[0], SUN[1]); ctx.line_to(80 + i * 200, 1500); ctx.line_to(180 + i * 200, 1500); ctx.close_path()
                ctx.set_source_rgba(*hexc("#FFE58A", 0.18 * a)); ctx.fill()
        ear_cue(ctx, 540, PILL_Y, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        up = ramp(t, m0[0], m0[0] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4))
        mattw(ctx, T, t, mo, right=0.25 + 2.3 * up, look=0.5)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[1]["start"] + 0.3, 8, 1.0))
    elif s == 4:
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        yard(ctx, T, sun_glow=0.5, bloom=0.25 + 0.75 * ramp(t, L[2]["start"], L[2]["start"] + 1.6))
        title(ctx, TXT["sunny_x"], t, SUNC)
        m0 = answer(ctx, sc, t, T, "sunny")
        pill(ctx, 540, PILL_Y, TXT["great"], GREEN, kfrom(t, m0[2], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 60)
        if t > m0[2]: floating_hearts(ctx, T, T0 + m0[2], 540, 1250, n=5)
        hk = kfrom(t, m1[1], 0.5)
        draw_at(ctx, PROP[0], PROP[1] + 40 + 6 * math.sin(T * 2), lambda c: sun_hat(c, T), 1.45 * (0.6 + 0.4 * hk), min(1, hk * 1.6))
        pill(ctx, 540, PILL_Y, TXT["sunhat"], SUNC, kfrom(t, m1[1] + 0.2, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 56)
        pill(ctx, 540, PILL_Y, TXT["flowers"], PINK, kfrom(t, L[2]["start"] + 0.6, 0.4), 56)
        cheer = ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer + 1.0 * ramp(t, m1[1], m1[1] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), hop=hop_at(t, m0[1], 14, 1.4), look=0.3)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 16, 1.4) + hop_at(t, L[2]["start"] + 0.8, 10, 1.2), wave=2.2 if m0[1] < t < L[1]["start"] else None)
    elif s == 5:
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        cloud = ramp(t, m0[1] - 0.3, m0[1] + 2.0)
        rain = ramp(t, m1[0] - 0.4, m1[0] + 0.6)
        yard(ctx, T, cloud=cloud, rain=rain, bloom=1.0 - 0.4 * cloud)
        title2(ctx, t, TXT["guess_t"], RAINC, TXT["yourturn"], YT, L[2]["start"])
        pill(ctx, 540, PILL_Y, TXT["clouds"], "#6F7F96", kfrom(t, m0[1] + 0.2, 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 56)
        for j, m in enumerate(m1):
            p = ramp(t, m - 0.1, m + 0.9)
            a = (1 - ramp(t, m + 0.7, m + 1.0)) if t > m - 0.1 else 0
            big_drop(ctx, 330 + j * 140, 760 + 300 * p, a, 1.3)
        pill(ctx, 540, PILL_Y, TXT["drip"], RAINC, kfrom(t, m1[0], 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 58)
        ear_cue(ctx, 540, PILL_Y, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        look_up = ramp(t, m0[0], m0[0] + 0.5)
        mattw(ctx, T, t, mo, right=0.25 + 1.2 * ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)), look=0.3 + 0.3 * look_up)
        bunny(ctx, BX, GROUND, BS, T, hop=4 * beat(t, m1, 0.5))
    elif s == 6:
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        yard(ctx, T, cloud=1.0, rain=1.0, bloom=0.6, puddle=1.0)
        title(ctx, TXT["rainy_x"], t, RAINC)
        m0 = answer(ctx, sc, t, T, "rainy")
        pill(ctx, 540, PILL_Y, TXT["gotit"], GREEN, kfrom(t, m0[2], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 60)
        if t > m0[2]: floating_hearts(ctx, T, T0 + m0[2], 540, 1250, n=5)
        uk = kfrom(t, m1[1], 0.6)
        draw_at(ctx, PROP[0] - 30, PROP[1] + 110, lambda c: umbrella(c, uk, T), 0.95, uk, rot=0.06 * math.sin(T * 1.5))
        bok = kfrom(t, m1[2], 0.5)
        draw_at(ctx, PROP[0] + 150, PROP[1] + 160, lambda c: boots(c, T), 0.85 * (0.6 + 0.4 * bok), min(1, bok * 1.6))
        pill(ctx, 540, PILL_Y, TXT["umbrella"], RED, kfrom(t, m1[1] + 0.2, 0.4) * (1 - ramp(t, m1[2] - 0.1, m1[2] + 0.2)), 56)
        pill(ctx, 540, PILL_Y, TXT["boots"], GOLD, kfrom(t, m1[2] + 0.2, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 56)
        pill(ctx, 540, PILL_Y, TXT["splash"], RAINC, kfrom(t, m2[1], 0.4), 58)
        for m in m2[1:]:
            splash(ctx, T, t, m + 0.45, BX, 1495)
        cheer = ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer, hop=hop_at(t, m0[1], 14, 1.4), look=0.3)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m2[1] - 0.05, 20, 1.0) + hop_at(t, m2[2] - 0.05, 20, 1.0), wave=2.0 if t > m2[2] + 1.0 else None)
    elif s == 7:
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        rain = 1 - ramp(t, 0.2, 1.4)
        cloud = 1 - ramp(t, 0.6, 2.6)
        wind = ramp(t, m1[0] - 0.5, m1[0] + 0.6)
        yard(ctx, T, cloud=cloud, rain=rain, wind=wind, bloom=0.6 + 0.4 * (1 - cloud), puddle=1 - ramp(t, 0.5, 3.0))
        title2(ctx, t, TXT["guess_t"], WINDC, TXT["yourturn"], YT, L[2]["start"])
        pill(ctx, 540, PILL_Y, TXT["listen"], TEAL, kfrom(t, m0[1], 0.4) * (1 - ramp(t, m1[0] - 0.2, m1[0] + 0.1)), 56)
        pill(ctx, 540, PILL_Y, TXT["whoosh"], WINDC, kfrom(t, m1[0], 0.4) * (1 - ramp(t, m1[2] - 0.1, m1[2] + 0.2)), 58)
        pill(ctx, 540, PILL_Y, TXT["leaves"], GREEN, kfrom(t, m1[2] + 0.1, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 56)
        ear_cue(ctx, 540, PILL_Y, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        cup = ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4))   # hand by the ear: listen
        mattw(ctx, T, t, mo, right=0.25 + 2.5 * cup, look=0.2 + 0.4 * wind)
        bunny(ctx, BX, GROUND, BS, T, hop=6 * beat(t, m1[:2], 0.6))
    elif s == 8:
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        yard(ctx, T, sun=0.8, wind=1.0)
        title(ctx, TXT["windy_x"], t, WINDC)
        ck = 1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)
        ctx.push_group()
        m0 = answer(ctx, sc, t, T, "windy")
        pill(ctx, 540, PILL_Y, TXT["great"], GREEN, kfrom(t, m0[2], 0.4), 60)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(ck)
        if m0[2] < t < L[1]["start"] + 1.0: floating_hearts(ctx, T, T0 + m0[2], 540, 1250, n=5)
        # the kite: from Matt's raised hand, up, up, up into the sky
        arm_up = ramp(t, m1[1] - 0.3, m1[1] + 0.2)
        ang = 0.25 + 2.35 * arm_up
        hx, hy = matt_hand(T, ang)
        kk = kfrom(t, m1[1], 0.5)
        steps = [ramp(t, m, m + 0.8) for m in m2[:3]]
        lift = sum(steps) / 3
        kx = hx + 140 + 220 * lift + 20 * math.sin(T * 1.7)
        ky = hy - 170 - 290 * lift + 14 * math.sin(T * 2.3)
        if kk > 0:
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.move_to(hx, hy)
            ctx.curve_to(hx + 60, hy - 30, kx - 60, ky + 140, kx, ky + 40)
            ctx.set_source_rgba(1, 1, 1, 0.9 * min(1, kk * 1.5)); ctx.set_line_width(3); ctx.stroke()
            pop(ctx, kx, ky, kk, 0.9, lambda c: kite(c, T))
        pill(ctx, 560, PILL_Y + 60, TXT["kite"], PURP, kfrom(t, m1[1] + 0.2, 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3)), 56)
        pill(ctx, 560, PILL_Y + 60, TXT["up"], PURP, kfrom(t, m2[0], 0.4), 56)
        cheer = ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer + 1.6 * ramp(t, lend(sc, 2), lend(sc, 2) + 0.4), right=max(0.25 + 2.0 * cheer, ang), hop=hop_at(t, m0[1], 14, 1.4), look=0.35)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 16, 1.4) + 6 * beat(t, m2[:3], 0.6), wave=2.2 if t > lend(sc, 2) else None)
    elif s in (9, 10):
        yard(ctx, T, sun=0.9, sun_s=0.8)
        dim(ctx, 0.25)
        items = (("sunhat", TXT["sunhat"], SUNC), ("umbrella", TXT["umbrella"], RED), ("kite", TXT["kite"], PURP))
        if s == 9:
            m0 = marks(sc, 0); m1 = marks(sc, 1)
            title2(ctx, t, TXT["match_t"], PURP, TXT["yourturn"], YT, L[2]["start"])
            for i, (it, lab, col) in enumerate(items):
                icard(ctx, ROW[i], CARD_Y, it, lab, kfrom(t, L[0]["start"] + 0.8 + i * 0.35, 0.45), T, 0.92, col=col)
            rk = kfrom(t, m1[0], 0.5)
            pop(ctx, 430, 1215, rk, 1.0, lambda c: rain_icon(c, T, 1.1))
            pill(ctx, 540, PILL_Y, TXT["rainy_day"], RAINC, kfrom(t, m1[0] + 0.2, 0.4) * (1 - ramp(t, m1[1] - 0.1, m1[1] + 0.2)), 54)
            pill(ctx, 540, PILL_Y, TXT["need"], PURP, kfrom(t, m1[1], 0.4), 54)
            ear_cue(ctx, 640, 1225, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
            point = ramp(t, L[2]["start"], L[2]["start"] + 0.4)
            mattw(ctx, T, t, mo, x=125, s=0.5, ground=GROUND + 40, right=0.25 + 1.6 * point)
            bunny(ctx, 930, GROUND + 40, 0.4, T, hop=hop_at(t, L[2]["start"] + 0.3, 8, 1.0))
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1)
            title(ctx, TXT["welldone"], t, GREEN)
            gk = {1: kfrom(t, m0[1], 0.4), 0: kfrom(t, m1[1], 0.4), 2: kfrom(t, m1[3], 0.4)}
            for i, (it, lab, col) in enumerate(items):
                icard(ctx, ROW[i], CARD_Y, it, lab, 1.0, T, 0.92 * pulse(t, [m1[1], m0[1], m1[3]][i], [m1[1], m0[1], m1[3]][i] + 1.0), glow_k=gk[i] * 0.8, col=col)
            # the weather icon slides under its match, with a dotted line
            for i, kind, t0 in ((1, "rainy", m0[1]), (0, "sunny", m1[0]), (2, "windy", m1[2])):
                k = kfrom(t, t0, 0.5)
                dashed(ctx, ROW[i], CARD_Y + 140, ROW[i], 1100, KCOL[kind], ramp(t, t0 + 0.1, t0 + 0.6))
                f = (lambda c, kd=kind: ICONS[kd](c, T, 0.75)) if kind != "sunny" else (lambda c: sun_icon(c, T, 36))
                pop(ctx, ROW[i], 1170, k, 1.0, f)
                burst(ctx, ROW[i], CARD_Y, bk(t, t0 + 0.6), KCOL[kind], 150)
            pill(ctx, 540, 1330, TXT["welldone"], GREEN, kfrom(t, m0[2], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)), 58)
            pill(ctx, 540, 1330, TXT["matched"], PINK, kfrom(t, L[2]["start"] + 0.2, 0.4) * (1 - ramp(t, L[3]["start"], L[3]["start"] + 0.3)), 58)
            m3 = marks(sc, 3)
            pill(ctx, 540, 1330, TXT["clap"], ORNG, kfrom(t, m3[1], 0.4), 58)
            for m in m3[1:]:
                burst(ctx, 540, 1330, bk(t, m, 0.6), ORNG, 220)
            if t > L[2]["start"]:
                sparkles(ctx, T, T0 + L[2]["start"], 540, 1000, 300, n=8)
                floating_hearts(ctx, T, T0 + L[2]["start"] + 0.2, 540, 1400, n=5)
            cheer = max(ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)), ramp(t, L[2]["start"], L[2]["start"] + 0.4))
            mattw(ctx, T, t, mo, x=125, s=0.5, ground=GROUND + 40, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer, hop=hop_at(t, m0[1], 12, 1.2) + hop_at(t, L[2]["start"], 12, 1.4))
            bunny(ctx, 930, GROUND + 40, 0.4, T, hop=hop_at(t, m0[1], 12, 1.2) + hop_at(t, L[2]["start"], 12, 1.4), wave=2.2 if cheer > 0.5 else None)
    elif s == 11:
        yard(ctx, T, sun=0.9, sun_s=0.8)
        dim(ctx, 0.35)
        title(ctx, TXT["rem_t"], t, GREEN)
        m1 = marks(sc, 1)
        kinds = ("sunny", "rainy", "windy")
        its = ("sunhat", "umbrella", "kite")
        cur = -1
        for i in range(3):
            if t > m1[2 * i] - 0.1: cur = i
        for i, kind in enumerate(kinds):
            t0 = m1[2 * i]
            on = cur == i and t < lend(sc, 1) + 0.3
            wcard(ctx, ROW[i], CARD_Y, kind, TXT[kind], kfrom(t, t0 - 0.1, 0.45), T, 0.92 * pulse(t, t0, t0 + 1.0), glow_k=0.8 if on else 0.0)
            ik = kfrom(t, m1[2 * i + 1] - 0.1, 0.45)
            def itemf(c, it=its[i]):
                if it == "umbrella": c.translate(0, 80); c.scale(0.62, 0.62); umbrella(c, 1.0, T)
                elif it == "kite": c.scale(0.75, 0.75); c.translate(0, -40); kite(c, T, 0.5)
                else: c.scale(1.05, 1.05); sun_hat(c, T)
            pop(ctx, ROW[i], 1120, ik, 1.0, itemf)
        pill(ctx, 540, 1300, TXT["rem"][max(cur, 0)], KCOL[kinds[max(cur, 0)]], kfrom(t, m1[1], 0.4) * (1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"] + 0.1)) if cur >= 0 else 0, 54)
        pill(ctx, 540, 1300, TXT["every"], PINK, kfrom(t, L[2]["start"] + 0.3, 0.4), 52)
        if t > L[2]["start"]: sparkles(ctx, T, T0 + L[2]["start"], 540, 1000, 320, n=8)
        hm = hop_at(t, L[2]["start"], 14, 1.6)
        cheer = ramp(t, L[2]["start"], L[2]["start"] + 0.4)
        mattw(ctx, T, t, mo, x=125, s=0.5, ground=GROUND + 40, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer, hop=hm)
        bunny(ctx, 930, GROUND + 40, 0.4, T, hop=hm * 0.9 + 4 * beat(t, m1[::2], 0.5))
    elif s == 12:
        m0 = marks(sc, 0)
        yard(ctx, T, sun_glow=0.6, rain=0.5 * (1 - ramp(t, 0.5, 3.0)), rainbow=1.0, rainbow_a=ramp(t, m0[1] - 0.2, m0[1] + 1.6), bloom=1.0)
        title2(ctx, t, TXT["rainbow_t"], PURP, TXT["bye_t"], ORNG, L[1]["start"])
        if t > m0[1] + 1.5: sparkles(ctx, T, T0 + m0[1] + 1.5, 540, 950, 320, n=8)
        on = ramp(t, 0.2, 0.7)
        mattw(ctx, T, t, mo, wave_on=on, look=0.3)
        bunny(ctx, BX, GROUND, BS, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        if t > L[1]["start"]:
            floating_hearts(ctx, T, T0 + L[1]["start"], 540, 1250, n=5, life=3.5)
    caption(ctx, sc, t)
