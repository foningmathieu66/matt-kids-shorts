"""Episodio 15 (español): La A, la B y la C con Matt — un canto de playa con acciones (aplaudir, saltar, saludar).

The drawing code (layout, timing, draw_scene) is exactly the English episode 15:
it is loaded from episodes/15-letters-abc/episode.py, then the Spanish lines,
voices and on-screen words below replace the English ones.
"""
import os as _os
from lib import *

def _english_source():
    roots = [_os.environ.get("MATT_REPO", ""), _os.environ.get("GITHUB_WORKSPACE", ""),
             _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..")]
    for r in roots:
        p = _os.path.join(r, "episodes", "15-letters-abc", "episode.py")
        if r and _os.path.exists(p):
            return open(p, encoding="utf-8").read()
    raise FileNotFoundError("episodes/15-letters-abc/episode.py not found (set MATT_REPO)")

exec(compile(_english_source(), "episode15_en.py", "exec"))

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

TITLE = "La A, la B y la C con Matt"
LANG = "es-419"   # Latin-American Spanish (so the letter C is said "se")
N, M = "ef_dora", "em_alex"   # narrator, Matt
# Same scenes, line indexes and "|" pieces as the English episode 15.
LINES = [
    (1, N, "¡Hola, amigos! Este es Matt."),
    (1, M, "¡Hola! ¡Hoy vamos a aprender las letras A,|B,|y C!"),
    (1, N, "¡Y aquí viene Bunny!"),
    (2, N, "Las letras nos ayudan a leer y escribir palabras."),
    (2, M, "¡Vamos a aprenderlas con un canto de playa,|y a mover el cuerpo!"),
    (3, N, "¡Mira!|Esta es la letra A."),
    (3, N, "La A tiene dos líneas altas,|y una línea en el medio."),
    (3, M, "¡Te toca!|¡Dibuja una A en el aire!"),
    (4, N, "Arriba,|abajo,|¡y cruzamos!|¡Muy bien!"),
    (4, N, "¡Ahora, el canto de la A!|¡Aplaude conmigo!"),
    (4, M, "¡A, a, avión,|vuela sin parar!|¡Aplaude, aplaude,|vamos a jugar!"),
    (5, N, "Aquí viene otra letra.|¡Es la B!"),
    (5, N, "La B tiene una línea alta,|y dos pancitas redondas."),
    (5, M, "¿Puedes encontrar las pancitas?|¡Señálalas!"),
    (6, N, "Una pancita,|¡dos pancitas!|¡Las encontraste!"),
    (6, N, "¡Ahora, el canto de la B!|¡Prepárate para saltar!"),
    (6, M, "¡B, b, balón,|sube hasta el cielo!|¡Salta muy alto,|y toca el suelo!"),
    (7, N, "Y aquí está la letra C."),
    (7, N, "La C es una curva grande y redonda,|como una sonrisa de lado."),
    (7, M, "¡Te toca!|¡Haz una C con tu mano!"),
    (8, N, "Dobla tus dedos,|así, mira.|¡Excelente!"),
    (8, N, "¡Ahora, el canto de la C!|¡A saludar!"),
    (8, M, "¡C, c, castillo,|de arena y mar!|¡Di hola con la mano,|vamos a saludar!"),
    (9, N, "¡Ahora, vamos a jugar!|Una letra se escondió."),
    (9, N, "Mira.|A,|luego C."),
    (9, M, "¿Qué letra falta?|¿Puedes decirla?"),
    (10, N, "A ver.|¡B!|¡Muy bien!"),
    (10, M, "¡Vamos a decirlas todas juntas!|¡A!|¡B!|¡C!"),
    (10, N, "¡Hurra!"),
    (11, N, "¡Vamos a recordar!"),
    (11, N, "A,|avión.|B,|balón.|C,|castillo."),
    (11, M, "¡Y podemos aplaudir,|saltar,|y saludar!"),
    (12, N, "Las olas también dicen adiós.|¡Va,|y viene!"),
    (12, M, "¡Sigue aprendiendo, y recuerda ser amable! ¡Hasta la próxima!"),
]

# palabras en pantalla
TXT = dict(
    title="¡A, B, C!", words_t="Letras y Palabras", read="leer y escribir", moves=["¡plas!", "¡salta!", "¡hola!"],
    letA="La Letra A", letB="La Letra B", letC="La Letra C", yourturn="¡Te Toca!",
    two_lines="dos líneas altas", across="una línea en medio", air="¡Dibújala en el aire!",
    up="arriba", down="abajo", across_w="cruza", great="¡Muy bien!",
    chantA="El Canto de la A", chantB="El Canto de la B", chantC="El Canto de la C",
    airplane="avión", ball="balón", castle="castillo",
    clap="¡plas, plas!", jump="¡salta!", wave="¡di hola!",
    tall_line="una línea alta", bumps="dos pancitas", find="¡Busca las pancitas!",
    bump1="una pancita", bump2="¡dos pancitas!", found="¡Las encontraste!",
    curve="una curva grande", smile="¡una sonrisa!", hand="¡Haz una C!", wonderful="¡Excelente!",
    game_t="¿Qué Letra Falta?", hiding="¡Una letra se escondió!", gotit="¡Muy bien!", together="¡A, B, C!",
    hooray="¡Hurra!", rem_t="¡Vamos a Recordar!", acts=["aplaude", "salta", "saluda"],
    swish="¡va y viene!", bye_t="¡Adiós, Amigos!",
)
