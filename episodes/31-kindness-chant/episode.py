"""Episode 31: Be Kind with Matt — an original kindness chant with actions.
On a rainy street of little colorful houses, Matt opens his big rainbow umbrella.
Bunny has no umbrella, so Chant 1 (share): Matt shares it — hold out your hands and
share. The rain stops and the sun comes out. Bunny's apple basket tips over, so Chant 2
(help): they pick the apples up, one, two, three — clap, clap, clap. Bunny gives Matt a
flower, so Chant 3 (kind words): please and thank you — hand on your heart. A little
game with a red crayon: what can Matt say? (Please! ... Thank you!). Then all the
chants together with a big self-hug, a recap of share / help / kind words, and a
rainbow over the puddles to say goodbye."""
from lib import *
import lib as _lib

TITLE = "Be Kind with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Your-turn questions in the crayon game end a scene and the answer opens the next
# one ("Let's see..."), so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn|to be kind,|with a chant!"),
    (1, N, "Let's chant and move together!"),
    (2, N, "It's a rainy day.|Drip, drop!"),
    (2, M, "I have a big umbrella!"),
    (2, N, "Oh! Bunny has no umbrella.|Drip, drop on her ears!"),
    (2, N, "Three ways to be kind:|share,|help,|and kind words!"),
    (3, M, "Come under, Bunny!|There is room for two!"),
    (3, N, "Chant number one!|Share, share,|I like to share,|one for you,|and one for me!"),
    (4, N, "Your turn!|Hold out your hands...|and share!|Great job!"),
    (4, N, "Look! The rain stops.|Here comes the sun!"),
    (5, N, "Oops! Bunny's basket tipped over.|The apples rolled away."),
    (5, M, "Don't worry, Bunny.|I can help!"),
    (5, N, "Chant number two!|Help, help,|I can help,|pick them up,|one, two, three!"),
    (6, N, "Your turn!|Clap your hands...|clap, clap, clap!|Wonderful!"),
    (6, M, "Thank you, Bunny!|You are my friend!"),
    (7, N, "Chant number three!|Please and thank you,|hello, my friend!|Kind words, kind words,|again and again!"),
    (7, N, "Your turn!|Hand on your heart...|and say thank you!|Lovely!"),
    (8, N, "Let's play a game!|Matt would like the red crayon."),
    (8, N, "What can Matt say?|Your turn!"),
    (9, N, "Let's see...|Please!"),
    (9, M, "May I have the red crayon, please?"),
    (9, N, "Bunny gives it to Matt.|What does Matt say now?|Your turn!"),
    (10, N, "Let's see...|Thank you!"),
    (10, M, "Thank you, Bunny!"),
    (10, N, "All together now!|Share and help,|and kind words, too,|that's how we're kind,|me and you!"),
    (10, N, "Your turn!|Give yourself...|a big hug!"),
    (11, N, "Let's remember!|Share.|Help.|Kind words."),
    (11, M, "Being kind feels good!"),
    (12, N, "Look! A rainbow!|Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Let's Be Kind!", hook="How can we be kind?", kind="Be kind!", chant="Chant and move!",
    rain_t="A Rainy Day", rainy="It's raining!", drip="Drip, drop!", umbrella="A big umbrella!",
    noumb="Bunny has no umbrella", ears="Drip, drop!",
    three_t="3 Ways to Be Kind", ways=["Share", "Help", "Kind words"],
    c1_t="Chant 1: Share", c2_t="Chant 2: Help", c3_t="Chant 3: Kind Words", c4_t="All Together!",
    c1=["Share, share,", "I like to share,", "one for you,", "and one for me!"],
    room="Room for two!",
    yourturn="Your Turn!", handsout="Hold out your hands...", share="Share!", great="Great job!", great_t="Great Job!",
    sun_t="Here Comes the Sun!", stops="The rain stops!", sun="Hello, sun!",
    oops_t="Oops!", tipped="The basket tipped over", rolled="The apples rolled away",
    worry="Don't worry, Bunny!", ican="I can help!",
    c2=["Help, help,", "I can help,", "pick them up,", "one, two, three!"],
    clap="Clap your hands...", clap3="Clap, clap, clap!", wonderful="Wonderful!",
    gift="A pretty flower!", thanks="Thank you, Bunny!", friend="You are my friend!",
    c3=["Please and thank you,", "hello, my friend!", "Kind words, kind words,", "again and again!"],
    heart="Hand on your heart...", saythanks="Say thank you!", lovely="Lovely!",
    game_t="Let's Play!", wants="Matt wants the red crayon", whatsay="What can Matt say?",
    letssee="Let's see...", please="Please!", mayi="May I, please?", gives="Bunny gives it to Matt",
    saynow="What does Matt say now?", thankyou="Thank you!",
    c4=["Share and help,", "and kind words, too,", "that's how we're kind,", "me and you!"],
    hug="Give yourself...", bighug="A big hug!",
    rem_t="Let's Remember!", rem=["Share", "Help", "Kind words"], feels="Being kind feels good!",
    bye_t="Bye-Bye, Friends!", rainbow="A rainbow!", bye="Bye-bye, friends!",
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


def chant_board(ctx, t, T, lines, ms, col, y0=722, dy=86, size=64, until=1e9, cx=540, w=720):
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


# ---------------- colors and layout ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, TEAL, BROWN, PURP, CORAL, RED = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                                  "#E89A12", "#1E9AA0", "#9A5B2E", "#8A5CC8", "#E0606E", "#E0483F")
MX, MS = 170, 0.7
BX, BS = 870, 0.5
UMB = ["#FF6B6B", "#FFA94D", "#FFD43B", "#69DB7C", "#4DABF7", "#B197FC"]
WAYCOL = [ORNG, GREEN, PINK]
R_UP = 2.55            # Matt's right arm holding the umbrella up
BUNDER = 432           # Bunny's spot under the umbrella

def mattw(ctx, T, t, mo, x=None, s=None, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def matt_hand(x, right, hop=0.0, s=MS):
    ex = 78 + math.sin(right) * 150; ey = -310 + math.cos(right) * 150
    return x + ex * s, GROUND - hop + ey * s

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None):
    bunny(ctx, x, GROUND, s, T, wave=wave, hop=hop, flip=True)

# ---------------- the street (rainy, then sunny) ----------------
_rng = np.random.default_rng(31)
FLW = [(float(x), float(y), int(c)) for x, y, c in zip(_rng.uniform(30, 1050, 20), _rng.uniform(1600, 1880, 20), _rng.integers(0, 4, 20))]
FLOWCOL = ["#FF8FB1", "#FFD54A", "#B58CFF", "#FF9F5A"]
RAIN = [(float(x), float(y), float(v)) for x, y, v in zip(_rng.uniform(-100, 1180, 90), _rng.uniform(0, 1900, 90), _rng.uniform(0.8, 1.2, 90))]
HOUSES = [(-20, 230, 250, "#F6C1C9", "#D9677A"), (205, 210, 205, "#FFE3A3", "#E39B3B"), (410, 240, 265, "#BFE3F7", "#4E8FC9"),
          (645, 210, 215, "#D4EDC4", "#5BA55A"), (850, 250, 240, "#E3D4F7", "#8A6CC8")]
PUDDLES = [(560, 1445, 120, 20), (300, 1640, 105, 20), (800, 1620, 130, 24)]

def mixc(a, b, p):
    ca, cb = hexc(a), hexc(b)
    return tuple(ca[i] + (cb[i] - ca[i]) * p for i in range(3))

def rainbow(ctx, k, cx=540, cy=1335, r0=560, alpha=0.85):
    if k <= 0: return
    cols = ["#FF6B6B", "#FFA94D", "#FFD43B", "#69DB7C", "#4DABF7", "#748FFC", "#B197FC"]
    for i, col in enumerate(cols):
        ctx.new_path(); ctx.arc(cx, cy, r0 - i * 32, pi, pi + pi * ease(k))
        ctx.set_source_rgba(*hexc(col, alpha)); ctx.set_line_width(33); ctx.stroke()

def street(ctx, T, rain=1.0, sun=0.0, shelter=None, rbow=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1350)
    g.add_color_stop_rgb(0, *mixc("#9FB7D0", "#AEDCFA", sun)); g.add_color_stop_rgb(1, *mixc("#E2E9F0", "#FFF4DE", sun))
    ctx.set_source(g); ctx.paint()
    if sun > 0:
        for r, a in ((125, 0.12), (95, 0.2)):
            ctx.new_path(); ctx.arc(975, 470, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a * sun)); ctx.fill()
        ctx.new_path(); ctx.arc(975, 470, 66, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A", sun)); ctx.fill()
    cc = mixc("#EEF2F6", "#FFFFFF", sun)
    for x0, y, s, sp in ((100, 380, 1.0, 6), (560, 300, 0.85, 4), (900, 470, 0.9, 5), (330, 640, 0.7, 7)):
        x = (x0 + T * sp) % 1500 - 200
        ctx.set_source_rgba(cc[0], cc[1], cc[2], 0.95)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    rainbow(ctx, rbow)
    # little houses with warm windows
    for x, w, h, wall, roof in HOUSES:
        base = 1340
        rrect(ctx, x, base - h, w, h + 20, 10); fs(ctx, wall, lw=4)
        ctx.new_path(); ctx.move_to(x - 22, base - h + 6); ctx.line_to(x + w / 2, base - h - 95); ctx.line_to(x + w + 22, base - h + 6); ctx.close_path()
        fs(ctx, roof, lw=4)
        for wx in (x + w * 0.22, x + w * 0.6):
            rrect(ctx, wx, base - h + 50, w * 0.2, w * 0.2, 8); fs(ctx, "#FFE7A0" if sun < 0.5 else "#DFF3FF", lw=3)
        rrect(ctx, x + w * 0.4, base - 95, w * 0.2, 95, 12); fs(ctx, roof, lw=3)
    # sidewalk and grass
    ctx.rectangle(0, 1335, W, 80); ctx.set_source_rgba(*hexc("#D8D2CB")); ctx.fill()
    for i in range(9):
        ctx.new_path(); ctx.move_to(i * 130, 1338); ctx.line_to(i * 130 - 20, 1412)
        ctx.set_source_rgba(*hexc("#BDB5AC")); ctx.set_line_width(4); ctx.stroke()
    ctx.new_path(); ctx.move_to(0, 1405); ctx.curve_to(300, 1390, 700, 1398, 1080, 1410)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#86CC74")); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1560); ctx.curve_to(350, 1535, 700, 1548, 1080, 1570)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#78C066")); ctx.fill()
    for i, (x, y, c) in enumerate(FLW):
        sway = math.sin(T * 1.2 + i) * 2
        for k in range(5):
            a = k * 2 * pi / 5 + i
            ctx.new_path(); ctx.arc(x + sway + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(FLOWCOL[c])); ctx.fill()
        ctx.new_path(); ctx.arc(x + sway, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
    # puddles (they shine in the sun, ripple in the rain)
    for j, (x, y, rx, ry) in enumerate(PUDDLES):
        ellipse(ctx, x, y, rx, ry); ctx.set_source_rgba(*hexc("#8EC9EC")); ctx.fill()
        ellipse(ctx, x - rx * 0.25, y - ry * 0.25, rx * 0.45, ry * 0.3); ctx.set_source_rgba(1, 1, 1, 0.45 + 0.3 * sun); ctx.fill()
        if rain > 0:
            for i in range(2):
                p = (T * 0.9 + i * 0.5 + j * 0.31) % 1.0
                ellipse(ctx, x + (i * 2 - 1) * rx * 0.35, y, rx * 0.15 + rx * 0.4 * p, ry * 0.2 + ry * 0.6 * p)
                ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - p) * rain); ctx.set_line_width(3); ctx.stroke()

def rainfall(ctx, T, rain, shelter=None):
    """soft slanted rain streaks; none under the umbrella (shelter = (x, rim_y, half_width))"""
    if rain <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(5)
    for i, (x0, y0, v) in enumerate(RAIN):
        y = (y0 + T * 820 * v) % 1950 - 50
        x = x0 - (y - y0) * 0.12
        x = (x + 100) % 1280 - 100
        if y > 1520 + (i % 5) * 20: continue
        if shelter is not None:
            sx, sy, sw = shelter
            if abs(x - sx) < sw + 10 and y > sy - 160: continue
        ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x - 6, y + 46)
        ctx.set_source_rgba(*hexc("#7FB3DE", 0.75 * rain)); ctx.stroke()

# ---------------- props ----------------
def umbrella(c, T, open_=1.0, R=250, L=260):
    """big rainbow umbrella; origin = middle of the rim; handle hangs down to y = L"""
    ry = 165
    c.save()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, -ry); c.line_to(0, L); c.set_source_rgba(*hexc("#6B4A3A")); c.set_line_width(14); c.stroke()
    c.new_path(); c.arc_negative(-24, L, 24, 0, pi); c.set_line_width(14); c.stroke()
    rx = R * (0.3 + 0.7 * ease_out(open_))
    def canopy():
        c.new_path()
        c.save(); c.scale(rx, ry); c.arc(0, 0, 1, pi, 2 * pi); c.restore()
        wv = 2 * rx / 6
        for i in range(5, -1, -1):
            xc = -rx + wv * (i + 0.5)
            c.save(); c.translate(xc, 0); c.scale(wv / 2, 0.22 * wv / 2); c.arc_negative(0, 0, 1, 0, pi); c.restore()
        c.close_path()
    canopy(); c.save(); c.clip()
    wv = 2 * rx / 6
    for i in range(6):
        c.new_path(); c.move_to(0, -ry - 10); c.line_to(-rx + wv * i, 30); c.line_to(-rx + wv * (i + 1), 30); c.close_path()
        c.set_source_rgba(*hexc(UMB[i])); c.fill()
    ellipse(c, -rx * 0.35, -ry * 0.62, rx * 0.22, ry * 0.12, -0.5); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    c.restore()
    canopy(); c.set_source_rgba(*hexc("#4A3B35", 0.55)); c.set_line_width(6); c.stroke()
    c.new_path(); c.arc(0, -ry - 12, 14, 0, 2 * pi); fs(c, "#6B4A3A", lw=3)
    c.restore()

def apple(c, col="#E8504A"):
    c.new_path(); c.move_to(0, -28); c.curve_to(4, -44, 10, -50, 14, -54); c.set_source_rgba(*hexc("#7A5236")); c.set_line_width(7)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ellipse(c, 24, -44, 18, 9, -0.5); c.set_source_rgba(*hexc("#5DB34B")); c.fill()
    c.new_path(); c.arc(-15, 0, 30, 0, 2 * pi); c.arc(15, 0, 30, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill()
    ellipse(c, 0, 4, 44, 32); c.set_source_rgba(*hexc(col)); c.fill()
    c.new_path(); c.arc(-20, -10, 9, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.55); c.fill()

def basket(c, n_apples=0):
    """woven basket, origin at the bottom center, about 150 px tall"""
    for j in range(n_apples):
        draw_at(c, -50 + j * 50, -118 - (j % 2) * 10, apple, 0.85)
    c.new_path(); c.arc(0, -110, 95, pi * 1.05, pi * 1.95); c.set_source_rgba(*hexc("#9A6B45")); c.set_line_width(12); c.stroke()
    c.new_path(); c.move_to(-110, -115); c.line_to(110, -115); c.line_to(85, 0); c.line_to(-85, 0); c.close_path()
    fs(c, "#D9A25E", "#7A5236", lw=6)
    c.save(); c.new_path(); c.move_to(-110, -115); c.line_to(110, -115); c.line_to(85, 0); c.line_to(-85, 0); c.close_path(); c.clip()
    c.set_source_rgba(*hexc("#B9834A")); c.set_line_width(5)
    for y in (-85, -55, -25):
        c.new_path(); c.move_to(-120, y); c.line_to(120, y); c.stroke()
    for x in range(-100, 120, 34):
        c.new_path(); c.move_to(x, -115); c.line_to(x * 0.8, 0); c.stroke()
    c.restore()
    rrect(c, -118, -128, 236, 22, 10); fs(c, "#C98C4A", "#7A5236", lw=5)

def crayon(c, col="#E8504A"):
    """a big crayon lying sideways, about 260 px long"""
    rrect(c, -120, -28, 200, 56, 14); fs(c, col, lw=5)
    c.new_path(); c.move_to(78, -26); c.line_to(135, 0); c.line_to(78, 26); c.close_path(); fs(c, "#F4D7B0", lw=4)
    c.new_path(); c.move_to(118, -8); c.line_to(135, 0); c.line_to(118, 8); c.close_path(); c.set_source_rgba(*hexc(col)); c.fill()
    for x in (-85, 40):
        c.rectangle(x, -28, 14, 56); c.set_source_rgba(0, 0, 0, 0.15); c.fill()
    ellipse(c, -30, -12, 50, 6); c.set_source_rgba(1, 1, 1, 0.4); c.fill()

def crayon_box(c):
    cols = ["#4DABF7", "#69DB7C", "#FFD43B", "#B197FC"]
    for i, col in enumerate(cols):
        c.save(); c.translate(-60 + i * 40, -150); c.rotate(-pi / 2 + (i - 1.5) * 0.08)
        rrect(c, -10, -18, 110, 36, 10); c.set_source_rgba(*hexc(col)); c.fill()
        c.new_path(); c.move_to(-10, -16); c.line_to(-40, 0); c.line_to(-10, 16); c.close_path(); c.set_source_rgba(*hexc("#F4D7B0")); c.fill()
        c.restore()
    rrect(c, -100, -150, 200, 150, 16); fs(c, "#FFB347", "#9A5B2E", lw=6)
    star(c, 0, -78, 38); fs(c, "#FFFFFF", "#9A5B2E", lw=3)

def gift_flower(c, T=0.0):
    c.new_path(); c.move_to(0, 90); c.line_to(0, -40); c.set_source_rgba(*hexc("#4E9F3D")); c.set_line_width(10); c.stroke()
    ellipse(c, 22, 30, 26, 11, 0.5); c.set_source_rgba(*hexc("#5DB34B")); c.fill()
    for k in range(6):
        a = k * pi / 3 + 0.2
        c.new_path(); c.arc(34 * math.cos(a), -40 + 34 * math.sin(a), 24, 0, 2 * pi); fs(c, "#FF8FB1", lw=3)
    c.new_path(); c.arc(0, -40, 20, 0, 2 * pi); fs(c, "#F7B733", lw=3)

def speech_heart(c, T=0.0, col=PINK):
    rrect(c, -95, -75, 190, 130, 50)
    c.move_to(-40, 50); c.line_to(-62, 95); c.line_to(-5, 52); c.close_path()
    fs(c, "#FFFFFF", col, lw=8)
    heart(c, 0, -12, 40 + 3 * math.sin(T * 4)); c.set_source_rgba(*hexc("#FF7A9A")); c.fill()

def open_hands(c, T=0.0):
    """two open palms offering, with a little heart above"""
    for sgn in (-1, 1):
        c.save(); c.translate(sgn * 42, 20); c.rotate(sgn * 0.35)
        ellipse(c, 0, 0, 46, 30); fs(c, "#E2B08C", "#7A5236", lw=5)
        ellipse(c, sgn * 36, -22, 14, 22, sgn * 0.6); fs(c, "#E2B08C", "#7A5236", lw=4)
        c.restore()
    heart(c, 0, -60, 30 + 3 * math.sin(T * 5)); c.set_source_rgba(*hexc("#FF7A9A")); c.fill()

def heart_hand(c, T=0.0):
    heart(c, 0, 0, 62 + 4 * math.sin(T * 5)); c.set_source_rgba(*hexc("#FF7A9A")); c.fill()
    c.save(); c.translate(30, 26); c.rotate(-0.5)
    rrect(c, -30, -46, 60, 92, 28); fs(c, "#E2B08C", "#7A5236", lw=5)
    c.restore()

def hug_icon(c, T=0.0):
    heart(c, 0, -8, 52 + 4 * math.sin(T * 5)); c.set_source_rgba(*hexc("#FF7A9A")); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(*hexc("#E2B08C")); c.set_line_width(22)
    c.new_path(); c.arc(0, -4, 78, pi * 0.62, pi * 1.12); c.stroke()
    c.new_path(); c.arc_negative(0, -4, 78, pi * 0.38, -pi * 0.12); c.stroke()
    for a in (pi * 1.12, -pi * 0.12):
        c.new_path(); c.arc(78 * math.cos(a), -4 + 78 * math.sin(a), 17, 0, 2 * pi); fs(c, "#E2B08C", "#7A5236", lw=4)

def icon_share(c, T=0.0):
    draw_at(c, 0, 30, lambda cc: umbrella(cc, T, 1.0, 250, 200), 0.38)
def icon_help(c, T=0.0):
    draw_at(c, 0, 70, lambda cc: basket(cc, 3), 0.62)
def icon_words(c, T=0.0):
    draw_at(c, 0, 10, lambda cc: speech_heart(cc, T), 0.8)
WAY_ICONS = [icon_share, icon_help, icon_words]

def matt_umb(ctx, T, t, mo, open_=1.0, alpha=1.0, us=0.9, left=0.25, right=R_UP, hop=0.0, look=0.0, wave_on=0.0):
    """Matt holding his rainbow umbrella up in his right hand; returns the rain shelter"""
    hx, hy = matt_hand(MX, right, hop)
    ox, oy = hx, hy - 255 * us
    if alpha > 0:
        draw_at(ctx, ox, oy, lambda c: umbrella(c, T, open_, 250, 255), us, alpha)
    mattw(ctx, T, t, mo, left=left, right=right, hop=hop, look=look, wave_on=wave_on)
    return (ox, oy, 250 * us * (0.3 + 0.7 * open_)) if alpha > 0.5 else None

def ear_drops(ctx, T, x, k):
    if k <= 0: return
    for i, dx in enumerate((-22, 22)):
        p = (T * 1.3 + i * 0.5) % 1.0
        dropl(ctx, x + dx + (i * 2 - 1) * 6, 1220 - 40 + p * 90, 13, k * (1 - p))


def three_ways(ctx, t, T, ms, until=1e9, y=850, xs=(578, 755, 932), r=84):
    for j in range(3):
        k = kfrom(t, ms[j] - 0.1, 0.45) * (1 - ramp(t, until - 0.3, until))
        if k <= 0: continue
        lit = beat(t, [ms[j] + 0.2], 0.9)
        x = xs[j]; yy = y + 5 * math.sin(T * 2 + j)
        if lit > 0: glow(ctx, x, yy, r * 1.3, lit, T, "#FFF2B8")
        pop(ctx, x, yy, k, r / 150 * (1 + 0.05 * lit), lambda c, j=j: icon_card(c, WAY_ICONS[j], WAYCOL[j], T, 150, lit))
        label_tag(ctx, x, yy + r + 36, TXT["ways"][j], WAYCOL[j], k, maxw=168, size=40)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big rainbow umbrella pops open in the rain
        m1 = marks(sc, 1); s2 = L[2]["start"]
        op = ease_out(seq(t, 0.05, 0.7))
        sh = (540, 1010 - 0, 300 * (0.3 + 0.7 * op))
        street(ctx, T, rain=1.0)
        glow(ctx, 540, 870, 330, 0.8 * kfrom(t, 0.0, 0.4), T, "#FFF2B8")
        rainfall(ctx, T, 1.0, sh)
        draw_at(ctx, 540, 1010, lambda c: umbrella(c, T, op, 250, 255), 1.2 * (0.6 + 0.4 * kfrom(t, 0.0, 0.4)), 1.0, 0.05 * math.sin(T * 2))
        if t > 0.6: sparkles(ctx, T, T0 + 0.6, 540, 830, 260, n=8, life=1.8)
        if t > m1[1]: floating_hearts(ctx, T, T0 + m1[1], 540, 1000, n=6, life=2.4)
        title(ctx, TXT["title"], t, PINK)
        pills(ctx, t, [(TXT["hook"], BLUE, 0.15, m1[1] - 0.05), (TXT["kind"], PINK, m1[1], s2 - 0.05),
                       (TXT["chant"], ORNG, s2, dur + 1)], y=650)
        mattw(ctx, T, t, mo, wave_on=(1.0 - ramp(t, L[1]["start"] + 0.5, L[1]["start"] + 1.0)), look=0.4,
              hop=hop_at(t, m1[1], 10, 1.0) + beat_hop(t, [s2 + 0.3, s2 + 0.8, s2 + 1.3], 10))
        bunny_t(ctx, T, hop=hop_at(t, 0.8, 14, 1.2) + beat_hop(t, [s2 + 0.5, s2 + 1.0, s2 + 1.5], 10),
                wave=2.2 + 0.3 * math.sin(T * 5) if t < 2.8 else None)
        ear_drops(ctx, T, BX, 0.8)
    elif s == 2:
        # a rainy day: Matt has a big umbrella, Bunny has none; three ways to be kind
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]; m3 = marks(sc, 3)
        street(ctx, T, rain=1.0)
        titles(ctx, t, [(TXT["rain_t"], BLUE, 0.0), (TXT["three_t"], PINK, s3)])
        pills(ctx, t, [(TXT["rainy"], BLUE, 0.3, m0[1] - 0.05), (TXT["drip"], TEAL, m0[1], s1 - 0.05),
                       (TXT["umbrella"], ORNG, s1, s2 - 0.05), (TXT["noumb"], PURP, s2, m2[1] - 0.05),
                       (TXT["ears"], TEAL, m2[1], s3 - 0.05), (TXT["three_t"], PINK, s3, dur + 1)], y=650)
        # big drops splash into the puddle on each drip, drop
        for j, tm in enumerate([m0[1], m0[1] + 0.5, m0[1] + 1.0]):
            if tm - 0.4 < t < tm + 0.6:
                p = seq(t, tm - 0.4, 0.4)
                if p < 1: dropl(ctx, 560 + (j % 2) * 40 - 20, lerp(1150, 1430, ease(p)), 22, 1.0)
                else: burst(ctx, 560, 1440, seq(t, tm, 0.6), "#7FB3DE", 60)
        if t > s1: sparkles(ctx, T, T0 + s1 + 0.2, 280, 880, 200, n=8, life=1.6)
        bk = ramp(t, s2, s2 + 0.4) * (1 - ramp(t, s3, s3 + 0.4))
        if bk > 0: glow(ctx, BX, 1330, 170, bk, T, "#DDEBFF")
        three_ways(ctx, t, T, m3[1:4])
        shel = matt_umb(ctx, T, t, mo, look=0.4, hop=hop_at(t, s1, 12, 1.2), left=0.25 + 1.5 * ramp(t, s1, s1 + 0.3) * (1 - ramp(t, s2, s2 + 0.3)))
        rainfall(ctx, T, 1.0, shel)
        bunny_t(ctx, T, hop=hop_at(t, m2[1], 8, 1.0) + beat_hop(t, m3[1:4], 10))
        ear_drops(ctx, T, BX, 1.0)
    elif s == 3:
        # Matt shares his umbrella; chant 1
        s0 = L[0]["start"]; m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        street(ctx, T, rain=1.0)
        titles(ctx, t, [(TXT["c1_t"], ORNG, 0.0)])
        pills(ctx, t, [(TXT["share"], ORNG, 0.3, m0[1] - 0.05), (TXT["room"], GREEN, m0[1], m1[0] - 0.4)], y=650)
        chant_board(ctx, t, T, TXT["c1"], m1[1:5], ORNG, cx=730, w=460, size=54, dy=84, y0=740)
        bx = lerp(BX, BUNDER, ease(seq(t, m0[0] + 0.6, 1.4)))
        hopb = abs(math.sin(seq(t, m0[0] + 0.6, 1.4) * pi * 3)) * 26 if m0[0] + 0.6 < t < m0[0] + 2.0 else 0.0
        shel = matt_umb(ctx, T, t, mo, look=0.6, left=0.25 + 1.3 * ramp(t, s0, s0 + 0.3) * (1 - ramp(t, m0[1] + 0.8, m0[1] + 1.1)),
                        hop=beat_hop(t, m1[1:5], 8))
        rainfall(ctx, T, 1.0, shel)
        bunny_t(ctx, T, x=bx, hop=hopb + beat_hop(t, m1[1:5], 10))
        ear_drops(ctx, T, bx, 1 - ramp(t, m0[0] + 1.0, m0[0] + 1.6))
        if t > m0[1]: floating_hearts(ctx, T, T0 + m0[1] + 0.3, 300, 1050, n=5, life=2.4)
        if t > m1[4]: floating_hearts(ctx, T, T0 + m1[4], 300, 1050, n=5, life=2.4)
    elif s == 4:
        # your turn: hold out your hands and share; the rain stops, the sun comes out
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        rain = 1 - ramp(t, m1[0] + 0.3, m1[1])
        sun = ramp(t, m1[1] - 0.3, m1[1] + 0.8)
        street(ctx, T, rain=rain, sun=sun)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[3]), (TXT["sun_t"], GOLD, s1)])
        pills(ctx, t, [(TXT["yourturn"], YT, 0.3, m0[1] - 0.05), (TXT["handsout"], ORNG, m0[1], m0[2] - 0.05),
                       (TXT["share"], ORNG, m0[2], m0[3] - 0.05), (TXT["great"], PINK, m0[3], s1 - 0.05),
                       (TXT["stops"], BLUE, s1, m1[1] - 0.05), (TXT["sun"], GOLD, m1[1], dur + 1)], y=650)
        hk = kfrom(t, m0[1] - 0.2, 0.4) * (1 - ramp(t, m0[3] - 0.1, m0[3] + 0.2))
        act_cue(ctx, 740, 960, hk, T, lambda c: open_hands(c, T), ORNG)
        if t > m0[3]: sparkles(ctx, T, T0 + m0[3], 740, 960, 200, n=10, life=2.0)
        if t > m1[1]: sparkles(ctx, T, T0 + m1[1], 975, 470, 140, n=8, life=2.0)
        close = ramp(t, m1[1] + 0.2, m1[1] + 1.0)
        armout = beat(t, [m0[1]], 2.2)
        shel = matt_umb(ctx, T, t, mo, open_=1 - close, alpha=1 - ramp(t, m1[1] + 0.6, m1[1] + 1.2), look=0.6,
                        left=0.25 + 1.3 * armout, right=lerp(R_UP, 0.25, close), hop=hop_at(t, m0[3], 12, 1.2) + hop_at(t, m1[1] + 0.8, 12, 1.2))
        rainfall(ctx, T, rain, shel)
        bx = lerp(BUNDER, BX, ease(seq(t, m1[1] + 0.4, 1.4)))
        hopb = abs(math.sin(seq(t, m1[1] + 0.4, 1.4) * pi * 3)) * 26 if m1[1] + 0.4 < t < m1[1] + 1.8 else 0.0
        bunny_t(ctx, T, x=bx, hop=hopb + hop_at(t, m0[3], 12, 1.2),
                wave=(2.2 + 0.3 * math.sin(T * 5)) if m0[2] < t < m0[3] + 0.8 else None)
    elif s == 5:
        # oops! the apples rolled away; Matt helps; chant 2
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        street(ctx, T, rain=0.0, sun=1.0)
        titles(ctx, t, [(TXT["oops_t"], ORNG, 0.0), (TXT["c2_t"], GREEN, s2)])
        pills(ctx, t, [(TXT["tipped"], ORNG, 0.3, m0[1] - 0.05), (TXT["rolled"], RED, m0[1], s1 - 0.05),
                       (TXT["worry"], TEAL, s1, m1[1] - 0.05), (TXT["ican"], GREEN, m1[1], m2[1] - 0.4)], y=650)
        chant_board(ctx, t, T, TXT["c2"], m2[1:5], GREEN)
        tip = ramp(t, 0.5, 1.0) * (1 - ramp(t, m2[1], m2[1] + 0.5))
        APP = [(370, 1515), (520, 1540), (650, 1525)]
        picks = [m2[4], m2[4] + 0.5, m2[4] + 1.0]
        nin = sum(1 for p in picks if t > p + 0.7)
        draw_at(ctx, 790, 1505, lambda c: basket(c, nin), 1.1, 1.0, -1.2 * tip)
        for j, (ax, ay) in enumerate(APP):
            rp = ease_out(seq(t, 0.8 + j * 0.15, 1.0))
            sx = lerp(720, ax, rp); rot = -rp * 4
            if t < picks[j]:
                if m2[3] - 0.1 < t: glow(ctx, ax, ay, 80, beat(t, [m2[3]], 1.2), T, "#FFF2B8")
                draw_at(ctx, sx, ay, apple, 1.3, 1.0 if t > 0.75 else 0.0, rot)
            else:
                fly(ctx, t, picks[j], 0.7, (ax, ay), (790 - 55 + j * 55, 1375), apple, 1.3, 0.95, 180)
            nk = kfrom(t, picks[j], 0.35) * (1 - ramp(t, picks[j] + 1.4, picks[j] + 1.8))
            if nk > 0:
                pop(ctx, ax, ay - 150, nk, 1.15, lambda c, j=j: (c.new_path(), c.arc(0, 0, 50, 0, 2 * pi), fs(c, "#FFFFFF", GREEN, 7), text(c, str(j + 1), 0, 24, 66, GREEN)))
        if t > picks[2] + 0.7: sparkles(ctx, T, T0 + picks[2] + 0.7, 790, 1370, 160, n=8, life=1.8)
        bend = max(beat(t, [picks[0] - 0.2], 0.8), beat(t, [picks[1] - 0.2], 0.8), beat(t, [picks[2] - 0.2], 0.8))
        mattw(ctx, T, t, mo, look=0.6, right=0.25 + 1.6 * ramp(t, m1[1], m1[1] + 0.3) * (1 - ramp(t, s2, s2 + 0.3)) + 0.5 * bend,
              hop=hop_at(t, m1[1], 12, 1.2) + beat_hop(t, m2[1:4], 8))
        bunny_t(ctx, T, hop=hop_at(t, 0.6, 10, 0.8) + beat_hop(t, m2[1:4], 10) + hop_at(t, picks[2] + 0.7, 14, 1.2))
    elif s == 6:
        # your turn: clap; Bunny gives Matt a flower; thank you!
        m0 = marks(sc, 0); s2 = L[1]["start"]; m2 = marks(sc, 1); s1 = s2 - 1.0
        street(ctx, T, rain=0.0, sun=1.0)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[3]), (TXT["thanks"], PINK, s2)])
        pills(ctx, t, [(TXT["yourturn"], YT, 0.3, m0[1] - 0.05), (TXT["clap"], ORNG, m0[1], m0[2] - 0.05),
                       (TXT["clap3"], ORNG, m0[2], m0[3] - 0.05), (TXT["wonderful"], PINK, m0[3], s1 - 0.05),
                       (TXT["gift"], PINK, s1, s2 - 0.05), (TXT["thanks"], PINK, s2, m2[1] - 0.05), (TXT["friend"], GREEN, m2[1], dur + 1)], y=650)
        draw_at(ctx, 690, 1505, lambda c: basket(c, 3), 1.05)
        claps = [m0[2], m0[2] + 0.45, m0[2] + 0.9]
        ck = kfrom(t, m0[1] - 0.1, 0.4) * (1 - ramp(t, m0[3] - 0.1, m0[3] + 0.2))
        clapk = beat(t, claps, 0.35)
        act_cue(ctx, 540, 960, ck, T, lambda c: draw_at(c, 0, 10, lambda cc: hands(cc, clapk), 1.0), ORNG)
        if t > m0[3]: sparkles(ctx, T, T0 + m0[3], 540, 960, 200, n=10, life=2.0)
        armbeat = beat(t, claps, 0.35)
        hold = ramp(t, s1 + 1.2, s1 + 1.5)
        right = 0.25 + 1.6 * armbeat + 1.2 * hold
        mattw(ctx, T, t, mo, look=0.6, left=0.25 + 1.6 * armbeat, right=right, hop=hop_at(t, m0[3], 12, 1.2) + hop_at(t, s2, 10, 1.0))
        hx, hy = matt_hand(MX, right)
        pf = fly(ctx, t, s1 + 0.3, 1.1, (BX - 70, 1340), (hx + 5, hy - 60), gift_flower, 0.9, 0.9, 160)
        if t < s1 + 0.3 and t > s1 - 0.3:
            draw_at(ctx, BX - 70, 1340, gift_flower, 0.9 * kfrom(t, s1 - 0.3, 0.3))
        if pf >= 1: draw_at(ctx, hx + 5, hy - 60, gift_flower, 0.9)
        bunny_t(ctx, T, hop=hop_at(t, m0[3], 12, 1.2) + hop_at(t, s2 + 0.3, 12, 1.2),
                wave=(1.6 + 0.2 * math.sin(T * 3)) if s1 - 0.3 < t < s1 + 0.9 else None)
        if t > s2: floating_hearts(ctx, T, T0 + s2, 520, 1150, n=6, life=2.6)
    elif s == 7:
        # chant 3: kind words; your turn: hand on your heart
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        street(ctx, T, rain=0.0, sun=1.0)
        titles(ctx, t, [(TXT["c3_t"], PINK, 0.0), (TXT["yourturn"], YT, s1)])
        chant_board(ctx, t, T, TXT["c3"], m0[1:5], PINK, until=s1, size=60)
        pills(ctx, t, [(TXT["c3_t"] + "!", PINK, 0.3, m0[1] - 0.4), (TXT["yourturn"], YT, s1, m1[1] - 0.05),
                       (TXT["heart"], PINK, m1[1], m1[2] - 0.05), (TXT["saythanks"], ORNG, m1[2], m1[3] - 0.05),
                       (TXT["lovely"], PINK, m1[3], dur + 1)], y=650)
        hk = kfrom(t, m1[1] - 0.1, 0.4) * (1 - ramp(t, m1[3] - 0.1, m1[3] + 0.2))
        act_cue(ctx, 600, 960, hk, T, lambda c: heart_hand(c, T), PINK)
        if t > m1[3]: sparkles(ctx, T, T0 + m1[3], 600, 960, 200, n=10, life=2.0)
        draw_at(ctx, 690, 1505, lambda c: basket(c, 3), 1.05)
        mattw(ctx, T, t, mo, look=0.6, left=0.25 + 0.5 * beat(t, m0[1:5], 0.6), right=0.25 + 0.5 * beat(t, m0[1:5], 0.6),
              hop=beat_hop(t, m0[1:5], 10) + hop_at(t, m1[3], 12, 1.2))
        bunny_t(ctx, T, hop=beat_hop(t, m0[1:5], 10) + hop_at(t, m1[3], 12, 1.2),
                wave=(2.2 + 0.3 * math.sin(T * 5)) if m0[2] - 0.2 < t < m0[3] else None)
        hh = ramp(t, m1[1] - 0.1, m1[1] + 0.3) * (1 - ramp(t, m1[3] + 0.6, m1[3] + 1.0))
        if hh > 0:
            glow(ctx, MX, GROUND - MS * 258, 80, hh, T, "#FFE3EC")
            heart(ctx, MX, GROUND - MS * 262, 34 + 4 * math.sin(T * 5)); ctx.set_source_rgba(*hexc("#FF7A9A", hh)); ctx.fill()
            heart(ctx, BX, GROUND - BS * 150, 30 + 4 * math.sin(T * 5)); ctx.set_source_rgba(*hexc("#FF7A9A", hh)); ctx.fill()
    elif s in (8, 9, 10):
        street(ctx, T, rain=0.0, sun=1.0)
        draw_at(ctx, 760, 1520, crayon_box, 0.75)
        CR = (720, 990)
        if s == 8:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
            titles(ctx, t, [(TXT["game_t"], PURP, 0.0)])
            pills(ctx, t, [(TXT["game_t"], PURP, 0.3, m0[1] - 0.05), (TXT["wants"], RED, m0[1], s1 - 0.05),
                           (TXT["whatsay"], BLUE, s1, m1[1] - 0.05), (TXT["yourturn"], YT, m1[1], dur + 1)], y=650)
            ck = kfrom(t, m0[1] - 0.1, 0.5)
            glow(ctx, CR[0], CR[1], 150, ck * (0.7 + 0.3 * math.sin(T * 3)), T, "#FFE3E0")
            pop(ctx, CR[0], CR[1] + 8 * math.sin(T * 2), ck, 1.45, crayon)
            q_cue(ctx, 380, 960, kfrom(t, s1, 0.4), T)
            mattw(ctx, T, t, mo, look=0.7, right=0.25 + 1.0 * ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, s1 + 0.5, s1 + 0.9)))
            bunny_t(ctx, T, hop=hop_at(t, 0.4, 10, 1.0))
        elif s == 9:
            m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
            titles(ctx, t, [(TXT["game_t"], PURP, 0.0), (TXT["please"], GREEN, m0[1]), (TXT["yourturn"], YT, m2[1])])
            pills(ctx, t, [(TXT["letssee"], PURP, 0.2, m0[1] - 0.05), (TXT["please"], GREEN, m0[1], s1 - 0.05),
                           (TXT["mayi"], GREEN, s1, s2 - 0.05), (TXT["gives"], ORNG, s2, m2[1] - 0.05),
                           (TXT["saynow"], BLUE, m2[1], dur + 1)], y=650)
            give = s2 + 0.3
            right = 0.25 + 1.3 * ramp(t, give + 0.7, give + 1.0)
            hx, hy = matt_hand(MX, right)
            if t < give:
                glow(ctx, CR[0], CR[1], 150, 0.7 + 0.3 * math.sin(T * 3), T, "#FFE3E0")
                draw_at(ctx, CR[0], CR[1] + 8 * math.sin(T * 2), crayon, 1.45)
            bubble(ctx, 400, 955, TXT["please"], kfrom(t, m0[1], 0.4) * (1 - ramp(t, s2 - 0.3, s2)), tail=-1, tcol=GREEN)
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 400, 955, 170, n=8, life=1.6)
            pf = fly(ctx, t, give, 1.0, CR, (hx + 20, hy - 40), crayon, 1.45, 0.6, 120, -1.2)
            if pf >= 1: draw_at(ctx, hx + 20, hy - 40, crayon, 0.6, 1.0, -1.2)
            q_cue(ctx, 540, 1000, kfrom(t, m2[1] + 0.2, 0.4), T)
            mattw(ctx, T, t, mo, look=0.7, right=right, hop=hop_at(t, m0[1], 10, 1.0) + hop_at(t, give + 1.0, 10, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, give - 0.2, 12, 1.0), wave=(1.7 + 0.2 * math.sin(T * 3)) if give - 0.4 < t < give + 0.5 else None)
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]; m3 = marks(sc, 3)
            titles(ctx, t, [(TXT["game_t"], PURP, 0.0), (TXT["thankyou"], PINK, m0[1]), (TXT["c4_t"], BLUE, s2), (TXT["yourturn"], YT, s3)])
            pills(ctx, t, [(TXT["letssee"], PURP, 0.2, m0[1] - 0.05), (TXT["thankyou"], PINK, m0[1], s2 - 0.05),
                           (TXT["c4_t"], BLUE, s2, m2[1] - 0.4), (TXT["yourturn"], YT, s3, m3[1] - 0.05),
                           (TXT["hug"], PINK, m3[1], m3[2] - 0.05), (TXT["bighug"], PINK, m3[2], dur + 1)], y=650)
            bubble(ctx, 400, 955, TXT["thankyou"], kfrom(t, m0[1], 0.4) * (1 - ramp(t, s2 - 0.6, s2 - 0.2)), tail=-1, tcol=PINK)
            if t > m0[1]: floating_hearts(ctx, T, T0 + m0[1], 520, 1150, n=6, life=2.4)
            chant_board(ctx, t, T, TXT["c4"], m2[1:5], BLUE, until=s3)
            hk = kfrom(t, m3[1] - 0.1, 0.4)
            act_cue(ctx, 600, 960, hk, T, lambda c: hug_icon(c, T), PINK)
            if t > m3[2]:
                sparkles(ctx, T, T0 + m3[2], 600, 960, 200, n=10, life=2.0)
                floating_hearts(ctx, T, T0 + m3[2] + 0.3, 540, 1250, n=6, life=2.4)
            hold = 1 - ramp(t, s2 - 0.5, s2)
            hx, hy = matt_hand(MX, 0.25 + 1.3 * hold)
            if hold > 0.01: draw_at(ctx, hx + 20, hy - 40, crayon, 0.6, hold, -1.2)
            wide = ramp(t, m3[1] - 0.2, m3[1] + 0.3) * (1 - ramp(t, m3[2] - 0.1, m3[2] + 0.2))
            hugk = ramp(t, m3[2] - 0.1, m3[2] + 0.3)
            arms = 0.25 + 1.4 * wide - 0.9 * hugk
            mattw(ctx, T, t, mo, look=0.6, left=arms + 0.5 * beat(t, m2[1:5], 0.6), right=arms + 1.3 * hold + 0.5 * beat(t, m2[1:5], 0.6),
                  hop=hop_at(t, m0[1], 10, 1.0) + beat_hop(t, m2[1:5], 10))
            bunny_t(ctx, T, hop=beat_hop(t, m2[1:5], 10) + hop_at(t, m3[2], 12, 1.2))
    elif s == 11:
        # recap: three cards one by one
        m0 = marks(sc, 0); s1 = L[1]["start"]
        street(ctx, T, rain=0.0, sun=1.0)
        title(ctx, TXT["rem_t"], t, PINK)
        PX = [(240, 890), (540, 830), (840, 890)]
        for j in range(3):
            k = kfrom(t, m0[j + 1] - 0.1, 0.45)
            if k <= 0: continue
            lit = beat(t, [m0[j + 1] + 0.2], 0.9) + 0.3 * ramp(t, s1, s1 + 0.4)
            x, y0 = PX[j]; y = y0 + 6 * math.sin(T * 2 + j)
            if lit > 0: glow(ctx, x, y, 120, min(1, lit), T, "#FFF2B8")
            pop(ctx, x, y, k, 0.7 + 0.04 * min(1, lit), lambda c, j=j: icon_card(c, WAY_ICONS[j], WAYCOL[j], T, 150, min(1, lit)))
            label_tag(ctx, x, y0 + 150, TXT["rem"][j], WAYCOL[j], k, maxw=230, size=44)
        items = [(TXT["rem_t"], PINK, 0.3, m0[1] - 0.15)]
        items += [(TXT["rem"][j], WAYCOL[j], m0[j + 1] - 0.1, (m0[j + 2] - 0.05) if j < 2 else s1 - 0.05) for j in range(3)]
        items.append((TXT["feels"], GREEN, s1, dur + 1))
        pills(ctx, t, items, y=650)
        if t > s1: floating_hearts(ctx, T, T0 + s1, 540, 1200, n=5, life=2.4)
        mattw(ctx, T, t, mo, look=0.4, left=0.25 + 1.9 * ramp(t, s1, s1 + 0.3), right=0.25 + 1.9 * ramp(t, s1, s1 + 0.3),
              hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, m0[1:4], 10))
        bunny_t(ctx, T, hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, m0[1:4], 10))
    else:
        # goodbye: a rainbow over the puddles
        m0 = marks(sc, 0); s1 = L[1]["start"]
        rb = seq(t, 0.3, 1.6)
        street(ctx, T, rain=0.0, sun=1.0, rbow=rb)
        title(ctx, TXT["bye_t"], t, PINK)
        pills(ctx, t, [(TXT["rainbow"], PURP, 0.3, m0[1] - 0.05), (TXT["bye"], PINK, m0[1], dur + 1)], y=650)
        if t > 1.2: sparkles(ctx, T, T0 + 1.2, 540, 1000, 300, n=10, life=2.4)
        draw_at(ctx, 700, 1150 + 25 * math.sin(T * 1.6), lambda c: butterfly(c, T), 0.6)
        floating_hearts(ctx, T, T0 + s1, 540, 1150, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 540, 1150, n=6, life=3.0)
        mattw(ctx, T, t, mo, wave_on=ramp(t, m0[1] - 0.3, m0[1]), look=0.4, hop=hop_at(t, 0.6, 10, 1.0))
        bunny_t(ctx, T, wave=(2.2 + 0.3 * math.sin(T * 5)) if t > m0[1] - 0.3 else None, hop=hop_at(t, 0.6, 12, 1.0))
