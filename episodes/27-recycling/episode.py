"""Episode 27: Recycling and Caring for Nature with Matt — original chants with actions.
In a sunny park with a pond and a wooden fence, Matt and Bunny find litter on the grass.
Four short chants, each with an action to copy: bend down low and pick it up; clap as
paper, bottle, box and can go plop into the big blue recycle bin; twist your hand to
turn off the garden tap (drip, drop, stop!); grow up tall like a flower while the
flowerbed blooms and a ladybug and a butterfly visit. Old things become new (paper to
a book, a bottle to a bucket), Bunny's finds go in the bin, everyone says all four
lines together, gives the Earth a big hug, and the park ends clean and blooming."""
from lib import *
import lib as _lib

TITLE = "Recycling with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn|to recycle|and care for nature!"),
    (1, N, "Let's chant and move together!"),
    (2, N, "Matt and Bunny are at the park.|Oh! Some litter on the grass."),
    (2, M, "Let's help our park!"),
    (2, N, "Recycle means|old things|can become new things!"),
    (3, N, "Here is chant number one!|Bend down low,|pick it up,|a bottle, a box,|a paper cup!"),
    (3, N, "Ask a grown-up to help you."),
    (3, N, "Your turn!|Bend down low...|and pick it up!|Great job!"),
    (4, N, "Chant number two!|Paper, bottle,|box and can,|into the recycle bin,|yes, we can!"),
    (4, N, "Your turn!|Clap, clap,|yes, we can!"),
    (4, M, "Plop! In it goes!"),
    (5, N, "Old paper|can become|a new book!"),
    (5, N, "An old bottle|can become|a new bucket!"),
    (5, M, "Wow! New again!"),
    (6, N, "Chant number three!|Turn off the tap,|drip, drop, stop!|Save the water,|every drop!"),
    (6, N, "Your turn!|Twist your hand...|turn off the tap!|Wonderful!"),
    (7, N, "Chant number four!|Water the flowers,|watch them grow,|be kind to bugs,|gentle and slow."),
    (7, N, "Your turn!|Grow up tall...|like a flower!"),
    (7, M, "I'm a tall sunflower!"),
    (8, N, "Look! Bunny found a bottle.|Where does it go?|Your turn!"),
    (9, N, "Hmm...|Into the recycle bin!|Yes!"),
    (9, N, "And a box?|In the bin, too!"),
    (9, M, "Thank you, Bunny!"),
    (10, N, "The Earth is our home.|Let's keep it clean|and happy!"),
    (10, N, "Your turn!|Give the Earth...|a big hug!"),
    (11, N, "Let's remember!|Pick up litter.|Recycle.|Save water.|Care for plants."),
    (11, M, "We can help every day!"),
    (12, N, "Look! Our park is clean,|and the flowers bloom."),
    (12, N, "Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Let's Recycle!", hook="Where does it go?", recycle="Recycle!", nature="Care for nature",
    chant="Chant and move!",
    park_t="At the Park", park="A sunny park", litter="Oh! Litter!", help="Let's help our park!",
    means_t="Recycle", old="Old things", new="New things!",
    c1_t="Chant 1", c2_t="Chant 2", c3_t="Chant 3", c4_t="Chant 4",
    c1=["Bend down low,", "pick it up,", "a bottle, a box,", "a paper cup!"],
    grownup="Ask a grown-up to help", yourturn="Your Turn!", bend="Bend down low...", pickup="Pick it up!",
    great="Great job!", great_t="Great Job!",
    c2=["Paper, bottle,", "box and can,", "into the recycle bin,", "yes, we can!"],
    clap="Clap, clap!", yeswecan="Yes, we can!", plop="Plop! In it goes!",
    new_t="Old Becomes New", oldnew="Old things become new!", paperbook="A new book!", bottlebucket="A new bucket!",
    wow="Wow! New again!",
    c3=["Turn off the tap,", "drip, drop, stop!", "Save the water,", "every drop!"],
    twist="Twist your hand...", tapoff="Turn off the tap!", wonderful="Wonderful!",
    c4=["Water the flowers,", "watch them grow,", "be kind to bugs,", "gentle and slow."],
    grow="Grow up tall...", likeflower="Like a flower!", sunflower="I'm a tall sunflower!",
    help_t="Help Bunny!", found="Bunny found a bottle", where="Where does it go?",
    hmm="Hmm...", inbin="Into the recycle bin!", yes="Yes!", abox="And a box?", bintoo="In the bin, too!", thanks="Thank you, Bunny!",
    all_t="All Together!", all=["Pick it up,", "sort it out,", "save the water,", "help plants sprout!"],
    wecare="We care for nature!",
    earth_t="Our Earth", home="The Earth is our home", clean="Keep it clean and happy!", hug="Give the Earth a big hug!",
    rem_t="Let's Remember!", rem=["Pick up litter", "Recycle", "Save water", "Care for plants"],
    short=["Pick up", "Recycle", "Water", "Plants"], everyday="We can help every day!",
    bye_t="Bye-Bye, Friends!", cleanpark="Our park is clean!", bloom="The flowers bloom!", bye="Bye-bye, friends!",
    paper="paper", bottle="bottle", box="box", can="can", book="book", bucket="bucket",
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


# ---------------- colors and layout ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, TEAL, BROWN, PURP, CORAL, RED = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                                  "#E89A12", "#1E9AA0", "#9A5B2E", "#8A5CC8", "#E0606E", "#E0483F")
BINBLUE = "#2E86DE"
MX, MS = 170, 0.7
BX, BS = 870, 0.5
CHANTCOL = [GREEN, BLUE, TEAL, ORNG]
REMCOL = [GREEN, BLUE, TEAL, PINK]

def mattw(ctx, T, t, mo, x=None, s=None, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def matt_hand(x, right, hop=0.0, s=MS):
    ex = 78 + math.sin(right) * 150; ey = -310 + math.cos(right) * 150
    return x + ex * s, GROUND - hop + ey * s

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None):
    bunny(ctx, x, GROUND, s, T, wave=wave, hop=hop, flip=True)

# ---------------- the sunny park ----------------
_rng = np.random.default_rng(27)
FLW = [(float(x), float(y), int(c)) for x, y, c in zip(_rng.uniform(30, 1050, 22), _rng.uniform(1600, 1880, 22), _rng.integers(0, 4, 22))]
TREES = [(40, 1250, 1.1, "#5DB35A"), (330, 1215, 0.8, "#6CC26A"), (700, 1225, 0.9, "#57AA58"), (1010, 1240, 1.15, "#64BB60")]
LITTER = [("bottle", 400, 1590, -1.2, 0.55), ("paper", 640, 1640, 0.2, 0.5), ("box", 770, 1585, 0.1, 0.42), ("cup", 520, 1700, 0.5, 0.5)]
FLOWCOL = ["#FF8FB1", "#FFD54A", "#B58CFF", "#FF9F5A"]

def park(ctx, T, clean=1.0, bloom=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1350)
    g.add_color_stop_rgb(0, *hexc("#BDE5FF")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF4DC")[:3])
    ctx.set_source(g); ctx.paint()
    for r, a in ((150, 0.12), (115, 0.2)):
        ctx.new_path(); ctx.arc(960, 175, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(960, 175, 80, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    for x0, y, s, sp in ((120, 470, 0.9, 7), (640, 560, 0.75, 5), (980, 500, 0.8, 6)):
        x = (x0 + T * sp) % 1500 - 200
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 50), (50, -22, 60), (105, 0, 50), (50, 14, 50)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # far hill
    ctx.new_path(); ctx.move_to(0, 1270); ctx.curve_to(300, 1180, 700, 1200, 1080, 1260)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#B6E3A6")); ctx.fill()
    # round trees
    for x, y, s, col in TREES:
        rrect(ctx, x - 14 * s, y - 20 * s, 28 * s, 120 * s, 10 * s); fs(ctx, "#9A6B45", lw=3)
        for dx, dy, r in ((0, -80, 70), (-50, -40, 55), (50, -40, 55), (0, -20, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    # pond (right, behind Bunny's spot)
    ellipse(ctx, 690, 1345, 230, 42); ctx.set_source_rgba(*hexc("#7CC6EE")); ctx.fill()
    ellipse(ctx, 690, 1338, 200, 30); ctx.set_source_rgba(*hexc("#A6DBF6")); ctx.fill()
    for i in range(3):
        xx = 600 + i * 80 + 12 * math.sin(T * 1.2 + i)
        ctx.new_path(); ctx.move_to(xx - 22, 1340 + i % 2 * 8); ctx.line_to(xx + 22, 1340 + i % 2 * 8)
        ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    # wooden fence on the left
    for i in range(6):
        x = 10 + i * 62
        rrect(ctx, x, 1250, 30, 110, 8); fs(ctx, "#E8C48E", "#9A6B45", lw=3)
    for y in (1278, 1325):
        rrect(ctx, 0, y, 390, 16, 6); fs(ctx, "#DDB37A", "#9A6B45", lw=3)
    # grass
    ctx.new_path(); ctx.move_to(0, 1400); ctx.curve_to(300, 1360, 700, 1380, 1080, 1410)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#86CC74")); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1560); ctx.curve_to(350, 1530, 700, 1545, 1080, 1570)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#78C066")); ctx.fill()
    # flowers (more of them open as bloom grows)
    for i, (x, y, c) in enumerate(FLW):
        open_ = 1.0 if i % 2 == 0 else bloom
        if open_ <= 0.02:
            ctx.new_path(); ctx.arc(x, y, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#5BA84A")); ctx.fill(); continue
        sway = math.sin(T * 1.2 + i) * 2
        r = 11 * (0.4 + 0.6 * open_)
        for k in range(5):
            a = k * 2 * pi / 5 + i
            ctx.new_path(); ctx.arc(x + sway + r * math.cos(a), y + r * math.sin(a), r * 0.75, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(FLOWCOL[c])); ctx.fill()
        ctx.new_path(); ctx.arc(x + sway, y, r * 0.6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
    # litter on the grass (fades away one by one as the park gets clean)
    for j, (kind, x, y, rot, s) in enumerate(LITTER):
        a = 1 - ramp(clean, j / 4, (j + 1) / 4)
        if a > 0: draw_at(ctx, x, y, PROPS[kind], s, a, rot)

# ---------------- props (drawn around the origin, about 200 px tall) ----------------
def bottle(c):
    rrect(c, -40, -80, 80, 170, 30); fs(c, "#BFE6FA", "#3E7FB8", lw=6)
    rrect(c, -40, -20, 80, 44, 4); c.set_source_rgba(*hexc("#5DB8E8")); c.fill()
    rrect(c, -18, -118, 36, 44, 10); fs(c, "#BFE6FA", "#3E7FB8", lw=6)
    rrect(c, -24, -142, 48, 28, 8); fs(c, "#2F78C4", lw=5)
    c.new_path(); c.move_to(-20, -60); c.line_to(-20, 60); c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(10); c.stroke()

def paper(c):
    rrect(c, -70, -95, 140, 190, 10); fs(c, "#FFFFFF", "#8C8C9A", lw=6)
    c.set_source_rgba(*hexc("#9FC3E8")); c.set_line_width(7)
    for i in range(5):
        c.new_path(); c.move_to(-45, -55 + i * 30); c.line_to(45 - (i == 4) * 40, -55 + i * 30); c.stroke()

def box(c):
    c.new_path(); c.move_to(-95, -55); c.line_to(-60, -95); c.line_to(0, -60); c.close_path(); fs(c, "#E7B877", lw=5)
    c.new_path(); c.move_to(95, -55); c.line_to(60, -95); c.line_to(0, -60); c.close_path(); fs(c, "#E7B877", lw=5)
    rrect(c, -95, -60, 190, 140, 8); fs(c, "#D9A25E", lw=6)
    rrect(c, -15, -60, 30, 140, 3); c.set_source_rgba(*hexc("#F2D49B")); c.fill()

def can(c):
    rrect(c, -50, -90, 100, 180, 22); fs(c, "#D6DEE6", "#6E7A86", lw=6)
    rrect(c, -50, -35, 100, 70, 4); c.set_source_rgba(*hexc("#4CB86A")); c.fill()
    star(c, 0, 0, 22); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    ellipse(c, 0, -86, 44, 10); fs(c, "#C2CCD6", "#6E7A86", lw=4)

def cup(c):
    c.new_path(); c.move_to(-60, -80); c.line_to(60, -80); c.line_to(42, 90); c.line_to(-42, 90); c.close_path()
    fs(c, "#FFFFFF", "#8C8C9A", lw=6)
    c.new_path(); c.move_to(-53, -20); c.line_to(53, -20); c.line_to(49, 15); c.line_to(-49, 15); c.close_path()
    c.set_source_rgba(*hexc("#FF9FB8")); c.fill()
    ellipse(c, 0, -80, 60, 12); fs(c, "#F4F4F8", "#8C8C9A", lw=4)

def book(c):
    rrect(c, -80, -105, 170, 210, 14); fs(c, "#FFFFFF", "#8C8C9A", lw=5)
    rrect(c, -90, -110, 160, 210, 14); fs(c, "#3E8FE0", lw=6)
    rrect(c, -90, -110, 30, 210, 10); c.set_source_rgba(*hexc("#2F6FB8")); c.fill()
    star(c, 0, -15, 45, 0.1); fs(c, "#FFD45A", lw=4)
    rrect(c, -40, 50, 80, 16, 8); c.set_source_rgba(1, 1, 1, 0.8); c.fill()

def bucket(c):
    c.new_path(); c.arc(0, -70, 85, pi, 2 * pi); c.set_source_rgba(*hexc("#8A6B5A")); c.set_line_width(9); c.stroke()
    c.new_path(); c.move_to(-90, -70); c.line_to(90, -70); c.line_to(65, 95); c.line_to(-65, 95); c.close_path()
    fs(c, "#FF7A59", lw=6)
    c.new_path(); c.move_to(-84, -30); c.line_to(84, -30); c.line_to(80, -5); c.line_to(-80, -5); c.close_path()
    c.set_source_rgba(*hexc("#FFD45A")); c.fill()
    ellipse(c, 0, -70, 90, 16); fs(c, "#E8603F", lw=5)

PROPS = dict(bottle=bottle, paper=paper, box=box, can=can, cup=cup, book=book, bucket=bucket)

def recycle_sym(c, r=70, col="#FFFFFF", rot=0.0, lw=None):
    lw = lw or r * 0.26
    c.save(); c.rotate(rot)
    for i in range(3):
        a0 = i * 2 * pi / 3 + 0.25; a1 = a0 + 2 * pi / 3 - 0.75
        c.new_path(); c.arc(0, 0, r, a0, a1); c.set_source_rgba(*hexc(col)); c.set_line_width(lw)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        hx, hy = r * math.cos(a1 + 0.1), r * math.sin(a1 + 0.1)
        tx, ty = -math.sin(a1), math.cos(a1)       # tangent direction
        nx, ny = math.cos(a1), math.sin(a1)
        s = lw * 1.25
        c.new_path(); c.move_to(hx + tx * s * 1.2, hy + ty * s * 1.2)
        c.line_to(hx + nx * s, hy + ny * s); c.line_to(hx - nx * s, hy - ny * s); c.close_path(); c.fill()
    c.restore()

def rbin(c, T, lid=0.0, bounce=0.0):
    """big blue recycle bin, origin at the bottom center; about 330 px tall"""
    c.save(); c.scale(1 + 0.05 * bounce, 1 - 0.05 * bounce)
    for wx in (-80, 80):
        c.new_path(); c.arc(wx, -6, 20, 0, 2 * pi); fs(c, "#44505C", lw=4)
    c.new_path(); c.move_to(-125, -290); c.line_to(125, -290); c.line_to(105, -10); c.line_to(-105, -10); c.close_path()
    fs(c, BINBLUE, "#1F4F86", lw=7)
    c.new_path(); c.move_to(-95, -270); c.line_to(-80, -30); c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(14)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    draw_at(c, 0, -150, lambda cc: recycle_sym(cc, 62, "#FFFFFF", T * 0.4), 1.0)
    c.save(); c.translate(-135, -292); c.rotate(-lid * 1.0)
    rrect(c, 0, -30, 270, 34, 14); fs(c, "#3D97EA", "#1F4F86", lw=6)
    rrect(c, 105, -48, 60, 22, 10); fs(c, "#1F6FC0", "#1F4F86", lw=4)
    c.restore(); c.restore()

def tap(c, T, flow=1.0, twist=0.0):
    """garden tap on a little wooden post; origin at the ground"""
    rrect(c, -150, -420, 60, 420, 12); fs(c, "#C98C5A", "#7A5236", lw=5)
    rrect(c, -95, -360, 120, 36, 14); fs(c, "#AEB8C2", "#5E6A76", lw=5)
    c.new_path(); c.move_to(10, -342); c.curve_to(60, -342, 70, -320, 70, -290)
    c.set_source_rgba(*hexc("#5E6A76")); c.set_line_width(44); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.move_to(10, -342); c.curve_to(60, -342, 70, -320, 70, -290)
    c.set_source_rgba(*hexc("#AEB8C2")); c.set_line_width(32); c.stroke()
    c.save(); c.translate(-30, -395); c.rotate(twist)
    rrect(c, -55, -12, 110, 24, 12); fs(c, "#E0483F", "#8A2A25", lw=4)
    rrect(c, -12, -55, 24, 110, 12); fs(c, "#E0483F", "#8A2A25", lw=4)
    c.new_path(); c.arc(0, 0, 16, 0, 2 * pi); fs(c, "#FFB3A8", "#8A2A25", lw=3)
    c.restore()
    rrect(c, 72 - 90, -30, 180, 30, 14); fs(c, "#8FCBEA", "#3E7FB8", lw=4)   # little puddle tray
    if flow > 0:
        for i in range(4):
            p = ((T * 1.4 + i * 0.25) % 1.0)
            y = -270 + p * 250
            dropl(c, 70, y, 18, flow * (1 - 0.3 * p))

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

def sunflower(c, T, g=1.0):
    if g <= 0: return
    hh = 380 * ease_out(min(1, g * 1.3))
    c.new_path(); c.move_to(0, 0); c.line_to(0, -hh); c.set_source_rgba(*hexc("#4E9F3D")); c.set_line_width(18); c.stroke()
    for sgn, yy in ((-1, 0.3), (1, 0.5)):
        if hh > 380 * yy: ellipse(c, sgn * 50, -hh * yy, 56, 22, sgn * 0.5); c.set_source_rgba(*hexc("#5DB34B")); c.fill()
    bl = ease_out(max(0, (g - 0.3) / 0.7))
    if bl > 0:
        c.save(); c.translate(0, -hh); c.rotate(T * 0.2)
        for k in range(14):
            a = k * 2 * pi / 14
            ellipse(c, 70 * bl * math.cos(a), 70 * bl * math.sin(a), 40 * bl, 17 * bl, a); fs(c, "#FFD23F", lw=3)
        c.new_path(); c.arc(0, 0, 48 * bl, 0, 2 * pi); fs(c, "#9A5B2E", lw=4)
        for k in range(7):
            a = k * 2 * pi / 7
            c.new_path(); c.arc(26 * bl * math.cos(a), 26 * bl * math.sin(a), 5 * bl, 0, 2 * pi); c.set_source_rgba(*hexc("#6E3F1E")); c.fill()
        c.restore()

def ladybug(c, T=0.0):
    c.new_path(); c.arc(-46, 0, 22, 0, 2 * pi); c.set_source_rgba(*hexc("#3A3348")); c.fill()
    ellipse(c, 0, 0, 50, 40); fs(c, "#F2544A", "#7A2A25", lw=5)
    c.new_path(); c.move_to(-12, -38); c.line_to(-12, 38); c.set_source_rgba(*hexc("#7A2A25")); c.set_line_width(4); c.stroke()
    for dx, dy in ((10, -18), (28, 10), (-30, -12), (-28, 18), (8, 22)):
        c.new_path(); c.arc(dx, dy, 8, 0, 2 * pi); c.set_source_rgba(*hexc("#3A3348")); c.fill()

def butterfly(c, T):
    f = 0.55 + 0.45 * abs(math.sin(T * 5))
    for sgn in (-1, 1):
        c.save(); c.scale(sgn * f, 1)
        ellipse(c, 38, -22, 40, 32, -0.3); fs(c, "#B58CFF", "#5E3F9A", lw=4)
        ellipse(c, 30, 26, 28, 22, 0.3); fs(c, "#FF9FD0", "#5E3F9A", lw=4)
        c.new_path(); c.arc(40, -24, 10, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
        c.restore()
    ellipse(c, 0, 0, 8, 34); c.set_source_rgba(*hexc("#4A3B35")); c.fill()

def earth(c, T, r=170):
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); fs(c, "#4FA3E8", "#2F6FB8", lw=8)
    c.save(); c.new_path(); c.arc(0, 0, r - 4, 0, 2 * pi); c.clip()
    off = (T * 18) % (2 * r)
    for bx, by, rx, ry, rot in ((-60, -60, 70, 46, 0.4), (40, 40, 80, 50, -0.3), (90, -80, 40, 30, 0.2), (-90, 80, 45, 30, 0.6)):
        for dx in (0, 2 * r):
            ellipse(c, bx + off - r + dx, by, rx, ry, rot); c.set_source_rgba(*hexc("#5DC26A")); c.fill()
    ellipse(c, -60, -100, 60, 20, -0.4); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    c.restore()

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

def twist_arrow(c, T, col="#FFFFFF"):
    c.save(); c.rotate(math.sin(T * 4) * 0.25)
    c.new_path(); c.arc(0, 0, 60, pi * 0.9, pi * 2.2); c.set_source_rgba(*hexc(col)); c.set_line_width(22)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    a = pi * 2.2; hx, hy = 60 * math.cos(a), 60 * math.sin(a)
    c.new_path(); c.move_to(hx - 30, hy - 10); c.line_to(hx + 30, hy - 10); c.line_to(hx, hy + 32); c.close_path(); c.fill()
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

# icons for the recap cards
def icon_pick(c, T=0.0):
    draw_at(c, 0, 10, bottle, 0.55, 1.0, -0.2)
    draw_at(c, -40, -60, lambda cc: arrow(cc, pi, GREEN), 0.45)
def icon_recycle(c, T=0.0):
    recycle_sym(c, 62, BINBLUE, T * 0.4)
def icon_water(c, T=0.0):
    dropl(c, 0, 10, 44); c.new_path(); c.arc(-14, 20, 10, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
def icon_plant(c, T=0.0):
    draw_at(c, 0, 90, lambda cc: flower(cc, T, 1.0, "#FF8FB1", 150), 0.9)
REM_ICONS = [icon_pick, icon_recycle, icon_water, icon_plant]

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

def chant_board(ctx, t, T, lines, ms, col, y0=722, dy=86, size=64, until=1e9):
    """the chant lines stack up on a soft board, one per beat; the newest line glows"""
    k0 = kfrom(t, ms[0] - 0.4, 0.5) * (1 - ramp(t, until - 0.3, until))
    if k0 <= 0: return
    h = dy * len(lines) + 44
    ctx.push_group()
    rrect(ctx, 180, y0 - 72, 720, h, 40); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    for j, ln in enumerate(lines):
        k = kfrom(t, ms[j] - 0.12, 0.35)
        if k <= 0: continue
        lit = beat(t, [ms[j] + 0.1], 1.1)
        ctx.save(); ctx.translate(540, y0 + j * dy); sc = 0.8 + 0.2 * k + 0.08 * lit; ctx.scale(sc, sc)
        fit_text(ctx, ln, 0, size * 0.36, size, 640, col if lit > 0.2 else "#3A3348")
        ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k0)

def fly(ctx, t, t0, d, p0, p1, f, s0=1.0, s1=0.6, arc_h=220, rot=0.0):
    """prop flies along an arc from p0 to p1 between t0 and t0+d; returns progress"""
    p = seq(t, t0, d)
    if p <= 0: return 0.0
    e = ease(p)
    x = lerp(p0[0], p1[0], e); y = lerp(p0[1], p1[1], e) - arc_h * math.sin(pi * e)
    if p < 1: draw_at(ctx, x, y, f, lerp(s0, s1, e), 1.0, rot * e)
    return p

# ---------------- Matt poses ----------------
def matt_pose(ctx, T, t, mo, bend=0.0, hold=None, **kw):
    """Matt, squashed a little when he bends down low; hold = prop drawn in his right hand"""
    ctx.save()
    sq = 1 - 0.12 * bend
    ctx.translate(MX, GROUND); ctx.scale(1, sq); ctx.translate(-MX, -GROUND)
    mattw(ctx, T, t, mo, **kw)
    ctx.restore()
    if hold is not None:
        f, s = hold
        hx, hy = matt_hand(MX, kw.get("right", 0.25), kw.get("hop", 0.0))
        hy = GROUND + (hy - GROUND) * sq
        draw_at(ctx, hx + 10, hy - 40 * s, f, s)

def flowerbed(ctx, T, g, xs=(370, 460, 640, 730), sun=0.0):
    for i, x in enumerate(xs):
        draw_at(ctx, x, 1470, lambda c, i=i: flower(c, T, max(0, min(1, g * 1.2 - i * 0.08)), FLOWCOL[i % 4], 200 + (i % 2) * 40, i), 1.0)
    if sun > 0: draw_at(ctx, 550, 1480, lambda c: sunflower(c, T, sun), 1.0)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big blue bottle pops in and drops into the big blue recycle bin
        m1 = marks(sc, 1); s2 = L[2]["start"]
        park(ctx, T, clean=0.0)
        glow(ctx, 540, 1300, 300, 0.8 * kfrom(t, 0.0, 0.4), T, "#FFF2B8")
        drops = [(1.3, bottle, (540, 900), 1.25), (m1[1] + 0.1, paper, (330, 950), 0.8), (m1[1] + 0.9, box, (750, 950), 0.75)]
        lid = 0.0; bnc = 0.0
        for j, (ta, f, p0, s0) in enumerate(drops):
            if j == 0:
                k = kfrom(t, 0.0, 0.45)
                if t < ta: draw_at(ctx, 540, 900 + 12 * math.sin(T * 3), f, s0 * (0.55 + 0.45 * k), min(1, k * 1.6), 0.12 * math.sin(T * 2))
            elif t < ta:
                pop(ctx, p0[0], p0[1] + 8 * math.sin(T * 3 + j), kfrom(t, ta - 1.0, 0.4), s0, f)
            p = fly(ctx, t, ta, 0.9, p0, (540, 1240), f, s0, 0.35, 120)
            lid = max(lid, ramp(t, ta + 0.2, ta + 0.6) * (1 - ramp(t, ta + 1.0, ta + 1.4)))
            bnc = max(bnc, beat(t, [ta + 1.0], 0.4))
            if t > ta + 0.9: sparkles(ctx, T, T0 + ta + 0.9, 540, 1150, 140, n=6, life=1.4)
        draw_at(ctx, 540, 1470, lambda c: rbin(c, T, lid, bnc), 0.95)
        if t > s2 - 0.3: pop(ctx, 540, 900, kfrom(t, s2 - 0.3, 0.5), 1.0, lambda c: recycle_sym(c, 100, GREEN, T * 0.6))
        title(ctx, TXT["title"], t, BINBLUE)
        pills(ctx, t, [(TXT["hook"], ORNG, 0.2, m1[1] - 0.05), (TXT["recycle"], BINBLUE, m1[1], m1[2] - 0.05),
                       (TXT["nature"], GREEN, m1[2], s2 - 0.05), (TXT["chant"], PINK, s2, dur + 1)], y=650)
        mattw(ctx, T, t, mo, wave_on=(1.0 - ramp(t, L[1]["start"] + 0.4, L[1]["start"] + 0.9)), look=0.4,
              hop=hop_at(t, m1[1], 10, 1.0) + beat_hop(t, [s2 + 0.3, s2 + 0.8], 10))
        bunny_t(ctx, T, hop=hop_at(t, 1.6, 14, 1.2) + beat_hop(t, [s2 + 0.5, s2 + 1.0], 10),
                wave=2.2 + 0.3 * math.sin(T * 5) if t < 2.8 else None)
    elif s == 2:
        # at the park: litter on the grass; recycle means old things can become new things
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
        park(ctx, T, clean=0.0)
        titles(ctx, t, [(TXT["park_t"], GREEN, 0.0), (TXT["means_t"], BINBLUE, s2)])
        pills(ctx, t, [(TXT["park"], GREEN, 0.3, m0[1] - 0.05), (TXT["litter"], ORNG, m0[1], s1 - 0.05),
                       (TXT["help"], TEAL, s1, s2 - 0.05), (TXT["means_t"] + "!", BINBLUE, s2, m2[1] - 0.05),
                       (TXT["old"], BROWN, m2[1], m2[2] - 0.05), (TXT["new"], GREEN, m2[2], dur + 1)], y=650)
        lk = ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, s2, s2 + 0.4))
        for j, (kind, x, y, rot, sz) in enumerate(LITTER):
            if lk > 0: glow(ctx, x, y - 20, 80, lk * (0.6 + 0.4 * math.sin(T * 4 + j)), T, "#FFF2B8")
        if lk > 0:
            for j, (kind, x, y, rot, sz) in enumerate(LITTER):
                draw_at(ctx, x, y, PROPS[kind], sz * (1 + 0.08 * lk * math.sin(T * 4 + j)), 1.0, rot)
        # old -> recycle -> new
        y = 1000
        pop(ctx, 320, y + 8 * math.sin(T * 2), kfrom(t, m2[1] - 0.1, 0.45), 0.9, bottle)
        if t > m2[1] + 0.4:
            pop(ctx, 540, y, kfrom(t, m2[1] + 0.4, 0.45), 1.0, lambda c: recycle_sym(c, 70, GREEN, T * 0.8))
        pop(ctx, 760, y + 8 * math.sin(T * 2 + 1), kfrom(t, m2[2] - 0.1, 0.45), 0.85, bucket)
        if t > m2[2]: sparkles(ctx, T, T0 + m2[2], 760, y, 130, n=8, life=1.8)
        mattw(ctx, T, t, mo, look=0.5, right=0.25 + 1.6 * ramp(t, s1, s1 + 0.3) * (1 - ramp(t, s2, s2 + 0.3)),
              hop=hop_at(t, s1, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, m0[1], 14, 1.2) + hop_at(t, m2[2], 12, 1.0))
    elif s == 3:
        # chant 1: bend down low, pick it up, a bottle, a box, a paper cup!
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
        park(ctx, T, clean=ramp(t, m0[2] + 0.5, s1 + 1.0))
        titles(ctx, t, [(TXT["c1_t"], GREEN, 0.0), (TXT["yourturn"], YT, s2), (TXT["great_t"], GREEN, m2[3])])
        chant_board(ctx, t, T, TXT["c1"], m0[1:5], GREEN, until=s1)
        pills(ctx, t, [(TXT["c1_t"] + "!", GREEN, 0.3, m0[1] - 0.4), (TXT["grownup"], PURP, s1, s2 - 0.05),
                       (TXT["yourturn"], YT, s2, m2[1] - 0.05), (TXT["bend"], GREEN, m2[1], m2[2] - 0.05),
                       (TXT["pickup"], GREEN, m2[2], m2[3] - 0.05), (TXT["great"], PINK, m2[3], dur + 1)], y=650)
        # a bottle, a box, a paper cup pop up in the middle of the grass
        for j, (f, x, ta) in enumerate(((bottle, 400, m0[3]), (box, 565, m0[3] + 0.65), (cup, 730, m0[4]))):
            k = kfrom(t, ta - 0.1, 0.4) * (1 - ramp(t, s1 - 0.3, s1 + 0.2))
            pop(ctx, x, 1245 + 6 * math.sin(T * 2 + j), k, 0.85, f)
        if s1 < t < s2 + 0.3:
            heart(ctx, 540, 1150, 60); ctx.set_source_rgba(*hexc("#FF8FA8", kfrom(t, s1, 0.4) * (1 - ramp(t, s2 - 0.2, s2 + 0.2)))); ctx.fill()
        # your turn: big down arrow, then up arrow
        dk = kfrom(t, m2[1] - 0.1, 0.4) * (1 - ramp(t, m2[2] - 0.2, m2[2]))
        uk = kfrom(t, m2[2] - 0.1, 0.4) * (1 - ramp(t, m2[3] - 0.2, m2[3]))
        act_cue(ctx, 540, 1000, dk, T, lambda c: arrow(c, 0, "#FFFFFF", 0.9), GREEN)
        act_cue(ctx, 540, 1000, uk, T, lambda c: arrow(c, pi, "#FFFFFF", 0.9), TEAL)
        if t > m2[3]: sparkles(ctx, T, T0 + m2[3], 540, 1000, 200, n=10, life=2.0)
        # Matt bends, picks up the bottle by his feet and holds it up
        bend = max(beat(t, [m0[1]], 1.3), beat(t, [m2[1]], 1.6))
        up = max(ramp(t, m0[2], m0[2] + 0.4) * (1 - ramp(t, m0[3] + 0.6, m0[3] + 1.0)),
                 ramp(t, m2[2], m2[2] + 0.4) * (1 - ramp(t, m2[3] + 0.8, m2[3] + 1.2)))
        right = 0.25 + 0.45 * bend + 2.2 * up
        held = t > m0[2] - 0.05 and t < m0[3] + 0.8
        if not held and t < m0[2]:
            draw_at(ctx, 310, 1470, bottle, 0.5, 1.0, -1.3)
        matt_pose(ctx, T, t, mo, bend=bend, right=right, look=0.5,
                  hold=(bottle, 0.55) if held else None, hop=hop_at(t, m2[3], 12, 1.2))
        bunny_t(ctx, T, hop=beat_hop(t, m0[1:5], 10) + beat_hop(t, m2[1:3], 10) + hop_at(t, m2[3], 14, 1.2))
    elif s == 4:
        # chant 2: paper, bottle, box and can go plop into the recycle bin; clap, clap!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        park(ctx, T)
        titles(ctx, t, [(TXT["c2_t"], BLUE, 0.0), (TXT["yourturn"], YT, s1)])
        chant_board(ctx, t, T, TXT["c2"], m0[1:5], BLUE, until=s1)
        pills(ctx, t, [(TXT["c2_t"] + "!", BLUE, 0.3, m0[1] - 0.4), (TXT["yourturn"], YT, s1, m1[1] - 0.05),
                       (TXT["clap"], ORNG, m1[1], m1[2] - 0.05), (TXT["yeswecan"], GREEN, m1[2], s2 - 0.05),
                       (TXT["plop"], BINBLUE, s2, dur + 1)], y=650)
        items = [(paper, (330, 1180), m0[1] - 0.2), (bottle, (760, 1180), m0[1] + 0.55), (box, (330, 1180), m0[2] - 0.2),
                 (can, (760, 1180), m0[2] + 0.55), (cup, (320, 1150), s2 - 0.3)]
        lid = 0.0; bnc = 0.0
        for j, (f, p0, ta) in enumerate(items):
            if ta - 0.6 < t < ta: pop(ctx, p0[0], p0[1], kfrom(t, ta - 0.6, 0.35), 0.8, f)
            fly(ctx, t, ta, 0.8, p0, (540, 1260), f, 0.8, 0.35, 140)
            lid = max(lid, ramp(t, ta + 0.1, ta + 0.5) * (1 - ramp(t, ta + 0.9, ta + 1.2)))
            bnc = max(bnc, beat(t, [ta + 0.9], 0.4))
        bk = beat(t, [m0[3]], 1.6)
        if bk > 0: glow(ctx, 540, 1330, 200, bk, T, "#CFE6FF")
        draw_at(ctx, 540, 1480, lambda c: rbin(c, T, lid, bnc), 0.8)
        if t > m0[4]: sparkles(ctx, T, T0 + m0[4], 540, 1230, 170, n=8, life=1.8)
        if t > s2 + 0.5: sparkles(ctx, T, T0 + s2 + 0.5, 540, 1230, 150, n=8, life=1.6)
        # your turn: clapping hands
        ck = kfrom(t, s1 + 0.1, 0.4) * (1 - ramp(t, s2 - 0.3, s2))
        clapk = max(beat(t, [m1[1], m1[1] + 0.5], 0.35), beat(t, [m1[2] + 0.6], 0.35))
        act_cue(ctx, 540, 960, ck, T, lambda c: draw_at(c, 0, 10, lambda cc: hands(cc, clapk), 1.0), ORNG)
        armbeat = beat(t, [m1[1], m1[1] + 0.5, m1[2] + 0.6], 0.35) + beat(t, m0[1:5], 0.5) * 0.6
        throw = ramp(t, s2 - 0.6, s2 - 0.3) * (1 - ramp(t, s2 - 0.1, s2 + 0.3))
        matt_pose(ctx, T, t, mo, look=0.5, left=0.25 + 1.6 * armbeat, right=0.25 + 1.6 * armbeat + 1.4 * throw,
                  hop=hop_at(t, s2 + 0.5, 10, 1.0))
        bunny_t(ctx, T, hop=beat_hop(t, m0[1:5], 10) + beat_hop(t, [m1[1], m1[1] + 0.5], 12),
                wave=(2.2 + 0.3 * math.sin(T * 6)) if m1[2] < t < s2 else None)
    elif s == 5:
        # old things become new: paper -> book, bottle -> bucket
        s1 = L[0]["start"]; m1 = marks(sc, 0); s2 = L[1]["start"]; m2 = marks(sc, 1); s3 = L[2]["start"]
        park(ctx, T)
        title(ctx, TXT["new_t"], t, GREEN)
        pills(ctx, t, [(TXT["paper"].capitalize() + "...", BROWN, s1, m1[2] - 0.05),
                       (TXT["paperbook"], BLUE, m1[2], s2 - 0.05), (TXT["bottle"].capitalize() + "...", BROWN, s2, m2[2] - 0.05),
                       (TXT["bottlebucket"], ORNG, m2[2], s3 - 0.05), (TXT["wow"], PINK, s3, dur + 1)], y=650)
        for (ta, tm, tb, f0, f1, y, col) in ((s1, m1[1], m1[2], paper, book, 880, BLUE), (s2, m2[1], m2[2], bottle, bucket, 1165, ORNG)):
            pop(ctx, 320, y + 6 * math.sin(T * 2), kfrom(t, ta, 0.45), 0.82, f0)
            if t > tm - 0.1:
                pop(ctx, 540, y, kfrom(t, tm - 0.1, 0.45), 1.0, lambda c, col=col: recycle_sym(c, 62, col, T * 1.2))
                ak = max(kfrom(t, tm, 0.5), 0.001)
                for xx in (425, 655):
                    ctx.save(); ctx.translate(xx, y); ctx.scale(ak, ak)
                    ctx.new_path(); ctx.move_to(-20, -22); ctx.line_to(14, 0); ctx.line_to(-20, 22)
                    ctx.set_source_rgba(*hexc(col, 0.8)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.restore()
            if t > tb - 0.1:
                glow(ctx, 760, y, 140, kfrom(t, tb, 0.4), T, "#FFF2B8")
                pop(ctx, 760, y + 6 * math.sin(T * 2 + 1), kfrom(t, tb - 0.1, 0.45), 0.8, f1)
                sparkles(ctx, T, T0 + tb, 760, y, 130, n=6, life=1.6)
        if t > s3: floating_hearts(ctx, T, T0 + s3, 540, 1250, n=5, life=2.2)
        mattw(ctx, T, t, mo, look=0.5, left=0.25 + 1.9 * ramp(t, s3, s3 + 0.3), right=0.25 + 1.9 * ramp(t, s3, s3 + 0.3),
              hop=hop_at(t, s3, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, m1[2], 12, 1.0) + hop_at(t, m2[2], 12, 1.0) + hop_at(t, s3, 12, 1.2))
    elif s == 6:
        # chant 3: turn off the tap, drip, drop, stop! save the water, every drop!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        park(ctx, T)
        titles(ctx, t, [(TXT["c3_t"], TEAL, 0.0), (TXT["yourturn"], YT, s1), (TXT["great_t"], GREEN, m1[3])])
        chant_board(ctx, t, T, TXT["c3"], m0[1:5], TEAL, until=s1)
        pills(ctx, t, [(TXT["c3_t"] + "!", TEAL, 0.3, m0[1] - 0.4), (TXT["yourturn"], YT, s1, m1[1] - 0.05),
                       (TXT["twist"], TEAL, m1[1], m1[2] - 0.05), (TXT["tapoff"], BLUE, m1[2], m1[3] - 0.05),
                       (TXT["wonderful"], PINK, m1[3], dur + 1)], y=650)
        stop1 = m0[2] + 1.0
        flow = (1 - ramp(t, stop1 - 0.2, stop1)) + ramp(t, s1 - 0.2, s1 + 0.2) * (1 - ramp(t, m1[2] + 0.3, m1[2] + 0.5))
        twist = 1.4 * ramp(t, m0[1] + 0.2, stop1) - 1.4 * ramp(t, s1, s1 + 0.4) + 1.4 * ramp(t, m1[1] + 0.2, m1[2] + 0.4)
        draw_at(ctx, 600, 1480, lambda c: tap(c, T, min(1, flow), twist), 0.9)
        if t > stop1: sparkles(ctx, T, T0 + stop1, 663, 1230, 100, n=6, life=1.4)
        if t > m0[3]:
            dk = kfrom(t, m0[3], 0.45) * (1 - ramp(t, s1 - 0.3, s1))
            glow(ctx, 800, 1130, 110, dk, T, "#D6ECFF")
            pop(ctx, 800, 1130 + 6 * math.sin(T * 2), dk, 1.0, lambda c: (dropl(c, 0, 10, 50), heart(c, 0, 25, 18), c.set_source_rgba(1, 1, 1, 0.9), c.fill()))
        tk = kfrom(t, m1[1] - 0.1, 0.4) * (1 - ramp(t, m1[3] - 0.2, m1[3]))
        act_cue(ctx, 540, 950, tk, T, lambda c: twist_arrow(c, T), TEAL)
        if t > m1[3]: sparkles(ctx, T, T0 + m1[3], 540, 1000, 200, n=10, life=2.0)
        tw = ramp(t, m0[1], m0[1] + 0.3) * (1 - ramp(t, stop1, stop1 + 0.3)) + ramp(t, m1[1], m1[1] + 0.3) * (1 - ramp(t, m1[3], m1[3] + 0.3))
        matt_pose(ctx, T, t, mo, look=0.6, right=0.25 + tw * (1.3 + 0.25 * math.sin(T * 8)), hop=hop_at(t, m1[3], 12, 1.2))
        bunny_t(ctx, T, hop=beat_hop(t, m0[2:3] + [m0[2] + 0.45, m0[2] + 0.9], 10) + hop_at(t, m1[3], 14, 1.2))
    elif s == 7:
        # chant 4: water the flowers, watch them grow, be kind to bugs; grow up tall like a flower
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        park(ctx, T)
        titles(ctx, t, [(TXT["c4_t"], ORNG, 0.0), (TXT["yourturn"], YT, s1)])
        chant_board(ctx, t, T, TXT["c4"], m0[1:5], ORNG, until=s1)
        pills(ctx, t, [(TXT["c4_t"] + "!", ORNG, 0.3, m0[1] - 0.4), (TXT["yourturn"], YT, s1, m1[1] - 0.05),
                       (TXT["grow"], GREEN, m1[1], m1[2] - 0.05), (TXT["likeflower"], PINK, m1[2], s2 - 0.05),
                       (TXT["sunflower"], GOLD, s2, dur + 1)], y=650)
        g = 0.15 + 0.85 * ease(seq(t, m0[2] - 0.3, 1.6))
        sun = ease(seq(t, m1[1], 2.6))
        flowerbed(ctx, T, g, sun=sun)
        # gentle rain drops from a little cloud while we water
        wk = ramp(t, m0[1] - 0.2, m0[1] + 0.2) * (1 - ramp(t, m0[2] + 0.6, m0[2] + 1.0))
        if wk > 0:
            for i in range(10):
                p = (T * 1.2 + i * 0.37) % 1.0
                dropl(ctx, 380 + (i * 47) % 360, 1130 + p * 250, 12, wk * (1 - p))
        bk = kfrom(t, m0[3] - 0.1, 0.5)
        if bk > 0: draw_at(ctx, lerp(300, 410, ease(seq(t, m0[3], 3.0))), 1505, ladybug, 0.8 * bk)
        fk = kfrom(t, m0[4] - 0.1, 0.5)
        if fk > 0: draw_at(ctx, 690 + 60 * math.sin(T * 0.9), 1150 + 30 * math.sin(T * 1.7), lambda c: butterfly(c, T), 0.8 * fk)
        uk = kfrom(t, m1[1] - 0.1, 0.4) * (1 - ramp(t, s2 - 0.2, s2))
        act_cue(ctx, 820, 950, uk, T, lambda c: arrow(c, pi, "#FFFFFF", 0.9), GREEN)
        if t > s2: sparkles(ctx, T, T0 + s2, 550, 1100, 150, n=8, life=2.0)
        tall = ramp(t, m1[1], m1[1] + 0.5) * (1 - ramp(t, dur - 0.9, dur - 0.3))
        matt_pose(ctx, T, t, mo, look=0.5, left=0.25 + 2.5 * tall, right=0.25 + 2.5 * tall + 0.8 * beat(t, [m0[1]], 1.2),
                  hop=hop_at(t, m1[2], 12, 1.0))
        bunny_t(ctx, T, hop=8 * tall + hop_at(t, m1[2], 12, 1.0), wave=(2.6 if tall > 0.5 else None))
    elif s == 8:
        # help Bunny: she found a bottle. Where does it go? your turn!
        m0 = marks(sc, 0)
        park(ctx, T)
        titles(ctx, t, [(TXT["help_t"], PINK, 0.0), (TXT["yourturn"], YT, m0[2])])
        pills(ctx, t, [(TXT["found"], PINK, 0.3, m0[1] - 0.05), (TXT["where"], ORNG, m0[1], m0[2] - 0.05),
                       (TXT["yourturn"], YT, m0[2], dur + 1)], y=650)
        draw_at(ctx, 470, 1480, lambda c: rbin(c, T), 0.8)
        bk = kfrom(t, 0.4, 0.5)
        glow(ctx, 740, 1210, 120, bk * (0.6 + 0.3 * math.sin(T * 4)), T, "#FFF2B8")
        pop(ctx, 740, 1210 + 8 * math.sin(T * 2.5), bk, 0.8, bottle)
        q_cue(ctx, 540, 950, kfrom(t, m0[1] + 0.3, 0.5), T)
        mattw(ctx, T, t, mo, look=0.6)
        bunny_t(ctx, T, hop=hop_at(t, 0.4, 14, 1.2), wave=2.0 + 0.2 * math.sin(T * 4) if t > 0.4 else None)
    elif s == 9:
        # the answer: into the recycle bin! and the box too. Thank you, Bunny!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        park(ctx, T)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[2])])
        pills(ctx, t, [(TXT["hmm"], YT, 0.2, m0[1] - 0.05), (TXT["inbin"], BINBLUE, m0[1], m0[2] - 0.05),
                       (TXT["yes"], GREEN, m0[2], s1 - 0.05), (TXT["abox"], ORNG, s1, m1[1] - 0.05),
                       (TXT["bintoo"], BINBLUE, m1[1], s2 - 0.05), (TXT["thanks"], PINK, s2, dur + 1)], y=650)
        q_cue(ctx, 540, 950, 1 - ramp(t, m0[1] - 0.3, m0[1]), T)
        lid = 0.0; bnc = 0.0
        for f, ta, tshow in ((bottle, m0[1], -1.0), (box, m1[1], s1)):
            if t < ta and t > tshow:
                pop(ctx, 740, 1210 + 8 * math.sin(T * 2.5), kfrom(t, tshow, 0.4) if tshow > 0 else 1.0, 0.8, f)
            fly(ctx, t, ta, 0.9, (740, 1210), (470, 1250), f, 0.8, 0.35, 200)
            lid = max(lid, ramp(t, ta + 0.2, ta + 0.6) * (1 - ramp(t, ta + 1.0, ta + 1.4)))
            bnc = max(bnc, beat(t, [ta + 1.0], 0.4))
            if t > ta + 0.9: sparkles(ctx, T, T0 + ta + 0.9, 470, 1180, 150, n=8, life=1.6)
        draw_at(ctx, 470, 1480, lambda c: rbin(c, T, lid, bnc), 0.8)
        if t > s2: floating_hearts(ctx, T, T0 + s2, 620, 1150, n=5, life=2.4)
        mattw(ctx, T, t, mo, look=0.6, wave_on=ramp(t, s2, s2 + 0.3) * (1 - ramp(t, dur - 0.8, dur - 0.4)), hop=hop_at(t, m0[2], 12, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[2], 14, 1.0) + hop_at(t, m1[1] + 0.9, 12, 1.0) + hop_at(t, s2 + 0.3, 12, 1.0))
    elif s == 10:
        # the Earth is our home; give the Earth a big hug!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        park(ctx, T)
        titles(ctx, t, [(TXT["earth_t"], BLUE, 0.0), (TXT["yourturn"], YT, s1)])
        pills(ctx, t, [(TXT["home"], BLUE, 0.3, m0[1] - 0.05), (TXT["clean"], GREEN, m0[1], s1 - 0.05),
                       (TXT["yourturn"], YT, s1, m1[1] - 0.05), (TXT["hug"], PINK, m1[1], dur + 1)], y=650)
        hugk = ramp(t, m1[2] - 0.2, m1[2] + 0.4)
        ek = kfrom(t, 0.3, 0.6)
        glow(ctx, 540, 1060, 260, ek * (0.6 + 0.3 * hugk), T, "#FFE3EC" if hugk > 0.3 else "#DFF1FF")
        pop(ctx, 540, 1060 + 6 * math.sin(T * 2), ek, 1.0 - 0.06 * beat(t, [m1[2] + 0.2], 0.8), lambda c: earth(c, T, 175))
        if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 540, 1060, 230, n=10, life=2.2)
        if hugk > 0:
            ctx.new_path(); ctx.arc(540, 1060, 205, pi * 0.15, pi * 0.85)
            ctx.set_source_rgba(*hexc("#FF8FA8", 0.85 * hugk)); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            ctx.new_path(); ctx.arc(540, 1060, 205, pi * 1.15, pi * 1.85); ctx.stroke()
            floating_hearts(ctx, T, T0 + m1[2], 540, 900, n=6, life=2.4)
        wide = ramp(t, m1[1] - 0.2, m1[1] + 0.3)
        matt_pose(ctx, T, t, mo, look=0.6, left=0.25 + 1.4 * wide - 1.0 * hugk, right=0.25 + 1.4 * wide - 1.0 * hugk, hop=hop_at(t, m0[2], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[2], 12, 1.0) + hop_at(t, m1[2], 12, 1.2))
    elif s == 11:
        # recap: four cards one by one
        m0 = marks(sc, 0); s1 = L[1]["start"]
        park(ctx, T)
        title(ctx, TXT["rem_t"], t, PINK)
        PX = [(190, 900), (410, 820), (670, 820), (890, 900)]
        for j in range(4):
            k = kfrom(t, m0[j + 1] - 0.1, 0.45)
            if k <= 0: continue
            lit = beat(t, [m0[j + 1] + 0.2], 0.9) + 0.3 * ramp(t, s1, s1 + 0.4)
            x, y0 = PX[j]; y = y0 + 6 * math.sin(T * 2 + j)
            if lit > 0: glow(ctx, x, y, 120, min(1, lit), T, "#FFF2B8")
            pop(ctx, x, y, k, 0.62 + 0.04 * min(1, lit), lambda c, j=j: icon_card(c, REM_ICONS[j], REMCOL[j], T, 150, min(1, lit)))
            label_tag(ctx, x, y0 + 135, TXT["short"][j], REMCOL[j], k, maxw=190)
        items = [(TXT["rem_t"], PINK, 0.3, m0[1] - 0.15)]
        items += [(TXT["rem"][j], REMCOL[j], m0[j + 1] - 0.1, (m0[j + 2] - 0.05) if j < 3 else s1 - 0.05) for j in range(4)]
        items.append((TXT["everyday"], GREEN, s1, dur + 1))
        pills(ctx, t, items, y=650)
        if t > s1: floating_hearts(ctx, T, T0 + s1, 540, 1200, n=5, life=2.4)
        mattw(ctx, T, t, mo, look=0.4, left=0.25 + 1.9 * ramp(t, s1, s1 + 0.3), right=0.25 + 1.9 * ramp(t, s1, s1 + 0.3),
              hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, m0[1:5], 10))
        bunny_t(ctx, T, hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, m0[1:5], 10))
    else:
        # goodbye: the park is clean and the flowers bloom
        m0 = marks(sc, 0); s1 = L[1]["start"]
        bl = ease(seq(t, m0[1] - 0.3, 1.6))
        park(ctx, T, clean=1.0, bloom=bl)
        flowerbed(ctx, T, 0.5 + 0.5 * bl, sun=1.0)
        draw_at(ctx, 780, 1150 + 25 * math.sin(T * 1.6), lambda c: butterfly(c, T), 0.7)
        draw_at(ctx, 330 + 40 * math.sin(T * 1.1), 1080 + 20 * math.sin(T * 2.1), lambda c: butterfly(c, T + 0.4), 0.55)
        title(ctx, TXT["bye_t"], t, BINBLUE)
        pills(ctx, t, [(TXT["cleanpark"], GREEN, 0.3, m0[1] - 0.05), (TXT["bloom"], PINK, m0[1], s1 - 0.05),
                       (TXT["bye"], PINK, s1, dur + 1)], y=650)
        if t > m0[1]: sparkles(ctx, T, T0 + m0[1] + 0.2, 550, 1250, 260, n=10, life=2.4)
        floating_hearts(ctx, T, T0 + s1, 540, 1000, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 540, 1000, n=6, life=3.0)
        mattw(ctx, T, t, mo, wave_on=ramp(t, s1 - 0.3, s1), look=0.4, hop=hop_at(t, m0[1], 10, 1.0))
        bunny_t(ctx, T, wave=(2.2 + 0.3 * math.sin(T * 5)) if t > s1 - 0.3 else None, hop=hop_at(t, m0[1], 12, 1.0))
