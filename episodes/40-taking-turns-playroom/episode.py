"""Episode 40: Taking Turns in the Playroom — a lesson with examples on a rainy day.
Second pass through lesson 10 (taking turns). Episode 10 was a guessing game at the park;
this one is a lesson with examples in Matt's cozy playroom while it rains outside.
Example 1: one red toy car (Matt's turn, then "Your turn, Bunny!", then "Thank you!").
Example 2: a rainbow xylophone, with a your-turn question ("What can Matt say?").
Example 3: waiting and watching while Bunny draws a sun on an easel, and cheering.
Then children practice waiting (wait, watch, cheer), a turn-arrow game ("Whose turn?"),
a recap with four cards, and a rainbow in the window to say goodbye.
The hook: a big shiny red toy car zooms in under the title with "Whose turn?"."""
from lib import *

TITLE = "Taking Turns in the Playroom"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Your-turn questions end a scene and the answer opens the next one ("Let's see..."),
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn about taking turns!"),
    (1, N, "It's a rainy day. Let's play inside!"),
    (2, M, "Welcome to my playroom!|Pitter, patter, goes the rain."),
    (2, N, "Here comes Bunny.|Hop, hop, hop!"),
    (2, N, "Matt and Bunny both want to play with the red car."),
    (3, N, "What can they do?|They can take turns!"),
    (3, N, "Taking turns means,|first one friend plays,|then the other friend plays."),
    (3, M, "My turn,|then your turn!"),
    (4, M, "My turn first!|Vroom,|vroom!"),
    (4, N, "Matt is done. He says..."),
    (4, M, "Your turn, Bunny!"),
    (5, N, "Bunny says, thank you!|Vroom,|vroom!"),
    (5, M, "Taking turns feels good!"),
    (6, N, "Look! A rainbow xylophone."),
    (6, M, "I play first.|Ding,|ding,|ding!"),
    (6, N, "Now, what can Matt say to Bunny?|Your turn!"),
    (7, N, "Let's see...|Matt says, your turn, Bunny!"),
    (7, N, "Bunny plays.|Ding,|dong!"),
    (7, M, "Beautiful music, Bunny!"),
    (8, N, "Now Bunny draws a picture."),
    (8, N, "Matt waits,|and watches."),
    (8, M, "While I wait, I can cheer!|Go, Bunny, go!"),
    (8, N, "Bunny draws a big, yellow sun!"),
    (9, N, "Your turn!|When a friend is playing,|we wait...|we watch...|and we cheer!"),
    (9, N, "Wonderful waiting, friends!"),
    (10, N, "Let's play a game!|The arrow shows whose turn it is."),
    (10, N, "Round and round...|Who has the next turn?|Your turn!"),
    (11, N, "Let's see...|It's Bunny's turn!"),
    (11, N, "Round and round...|Now it's Matt's turn!"),
    (11, M, "Thank you! I love taking turns!"),
    (12, N, "Let's remember!|My turn,|your turn.|Wait and watch.|Say, thank you!"),
    (12, M, "Taking turns makes playing fun!"),
    (13, N, "Look! The rain stopped, and there is a rainbow!|Bye-bye, friends!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Taking Turns!", hook="Whose turn?", inside="Let's play inside!",
    room_t="Matt's Playroom", welcome="Welcome!", rain="Pitter, patter!", comes="Here comes Bunny!", hop="Hop, hop, hop!",
    both="Both want the red car!",
    lesson_t="Taking Turns", what="What can they do?", take="Take turns!",
    myturn="My turn", yourturn_c="Your turn", first="First one friend plays...", then="...then the other friend!",
    mythen="My turn, then your turn!",
    car_t="The Red Car", first_me="My turn first!", vroom="Vroom, vroom!", done="Matt is done.",
    yb="Your turn, Bunny!", yt_short="Your turn!", thanks="Thank you!", feels="Taking turns feels good!",
    xylo_t="Rainbow Xylophone", xylo="A rainbow xylophone!", playfirst="I play first.", ding="Ding, ding, ding!",
    whatsay="What can Matt say?", yourturn="Your Turn!", letssee="Let's see...", bplays="Bunny plays.",
    dingdong="Ding, dong!", music="Beautiful music!",
    draw_t="Wait and Watch", draws="Bunny draws a picture.", waits="Matt waits...", watches="...and watches.",
    cheer_ok="I can cheer!", go="Go, Bunny, go!", sun="A big, yellow sun!",
    friend="When a friend is playing...", wait="We wait...", watch="We watch...", cheer="And we cheer!",
    wonderful="Wonderful waiting!",
    game_t="Let's Play!", arrow="The arrow shows whose turn!", round="Round and round...", who="Who is next?",
    matt="Matt", bunny="Bunny", bturn="Bunny's turn!", mturn="Matt's turn!", love="I love taking turns!",
    rem_t="Let's Remember!", cards=["My turn", "Your turn", "Wait & watch", "Thank you!"], fun="Taking turns is fun!",
    bye_t="Bye-Bye, Friends!", stopped="The rain stopped!", rainbow="A rainbow!", bye="Bye-bye, friends!",
)

# ---------------- small helpers ----------------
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


# ---------------- colors and layout ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, TEAL, PURP, RED = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                    "#E89A12", "#1E9AA0", "#8A5CC8", "#E0483F")
MATTC, BUNC = TEAL, PINK          # Matt's turn and Bunny's turn keep their own colors all episode
MX, MS = 190, 0.7
BX, BS = 880, 0.5
FLOOR = 1180                      # where the wall meets the floor
CARY = 1350                       # the toy car rolls along this line on the rug
RAINBOW = ("#F2545B", "#F7A541", "#F7D046", "#6CC56C", "#4FA3E0", "#9B7BD8")

def mattw(ctx, T, t, mo, x=None, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.4, s=1.0):
    x = MX if x is None else x
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, MS * s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, hop=0.0, wave=None, s=1.0):
    bunny(ctx, x, GROUND, BS * s, T, wave=wave, hop=hop, flip=True)

def bwave(T):
    return 2.3 + 0.3 * math.sin(T * 5)

# ---------------- props ----------------
def toy_car(c, T=0.0, spin=0.0, col="#E8434F"):
    """shiny red toy car, bottom-center at 0,0 (about 300 px wide)"""
    ellipse(c, 0, 4, 150, 14); c.set_source_rgba(0, 0, 0, 0.12); c.fill()
    rrect(c, -82, -178, 150, 86, 34); fs(c, "#FF7A80", "#9A2430", lw=5)
    for x0 in (-66, 2):
        rrect(c, x0, -164, 54, 52, 14); fs(c, "#BFE6FF", "#2F6FA8", lw=3)
        ellipse(c, x0 + 16, -150, 6, 12, 0.4); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
    rrect(c, -150, -118, 300, 84, 34); fs(c, col, "#9A2430", lw=5)
    ellipse(c, -80, -96, 44, 9); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    c.new_path(); c.arc(136, -82, 13, 0, 2 * pi); fs(c, "#FFE066", "#B08A20", lw=3)
    c.new_path(); c.arc(-140, -80, 9, 0, 2 * pi); c.set_source_rgba(*hexc("#FFB3B3")); c.fill()
    for wx in (-82, 82):
        c.new_path(); c.arc(wx, -34, 36, 0, 2 * pi); fs(c, "#3E3A44", "#1E1A22", lw=4)
        c.new_path(); c.arc(wx, -34, 16, 0, 2 * pi); c.set_source_rgba(*hexc("#D8D4DE")); c.fill()
        c.save(); c.translate(wx, -34); c.rotate(spin)
        c.new_path(); c.move_to(-14, 0); c.line_to(14, 0); c.set_source_rgba(*hexc("#8A8494")); c.set_line_width(5); c.stroke()
        c.restore()

def speed_lines(ctx, x, y, k, d=-1):
    """soft motion lines behind a moving car (d=-1: lines on the left)"""
    if k <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, dy in enumerate((-110, -75, -40)):
        x0 = x + d * (170 + i * 12)
        ctx.new_path(); ctx.move_to(x0, y + dy); ctx.line_to(x0 + d * (60 + 20 * i), y + dy)
        ctx.set_source_rgba(1, 1, 1, 0.9 * k); ctx.set_line_width(10); ctx.stroke()

def xylophone(c, T=0.0, lit=None):
    """rainbow xylophone, bottom-center at 0,0; lit: dict bar_index -> glow 0..1"""
    lit = lit or {}
    for sgn in (-1, 1):
        c.new_path(); c.move_to(-230, sgn * 60 - 120); c.line_to(230, sgn * 34 - 120)
        c.set_source_rgba(*hexc("#B07A4A")); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for sx in (-200, 200):
        for sgn in (-1, 1):
            c.new_path(); c.move_to(sx, sgn * 50 - 120); c.line_to(sx + sgn * 6, -4)
            c.set_source_rgba(*hexc("#9A6A3E")); c.set_line_width(14); c.stroke()
    for i, col in enumerate(RAINBOW):
        x = -180 + i * 72; h = 210 - i * 18; g = lit.get(i, 0.0)
        c.save(); c.translate(x, -120 - 10 * g); c.scale(1 + 0.1 * g, 1 + 0.1 * g)
        rrect(c, -27, -h / 2, 54, h, 18); fs(c, col, "#4A3B35", lw=4)
        ellipse(c, -9, -h / 2 + 26, 6, 14); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
        for yy in (-h / 2 + 14, h / 2 - 14):
            c.new_path(); c.arc(0, yy, 5, 0, 2 * pi); c.set_source_rgba(*hexc("#F4F1EA")); c.fill()
        c.restore()

def mallet(c, col="#E8434F"):
    """mallet, head at 0,0, handle going down-right"""
    c.new_path(); c.move_to(0, 0); c.line_to(70, 120); c.set_source_rgba(*hexc("#C98B55")); c.set_line_width(12)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.arc(0, 0, 24, 0, 2 * pi); fs(c, col, "#4A3B35", lw=4)

def note(c, col):
    ellipse(c, 0, 0, 22, 16, -0.4); c.set_source_rgba(*hexc(col)); c.fill()
    c.new_path(); c.move_to(18, -6); c.line_to(18, -74); c.curve_to(34, -60, 46, -54, 40, -30)
    c.set_source_rgba(*hexc(col)); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def notes(ctx, T, t, ms, x, y, cols):
    """a music note floats up from (x, y) after each beat time in ms"""
    for i, m in enumerate(ms):
        p = seq(t, m, 2.0)
        if p <= 0 or p >= 1: continue
        draw_at(ctx, x + (i - 1) * 70 + 30 * math.sin(p * 5 + i), y - 260 * ease_out(p), lambda c, i=i: note(c, cols[i % len(cols)]),
                1.1, math.sin(p * pi) * 1.3)

def easel(c, T=0.0, p=0.0):
    """wooden easel with paper; p (0..1) draws a yellow sun. bottom-center at 0,0"""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for a, b in (((-150, 0), (-50, -560)), ((150, 0), (50, -560)), ((0, -10), (0, -520))):
        c.new_path(); c.move_to(*a); c.line_to(*b); c.set_source_rgba(*hexc("#B07A4A")); c.set_line_width(20); c.stroke()
    rrect(c, -190, -600, 380, 380, 18); fs(c, "#FFFFFF", "#9A6A3E", lw=10)
    rrect(c, -205, -232, 410, 30, 12); fs(c, "#C98B55", "#8A5A2E", lw=4)
    for i, col in enumerate(("#F2545B", "#4FA3E0", "#6CC56C")):
        rrect(c, -150 + i * 46, -252, 38, 20, 8); c.set_source_rgba(*hexc(col)); c.fill()
    cx, cy = 0, -410
    p1 = min(1.0, p / 0.45); p2 = max(0.0, min(1.0, (p - 0.4) / 0.2)); p3 = max(0.0, min(1.0, (p - 0.55) / 0.45))
    if p2 > 0:
        c.new_path(); c.arc(cx, cy, 70, 0, 2 * pi); c.set_source_rgba(*hexc("#FFE066", p2)); c.fill()
    if p1 > 0:
        c.new_path(); c.arc(cx, cy, 70, -pi / 2, -pi / 2 + 2 * pi * p1)
        c.set_source_rgba(*hexc("#F2B705")); c.set_line_width(14); c.stroke()
    for i in range(8):
        q = max(0.0, min(1.0, p3 * 8 - i))
        if q <= 0: continue
        a = i * pi / 4
        c.new_path(); c.move_to(cx + 92 * math.cos(a), cy + 92 * math.sin(a))
        c.line_to(cx + (92 + 46 * q) * math.cos(a), cy + (92 + 46 * q) * math.sin(a))
        c.set_source_rgba(*hexc("#F2B705")); c.set_line_width(14); c.stroke()

def crayon(c, col="#F2B705"):
    """yellow crayon, tip at 0,0 pointing down-left"""
    c.save(); c.rotate(0.7)
    rrect(c, -14, 0, 28, 120, 8); fs(c, col, "#8A6420", lw=4)
    c.new_path(); c.move_to(-14, 2); c.line_to(0, -30); c.line_to(14, 2); c.close_path(); fs(c, col, "#8A6420", lw=4)
    rrect(c, -14, 40, 28, 40, 4); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    c.restore()

def hourglass(c, T=0.0, col="#FFFFFF"):
    """white hourglass with golden sand, centered at 0,0"""
    p = (T * 0.25) % 1.0
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); c.move_to(-44, -62); c.line_to(44, -62); c.line_to(6, 0); c.line_to(44, 62); c.line_to(-44, 62); c.line_to(-6, 0); c.close_path()
    c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    top = 1 - p
    c.new_path(); c.move_to(-30 * top, -6 - 40 * top); c.line_to(30 * top, -6 - 40 * top); c.line_to(0, -4); c.close_path()
    c.set_source_rgba(*hexc("#FFD45A")); c.fill()
    c.new_path(); c.move_to(-36 * p - 4, 56); c.line_to(36 * p + 4, 56); c.line_to(0, 56 - 40 * p - 4); c.close_path()
    c.set_source_rgba(*hexc("#FFD45A")); c.fill()
    c.new_path(); c.move_to(-44, -62); c.line_to(44, -62); c.line_to(6, 0); c.line_to(44, 62); c.line_to(-44, 62); c.line_to(-6, 0); c.close_path()
    c.set_source_rgba(*hexc(col)); c.set_line_width(9); c.stroke()
    for y in (-70, 70):
        rrect(c, -56, y - 8, 112, 16, 8); c.set_source_rgba(*hexc(col)); c.fill()

def eyes_icon(c, T=0.0):
    """two big friendly watching eyes"""
    for ex in (-42, 42):
        ellipse(c, ex, 0, 34, 44); c.set_source_rgba(1, 1, 1, 1); c.fill()
        ellipse(c, ex + 6 * math.sin(T * 2), 6, 17, 22); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
        c.new_path(); c.arc(ex + 6 * math.sin(T * 2) - 6, -2, 6, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()

def turn_card(c, T, label, col, num, lit=0.0):
    """'My turn' / 'Your turn' card with a number badge"""
    rrect(c, -175, -115, 350, 230, 44); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(10 + 4 * lit); c.stroke()
    c.new_path(); c.arc(0, -115, 46, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 1); c.set_line_width(6); c.stroke()
    text(c, num, 0, -96, 58, "#FFFFFF")
    fit_text(c, label, 0, 46, 70, 300, col)

def spinner(c, T, ang, lit_l=0.0, lit_r=0.0):
    """turn plate: Matt's half (teal) on the left, Bunny's half (pink) on the right, arrow in the middle"""
    c.new_path(); c.arc(8, 12, 220, 0, 2 * pi); c.set_source_rgba(0, 0, 0, 0.1); c.fill()
    for (a0, a1, col, lk) in ((pi / 2, 1.5 * pi, "#7FD6CE", lit_l), (-pi / 2, pi / 2, "#FFC2D3", lit_r)):
        c.new_path(); c.move_to(0, 0); c.arc(0, 0, 220, a0, a1); c.close_path()
        c.set_source_rgba(*hexc(mix_hex(col, "#FFFFFF", 0.0) if lk <= 0 else col)); c.fill()
        if lk > 0:
            c.new_path(); c.move_to(0, 0); c.arc(0, 0, 220, a0, a1); c.close_path()
            c.set_source_rgba(1, 1, 0.75, 0.35 * lk * (0.7 + 0.3 * math.sin(T * 6))); c.fill()
    c.new_path(); c.arc(0, 0, 220, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.set_line_width(14); c.stroke()
    c.new_path(); c.move_to(0, -220); c.line_to(0, 220); c.set_source_rgba(1, 1, 1, 1); c.set_line_width(10); c.stroke()
    star(c, -118, -70, 36, 0.1); fs(c, "#FFD45A", "#B08A20", lw=4)
    heart(c, 118, -76, 34); fs(c, "#FF7A9A", "#B0506A", lw=4)
    fit_text(c, TXT["matt"], -112, 70, 50, 170, "#146E72")
    fit_text(c, TXT["bunny"], 112, 70, 50, 170, "#A8325C")
    draw_at(c, 0, 0, lambda cc: arrow(cc, ang, "#5B3F8C"), 1.45)
    c.new_path(); c.arc(0, 0, 26, 0, 2 * pi); fs(c, "#FFD45A", "#8A6420", lw=4)

def mix_hex(a, b, p):
    ca, cb = hexc(a), hexc(b)
    return "#" + "".join(f"{int(255 * (ca[i] + (cb[i] - ca[i]) * p)):02X}" for i in range(3))

def icon_my(c, T=0.0):
    c.new_path(); c.arc(0, 0, 80, 0, 2 * pi); c.set_source_rgba(*hexc(MATTC)); c.fill()
    star(c, 0, 4, 52, 0.05 * math.sin(T * 2)); fs(c, "#FFD45A", "#B08A20", lw=4)

def icon_your(c, T=0.0):
    c.new_path(); c.arc(0, 0, 80, 0, 2 * pi); c.set_source_rgba(*hexc(BUNC)); c.fill()
    heart(c, 0, 0, 48); fs(c, "#FFFFFF", "#B0506A", lw=3)

def icon_wait(c, T=0.0):
    c.new_path(); c.arc(0, 0, 80, 0, 2 * pi); c.set_source_rgba(*hexc(PURP)); c.fill()
    draw_at(c, 0, 0, lambda cc: hourglass(cc, T), 0.8)

def icon_thanks(c, T=0.0):
    c.new_path(); c.arc(0, 0, 80, 0, 2 * pi); c.set_source_rgba(*hexc("#FFD98A")); c.fill()
    draw_at(c, 0, 10, lambda cc: hands(cc, 1.0), 0.62)

# ---------------- the playroom ----------------
def playroom(ctx, T, rain=1.0, bow=0.0):
    g = cairo.LinearGradient(0, 0, 0, FLOOR)
    g.add_color_stop_rgb(0, *hexc("#F7EEFF")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF1DE")[:3])
    ctx.set_source(g); ctx.paint()
    # soft wallpaper stripes
    for x in range(0, W, 90):
        ctx.new_path(); ctx.rectangle(x, 0, 36, FLOOR); ctx.set_source_rgba(*hexc("#EADCF7", 0.45)); ctx.fill()
    # big window on the left (mostly under the title); rain outside, a rainbow at the end
    wx, wy, ww, wh = 70, 120, 430, 430
    sky = mix_hex("#B8CCE0", "#A8DCFF", bow)
    rrect(ctx, wx, wy, ww, wh, 28); fs(ctx, sky, "#C98B55", lw=14)
    ctx.save(); rrect(ctx, wx, wy, ww, wh, 28); ctx.clip()
    if bow > 0:
        ctx.new_path(); ctx.arc(420, 200, 50, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A", bow)); ctx.fill()
        for i, col in enumerate(RAINBOW):
            ctx.new_path(); ctx.arc(285, 600, 300 - i * 22, pi, 2 * pi)
            ctx.set_source_rgba(*hexc(col, 0.9 * bow)); ctx.set_line_width(22); ctx.stroke()
    for i, (x0, y0, s) in enumerate(((120, 210, 1.0), (330, 300, 0.8), (200, 420, 0.7))):
        x = wx + (x0 + T * 10 * (i + 1)) % (ww + 200) - 100
        ctx.set_source_rgba(*hexc(mix_hex("#E8EEF5", "#FFFFFF", bow), 0.95))
        for dx, dy, r in ((0, 0, 40), (40, -18, 48), (84, 0, 40)):
            ctx.new_path(); ctx.arc(x + dx * s, y0 + dy * s, r * s, 0, 2 * pi); ctx.fill()
    if rain > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(46):
            x = wx + (i * 53 + T * 40) % (ww + 40) - 20
            y = wy + (i * 97 + T * 520) % (wh + 60) - 30
            ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x - 8, y + 30)
            ctx.set_source_rgba(1, 1, 1, 0.75 * rain); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    ctx.new_path(); ctx.move_to(wx + ww / 2, wy); ctx.line_to(wx + ww / 2, wy + wh); ctx.move_to(wx, wy + wh / 2); ctx.line_to(wx + ww, wy + wh / 2)
    ctx.set_source_rgba(*hexc("#C98B55")); ctx.set_line_width(12); ctx.stroke()
    rrect(ctx, wx - 25, wy + wh - 6, ww + 50, 34, 12); fs(ctx, "#D9A066", "#8A5A2E", lw=4)
    # toy shelf on the right
    rrect(ctx, 640, 500, 380, 26, 10); fs(ctx, "#D9A066", "#8A5A2E", lw=4)
    for (x, col, L) in ((680, "#F2545B", "A"), (742, "#4FA3E0", "B"), (711, "#6CC56C", "C")):
        y = 500 if L != "C" else 440
        rrect(ctx, x - 28, y - 60, 56, 56, 10); fs(ctx, col, "#4A3B35", lw=3)
        text(ctx, L, x, y - 16, 36, "#FFFFFF")
    ball(ctx, 840, 455, 44, 0.4)
    rrect(ctx, 920, 420, 70, 80, 14); fs(ctx, "#FFE38A", "#8A6420", lw=4)
    for k in range(3):
        ellipse(ctx, 955 + (k - 1) * 18, 405 - abs(k - 1) * 4, 14, 30, (k - 1) * 0.5); fs(ctx, "#7CCB7C", "#2E7A35", lw=3)
    # floor and rug
    ctx.new_path(); ctx.rectangle(0, FLOOR - 16, W, 20); ctx.set_source_rgba(*hexc("#FFFFFF")); ctx.fill()
    for j in range(9):
        y = FLOOR + 4 + j * 84
        ctx.new_path(); ctx.rectangle(0, y, W, 84); ctx.set_source_rgba(*hexc("#E8C9A0" if j % 2 else "#DDBB8E")); ctx.fill()
        for x in range((j * 170) % 340 - 60, W, 340):
            ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x, y + 84); ctx.set_source_rgba(*hexc("#C49A6C", 0.6)); ctx.set_line_width(3); ctx.stroke()
    for (rx, ry, col) in ((520, 170, "#FFB3C6"), (430, 138, "#FFE38A"), (330, 104, "#A9DCF7"), (220, 70, "#C9F0C0")):
        ellipse(ctx, 540, 1440, rx, ry); ctx.set_source_rgba(*hexc(col)); ctx.fill()

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a shiny red toy car zooms in under the title
        s1 = L[1]["start"]; s2 = L[2]["start"]
        playroom(ctx, T)
        p = seq(t, 0.0, 0.9)
        cx = lerp(-200, 540, ease_out(p))
        glow(ctx, 540, 1120, 380, 0.9 * kfrom(t, 0.5, 0.4), T, "#FFF2B8")
        draw_at(ctx, cx, 1270 - (6 * abs(math.sin(T * 6)) if p >= 1 else 0), lambda c: toy_car(c, T, spin=-t * 12 * (1 - p) - p * 10), 1.7)
        speed_lines(ctx, cx - 90, 1240, 1 - ramp(t, 0.8, 1.2))
        burst(ctx, 540, 1130, seq(t, 0.9, 0.6), "#FFD45A", 220)
        if t > 0.7: sparkles(ctx, T, T0 + 0.7, 540, 1100, 300, n=8, life=1.8)
        title(ctx, TXT["title"], t, MATTC)
        pills(ctx, t, [(TXT["hook"], PURP, 0.15, s2 - 0.05), (TXT["inside"], ORNG, s2, dur + 1)], y=650)
        mattw(ctx, T, t, mo, wave_on=1.0 - ramp(t, s1 + 0.6, s1 + 1.1), hop=hop_at(t, s2 + 0.2, 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 0.8, 14, 1.2) + hop_at(t, s2 + 0.3, 10, 1.0), wave=bwave(T) if t < 3.0 else None)
    elif s == 2:
        # the playroom; rain outside; Bunny hops in; both want the red car
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        playroom(ctx, T)
        titles(ctx, t, [(TXT["room_t"], MATTC, 0.0)])
        pills(ctx, t, [(TXT["welcome"], ORNG, 0.3, m0[1] - 0.05), (TXT["rain"], BLUE, m0[1], s1 - 0.05),
                       (TXT["comes"], PURP, s1, m1[1] - 0.05), (TXT["hop"], GREEN, m1[1], s2 - 0.05),
                       (TXT["both"], RED, s2, dur + 1)], y=650)
        glow(ctx, 285, 335, 260, 0.5 * beat(t, [m0[1] + 0.2], 2.0), T, "#DDEBFF")
        ck = kfrom(t, s2 - 0.2, 0.5)
        glow(ctx, 540, CARY - 90, 280, 0.8 * ck, T, "#FFF2B8")
        pop(ctx, 540, CARY, ck, 1.3, lambda c: toy_car(c, T))
        floating_hearts(ctx, T, T0 + s2 + 0.6, 540, 1150, n=4, life=2.4)
        bx = lerp(1250, BX, ease(seq(t, s1 - 0.2, 2.0)))
        hb = abs(math.sin(seq(t, s1 - 0.2, 2.0) * pi * 3)) * 40 if s1 - 0.2 < t < s1 + 1.8 else 0.0
        mattw(ctx, T, t, mo, wave_on=ramp(t, 0.2, 0.5) * (1 - ramp(t, m0[1], m0[1] + 0.3)) + ramp(t, m1[1], m1[1] + 0.3) * (1 - ramp(t, s2, s2 + 0.3)),
              right=0.25 + 1.0 * ramp(t, s2, s2 + 0.4), hop=hop_at(t, 0.4, 10, 1.0), look=0.6)
        if bx < 1200: bunny_t(ctx, T, x=bx, hop=hb, wave=2.0 if t > s2 + 0.2 else None)
    elif s == 3:
        # what is taking turns: two cards, 1 = my turn, 2 = your turn
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        playroom(ctx, T)
        titles(ctx, t, [(TXT["lesson_t"], MATTC, 0.0)])
        pills(ctx, t, [(TXT["what"], PURP, 0.3, m0[1] - 0.05), (TXT["take"], GREEN, m0[1], s1 - 0.05),
                       (TXT["first"], MATTC, m1[1], m1[2] - 0.05), (TXT["then"], BUNC, m1[2], s2 - 0.05),
                       (TXT["mythen"], PURP, s2, dur + 1)], y=650)
        if t < s1:
            pop(ctx, 540, CARY, 1.0, 1.0, lambda c: toy_car(c, T), 1 - ramp(t, s1 - 0.4, s1))
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 540, 1200, 200, n=8, life=1.8)
        kl = kfrom(t, m1[1] - 0.1, 0.45); kr = kfrom(t, m1[2] - 0.1, 0.45)
        ll = beat(t, [m1[1] + 0.1, m2[0] + 0.1], 1.3); lr = beat(t, [m1[2] + 0.1, m2[1] + 0.1], 1.3)
        glow(ctx, 330, 930, 230, 0.6 * ll, T, "#CFF5EF"); glow(ctx, 750, 930, 230, 0.6 * lr, T, "#FFE3EC")
        pop(ctx, 330, 930, kl, 1.0 + 0.06 * ll, lambda c: turn_card(c, T, TXT["myturn"], MATTC, "1", ll))
        pop(ctx, 750, 930, kr, 1.0 + 0.06 * lr, lambda c: turn_card(c, T, TXT["yourturn_c"], BUNC, "2", lr))
        if kr > 0:
            draw_at(ctx, 540 + 8 * math.sin(T * 4), 930, lambda c: arrow(c, pi / 2, "#B79BE0"), 0.55, kr)
        mattw(ctx, T, t, mo, look=0.5, hop=hop_at(t, m0[1], 12, 1.0) + hop_at(t, m2[0], 10, 0.9),
              right=0.25 + 1.2 * ll * ramp(t, s2, s2 + 0.2) + 1.2 * lr * ramp(t, s2, s2 + 0.2))
        bunny_t(ctx, T, hop=hop_at(t, m0[1], 12, 1.0) + hop_at(t, m2[1], 12, 0.9), wave=2.3 if lr > 0.3 and t > s2 else None)
    elif s == 4:
        # example 1: Matt's turn with the red car, then "Your turn, Bunny!"
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]
        playroom(ctx, T)
        titles(ctx, t, [(TXT["car_t"], RED, 0.0)])
        pills(ctx, t, [(TXT["first_me"], MATTC, 0.3, m0[1] - 0.05), (TXT["vroom"], RED, m0[1], s1 - 0.05),
                       (TXT["done"], PURP, s1, s2 - 0.05), (TXT["yb"], BUNC, s2, dur + 1)], y=650)
        # vroom: car goes right then back; then rolls over to Bunny
        a = ease(seq(t, m0[1] - 0.1, 0.8)) - ease(seq(t, m0[2] - 0.1, 0.8))
        b = ease(seq(t, s2 + 0.6, 1.4))
        cx = 440 + 170 * a + 200 * b
        mv = seq(t, m0[1] - 0.1, 0.8) * (1 - seq(t, m0[1] + 0.7, 0.1)) + seq(t, m0[2] - 0.1, 0.8) * (1 - seq(t, m0[2] + 0.7, 0.1))
        speed_lines(ctx, cx, CARY, 0.8 * beat(t, [m0[1] + 0.2], 0.6), -1)
        speed_lines(ctx, cx, CARY, 0.8 * beat(t, [m0[2] + 0.2], 0.6), 1)
        speed_lines(ctx, cx, CARY, 0.8 * math.sin(pi * seq(t, s2 + 0.6, 1.4)), -1)
        draw_at(ctx, cx, CARY, lambda c: toy_car(c, T, spin=cx * 0.05), 1.15)
        if t > m0[1]: sparkles(ctx, T, T0 + m0[1], cx, CARY - 100, 120, n=6, life=1.4)
        bubble(ctx, 400, 960, TXT["yt_short"], kfrom(t, s2 - 0.1, 0.4), tail=-1, tcol=BUNC)
        mattw(ctx, T, t, mo, look=0.6, right=0.25 + 1.1 * ramp(t, m0[1] - 0.4, m0[1]) * (1 - ramp(t, s1, s1 + 0.4)) + 1.6 * ramp(t, s2, s2 + 0.3),
              hop=hop_at(t, 0.3, 12, 1.0) + 8 * mv)
        bunny_t(ctx, T, hop=hop_at(t, s2 + 1.6, 14, 1.2), wave=bwave(T) if t > s2 + 1.6 else None)
    elif s == 5:
        # Bunny says thank you and has a turn with the car
        m0 = marks(sc, 0); s1 = L[1]["start"]
        playroom(ctx, T)
        titles(ctx, t, [(TXT["car_t"], RED, 0.0)])
        pills(ctx, t, [(TXT["thanks"], BUNC, 0.3, m0[1] - 0.05), (TXT["vroom"], RED, m0[1], s1 - 0.05),
                       (TXT["feels"], GREEN, s1, dur + 1)], y=650)
        a = ease(seq(t, m0[1] - 0.1, 0.8)) - ease(seq(t, m0[2] - 0.1, 0.8))
        cx = 640 - 170 * a
        speed_lines(ctx, cx, CARY, 0.8 * beat(t, [m0[1] + 0.2], 0.6), 1)
        speed_lines(ctx, cx, CARY, 0.8 * beat(t, [m0[2] + 0.2], 0.6), -1)
        draw_at(ctx, cx, CARY, lambda c: toy_car(c, T, spin=cx * 0.05), 1.15)
        bubble(ctx, 700, 1080, TXT["thanks"], kfrom(t, 0.2, 0.4) * (1 - ramp(t, m0[1] - 0.3, m0[1])), tail=1, tcol=BUNC)
        if t > m0[1]: sparkles(ctx, T, T0 + m0[1], cx, CARY - 100, 120, n=6, life=1.4)
        floating_hearts(ctx, T, T0 + s1, 540, 1100, n=5, life=2.6)
        mattw(ctx, T, t, mo, look=0.6, left=0.25 + 2.3 * ramp(t, s1, s1 + 0.3), right=0.25 + 2.3 * ramp(t, s1, s1 + 0.3),
              hop=hop_at(t, s1, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, 0.2, 12, 1.0) + 10 * beat(t, m0[1:3], 0.6) + hop_at(t, s1, 10, 1.2),
                wave=bwave(T) if t < m0[1] - 0.2 or t > s1 else None)
    elif s in (6, 7):
        # example 2: the rainbow xylophone
        playroom(ctx, T)
        xy = (540, 1340); XS = 1.15
        if s == 6:
            s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
            titles(ctx, t, [(TXT["xylo_t"], PURP, 0.0)])
            pills(ctx, t, [(TXT["xylo"], PURP, 0.3, s1 - 0.05), (TXT["playfirst"], MATTC, s1, m1[1] - 0.05),
                           (TXT["ding"], ORNG, m1[1], s2 - 0.05), (TXT["whatsay"], PURP, s2, m2[1] - 0.05),
                           (TXT["yourturn"], YT, m2[1], dur + 1)], y=650)
            hits = m1[1:4]; bars = (0, 2, 4)
            lit = {b: beat(t, [h], 0.6) for b, h in zip(bars, hits)}
            kx = kfrom(t, 0.1, 0.5)
            glow(ctx, xy[0], xy[1] - 130, 300, 0.6 * kx * (1 - ramp(t, s1, s1 + 0.5)), T, "#EFE3FF")
            pop(ctx, xy[0], xy[1], kx, XS, lambda c: xylophone(c, T, lit))
            notes(ctx, T, t, hits, 400, 1120, (RED, GOLD, BLUE))
            hb = 0.0
            for b, h in zip(bars, hits):
                hb = max(hb, beat(t, [h], 0.5))
            # Matt's mallet taps the bars one after another
            if s1 - 0.2 < t < s2 + 0.3:
                bi = 0 if t < hits[1] - 0.3 else (2 if t < hits[2] - 0.3 else 4)
                draw_at(ctx, 540 + (-180 + bi * 72) * XS, xy[1] - (230 - 18 * bi) * XS - 50 * (1 - hb), lambda c: mallet(c, RED), 1.0,
                        ramp(t, s1 - 0.2, s1 + 0.1) * (1 - ramp(t, s2, s2 + 0.3)))
            q_cue(ctx, 540, 900, kfrom(t, m2[1] - 0.1, 0.45), T)
            mattw(ctx, T, t, mo, look=0.7, right=0.25 + 1.3 * ramp(t, s1 - 0.2, s1 + 0.1) * (1 - ramp(t, s2, s2 + 0.3)) + 0.15 * hb,
                  hop=hop_at(t, 0.3, 10, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, 0.3, 12, 1.0) + 8 * hb, wave=None)
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
            titles(ctx, t, [(TXT["xylo_t"], PURP, 0.0)])
            pills(ctx, t, [(TXT["letssee"], PURP, 0.3, m0[1] - 0.05), (TXT["yb"], BUNC, m0[1], s1 - 0.05),
                           (TXT["bplays"], BUNC, s1, m1[1] - 0.05), (TXT["dingdong"], ORNG, m1[1], s2 - 0.05),
                           (TXT["music"], GREEN, s2, dur + 1)], y=650)
            hits = m1[1:3]; bars = (5, 3)
            lit = {b: beat(t, [h], 0.6) for b, h in zip(bars, hits)}
            pop(ctx, xy[0], xy[1], 1.0, XS, lambda c: xylophone(c, T, lit))
            notes(ctx, T, t, hits, 700, 1120, (PINK, PURP))
            hb = max(beat(t, [h], 0.5) for h in hits)
            bubble(ctx, 400, 960, TXT["yb"], kfrom(t, m0[1] - 0.1, 0.4) * (1 - ramp(t, s1 - 0.2, s1 + 0.2)), tail=-1, tcol=BUNC)
            if s1 - 0.2 < t:
                bi = 5 if t < hits[1] - 0.3 else 3
                draw_at(ctx, 540 + (-180 + bi * 72) * XS, xy[1] - (230 - 18 * bi) * XS - 50 * (1 - hb), lambda c: mallet(c, PINK), 1.0, ramp(t, s1 - 0.2, s1 + 0.1))
            if t > s2: sparkles(ctx, T, T0 + s2, 540, 1150, 260, n=10, life=2.0)
            mattw(ctx, T, t, mo, look=0.7, right=0.25 + 1.4 * ramp(t, m0[1], m0[1] + 0.3) * (1 - ramp(t, s1, s1 + 0.3)),
                  left=0.25 + 2.3 * ramp(t, s2, s2 + 0.3), hop=hop_at(t, 0.3, 10, 1.0) + hop_at(t, s2, 12, 1.2))
            bunny_t(ctx, T, hop=hop_at(t, m0[1] + 0.3, 12, 1.0) + 10 * hb, wave=bwave(T) if t > s2 + 0.2 else None)
    elif s == 8:
        # example 3: Bunny draws on the easel; Matt waits, watches and cheers
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]
        playroom(ctx, T)
        titles(ctx, t, [(TXT["draw_t"], PURP, 0.0)])
        pills(ctx, t, [(TXT["draws"], BUNC, 0.3, s1 - 0.05), (TXT["waits"], MATTC, s1, m1[1] - 0.05),
                       (TXT["watches"], MATTC, m1[1], s2 - 0.05), (TXT["cheer_ok"], ORNG, s2, m2[1] - 0.05),
                       (TXT["go"], GREEN, m2[1], s3 - 0.05), (TXT["sun"], GOLD, s3, dur + 1)], y=650)
        ek = kfrom(t, 0.1, 0.5)
        p = seq(t, 1.0, s3 + 0.6 - 1.0)
        pop(ctx, 600, 1460, ek, 0.92, lambda c: easel(c, T, p))
        # crayon follows the drawing
        cx, cy = 600, 1460 - 410 * 0.92
        if 0 < p < 1:
            if p < 0.45:
                a = -pi / 2 + 2 * pi * (p / 0.45); px, py = cx + 64 * math.cos(a), cy + 64 * math.sin(a)
            else:
                q = (p - 0.55) / 0.45 if p > 0.55 else 0.0; a = int(max(0, q) * 8) * pi / 4
                px, py = cx + 115 * math.cos(a), cy + 115 * math.sin(a)
            draw_at(ctx, px, py, crayon, 0.9)
        if t > s3: sparkles(ctx, T, T0 + s3, cx, cy, 200, n=10, life=2.0)
        # Matt's little waiting hourglass, then cheering
        wk = kfrom(t, s1, 0.4) * (1 - ramp(t, s2 - 0.3, s2))
        if wk > 0:
            def hg(c):
                c.new_path(); c.arc(0, 0, 70, 0, 2 * pi); c.set_source_rgba(*hexc(PURP)); c.fill()
                draw_at(c, 0, 0, lambda cc: hourglass(cc, T), 0.7)
            pop(ctx, 330, 900, wk, 1.0, hg)
        cheer = ramp(t, m2[1] - 0.2, m2[1] + 0.2) * (1 - ramp(t, s3 + 0.5, s3 + 1.0))
        mattw(ctx, T, t, mo, look=0.9, left=0.25 + 2.4 * cheer + 0.15 * math.sin(T * 8) * cheer,
              right=0.25 + 2.4 * cheer - 0.15 * math.sin(T * 8) * cheer, hop=12 * cheer * abs(math.sin(T * 5)))
        bunny_t(ctx, T, wave=(1.6 + 0.35 * math.sin(T * 7)) if 1.0 < t < s3 + 0.6 else None,
                hop=hop_at(t, s3 + 0.6, 14, 1.2))
    elif s == 9:
        # your turn: wait, watch, cheer
        m0 = marks(sc, 0); s1 = L[1]["start"]
        playroom(ctx, T)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["wonderful"], GREEN, s1)])
        pills(ctx, t, [(TXT["yourturn"], YT, 0.3, m0[1] - 0.05), (TXT["friend"], PURP, m0[1], m0[2] - 0.05),
                       (TXT["wait"], PURP, m0[2], m0[3] - 0.05), (TXT["watch"], BLUE, m0[3], m0[4] - 0.05),
                       (TXT["cheer"], ORNG, m0[4], s1 - 0.05), (TXT["wonderful"], GREEN, s1, dur + 1)], y=650)
        a1 = kfrom(t, m0[2] - 0.1, 0.4) * (1 - ramp(t, m0[3] - 0.3, m0[3]))
        a2 = kfrom(t, m0[3] - 0.1, 0.4) * (1 - ramp(t, m0[4] - 0.3, m0[4]))
        a3 = kfrom(t, m0[4] - 0.1, 0.4) * (1 - ramp(t, s1 - 0.2, s1 + 0.2))
        ctx.save(); ctx.translate(540, 950); ctx.scale(1.45, 1.45)
        act_cue(ctx, 0, 0, a1, T, lambda c: hourglass(c, T), PURP)
        act_cue(ctx, 0, 0, a2, T, lambda c: eyes_icon(c, T), BLUE)
        act_cue(ctx, 0, 0, a3, T, lambda c: hands(c, abs(math.sin(T * 5))), "#FFC94D")
        ctx.restore()
        if t < m0[2]:
            pop(ctx, 540, CARY, kfrom(t, 0.2, 0.5), 0.8, lambda c: toy_car(c, T), 1 - ramp(t, m0[2] - 0.4, m0[2]))
        if t > s1: sparkles(ctx, T, T0 + s1, 540, 950, 240, n=10, life=2.0)
        cheer = ramp(t, m0[4], m0[4] + 0.3)
        mattw(ctx, T, t, mo, look=0.5, left=0.25 + 2.3 * cheer, right=0.25 + 2.3 * cheer, hop=hop_at(t, m0[4], 14, 2.0) + hop_at(t, s1, 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[4], 14, 2.0) + hop_at(t, s1, 10, 1.0), wave=bwave(T) if t > m0[4] else None)
    elif s in (10, 11):
        # the turn-arrow game
        playroom(ctx, T)
        sp = (540, 960)
        if s == 10:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
            titles(ctx, t, [(TXT["game_t"], ORNG, 0.0)])
            pills(ctx, t, [(TXT["game_t"], ORNG, 0.3, m0[1] - 0.05), (TXT["arrow"], PURP, m0[1], s1 - 0.05),
                           (TXT["round"], PURP, s1, m1[1] - 0.05), (TXT["who"], PURP, m1[1], m1[2] - 0.05),
                           (TXT["yourturn"], YT, m1[2], dur + 1)], y=650)
            p = seq(t, s1, m1[1] - 0.2 - s1)
            ang = 0.25 * math.sin(T * 2) * (1 - ramp(t, s1 - 0.3, s1)) + ease(p) * (4 * 2 * pi + pi / 2)
            ll = 0.8 * beat(t, [m0[1] + 0.4], 1.2); lr = ll
            pop(ctx, sp[0], sp[1], kfrom(t, 0.1, 0.5), 1.0, lambda c: spinner(c, T, ang, ll, lr))
            q_cue(ctx, 850, 800, kfrom(t, m1[2] - 0.1, 0.45), T)
            mattw(ctx, T, t, mo, look=0.5, hop=hop_at(t, 0.3, 10, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, 0.3, 12, 1.0))
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
            titles(ctx, t, [(TXT["game_t"], ORNG, 0.0)])
            pills(ctx, t, [(TXT["letssee"], PURP, 0.3, m0[1] - 0.05), (TXT["bturn"], BUNC, m0[1], s1 - 0.05),
                           (TXT["round"], PURP, s1, m1[1] - 0.05), (TXT["mturn"], MATTC, m1[1], s2 - 0.05),
                           (TXT["love"], GREEN, s2, dur + 1)], y=650)
            p = seq(t, s1, m1[1] - 0.2 - s1)
            ang = pi / 2 + ease(p) * (3 * 2 * pi + pi)
            lr = ramp(t, m0[1] - 0.2, m0[1]) * (1 - ramp(t, s1, s1 + 0.2))
            ll = ramp(t, m1[1] - 0.2, m1[1])
            pop(ctx, sp[0], sp[1], 1.0, 1.0, lambda c: spinner(c, T, ang, ll, lr))
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 760, 960, 160, n=8, life=1.8)
            if t > m1[1]: sparkles(ctx, T, T0 + m1[1], 320, 960, 160, n=8, life=1.8)
            floating_hearts(ctx, T, T0 + s2, 540, 1150, n=5, life=2.6)
            mattw(ctx, T, t, mo, look=0.5, hop=hop_at(t, m1[1], 16, 1.4), left=0.25 + 2.2 * ramp(t, m1[1], m1[1] + 0.3),
                  right=0.25 + 2.2 * ramp(t, m1[1], m1[1] + 0.3))
            bunny_t(ctx, T, hop=hop_at(t, m0[1], 16, 1.4), wave=bwave(T) if m0[1] < t < s1 + 0.3 or t > s2 else None)
    elif s == 12:
        # recap: four cards appear one by one
        m0 = marks(sc, 0); s1 = L[1]["start"]
        playroom(ctx, T)
        titles(ctx, t, [(TXT["rem_t"], PURP, 0.0)])
        pills(ctx, t, [(TXT["rem_t"], PURP, 0.3, m0[1] - 0.05), (TXT["fun"], GREEN, s1, dur + 1)], y=650)
        icons = (icon_my, icon_your, icon_wait, icon_thanks); cols = (MATTC, BUNC, PURP, ORNG)
        pos = ((395, 860), (705, 860), (395, 1185), (705, 1185))
        for i in range(4):
            k = kfrom(t, m0[i + 1] - 0.1, 0.45)
            lit = beat(t, [m0[i + 1] + 0.1], 1.2)
            pop(ctx, pos[i][0], pos[i][1], k, 0.8 * (1 + 0.06 * lit),
                lambda c, i=i, lit=lit: word_card(c, T, TXT["cards"][i], cols[i], icons[i]))
        if t > s1: sparkles(ctx, T, T0 + s1, 540, 1000, 300, n=10, life=2.0)
        mattw(ctx, T, t, mo, x=140, look=0.5, hop=hop_at(t, s1, 12, 1.2), wave_on=ramp(t, s1, s1 + 0.3))
        bunny_t(ctx, T, x=930, hop=hop_at(t, s1, 12, 1.2) + 6 * beat(t, m0[1:5], 0.6))
    else:
        # goodbye: the rain stops, a rainbow in the window
        m0 = marks(sc, 0); s1 = L[1]["start"]
        bw = ramp(t, 0.2, 2.0)
        playroom(ctx, T, rain=1 - bw, bow=bw)
        titles(ctx, t, [(TXT["bye_t"], MATTC, 0.0)])
        pills(ctx, t, [(TXT["stopped"], BLUE, 0.3, m0[0] + 2.0), (TXT["rainbow"], PURP, m0[0] + 2.0, m0[1] - 0.05),
                       (TXT["bye"], PINK, m0[1], dur + 1)], y=650)
        glow(ctx, 285, 335, 280, 0.6 * beat(t, [m0[0] + 2.2], 2.2), T, "#FFF2B8")
        draw_at(ctx, 540, CARY, lambda c: toy_car(c, T), 0.9)
        floating_hearts(ctx, T, T0 + m0[1], 540, 1150, n=6, life=3.0)
        if t > s1: sparkles(ctx, T, T0 + s1, 540, 1000, 300, n=10, life=2.2)
        mattw(ctx, T, t, mo, look=0.4, wave_on=ramp(t, m0[1] - 0.2, m0[1] + 0.2), hop=hop_at(t, m0[1], 10, 1.2))
        bunny_t(ctx, T, wave=bwave(T) if t > m0[1] else None, hop=hop_at(t, m0[1] + 0.2, 12, 1.2))
