"""Episode 29: The Five Senses with Matt — a tiny gentle story at an orchard picnic.
On a gingham picnic blanket under the apple trees, Matt and Bunny find a purple
surprise box with a big yellow bow. What is inside? They use their five senses to
find out: eyes (Matt peeks in the little window: something red and round), ears
(Bunny gently shakes the box: bump, bump, roll!), nose (sniff, sniff: it smells
sweet), hands (smooth, round, with a little stem). One, two, three, they open it:
apples! One for Matt, one for Bunny, and a pretend bite with the tongue (crunch!).
Then a "Which sense?" game with a ringing bell and a pretty flower, a recap with
five cards, and a sunny goodbye sharing apples."""
from lib import *

TITLE = "The Five Senses with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn about our five senses!"),
    (1, N, "Look! A surprise box!|What is inside?"),
    (2, N, "We have five senses.|We see,|hear,|smell,|touch,|and taste!"),
    (2, M, "Let's use our senses to find out!"),
    (3, N, "First, our eyes.|We see with our eyes."),
    (3, N, "Matt peeks in the little window.|Something red!|Something round!"),
    (3, M, "I see something red!"),
    (4, N, "Next, our ears.|We hear with our ears."),
    (4, N, "Bunny shakes the box, gently.|Bump,|bump,|roll!"),
    (4, M, "It rolls! It must be round!"),
    (5, N, "Now, our nose.|We smell with our nose."),
    (5, N, "Sniff, sniff.|Mmm!|It smells sweet!"),
    (5, N, "Your turn!|Sniff, sniff!|Great job!"),
    (6, N, "Then, our hands.|We touch with our hands."),
    (6, N, "Matt reaches in.|It is smooth.|It is round.|It has a little stem!"),
    (6, M, "I know what it is!"),
    (7, N, "Let's open the box!|One,|two,|three!"),
    (7, M, "Apples!"),
    (7, N, "Red, shiny apples!|One for Matt,|one for Bunny!"),
    (8, N, "Last, our tongue.|We taste with our tongue."),
    (8, N, "Your turn!|Take a pretend bite.|Crunch!|Great job!"),
    (8, M, "Mmm! Sweet and yummy!"),
    (9, N, "Let's play a game!|Which sense do we use?"),
    (9, N, "Ding, ding!|A little bell.|Which sense?|Your turn!"),
    (10, N, "Hmm...|Ears!|We hear the bell!"),
    (10, N, "A pretty flower.|Which sense?|Your turn!"),
    (10, N, "Hmm...|Nose!|We smell the flower!"),
    (10, M, "You are so smart!"),
    (11, N, "Let's remember!|Eyes see.|Ears hear.|Nose smells.|Hands touch.|Tongue tastes."),
    (11, M, "Five senses! Hooray!"),
    (12, N, "Apples to share,|on a sunny day."),
    (12, N, "Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Five Senses", hook="What is inside?", five="Our five senses!", surprise="A surprise box!",
    have5="We have five senses", senses=["See", "Hear", "Smell", "Touch", "Taste"],
    see="We see!", hear="We hear!", smell="We smell!", touch="We touch!", taste="And taste!", findout="Let's find out!",
    eyes_t="Eyes", first="First, our eyes", seewith="We see with our eyes", peek="Peek in the window...",
    red="Something red!", round="Something round!", iseered="I see something red!",
    ears_t="Ears", next="Next, our ears", hearwith="We hear with our ears", shake="Shake it gently...",
    bump="Bump!", roll="Roll!", rolls="It rolls! It's round!",
    nose_t="Nose", now="Now, our nose", smellwith="We smell with our nose", sniff="Sniff, sniff...", mmm="Mmm!",
    sweet="It smells sweet!", yourturn="Your Turn!", great="Great job!", great_t="Great Job!",
    hands_t="Hands", then="Then, our hands", touchwith="We touch with our hands", reach="Matt reaches in...",
    smooth="It is smooth", round2="It is round", stem="It has a little stem!", iknow="I know what it is!",
    open_t="Open It!", open="Let's open the box!", nums=["1", "2", "3"], apples="Apples!", shiny="Red, shiny apples!",
    formatt="One for Matt", forbunny="One for Bunny!",
    tongue_t="Tongue", last="Last, our tongue", tastewith="We taste with our tongue", bite="Take a pretend bite",
    crunch="Crunch!", yummy="Sweet and yummy!",
    game_t="Which Sense?", game="Let's play a game!", which="Which sense?", ding="Ding, ding!", bell="A little bell",
    hmm="Hmm...", ears="Ears!", hearbell="We hear the bell!", flower="A pretty flower", nose="Nose!",
    smellflower="We smell the flower!", smart="You are so smart!",
    rem_t="Let's Remember!", rem=["Eyes see", "Ears hear", "Nose smells", "Hands touch", "Tongue tastes"],
    hooray="Five senses! Hooray!",
    bye_t="Bye-Bye, Friends!", share="Apples to share", sunny="On a sunny day!", bye="Bye-bye, friends!",
)

# ---------------- small helpers ----------------
def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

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

def q_cue(ctx, x, y, k, T, s=1.0):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 78, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(9); c.stroke()
        text(c, "?", 0, 38, 112, YT)
    glow(ctx, x, y, 130 * s, 0.6 * k, T, "#FFE3EC")
    pop(ctx, x, y, k, s * (1 + 0.06 * math.sin(T * 2 * pi * 0.9)), d)

def act_cue(ctx, x, y, k, T, f, col):
    """'your turn' action badge: a soft colored circle with a white action symbol"""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 110, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill_preserve()
        c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(10); c.stroke()
        f(c)
    glow(ctx, x, y, 170, 0.6 * k, T, "#FFF2B8")
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

def label_tag(ctx, x, y, s, col, k, maxw=220, size=44):
    def d(c):
        c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        w = min(c.text_extents(s).x_advance, maxw) + 34
        rrect(c, -w / 2, -32, w, 64, 32); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(col)); c.set_line_width(5); c.stroke()
        fit_text(c, s, 0, 15, size, maxw, col)
    pop(ctx, x, y, k, 1.0, d)

def fly(ctx, t, t0, d, p0, p1, f, s0=1.0, s1=0.6, arc_h=220):
    p = seq(t, t0, d)
    if p <= 0: return 0.0
    e = ease(p)
    x = lerp(p0[0], p1[0], e); y = lerp(p0[1], p1[1], e) - arc_h * math.sin(pi * e)
    if p < 1: draw_at(ctx, x, y, f, lerp(s0, s1, e), 1.0)
    return p


# ---------------- colors and layout ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, TEAL, PURP, RED = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                      "#E89A12", "#1E9AA0", "#8A5CC8", "#E5533D")
MX, MS = 170, 0.7
BX, BS = 870, 0.5
BOXX = 540
SCOL = [BLUE, ORNG, PINK, GREEN, RED]          # eyes, ears, nose, hands, tongue
CARD_L, CARD_R, CARD_Y = 380, 740, 870        # sense card (left) and clue card (right)

# ---------------- Matt and Bunny ----------------
def mattw(ctx, T, mo, x=MX, s=MS, left=0.25, right=0.25, hop=0.0, look=0.0, wave_on=0.0, hold=None, sniff=0.0):
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)
    bob = math.sin(T * 2.2) * 4
    if sniff > 0:
        ctx.save(); ctx.translate(x, GROUND - hop); ctx.scale(s, s); ctx.translate(0, bob)
        ellipse(ctx, look * 8, -442, 16, 12); ctx.set_source_rgba(*hexc("#F07A8C", 0.7 * sniff)); ctx.fill()
        ctx.restore()
    if hold is not None:
        f, hs = hold
        hx_ = x + (78 + math.sin(r) * 150) * s
        hy_ = GROUND - hop + (-310 + math.cos(r) * 150 + bob) * s
        draw_at(ctx, hx_ + 4, hy_ - 40 * hs, f, hs)

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None, hold=None):
    bunny(ctx, x, GROUND, s, T, wave=wave, hop=hop, flip=True)
    if hold is not None:
        f, hs = hold
        bob = math.sin(T * 2.2 + 1.3) * 4
        draw_at(ctx, x - 52 * s * 2, GROUND - hop + (-150 + bob) * s, f, hs)

# ---------------- the orchard ----------------
_rng = np.random.default_rng(29)
TREE_APPLES = [(float(a), float(r)) for a, r in zip(_rng.uniform(0, 2 * pi, 9), _rng.uniform(0.25, 0.8, 9))]
GRASS_FL = [(int(x), int(y)) for x, y in zip(_rng.uniform(20, 1060, 22), _rng.uniform(1700, 1900, 22))]

def apple_tree(ctx, x, y, s, T, seed=0):
    rrect(ctx, x - 26 * s, y - 260 * s, 52 * s, 260 * s, 16 * s); fs(ctx, "#9A6A44", "#6E4A2E", 4)
    sway = math.sin(T * 0.9 + seed) * 4
    for dx, dy, r, col in ((-110, -330, 120, "#5DAE4F"), (110, -330, 120, "#5DAE4F"), (0, -430, 150, "#6BBF5A"),
                           (-60, -300, 110, "#6BBF5A"), (70, -290, 105, "#78C865")):
        ctx.new_path(); ctx.arc(x + (dx + sway) * s, y + dy * s, r * s, 0, 2 * pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    for i, (a, rr) in enumerate(TREE_APPLES):
        ax = x + (sway + math.cos(a + seed) * 170 * rr) * s; ay = y + (-370 + math.sin(a + seed) * 120 * rr) * s
        ctx.new_path(); ctx.arc(ax, ay, 20 * s, 0, 2 * pi); ctx.set_source_rgba(*hexc("#E5333D")); ctx.fill()
        ctx.new_path(); ctx.arc(ax - 6 * s, ay - 7 * s, 6 * s, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()

def blanket(ctx):
    pts = [(230, 1410), (850, 1410), (1010, 1700), (70, 1700)]
    def path():
        ctx.new_path(); ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.close_path()
    path(); ctx.set_source_rgba(*hexc("#FFF6EE")); ctx.fill()
    ctx.save(); path(); ctx.clip()
    for i in range(-2, 16):          # converging stripes
        xt = 230 + i * 62; xb = 70 + i * 94.5
        ctx.new_path(); ctx.move_to(xt, 1410); ctx.line_to(xt + 31, 1410); ctx.line_to(xb + 47, 1700); ctx.line_to(xb, 1700); ctx.close_path()
        ctx.set_source_rgba(*hexc("#F07A84", 0.55)); ctx.fill()
    for j in range(6):
        y0 = 1410 + j * 50 + j * j * 1.5
        ctx.rectangle(0, y0, W, 24 + j * 2); ctx.set_source_rgba(*hexc("#F07A84", 0.45)); ctx.fill()
    ctx.restore()
    path(); ctx.set_source_rgba(*hexc("#C9505A", 0.6)); ctx.set_line_width(5); ctx.stroke()

def orchard(ctx, T, cloth=True):
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc("#AEE0FA")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF6E2")[:3])
    ctx.set_source(g); ctx.paint()
    for r, a in ((170, 0.12), (125, 0.2)):
        ctx.new_path(); ctx.arc(560, 210, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(560, 210, 85, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    for x0, y, s, sp in ((120, 420, 0.8, 7), (760, 360, 0.7, 5), (420, 560, 0.55, 6)):
        x = (x0 + T * sp) % 1450 - 200
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1250); ctx.curve_to(260, 1170, 520, 1200, 700, 1250); ctx.curve_to(850, 1190, 980, 1180, 1080, 1230)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#B7E0A6")); ctx.fill()
    for x, y, s, sd in ((330, 1270, 0.45, 1.0), (760, 1260, 0.42, 2.0)):
        apple_tree(ctx, x, y, s, T, sd)
    ctx.new_path(); ctx.move_to(0, 1360); ctx.curve_to(300, 1320, 700, 1340, 1080, 1370)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#8FD07A")); ctx.fill()
    apple_tree(ctx, 30, 1420, 0.95, T, 3.0)
    apple_tree(ctx, 1060, 1420, 0.95, T, 4.0)
    if cloth: blanket(ctx)
    for i, (x, y) in enumerate(GRASS_FL):
        c = ("#FFFFFF", "#FFD3E0", "#FFF3A0")[i % 3]
        sway = math.sin(T * 1.2 + i) * 2
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + sway + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.new_path(); ctx.arc(x + sway, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()

# ---------------- props ----------------
def apple(c, bite=0.0, col="#E5333D"):
    """a shiny red apple about 150 px tall, centred on the origin"""
    c.new_path(); c.move_to(0, -48)
    c.curve_to(40, -78, 92, -55, 88, 5); c.curve_to(85, 60, 40, 88, 0, 72)
    c.curve_to(-40, 88, -85, 60, -88, 5); c.curve_to(-92, -55, -40, -78, 0, -48); c.close_path()
    fs(c, col, "#8A2A25", 6)
    c.new_path(); c.move_to(0, -48); c.curve_to(-4, -70, 4, -88, 12, -100)
    c.set_source_rgba(*hexc("#7A4A2E")); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ellipse(c, 36, -82, 30, 13, -0.4); fs(c, "#5DB34B", "#2E6E2A", 4)
    ellipse(c, -46, -20, 14, 24, 0.4); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    if bite > 0:
        k = ease_out(bite)
        for dy, r in ((-22, 26), (6, 30), (34, 24)):
            c.new_path(); c.arc(92, dy, r * k, 0, 2 * pi); c.set_source_rgba(*hexc("#FFF3D6")); c.fill_preserve()
            c.set_source_rgba(*hexc("#E8C98A")); c.set_line_width(3); c.stroke()
        for dy in (-12, 18):
            ellipse(c, 76, dy, 3, 6); c.set_source_rgba(*hexc("#5A3A22", k)); c.fill()

def bow(c, T):
    w = 1 + 0.04 * math.sin(T * 3)
    for sgn in (-1, 1):
        ellipse(c, sgn * 52 * w, -18, 52, 30, sgn * -0.35); fs(c, "#FFD23F", "#B8860B", 5)
        ellipse(c, sgn * 52 * w, -18, 26, 13, sgn * -0.35); c.set_source_rgba(*hexc("#F2B705")); c.fill()
    c.new_path(); c.arc(0, -12, 22, 0, 2 * pi); fs(c, "#FFC21A", "#B8860B", 5)

def gift(c, T, lid=0.0, peek=0.0, apples=0.0, glow_win=0.0):
    """surprise box, origin at its bottom centre; lid 0..1 opens it"""
    if apples > 0:
        for dx, dy, rot in ((-55, -215, -0.2), (55, -210, 0.25), (0, -240, 0.05)):
            draw_at(c, dx, dy + 30 * (1 - ease_out(apples)), lambda cc: apple(cc), 0.62, 1.0, rot)
    rrect(c, -130, -200, 260, 200, 26); fs(c, "#8A6BE0", "#4A3290", 6)
    c.save(); rrect(c, -130, -200, 260, 200, 26); c.clip()
    for i in range(6):
        c.new_path(); c.arc(-100 + i * 48, -40 - (i % 2) * 90, 12, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    c.rectangle(-22, -200, 44, 200); c.set_source_rgba(*hexc("#FFD23F")); c.fill()
    c.restore()
    # little round window on the front (left of the ribbon)
    wx, wy = -76, -100
    if glow_win > 0:
        c.new_path(); c.arc(wx, wy, 56, 0, 2 * pi); c.set_source_rgba(*hexc("#FFF2B8", 0.7 * glow_win)); c.fill()
    c.new_path(); c.arc(wx, wy, 36, 0, 2 * pi); fs(c, "#3A2A5C", "#FFFFFF", 7)
    if peek > 0:
        c.save(); c.new_path(); c.arc(wx, wy, 33, 0, 2 * pi); c.clip()
        c.new_path(); c.arc(wx + 8, wy + 14, 28, 0, 2 * pi); c.set_source_rgba(*hexc("#E5333D", peek)); c.fill()
        c.restore()
    # lid
    c.save()
    c.translate(-145, -195); c.rotate(-1.25 * ease_out(lid)); c.translate(145, 195)
    if True:
        c.push_group()
        rrect(c, -146, -240, 292, 52, 20); fs(c, "#9C80EE", "#4A3290", 6)
        c.rectangle(-22, -240, 44, 52); c.set_source_rgba(*hexc("#FFD23F")); c.fill()
        c.save(); c.translate(0, -240); bow(c, T); c.restore()
        c.pop_group_to_source(); c.paint_with_alpha(1 - ramp(lid, 0.35, 0.9))
    c.restore()

def icon_eye(c, T=0.0):
    b = 1.0 if (T % 3.3) > 0.16 else 0.15
    c.save(); c.scale(1, b)
    c.new_path(); c.move_to(-110, 0); c.curve_to(-60, -78, 60, -78, 110, 0); c.curve_to(60, 78, -60, 78, -110, 0); c.close_path()
    fs(c, "#FFFFFF", "#3A3348", 7)
    c.new_path(); c.arc(0, 0, 46, 0, 2 * pi); c.set_source_rgba(*hexc("#4F8FD8")); c.fill()
    c.new_path(); c.arc(0, 0, 22, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
    c.new_path(); c.arc(-14, -14, 10, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
    c.restore()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc("#3A3348")); c.set_line_width(8)
    for a in (-0.5, 0.0, 0.5):
        x0 = 70 * math.sin(a); y0 = -58 * b
        c.new_path(); c.move_to(x0, y0); c.line_to(x0 + 22 * math.sin(a), y0 - 26); c.stroke()

def icon_ear(c, T=0.0):
    ellipse(c, 0, 0, 72, 104); fs(c, SKIN, SKIN_D, 6)
    c.new_path(); c.arc(4, -14, 44, pi * 0.95, pi * 2.35)
    c.set_source_rgba(*hexc(SKIN_D)); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ellipse(c, 6, 40, 18, 24); c.set_source_rgba(*hexc(SKIN_D, 0.8)); c.fill()

def icon_nose(c, T=0.0):
    c.new_path(); c.move_to(-26, -100); c.curve_to(-30, -40, -60, 0, -70, 30); c.curve_to(-80, 80, 80, 80, 70, 30)
    c.curve_to(60, 0, 30, -40, 26, -100); c.close_path(); fs(c, SKIN, SKIN_D, 6)
    for sx in (-30, 30):
        ellipse(c, sx, 50, 15, 10, sx * 0.01); c.set_source_rgba(*hexc("#8A5A40")); c.fill()
    ellipse(c, -10, -20, 10, 30, 0.1); c.set_source_rgba(1, 1, 1, 0.35); c.fill()

def icon_hand(c, T=0.0):
    c.save(); c.translate(0, 20)
    rrect(c, -55, -30, 110, 115, 38); fs(c, SKIN, SKIN_D, 5)
    for dx, hh in ((-38, 80), (-13, 98), (13, 98), (38, 82)):
        rrect(c, dx - 12, -30 - hh, 24, hh + 22, 12); fs(c, SKIN, SKIN_D, 4)
    c.save(); c.translate(-62, 20); c.rotate(0.55); rrect(c, -12, -45, 24, 75, 12); fs(c, SKIN, SKIN_D, 4); c.restore()
    c.restore()

def icon_tongue(c, T=0.0):
    c.new_path(); c.move_to(-100, -30); c.curve_to(-60, -10, 60, -10, 100, -30); c.curve_to(90, 70, -90, 70, -100, -30); c.close_path()
    fs(c, "#8A3B3B", "#5A2222", 6)
    c.save(); c.new_path(); c.move_to(-100, -30); c.curve_to(-60, -10, 60, -10, 100, -30); c.curve_to(90, 70, -90, 70, -100, -30); c.close_path(); c.clip()
    c.rectangle(-100, -40, 200, 30); c.set_source_rgba(1, 1, 1, 1); c.fill()
    ellipse(c, 0, 50, 60, 38); c.set_source_rgba(*hexc("#F2899A")); c.fill()
    c.new_path(); c.move_to(0, 20); c.line_to(0, 55); c.set_source_rgba(*hexc("#D86A7C")); c.set_line_width(5); c.stroke()
    c.restore()

ICONS = [icon_eye, icon_ear, icon_nose, icon_hand, icon_tongue]

def icon_card(c, f, col, T, r=150, lit=0.0):
    c.new_path(); c.arc(6, 10, r, 0, 2 * pi); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(10 + 4 * lit); c.stroke()
    draw_at(c, 0, 0, lambda cc: f(cc, T), r / 140)

def sense_card(ctx, i, x, y, k, T, s=1.0, lit=0.0, label=True):
    """sense icon in a round card with its word underneath; size about 240 px at s=1"""
    if k <= 0: return
    if lit > 0: glow(ctx, x, y, 160 * s, min(1, lit), T, "#FFF2B8")
    pop(ctx, x, y + 6 * math.sin(T * 2 + i), k, s * (1 + 0.05 * min(1, lit)), lambda c: icon_card(c, ICONS[i], SCOL[i], T, 120, min(1, lit)))
    if label: label_tag(ctx, x, y + 148 * s + 8, TXT["senses"][i], SCOL[i], k, size=46)

def sound_waves(c, T, k=1.0, col="#E0742A"):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(3):
        p = (T * 1.5 + i / 3) % 1.0
        c.new_path(); c.arc(0, 0, 40 + 60 * i + 10 * p, -0.6, 0.6)
        c.set_source_rgba(*hexc(col, k * (1 - 0.5 * p))); c.set_line_width(12); c.stroke()

def smell_lines(c, T, k=1.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(3):
        xx = (i - 1) * 60
        c.new_path()
        for j in range(14):
            yy = -j * 14
            c.line_to(xx + 14 * math.sin(j * 0.8 - T * 4 + i), yy)
        c.set_source_rgba(*hexc("#FF8FB1", 0.85 * k)); c.set_line_width(12); c.stroke()
        p = (T * 0.5 + i * 0.33) % 1.0
        heart(c, xx + 10 * math.sin(T * 2 + i), -200 - 60 * p, 13)
        c.set_source_rgba(*hexc("#FF7A9A", k * math.sin(p * pi))); c.fill()

def bell(c, T, ring=0.0):
    c.save(); c.translate(0, -100); c.rotate(0.28 * ring * math.sin(T * 14)); c.translate(0, 100)
    c.new_path(); c.arc(0, -112, 16, 0, 2 * pi); fs(c, "#E8A10F", "#9A6B10", 5)
    c.new_path(); c.move_to(-90, 50); c.curve_to(-80, -20, -75, -100, 0, -100); c.curve_to(75, -100, 80, -20, 90, 50)
    c.curve_to(100, 60, 100, 75, 90, 80); c.line_to(-90, 80); c.curve_to(-100, 75, -100, 60, -90, 50); c.close_path()
    fs(c, "#FFCB3D", "#9A6B10", 6)
    ellipse(c, -38, -30, 12, 34, 0.2); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    rrect(c, -92, 52, 184, 16, 8); c.set_source_rgba(*hexc("#F2A900")); c.fill()
    c.new_path(); c.arc(0, 98, 20, 0, 2 * pi); fs(c, "#E8A10F", "#9A6B10", 5)
    c.restore()

def tulip(c, T):
    c.new_path(); c.move_to(0, 130); c.curve_to(6, 60, -6, 0, 0, -30)
    c.set_source_rgba(*hexc("#4E9F3D")); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ellipse(c, -40, 80, 44, 16, -0.6); c.set_source_rgba(*hexc("#5DB34B")); c.fill()
    ellipse(c, 40, 60, 44, 16, 0.6); c.set_source_rgba(*hexc("#5DB34B")); c.fill()
    for k in range(6):
        a = k * pi / 3 + T * 0.2
        ellipse(c, 40 * math.cos(a), -70 + 40 * math.sin(a), 36, 22, a); fs(c, "#FF8FB1", "#C0507A", 4)
    c.new_path(); c.arc(0, -70, 26, 0, 2 * pi); fs(c, "#FFD23F", "#C08A10", 4)

def mystery_card(c, T, smooth=0.0, rnd=0.0, stem=0.0):
    """clue card for touch: becomes an apple shape step by step"""
    c.new_path(); c.arc(0, 0, 120, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(GREEN)); c.set_line_width(10); c.stroke()
    if rnd > 0:
        c.new_path(); c.arc(0, 12, 62, 0, 2 * pi); c.set_source_rgba(*hexc("#B9A9E8", ease_out(rnd))); c.fill()
    if smooth > 0:
        ellipse(c, -24, -8, 12, 22, 0.4); c.set_source_rgba(1, 1, 1, 0.9 * smooth); c.fill()
        for i in range(3):
            star(c, -60 + i * 60, -78 + (i % 2) * 18, 10, T); c.set_source_rgba(*hexc("#FFD45A", smooth * (0.6 + 0.4 * math.sin(T * 4 + i)))); c.fill()
    if stem > 0:
        k = ease_out(stem)
        c.new_path(); c.move_to(0, -48); c.line_to(6, -48 - 36 * k)
        c.set_source_rgba(*hexc("#7A4A2E")); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        ellipse(c, 26, -76, 22 * k, 10 * k, -0.4); c.set_source_rgba(*hexc("#5DB34B")); c.fill()

def peek_view(c, T, red=0.0, rnd=0.0):
    """what Matt sees through the little window"""
    c.new_path(); c.arc(0, 0, 120, 0, 2 * pi); c.set_source_rgba(*hexc("#3A2A5C")); c.fill_preserve()
    c.set_source_rgba(*hexc(BLUE)); c.set_line_width(10); c.stroke()
    c.save(); c.new_path(); c.arc(0, 0, 112, 0, 2 * pi); c.clip()
    for i in range(5):
        c.new_path(); c.arc(-70 + i * 35, -70 + (i % 2) * 20, 4, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.4); c.fill()
    if red > 0:
        rr = 70 + 6 * rnd
        c.new_path(); c.arc(10, 40, rr, 0, 2 * pi); c.set_source_rgba(*hexc("#E5333D", red)); c.fill()
        if rnd > 0:
            c.new_path(); c.arc(10, 40, rr, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.8 * rnd); c.set_line_width(6); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
        ellipse(c, -20, 10, 10, 18, 0.4); c.set_source_rgba(1, 1, 1, 0.5 * red); c.fill()
    c.restore()

def big_num(c, s, col):
    c.new_path(); c.arc(0, 0, 95, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(10); c.stroke()
    text(c, s, 0, 42, 130, "#FFFFFF")

def crumbs(ctx, T, t0, cx, cy, n=7, life=1.0):
    if T < t0: return
    tt = T - t0
    if tt > life: return
    p = tt / life
    for i in range(n):
        a = -pi / 2 + (i - n / 2) * 0.35
        x = cx + math.cos(a) * 90 * p + (i - 3) * 6; y = cy + math.sin(a) * 70 * p + 120 * p * p
        ctx.new_path(); ctx.arc(x, y, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE9B8", 1 - p)); ctx.fill()

def box_at(ctx, T, lid=0.0, peek=0.0, apples=0.0, glow_win=0.0, rot=0.0, dx=0.0, s=1.0, lift=0.0):
    draw_at(ctx, BOXX + dx, 1490 - lift, lambda c: gift(c, T, lid, peek, apples, glow_win), s, 1.0, rot)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a purple surprise box with a big yellow bow and a glowing question mark
        s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
        orchard(ctx, T)
        bounce = abs(math.sin(T * 3.0)) * 0.06
        glow(ctx, 540, 1330, 260, 0.6 + 0.2 * math.sin(T * 3), T, "#FFF2B8")
        box_at(ctx, T, lid=bounce, s=1.15, lift=10 * abs(math.sin(T * 3.0)))
        q_cue(ctx, 540, 950, kfrom(t, 0.0, 0.45), T, 1.35)
        sparkles(ctx, T, T0 + 0.1, 540, 1250, 230, n=8, life=2.0)
        if t > 2.0: sparkles(ctx, T, T0 + 2.0, 540, 950, 200, n=8, life=2.0)
        if t > m2[0]: sparkles(ctx, T, T0 + m2[0], 540, 1250, 230, n=8, life=2.0)
        title(ctx, TXT["title"], t, PURP)
        pills(ctx, t, [(TXT["hook"], PURP, 0.2, s1 - 0.05), (TXT["five"], GREEN, s1, s2 - 0.05),
                       (TXT["surprise"], PURP, s2, m2[1] - 0.05), (TXT["hook"], PURP, m2[1], dur + 1)], y=650)
        mattw(ctx, T, mo, wave_on=1.0 - ramp(t, s1 + 0.4, s1 + 0.9), look=0.4, hop=hop_at(t, m2[0], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 1.4, 14, 1.2) + hop_at(t, m2[0], 12, 1.0),
                wave=2.2 + 0.3 * math.sin(T * 5) if t < 2.8 else None)
    elif s == 2:
        # five senses in a row
        m0 = marks(sc, 0); s1 = L[1]["start"]
        orchard(ctx, T)
        title(ctx, TXT["title"], 5.0, PURP)
        words = [TXT["see"], TXT["hear"], TXT["smell"], TXT["touch"], TXT["taste"]]
        pl = [(TXT["have5"], PURP, 0.3, m0[1] - 0.05)]
        pl += [(words[j], SCOL[j], m0[j + 1], (m0[j + 2] if j < 4 else s1) - 0.05) for j in range(5)]
        pl.append((TXT["findout"], GREEN, s1, dur + 1))
        pills(ctx, t, pl, y=650)
        XS = [180, 360, 540, 720, 900]
        for j in range(5):
            k = kfrom(t, m0[j + 1] - 0.1, 0.45)
            lit = beat(t, [m0[j + 1] + 0.1], 1.0) + 0.4 * beat(t, [s1 + 0.2 + j * 0.15], 0.6)
            sense_card(ctx, j, XS[j], 880, k, T, 0.66, lit)
        box_at(ctx, T)
        up = ramp(t, s1, s1 + 0.3)
        mattw(ctx, T, mo, look=0.4, left=0.25 + 1.9 * up, right=0.25 + 1.9 * up, hop=hop_at(t, s1, 12, 1.2) + beat_hop(t, m0[1:6], 8))
        bunny_t(ctx, T, hop=hop_at(t, s1, 12, 1.2) + beat_hop(t, m0[1:6], 8))
    elif s == 3:
        # eyes: Matt peeks in the little window
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        orchard(ctx, T)
        title(ctx, TXT["eyes_t"], t, BLUE)
        pills(ctx, t, [(TXT["first"], BLUE, 0.3, m0[1] - 0.05), (TXT["seewith"], BLUE, m0[1], s1 - 0.05),
                       (TXT["peek"], PURP, s1, m1[1] - 0.05), (TXT["red"], RED, m1[1], m1[2] - 0.05),
                       (TXT["round"], RED, m1[2], s2 - 0.05), (TXT["iseered"], RED, s2, dur + 1)], y=650)
        sense_card(ctx, 0, CARD_L, CARD_Y, kfrom(t, 0.1, 0.45), T, 1.0, beat(t, [m0[1] + 0.1], 1.2))
        vk = kfrom(t, s1 + 0.4, 0.5)
        red = ramp(t, m1[1] - 0.2, m1[1] + 0.3); rnd = ramp(t, m1[2] - 0.2, m1[2] + 0.3)
        if vk > 0:
            glow(ctx, CARD_R, CARD_Y, 160, vk * (0.5 + 0.5 * beat(t, [m1[1], m1[2]], 1.0)), T, "#FFE3EC")
            pop(ctx, CARD_R, CARD_Y, vk, 1.0, lambda c: peek_view(c, T, red, rnd))
        if t > m1[1]: sparkles(ctx, T, T0 + m1[1], CARD_R, CARD_Y, 150, n=6, life=1.6)
        walk = ramp(t, s1, s1 + 0.9) * (1 - ramp(t, dur - 1.2, dur - 0.3))
        box_at(ctx, T, peek=red, glow_win=ramp(t, s1, s1 + 0.5))
        mattw(ctx, T, mo, x=lerp(MX, 255, walk), look=0.4 + 0.6 * walk, hop=hop_at(t, s2, 10, 1.0),
              right=0.25 + 1.4 * ramp(t, s2, s2 + 0.3) * (1 - ramp(t, dur - 1.0, dur - 0.6)))
        bunny_t(ctx, T, hop=hop_at(t, m1[1], 12, 1.0) + hop_at(t, m1[2], 10, 1.0))
    elif s == 4:
        # ears: Bunny shakes the box gently: bump, bump, roll!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        orchard(ctx, T)
        title(ctx, TXT["ears_t"], t, ORNG)
        pills(ctx, t, [(TXT["next"], ORNG, 0.3, m0[1] - 0.05), (TXT["hearwith"], ORNG, m0[1], s1 - 0.05),
                       (TXT["shake"], PURP, s1, m1[1] - 0.05), (TXT["bump"], ORNG, m1[1], m1[2] - 0.05),
                       (TXT["bump"], ORNG, m1[2], m1[3] - 0.05), (TXT["roll"], ORNG, m1[3], s2 - 0.05),
                       (TXT["rolls"], RED, s2, dur + 1)], y=650)
        sense_card(ctx, 1, CARD_L, CARD_Y, kfrom(t, 0.1, 0.45), T, 1.0, beat(t, [m0[1] + 0.1] + m1[1:4], 1.0))
        sk = max(beat(t, [m1[1]], 0.7), beat(t, [m1[2]], 0.7), beat(t, [m1[3]], 1.2))
        rot = 0.07 * sk * math.sin(T * 16)
        wk = kfrom(t, m1[1] - 0.1, 0.4) * (1 - ramp(t, dur - 1.0, dur - 0.5))
        if wk > 0:
            glow(ctx, CARD_R, CARD_Y, 150, wk * (0.4 + 0.6 * sk), T, "#FFE6C8")
            def snd(c):
                c.new_path(); c.arc(0, 0, 120, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
                c.set_source_rgba(*hexc(ORNG)); c.set_line_width(10); c.stroke()
                draw_at(c, -40, 0, lambda cc: sound_waves(cc, T, 0.7 + 0.3 * sk), 1.15)
                c.new_path(); c.arc(-62, 0, 34, 0, 2 * pi); c.set_source_rgba(*hexc("#B9A9E8")); c.fill()
            pop(ctx, CARD_R, CARD_Y, wk, 1.0 + 0.06 * sk, snd)
        mv = ramp(t, s1, s1 + 0.8) * (1 - ramp(t, dur - 1.2, dur - 0.4))
        box_at(ctx, T, rot=rot, lift=14 * sk)
        if sk > 0.05:
            draw_at(ctx, 700, 1300, lambda c: sound_waves(c, T, sk), 0.9)
            draw_at(ctx, 380, 1300, lambda c: sound_waves(c, T, sk), 0.9, 1.0, pi)
        mattw(ctx, T, mo, look=0.6, hop=hop_at(t, s2, 10, 1.0), right=0.25 + 1.4 * ramp(t, s2, s2 + 0.3))
        bunny_t(ctx, T, x=lerp(BX, 760, mv), hop=hop_at(t, m1[3] + 0.4, 12, 1.0),
                wave=(1.9 + 0.35 * math.sin(T * 14) * sk) if mv > 0.5 and t < s2 else None)
    elif s == 5:
        # nose: sniff, sniff, it smells sweet; your turn
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        orchard(ctx, T)
        titles(ctx, t, [(TXT["nose_t"], PINK, 0.0), (TXT["yourturn"], YT, s2), (TXT["great_t"], GREEN, m2[2])])
        pills(ctx, t, [(TXT["now"], PINK, 0.3, m0[1] - 0.05), (TXT["smellwith"], PINK, m0[1], s1 - 0.05),
                       (TXT["sniff"], PINK, s1, m1[1] - 0.05), (TXT["mmm"], PINK, m1[1], m1[2] - 0.05),
                       (TXT["sweet"], PINK, m1[2], s2 - 0.05), (TXT["yourturn"], YT, s2, m2[1] - 0.05),
                       (TXT["sniff"], PINK, m2[1], m2[2] - 0.05), (TXT["great"], GREEN, m2[2], dur + 1)], y=650)
        sense_card(ctx, 2, CARD_L, CARD_Y, kfrom(t, 0.1, 0.45), T, 1.0, beat(t, [m0[1] + 0.1, m1[0], m2[1]], 1.2))
        smk = ramp(t, s1 - 0.2, s1 + 0.4)
        if smk > 0: draw_at(ctx, 540, 1230, lambda c: smell_lines(c, T, smk), 1.0)
        yk = kfrom(t, s2 - 0.1, 0.4) * (1 - ramp(t, m2[2] - 0.2, m2[2]))
        act_cue(ctx, CARD_R, CARD_Y, yk, T, lambda c: draw_at(c, 0, 5, icon_nose, 0.62), PINK)
        if t > m2[2]: sparkles(ctx, T, T0 + m2[2], CARD_R, CARD_Y, 200, n=10, life=2.0)
        if t > m1[2]: floating_hearts(ctx, T, T0 + m1[2], 540, 1150, n=4, life=2.2)
        sn = max(beat(t, [s1, s1 + 0.45], 0.4), beat(t, [m2[1], m2[1] + 0.45], 0.4))
        box_at(ctx, T, lid=0.06 * smk)
        mattw(ctx, T, mo, look=0.6, sniff=ramp(t, s1, s1 + 0.3), hop=6 * sn + hop_at(t, m2[2], 12, 1.2))
        bunny_t(ctx, T, hop=5 * sn + hop_at(t, m2[2], 12, 1.2))
    elif s == 6:
        # hands: smooth, round, a little stem
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        orchard(ctx, T)
        title(ctx, TXT["hands_t"], t, GREEN)
        pills(ctx, t, [(TXT["then"], GREEN, 0.3, m0[1] - 0.05), (TXT["touchwith"], GREEN, m0[1], s1 - 0.05),
                       (TXT["reach"], PURP, s1, m1[1] - 0.05), (TXT["smooth"], GREEN, m1[1], m1[2] - 0.05),
                       (TXT["round2"], GREEN, m1[2], m1[3] - 0.05), (TXT["stem"], GREEN, m1[3], s2 - 0.05),
                       (TXT["iknow"], PINK, s2, dur + 1)], y=650)
        sense_card(ctx, 3, CARD_L, CARD_Y, kfrom(t, 0.1, 0.45), T, 1.0, beat(t, [m0[1] + 0.1] + m1[1:4], 1.0))
        ck = kfrom(t, m1[1] - 0.2, 0.45)
        sm, rd, st = ramp(t, m1[1] - 0.1, m1[1] + 0.4), ramp(t, m1[2] - 0.1, m1[2] + 0.4), ramp(t, m1[3] - 0.1, m1[3] + 0.4)
        if ck > 0:
            glow(ctx, CARD_R, CARD_Y, 150, ck * (0.4 + 0.6 * beat(t, m1[1:4], 1.0)), T, "#E3F6DA")
            pop(ctx, CARD_R, CARD_Y, ck, 1.0, lambda c: mystery_card(c, T, sm, rd, st))
        reach = ramp(t, s1, s1 + 0.9) * (1 - ramp(t, s2 + 0.2, s2 + 0.8))
        box_at(ctx, T, lid=0.22 * reach)
        if t > s2: sparkles(ctx, T, T0 + s2, MX + 40, 1000, 110, n=6, life=1.6)
        mattw(ctx, T, mo, x=lerp(MX, 300, reach), look=0.3 + 0.7 * reach, right=0.25 + 1.3 * reach + 1.6 * ramp(t, s2 + 0.5, s2 + 0.9),
              left=0.25 + 1.6 * ramp(t, s2 + 0.5, s2 + 0.9), hop=hop_at(t, s2 + 0.6, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, m1[3], 12, 1.0) + hop_at(t, s2 + 0.6, 10, 1.0))
    elif s == 7:
        # one, two, three: apples! one for Matt, one for Bunny
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
        orchard(ctx, T)
        titles(ctx, t, [(TXT["open_t"], PURP, 0.0), (TXT["apples"], RED, s1)])
        pills(ctx, t, [(TXT["open"], PURP, 0.3, m0[1] - 0.05), (TXT["nums"][0], BLUE, m0[1], m0[2] - 0.05),
                       (TXT["nums"][1], ORNG, m0[2], m0[3] - 0.05), (TXT["nums"][2], GREEN, m0[3], s1 - 0.05),
                       (TXT["apples"], RED, s1, s2 - 0.05), (TXT["shiny"], RED, s2, m2[1] - 0.05),
                       (TXT["formatt"], TEAL, m2[1], m2[2] - 0.05), (TXT["forbunny"], PINK, m2[2], dur + 1)], y=650)
        for j in range(3):
            k = kfrom(t, m0[j + 1] - 0.1, 0.4) * (1 - ramp(t, (m0[j + 2] if j < 2 else m0[3] + 0.9) - 0.25, (m0[j + 2] if j < 2 else m0[3] + 0.9)))
            pop(ctx, 540, 930, k, 1.0, lambda c, j=j: big_num(c, TXT["nums"][j], (BLUE, ORNG, GREEN)[j]))
        lid = ramp(t, m0[3], m0[3] + 0.6)
        if t > m0[3]: sparkles(ctx, T, T0 + m0[3], 540, 1250, 220, n=10, life=2.0)
        ak = kfrom(t, s1 - 0.1, 0.5) * (1 - ramp(t, m2[1] - 0.2, m2[1] + 0.1))
        if ak > 0:
            glow(ctx, 540, 930, 190, ak, T, "#FFE3EC")
            pop(ctx, 540, 930 + 8 * math.sin(T * 2), ak, 1.4, apple)
        box_at(ctx, T, lid=lid, apples=ramp(t, m0[3] + 0.3, m0[3] + 0.9))
        # apples fly to Matt and Bunny
        mr = 1.9
        mhx = MX + (78 + math.sin(mr) * 150) * MS + 4; mhy = GROUND + (-310 + math.cos(mr) * 150) * MS - 40 * 0.42
        fly(ctx, t, m2[1], 0.8, (540, 930), (mhx, mhy), apple, 1.4, 0.42, 120)
        fly(ctx, t, m2[2], 0.8, (540, 1250), (BX - 52, GROUND - 75), apple, 0.62, 0.42, 160)
        mh = (apple, 0.42) if t > m2[1] + 0.8 else None
        bh = (apple, 0.42) if t > m2[2] + 0.8 else None
        if t > m2[1] + 0.8: sparkles(ctx, T, T0 + m2[1] + 0.8, mhx, mhy, 80, n=5, life=1.2)
        if t > m2[2] + 0.8: sparkles(ctx, T, T0 + m2[2] + 0.8, BX - 52, GROUND - 75, 80, n=5, life=1.2)
        up = ramp(t, s1, s1 + 0.3) * (1 - ramp(t, s2 + 0.3, s2 + 0.7))
        mattw(ctx, T, mo, look=0.5, left=0.25 + 1.9 * up, right=0.25 + 1.9 * up + (mr - 0.25) * ramp(t, s2 + 0.5, m2[1] + 0.6) * (1 - up),
              hold=mh, hop=hop_at(t, s1, 14, 1.4) + beat_hop(t, m0[1:4], 8))
        bunny_t(ctx, T, hop=hop_at(t, s1, 14, 1.4) + beat_hop(t, m0[1:4], 8) + hop_at(t, m2[2] + 0.8, 10, 1.0), hold=bh)
    elif s == 8:
        # tongue: a pretend bite, crunch!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        orchard(ctx, T)
        titles(ctx, t, [(TXT["tongue_t"], RED, 0.0), (TXT["yourturn"], YT, s1), (TXT["great_t"], GREEN, m1[3])])
        pills(ctx, t, [(TXT["last"], RED, 0.3, m0[1] - 0.05), (TXT["tastewith"], RED, m0[1], s1 - 0.05),
                       (TXT["yourturn"], YT, s1, m1[1] - 0.05), (TXT["bite"], YT, m1[1], m1[2] - 0.05),
                       (TXT["crunch"], ORNG, m1[2], m1[3] - 0.05), (TXT["great"], GREEN, m1[3], s2 - 0.05),
                       (TXT["yummy"], PINK, s2, dur + 1)], y=650)
        sense_card(ctx, 4, CARD_L, CARD_Y, kfrom(t, 0.1, 0.45), T, 1.0, beat(t, [m0[1] + 0.1, m1[2]], 1.2))
        yk = kfrom(t, s1 - 0.1, 0.4) * (1 - ramp(t, m1[3] - 0.2, m1[3]))
        bt = ramp(t, m1[2] - 0.1, m1[2] + 0.2)
        act_cue(ctx, CARD_R, CARD_Y, yk, T, lambda c: draw_at(c, -8, 8, lambda cc: apple(cc, bt), 0.85), RED)
        if t > m1[3]: sparkles(ctx, T, T0 + m1[3], CARD_R, CARD_Y, 200, n=10, life=2.0)
        if t > s2: floating_hearts(ctx, T, T0 + s2, 540, 1150, n=5, life=2.4)
        mr = 1.9
        mhx = MX + (78 + math.sin(mr) * 150) * MS + 4; mhy = GROUND + (-310 + math.cos(mr) * 150) * MS
        crumbs(ctx, T, T0 + m1[2], mhx + 30, mhy - 40)
        crumbs(ctx, T, T0 + m1[2] + 0.15, BX - 30, GROUND - 90)
        box_at(ctx, T, lid=1.0, apples=1.0)
        mattw(ctx, T, mo, look=0.5, right=mr, hold=(lambda c: apple(c, bt), 0.42), hop=hop_at(t, m1[3], 12, 1.2) + hop_at(t, s2, 8, 1.0))
        bunny_t(ctx, T, hold=(lambda c: apple(c, ramp(t, m1[2] + 0.05, m1[2] + 0.35)), 0.42), hop=hop_at(t, m1[3], 12, 1.2))
    elif s in (9, 10):
        # Which sense? game: a ringing bell, then a pretty flower
        orchard(ctx, T)
        IX, IY = 540, 920
        if s == 9:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
            titles(ctx, t, [(TXT["game_t"], PURP, 0.0), (TXT["yourturn"], YT, m1[3])])
            pills(ctx, t, [(TXT["game"], PURP, 0.3, m0[1] - 0.05), (TXT["which"], PURP, m0[1], s1 - 0.05),
                           (TXT["ding"], GOLD, s1, m1[1] - 0.05), (TXT["bell"], GOLD, m1[1], m1[2] - 0.05),
                           (TXT["which"], PURP, m1[2], m1[3] - 0.05), (TXT["yourturn"], YT, m1[3], dur + 1)], y=650)
            # five little sense cards wait in a row at the start
            rk = kfrom(t, 0.2, 0.45) * (1 - ramp(t, s1 - 0.4, s1))
            for j, x in enumerate((180, 360, 540, 720, 900)):
                sense_card(ctx, j, x, 900, rk, T, 0.6, beat(t, [m0[1] + 0.2 + 0.2 * j], 0.6))
            k = kfrom(t, s1 - 0.2, 0.5)
            ring = beat(t, [s1, s1 + 0.6], 0.7) + 0.3 * beat(t, [m1[2]], 1.2)
            if k > 0:
                glow(ctx, IX, IY, 170, k, T, "#FFF2B8")
                pop(ctx, IX, IY, k, 1.25, lambda c: bell(c, T, min(1, ring)))
                if ring > 0.05:
                    draw_at(ctx, IX + 150, IY, lambda c: sound_waves(c, T, min(1, ring), GOLD), 0.9)
                    draw_at(ctx, IX - 150, IY, lambda c: sound_waves(c, T, min(1, ring), GOLD), 0.9, 1.0, pi)
            q_cue(ctx, 770, IY, kfrom(t, m1[3] - 0.1, 0.5), T, 0.9)
            box_at(ctx, T, lid=1.0, apples=1.0)
            mattw(ctx, T, mo, look=0.5, hop=hop_at(t, 0.4, 10, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, s1, 12, 1.0))
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]
            titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[1]), (TXT["game_t"], PURP, s1),
                            (TXT["yourturn"], YT, m1[2]), (TXT["great_t"], GREEN, m2[1])])
            pills(ctx, t, [(TXT["hmm"], YT, 0.2, m0[1] - 0.05), (TXT["ears"], ORNG, m0[1], m0[2] - 0.05),
                           (TXT["hearbell"], ORNG, m0[2], s1 - 0.05), (TXT["flower"], PINK, s1, m1[1] - 0.05),
                           (TXT["which"], PURP, m1[1], m1[2] - 0.05), (TXT["yourturn"], YT, m1[2], s2 - 0.05),
                           (TXT["hmm"], YT, s2, m2[1] - 0.05), (TXT["nose"], PINK, m2[1], m2[2] - 0.05),
                           (TXT["smellflower"], PINK, m2[2], s3 - 0.05), (TXT["smart"], GREEN, s3, dur + 1)], y=650)
            q_cue(ctx, 770, IY, (1 - ramp(t, m0[1] - 0.3, m0[1])) + kfrom(t, m1[2] - 0.1, 0.5) * (1 - ramp(t, m2[1] - 0.3, m2[1])), T, 0.75)
            # bell, then the ear card beside it
            out1 = 1 - ramp(t, s1 - 0.5, s1 - 0.05)
            sh1 = ramp(t, m0[1] - 0.1, m0[1] + 0.4)
            if out1 > 0:
                bx = lerp(IX, 330, sh1)
                ring = 0.6 * beat(t, [m0[2]], 1.0)
                draw_at(ctx, bx, IY, lambda c: bell(c, T, ring), 1.25 - 0.25 * sh1, out1)
                sense_card(ctx, 1, 740, IY, kfrom(t, m0[1] - 0.1, 0.45) * out1, T, 0.85, beat(t, [m0[1] + 0.1], 1.2))
                if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 740, IY, 150, n=8, life=1.6)
            # flower, then the nose card beside it
            k2 = kfrom(t, s1 - 0.1, 0.5)
            sh2 = ramp(t, m2[1] - 0.1, m2[1] + 0.4)
            if k2 > 0:
                fx = lerp(IX, 330, sh2)
                glow(ctx, fx, IY, 150, k2 * (1 - sh2) * 0.8, T, "#FFE3EC")
                pop(ctx, fx, IY + 6 * math.sin(T * 2), k2, 1.25 - 0.25 * sh2, lambda c: tulip(c, T))
                if t > m2[0]: draw_at(ctx, fx, IY - 150, lambda c: smell_lines(c, T, 0.8 * ramp(t, m2[1], m2[1] + 0.4)), 0.6)
                sense_card(ctx, 2, 740, IY, kfrom(t, m2[1] - 0.1, 0.45), T, 0.85, beat(t, [m2[1] + 0.1], 1.2))
                if t > m2[1]: sparkles(ctx, T, T0 + m2[1], 740, IY, 150, n=8, life=1.6)
            if t > s3: floating_hearts(ctx, T, T0 + s3, 540, 1200, n=5, life=2.4)
            box_at(ctx, T, lid=1.0, apples=1.0)
            mattw(ctx, T, mo, look=0.5, wave_on=ramp(t, s3, s3 + 0.3) * (1 - ramp(t, dur - 0.8, dur - 0.4)),
                  hop=hop_at(t, m0[1], 12, 1.0) + hop_at(t, m2[1], 12, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, m0[1], 14, 1.0) + hop_at(t, m2[1], 14, 1.0) + hop_at(t, s3 + 0.3, 12, 1.0))
    elif s == 11:
        # recap: five cards one by one
        m0 = marks(sc, 0); s1 = L[1]["start"]
        orchard(ctx, T)
        title(ctx, TXT["rem_t"], t, PINK)
        PX = [(270, 850), (540, 850), (810, 850), (420, 1085), (680, 1085)]
        for j in range(5):
            k = kfrom(t, m0[j + 1] - 0.1, 0.45)
            if k <= 0: continue
            lit = beat(t, [m0[j + 1] + 0.2], 0.9) + 0.3 * ramp(t, s1, s1 + 0.4)
            x, y = PX[j]
            if lit > 0: glow(ctx, x, y, 120, min(1, lit), T, "#FFF2B8")
            pop(ctx, x, y + 5 * math.sin(T * 2 + j), k, 0.72, lambda c, j=j, lit=lit: icon_card(c, ICONS[j], SCOL[j], T, 120, min(1, lit)))
            label_tag(ctx, x, y + 110, TXT["rem"][j], SCOL[j], k, maxw=240, size=40)
        items = [(TXT["rem_t"], PINK, 0.3, m0[1] - 0.15)]
        items += [(TXT["rem"][j], SCOL[j], m0[j + 1] - 0.1, (m0[j + 2] - 0.05) if j < 4 else s1 - 0.05) for j in range(5)]
        items.append((TXT["hooray"], GREEN, s1, dur + 1))
        pills(ctx, t, items, y=650)
        if t > s1: floating_hearts(ctx, T, T0 + s1, 540, 1250, n=5, life=2.4)
        up = ramp(t, s1, s1 + 0.3)
        mattw(ctx, T, mo, look=0.4, left=0.25 + 1.9 * up, right=0.25 + 1.9 * up,
              hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, m0[1:6], 8))
        bunny_t(ctx, T, hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, m0[1:6], 8))
    else:
        # goodbye: a sunny picnic with apples to share
        m0 = marks(sc, 0); s1 = L[1]["start"]
        orchard(ctx, T)
        title(ctx, TXT["bye_t"], t, PURP)
        pills(ctx, t, [(TXT["share"], RED, 0.3, m0[1] - 0.05), (TXT["sunny"], GOLD, m0[1], s1 - 0.05),
                       (TXT["bye"], PINK, s1, dur + 1)], y=650)
        glow(ctx, 540, 1000, 260, 0.5 + 0.2 * math.sin(T * 2), T, "#FFF2B8")
        for j, (x, y) in enumerate(((410, 960), (540, 900), (670, 960))):
            pop(ctx, x, y + 8 * math.sin(T * 2 + j), kfrom(t, 0.3 + 0.25 * j, 0.45), 0.8, apple)
        box_at(ctx, T, lid=1.0, apples=1.0)
        floating_hearts(ctx, T, T0 + s1, 540, 1150, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 540, 1150, n=6, life=3.0)
        mattw(ctx, T, mo, wave_on=ramp(t, s1 - 0.3, s1), look=0.4, hop=hop_at(t, m0[1], 10, 1.0))
        bunny_t(ctx, T, wave=(2.2 + 0.3 * math.sin(T * 5)) if t > s1 - 0.3 else None, hop=hop_at(t, m0[1], 12, 1.0),
                hold=(lambda c: apple(c, 1.0), 0.42))
