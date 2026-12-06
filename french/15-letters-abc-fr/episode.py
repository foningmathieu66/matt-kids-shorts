"""Épisode 15 (français) : Le A, le B et le C avec Matt — une comptine de plage avec des gestes.

The drawing code is exactly the English episode 15 (loaded from
episodes/15-letters-abc/episode.py); the French lines, voices and on-screen
words below replace the English ones.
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

TITLE = "Le A, le B et le C avec Matt"
LANG = "fr-fr"
N, M = "ff_siwis", "IdwOyeIEgR9IecDSHBnH"   # narratrice (Kokoro), Matt (ElevenLabs: Valentin)
LINES = [
    (1, N, "Bonjour les amis ! Voici Matt."),
    (1, M, "Salut ! Aujourd'hui, on apprend les lettres A,|B,|et C !"),
    (1, N, "Et voici Bunny !"),
    (2, N, "Les lettres nous aident à lire et à écrire des mots."),
    (2, M, "On va les apprendre avec une comptine de plage,|et on va bouger !"),
    (3, N, "Regarde !|Voici la lettre A."),
    (3, N, "Le A a deux grands traits,|et un petit trait au milieu."),
    (3, M, "À toi !|Dessine un A dans l'air !"),
    (4, N, "On monte,|on descend,|on traverse !|Bravo !"),
    (4, N, "Maintenant, la comptine du A !|Tape des mains avec moi !"),
    (4, M, "A, A, l'avion,|vole tout là-haut !|Tape, tape des mains,|c'est rigolo !"),
    (5, N, "Voici une nouvelle lettre.|C'est le B !"),
    (5, N, "Le B a un grand trait,|et deux petits ventres ronds."),
    (5, M, "Tu trouves les deux ventres ?|Montre-les du doigt !"),
    (6, N, "Un ventre,|deux ventres !|Tu les as trouvés !"),
    (6, N, "Maintenant, la comptine du B !|Prêt à sauter ?"),
    (6, M, "B, B, le ballon,|rebondit tout rond !|Saute très haut,|et touche le sol, c'est bon !"),
    (7, N, "Et voici la lettre C."),
    (7, N, "Le C est une grande courbe ronde,|comme un sourire couché."),
    (7, M, "À toi !|Fais un C avec ta main !"),
    (8, N, "Plie tes doigts,|comme ça, regarde.|Super !"),
    (8, N, "Maintenant, la comptine du C !|On fait coucou !"),
    (8, M, "C, C, le château,|de sable tout beau !|Fais coucou de la main,|bravo, bravo !"),
    (9, N, "Maintenant, on joue !|Une lettre se cache."),
    (9, N, "Regarde.|A,|puis C."),
    (9, M, "Quelle lettre manque ?|Tu peux la dire ?"),
    (10, N, "Voyons.|B !|Bravo !"),
    (10, M, "On les dit toutes ensemble !|A !|B !|C !"),
    (10, N, "Hourra !"),
    (11, N, "On se rappelle !"),
    (11, N, "A,|avion.|B,|ballon.|C,|château."),
    (11, M, "Et on peut taper des mains,|sauter,|et faire coucou !"),
    (12, N, "Les vagues disent au revoir aussi.|Ça va,|ça vient !"),
    (12, M, "Continue d'apprendre, et n'oublie pas d'être gentil ! À bientôt !"),
]

TXT = dict(
    title="A, B, C !", words_t="Les Lettres et les Mots", read="lire et écrire", moves=["clap !", "saute !", "coucou !"],
    letA="La Lettre A", letB="La Lettre B", letC="La Lettre C", yourturn="À Toi !",
    two_lines="deux grands traits", across="un trait au milieu", air="Dessine-le dans l'air !",
    up="monte", down="descends", across_w="traverse", great="Bravo !",
    chantA="La Comptine du A", chantB="La Comptine du B", chantC="La Comptine du C",
    airplane="avion", ball="ballon", castle="château",
    clap="clap, clap !", jump="saute !", wave="fais coucou !",
    tall_line="un grand trait", bumps="deux ventres ronds", find="Trouve les ventres !",
    bump1="un ventre", bump2="deux ventres !", found="Tu les as trouvés !",
    curve="une grande courbe", smile="un sourire !", hand="Fais un C !", wonderful="Super !",
    game_t="Quelle Lettre Manque ?", hiding="Une lettre se cache !", gotit="Bravo !", together="A, B, C !",
    hooray="Hourra !", rem_t="On se Rappelle !", acts=["tape", "saute", "coucou"],
    swish="ça va, ça vient !", bye_t="Au Revoir, les Amis !",
)
