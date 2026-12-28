"""Episode 39: The Big and Small Chant — an original chant with actions in a cozy kitchen.
Second pass through lesson 9 (big and small). Episode 9 was a tiny story at the beach;
this one is a rhythmic chant episode in Matt's kitchen on baking day. A big bowl and a
small bowl, a big pot and a small cup sit on the counter. Chant 1 (big: stretch up tall,
with a mountain), your turn to stretch; Chant 2 (small: curl up tight, with a little mouse),
your turn to curl up small; Chant 3 (big hands wide, small hands near, cheer!).
Then a game: which strawberry is big? which spoon is small? All the chants together,
a recap with two big cards (big pot, small cup), and big and small cupcakes to say goodbye.
The hook: a big pink cake and a tiny cupcake pop in under the title with "Which one is big?"."""
from lib import *

TITLE = "The Big and Small Chant"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Your-turn questions in the game end a scene and the answer opens the next
# one ("Let's see..."), so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we chant about|big,|and small!"),
    (1, N, "Let's chant and move together!"),
    (2, M, "Welcome to my kitchen!|Today, we are baking cupcakes."),
    (2, N, "Look!|A big bowl,|and a small bowl."),
    (2, N, "Here comes Bunny.|Hop, hop, hop!"),
    (3, N, "Matt is big.|Bunny is small."),
    (3, N, "Chant number one!|Big, big, big,|stretch up tall,|big like a mountain,|biggest of all!"),
    (4, N, "Your turn!|Stretch your arms up high...|so big!|Great job!"),
    (4, M, "The big pot holds lots of soup!"),
    (5, N, "Chant number two!|Small, small, small,|curl up tight,|small like a mouse,|tiny and light!"),
    (5, M, "A tiny mouse! Hello, little friend!"),
    (6, N, "Your turn!|Curl up small...|tiny, tiny!|Wonderful!"),
    (6, M, "The small cup is just right for Bunny!"),
    (7, N, "Chant number three!|Big hands wide,|small hands near,|big and small,|let's give a cheer!"),
    (7, N, "Your turn!|Hands wide for big...|hands close for small...|and cheer! Hooray!"),
    (8, N, "Let's play a game!|Here are two strawberries."),
    (8, M, "Mmm, they look yummy!"),
    (8, N, "Which one is big?|Your turn!"),
    (9, N, "Let's see...|This one is big!"),
    (9, M, "A big strawberry for our cupcakes!"),
    (9, N, "Now, here are two spoons.|Which spoon is small?|Your turn!"),
    (10, N, "Let's see...|This spoon is small!"),
    (10, M, "A small spoon for Bunny!"),
    (10, N, "All together now!|Big, big, big,|small, small, small,|we love them both,|big and small!"),
    (11, N, "Let's remember!|Big,|like the big pot.|Small,|like the small cup."),
    (11, M, "I am big, and Bunny is small!"),
    (12, N, "Look! Big and small cupcakes for everyone!|Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Big and Small!", hook="Which one is big?", big="Big", small="Small", bigx="Big!", smallx="Small!",
    chant="Chant and move!",
    kitchen_t="Matt's Kitchen", welcome="Welcome!", baking="Baking cupcakes!", look="Look!",
    bigbowl="A big bowl", smallbowl="A small bowl", comes="Here comes Bunny!", hop="Hop, hop, hop!",
    mattbig="Matt is big", bunnysmall="Bunny is small",
    c1_t="Chant 1: Big", c2_t="Chant 2: Small", c3_t="Chant 3: Big & Small", c4_t="All Together!",
    c1=["Big, big, big,", "stretch up tall,", "big like a mountain,", "biggest of all!"],
    c2=["Small, small, small,", "curl up tight,", "small like a mouse,", "tiny and light!"],
    c3=["Big hands wide,", "small hands near,", "big and small,", "let's give a cheer!"],
    c4=["Big, big, big,", "small, small, small,", "we love them both,", "big and small!"],
    yourturn="Your Turn!", stretch="Stretch up high...", sobig="So big!", great="Great job!",
    bigpot="A big pot of soup!",
    hellomouse="Hello, little mouse!", yummy="Yummy!", curl="Curl up small...", tiny="Tiny, tiny!", wonderful="Wonderful!", smallcup="A small cup for Bunny!",
    wide="Hands wide for big...", near="Hands close for small...", cheer="Hooray!",
    game_t="Let's Play!", berries="Two strawberries", whichbig="Which one is big?", letssee="Let's see...",
    thisbig="This one is big!", forcakes="For our cupcakes!", spoons="Two spoons", whichsmall="Which spoon is small?",
    thissmall="This spoon is small!", spoonbunny="A small spoon for Bunny!",
    rem_t="Let's Remember!", rem_sub=["like the big pot", "like the small cup"], iam="Matt is big, Bunny is small!",
    bye_t="Bye-Bye, Friends!", cupcakes="Cupcakes for everyone!", bye="Bye-bye, friends!",
)

# ---------------- small helpers ----------------
def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

def lend(sc, li):
    l = sc["lines"][li]; return l["start"] + l["dur"]

def kfrom(t, t0, d=0.45):
    return ease_out((t - t0) / d) if t >= t0 else 0.0

def seq(t, t0, d):
    return max(0.0, min(1.0, (t - t0) / d)) if t >= t0 else 0.0

def lerp(a, b, p):
    return a + (b - a) * p

def pop(ctx, x, y, k, s, draw, alpha=1.0):
    if k <= 0 or alpha <= 0: return
    sc = s * (0.55 + 0.45 * ease_out(k))
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group(); draw(ctx); ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(1, k * 1.6) * alpha); ctx.restore()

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

def fit_text(ctx, s, x, y, size, maxw, col):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    if w > maxw: size = size * maxw / w
    text(ctx, s, x, y, size, col)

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
    tw = min(ctx.text_extents(w).x_advance, 760)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 760, col)

def pill(ctx, x, y, w, col, k, size=58):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def pills(ctx, t, items, y=660, size=62, x=540):
    """items: (label, color, t_in, t_out) shown one after another in the same spot."""
    for lab, col, a, b in items:
        pill(ctx, x, y, lab, col, kfrom(t, a, 0.4) * (1 - ramp(t, b - 0.25, b)), size)

def glow(ctx, x, y, r, k, T, col="#FFE066"):
    if k <= 0: return
    for rr, al in ((1.0, 0.22), (0.72, 0.32)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(T * 5)), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col, al * k)); ctx.fill()

def titles(ctx, t, items):
    """items: (label, color, t_on); each title replaces the one before it."""
    for i, (lab, col, a) in enumerate(items):
        b = items[i + 1][2] if i + 1 < len(items) else 1e9
        if not (a <= t < b): continue
        ctx.push_group(); title(ctx, lab, (t - a + 0.1) if a > 0 else 5.0, col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, b - 0.4, b))

def beat_hop(t, ms, amp=12):
    return amp * beat(t, ms, 0.45)

def q_cue(ctx, x, y, k, T):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 78, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(9); c.stroke()
        text(c, "?", 0, 38, 112, YT)
    glow(ctx, x, y, 130, 0.6 * k, T, "#FFE3EC")
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

def burst(ctx, x, y, k, col="#FFD45A", r=70):
    if k <= 0 or k >= 1: return
    for i in range(8):
        a = i * pi / 4 + 0.2
        r0 = r * (0.4 + 0.9 * ease_out(k)); r1 = r0 + 34 * (1 - k)
        ctx.new_path(); ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a))
        ctx.set_source_rgba(*hexc(col, 1 - k)); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def say_bubble(ctx, x, y, label, k, col, tail=-1):
    """speech bubble from a character (colored text)"""
    bubble(ctx, x, y, label, k, tail=tail, tcol=col)


def hands(c, k=0.0):
    """two clapping hands that meet when k=1"""
    for sgn in (-1, 1):
        c.save(); c.translate(sgn * (30 + 40 * (1 - k)), 0); c.rotate(sgn * 0.25)
        rrect(c, -34, -70, 68, 120, 30); fs(c, SKIN_D if sgn < 0 else "#E2B08C", "#7A5236", lw=5)
        c.restore()
    if k > 0.8:
        for i in range(3):
            a = -pi / 2 + (i - 1) * 0.6
            c.new_path(); c.move_to(110 * math.cos(a), -10 + 110 * math.sin(a)); c.line_to(150 * math.cos(a), -10 + 150 * math.sin(a))
            c.set_source_rgba(*hexc("#FFB347")); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def arrow(c, ang=0.0, col="#FFFFFF", s=1.0):
    """big round arrow pointing in direction ang (0 = down)"""
    c.save(); c.rotate(-ang); c.scale(s, s)
    c.new_path(); c.move_to(0, -70); c.line_to(0, 30); c.set_source_rgba(*hexc(col)); c.set_line_width(30)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.move_to(-55, 15); c.line_to(0, 75); c.line_to(55, 15); c.close_path(); c.fill()
    c.restore()


def act_cue(ctx, x, y, k, T, f, col):
    """'your turn' action badge: a soft colored circle with a white action symbol"""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 110, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill_preserve()
        c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(10); c.stroke()
        f(c)
    glow(ctx, x, y, 170, 0.6 * k, T, "#FFF2B8")
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)


def icon_card(c, f, col, T, r=150, lit=0.0):
    c.new_path(); c.arc(6, 10, r, 0, 2 * pi); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(10 + 4 * lit); c.stroke()
    draw_at(c, 0, 0, lambda cc: f(cc, T), r / 125)

def label_tag(ctx, x, y, s, col, k, maxw=220, size=40):
    def d(c):
        c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        w = min(c.text_extents(s).x_advance, maxw) + 30
        rrect(c, -w / 2, -30, w, 60, 30); c.set_source_rgba(1, 1, 1, 0.93); c.fill()
        fit_text(c, s, 0, 14, size, maxw, col)
    pop(ctx, x, y, k, 1.0, d)

def fly(ctx, t, t0, d, p0, p1, f, s0=1.0, s1=0.6, arc_h=220, rot=0.0):
    """prop flies along an arc from p0 to p1 between t0 and t0+d; returns progress"""
    p = seq(t, t0, d)
    if p <= 0: return 0.0
    e = ease(p)
    x = lerp(p0[0], p1[0], e); y = lerp(p0[1], p1[1], e) - arc_h * math.sin(pi * e)
    if p < 1: draw_at(ctx, x, y, f, lerp(s0, s1, e), 1.0, rot * e)
    return p


def chant_board(ctx, t, T, lines, ms, col, y0=718, dy=78, size=64, until=1e9, cx=540, w=720):
    """the chant lines stack up on a soft board, one per beat; the newest line glows"""
    k0 = kfrom(t, ms[0] - 0.4, 0.5) * (1 - ramp(t, until - 0.3, until))
    if k0 <= 0: return
    h = dy * len(lines) + 44
    ctx.push_group()
    rrect(ctx, cx - w / 2, y0 - 72, w, h, 40); ctx.set_source_rgba(1, 1, 1, 0.88); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    for j, ln in enumerate(lines):
        k = kfrom(t, ms[j] - 0.12, 0.35)
        if k <= 0: continue
        lit = beat(t, [ms[j] + 0.1], 1.1)
        ctx.save(); ctx.translate(cx, y0 + j * dy); sc = 0.8 + 0.2 * k + 0.08 * lit; ctx.scale(sc, sc)
        fit_text(ctx, ln, 0, size * 0.36, size, w - 80, col if lit > 0.2 else "#3A3348")
        ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k0)


def word_card(c, T, word, col, icon):
    """big recap card: a kind word with its little picture"""
    rrect(c, -170, -190, 340, 380, 40); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(10); c.stroke()
    draw_at(c, 0, -50, lambda cc: icon(cc, T), 1.05)
    fit_text(c, word, 0, 130, 62, 300, col)

def balloon(c, col, T=0.0, i=0):
    sw = math.sin(T * 1.4 + i) * 8
    c.new_path(); c.move_to(0, 70); c.curve_to(sw, 120, -sw, 170, sw * 0.5, 230)
    c.set_source_rgba(*hexc("#8A7A70")); c.set_line_width(3); c.stroke()
    ellipse(c, 0, 0, 52, 66); fs(c, col, "#4A3B35", lw=4)
    c.new_path(); c.move_to(-8, 64); c.line_to(8, 64); c.line_to(0, 76); c.close_path(); c.set_source_rgba(*hexc(col)); c.fill()
    ellipse(c, -18, -24, 12, 20, 0.4); c.set_source_rgba(1, 1, 1, 0.5); c.fill()


# ---------------- colors and layout ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, TEAL, PURP, RED = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                    "#E89A12", "#1E9AA0", "#8A5CC8", "#E0483F")
BIGC, SMLC = BLUE, PINK          # "big" and "small" keep their own colors all episode
MX, MS = 170, 0.7
BX, BS = 880, 0.5
COUNTER = 1182                    # top of the kitchen counter
PAW = (BX - 55, 1420)             # where Bunny holds a little thing

def mattw(ctx, T, t, mo, x=None, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0, s=1.0):
    x = MX if x is None else x
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, MS * s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, hop=0.0, wave=None, s=1.0):
    bunny(ctx, x, GROUND, BS * s, T, wave=wave, hop=hop, flip=True)

# ---------------- props (drawn around their bottom-center or center) ----------------
def pot(c, T=0.0):
    """big blue cooking pot with a lid and soft steam (bottom-center at 0,0)"""
    for i in range(3):
        x0 = -60 + i * 60; ph = T * 1.5 + i
        c.new_path(); c.move_to(x0, -215)
        for k in range(1, 7):
            c.line_to(x0 + 12 * math.sin(ph + k * 0.9), -215 - k * 22)
        c.set_source_rgba(1, 1, 1, 0.75 * (0.6 + 0.4 * math.sin(ph))); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for sgn in (-1, 1):
        ellipse(c, sgn * 150, -120, 34, 18); fs(c, "#3E6FB5", "#2A4A7A", lw=5)
    rrect(c, -135, -175, 270, 175, 46); fs(c, "#5B93E0", "#2A4A7A", lw=6)
    rrect(c, -135, -175, 270, 36, 18); c.set_source_rgba(*hexc("#4A80CC")); c.fill()
    ellipse(c, -70, -100, 22, 40, 0.2); c.set_source_rgba(1, 1, 1, 0.28); c.fill()
    ellipse(c, 0, -180, 150, 26); fs(c, "#6FA3EA", "#2A4A7A", lw=5)
    ellipse(c, 0, -206, 26, 16); fs(c, "#2F5E9E", "#2A4A7A", lw=4)

def cup(c, T=0.0):
    """small pink cup with a heart (bottom-center at 0,0)"""
    c.new_path(); c.arc(50, -42, 22, -pi / 2, pi / 2); c.set_source_rgba(*hexc("#E07A95")); c.set_line_width(12); c.stroke()
    rrect(c, -48, -86, 96, 86, 22); fs(c, "#FF9EB5", "#B0506A", lw=5)
    ellipse(c, 0, -86, 48, 10); fs(c, "#FFD6E0", "#B0506A", lw=4)
    heart(c, 0, -42, 16); c.set_source_rgba(1, 1, 1, 0.9); c.fill()

def bowl(c, w=200, col="#FFC94D"):
    """mixing bowl (bottom-center at 0,0)"""
    h = w * 0.55
    c.new_path(); c.move_to(-w / 2, -h); c.curve_to(-w / 2, -h * 0.05, w / 2, -h * 0.05, w / 2, -h); c.close_path()
    fs(c, col, "#8A6420", lw=5)
    ellipse(c, 0, -h, w / 2, w * 0.08); fs(c, "#FFF3D6", "#8A6420", lw=4)
    ellipse(c, -w * 0.22, -h * 0.55, w * 0.06, h * 0.22, 0.3); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    rrect(c, -w * 0.18, -h * 0.12, w * 0.36, h * 0.14, h * 0.07); c.set_source_rgba(*hexc(col)); c.fill()

def jar(c, T=0.0):
    rrect(c, -40, -120, 80, 120, 20); fs(c, "#F4F1EA", "#8A7A70", lw=4)
    rrect(c, -46, -136, 92, 26, 12); fs(c, "#E0742A", "#8A4A20", lw=4)
    rrect(c, -28, -82, 56, 40, 8); c.set_source_rgba(*hexc("#FFE7B8")); c.fill()

def strawberry(c, T=0.0):
    """centered at 0,0, about 150 px tall"""
    c.new_path(); c.move_to(0, 78); c.curve_to(-72, 30, -86, -44, -38, -54); c.curve_to(-14, -60, 14, -60, 38, -54)
    c.curve_to(86, -44, 72, 30, 0, 78); c.close_path(); fs(c, "#EE4B57", "#9A2430", lw=5)
    for (x, y) in ((-34, -22), (0, -28), (34, -22), (-46, 8), (-14, 6), (18, 6), (46, 8), (-26, 36), (6, 38), (30, 34), (-4, 62)):
        ellipse(c, x, y, 4, 7); c.set_source_rgba(*hexc("#FFE38A")); c.fill()
    for k in range(5):
        a = -pi / 2 + (k - 2) * 0.55
        ellipse(c, 34 * math.cos(a) * 0.9, -60 + 14 * math.sin(a) + 10, 26, 11, a + pi / 2 + pi / 2); fs(c, "#4FB050", "#2E7A35", lw=3)
    rrect(c, -5, -92, 10, 30, 5); c.set_source_rgba(*hexc("#3E8E41")); c.fill()
    ellipse(c, -30, -28, 9, 16, 0.4); c.set_source_rgba(1, 1, 1, 0.4); c.fill()

def spoon(c, T=0.0):
    """wooden spoon, standing up, centered at 0,0 (about 300 px tall)"""
    rrect(c, -13, -40, 26, 190, 13); fs(c, "#D9A066", "#8A5A2E", lw=5)
    ellipse(c, 0, -90, 50, 66); fs(c, "#E2AE74", "#8A5A2E", lw=5)
    ellipse(c, 0, -94, 34, 48); c.set_source_rgba(*hexc("#C98B55")); c.fill()
    ellipse(c, -14, -112, 8, 16, 0.3); c.set_source_rgba(1, 1, 1, 0.35); c.fill()

def cake(c, T=0.0):
    """big two-layer pink cake with cherries, bottom-center at 0,0"""
    ellipse(c, 0, 4, 190, 22); fs(c, "#FFFFFF", "#9C8E86", lw=4)
    rrect(c, -165, -150, 330, 150, 34); fs(c, "#FFB3C6", "#B0506A", lw=5)
    rrect(c, -120, -270, 240, 130, 30); fs(c, "#FFC9D7", "#B0506A", lw=5)
    for y0, w in ((-150, 165), (-270, 120)):
        c.new_path(); c.move_to(-w, y0 + 6)
        n = 7
        for k in range(n):
            x0 = -w + k * 2 * w / n; x1 = x0 + 2 * w / n
            c.curve_to(x0 + 6, y0 + 50, x1 - 6, y0 + 50, x1, y0 + 6)
        c.line_to(w, y0 - 6); c.line_to(-w, y0 - 6); c.close_path(); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    for x in (-70, 0, 70):
        c.new_path(); c.arc(x, -288, 22, 0, 2 * pi); fs(c, "#E8434F", "#9A2430", lw=4)
        c.new_path(); c.arc(x - 7, -295, 6, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
    for i, (x, y) in enumerate(((-120, -80), (-40, -60), (50, -90), (120, -60), (-60, -210), (30, -200))):
        rrect(c, x - 10, y - 4, 20, 8, 4); c.set_source_rgba(*hexc(("#7CC4FF", "#FFD45A", "#8BE08B")[i % 3])); c.fill()

def cupcake(c, col="#FFC9D7", T=0.0):
    """small cupcake, bottom-center at 0,0 (about 150 px tall)"""
    c.new_path(); c.move_to(-50, -70); c.line_to(50, -70); c.line_to(38, 0); c.line_to(-38, 0); c.close_path(); fs(c, "#7CC4FF", "#2F6FA8", lw=4)
    for x in (-24, 0, 24):
        c.new_path(); c.move_to(x * 1.2, -68); c.line_to(x, -2); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(4); c.stroke()
    for (x, y, r) in ((-34, -82, 26), (0, -88, 30), (34, -82, 26), (-16, -110, 24), (16, -110, 24), (0, -130, 20)):
        c.new_path(); c.arc(x, y, r, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill()
    c.new_path(); c.arc(0, -152, 14, 0, 2 * pi); fs(c, "#E8434F", "#9A2430", lw=3)

def mountain(c, T=0.0):
    """centered at 0,0"""
    c.new_path(); c.move_to(-110, 70); c.line_to(-10, -90); c.line_to(90, 70); c.close_path(); fs(c, "#7FB3E8", "#2F5E9E", lw=5)
    c.new_path(); c.move_to(-60, 70); c.line_to(40, -40); c.line_to(130, 70); c.close_path(); fs(c, "#5FA0E0", "#2F5E9E", lw=5)
    c.new_path(); c.move_to(-10, -90); c.line_to(-40, -42); c.line_to(-22, -50); c.line_to(-10, -38); c.line_to(4, -52); c.line_to(20, -42); c.close_path()
    c.set_source_rgba(1, 1, 1, 1); c.fill()

def mouse(c, T=0.0):
    """a tiny friendly grey mouse, centered at 0,0, facing right"""
    c.new_path(); c.move_to(-60, 20); c.curve_to(-110, 30, -110, -30, -80, -10)
    c.set_source_rgba(*hexc("#E8A0B0")); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ellipse(c, -10, 10, 62, 42); fs(c, "#C9C3CF", "#6E6676", lw=5)
    c.new_path(); c.arc(30, -36, 24, 0, 2 * pi); fs(c, "#C9C3CF", "#6E6676", lw=4)
    c.new_path(); c.arc(30, -36, 14, 0, 2 * pi); c.set_source_rgba(*hexc("#F6B8C6")); c.fill()
    ellipse(c, 46, -2, 34, 28); fs(c, "#D3CDD8", "#6E6676", lw=4)
    c.new_path(); c.arc(56, -10, 6, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
    c.new_path(); c.arc(54, -12, 2, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
    c.new_path(); c.arc(80, 0, 7, 0, 2 * pi); c.set_source_rgba(*hexc("#F08AA0")); c.fill()
    c.new_path(); c.arc(60, 6, 10, 0.3, pi - 0.3); c.set_source_rgba(*hexc("#7A5A55")); c.set_line_width(3); c.stroke()

# ---------------- action icons ----------------
def stretch_icon(c, T=0.0):
    """two arrows going up and a tall star: 'stretch up big'"""
    for sgn in (-1, 1):
        draw_at(c, sgn * 42, -8 - 8 * abs(math.sin(T * 3)), lambda cc: arrow(cc, pi, "#FFFFFF"), 0.62)
    star(c, 0, -62, 18, T); c.set_source_rgba(*hexc("#FFD45A")); c.fill()

def curl_icon(c, T=0.0):
    """two arrows pointing in to a tiny dot: 'curl up small'"""
    p = abs(math.sin(T * 3))
    for sgn in (-1, 1):
        draw_at(c, sgn * (62 - 8 * p), 0, lambda cc, sgn=sgn: arrow(cc, -sgn * pi / 2, "#FFFFFF"), 0.5)
    c.new_path(); c.arc(0, 0, 14, 0, 2 * pi); c.set_source_rgba(*hexc("#FFD45A")); c.fill()

def size_card(c, T, word, col, icon, isc=1.0):
    """big recap card: the word with its picture"""
    rrect(c, -170, -190, 340, 380, 40); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(10); c.stroke()
    draw_at(c, 0, 40, lambda cc: icon(cc, T), isc)
    fit_text(c, word, 0, 150, 68, 300, col)

def checkmark(c, col=GREEN):
    c.new_path(); c.arc(0, 0, 46, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill()
    c.new_path(); c.move_to(-22, 2); c.line_to(-6, 20); c.line_to(24, -16)
    c.set_source_rgba(1, 1, 1, 1); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

# ---------------- the kitchen ----------------
def kitchen(ctx, T, items=True):
    g = cairo.LinearGradient(0, 0, 0, 1180)
    g.add_color_stop_rgb(0, *hexc("#FFF4E2")[:3]); g.add_color_stop_rgb(1, *hexc("#FFE6C6")[:3])
    ctx.set_source(g); ctx.paint()
    for j in range(10):
        for i in range(10):
            x = 60 + i * 110 + (55 if j % 2 else 0); y = 120 + j * 100
            if y > 1040: continue
            ctx.new_path(); ctx.arc(x, y, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F6D2A6", 0.55)); ctx.fill()
    # two windows near the top (mostly behind the title), soft clouds drifting
    for wx in (60, 720):
        rrect(ctx, wx, 120, 300, 300, 26); fs(ctx, "#BFE6FF", "#C98B55", lw=12)
        ctx.save(); rrect(ctx, wx, 120, 300, 300, 26); ctx.clip()
        cx = wx + (T * 12 + wx) % 420 - 60
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 34), (34, -14, 40), (70, 0, 34)):
            ctx.new_path(); ctx.arc(cx + dx, 300 + dy, r, 0, 2 * pi); ctx.fill()
        ctx.restore()
        ctx.new_path(); ctx.move_to(wx + 150, 120); ctx.line_to(wx + 150, 420); ctx.move_to(wx, 270); ctx.line_to(wx + 300, 270)
        ctx.set_source_rgba(*hexc("#C98B55")); ctx.set_line_width(10); ctx.stroke()
        for sgn, x0 in ((1, wx - 20), (-1, wx + 320)):
            ctx.new_path(); ctx.move_to(x0, 100); ctx.line_to(x0 + sgn * 80, 100)
            ctx.curve_to(x0 + sgn * 40, 250, x0 + sgn * 70, 380, x0 + sgn * 50, 450); ctx.line_to(x0, 450); ctx.close_path()
            fs(ctx, "#FF9EB5", "#B0506A", lw=4)
    # tile backsplash
    ctx.new_path(); ctx.rectangle(0, 1050, W, 140); ctx.set_source_rgba(*hexc("#FFFFFF")); ctx.fill()
    ctx.set_source_rgba(*hexc("#BFDDF2")); ctx.set_line_width(3)
    for x in range(0, W + 1, 70):
        ctx.new_path(); ctx.move_to(x, 1050); ctx.line_to(x, 1190); ctx.stroke()
    for y in (1050, 1120):
        ctx.new_path(); ctx.move_to(0, y); ctx.line_to(W, y); ctx.stroke()
    # counter and cabinets
    ctx.new_path(); ctx.rectangle(0, 1200, W, 260); ctx.set_source_rgba(*hexc("#9ED3C6")); ctx.fill()
    for x in range(20, W, 270):
        rrect(ctx, x, 1228, 240, 200, 18); fs(ctx, "#B4E0D5", "#5E9A8C", lw=4)
        ctx.new_path(); ctx.arc(x + 120, 1250, 10, 0, 2 * pi); ctx.set_source_rgba(*hexc("#E0B04D")); ctx.fill()
    rrect(ctx, -10, COUNTER - 6, W + 20, 30, 10); fs(ctx, "#D9A066", "#8A5A2E", lw=4)
    # floor
    for j in range(6):
        for i in range(13):
            ctx.new_path(); ctx.rectangle(i * 90, 1440 + j * 90, 90, 90)
            ctx.set_source_rgba(*hexc("#F7E6D0" if (i + j) % 2 else "#EBCFAF")); ctx.fill()
    if items:
        draw_at(ctx, 340, COUNTER, pot, 0.5)
        draw_at(ctx, 505, COUNTER, lambda c: bowl(c, 170), 1.0)
        draw_at(ctx, 640, COUNTER, lambda c: bowl(c, 72, "#8BD3F7"), 1.0)
        draw_at(ctx, 730, COUNTER, cup, 0.55)
        draw_at(ctx, 960, COUNTER, jar, 0.9)

def two_things(ctx, t, T, f_big, f_small, k_big, k_small, sb=2.0, ss=0.9, y=900, lit_big=0.0, lit_small=0.0,
               xb=370, xs=750, dim_big=0.0, dim_small=0.0):
    """a big thing on the left and a small thing on the right, side by side"""
    glow(ctx, xb, y, 230, lit_big, T, "#CDE6FF")
    glow(ctx, xs, y, 150, lit_small, T, "#FFE3EC")
    pop(ctx, xb, y + 8 * math.sin(T * 2), k_big, sb * (1 + 0.06 * lit_big), f_big, 1 - 0.55 * dim_big)
    pop(ctx, xs, y + 50 + 8 * math.sin(T * 2 + 1), k_small, ss * (1 + 0.1 * lit_small), f_small, 1 - 0.55 * dim_small)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big pink cake and a tiny cupcake pop in at once under the title
        m1 = marks(sc, 1); s2 = L[2]["start"]
        kitchen(ctx, T, items=False)
        glow(ctx, 540, 980, 360, 0.9 * kfrom(t, 0.0, 0.4), T, "#FFF2B8")
        kb = kfrom(t, 0.05, 0.5); ks = kfrom(t, 0.35, 0.45)
        lb = beat(t, [m1[1] + 0.1], 1.2); ls = beat(t, [m1[2] + 0.1], 1.2)
        pop(ctx, 430, 1110 + 6 * math.sin(T * 2), kb, 1.25 * (1 + 0.06 * lb), cake)
        pop(ctx, 790, 1110 + 6 * math.sin(T * 2 + 1), ks, 0.95 * (1 + 0.12 * ls), lambda c: cupcake(c, "#C9B5FF"))
        label_tag(ctx, 430, 1170, TXT["bigx"], BIGC, kfrom(t, m1[1] - 0.1, 0.4), size=48)
        label_tag(ctx, 790, 1170, TXT["smallx"], SMLC, kfrom(t, m1[2] - 0.1, 0.4), size=48)
        if t > 0.5: sparkles(ctx, T, T0 + 0.5, 560, 900, 300, n=8, life=1.8)
        title(ctx, TXT["title"], t, BLUE)
        pills(ctx, t, [(TXT["hook"], PURP, 0.15, s2 - 0.05), (TXT["chant"], ORNG, s2, dur + 1)], y=650)
        mattw(ctx, T, t, mo, wave_on=(1.0 - ramp(t, L[1]["start"] + 0.5, L[1]["start"] + 1.0)), look=0.4,
              hop=beat_hop(t, [s2 + 0.3, s2 + 0.8, s2 + 1.3], 10))
        bunny_t(ctx, T, hop=hop_at(t, 0.8, 14, 1.2) + beat_hop(t, [s2 + 0.5, s2 + 1.0, s2 + 1.5], 10),
                wave=2.2 + 0.3 * math.sin(T * 5) if t < 2.8 else None)
    elif s == 2:
        # the kitchen: a big bowl and a small bowl; Bunny hops in
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        kitchen(ctx, T)
        titles(ctx, t, [(TXT["kitchen_t"], ORNG, 0.0)])
        pills(ctx, t, [(TXT["welcome"], ORNG, 0.3, m0[1] - 0.05), (TXT["baking"], PINK, m0[1], s1 - 0.05),
                       (TXT["look"], PURP, s1, m1[1] - 0.05), (TXT["bigbowl"], BIGC, m1[1], m1[2] - 0.05),
                       (TXT["smallbowl"], SMLC, m1[2], s2 - 0.05), (TXT["comes"], PURP, s2, m2[1] - 0.05),
                       (TXT["hop"], GREEN, m2[1], dur + 1)], y=650)
        # a little cupcake floats up while Matt says "cupcakes"
        ck = kfrom(t, m0[1], 0.45) * (1 - ramp(t, s1 - 0.3, s1))
        pop(ctx, 560, 960, ck, 1.1, lambda c: cupcake(c, "#FFC9D7"))
        kb = kfrom(t, m1[1] - 0.1, 0.45) * (1 - ramp(t, s2 + 1.0, s2 + 1.4))
        ks = kfrom(t, m1[2] - 0.1, 0.45) * (1 - ramp(t, s2 + 1.0, s2 + 1.4))
        two_things(ctx, t, T, lambda c: draw_at(c, 0, 60, lambda cc: bowl(cc, 170), 1.0),
                   lambda c: draw_at(c, 0, 30, lambda cc: bowl(cc, 72, "#8BD3F7"), 1.0), kb, ks, sb=2.0, ss=1.6, y=880,
                   lit_big=beat(t, [m1[1] + 0.1], 1.0), lit_small=beat(t, [m1[2] + 0.1], 1.0))
        if kb > 0: label_tag(ctx, 370, 1030, TXT["big"], BIGC, kb, size=46)
        if ks > 0: label_tag(ctx, 750, 1030, TXT["small"], SMLC, ks, size=46)
        if t > 0.4: sparkles(ctx, T, T0 + 0.4, 560, 960, 200, n=8, life=1.8)
        bx = lerp(1250, BX, ease(seq(t, s2 - 0.2, 2.0)))
        hb = abs(math.sin(seq(t, s2 - 0.2, 2.0) * pi * 3)) * 40 if s2 - 0.2 < t < s2 + 1.8 else 0.0
        mattw(ctx, T, t, mo, look=0.5, wave_on=ramp(t, 0.2, 0.5) * (1 - ramp(t, m0[1], m0[1] + 0.3)) + ramp(t, m2[1], m2[1] + 0.3),
              hop=hop_at(t, 0.4, 10, 1.0))
        if bx < 1200: bunny_t(ctx, T, x=bx, hop=hb)
    elif s == 3:
        # Matt is big, Bunny is small; chant 1 (big) with a mountain
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        kitchen(ctx, T)
        titles(ctx, t, [(TXT["kitchen_t"], ORNG, 0.0), (TXT["c1_t"], BIGC, s1)])
        pills(ctx, t, [(TXT["mattbig"], BIGC, 0.2, m0[1] - 0.05), (TXT["bunnysmall"], SMLC, m0[1], s1 - 0.05)], y=650)
        kt = 1 - ramp(t, s1 - 0.3, s1)
        label_tag(ctx, MX + 20, 1010, TXT["bigx"], BIGC, kfrom(t, m0[0] + 0.2, 0.4) * kt, size=50)
        label_tag(ctx, BX - 10, 1180, TXT["smallx"], SMLC, kfrom(t, m0[1] - 0.05, 0.4) * kt, size=50)
        glow(ctx, MX, 1250, 260, 0.5 * beat(t, [m0[0] + 0.2], 1.4), T, "#CDE6FF")
        glow(ctx, BX, 1370, 170, 0.5 * beat(t, [m0[1]], 1.4), T, "#FFE3EC")
        chant_board(ctx, t, T, TXT["c1"], m1[1:5], BIGC)
        mk = kfrom(t, m1[3] - 0.1, 0.5)
        pop(ctx, 560, 1110, mk, 0.9, mountain)
        up = ramp(t, m1[2] - 0.1, m1[2] + 0.3)
        mattw(ctx, T, t, mo, look=0.5, left=0.25 + 2.4 * up, right=0.25 + 2.4 * up,
              hop=hop_at(t, m0[0] + 0.2, 12, 1.0) + beat_hop(t, m1[1:5], 10))
        bunny_t(ctx, T, hop=hop_at(t, m0[1], 12, 1.0) + beat_hop(t, m1[1:5], 10), wave=2.6 if up > 0.5 else None)
    elif s == 4:
        # your turn: stretch up big; then the big pot
        m0 = marks(sc, 0); s1 = L[1]["start"]
        kitchen(ctx, T)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great"], GREEN, m0[3])])
        pills(ctx, t, [(TXT["yourturn"], YT, 0.3, m0[1] - 0.05), (TXT["stretch"], BIGC, m0[1], m0[2] - 0.05),
                       (TXT["sobig"], BIGC, m0[2], m0[3] - 0.05), (TXT["great"], GREEN, m0[3], s1 - 0.05),
                       (TXT["bigpot"], BIGC, s1, dur + 1)], y=650)
        ak = kfrom(t, m0[1] - 0.1, 0.4) * (1 - ramp(t, s1 - 0.4, s1))
        act_cue(ctx, 560, 900, ak, T, lambda c: stretch_icon(c, T), BIGC)
        if t > m0[3]: sparkles(ctx, T, T0 + m0[3], 560, 900, 220, n=10, life=1.8)
        pk = kfrom(t, s1 - 0.1, 0.5)
        if pk > 0:
            glow(ctx, 560, 1000, 260, 0.7 * pk, T, "#CDE6FF")
            pop(ctx, 560, 1080, pk, 1.15, pot)
        up = ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, m0[3] + 0.4, m0[3] + 0.8))
        mattw(ctx, T, t, mo, look=0.5, left=0.25 + 2.45 * up, right=0.25 + 2.45 * up + 1.2 * ramp(t, s1, s1 + 0.3),
              hop=hop_at(t, m0[2], 16, 1.2) + hop_at(t, m0[3], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[2], 14, 1.2), wave=(2.6 + 0.15 * math.sin(T * 4)) if up > 0.4 else None)
    elif s == 5:
        # chant 2 (small) with a tiny mouse peeking along the counter
        m0 = marks(sc, 0)
        kitchen(ctx, T)
        s1 = L[1]["start"]
        titles(ctx, t, [(TXT["c2_t"], SMLC, 0.0)])
        pills(ctx, t, [(TXT["hellomouse"], SMLC, s1, dur + 1)], y=650)
        chant_board(ctx, t, T, TXT["c2"], m0[1:5], SMLC, until=s1)
        mk = kfrom(t, m0[3] - 0.1, 0.5)
        if mk > 0:
            p = seq(t, m0[3] - 0.1, 3.0)
            draw_at(ctx, lerp(900, 600, ease(p)), COUNTER - 50 - abs(math.sin(T * 8)) * 6 * (1 - ease(p)), mouse, 1.15 * mk, 1.0, 0.0)
            if p >= 1: label_tag(ctx, 600, COUNTER - 150, TXT["smallx"], SMLC, kfrom(t, m0[3] + 2.9, 0.4), size=40)
        small = ramp(t, m0[2] - 0.1, m0[2] + 0.4) * (1 - ramp(t, m0[4] + 0.6, m0[4] + 1.2))
        mattw(ctx, T, t, mo, look=0.5, left=0.25 - 0.15 * small, right=0.25 - 0.15 * small, s=1 - 0.1 * small,
              hop=beat_hop(t, m0[1:5], 8))
        bunny_t(ctx, T, hop=beat_hop(t, m0[1:5], 10), s=1 - 0.1 * small)
    elif s == 6:
        # your turn: curl up small; then the small cup for Bunny
        m0 = marks(sc, 0); s1 = L[1]["start"]
        kitchen(ctx, T)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["wonderful"], GREEN, m0[3])])
        pills(ctx, t, [(TXT["yourturn"], YT, 0.3, m0[1] - 0.05), (TXT["curl"], SMLC, m0[1], m0[2] - 0.05),
                       (TXT["tiny"], SMLC, m0[2], m0[3] - 0.05), (TXT["wonderful"], GREEN, m0[3], s1 - 0.05),
                       (TXT["smallcup"], SMLC, s1, dur + 1)], y=650)
        ak = kfrom(t, m0[1] - 0.1, 0.4) * (1 - ramp(t, s1 - 0.4, s1))
        act_cue(ctx, 560, 900, ak, T, lambda c: curl_icon(c, T), SMLC)
        if t > m0[3]: sparkles(ctx, T, T0 + m0[3], 560, 900, 220, n=10, life=1.8)
        small = ramp(t, m0[1], m0[1] + 0.5) * (1 - ramp(t, m0[3], m0[3] + 0.5))
        p = fly(ctx, t, s1 + 0.6, 1.2, (730, COUNTER - 30), (PAW[0], PAW[1] - 40), cup, 0.55, 0.9, 160)
        if t > s1 + 0.2 and p <= 0:
            glow(ctx, 730, COUNTER - 30, 90, 0.8, T, "#FFE3EC")
        if p >= 1:
            draw_at(ctx, PAW[0], PAW[1] - 40 + 4 * math.sin(T * 2.2 + 1.3), cup, 0.9)
            floating_hearts(ctx, T, T0 + s1 + 1.8, BX, 1150, n=4, life=2.2)
        mattw(ctx, T, t, mo, look=0.6, left=0.25 - 0.15 * small, right=0.25 - 0.15 * small + 1.3 * ramp(t, s1, s1 + 0.3), s=1 - 0.14 * small,
              hop=hop_at(t, m0[3], 12, 1.0))
        bunny_t(ctx, T, s=1 - 0.14 * small, hop=hop_at(t, m0[3], 12, 1.0) + hop_at(t, s1 + 1.8, 10, 1.0))
    elif s == 7:
        # chant 3: big hands wide, small hands near, cheer!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        kitchen(ctx, T)
        titles(ctx, t, [(TXT["c3_t"], PURP, 0.0), (TXT["yourturn"], YT, s1)])
        pills(ctx, t, [(TXT["yourturn"], YT, s1 + 0.1, m1[1] - 0.05), (TXT["wide"], BIGC, m1[1], m1[2] - 0.05),
                       (TXT["near"], SMLC, m1[2], m1[3] - 0.05), (TXT["cheer"], GREEN, m1[3], dur + 1)], y=650)
        chant_board(ctx, t, T, TXT["c3"], m0[1:5], PURP, until=s1)
        # arm pose: wide on "big hands wide", near on "small hands near", up on "cheer"
        wide = ramp(t, m0[1] - 0.1, m0[1] + 0.3) * (1 - ramp(t, m0[2] - 0.1, m0[2] + 0.3)) + \
            ramp(t, m1[1] - 0.1, m1[1] + 0.3) * (1 - ramp(t, m1[2] - 0.1, m1[2] + 0.3))
        near = ramp(t, m0[2] - 0.1, m0[2] + 0.3) * (1 - ramp(t, m0[4] - 0.1, m0[4] + 0.2)) + \
            ramp(t, m1[2] - 0.1, m1[2] + 0.3) * (1 - ramp(t, m1[3] - 0.1, m1[3] + 0.2))
        cheer = ramp(t, m0[4] - 0.1, m0[4] + 0.3) * (1 - ramp(t, s1 - 0.3, s1)) + ramp(t, m1[3] - 0.1, m1[3] + 0.3)
        arms = 0.25 + 1.35 * wide + 0.55 * near + 2.5 * cheer
        hk = kfrom(t, m1[1] - 0.1, 0.4)
        hc = ramp(t, m1[2] - 0.1, m1[2] + 0.4)
        act_cue(ctx, 560, 900, hk * (1 - ramp(t, m1[3] - 0.2, m1[3])), T, lambda c: hands(c, hc), PURP)
        if t > m1[3]:
            sparkles(ctx, T, T0 + m1[3], 560, 900, 240, n=12, life=2.0)
            floating_hearts(ctx, T, T0 + m1[3] + 0.2, 560, 1150, n=6, life=2.4)
        if t > m0[4]: sparkles(ctx, T, T0 + m0[4], 560, 1080, 200, n=8, life=1.6)
        mattw(ctx, T, t, mo, look=0.5, left=arms, right=arms, hop=beat_hop(t, m0[1:5], 8) + hop_at(t, m1[3], 16, 1.4))
        bunny_t(ctx, T, hop=beat_hop(t, m0[1:5], 10) + hop_at(t, m1[3], 14, 1.4),
                wave=(1.2 + 1.0 * wide + 1.4 * cheer) if (wide + cheer) > 0.3 else None)
    elif s in (8, 9, 10):
        kitchen(ctx, T)
        if s == 8:
            m0 = marks(sc, 0); sy = L[1]["start"]; s1 = L[2]["start"]; m1 = marks(sc, 2)
            titles(ctx, t, [(TXT["game_t"], PURP, 0.0)])
            pills(ctx, t, [(TXT["game_t"], PURP, 0.3, m0[1] - 0.05), (TXT["berries"], RED, m0[1], sy - 0.05), (TXT["yummy"], PINK, sy, s1 - 0.05),
                           (TXT["whichbig"], BIGC, s1, m1[1] - 0.05), (TXT["yourturn"], YT, m1[1], dur + 1)], y=650)
            two_things(ctx, t, T, strawberry, strawberry, kfrom(t, m0[1], 0.45), kfrom(t, m0[1] + 0.3, 0.45), sb=1.9, ss=0.8)
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 560, 900, 220, n=8, life=1.6)
            q_cue(ctx, 560, 1110, kfrom(t, m1[1] + 0.2, 0.4), T)
            mattw(ctx, T, t, mo, look=0.6, hop=hop_at(t, 0.4, 10, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, m0[1], 12, 1.0), wave=(1.9 + 0.2 * math.sin(T * 3)) if t > m1[0] else None)
        elif s == 9:
            m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
            titles(ctx, t, [(TXT["game_t"], PURP, 0.0), (TXT["bigx"], BIGC, m0[1])])
            pills(ctx, t, [(TXT["letssee"], PURP, 0.2, m0[1] - 0.05), (TXT["thisbig"], BIGC, m0[1], s1 - 0.05),
                           (TXT["forcakes"], PINK, s1, s2 - 0.05), (TXT["spoons"], ORNG, s2, m2[1] - 0.05),
                           (TXT["whichsmall"], SMLC, m2[1], m2[2] - 0.05), (TXT["yourturn"], YT, m2[2], dur + 1)], y=650)
            # strawberries: the big one lights up, then both drift into the big bowl
            out = ramp(t, s2 - 0.6, s2 - 0.1)
            lit = kfrom(t, m0[1] - 0.1, 0.4)
            pb = seq(t, s1 + 0.3, 1.2)
            if pb < 1:
                two_things(ctx, t, T, strawberry, strawberry, 1.0 - out, 1.0 - out, sb=1.9 * (1 - 0.6 * ease(pb)), ss=0.8,
                           lit_big=lit * (1 - ease(pb)), dim_small=lit * 0.6, xb=lerp(370, 505, ease(pb)), y=lerp(900, 1100, ease(pb)))
            else:
                two_things(ctx, t, T, strawberry, strawberry, 0.0, 1.0 - out, ss=0.8, dim_small=0.6)
            if lit > 0 and pb < 0.05:
                pop(ctx, 470, 760, lit, 0.9, checkmark)
                sparkles(ctx, T, T0 + m0[1], 370, 900, 200, n=10, life=1.8)
            if 1 <= pb and t < s2 + 1.5:
                sparkles(ctx, T, T0 + s1 + 1.5, 505, 1110, 120, n=6, life=1.4)
                draw_at(ctx, 505, COUNTER - 100, strawberry, 0.5)
            # two spoons
            ks = kfrom(t, s2 + 0.1, 0.45)
            two_things(ctx, t, T, spoon, spoon, ks, kfrom(t, s2 + 0.4, 0.45), sb=1.1, ss=0.6, y=940)
            if t > s2 + 0.1: sparkles(ctx, T, T0 + s2 + 0.1, 560, 940, 220, n=8, life=1.6)
            q_cue(ctx, 560, 1130, kfrom(t, m2[2] + 0.2, 0.4), T)
            mattw(ctx, T, t, mo, look=0.6, right=0.25 + 1.4 * ramp(t, s1 - 0.2, s1 + 0.2) * (1 - ramp(t, s2 - 0.4, s2)),
                  hop=hop_at(t, m0[1], 10, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, m0[1], 12, 1.0), wave=(1.9 + 0.2 * math.sin(T * 3)) if t > m2[1] else None)
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
            titles(ctx, t, [(TXT["game_t"], PURP, 0.0), (TXT["smallx"], SMLC, m0[1]), (TXT["c4_t"], BLUE, s2)])
            pills(ctx, t, [(TXT["letssee"], PURP, 0.2, m0[1] - 0.05), (TXT["thissmall"], SMLC, m0[1], s1 - 0.05),
                           (TXT["spoonbunny"], SMLC, s1, s2 - 0.05)], y=650)
            lit = kfrom(t, m0[1] - 0.1, 0.4)
            out = ramp(t, s2 - 0.5, s2 - 0.1)
            give = s1 + 0.3
            pg = seq(t, give, 1.2)
            two_things(ctx, t, T, spoon, spoon, 1.0 - out, 1.0 if pg <= 0 else 0.0, sb=1.1, ss=0.6, y=940,
                       lit_small=lit * (1 - ramp(t, give - 0.2, give)), dim_big=lit * 0.6)
            if lit > 0 and t < give:
                pop(ctx, 750, 790, lit, 0.9, checkmark)
                sparkles(ctx, T, T0 + m0[1], 750, 990, 160, n=10, life=1.8)
            fly(ctx, t, give, 1.2, (750, 990), (PAW[0] + 10, PAW[1] - 40), spoon, 0.6, 0.5, 160, rot=0.4)
            if pg >= 1:
                draw_at(ctx, PAW[0] + 10, PAW[1] - 40 + 4 * math.sin(T * 2.2 + 1.3), spoon, 0.5, 1.0, 0.4)
            chant_board(ctx, t, T, TXT["c4"], m2[1:5], BLUE)
            up = ramp(t, m2[1] - 0.1, m2[1] + 0.3) * (1 - ramp(t, m2[2] - 0.1, m2[2] + 0.3)) + ramp(t, m2[4] - 0.1, m2[4] + 0.3) * 0.8
            small = ramp(t, m2[2] - 0.1, m2[2] + 0.3) * (1 - ramp(t, m2[3] - 0.1, m2[3] + 0.3))
            if t > m2[3]: floating_hearts(ctx, T, T0 + m2[3], 560, 1150, n=6, life=2.4)
            mattw(ctx, T, t, mo, look=0.6, left=0.25 + 2.4 * up, right=0.25 + 2.4 * up, s=1 - 0.1 * small,
                  hop=hop_at(t, m0[1], 10, 1.0) + beat_hop(t, m2[1:5], 10))
            bunny_t(ctx, T, s=1 - 0.1 * small, hop=beat_hop(t, m2[1:5], 10) + hop_at(t, give + 1.2, 10, 1.0),
                    wave=2.6 if up > 0.5 else None)
    elif s == 11:
        # recap: two big cards, one by one
        m0 = marks(sc, 0); s1 = L[1]["start"]
        kitchen(ctx, T)
        title(ctx, TXT["rem_t"], t, PINK)
        cards = [(420, TXT["big"], BIGC, pot, 0.55, m0[1], m0[2]), (775, TXT["small"], SMLC, cup, 0.9, m0[3], m0[4])]
        for j, (x, w, col, ic, isc, ta, tb) in enumerate(cards):
            k = kfrom(t, ta - 0.1, 0.45)
            if k <= 0: continue
            lit = beat(t, [ta + 0.2], 0.9) + 0.6 * beat(t, [tb + 0.1], 1.2)
            y = 860 + 6 * math.sin(T * 2 + j)
            glow(ctx, x, y, 230, 0.5 * lit, T, "#FFF2B8")
            pop(ctx, x, y, k, 0.95 + 0.04 * lit, lambda c, w=w, col=col, ic=ic, isc=isc: size_card(c, T, w, col, ic, isc))
            label_tag(ctx, x, y + 222, TXT["rem_sub"][j], col, kfrom(t, tb - 0.1, 0.4), maxw=330, size=38)
        pills(ctx, t, [(TXT["iam"], PURP, s1, dur + 1)], y=650, size=56)
        if t > s1: sparkles(ctx, T, T0 + s1, 560, 1100, 220, n=8, life=1.8)
        mattw(ctx, T, t, mo, look=0.5, hop=hop_at(t, m0[1], 10, 1.0) + hop_at(t, s1, 12, 1.0),
              left=0.25 + 2.4 * ramp(t, s1, s1 + 0.3) * (1 - ramp(t, s1 + 1.3, s1 + 1.7)))
        bunny_t(ctx, T, hop=hop_at(t, m0[3], 12, 1.0) + hop_at(t, s1 + 1.0, 12, 1.0))
    else:
        # goodbye: a tray of big and small cupcakes, everyone waves
        s1 = L[1]["start"]; m0 = marks(sc, 0)
        kitchen(ctx, T)
        title(ctx, TXT["bye_t"], t, PURP)
        pills(ctx, t, [(TXT["cupcakes"], PINK, 0.3, m0[1] - 0.05), (TXT["bye"], PURP, m0[1], dur + 1)], y=650)
        tk = kfrom(t, 0.2, 0.5)
        glow(ctx, 540, 1000, 330, 0.7 * tk, T, "#FFF2B8")
        cols = ["#FFC9D7", "#C9B5FF", "#FFE38A", "#BDF0C8"]
        for j, (x, sz) in enumerate(((340, 1.7), (520, 0.95), (680, 1.7), (850, 0.95))):
            k = kfrom(t, 0.3 + j * 0.25, 0.45)
            pop(ctx, x, 1060 + 6 * math.sin(T * 2 + j), k, sz, lambda c, j=j: cupcake(c, cols[j]))
        if t > 0.6: sparkles(ctx, T, T0 + 0.6, 540, 1000, 280, n=10, life=2.0)
        if t > m0[1]: floating_hearts(ctx, T, T0 + m0[1], 540, 1150, n=6, life=2.6)
        mattw(ctx, T, t, mo, look=0.4, wave_on=ramp(t, m0[1] - 0.3, m0[1] + 0.2), hop=hop_at(t, s1 + 0.2, 8, 1.0))
        bunny_t(ctx, T, wave=(2.2 + 0.3 * math.sin(T * 5)) if t > m0[1] - 0.3 else None, hop=hop_at(t, m0[1], 12, 1.2))
