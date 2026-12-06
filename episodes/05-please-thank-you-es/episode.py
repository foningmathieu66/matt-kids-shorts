"""Episodio 5 (español): Por Favor y Gracias con Matt.

The drawing code (layout, timing, draw_scene) is exactly the English episode 5:
it is loaded from episodes/05-please-thank-you/episode.py with its on-screen
words swapped for Spanish ones, then the Spanish lines and voices below
replace the English ones.
"""
import os as _os
from lib import *

def _english_source():
    roots = [_os.environ.get("MATT_REPO", ""), _os.environ.get("GITHUB_WORKSPACE", ""),
             _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..")]
    for r in roots:
        p = _os.path.join(r, "episodes", "05-please-thank-you", "episode.py")
        if r and _os.path.exists(p):
            return open(p, encoding="utf-8").read()
    raise FileNotFoundError("episodes/05-please-thank-you/episode.py not found (set MATT_REPO)")

# on-screen words: English -> Spanish (each must appear in the English drawing code)
SWAP = [
    ('(["please"], PL', '(["por favor"], PL'),
    ('(["thank you"], TY', '(["gracias"], TY'),
    ('(["you\'re", "welcome"], YW', '(["de", "nada"], YW'),
    ('"please?"', '"¿por favor?"'),
    ('"thank you!"', '"¡gracias!"'),
    ('"you\'re welcome!"', '"¡de nada!"'),
    ('"Please & Thank You"', '"Por Favor y Gracias"'),
    ('title(ctx, "Please", t, PL)', 'title(ctx, "Por Favor", t, PL)'),
    ('title(ctx, "Thank You", t, TY)', 'title(ctx, "Gracias", t, TY)'),
    ('"Drawing Time"', '"Hora de Dibujar"'),
    ('"Your Turn!"', '"¡Te Toca!"'),
    ('"Please!"', '"¡Por Favor!"'),
    ('"Thank You!"', '"¡Gracias!"'),
    ('"A Pretty Flower"', '"Una Flor Bonita"'),
    ('"Bunny\'s Ball"', '"La Pelota de Bunny"'),
    ('"You\'re Welcome"', '"De Nada"'),
    ('"Snack Time"', '"La Merienda"'),
    ('"Kind Word Game"', '"Juego de Palabras"'),
    ('"Let\'s Remember!"', '"¡Vamos a Recordar!"'),
    ('"See You Next Time!"', '"¡Hasta la Próxima!"'),
]
_src = _english_source()
for _a, _b in SWAP:
    if _a not in _src: raise ValueError("on-screen word not found: " + _a)
    _src = _src.replace(_a, _b)
exec(compile(_src, "episode05_en.py", "exec"))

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

TITLE = "Por Favor y Gracias con Matt"
LANG = "es-419"   # Latin-American Spanish
N, M = "ef_dora", "em_alex"   # narrator, Matt
# Same scenes, line indexes and "|" pieces as the English episode 5.
LINES = [
    (1, N, "¡Hola, amigos! Este es Matt."),
    (1, M, "¡Hola! Hoy vamos a aprender dos palabras amables:|por favor,|¡y gracias!"),
    (1, N, "Bunny también está aquí para aprender con nosotros."),
    (2, N, "Cuando pedimos algo, decimos por favor."),
    (2, M, "Bunny, ¿me das una manzana, por favor?"),
    (2, N, "Bunny le da a Matt una manzana roja y brillante."),
    (2, M, "¡Mmm, se ve muy rica!"),
    (3, N, "Cuando alguien nos da algo, decimos gracias."),
    (3, M, "¡Gracias, Bunny!"),
    (3, N, "Bunny sonríe. ¡Las palabras amables alegran a los amigos!"),
    (3, N, "Decir gracias es una forma de mostrar cariño."),
    (4, N, "Matt quiere hacer un dibujo. Bunny tiene los crayones."),
    (4, M, "¡Me encantaría dibujar un sol grande y amarillo!"),
    (4, N, "¿Qué puede decir Matt?|¿Puedes decir por favor?"),
    (5, M, "¿Me prestas los crayones, por favor?"),
    (5, N, "¡Sí! ¡Dijiste por favor! ¡Muy bien!"),
    (5, N, "Matt dibuja un sol amarillo y feliz."),
    (5, M, "¡Gracias, Bunny!"),
    (6, N, "¡Mira! Bunny recoge una flor bonita para Matt."),
    (6, M, "¡Oh, qué rico huele!"),
    (6, N, "¿Qué puede decir Matt ahora?|¿Puedes decir gracias?"),
    (7, M, "¡Gracias, Bunny! ¡Qué flor tan bonita!"),
    (7, N, "¡Excelente! ¡Dijiste gracias!"),
    (7, N, "¡Bunny está feliz, y Matt también!"),
    (8, N, "¡Oh! La pelota de Bunny se fue rodando. Matt se la trae."),
    (8, N, "Bunny dice,|¡gracias, Matt!"),
    (8, M, "¡De nada, Bunny!"),
    (8, N, "Cuando alguien nos dice gracias, podemos decir, ¡de nada!"),
    (9, N, "En la merienda, también usamos palabras amables."),
    (9, M, "¿Me das un poco de agua, por favor?"),
    (9, M, "¡Gracias, Bunny!"),
    (9, N, "¡Por favor y gracias, en la merienda y siempre!"),
    (10, N, "¡Juguemos un juego de palabras!"),
    (10, N, "Aquí hay dos tarjetas:|por favor,|y gracias."),
    (10, N, "Cuando pedimos algo,|¿qué palabra decimos?"),
    (11, N, "¡Por favor!|Decimos por favor cuando pedimos algo."),
    (11, N, "Y cuando alguien nos ayuda,|decimos,|¡gracias!"),
    (11, M, "¡Ya sé mis palabras amables!"),
    (12, N, "¡Vamos a recordar!|Por favor,|gracias,|¡y de nada!"),
    (12, N, "¿A quién le vas a decir gracias hoy?"),
    (12, M, "¡Las palabras amables hacen sonreír a todos!"),
    (13, N, "¡Gracias por aprender con Matt y Bunny!"),
    (13, M, "¡Sigue aprendiendo, y recuerda ser amable! ¡Hasta la próxima!"),
]
