"""Episodio 2 (español): Cuenta hasta 5 con Matt."""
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

TITLE = "Cuenta hasta 5 con Matt"
LANG = "es"
N, M = "ef_dora", "em_alex"   # narrator, Matt (Spanish)
LINES = [
    (1, N, "¡Hola, amigos! Este es Matt."),
    (1, M, "¡Hola! ¡Hoy vamos a contar juntos del uno al cinco!"),
    (2, N, "Bunny encuentra una manzana roja y brillante. ¡Esa es una!"),
    (2, N, "Matt encuentra una más. Vamos a contar:|Una,|¡dos!"),
    (3, N, "¡Miren arriba! Unos globos felices van volando."),
    (3, N, "Vamos a contarlos:|Uno,|dos,|¡tres!"),
    (4, N, "Matt y Bunny plantan flores bonitas."),
    (4, N, "Una,|dos,|tres,|cuatro,|¡cinco!"),
    (5, N, "¡Ahora, contemos juntos hasta cinco!"),
    (5, N, "Uno,|dos,|tres,|cuatro,|¡cinco!|¡Muy bien contado, amigos!"),
    (6, M, "¡Sigue aprendiendo, y recuerda ser amable! ¡Hasta la próxima!"),
]

def count_times(sc, li, first, n):
    """Start times (scene seconds) of the counted pieces first..first+n-1 of line li."""
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"][first:first + n]]

NUMCOL = ["#E8504A", "#F7A033", "#3D8BD9", "#5CBF6A", "#9A6AD6"]

def badge(ctx, x, y, num, k, col):
    if k <= 0: return
    s = 0.6 + 0.4 * ease_out(k)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    ctx.new_path(); ctx.arc(0, 0, 46, 0, 2 * pi); fs(ctx, "#FFFFFF", col, 7)
    text(ctx, str(num), 0, 22, 62, col)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def apple(ctx, x, y, r, k):
    if k <= 0: return
    s = 0.5 + 0.5 * ease_out(k)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -r * 0.8); ctx.line_to(4, -r * 1.25); ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.set_line_width(8); ctx.stroke()
    ellipse(ctx, r * 0.35, -r * 1.1, r * 0.32, r * 0.16, -0.5); fs(ctx, "#6CC36A")
    ctx.new_path(); ctx.arc(-r * 0.38, 0, r * 0.72, 0, 2 * pi); ctx.arc(r * 0.38, 0, r * 0.72, 0, 2 * pi)
    ctx.set_source_rgba(*hexc("#E8504A")); ctx.fill()
    ellipse(ctx, 0, r * 0.05, r * 1.05, r * 0.85); fs(ctx, "#E8504A")
    ellipse(ctx, -r * 0.4, -r * 0.3, r * 0.18, r * 0.28, 0.4); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def balloon(ctx, x, y, col, k, T, i):
    if k <= 0: return
    yy = y + (1 - ease_out(k)) * 500 + math.sin(T * 1.4 + i) * 10
    xx = x + math.sin(T * 0.9 + i * 2) * 8
    ctx.push_group()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(xx, yy + 95)
    ctx.curve_to(xx - 20, yy + 170, xx + 20, yy + 240, xx, yy + 320)
    ctx.set_source_rgba(*hexc("#8A7F78")); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, xx, yy, 72, 90); fs(ctx, col)
    ctx.move_to(xx - 12, yy + 98); ctx.line_to(xx + 12, yy + 98); ctx.line_to(xx, yy + 84); ctx.close_path(); fs(ctx, col)
    ellipse(ctx, xx - 26, yy - 34, 14, 26, 0.4); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.8))
    return xx, yy

def flower(ctx, x, ground, col, k, T, i):
    if k <= 0: return
    g = ease_out(k)
    h = 150 * g
    sway = math.sin(T * 1.5 + i) * 4 * g
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, ground); ctx.curve_to(x, ground - h * 0.5, x + sway, ground - h * 0.7, x + sway, ground - h)
    ctx.set_source_rgba(*hexc("#4FA65A")); ctx.set_line_width(10); ctx.stroke()
    ellipse(ctx, x + 18 * g, ground - h * 0.45, 22 * g, 10 * g, -0.5); ctx.set_source_rgba(*hexc("#6CC36A")); ctx.fill()
    cx, cy = x + sway, ground - h
    pr = 22 * g
    for j in range(6):
        a = j * pi / 3 + T * 0.2
        ctx.new_path(); ctx.arc(cx + pr * 1.1 * math.cos(a), cy + pr * 1.1 * math.sin(a), pr * 0.85, 0, 2 * pi); fs(ctx, col, lw=3)
    ctx.new_path(); ctx.arc(cx, cy, pr * 0.8, 0, 2 * pi); fs(ctx, "#FFD45A", lw=3)

def kfrom(t, t0, d=0.45):
    return ease_out((t - t0) / d) if t >= t0 else 0.0

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    background(ctx, T)
    s = sc["scene"]; L = sc["lines"]
    if s == 1:
        title(ctx, "¡Cuenta hasta 5!", t, "#2BA597")
        for i in range(5):
            badge(ctx, 160 + i * 190, 760 + math.sin(T * 1.5 + i) * 8, i + 1, kfrom(t, L[1]["start"] + 1.2 + i * 0.25), NUMCOL[i])
        m = mouth_at(sc, t)
        wave_on = ramp(t, 1.0, 1.6) * (1 - ramp(t, 7.0, 7.6))
        matt(ctx, 540, GROUND, 1.08, T, right=0.25 + (wave_angle(T) - 0.25) * wave_on, mouth=m)
    elif s == 2:
        title(ctx, "1  2", t, NUMCOL[0])
        c = count_times(sc, 1, 1, 2)
        t1 = L[0]["start"] + L[0]["dur"] * 0.35
        # picnic blanket
        rrect(ctx, 380, GROUND - 40, 330, 80, 20); fs(ctx, "#FFFFFF")
        ctx.save(); rrect(ctx, 380, GROUND - 40, 330, 80, 20); ctx.clip()
        for j in range(0, 12, 2):
            ctx.rectangle(380 + j * 30, GROUND - 40, 30, 80); ctx.set_source_rgba(*hexc("#F6A5A5", 0.8)); ctx.fill()
        ctx.restore()
        apple(ctx, 480, GROUND - 95, 48, kfrom(t, t1))
        apple(ctx, 610, GROUND - 95, 48, kfrom(t, c[1] - 0.6))
        badge(ctx, 480, 1230, 1, max(kfrom(t, t1 + 0.4), kfrom(t, c[0])), NUMCOL[0])
        badge(ctx, 610, 1230, 2, kfrom(t, c[1]), NUMCOL[1])
        happy = ramp(t, c[1] + 0.6, c[1] + 0.9)
        hop = abs(math.sin((t - c[1] - 0.6) * 3.2)) * 18 * happy
        matt(ctx, 230, GROUND, 0.95, T, right=0.25 + ramp(t, c[1] - 1.0, c[1] - 0.6) * 0.9 * (1 - happy), hop=hop)
        bunny(ctx, 880, GROUND, 1.0, T, hop=hop * 0.9, wave=(1.3 if happy > 0 else None))
    elif s == 3:
        title(ctx, "3", t, NUMCOL[2])
        c = count_times(sc, 1, 1, 3)
        cols = ["#FF8FA8", "#9FD8FF", "#FFD45A"]
        xs = [380, 540, 700]
        for i in range(3):
            appear = L[0]["start"] + 0.6 + i * 0.6
            pos = balloon(ctx, xs[i], 780 - (i % 2) * 50, cols[i], kfrom(t, appear, 1.6), T, i)
            if pos:
                badge(ctx, pos[0], pos[1] + 5, i + 1, kfrom(t, c[i]), NUMCOL[i])
        happy = ramp(t, c[2] + 0.5, c[2] + 0.8)
        matt(ctx, 220, GROUND, 0.92, T, right=0.25 + happy * 2.2)
        bunny(ctx, 880, GROUND, 0.95, T, wave=(1.3 if happy > 0 else None))
    elif s == 4:
        title(ctx, "4  5", t, NUMCOL[3])
        c = count_times(sc, 1, 0, 5)
        cols = ["#FF8FA8", "#FFFFFF", "#C9A7F0", "#FFB067", "#9FD8FF"]
        for i in range(5):
            fx = 345 + i * 100
            flower(ctx, fx, GROUND + 10, cols[i], kfrom(t, c[i] - 0.15, 0.6), T, i)
            badge(ctx, fx, 1180 - (i % 2) * 70, i + 1, kfrom(t, c[i]), NUMCOL[i])
        happy = ramp(t, c[4] + 0.6, c[4] + 0.9)
        hop = abs(math.sin((t - c[4] - 0.6) * 3.2)) * 18 * happy
        matt(ctx, 165, GROUND, 0.85, T, right=0.3 + 0.15 * math.sin(T * 1.5), hop=hop)
        bunny(ctx, 930, GROUND, 0.85, T, hop=hop * 0.9, wave=(1.3 if happy > 0 else None))
        floating_hearts(ctx, T, sc["start"] + c[4] + 0.7, 545, 1100, n=5)
    elif s == 5:
        title(ctx, "¡A Contar!", t, "#2BA597")
        c = count_times(sc, 1, 0, 5)
        for i in range(5):
            k = kfrom(t, c[i] - 0.1, 0.5)
            if k <= 0: continue
            cx = 160 + i * 190
            ctx.save(); ctx.translate(cx, 800); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
            ctx.push_group()
            rrect(ctx, -80, -100, 160, 200, 30); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
            ctx.set_source_rgba(*hexc(NUMCOL[i])); ctx.set_line_width(8); ctx.stroke()
            text(ctx, str(i + 1), 0, 10, 110, NUMCOL[i])
            for d in range(i + 1):
                ctx.new_path(); ctx.arc(-(i * 14) + d * 28, 68, 9, 0, 2 * pi); ctx.set_source_rgba(*hexc(NUMCOL[i])); ctx.fill()
            ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.5)); ctx.restore()
        happy = ramp(t, c[4] + 0.7, c[4] + 1.0)
        hop = abs(math.sin((t - c[4] - 0.7) * 3.2)) * 20 * happy
        matt(ctx, 380, GROUND, 0.8, T, right=0.25 + happy * 2.3, hop=hop)
        bunny(ctx, 720, GROUND, 0.85, T, hop=hop, wave=(1.4 if happy > 0 else None))
    elif s == 6:
        title(ctx, "¡Hasta la Próxima!", t, "#F08A3C")
        m = mouth_at(sc, t)
        wave_on = ramp(t, 0.2, 0.7)
        matt(ctx, 430, GROUND, 1.0, T, right=0.25 + (wave_angle(T, 0.9) - 0.25) * wave_on, mouth=m)
        bunny(ctx, 820, GROUND, 0.85, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        for i in range(12):
            p = ((T * 0.12 + i / 12) % 1)
            x = 80 + (i * 83) % 920 + math.sin(T + i) * 20
            y = 560 + p * 700
            star(ctx, x, y, 16 + (i % 3) * 5, T * 0.5 + i)
            ctx.set_source_rgba(*hexc(("#FFD45A", "#FFB3C6", "#9FD8FF")[i % 3], 0.85 * math.sin(p * pi))); ctx.fill()
    caption(ctx, sc, t)
