"""Episode 35: Please and Thank You Chant — an original chant with actions at a fruit stand.
Second pass through lesson 5 (please and thank you). Episode 5 was a lesson with examples;
this one is a rhythmic chant episode at a sunny market square. Matt runs a little fruit stand
with apples, bananas and oranges. Bunny asks for a banana, so Chant 1 (please) with "hands
together" for your turn; Matt gives the banana, so Chant 2 (thank you) with clap, clap, clap;
Chant 3 (two kind words) with flap like birds. Then an orange game: what can Bunny say?
(Please! ... Thank you!), all the chants together with a wave and a smile, a recap with
two big word cards, and balloons float up from the stand to say goodbye.
The hook: three big fruits bounce in under the title with a big "Please!" speech bubble."""
from lib import *
import lib as _lib

N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Your-turn questions in the orange game end a scene and the answer opens the next
# one ("Let's see..."), so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we chant two kind words:|please,|and thank you!"),
    (1, N, "Let's chant and move together!"),
    (2, N, "Welcome to Matt's fruit stand!"),
    (2, M, "I have red apples,|yellow bananas,|and round oranges!"),
    (2, N, "Here comes Bunny.|Hop, hop, hop!|She would like a banana."),
    (3, N, "Bunny asks Matt:|May I have a banana, please?"),
    (3, N, "Chant number one!|When I want something,|what do I say?|Please, please,|I ask the kind way!"),
    (4, N, "Your turn!|Put your hands together...|and say please!|Great job!"),
    (4, M, "Here you go, Bunny!|One yellow banana!"),
    (5, N, "Bunny smiles and says:|Thank you, Matt!"),
    (5, N, "Chant number two!|When I get something,|what do I say?|Thank you, thank you,|hip, hip, hooray!"),
    (6, N, "Your turn!|Clap your hands...|clap, clap, clap!|Wonderful!"),
    (6, M, "You're welcome, Bunny!"),
    (7, N, "Chant number three!|Please and thank you,|two kind words,|we say them softly,|and flap like birds!"),
    (7, N, "Your turn!|Flap your arms...|flap, flap, flap!|Lovely!"),
    (8, N, "Let's play a game!|Now Bunny would like an orange."),
    (8, N, "What can Bunny say?|Your turn!"),
    (9, N, "Let's see...|Please!"),
    (9, M, "Here is a big orange for you!"),
    (9, N, "Bunny gets the orange.|What does she say now?|Your turn!"),
    (10, N, "Let's see...|Thank you!"),
    (10, M, "You're welcome!"),
    (10, N, "All together now!|Please, please,|and thank you, too,|kind words for me,|and kind words for you!"),
    (10, N, "Your turn!|Wave to a friend...|and smile!"),
    (11, N, "Let's remember!|Please,|when we ask.|Thank you,|when we get."),
    (11, M, "Kind words make friends smile!"),
    (12, N, "Look! Balloons for everyone!|Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]
TITLE = "Please and Thank You Chant"

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Please & Thank You!", hook="What do we say?", please="Please!", thankyou="Thank you!", chant="Chant and move!",
    stand_t="Matt's Fruit Stand", welcome="Welcome!", fruits=["Apples", "Bananas", "Oranges"], sign="FRUIT",
    comes="Here comes Bunny!", hop="Hop, hop, hop!", wants="Bunny wants a banana",
    ask_t="Bunny Asks", mayi="May I, please?",
    c1_t="Chant 1: Please", c2_t="Chant 2: Thank You", c3_t="Chant 3: Kind Words", c4_t="All Together!",
    c1=["When I want something,", "what do I say?", "Please, please,", "I ask the kind way!"],
    c2=["When I get something,", "what do I say?", "Thank you, thank you,", "hip, hip, hooray!"],
    c3=["Please and thank you,", "two kind words,", "we say them softly,", "and flap like birds!"],
    c4=["Please, please,", "and thank you, too,", "kind words for me,", "and kind words for you!"],
    yourturn="Your Turn!", together="Hands together...", sayplease="Say please!", great="Great job!", great_t="Great Job!",
    hereyou="Here you go!", onebanana="One yellow banana!",
    smiles="Bunny smiles", thanksmatt="Thank you, Matt!",
    clap="Clap your hands...", clap3="Clap, clap, clap!", wonderful="Wonderful!", welcome2="You're welcome!",
    flap="Flap your arms...", flap3="Flap, flap, flap!", lovely="Lovely!",
    game_t="Let's Play!", wantorange="Bunny wants an orange", whatsay="What can Bunny say?",
    letssee="Let's see...", bigorange="A big orange!", gets="Bunny gets the orange", saynow="What does she say now?",
    wave="Wave to a friend...", smile="And smile!",
    rem_t="Let's Remember!", rem=["Please", "Thank you"], rem_sub=["when we ask", "when we get"], smilefr="Kind words make friends smile!",
    bye_t="Bye-Bye, Friends!", balloons="Balloons for everyone!", bye="Bye-bye, friends!",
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


def dropl(c, x, y, s, a=1.0):
    c.new_path(); c.move_to(x, y - s * 1.6)
    c.curve_to(x + s * 0.2, y - s * 0.9, x + s, y - s * 0.2, x + s, y + s * 0.3)
    c.arc(x, y + s * 0.3, s, 0, pi)
    c.curve_to(x - s, y - s * 0.2, x - s * 0.2, y - s * 0.9, x, y - s * 1.6); c.close_path()
    c.set_source_rgba(*hexc("#4FA8E8", a)); c.fill()

def flower(c, T, g=1.0, col="#FF8FB1", h=230, i=0):
    if g <= 0: return
    hh = h * ease_out(min(1, g * 1.4))
    sway = math.sin(T * 1.5 + i) * 0.04
    c.save(); c.rotate(sway)
    c.new_path(); c.move_to(0, 0); c.line_to(0, -hh); c.set_source_rgba(*hexc("#4E9F3D")); c.set_line_width(12); c.stroke()
    for sgn, yy in ((-1, 0.35), (1, 0.55)):
        if hh > h * yy: ellipse(c, sgn * 30, -hh * yy, 34, 14, sgn * 0.5); c.set_source_rgba(*hexc("#5DB34B")); c.fill()
    bl = ease_out(max(0, (g - 0.35) / 0.65))
    if bl > 0:
        r = 42 * bl
        for k in range(6):
            a = k * pi / 3
            c.new_path(); c.arc(r * 0.85 * math.cos(a), -hh + r * 0.85 * math.sin(a), r * 0.7, 0, 2 * pi); fs(c, col, lw=3)
        c.new_path(); c.arc(0, -hh, r * 0.6, 0, 2 * pi); fs(c, "#F7B733", lw=3)
    else:
        ellipse(c, 0, -hh, 14, 22); c.set_source_rgba(*hexc("#5DB34B")); c.fill()
    c.restore()


def butterfly(c, T):
    f = 0.55 + 0.45 * abs(math.sin(T * 5))
    for sgn in (-1, 1):
        c.save(); c.scale(sgn * f, 1)
        ellipse(c, 38, -22, 40, 32, -0.3); fs(c, "#B58CFF", "#5E3F9A", lw=4)
        ellipse(c, 30, 26, 28, 22, 0.3); fs(c, "#FF9FD0", "#5E3F9A", lw=4)
        c.new_path(); c.arc(40, -24, 10, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
        c.restore()
    ellipse(c, 0, 0, 8, 34); c.set_source_rgba(*hexc("#4A3B35")); c.fill()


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


def mixc(a, b, p):
    ca, cb = hexc(a), hexc(b)
    return tuple(ca[i] + (cb[i] - ca[i]) * p for i in range(3))

def apple(c, col="#E8504A"):
    c.new_path(); c.move_to(0, -28); c.curve_to(4, -44, 10, -50, 14, -54); c.set_source_rgba(*hexc("#7A5236")); c.set_line_width(7)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ellipse(c, 24, -44, 18, 9, -0.5); c.set_source_rgba(*hexc("#5DB34B")); c.fill()
    c.new_path(); c.arc(-15, 0, 30, 0, 2 * pi); c.arc(15, 0, 30, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill()
    ellipse(c, 0, 4, 44, 32); c.set_source_rgba(*hexc(col)); c.fill()
    c.new_path(); c.arc(-20, -10, 9, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.55); c.fill()

# ---------------- colors and layout ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, TEAL, BROWN, PURP, CORAL, RED = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                                  "#E89A12", "#1E9AA0", "#9A5B2E", "#8A5CC8", "#E0606E", "#E0483F")
PLZ, THX = TEAL, PINK            # the two kind words keep their own colors all episode
MX, MS = 170, 0.7
BX, BS = 880, 0.5
CRATES = [(425, "apple"), (560, "banana"), (695, "orange")]
CRATE_Y = 1268                    # top of the fruit in each crate
PAW = (BX - 55, 1418)             # where Bunny holds a fruit

def mattw(ctx, T, t, mo, x=None, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, MS, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, hop=0.0, wave=None):
    bunny(ctx, x, GROUND, BS, T, wave=wave, hop=hop, flip=True)

# ---------------- props ----------------
def banana(c, col="#FFD43B"):
    c.new_path()
    c.move_to(-70, -10); c.curve_to(-40, 40, 40, 40, 70, -10)
    c.curve_to(40, 14, -40, 14, -70, -10); c.close_path()
    fs(c, col, "#9A6B1E", lw=5)
    c.new_path(); c.move_to(-50, 6); c.curve_to(-20, 24, 20, 24, 50, 6)
    c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(5); c.stroke()
    for x, y in ((-72, -12), (72, -12)):
        c.new_path(); c.arc(x, y, 7, 0, 2 * pi); c.set_source_rgba(*hexc("#6B4A2A")); c.fill()

def orange(c):
    c.new_path(); c.arc(0, 0, 40, 0, 2 * pi); fs(c, "#FF9A2E", "#B05A12", lw=5)
    for x, y in ((-12, 8), (10, -6), (16, 16), (-4, 22)):
        c.new_path(); c.arc(x, y, 2.6, 0, 2 * pi); c.set_source_rgba(*hexc("#E07A10")); c.fill()
    c.new_path(); c.arc(-14, -14, 9, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    ellipse(c, 12, -42, 16, 8, -0.4); c.set_source_rgba(*hexc("#5DB34B")); c.fill()
    c.new_path(); c.arc(0, -38, 4, 0, 2 * pi); c.set_source_rgba(*hexc("#6B4A2A")); c.fill()

FRUIT = dict(apple=lambda c: apple(c), banana=lambda c: banana(c), orange=lambda c: orange(c))

def crate(c, kind, n=3, hide=0):
    """wooden crate full of fruit; origin = top middle of the crate"""
    spots = [(-38, -6), (38, -6), (0, -28)][: max(0, n - hide)]
    for x, y in spots:
        draw_at(c, x, y, FRUIT[kind], 0.62 if kind != "banana" else 0.55, 1.0, (0.3 if x < 0 else -0.3) if kind == "banana" else 0)
    rrect(c, -66, 0, 132, 78, 8); fs(c, "#C98C4A", "#7A5236", lw=5)
    for y in (24, 50):
        c.new_path(); c.move_to(-62, y); c.line_to(62, y); c.set_source_rgba(*hexc("#A86F38")); c.set_line_width(4); c.stroke()

def fruit_stand(ctx, T, hide=None, glow_kind=None, gk=0.0):
    """market stand with a striped awning, a sign and three crates; hide = {kind: n hidden}"""
    hide = hide or {}
    # posts
    for x in (330, 790):
        rrect(ctx, x - 12, 1060, 24, 440, 8); fs(ctx, "#9A6B45", "#5E3F28", lw=4)
    # awning: red and white stripes with a scalloped edge
    ctx.save(); ctx.new_path(); ctx.move_to(300, 1080); ctx.line_to(340, 1010); ctx.line_to(780, 1010); ctx.line_to(820, 1080); ctx.close_path(); ctx.clip()
    for i in range(12):
        ctx.rectangle(300 + i * 44, 1000, 44, 90); ctx.set_source_rgba(*hexc("#F2716B" if i % 2 == 0 else "#FFF7EE")); ctx.fill()
    ctx.restore()
    for i in range(12):
        x = 300 + i * 43.3 + 21.6
        ctx.new_path(); ctx.arc(x, 1080, 21.6, 0, pi); ctx.set_source_rgba(*hexc("#F2716B" if i % 2 == 0 else "#FFF7EE")); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc("#4A3B35", 0.35)); ctx.set_line_width(3); ctx.stroke()
    ctx.new_path(); ctx.move_to(300, 1080); ctx.line_to(340, 1010); ctx.line_to(780, 1010); ctx.line_to(820, 1080)
    ctx.set_source_rgba(*hexc("#4A3B35", 0.45)); ctx.set_line_width(5); ctx.stroke()
    # sign
    rrect(ctx, 470, 1140, 180, 62, 16); fs(ctx, "#FFF3D6", "#9A6B45", lw=5)
    text(ctx, TXT["sign"], 560, 1186, 42, "#C2493F")
    # counter
    rrect(ctx, 320, 1340, 480, 160, 14); fs(ctx, "#D9A25E", "#7A5236", lw=6)
    for x in range(350, 800, 60):
        ctx.new_path(); ctx.move_to(x, 1350); ctx.line_to(x, 1490); ctx.set_source_rgba(*hexc("#B9834A")); ctx.set_line_width(4); ctx.stroke()
    rrect(ctx, 306, 1328, 508, 28, 10); fs(ctx, "#C98C4A", "#7A5236", lw=5)
    for x, kind in CRATES:
        if glow_kind == kind and gk > 0: glow(ctx, x, CRATE_Y + 10, 110, gk, T, "#FFF2B8")
        draw_at(ctx, x, CRATE_Y, lambda c, kind=kind: crate(c, kind, 3, hide.get(kind, 0)))

def market(ctx, T):
    """a sunny little market square with bunting, trees and flower pots"""
    g = cairo.LinearGradient(0, 0, 0, 1300)
    g.add_color_stop_rgb(0, *hexc("#BFE6FF")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF1DA")[:3])
    ctx.set_source(g); ctx.paint()
    for x0, y, s, sp in ((120, 420, 0.9, 6), (620, 340, 0.75, 4), (900, 560, 0.8, 5)):
        x = (x0 + T * sp) % 1500 - 200
        ctx.set_source_rgba(1, 1, 1, 0.92)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # round trees behind
    for x, y, r, col in ((60, 1060, 150, "#8FD18A"), (1010, 1040, 160, "#86CB80"), (250, 1110, 110, "#9CD796"), (870, 1120, 115, "#A3DB9C")):
        rrect(ctx, x - 16, y, 32, 260, 10); ctx.set_source_rgba(*hexc("#9A6B45")); ctx.fill()
        ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        ctx.new_path(); ctx.arc(x - r * 0.3, y - r * 0.3, r * 0.35, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    # bunting across the top
    ctx.new_path(); ctx.move_to(-20, 165); ctx.curve_to(300, 225, 780, 225, 1100, 165)
    ctx.set_source_rgba(*hexc("#9A6B45")); ctx.set_line_width(4); ctx.stroke()
    cols = ["#FF8FA8", "#FFD43B", "#69DB7C", "#4DABF7", "#B197FC", "#FFA94D"]
    for i in range(12):
        p = (i + 0.5) / 12; x = -20 + 1120 * p; y = 165 + 60 * 4 * p * (1 - p) * 0.75 + 2
        sw = math.sin(T * 1.5 + i) * 3
        ctx.new_path(); ctx.move_to(x - 30, y); ctx.line_to(x + 30, y); ctx.line_to(x + sw, y + 58); ctx.close_path()
        ctx.set_source_rgba(*hexc(cols[i % 6])); ctx.fill()
    # ground: soft paving with grass edge
    ctx.new_path(); ctx.move_to(0, 1380); ctx.curve_to(300, 1365, 760, 1372, 1080, 1385)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#EAD9C0")); ctx.fill()
    for row, y in enumerate(range(1420, 1900, 70)):
        for x in range(-40 + (row % 2) * 60, 1120, 120):
            rrect(ctx, x, y, 108, 58, 14); ctx.set_source_rgba(*hexc("#DCC8AA", 0.7)); ctx.fill()
    for x in (60, 1000):
        rrect(ctx, x - 55, 1560, 110, 90, 16); fs(ctx, "#E59A6A", "#9A5B2E", lw=4)
        for k in range(5):
            a = pi + k * pi / 4
            ctx.new_path(); ctx.arc(x + 48 * math.cos(a), 1555 + 40 * math.sin(a), 22, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(("#FF8FB1", "#FFD54A", "#B58CFF")[k % 3])); ctx.fill()

# ---------------- action icons ----------------
def hands_together(c, T=0.0):
    """two palms pressed together, fingers up, with a small sparkle"""
    for sgn in (-1, 1):
        c.save(); c.scale(sgn, 1)
        c.new_path(); c.move_to(2, 70); c.line_to(2, -60)
        c.curve_to(2, -90, 44, -90, 44, -60); c.line_to(48, 40); c.curve_to(48, 64, 30, 76, 2, 76); c.close_path()
        fs(c, "#E2B08C", "#7A5236", lw=5)
        c.new_path(); c.move_to(44, 0); c.curve_to(64, -10, 72, 10, 50, 30); fs(c, "#E2B08C", "#7A5236", lw=4)
        c.restore()
    star(c, 70, -80, 20 + 3 * math.sin(T * 5), T); c.set_source_rgba(*hexc("#FFD45A")); c.fill()

def bird(c, T=0.0):
    """a round little bird flapping its wings"""
    f = math.sin(T * 9)
    for sgn in (-1, 1):
        c.save(); c.translate(sgn * 40, -10); c.rotate(sgn * (-0.5 - 0.5 * f))
        ellipse(c, sgn * 40, 0, 48, 22); fs(c, "#7CC4FF", "#2F6FA8", lw=4); c.restore()
    c.new_path(); c.arc(0, 0, 58, 0, 2 * pi); fs(c, "#4DABF7", "#2F6FA8", lw=5)
    ellipse(c, 0, 22, 34, 26); c.set_source_rgba(*hexc("#DDF0FF")); c.fill()
    c.new_path(); c.move_to(-12, -2); c.line_to(12, -2); c.line_to(0, 14); c.close_path(); c.set_source_rgba(*hexc("#FFA94D")); c.fill()
    for x in (-20, 20):
        c.new_path(); c.arc(x, -18, 7, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
        c.new_path(); c.arc(x - 2, -21, 2.5, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()

def wave_hand(c, T=0.0):
    c.save(); c.rotate(0.3 * math.sin(T * 6))
    rrect(c, -44, -20, 88, 90, 34); fs(c, "#E2B08C", "#7A5236", lw=5)
    for i, x in enumerate((-33, -11, 11, 33)):
        rrect(c, x - 10, -80 + abs(i - 1.5) * 8, 20, 80, 10); fs(c, "#E2B08C", "#7A5236", lw=4)
    c.save(); c.translate(-46, 20); c.rotate(-0.8); rrect(c, -10, -40, 20, 52, 10); fs(c, "#E2B08C", "#7A5236", lw=4); c.restore()
    c.restore()
    for k in range(2):
        c.new_path(); c.arc(0, -10, 100 + k * 22, -pi * 0.35, -pi * 0.15); c.set_source_rgba(*hexc("#FFB347")); c.set_line_width(7); c.stroke()

def word_card(c, T, word, col, icon):
    """big recap card: a kind word with its little picture"""
    rrect(c, -170, -190, 340, 380, 40); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(10); c.stroke()
    draw_at(c, 0, -50, lambda cc: icon(cc, T), 1.05)
    fit_text(c, word, 0, 130, 62, 300, col)

def heart_icon(c, T=0.0):
    heart(c, 0, -10, 70 + 4 * math.sin(T * 5)); c.set_source_rgba(*hexc("#FF7A9A")); c.fill()
    c.new_path(); c.arc(-26, -38, 12, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.5); c.fill()

def speech(c, word, col, T=0.0):
    """hook bubble: a big speech bubble with a kind word"""
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(96)
    w = c.text_extents(word).x_advance + 110
    rrect(c, -w / 2, -95, w, 190, 90)
    c.move_to(-60, 90); c.line_to(-100, 160); c.line_to(-5, 92); c.close_path()
    fs(c, "#FFFFFF", col, lw=10)
    rrect(c, -w / 2 + 5, -90, w - 10, 180, 85); c.set_source_rgba(1, 1, 1, 1); c.fill()
    text(c, word, 0, 34, 96, col)

def balloon(c, col, T=0.0, i=0):
    sw = math.sin(T * 1.4 + i) * 8
    c.new_path(); c.move_to(0, 70); c.curve_to(sw, 120, -sw, 170, sw * 0.5, 230)
    c.set_source_rgba(*hexc("#8A7A70")); c.set_line_width(3); c.stroke()
    ellipse(c, 0, 0, 52, 66); fs(c, col, "#4A3B35", lw=4)
    c.new_path(); c.move_to(-8, 64); c.line_to(8, 64); c.line_to(0, 76); c.close_path(); c.set_source_rgba(*hexc(col)); c.fill()
    ellipse(c, -18, -24, 12, 20, 0.4); c.set_source_rgba(1, 1, 1, 0.5); c.fill()

def flap_arms(t, ms, base=1.3, amp=0.55):
    """Matt flaps his arms like a bird on the given beats"""
    return base + amp * beat(t, ms, 0.5)

def held_fruit(ctx, kind, k, T):
    if k > 0: draw_at(ctx, PAW[0], PAW[1] + 4 * math.sin(T * 2.2 + 1.3), FRUIT[kind], 0.78 if kind != "banana" else 0.7, k, -0.3 if kind == "banana" else 0)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big "Please!" bubble pops up over three bright fruits, then "Thank you!"
        m1 = marks(sc, 1); s2 = L[2]["start"]
        market(ctx, T)
        fruit_stand(ctx, T)
        glow(ctx, 560, 900, 330, 0.9 * kfrom(t, 0.0, 0.4), T, "#FFF2B8")
        # three big fruits bounce in at once (the colorful hook)
        for j, (x, kind) in enumerate(((330, "apple"), (560, "banana"), (790, "orange"))):
            k = kfrom(t, 0.05 + j * 0.15, 0.45)
            pop(ctx, x, 975 + 10 * math.sin(T * 2 + j), k, 1.6, FRUIT[kind])
        wk = kfrom(t, 0.4, 0.45) * (1 - ramp(t, m1[2] - 0.35, m1[2] - 0.05))
        pop(ctx, 560, 820, wk, 0.9, lambda c: speech(c, TXT["please"], PLZ, T))
        tk = kfrom(t, m1[2] - 0.1, 0.45)
        pop(ctx, 560, 820, tk, 0.9, lambda c: speech(c, TXT["thankyou"], THX, T))
        if t > 0.6: sparkles(ctx, T, T0 + 0.6, 560, 820, 280, n=8, life=1.8)
        if t > m1[2]: floating_hearts(ctx, T, T0 + m1[2], 560, 1000, n=6, life=2.4)
        title(ctx, TXT["title"], t, PINK)
        pills(ctx, t, [(TXT["hook"], BLUE, 0.15, s2 - 0.05), (TXT["chant"], ORNG, s2, dur + 1)], y=650)
        mattw(ctx, T, t, mo, wave_on=(1.0 - ramp(t, L[1]["start"] + 0.5, L[1]["start"] + 1.0)), look=0.4,
              hop=hop_at(t, m1[2], 10, 1.0) + beat_hop(t, [s2 + 0.3, s2 + 0.8, s2 + 1.3], 10))
        bunny_t(ctx, T, hop=hop_at(t, 0.8, 14, 1.2) + beat_hop(t, [s2 + 0.5, s2 + 1.0, s2 + 1.5], 10),
                wave=2.2 + 0.3 * math.sin(T * 5) if t < 2.8 else None)
    elif s == 2:
        # the fruit stand: apples, bananas, oranges; Bunny hops in
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        market(ctx, T)
        fruit_stand(ctx, T, glow_kind="banana", gk=ramp(t, m2[2], m2[2] + 0.4))
        titles(ctx, t, [(TXT["stand_t"], ORNG, 0.0)])
        items = [(TXT["welcome"], ORNG, 0.3, s1 - 0.05)]
        cols = [RED, GOLD, ORNG]
        for j in range(3):
            items.append((TXT["fruits"][j], cols[j], m1[j] - 0.1, (m1[j + 1] - 0.05) if j < 2 else s2 - 0.05))
        items += [(TXT["comes"], PURP, s2, m2[1] - 0.05), (TXT["hop"], GREEN, m2[1], m2[2] - 0.05), (TXT["wants"], GOLD, m2[2], dur + 1)]
        pills(ctx, t, items, y=650)
        # each fruit pops up big above its crate as Matt names it
        for j, (x, kind) in enumerate(CRATES):
            k = kfrom(t, m1[j] - 0.1, 0.45) * (1 - ramp(t, (m1[j + 1] if j < 2 else s2) - 0.2, (m1[j + 1] if j < 2 else s2) + 0.2))
            pop(ctx, x, 880 + 8 * math.sin(T * 2), k, 1.7, FRUIT[kind])
            if k > 0: label_tag(ctx, x, 990, TXT["fruits"][j], cols[j], k, maxw=200)
        if t > 0.4: sparkles(ctx, T, T0 + 0.4, 560, 1100, 220, n=8, life=1.8)
        bx = lerp(1250, BX, ease(seq(t, m2[1] - 0.2, 1.8)))
        hb = abs(math.sin(seq(t, m2[1] - 0.2, 1.8) * pi * 3)) * 40 if m2[1] - 0.2 < t < m2[1] + 1.6 else 0.0
        mattw(ctx, T, t, mo, look=0.5, left=0.25 + 1.6 * ramp(t, s1, s1 + 0.3) * (1 - ramp(t, s2 - 0.3, s2)),
              wave_on=ramp(t, m2[1], m2[1] + 0.3) * (1 - ramp(t, m2[2], m2[2] + 0.3)), hop=hop_at(t, 0.4, 10, 1.0))
        if bx < 1200: bunny_t(ctx, T, x=bx, hop=hb)
    elif s in (3, 4):
        # Bunny asks with "please"; chant 1; then your turn and the banana
        market(ctx, T)
        if s == 3:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
            fruit_stand(ctx, T, glow_kind="banana", gk=0.6 + 0.4 * math.sin(T * 3))
            titles(ctx, t, [(TXT["ask_t"], PLZ, 0.0), (TXT["c1_t"], PLZ, s1)])
            pills(ctx, t, [(TXT["wants"], GOLD, 0.3, m0[1] - 0.05), (TXT["please"], PLZ, m0[1], m1[0] - 0.4)], y=650)
            bubble(ctx, 770, 1175, TXT["mayi"], kfrom(t, m0[1], 0.4) * (1 - ramp(t, m1[1] - 0.6, m1[1] - 0.3)), tail=1, tcol=PLZ)
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 770, 1175, 180, n=8, life=1.6)
            chant_board(ctx, t, T, TXT["c1"], m1[1:5], PLZ)
            mattw(ctx, T, t, mo, look=0.6, hop=beat_hop(t, m1[1:5], 8))
            bunny_t(ctx, T, hop=hop_at(t, m0[1], 10, 1.0) + beat_hop(t, m1[1:5], 10),
                    wave=(1.9 + 0.2 * math.sin(T * 3)) if m0[1] - 0.3 < t < m1[0] else None)
            if t > m1[4]: floating_hearts(ctx, T, T0 + m1[4], 560, 1150, n=5, life=2.4)
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
            give = s1 + 0.2
            fruit_stand(ctx, T, hide={"banana": 1 if t > give else 0})
            titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[3]), (TXT["hereyou"], GOLD, s1)])
            pills(ctx, t, [(TXT["yourturn"], YT, 0.3, m0[1] - 0.05), (TXT["together"], PLZ, m0[1], m0[2] - 0.05),
                           (TXT["sayplease"], PLZ, m0[2], m0[3] - 0.05), (TXT["great"], GREEN, m0[3], s1 - 0.05),
                           (TXT["hereyou"], GOLD, s1, m1[1] - 0.05), (TXT["onebanana"], GOLD, m1[1], dur + 1)], y=650)
            ck = kfrom(t, m0[1] - 0.1, 0.4) * (1 - ramp(t, s1 - 0.4, s1))
            act_cue(ctx, 560, 900, ck, T, lambda c: hands_together(c, T), PLZ)
            if t > m0[3]: sparkles(ctx, T, T0 + m0[3], 560, 900, 200, n=10, life=1.8)
            p = fly(ctx, t, give, 1.1, (CRATES[1][0], CRATE_Y - 20), PAW, lambda c: banana(c), 0.8, 0.7, 200, -0.3)
            held_fruit(ctx, "banana", 1.0 if p >= 1 else 0.0, T)
            mattw(ctx, T, t, mo, look=0.6, right=0.25 + 1.5 * ramp(t, s1 - 0.2, s1 + 0.2) * (1 - ramp(t, give + 1.2, give + 1.6)),
                  hop=hop_at(t, m0[3], 10, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, m0[3], 12, 1.0) + hop_at(t, give + 1.1, 12, 1.0))
            held_fruit(ctx, "banana", 1.0 if p >= 1 else 0.0, T)
    elif s in (5, 6):
        # thank you: chant 2, then clap
        market(ctx, T)
        fruit_stand(ctx, T, hide={"banana": 1})
        if s == 5:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
            titles(ctx, t, [(TXT["smiles"], THX, 0.0), (TXT["c2_t"], THX, s1)])
            pills(ctx, t, [(TXT["smiles"], THX, 0.3, m0[1] - 0.05), (TXT["thankyou"], THX, m0[1], m1[0] - 0.4)], y=650)
            bubble(ctx, 770, 1175, TXT["thanksmatt"], kfrom(t, m0[1], 0.4) * (1 - ramp(t, m1[1] - 0.6, m1[1] - 0.3)), tail=1, tcol=THX)
            if t > m0[1]: floating_hearts(ctx, T, T0 + m0[1], 760, 1150, n=5, life=2.4)
            chant_board(ctx, t, T, TXT["c2"], m1[1:5], THX)
            mattw(ctx, T, t, mo, look=0.6, hop=beat_hop(t, m1[1:5], 8) + hop_at(t, m1[4] + 0.6, 12, 1.0),
                  left=0.25 + 2.0 * ramp(t, m1[4] + 0.5, m1[4] + 0.8), right=0.25 + 2.0 * ramp(t, m1[4] + 0.5, m1[4] + 0.8))
            bunny_t(ctx, T, hop=hop_at(t, m0[1], 10, 1.0) + beat_hop(t, m1[1:5], 10))
            held_fruit(ctx, "banana", 1.0, T)
            if t > m1[4] + 0.5: sparkles(ctx, T, T0 + m1[4] + 0.5, 560, 900, 260, n=10, life=1.8)
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]
            claps = [m0[2] + 0.05, m0[2] + 0.45, m0[2] + 0.85]
            titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["wonderful"], GREEN, m0[3]), (TXT["welcome2"], GOLD, s1)])
            pills(ctx, t, [(TXT["yourturn"], YT, 0.3, m0[1] - 0.05), (TXT["clap"], THX, m0[1], m0[2] - 0.05),
                           (TXT["clap3"], THX, m0[2], m0[3] - 0.05), (TXT["wonderful"], GREEN, m0[3], s1 - 0.05),
                           (TXT["welcome2"], GOLD, s1, dur + 1)], y=650)
            ck = kfrom(t, m0[1] - 0.1, 0.4) * (1 - ramp(t, s1 - 0.4, s1))
            cl = beat(t, claps, 0.35)
            act_cue(ctx, 560, 900, ck, T, lambda c: hands(c, cl), THX)
            for cm in claps:
                if cm < t < cm + 0.5: burst(ctx, 560, 900, seq(t, cm, 0.5), "#FFB347", 130)
            if t > m0[3]: sparkles(ctx, T, T0 + m0[3], 560, 900, 220, n=10, life=1.8)
            if t > s1: floating_hearts(ctx, T, T0 + s1, 420, 1150, n=5, life=2.4)
            ca = 1.2 * ramp(t, m0[1], m0[1] + 0.3) * (1 - ramp(t, m0[3] + 0.3, m0[3] + 0.6))
            mattw(ctx, T, t, mo, look=0.6, left=0.25 + ca, right=0.25 + ca, hop=beat_hop(t, claps, 8) + hop_at(t, s1, 10, 1.0))
            bunny_t(ctx, T, hop=beat_hop(t, claps, 10) + hop_at(t, m0[3], 12, 1.0))
            held_fruit(ctx, "banana", 1.0, T)
    elif s == 7:
        # chant 3: two kind words; flap like birds
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        flaps = [m1[2] + 0.05, m1[2] + 0.45, m1[2] + 0.85]
        market(ctx, T)
        fruit_stand(ctx, T, hide={"banana": 1})
        titles(ctx, t, [(TXT["c3_t"], PURP, 0.0), (TXT["yourturn"], YT, s1), (TXT["lovely"], GREEN, m1[3])])
        pills(ctx, t, [(TXT["yourturn"], YT, s1 + 0.1, m1[1] - 0.05), (TXT["flap"], BLUE, m1[1], m1[2] - 0.05),
                       (TXT["flap3"], BLUE, m1[2], m1[3] - 0.05), (TXT["lovely"], GREEN, m1[3], dur + 1)], y=650)
        chant_board(ctx, t, T, TXT["c3"], m0[1:5], PURP, until=s1)
        ck = kfrom(t, m1[1] - 0.1, 0.4)
        act_cue(ctx, 560, 900, ck, T, lambda c: bird(c, T), BLUE)
        if t > m1[3]: sparkles(ctx, T, T0 + m1[3], 560, 900, 220, n=10, life=1.8)
        # two little birds fly by on the last chant line
        if m0[4] - 0.3 < t < m0[4] + 4:
            p = seq(t, m0[4] - 0.3, 4.0)
            for j in range(2):
                draw_at(ctx, lerp(-100, 1180, p) - j * 160, 1150 - j * 60 + 30 * math.sin(T * 4 + j), lambda c: bird(c, T + j), 0.8)
        fl = ramp(t, m1[1], m1[1] + 0.3) * (1 - ramp(t, m1[3] + 0.4, m1[3] + 0.7))
        arms = 0.25 + fl * (flap_arms(t, flaps + [m1[1] + 0.5, m1[1] + 1.0]) - 0.25)
        mattw(ctx, T, t, mo, look=0.5, left=arms, right=arms, hop=beat_hop(t, m0[1:5], 8) + beat_hop(t, flaps, 8))
        bunny_t(ctx, T, hop=beat_hop(t, m0[1:5], 10) + beat_hop(t, flaps, 12),
                wave=(1.6 + 0.6 * beat(t, flaps, 0.5)) if fl > 0.5 else None)
        held_fruit(ctx, "banana", 1.0 - fl, T)
    elif s in (8, 9, 10):
        market(ctx, T)
        if s == 8:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
            fruit_stand(ctx, T, hide={"banana": 1}, glow_kind="orange", gk=ramp(t, m0[1], m0[1] + 0.4))
            titles(ctx, t, [(TXT["game_t"], PURP, 0.0)])
            pills(ctx, t, [(TXT["game_t"], PURP, 0.3, m0[1] - 0.05), (TXT["wantorange"], ORNG, m0[1], s1 - 0.05),
                           (TXT["whatsay"], BLUE, s1, m1[1] - 0.05), (TXT["yourturn"], YT, m1[1], dur + 1)], y=650)
            ok = kfrom(t, m0[1], 0.45)
            pop(ctx, 560, 880 + 8 * math.sin(T * 2), ok, 2.2, orange)
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 560, 880, 170, n=8, life=1.6)
            q_cue(ctx, 760, 1080, kfrom(t, m1[1] + 0.2, 0.4), T)
            mattw(ctx, T, t, mo, look=0.6, hop=hop_at(t, 0.4, 10, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, m0[1], 12, 1.0), wave=(1.9 + 0.2 * math.sin(T * 3)) if t > m0[1] + 0.3 else None)
        elif s == 9:
            m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
            give = s1 + 0.2
            fruit_stand(ctx, T, hide={"banana": 1, "orange": 1 if t > give else 0})
            titles(ctx, t, [(TXT["game_t"], PURP, 0.0), (TXT["please"], PLZ, m0[1])])
            pills(ctx, t, [(TXT["letssee"], PURP, 0.2, m0[1] - 0.05), (TXT["please"], PLZ, m0[1], s1 - 0.05),
                           (TXT["bigorange"], ORNG, s1, s2 - 0.05), (TXT["gets"], ORNG, s2, m2[1] - 0.05),
                           (TXT["saynow"], BLUE, m2[1], m2[2] - 0.05), (TXT["yourturn"], YT, m2[2], dur + 1)], y=650)
            bubble(ctx, 770, 1175, TXT["please"], kfrom(t, m0[1], 0.4) * (1 - ramp(t, s1 - 0.3, s1)), tail=1, tcol=PLZ)
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 770, 1175, 170, n=8, life=1.6)
            p = fly(ctx, t, give, 1.1, (CRATES[2][0], CRATE_Y - 20), PAW, orange, 0.9, 0.78, 200)
            held_fruit(ctx, "orange", 0.0, T)
            q_cue(ctx, 560, 880, kfrom(t, m2[2] + 0.2, 0.4), T)
            mattw(ctx, T, t, mo, look=0.6, right=0.25 + 1.5 * ramp(t, s1 - 0.2, s1 + 0.2) * (1 - ramp(t, give + 1.2, give + 1.6)),
                  hop=hop_at(t, m0[1], 10, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, m0[1], 10, 1.0) + hop_at(t, give + 1.1, 12, 1.0))
            held_fruit(ctx, "orange", 1.0 if p >= 1 else 0.0, T)
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]; m3 = marks(sc, 3)
            fruit_stand(ctx, T, hide={"banana": 1, "orange": 1})
            titles(ctx, t, [(TXT["game_t"], PURP, 0.0), (TXT["thankyou"], THX, m0[1]), (TXT["c4_t"], BLUE, s2), (TXT["yourturn"], YT, s3)])
            pills(ctx, t, [(TXT["letssee"], PURP, 0.2, m0[1] - 0.05), (TXT["thankyou"], THX, m0[1], s1 - 0.05),
                           (TXT["welcome2"], GOLD, s1, m2[1] - 0.4), (TXT["yourturn"], YT, s3, m3[1] - 0.05),
                           (TXT["wave"], ORNG, m3[1], m3[2] - 0.05), (TXT["smile"], PINK, m3[2], dur + 1)], y=650)
            bubble(ctx, 770, 1175, TXT["thankyou"], kfrom(t, m0[1], 0.4) * (1 - ramp(t, s2 - 0.3, s2)), tail=1, tcol=THX)
            if t > m0[1]: floating_hearts(ctx, T, T0 + m0[1], 560, 1150, n=6, life=2.4)
            chant_board(ctx, t, T, TXT["c4"], m2[1:5], BLUE, until=s3)
            wk = kfrom(t, m3[1] - 0.1, 0.4)
            act_cue(ctx, 560, 900, wk, T, lambda c: wave_hand(c, T), ORNG)
            if t > m3[2]:
                sparkles(ctx, T, T0 + m3[2], 560, 900, 220, n=10, life=2.0)
                floating_hearts(ctx, T, T0 + m3[2] + 0.3, 560, 1200, n=6, life=2.4)
            mattw(ctx, T, t, mo, look=0.6, wave_on=ramp(t, m3[1] - 0.2, m3[1] + 0.2),
                  hop=hop_at(t, m0[1], 10, 1.0) + beat_hop(t, m2[1:5], 10))
            bunny_t(ctx, T, hop=beat_hop(t, m2[1:5], 10) + hop_at(t, m3[2], 12, 1.2),
                    wave=(2.2 + 0.3 * math.sin(T * 5)) if t > m3[1] else None)
            held_fruit(ctx, "orange", 1.0 - ramp(t, m3[1] - 0.3, m3[1]), T)
    elif s == 11:
        # recap: two big word cards, one by one
        m0 = marks(sc, 0); s1 = L[1]["start"]
        market(ctx, T)
        fruit_stand(ctx, T, hide={"banana": 1, "orange": 1})
        title(ctx, TXT["rem_t"], t, PINK)
        cards = [(400, TXT["rem"][0], PLZ, hands_together, m0[1], m0[2]), (780, TXT["rem"][1], THX, heart_icon, m0[3], m0[4])]
        for j, (x, w, col, ic, ta, tb) in enumerate(cards):
            k = kfrom(t, ta - 0.1, 0.45)
            if k <= 0: continue
            lit = beat(t, [ta + 0.2], 0.9) + 0.3 * ramp(t, s1, s1 + 0.4)
            y = 885 + 6 * math.sin(T * 2 + j)
            if lit > 0: glow(ctx, x, y, 230, min(1, lit), T, "#FFF2B8")
            pop(ctx, x, y, k, 0.85, lambda c, w=w, col=col, ic=ic: word_card(c, T, w, col, ic))
            label_tag(ctx, x, y + 195, TXT["rem_sub"][j], col, kfrom(t, tb - 0.1, 0.4), maxw=300, size=44)
        items = [(TXT["rem_t"], PINK, 0.3, m0[1] - 0.15), (TXT["rem"][0], PLZ, m0[1] - 0.1, m0[3] - 0.05),
                 (TXT["rem"][1], THX, m0[3] - 0.1, s1 - 0.05), (TXT["smilefr"], GREEN, s1, dur + 1)]
        pills(ctx, t, items, y=650)
        if t > s1: floating_hearts(ctx, T, T0 + s1, 560, 1250, n=5, life=2.4)
        mattw(ctx, T, t, mo, look=0.4, left=0.25 + 1.9 * ramp(t, s1, s1 + 0.3), right=0.25 + 1.9 * ramp(t, s1, s1 + 0.3),
              hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, [m0[1], m0[3]], 10))
        bunny_t(ctx, T, hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, [m0[1], m0[3]], 10))
    else:
        # goodbye: balloons float up from the fruit stand
        m0 = marks(sc, 0); s1 = L[1]["start"]
        market(ctx, T)
        BCOL = ["#FF8FA8", "#FFD43B", "#69DB7C", "#4DABF7", "#B197FC", "#FFA94D"]
        for j in range(6):
            p = seq(t, 0.3 + j * 0.25, 9.0)
            if p <= 0: continue
            x = 360 + j * 75 + 40 * math.sin(T * 0.8 + j)
            y = lerp(1150, 920 - (j % 3) * 60, ease_out(min(1, p * 2.2)))
            draw_at(ctx, x, y, lambda c, j=j: balloon(c, BCOL[j], T, j), 0.9)
        fruit_stand(ctx, T, hide={"banana": 1, "orange": 1})
        title(ctx, TXT["bye_t"], t, PINK)
        pills(ctx, t, [(TXT["balloons"], PURP, 0.3, m0[1] - 0.05), (TXT["bye"], PINK, m0[1], dur + 1)], y=650)
        if t > 1.2: sparkles(ctx, T, T0 + 1.2, 560, 900, 300, n=10, life=2.4)
        floating_hearts(ctx, T, T0 + s1, 560, 1150, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 560, 1150, n=6, life=3.0)
        mattw(ctx, T, t, mo, wave_on=ramp(t, m0[1] - 0.3, m0[1]), look=0.4, hop=hop_at(t, 0.6, 10, 1.0))
        bunny_t(ctx, T, wave=(2.2 + 0.3 * math.sin(T * 5)) if t > m0[1] - 0.3 else None, hop=hop_at(t, 0.6, 12, 1.0))
