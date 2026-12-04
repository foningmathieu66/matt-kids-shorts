"""Episodio 11 (español): A Ordenar con Matt — un canto original para ordenar, con acciones, en el cuarto de juegos."""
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

TITLE = 'A Ordenar con Matt'
LANG = "es"
N, M = "ef_dora", "em_alex"   # narrator, Matt (Spanish)
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format: an original rhythmic chant ("Tidy, tidy, one, two, three!") plus
# little verses for each kind of toy, with actions to copy (clap, stretch,
# jump, wave). Two "your turn" questions end scenes 7 and 10; the answer opens
# the next scene with "Let's see..." so children get a calm pause to answer.
LINES = [
    (1, N, '¡Hola, amigos! Este es Matt.'),
    (1, M, '¡Hola! ¡Vamos a ordenar, con un canto para ordenar!'),
    (1, N, '¡Y aquí viene Bunny!'),
    (2, N, '¡Ay, mira!|¡Hay juguetes por todas partes!'),
    (2, M, '¡Cada juguete tiene su casa!'),
    (3, N, 'Este es nuestro canto para ordenar. ¡Escucha!'),
    (3, M, '¡A ordenar,|a ordenar!|Cada juguete|a su lugar.'),
    (4, N, '¡Tu turno! ¡Aplaude y dilo con nosotros!'),
    (4, N, '¡A ordenar,|a ordenar!|Cada juguete|a su lugar.'),
    (4, N, '¡Muy bien, amigos!'),
    (5, N, '¡Bloques, bloques,|a la caja, sí!|Rojo y azul,|y amarillo aquí!'),
    (5, M, '¡Adentro van!|¡Plop,|plop,|plop!'),
    (5, N, '¡Los bloques están en casa!'),
    (6, N, '¡Libros, libros,|arriba van!|En el estante,|en fila están.'),
    (6, N, '¡Estira los brazos, como Matt!|¡Estira,|estira!'),
    (6, M, '¡Uno,|dos,|tres libros!'),
    (7, N, 'Y aquí está Teddy.'),
    (7, M, '¿Dónde duerme Teddy?'),
    (7, N, '¿En la caja,|o en la cama?'),
    (8, N, 'Veamos.|¡En la cama! ¡Muy bien!'),
    (8, N, 'Osito suave,|a descansar,|en la almohada|va a soñar.'),
    (8, M, '¡Listo, Teddy!'),
    (9, N, '¡Pelotas, pelotas,|botan sin parar,|a la canasta!|¡Vamos a contar!'),
    (9, M, '¡Uno,|dos,|tres!'),
    (9, N, '¡Salta como una pelota!|¡Salta,|salta,|salta!'),
    (10, N, 'Mira bien.|Un juguete sigue afuera.'),
    (10, N, '¿Lo puedes encontrar?'),
    (11, N, 'Veamos.|¡Los crayones! ¡Los encontraste!'),
    (11, M, 'Los crayones van en el vaso. ¡Listo!'),
    (11, N, 'El cuarto de juegos está ordenado.|¡Hurra!'),
    (12, N, '¡Recordemos!|Cada juguete tiene su casa.'),
    (12, N, 'Bloques en la caja.|Libros en el estante.|Teddy en la cama.|Pelotas en la canasta.'),
    (12, M, '¡Ordenar es divertido!'),
    (13, N, '¡Saludemos, y digamos nuestro canto!'),
    (13, N, '¡A ordenar,|a ordenar!|Cada juguete|a su lugar.'),
    (13, M, '¡Sigue aprendiendo, y recuerda ser amable! ¡Hasta la próxima!'),
]

# on-screen words (kept together so the Spanish version can swap them)
TXT = dict(
    title='¡A Ordenar!',
    mess='¡Juguetes por todas partes!',
    home='Cada juguete tiene su casa',
    chant_t='Nuestro Canto',
    chant=['¡A ordenar,', 'a ordenar!', 'Cada juguete', 'a su lugar.'],
    yourturn='¡Tu Turno!',
    clap='¡plas!',
    great='¡Muy bien!',
    blocks_t='¡A la Caja!',
    blocks_v=['¡Bloques, bloques, a la caja, sí!', '¡Rojo y azul, y amarillo aquí!'],
    plop='¡plop!',
    hooray='¡Hurra!',
    books_t='¡Al Estante!',
    books_v=['¡Libros, libros, arriba van!', 'En el estante, en fila están.'],
    stretch='¡estira!',
    teddy_t='¿Dónde Duerme Teddy?',
    boxq='¿caja?',
    bedq='¿cama?',
    bed_t='¡La Cama de Teddy!',
    bed='¡cama!',
    teddy_v=['Osito suave, a descansar,', 'en la almohada va a soñar.'],
    balls_t='¡A la Canasta!',
    balls_v=['¡Pelotas, pelotas, botan sin parar,', 'a la canasta! ¡Vamos a contar!'],
    jump='¡salta!',
    find_t='¡Encuéntralo!',
    found_t='¡Los Encontraste!',
    crayons='¡crayones!',
    tidy_t='¡Todo Ordenado!',
    rem_t='¡Recordemos!',
    cards=['Caja', 'Estante', 'Cama', 'Canasta'],
    bye_t='¡Adiós, Amigos!',
)

RED = "#D9534A"
BLUE = "#3D8BD9"
YEL = "#F2B62C"
GREEN = "#3FA34D"
PINK = "#D9517C"
ORNG = "#E0742A"
GOLD = "#E8A317"
PURP = "#8E6BD1"
TEAL = "#1E9C8F"
YT = "#D9517C"      # your turn
CHANT_COLS = (TEAL, ORNG, PURP, PINK)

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
    """0..1 bump that peaks shortly after each mark."""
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

def matt_hand(x, s, T, ang, hop=0.0, side=1, ground=GROUND):
    bob = math.sin(T * 2.2) * 4
    return x + side * (78 + math.sin(ang) * 150) * s, ground - hop + (-310 + bob + math.cos(ang) * 150) * s

def fade_in(ctx, k, f):
    if k <= 0: return
    ctx.push_group(); f(); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k))

# ---------------- the playroom ----------------
DOTS = [(x, y) for y in range(190, 1270, 110) for x in range(60 + (55 if (y // 110) % 2 else 0), 1080, 110)]
FLAGS = ("#F28C9B", "#7EC8E3", "#F7C948", "#8FD07F", "#B9A6E8")

def bunting(ctx, T):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    pts = []
    for i in range(12):
        x = 30 + i * 92; y = 650 + 22 * math.sin(i / 11 * pi)
        pts.append((x, y))
    ctx.new_path(); ctx.move_to(0, 645)
    for x, y in pts: ctx.line_to(x, y)
    ctx.line_to(1080, 645); ctx.set_source_rgba(*hexc("#B48A6A", 0.7)); ctx.set_line_width(4); ctx.stroke()
    for i, (x, y) in enumerate(pts[:-1]):
        sw = math.sin(T * 1.4 + i) * 0.05
        ctx.save(); ctx.translate(x + 46, y + 8); ctx.rotate(sw)
        ctx.new_path(); ctx.move_to(-30, 0); ctx.line_to(30, 0); ctx.line_to(0, 54); ctx.close_path()
        ctx.set_source_rgba(*hexc(FLAGS[i % 5])); ctx.fill(); ctx.restore()

def window(ctx, T, warm=False):
    x, y, w, h = 640, 720, 280, 320
    rrect(ctx, x - 14, y - 14, w + 28, h + 28, 26); fs(ctx, "#FFFFFF", "#B48A6A", 5)
    ctx.save(); rrect(ctx, x, y, w, h, 16); ctx.clip()
    g = cairo.LinearGradient(0, y, 0, y + h)
    if warm:
        g.add_color_stop_rgb(0, *hexc("#F6A98B")[:3]); g.add_color_stop_rgb(1, *hexc("#FFE0B0")[:3])
    else:
        g.add_color_stop_rgb(0, *hexc("#8FD0F7")[:3]); g.add_color_stop_rgb(1, *hexc("#DFF3FF")[:3])
    ctx.set_source(g); ctx.paint()
    sx, sy = (x + 200, y + 230) if warm else (x + 210, y + 80)
    ctx.new_path(); ctx.arc(sx, sy, 42, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFB86A" if warm else "#FFD95A")); ctx.fill()
    cx = x - 120 + ((T * 12) % (w + 240))
    ctx.set_source_rgba(1, 1, 1, 0.92)
    for dx, dy, r in ((0, 0, 28), (30, -14, 34), (62, 0, 28)):
        ctx.new_path(); ctx.arc(cx + dx, y + 150 + dy, r, 0, 2 * pi); ctx.fill()
    ctx.new_path(); ctx.move_to(x, y + h); ctx.curve_to(x + 90, y + h - 70, x + 190, y + h - 50, x + w, y + h - 80)
    ctx.line_to(x + w, y + h); ctx.close_path(); ctx.set_source_rgba(*hexc("#9BD48C" if not warm else "#C9C98A")); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(*hexc("#FFFFFF")); ctx.set_line_width(12)
    ctx.new_path(); ctx.move_to(x + w / 2, y); ctx.line_to(x + w / 2, y + h); ctx.stroke()
    ctx.new_path(); ctx.move_to(x, y + h / 2); ctx.line_to(x + w, y + h / 2); ctx.stroke()
    # soft curtains
    for side in (-1, 1):
        cxp = x - 30 if side < 0 else x + w + 30
        ctx.new_path(); ctx.move_to(cxp - 40 * side * -1 if False else cxp, y - 40)
        ctx.curve_to(cxp + side * -10, y + 120, cxp + side * 40, y + 260, cxp + side * 10, y + h + 40)
        ctx.line_to(cxp + side * 70, y + h + 40); ctx.curve_to(cxp + side * 90, y + 200, cxp + side * 60, y + 80, cxp + side * 70, y - 40)
        ctx.close_path(); ctx.set_source_rgba(*hexc("#F7B9C8")); ctx.fill()
    rrect(ctx, x - 120, y - 52, w + 240, 18, 9); ctx.set_source_rgba(*hexc("#C98B5B")); ctx.fill()

def wall_picture(ctx):
    rrect(ctx, 150, 760, 200, 160, 16); fs(ctx, "#FFF8EC", "#C98B5B", 10)
    ctx.new_path(); ctx.move_to(170, 900); ctx.curve_to(210, 840, 250, 850, 280, 880); ctx.curve_to(300, 860, 320, 860, 330, 900)
    ctx.close_path(); ctx.set_source_rgba(*hexc("#8FD07F")); ctx.fill()
    ctx.new_path(); ctx.arc(290, 810, 24, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()

def room(ctx, T, warm=False):
    g = cairo.LinearGradient(0, 0, 0, 1300)
    if warm:
        g.add_color_stop_rgb(0, *hexc("#FFD9BE")[:3]); g.add_color_stop_rgb(1, *hexc("#FFEBD6")[:3])
    else:
        g.add_color_stop_rgb(0, *hexc("#FDE3D2")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF4E8")[:3])
    ctx.set_source(g); ctx.paint()
    for x, y in DOTS:
        ctx.new_path(); ctx.arc(x, y, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F4C8B0", 0.45)); ctx.fill()
    bunting(ctx, T)
    window(ctx, T, warm)
    wall_picture(ctx)
    # floor
    ctx.new_path(); ctx.rectangle(0, 1280, W, 24); ctx.set_source_rgba(*hexc("#F3D7BC")); ctx.fill()
    g = cairo.LinearGradient(0, 1304, 0, H)
    g.add_color_stop_rgb(0, *hexc("#E3BD8E")[:3]); g.add_color_stop_rgb(1, *hexc("#D3A673")[:3])
    ctx.set_source(g); ctx.rectangle(0, 1304, W, H - 1304); ctx.fill()
    ctx.set_source_rgba(*hexc("#B98A58", 0.35)); ctx.set_line_width(3)
    ys = (1350, 1410, 1490, 1590, 1710, 1850)
    for i, y in enumerate(ys):
        ctx.new_path(); ctx.move_to(0, y); ctx.line_to(W, y); ctx.stroke()
        y0 = ys[i - 1] if i else 1304
        for k in range(6):
            x = (k * 210 + (i % 2) * 105) % W
            ctx.new_path(); ctx.move_to(x, y0); ctx.line_to(x, y); ctx.stroke()
    # round rug
    ellipse(ctx, 540, 1535, 500, 125); ctx.set_source_rgba(*hexc("#BFE3F0")); ctx.fill()
    ellipse(ctx, 540, 1535, 420, 100); ctx.set_source_rgba(*hexc("#FFF6D6")); ctx.fill()
    ellipse(ctx, 540, 1535, 330, 76); ctx.set_source_rgba(*hexc("#F9D8E2")); ctx.fill()

def dim(ctx, a=0.35):
    ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()

# ---------------- toys and their homes ----------------
def blockc(ctx, col, size=84):
    rrect(ctx, -size / 2, -size, size, size, 14); fs(ctx, col)
    rrect(ctx, -size / 2 + 11, -size + 11, size - 22, size - 22, 9); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    star(ctx, 0, -size / 2, size * 0.2, 0); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()

def book(ctx, col, w=46, h=132):
    rrect(ctx, -w / 2, -h, w, h, 8); fs(ctx, col)
    ctx.set_source_rgba(1, 1, 1, 0.55)
    ctx.new_path(); ctx.rectangle(-w / 2 + 5, -h + 18, w - 10, 8); ctx.fill()
    ctx.new_path(); ctx.rectangle(-w / 2 + 5, -30, w - 10, 8); ctx.fill()
    ctx.new_path(); ctx.arc(0, -h / 2, 8, 0, 2 * pi); ctx.fill()

def cball(ctx, r, col, rot=0.0):
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); fs(ctx, col)
    ctx.save(); ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.clip(); ctx.rotate(rot)
    ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(r * 0.26)
    ctx.new_path(); ctx.arc(0, r * 1.25, r * 1.15, pi * 1.1, pi * 1.9); ctx.stroke(); ctx.restore()
    ctx.new_path(); ctx.arc(-r * 0.35, -r * 0.4, r * 0.18, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

def teddy(ctx, T, wave=0.0):
    """Original little teddy bear, origin at its seat."""
    BR, LT, LN = "#C68A5A", "#EBC39A", "#8A5A3A"
    for fx in (-30, 30):
        ellipse(ctx, fx, -12, 22, 15); fs(ctx, BR, LN, 4)
        ellipse(ctx, fx, -12, 11, 8); ctx.set_source_rgba(*hexc(LT)); ctx.fill()
    ellipse(ctx, 0, -60, 50, 56); fs(ctx, BR, LN, 4)
    ellipse(ctx, 0, -52, 30, 34); ctx.set_source_rgba(*hexc(LT)); ctx.fill()
    ellipse(ctx, -50, -76, 16, 27, 0.5); fs(ctx, BR, LN, 4)
    ctx.save(); ctx.translate(46, -92); ctx.rotate(-0.5 - 1.6 * wave); ellipse(ctx, 0, 20, 16, 27); fs(ctx, BR, LN, 4); ctx.restore()
    for ex in (-38, 38):
        ctx.new_path(); ctx.arc(ex, -186, 19, 0, 2 * pi); fs(ctx, BR, LN, 4)
        ctx.new_path(); ctx.arc(ex, -186, 9, 0, 2 * pi); ctx.set_source_rgba(*hexc(LT)); ctx.fill()
    ctx.new_path(); ctx.arc(0, -146, 52, 0, 2 * pi); fs(ctx, BR, LN, 4)
    ellipse(ctx, 0, -128, 24, 18); ctx.set_source_rgba(*hexc(LT)); ctx.fill()
    ellipse(ctx, 0, -136, 9, 6); ctx.set_source_rgba(*hexc("#4A2E22")); ctx.fill()
    b = blink(T, 2.3)
    for ex in (-19, 19):
        ellipse(ctx, ex, -154, 6, 7 * b); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()
        ctx.new_path(); ctx.arc(ex * 1.9, -132, 9, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F28C9B", 0.45)); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc("#4A2E22")); ctx.set_line_width(4)
    ctx.new_path(); ctx.arc(0, -128, 11, pi * 0.15, pi * 0.85); ctx.stroke()

def box_back(ctx, lid):
    """Toy box, origin at base centre: inside and the open lid (behind the toys)."""
    e = ease(lid)
    rrect(ctx, -150, -205, 300, 60, 14); ctx.set_source_rgba(*hexc("#8A5A3A")); ctx.fill()
    if e > 0.02:
        ctx.push_group()
        rrect(ctx, -165, -200 - 120 * e, 330, 120 * e + 10, 18); fs(ctx, "#F2B66D", "#8A5A3A", 5)
        if e > 0.5:
            star(ctx, 0, -200 - 60 * e, 26, 0); ctx.set_source_rgba(*hexc("#FFF3B0", (e - 0.5) * 2)); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, e * 2))

def box_front(ctx, lid):
    e = ease(lid)
    rrect(ctx, -165, -190, 330, 190, 24); fs(ctx, "#E9A15A", "#8A5A3A", 5)
    ctx.set_source_rgba(*hexc("#C9803F", 0.6)); ctx.set_line_width(4)
    for y in (-130, -64):
        ctx.new_path(); ctx.move_to(-150, y); ctx.line_to(150, y); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -97, 46, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF3DE")); ctx.fill()
    star(ctx, 0, -97, 34, 0); fs(ctx, "#FFD45A", "#C9803F", 3)
    if e < 0.98:
        ctx.push_group(); rrect(ctx, -175, -214, 350, 36, 16); fs(ctx, "#F2B66D", "#8A5A3A", 5)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - e)

def toy_box(ctx, lid=0.0):
    box_back(ctx, lid); box_front(ctx, lid)

SHELF_SLOTS = [(-95, -232), (-45, -232), (5, -232)]   # upper-shelf book spots
def shelf(ctx, books=0, cols=(RED, BLUE, GREEN)):
    rrect(ctx, -175, -440, 350, 440, 18); fs(ctx, "#C98B5B", "#8A5A3A", 5)
    ctx.new_path(); ctx.rectangle(-150, -415, 300, 395); ctx.set_source_rgba(*hexc("#F6DEC4")); ctx.fill()
    for y in (-232, -20):
        ctx.new_path(); ctx.rectangle(-160, y, 320, 18); ctx.set_source_rgba(*hexc("#B57A4B")); ctx.fill()
    # a little plant on the lower shelf, and a bowl up top
    rrect(ctx, 60, -95, 64, 75, 12); fs(ctx, "#F28C9B", "#8A5A3A", 4)
    for a in (-0.6, 0.0, 0.6):
        ellipse(ctx, 92 + 34 * math.sin(a), -120 - 22 * math.cos(a), 16, 30, a); ctx.set_source_rgba(*hexc("#79BE6C")); ctx.fill()
    for i in range(books):
        x, y = SHELF_SLOTS[i]
        ctx.save(); ctx.translate(x, y); book(ctx, cols[i]); ctx.restore()

def bed(ctx):
    """Little bed, origin at base centre; the pillow spot is at (-82, -150)."""
    for x in (-140, 140):
        rrect(ctx, x - 12, -40, 24, 40, 6); ctx.set_source_rgba(*hexc("#A8714A")); ctx.fill()
    rrect(ctx, -175, -290, 40, 290, 18); fs(ctx, "#C98B5B", "#8A5A3A", 5)
    ctx.new_path(); ctx.arc(-155, -290, 26, 0, 2 * pi); fs(ctx, "#C98B5B", "#8A5A3A", 5)
    rrect(ctx, 135, -190, 40, 190, 18); fs(ctx, "#C98B5B", "#8A5A3A", 5)
    rrect(ctx, -140, -150, 280, 100, 22); fs(ctx, "#FFFFFF", "#8A5A3A", 4)
    rrect(ctx, -20, -158, 160, 110, 26); fs(ctx, "#8EC9F0", "#4A7FB0", 4)
    for dx, dy in ((20, -125), (70, -95), (110, -130), (40, -75)):
        ctx.new_path(); ctx.arc(dx, dy, 8, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    ellipse(ctx, -82, -150, 58, 28); fs(ctx, "#FFF8EC", "#9C8E86", 4)

def basket_back(ctx):
    ellipse(ctx, 0, -150, 128, 30); fs(ctx, "#9A6A3F", "#7A5030", 4)

def basket_front(ctx):
    ctx.new_path(); ctx.move_to(-128, -150); ctx.line_to(-105, -6); ctx.curve_to(-60, 6, 60, 6, 105, -6); ctx.line_to(128, -150)
    ctx.curve_to(80, -122, -80, -122, -128, -150); ctx.close_path(); fs(ctx, "#D9A566", "#7A5030", 5)
    ctx.save(); ctx.new_path(); ctx.move_to(-128, -150); ctx.line_to(-105, -6); ctx.curve_to(-60, 6, 60, 6, 105, -6); ctx.line_to(128, -150)
    ctx.curve_to(80, -122, -80, -122, -128, -150); ctx.close_path(); ctx.clip()
    ctx.set_source_rgba(*hexc("#B9844A", 0.75)); ctx.set_line_width(5)
    for y in (-105, -70, -35):
        ctx.new_path(); ctx.move_to(-130, y); ctx.curve_to(-60, y + 12, 60, y + 12, 130, y); ctx.stroke()
    for x in range(-110, 120, 36):
        ctx.new_path(); ctx.move_to(x, -140); ctx.line_to(x * 0.85, 0); ctx.stroke()
    ctx.restore()
    ctx.new_path(); ctx.save(); ctx.translate(0, -150); ctx.scale(128, 30); ctx.arc(0, 0, 1, 0, pi); ctx.restore()
    ctx.set_source_rgba(*hexc("#B9844A")); ctx.set_line_width(12); ctx.stroke()

def basket(ctx, balls=0):
    basket_back(ctx)
    for i in range(balls):
        ctx.save(); ctx.translate(*BASKET_IN[i]); cball(ctx, 36, BALL_COLS[i], 0.4 * i); ctx.restore()
    basket_front(ctx)

BALL_COLS = (RED, BLUE, YEL)
BASKET_IN = [(-55, -150), (0, -165), (55, -150)]

CRAY = (RED, BLUE, GREEN, YEL)
def crayon(ctx, col, L=120):
    """Crayon lying flat, centred at the origin, tip to the right."""
    rrect(ctx, -L / 2, -13, L * 0.78, 26, 7); fs(ctx, col, "#4A3B35", 3)
    ctx.new_path(); ctx.rectangle(-L / 2 + 16, -13, 20, 26); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.new_path(); ctx.move_to(L * 0.28, -12); ctx.line_to(L / 2, 0); ctx.line_to(L * 0.28, 12); ctx.close_path(); fs(ctx, col, "#4A3B35", 3)

def cup(ctx, inside=0, cols=CRAY):
    for i in range(inside):
        ctx.save(); ctx.translate(-30 + i * 20, -120 - (i % 2) * 14); ctx.rotate(-pi / 2 + (i - 1.5) * 0.12)
        crayon(ctx, cols[i], 110); ctx.restore()
    rrect(ctx, -55, -125, 110, 125, 20); fs(ctx, "#7EC8E3", "#3F7F9C", 5)
    for dx, dy in ((-25, -90), (15, -60), (-5, -30), (28, -100)):
        ctx.new_path(); ctx.arc(dx, dy, 7, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()

# ---------------- layout ----------------
MX, MS = 185, 0.7
BX, BS = 895, 0.52
CX = 560                      # centre prop x
MESS_BLOCKS = [(340, 1470, RED, -0.15), (420, 1548, BLUE, 0.2), (480, 1452, YEL, -0.05)]
MESS_BOOKS = [(600, 1560, GREEN, 0.12), (680, 1470, BLUE, -0.25), (745, 1555, RED, 0.3)]
MESS_BALLS = [(560, 1470, RED), (360, 1600, BLUE), (650, 1625, YEL)]
MESS_TEDDY = (780, 1500)
MESS_CRAY = [(470, 1620, RED, 0.3), (520, 1600, BLUE, -0.2), (560, 1632, GREEN, 0.1)]

def mess(ctx, T, skip=()):
    for x, y, col, r in MESS_BLOCKS:
        draw_at(ctx, x, y, lambda c, col=col: blockc(c, col), 0.9, rot=r)
    for x, y, col, r in MESS_BOOKS:
        draw_at(ctx, x, y, lambda c, col=col: book(c, col), 0.9, rot=pi / 2 + r)
    for x, y, col in MESS_BALLS:
        draw_at(ctx, x, y - 32, lambda c, col=col: cball(c, 32, col, 0.5), 1.0)
    for x, y, col, r in MESS_CRAY:
        draw_at(ctx, x, y, lambda c, col=col: crayon(c, col, 100), 1.0, rot=r)
    draw_at(ctx, MESS_TEDDY[0], MESS_TEDDY[1], lambda c: teddy(c, T), 0.5)

def verse_card(ctx, t, rows, times, y0=700, k_out=1.0, size=56, cols=None):
    """A white card with rhyme rows that appear one by one; the newest row bounces."""
    k = kfrom(t, times[0] - 0.4, 0.5) * k_out
    if k <= 0: return
    n = len(rows); rh = size * 1.45; h = n * rh + 50
    ctx.push_group()
    rrect(ctx, 100, y0, 880, h, 40); ctx.set_source_rgba(1, 1, 1, 0.93); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#F2B66D")); ctx.set_line_width(7); ctx.stroke()
    for i, (row, tm) in enumerate(zip(rows, times)):
        rk = kfrom(t, tm - 0.1, 0.4)
        if rk <= 0: continue
        nxt = times[i + 1] if i + 1 < n else tm + 2.0
        s = 1 + 0.06 * math.sin(min(1, (t - tm) / 0.5) * pi) if t < nxt else 1.0
        col = (cols or CHANT_COLS)[i % 4]
        ctx.save(); ctx.translate(540, y0 + 25 + rh * (i + 0.68)); ctx.scale(s, s)
        ctx.push_group(); fit_text(ctx, row, 0, 0, size, 820, col); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, rk * 1.5))
        ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k)

def chant_card(ctx, t, times, y0=690, k_out=1.0):
    verse_card(ctx, t, TXT["chant"], times, y0, k_out, size=72)

def clap_icon(ctx, k=0.0):
    gap = 26 * (1 - k)
    for side in (-1, 1):
        ctx.save(); ctx.translate(side * (34 + gap), 0); ctx.rotate(side * (0.25 + 0.15 * (1 - k)))
        rrect(ctx, -34, -70, 68, 130, 34); fs(ctx, SKIN)
        ellipse(ctx, -side * 34, 12, 14, 26, side * 0.5); fs(ctx, SKIN)
        ctx.restore()

def card(draw_item, label, col, w=280, h=260):
    def d(ctx):
        rrect(ctx, -w / 2, -h / 2, w, h, 36); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.stroke()
        ctx.save(); ctx.translate(0, 50); draw_item(ctx); ctx.restore()
        fit_text(ctx, label, 0, h / 2 - 24, 46, w - 30, col)
    return d

def tidy_room(ctx, T, cray_in=0, cray_t=None, t=0.0):
    """Overview of the tidy room (scenes 10, 11, 13)."""
    draw_at(ctx, 330, 1345, lambda c: shelf(c, 3), 0.62)
    draw_at(ctx, 560, 1345, bed, 0.6)
    draw_at(ctx, 560 - 82 * 0.6, 1345 - 150 * 0.6, lambda c: teddy(c, T), 0.42)
    draw_at(ctx, 790, 1345, lambda c: toy_box(c, 0.0), 0.62)
    draw_at(ctx, 420, 1505, lambda c: basket(c, 3), 0.7)
    draw_at(ctx, 700, 1505, lambda c: cup(c, cray_in), 0.9)

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    D = sc["dur"]
    mo = mouth_at(sc, t)
    if s == 1:
        room(ctx, T)
        # hook: the toy box pops open and colourful toys bounce out
        lid = kfrom(t, 0.0, 0.3)
        bxs = 1.0
        draw_at(ctx, CX, 1500, lambda c: box_back(c, lid), bxs)
        outs = [(0.02, (CX - 60, 1340), (395, 1460), "ball", RED), (0.12, (CX, 1330), (700, 1470), "block", YEL),
                (0.22, (CX + 50, 1340), (470, 1555), "book", BLUE), (0.32, (CX - 20, 1330), (660, 1580), "ball", GREEN)]
        for t0, a, b, kind, col in outs:
            if t < t0: continue
            x, y, p = fly(t, t0, 1.2, a, b, 520)
            rot = (1 - p) * 3.0
            if kind == "ball": draw_at(ctx, x, y - 34, lambda c, col=col: cball(c, 34, col, rot), 1.0)
            elif kind == "block": draw_at(ctx, x, y, lambda c, col=col: blockc(c, col), 0.95, rot=0.3 * (1 - p) - 0.1 * p)
            else: draw_at(ctx, x, y, lambda c, col=col: book(c, col), 0.9, rot=pi / 2 * p + 2 * (1 - p))
            if 0.98 < p:
                sparkles(ctx, T, sc["start"] + t0 + 1.2, b[0], b[1] - 40, 60, n=4, life=1.4)
        draw_at(ctx, CX, 1500, lambda c: box_front(c, lid), bxs)
        sparkles(ctx, T, sc["start"] + 0.1, CX, 1250, 170, n=8, life=2.2)
        title(ctx, TXT["title"], t, ORNG)
        on = ramp(t, 0.05, 0.35) * (1 - ramp(t, lend(sc, 1) - 0.2, lend(sc, 1) + 0.3))
        matt(ctx, MX, GROUND, 0.78, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo)
        k2 = kfrom(t, L[2]["start"] - 0.2, 0.7)
        fade_in(ctx, k2, lambda: bunny(ctx, BX, GROUND, BS, T, wave=wave_angle(T, 0.8), hop=hop_at(t, L[2]["start"], 16, 1.4)))
    elif s == 2:
        room(ctx, T)
        title(ctx, "¡Ay, Mira!", t, PURP)
        m0 = marks(sc, 0)
        mess(ctx, T)
        surprised = ramp(t, m0[1] - 0.2, m0[1] + 0.2) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        matt(ctx, MX, GROUND, MS, T, mouth=mo, left=0.25 + 2.0 * surprised, right=0.25 + 2.0 * surprised, look=0.6)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 10, 1.0))
        pill(ctx, 560, 1000, TXT["mess"], ORNG, kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"] - 0.3, L[1]["start"] + 0.1)), 64)
        hk = kfrom(t, L[1]["start"] + 0.3, 0.5)
        if hk > 0:
            def house(c):
                c.new_path(); c.move_to(-70, -10); c.line_to(0, -80); c.line_to(70, -10); c.close_path(); fs(c, RED)
                rrect(c, -52, -12, 104, 80, 10); fs(c, "#FFF3DE")
                rrect(c, -16, 20, 32, 48, 8); fs(c, BLUE)
                heart(c, 0, -40, 14); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
            pop(ctx, 540, 860, hk, 1.0 * pulse(t, L[1]["start"] + 0.3, D), house)
            pill(ctx, 540, 1040, TXT["home"], TEAL, hk, 56)
        matt_pt = 0.25 + 1.4 * ramp(t, L[1]["start"], L[1]["start"] + 0.4)
    elif s in (3, 4):
        room(ctx, T); mess(ctx, T); dim(ctx, 0.3)
        li = 1
        ms = marks(sc, li)
        if s == 3:
            title(ctx, TXT["chant_t"], t, TEAL)
            chant_card(ctx, t, ms)
            sway = beat(t, ms, 0.7)
            side = 0
            for i, m in enumerate(ms):
                if t >= m - 0.1: side = i % 2
            la = 0.25 + (1.7 * sway if side == 0 else 0.3 * sway)
            ra = 0.25 + (1.7 * sway if side == 1 else 0.3 * sway)
            matt(ctx, MX, GROUND, MS, T, mouth=mo, left=la, right=ra, hop=hop_at(t, ms[3], 12, 1.0))
            bunny(ctx, BX, GROUND, BS, T, hop=6 * beat(t, ms, 0.6))
            ear = kfrom(t, L[0]["start"] + 0.6, 0.4) * (1 - ramp(t, ms[0] - 0.4, ms[0]))
            if ear > 0:
                def earicon(c):
                    c.new_path(); c.arc(0, 0, 70, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
                    c.set_source_rgba(*hexc(TEAL)); c.set_line_width(8); c.stroke()
                    ellipse(c, 6, 0, 30, 42); fs(c, SKIN, SKIN_D, 5)
                    ellipse(c, 10, 0, 14, 22); c.set_source_rgba(*hexc(SKIN_D)); c.fill()
                pop(ctx, 540, 880, ear, 1 + 0.05 * math.sin(T * 5), earicon)
        else:
            title2(ctx, t, TXT["yourturn"], YT, TXT["great"], GREEN, L[2]["start"])
            chant_card(ctx, t, ms, k_out=1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"] + 0.3))
            clapk = beat(t, ms, 0.5)
            ra = 0.25 + 2.0 * max(clapk, ramp(t, L[2]["start"], L[2]["start"] + 0.4))
            matt(ctx, MX, GROUND, MS, T, mouth=mo, left=ra, right=ra, hop=hop_at(t, L[2]["start"], 16, 1.6))
            bunny(ctx, BX, GROUND, BS, T, wave=(0.4 + 1.8 * clapk) if clapk > 0.05 or t > L[2]["start"] else None, hop=hop_at(t, L[2]["start"] + 0.1, 14, 1.6))
            for m in ms:
                burst(ctx, MX, 1170, bk(t, m), GOLD, 70)
            ck = kfrom(t, L[0]["start"] + 0.2, 0.5) * (1 - ramp(t, ms[0] - 0.4, ms[0]))
            if ck > 0:
                tog = abs(math.sin(T * 2 * pi * 0.9))
                pop(ctx, 540, 900, ck, 1.1, lambda c: clap_icon(c, tog))
            if t > L[2]["start"]:
                sparkles(ctx, T, sc["start"] + L[2]["start"], 540, 900, 200)
                floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, 540, 1150, n=6)
    elif s == 5:
        room(ctx, T)
        title(ctx, TXT["blocks_t"], t, RED)
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        verse_card(ctx, t, TXT["blocks_v"], [m0[0], m0[2]], y0=680, size=54, cols=(RED, BLUE))
        lid = 1 - ramp(t, L[2]["start"] - 0.1, L[2]["start"] + 0.4)
        lid = min(lid, kfrom(t, m0[1] - 0.3, 0.4))
        draw_at(ctx, CX, 1500, lambda c: box_back(c, lid), 1.0)
        pts = []
        for i, (x, y, col, r) in enumerate(MESS_BLOCKS):
            t0 = m1[i + 1] - 0.75
            dst = (CX - 70 + i * 70, 1385)
            src = (x + 0, y) if i != 1 else (x, y)
            src = (src[0] - 0 if i else src[0], src[1])
            src = ((260, 1560), (300, 1450), (830, 1560))[i]
            xx, yy, p = fly(t, t0, 0.75, src, dst, 260)
            if p >= 1: yy = dst[1] + 60 * ramp(t, m1[i + 1], m1[i + 1] + 0.25)
            pts.append((xx, yy, col, r * (1 - p), p))
        for xx, yy, col, r, p in pts:
            draw_at(ctx, xx, yy, lambda c, col=col: blockc(c, col), 0.9, rot=r)
        draw_at(ctx, CX, 1500, lambda c: box_front(c, lid), 1.0)
        point = max(beat(t, [m - 0.5 for m in m1[1:]], 0.8), ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.2) * (1 - ramp(t, m1[1] - 0.6, m1[1] - 0.4)))
        hop = hop_at(t, L[2]["start"] + 0.2, 16, 1.6)
        ra = 0.25 + 1.3 * point + 2.0 * ramp(t, L[2]["start"], L[2]["start"] + 0.4)
        matt(ctx, MX, GROUND, MS, T, mouth=mo, right=min(ra, 2.3), left=0.25 + 2.0 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), hop=hop)
        bunny(ctx, BX, GROUND, BS, T, hop=hop * 0.9 + 6 * beat(t, m0, 0.5), wave=2.2 if t > L[2]["start"] else None)
        for i, m in enumerate(m1[1:]):
            burst(ctx, CX - 70 + i * 70, 1330, bk(t, m), GOLD, 50)
            pill(ctx, 370 + i * 210, 990, TXT["plop"], [RED, BLUE, YEL][i], kfrom(t, m, 0.3) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), 50)
        if t > L[2]["start"]:
            sparkles(ctx, T, sc["start"] + L[2]["start"], CX, 1280, 160, n=8)
            floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, CX, 1150, n=5)
    elif s == 6:
        room(ctx, T)
        title(ctx, TXT["books_t"], t, BLUE)
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        verse_card(ctx, t, TXT["books_v"], [m0[0], m0[2]], y0=680, size=54, cols=(BLUE, GREEN), k_out=1 - ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.2))
        SH = (CX, 1480); ss = 1.0
        on_shelf = 0
        flying = []
        for i, col in enumerate((RED, BLUE, GREEN)):
            src = ((420, 1560), (CX + 120, 1585), (720, 1560))[i]
            t0 = m2[i] - 0.15
            dst = (SH[0] + SHELF_SLOTS[i][0] * ss, SH[1] + SHELF_SLOTS[i][1] * ss)
            xx, yy, p = fly(t, t0, 0.7, src, dst, 120)
            if p >= 1: on_shelf += 1
            else: flying.append((xx, yy, col, pi / 2 * (1 - p) + 0.15 * (1 - p) * (i - 1)))
        draw_at(ctx, SH[0], SH[1], lambda c: shelf(c, on_shelf), ss)
        for xx, yy, col, r in flying:
            draw_at(ctx, xx, yy, lambda c, col=col: book(c, col), 1.0, rot=r)
        for i, m in enumerate(m2):
            pill(ctx, 400 + i * 160, 960, str(i + 1), [RED, BLUE, GREEN][i], kfrom(t, m, 0.3), 60)
            burst(ctx, SH[0] + SHELF_SLOTS[i][0], SH[1] + SHELF_SLOTS[i][1] - 70, bk(t, m + 0.55), GOLD, 45)
        stretch = ramp(t, L[1]["start"] - 0.1, L[1]["start"] + 0.4) * (1 - ramp(t, lend(sc, 1), lend(sc, 1) + 0.5))
        sb = beat(t, m1[1:], 0.8)
        up = 0.25 + (2.2 + 0.2 * sb) * stretch
        point = beat(t, [m - 0.2 for m in m2], 0.7)
        matt(ctx, MX, GROUND, MS, T, mouth=mo, left=up, right=max(up, 0.25 + 1.5 * point), hop=10 * sb * stretch)
        bunny(ctx, BX, GROUND, BS, T, wave=(2.6 + 0.2 * sb) if stretch > 0.3 else None, hop=8 * sb * stretch)
        for i, m in enumerate(m1[1:]):
            pill(ctx, 360 + i * 380 if i == 0 else 760, 1010, TXT["stretch"], PURP, kfrom(t, m, 0.3) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), 50)
        if t > lend(sc, 2):
            sparkles(ctx, T, sc["start"] + lend(sc, 2), CX - 45, 1240, 140)
    elif s in (7, 8):
        room(ctx, T)
        BOXP = (370, 1500); BEDP = (725, 1500); bs = 0.82
        pillow = (BEDP[0] - 82 * bs, BEDP[1] - 150 * bs)
        draw_at(ctx, BOXP[0], BOXP[1], lambda c: toy_box(c, 0.0), 0.78)
        if s == 7:
            title2(ctx, t, TXT["teddy_t"], PURP, TXT["yourturn"], YT, L[2]["start"])
            m2 = marks(sc, 2)
            glow(ctx, BOXP[0], BOXP[1] - 90, 170, ramp(t, m2[0], m2[0] + 0.3) * (1 - ramp(t, m2[1] - 0.2, m2[1] + 0.1)), T)
            glow(ctx, BEDP[0], BEDP[1] - 120, 190, ramp(t, m2[1], m2[1] + 0.3), T)
            draw_at(ctx, BEDP[0], BEDP[1], bed, bs)
            tk = kfrom(t, L[0]["start"], 0.5)
            draw_at(ctx, 560, 1610, lambda c: teddy(c, T, wave=0.5 + 0.4 * math.sin(T * 4) * ramp(t, L[0]["start"] + 0.3, L[0]["start"] + 0.6) * (1 - ramp(t, lend(sc, 0), lend(sc, 0) + 0.3))), 0.62 * (0.6 + 0.4 * tk), tk)
            pill(ctx, BOXP[0] + 40, 1215, TXT["boxq"], ORNG, kfrom(t, m2[0], 0.4), 54)
            pill(ctx, BEDP[0], 1170, TXT["bedq"], BLUE, kfrom(t, m2[1], 0.4), 54)
            ear_cue(ctx, 545, 930, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
            think = ramp(t, L[1]["start"], L[1]["start"] + 0.4) * (1 - ramp(t, lend(sc, 1), lend(sc, 1) + 0.4))
            matt(ctx, MX, GROUND, MS, T, mouth=mo, right=0.25 + 1.0 * think, look=0.5)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[0]["start"] + 0.3, 10, 1.0))
        else:
            title(ctx, TXT["bed_t"], t, BLUE)
            m0 = marks(sc, 0); m1 = marks(sc, 1)
            glow(ctx, BEDP[0], BEDP[1] - 120, 200, ramp(t, m0[1] - 0.1, m0[1] + 0.3) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), T)
            draw_at(ctx, BEDP[0], BEDP[1], bed, bs)
            x, y, p = fly(t, m0[1] - 0.1, 1.0, (560, 1610), pillow, 200)
            draw_at(ctx, x, y + (8 if p >= 1 else 0), lambda c: teddy(c, T), lerp(0.62, 0.5, p))
            if p >= 1:
                sparkles(ctx, T, sc["start"] + m0[1] + 0.9, pillow[0], pillow[1] - 70, 90, n=5, life=1.8)
            verse_card(ctx, t, TXT["teddy_v"], [m1[0], m1[2]], y0=680, size=52, cols=(PURP, BLUE))
            pill(ctx, BEDP[0], 1170, TXT["bed"], BLUE, kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)), 56)
            # soft z's after the rhyme
            if t > m1[2]:
                for i in range(3):
                    tt = t - m1[2] - i * 0.6
                    if tt < 0: continue
                    p2 = (tt % 2.4) / 2.4
                    fit_text(ctx, "z", pillow[0] + 40 + p2 * 50 + i * 10, pillow[1] - 110 - p2 * 120, 40 + i * 8, 80, "#8E6BD1")
            hop = hop_at(t, m0[1], 14, 1.4)
            matt(ctx, MX, GROUND, MS, T, mouth=mo, right=0.25 + 1.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), hop=hop)
            bunny(ctx, BX, GROUND, BS, T, hop=hop * 0.9, wave=1.4 if t > L[2]["start"] else None)
            if t > L[2]["start"]:
                floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, BEDP[0] - 40, 1180, n=4)
    elif s == 9:
        room(ctx, T)
        title(ctx, TXT["balls_t"], t, GOLD)
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        verse_card(ctx, t, TXT["balls_v"], [m0[0], m0[2]], y0=680, size=50, cols=(ORNG, TEAL), k_out=1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"] + 0.2))
        BK = (CX, 1500)
        draw_at(ctx, BK[0], BK[1], basket_back, 1.0)
        starts = [(330, 1560), (450, 1600), (780, 1580)]
        inside, flying = [], []
        for i, col in enumerate(BALL_COLS):
            t0 = m1[i] - 0.15
            dst = (BK[0] + BASKET_IN[i][0], BK[1] + BASKET_IN[i][1])
            bx0, by0 = starts[i]
            bounce = abs(math.sin(T * 3.2 + i * 1.3)) * 70 * ramp(t, m0[0], m0[0] + 0.3)
            src = (bx0, by0 - 36 - bounce)
            xx, yy, p = fly(t, t0, 0.7, src, dst, 220)
            (inside if p >= 1 else flying).append((xx, yy, col, i))
        for xx, yy, col, i in inside:
            draw_at(ctx, xx, yy, lambda c, col=col: cball(c, 36, col, 0.4 * i), 1.0)
        draw_at(ctx, BK[0], BK[1], basket_front, 1.0)
        for xx, yy, col, i in flying:
            draw_at(ctx, xx, yy, lambda c, col=col: cball(c, 36, col, T * 2 + i), 1.0)
        for i, m in enumerate(m1):
            pill(ctx, 380 + i * 160, 960, str(i + 1), BALL_COLS[i], kfrom(t, m, 0.3) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), 64)
            burst(ctx, BK[0] + BASKET_IN[i][0], BK[1] - 190, bk(t, m + 0.55), GOLD, 45)
        jumps = m2[1:]
        jh = 0.0
        for m in jumps:
            if m - 0.15 <= t <= m + 0.5:
                jh = max(jh, math.sin((t - (m - 0.15)) / 0.65 * pi) * 70)
        arms = 0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4)
        point = beat(t, [m - 0.2 for m in m1], 0.6)
        matt(ctx, MX, GROUND, MS, T, mouth=mo, left=arms, right=max(arms, 0.25 + 1.4 * point), hop=jh)
        bunny(ctx, BX, GROUND, BS, T, hop=jh * 0.9 + 5 * beat(t, m0, 0.5), wave=2.2 if t > L[2]["start"] else None)
        for i, m in enumerate(jumps):
            pill(ctx, 350 + i * 235, 990, TXT["jump"], [ORNG, TEAL, PURP][i], kfrom(t, m, 0.3), 52)
            burst(ctx, MX, GROUND + 10, bk(t, m + 0.3), GOLD, 60)
    elif s in (10, 11):
        room(ctx, T)
        cray_in = 0; crays = []
        if s == 10:
            title2(ctx, t, TXT["find_t"], TEAL, TXT["yourturn"], YT, L[1]["start"])
            for x, y, col, r in MESS_CRAY:
                crays.append((x, y, col, r, 1.0))
        else:
            m0 = marks(sc, 0)
            title2(ctx, t, TXT["found_t"], TEAL, TXT["tidy_t"], GREEN, L[2]["start"])
            for i, (x, y, col, r) in enumerate(MESS_CRAY):
                t0 = L[1]["start"] + 1.0 + i * 0.35
                xx, yy, p = fly(t, t0, 0.7, (x, y), (700 - 20 + i * 20, 1505 - 125), 160)
                if p >= 1: cray_in += 1
                else: crays.append((xx, yy, col, r * (1 - p) - pi / 2 * p, 0.9 + 0.1 * (1 - p)))
        tidy_room(ctx, T, cray_in)
        if s == 11:
            gk = ramp(t, m0[1] - 0.1, m0[1] + 0.3) * (1 - ramp(t, L[1]["start"] + 0.8, L[1]["start"] + 1.2))
            glow(ctx, 515, 1615, 130, gk, T)
            if t > m0[1]: sparkles(ctx, T, sc["start"] + m0[1], 515, 1600, 100, n=5, life=1.8)
        for xx, yy, col, r, sz in crays:
            draw_at(ctx, xx, yy, lambda c, col=col: crayon(c, col, 100), sz, rot=r)
        if s == 10:
            ear_cue(ctx, 540, 980, kfrom(t, lend(sc, 1) + 0.05, 0.5), T)
            look = 0.6 * math.sin(T * 1.2)
            matt(ctx, 150, GROUND + 40, 0.58, T, mouth=mo, right=0.25 + 0.9 * ramp(t, L[1]["start"], L[1]["start"] + 0.4), look=look)
            bunny(ctx, 930, GROUND + 40, 0.44, T, hop=hop_at(t, L[0]["start"] + 0.3, 8, 1.0))
        else:
            pill(ctx, 540, 1000, TXT["crayons"], RED, kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4)), 58)
            hop = hop_at(t, L[2]["start"] + 0.2, 16, 1.8)
            ra = 0.25 + 2.1 * ramp(t, L[2]["start"], L[2]["start"] + 0.4)
            matt(ctx, 150, GROUND + 40, 0.58, T, mouth=mo, left=ra, right=max(ra, 0.25 + 1.0 * ramp(t, L[1]["start"], L[1]["start"] + 0.4)), hop=hop)
            bunny(ctx, 930, GROUND + 40, 0.44, T, hop=hop * 0.9, wave=2.2 if t > L[2]["start"] else None)
            if t > L[2]["start"]:
                sparkles(ctx, T, sc["start"] + L[2]["start"], 540, 1150, 260, n=8)
                floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, 540, 1100, n=6)
                pill(ctx, 540, 980, TXT["hooray"], GREEN, kfrom(t, marks(sc, 2)[1], 0.4), 64)
    elif s == 12:
        room(ctx, T); dim(ctx, 0.4)
        title(ctx, TXT["rem_t"], t, GREEN)
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        pill(ctx, 540, 735, TXT["home"], TEAL, kfrom(t, m0[1], 0.4), 52)
        items = [(370, 940, lambda c: (draw_at(c, 0, 0, lambda c2: (box_back(c2, 1.0), [draw_at(c2, -60 + i * 60, -150, lambda c3, col=col: blockc(c3, col), 0.7) for i, col in enumerate((RED, BLUE, YEL))], box_front(c2, 1.0)), 0.5)), TXT["cards"][0], ORNG, m1[0]),
                 (710, 940, lambda c: draw_at(c, 0, 0, lambda c2: shelf(c2, 3), 0.36), TXT["cards"][1], BLUE, m1[1]),
                 (370, 1230, lambda c: (draw_at(c, 0, 0, bed, 0.42), draw_at(c, -82 * 0.42, -150 * 0.42, lambda c2: teddy(c2, T), 0.3)), TXT["cards"][2], PURP, m1[2]),
                 (710, 1230, lambda c: draw_at(c, 0, 0, lambda c2: basket(c2, 3), 0.55), TXT["cards"][3], GOLD, m1[3])]
        for i, (x, y, fn, lbl, col, m) in enumerate(items):
            k = kfrom(t, m - 0.1, 0.5)
            nxt = items[i + 1][5] - 0.1 if i + 1 < len(items) else lend(sc, 1) + 0.3
            pop(ctx, x, y + math.sin(T * 1.3 + i) * 5, k, 0.98 * pulse(t, m - 0.1, nxt), card(fn, lbl, col))
        hm = hop_at(t, L[2]["start"] + 0.1, 16, L[2]["dur"] + 0.4)
        matt(ctx, 125, GROUND + 40, 0.5, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mo, hop=hm)
        bunny(ctx, 940, GROUND + 40, 0.4, T, hop=hm * 0.9)
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, 540, 1450, n=5)
    elif s == 13:
        room(ctx, T, warm=True)
        tidy_room(ctx, T, 3)
        ms = marks(sc, 1)
        title2(ctx, t, TXT["chant_t"], TEAL, TXT["bye_t"], ORNG, L[2]["start"])
        chant_card(ctx, t, ms, y0=640, k_out=1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"] + 0.3))
        on = ramp(t, 0.2, 0.7)
        matt(ctx, 170, GROUND + 40, 0.75, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo)
        bunny(ctx, 890, GROUND + 40, 0.56, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        if t > L[2]["start"]:
            floating_hearts(ctx, T, sc["start"] + L[2]["start"], 560, 1150, n=5, life=3.5)
            for i in range(10):
                p = ((T * 0.12 + i / 10) % 1)
                x = 120 + (i * 97) % 820 + math.sin(T + i) * 20
                y = 700 + p * 500
                star(ctx, x, y, 14 + (i % 3) * 5, T * 0.5 + i)
                ctx.set_source_rgba(*hexc(("#FFD45A", "#FFB3C6", "#9FD8FF")[i % 3], 0.85 * math.sin(p * pi))); ctx.fill()
    caption(ctx, sc, t)
