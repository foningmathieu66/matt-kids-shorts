"""Épisode 17 (français) : Les couleurs de l'arc-en-ciel avec Matt — une petite histoire de cerf-volant.

The drawing code is exactly the English episode 17 (loaded from
episodes/17-rainbow-colors/episode.py); the French lines, voices and on-screen
words below replace the English ones.
"""
import os as _os
from lib import *

def _english_source():
    roots = [_os.environ.get("MATT_REPO", ""), _os.environ.get("GITHUB_WORKSPACE", ""),
             _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..")]
    for r in roots:
        p = _os.path.join(r, "episodes", "17-rainbow-colors", "episode.py")
        if r and _os.path.exists(p):
            return open(p, encoding="utf-8").read()
    raise FileNotFoundError("episodes/17-rainbow-colors/episode.py not found (set MATT_REPO)")

exec(compile(_english_source(), "episode17_en.py", "exec"))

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

TITLE = "Les Couleurs de l'Arc-en-ciel avec Matt"
LANG = "fr-fr"
N, M = "ff_siwis", "IdwOyeIEgR9IecDSHBnH"   # narratrice (Kokoro), Matt (ElevenLabs: Valentin)
LINES = [
    (1, N, "Bonjour les amis ! Voici Matt."),
    (1, M, "Salut ! Aujourd'hui, on apprend les couleurs de l'arc-en-ciel !"),
    (1, N, "Et voici Bunny, avec un nouveau cerf-volant !"),
    (2, N, "Oh ! Le cerf-volant de Bunny est tout blanc."),
    (2, M, "Ne t'inquiète pas, Bunny.|On va en faire un cerf-volant arc-en-ciel !"),
    (2, N, "Un arc-en-ciel a six couleurs.|Cherchons-les dans le parc !"),
    (3, N, "La première couleur, c'est le rouge."),
    (3, M, "Regarde !|Une fraise rouge !"),
    (3, N, "Le rouge va sur le cerf-volant.|Rouge !"),
    (3, M, "Rouge, comme une fraise !"),
    (4, N, "La couleur suivante, c'est l'orange."),
    (4, M, "Regarde !|Une orange bien ronde !"),
    (4, N, "L'orange va sur le cerf-volant.|Orange !"),
    (4, M, "Orange, comme une orange !"),
    (5, N, "Bunny a trouvé une grande fleur."),
    (5, N, "Elle a la couleur du soleil."),
    (5, M, "À toi !|De quelle couleur est cette fleur ?"),
    (6, N, "Voyons.|Jaune !|Un tournesol jaune !|Bravo !"),
    (6, N, "Regarde, il y a une feuille dans l'herbe."),
    (6, M, "Une feuille verte !|Le vert, maintenant !"),
    (7, N, "Qui sautille dans l'herbe ?"),
    (7, M, "Un petit oiseau bleu !|Bonjour, l'oiseau !"),
    (7, N, "Le bleu va sur le cerf-volant.|Bleu !"),
    (7, M, "Bleu, comme un petit oiseau !"),
    (8, N, "Plus qu'une couleur !"),
    (8, N, "Bunny a un goûter.|Du bon raisin !"),
    (8, M, "À toi !|De quelle couleur est le raisin ?"),
    (9, N, "Voyons.|Violet !|Du raisin violet !|Bravo !"),
    (9, N, "Le cerf-volant de Bunny est un arc-en-ciel !"),
    (9, M, "Merci de nous avoir aidés, les amis !"),
    (10, N, "On fait voler le cerf-volant !|Haut,|plus haut,|tout là-haut !"),
    (10, M, "Dis les couleurs avec moi !|Rouge,|orange,|jaune,|vert,|bleu,|violet !"),
    (10, N, "Hourra !|Quel joli cerf-volant !"),
    (11, N, "On se rappelle !"),
    (11, N, "Rouge,|orange,|jaune,|vert,|bleu,|violet !"),
    (11, M, "La fraise,|l'orange,|le tournesol,|la feuille,|l'oiseau,|et le raisin !"),
    (12, N, "Bunny dit au revoir aussi."),
    (12, M, "Continue d'apprendre, et n'oublie pas d'être gentil ! À bientôt !"),
]

TXT = dict(
    title="L'Arc-en-ciel !", kite_t="Le Cerf-volant", white="Tout blanc !", rainbow_kite="Un arc-en-ciel !",
    six="6 couleurs", find="Cherchons-les !",
    colors=["rouge", "orange", "jaune", "vert", "bleu", "violet"],
    col_t=["Rouge", "Orange", "Jaune", "Vert", "Bleu", "Violet"],
    items=["fraise", "orange", "tournesol", "feuille", "oiseau", "raisin"],
    flower_t="Une Grande Fleur", yourturn="À Toi !", whatcolor="Quelle couleur ?", great="Bravo !", hello="Bonjour, l'oiseau !",
    one_more="Plus qu'une !", thanks="Merci !", fly_t="Vole, Cerf-volant !", up="Haut, tout là-haut !",
    say="Dis les couleurs !", hooray="Hourra !", rem_t="On se Rappelle !", bye_t="Au Revoir, les Amis !",
)
