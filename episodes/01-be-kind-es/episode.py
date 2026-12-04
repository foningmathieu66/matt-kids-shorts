"""Episodio 1 (español): Sé Amable con Matt (compartir, ayudar, palabras amables)."""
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

TITLE = 'Sé Amable con Matt'
LANG = "es"
N, M = "ef_dora", "em_alex"   # narrator, Matt (Spanish)
# (scene, voice, text). Last scene must be Matt's goodbye line.
LINES = [
    (1, N, '¡Hola, amigos! Este es Matt.'),
    (1, M, '¡Hola! Hoy vamos a aprender tres formas de ser amables.'),
    (2, N, 'Número uno: compartir. Matt tiene una pelota roja. Su amiga Bunny también quiere jugar.'),
    (2, N, 'Matt le pasa la pelota a Bunny. ¡Ahora los dos se divierten!'),
    (3, N, 'Número dos: ayudar. Bunny hace una torre alta de bloques.'),
    (3, N, 'Matt la ayuda. ¡Uno, dos, tres! ¡Qué buen equipo!'),
    (4, N, 'Número tres: palabras amables. Por favor. Gracias. ¡Lo hiciste muy bien!'),
    (4, N, 'Las palabras amables hacen felices a nuestros amigos.'),
    (5, N, 'Recordemos: compartir, ayudar y usar palabras amables. ¡La amabilidad nos hace sonreír!'),
    (6, M, '¡Sigue aprendiendo, y recuerda ser amable! ¡Hasta la próxima!'),
]

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    background(ctx, T)
    s = sc["scene"]; L = sc["lines"]
    if s == 1:
        title(ctx, "Sé Amable con Matt", t, "#2BA597")
        floating_hearts(ctx, T, sc["start"] + 0.8, 540, 900, n=6, life=3.4)
        floating_hearts(ctx, T, sc["start"] + 4.5, 540, 900, n=6, life=3.4)
        m = mouth_at(sc, t)
        wave_on = ramp(t, 1.0, 1.6) * (1 - ramp(t, 7.0, 7.6))
        r = 0.25 + (wave_angle(T) - 0.25) * wave_on
        matt(ctx, 540, GROUND, 1.08, T, right=r, mouth=m)
    elif s == 2:
        title(ctx, "1  Compartir", t, "#E8504A")
        l2 = L[1]["start"]
        roll = ease((t - (l2 + 0.9)) / 1.8)
        x0, x1 = 455, 680
        bx = x0 + (x1 - x0) * roll
        happy = ramp(t, l2 + 2.7, l2 + 3.0)
        hop = abs(math.sin((t - l2 - 2.7) * 3.2)) * 22 * happy
        matt(ctx, 300, GROUND, 1.02, T, right=0.55 * (1 - roll) + 0.25, hop=hop)
        bunny(ctx, 820, GROUND, 1.08, T, hop=hop * 0.9, wave=(0.6 + 0.6 * roll) if roll > 0 else None)
        ball(ctx, bx, GROUND - 60, 58, (bx - x0) / 58)
        floating_hearts(ctx, T, sc["start"] + l2 + 2.8, 560, 1000, n=5)
    elif s == 3:
        title(ctx, "2  Ayudar", t, "#3D8BD9")
        l2 = L[1]["start"]
        bx = 600
        block(ctx, bx, GROUND - 10, 120, "#F7B733", "A")
        drops = [(l2 + 1.55, "#3D8BD9", "B"), (l2 + 2.05, "#E86A92", "C"), (l2 + 2.55, "#5CBF6A", "D")]
        reach = 0
        for i, (td, col, let) in enumerate(drops):
            k = ease_out((t - td + 0.5) / 0.55)
            if k <= 0: continue
            yy = GROUND - 10 - 120 * (i + 1) - (1 - k) * 160
            block(ctx, bx, yy, 120, col, let, alpha=min(1, k * 1.6))
        reach = ramp(t, l2 + 0.6, l2 + 1.1) * (1 - ramp(t, l2 + 3.0, l2 + 3.5))
        happy = ramp(t, l2 + 3.0, l2 + 3.3)
        hop = abs(math.sin((t - l2 - 3.0) * 3.2)) * 20 * happy
        matt(ctx, 290, GROUND, 1.0, T, right=0.25 + reach * 1.75, hop=hop)
        bunny(ctx, 865, GROUND, 1.02, T, hop=hop * 0.9, wave=(1.3 if happy > 0 else None))
        floating_hearts(ctx, T, sc["start"] + l2 + 3.1, 600, 900, n=5)
    elif s == 4:
        title(ctx, "3  Palabras Amables", t, "#9A6AD6")
        l1 = L[0]["start"]
        matt(ctx, 320, GROUND, 0.95, T, right=0.3 + 0.2 * math.sin(T * 1.5))
        bunny(ctx, 800, GROUND, 1.0, T)
        bubble(ctx, 260, 805, "Por favor", (t - (l1 + 2.0)) / 0.5, tail=1, color="#FFF3B0")
        bubble(ctx, 800, 790, "¡Gracias!", (t - (l1 + 2.75)) / 0.5, tail=-1, color="#D6F0FF")
        bubble(ctx, 520, 690, "¡Muy bien!", (t - (l1 + 3.6)) / 0.5, tail=-1, color="#FFDCE6")
        floating_hearts(ctx, T, sc["start"] + L[1]["start"] + 0.8, 560, 950, n=6)
    elif s == 5:
        title(ctx, "¡Recordemos!", t, "#2BA597")
        l1 = L[0]["start"]
        cards = [(205, "Compartir", "#E8504A", l1 + 1.35), (540, "Ayudar", "#3D8BD9", l1 + 1.95), (875, "Amabilidad", "#9A6AD6", l1 + 2.6)]
        for cx, lab, col, tc in cards:
            k = ease_out((t - tc + 0.2) / 0.5)
            if k <= 0: continue
            ctx.save(); ctx.translate(cx, 830); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
            ctx.push_group()
            rrect(ctx, -150, -150, 300, 300, 40); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
            ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(8); ctx.stroke()
            if lab == "Compartir": ball(ctx, 0, -30, 62, 0.4)
            elif lab == "Ayudar":
                for j, c2 in enumerate(("#F7B733", "#3D8BD9", "#E86A92")):
                    rrect(ctx, -40, 20 - 62 * (j + 1), 80, 60, 12); fs(ctx, c2)
            else:
                heart(ctx, 0, -30, 60); ctx.set_source_rgba(*hexc("#FF7A9A")); ctx.fill()
            text(ctx, lab, 0, 110, 44 if len(lab) > 6 else 52, col)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.5)); ctx.restore()
        happy = ramp(t, l1 + 3.6, l1 + 3.9)
        hop = abs(math.sin((t - l1 - 3.6) * 3.2)) * 20 * happy
        matt(ctx, 380, GROUND, 0.8, T, right=0.25 + happy * 2.3, hop=hop)
        bunny(ctx, 720, GROUND, 0.85, T, hop=hop, wave=(1.4 if happy > 0 else None))
    elif s == 6:   # goodbye scene: Matt waves
        title(ctx, "¡Hasta la Próxima!", t, "#F08A3C")
        m = mouth_at(sc, t)
        wave_on = ramp(t, 0.2, 0.7)
        r = 0.25 + (wave_angle(T, 0.9) - 0.25) * wave_on
        matt(ctx, 430, GROUND, 1.0, T, right=r, mouth=m)
        bunny(ctx, 820, GROUND, 0.85, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
        for i in range(12):
            p = ((T * 0.12 + i / 12) % 1)
            x = 80 + (i * 83) % 920 + math.sin(T + i) * 20
            y = 560 + p * 700
            star(ctx, x, y, 16 + (i % 3) * 5, T * 0.5 + i)
            ctx.set_source_rgba(*hexc(("#FFD45A", "#FFB3C6", "#9FD8FF")[i % 3], 0.85 * math.sin(p * pi))); ctx.fill()
        # gentle fade to soft white at the very end
        ctx.set_source_rgba(1, 1, 1, 0.0)
    caption(ctx, sc, t)

