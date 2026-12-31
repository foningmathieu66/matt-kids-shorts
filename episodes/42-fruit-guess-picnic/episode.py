"""Episode 42: Guess the Fruit! — a fruit guessing game at a picnic in the orchard.
Second pass through lesson 12 (healthy fruits). Episode 12 was a lesson with examples in a sunny
kitchen; this one is a guessing game on a checkered picnic blanket under two fruit trees.
Four rounds: a fruit peeks out of Matt's picnic basket (a yellow curvy tip, a green pear neck,
two red cherries on one stem, spiky pineapple leaves), the narrator gives clues (color, shape),
children guess on their turn, then the fruit jumps out. Then a "What's missing?" game on a tray
(close your eyes, 1, 2, 3, open: the pear is gone! Bunny was hiding it), a recap with four fruit
cards, and a goodbye where the fruits bounce on the basket.
The hook: the big picnic basket with pineapple leaves wiggling out, three fruits floating
around a pink "?" under the title."""
from lib import *
TITLE = "Guess the Fruit!"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Your-turn answers open the next scene with "Let's see...",
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, let's play a fruit game!|Guess the fruit!"),
    (1, N, "And here comes Bunny!"),
    (2, N, "Matt and Bunny are having a picnic!"),
    (2, N, "Fruits are healthy.|They help us grow strong!"),
    (2, M, "Some fruits are hiding in my basket!"),
    (3, N, "Round one.|Something is peeking out!"),
    (3, N, "It is yellow,|long,|and curvy."),
    (3, N, "What fruit is it?|Your turn!"),
    (4, N, "Let's see...|It's a banana!|Great job!"),
    (4, M, "A banana is soft,|and sweet inside!"),
    (5, N, "Round two.|This fruit is green."),
    (5, N, "Round at the bottom,|small at the top."),
    (5, N, "What fruit is it?|Your turn!"),
    (6, N, "Let's see...|It's a pear!|Yes!"),
    (6, M, "Mmm, a sweet,|juicy pear!"),
    (7, N, "Round three.|Two little red fruits,|on one stem."),
    (7, N, "Small,|and sweet."),
    (7, N, "What fruit is it?|Your turn!"),
    (8, N, "Let's see...|Cherries!|Two red cherries!"),
    (8, M, "They look like best friends,|holding hands!"),
    (9, N, "Last round!|Look at the spiky leaves on top!"),
    (9, N, "It is big,|bumpy,|and yellow inside."),
    (9, N, "What fruit is it?|Your turn!"),
    (10, N, "Let's see...|A pineapple!|Wow!"),
    (10, M, "You guessed them all!|Hooray!"),
    (11, N, "What's missing?"),
    (11, N, "Banana,|pear,|cherries,|pineapple."),
    (11, N, "Close your eyes...|one,|two,|three...|Open!"),
    (11, N, "Which fruit is gone?|Your turn!"),
    (12, N, "Let's see...|The pear!|Bunny was hiding it!"),
    (12, M, "Silly Bunny!|Let's put it back."),
    (13, N, "Let's remember!"),
    (13, N, "Banana.|Pear.|Cherries.|Pineapple."),
    (13, M, "Which fruit do you like best?"),
    (14, N, "Wash your fruit,|and enjoy a yummy snack!"),
    (14, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Guess the Fruit!", q="?",
    hook="What is in the basket?", game="A fruit game!", guess="Guess the fruit!",
    picnic_t="A Fruit Picnic", picnic="A picnic!",
    healthy="Fruits are healthy!", strong="They help us grow strong!",
    hiding="Fruits are hiding!",
    yourturn="Your turn!", look="Look at the basket!", what="What fruit is it?", letssee="Let's see...",
    rounds=[
        dict(name="banana", r="Round 1", c0=["Peeking out!"], c1=["Yellow", "Long", "Curvy"]),
        dict(name="pear", r="Round 2", c0=["Green"], c1=["Round at the bottom", "Small at the top"]),
        dict(name="cherries", r="Round 3", c0=["Two little red fruits", "On one stem"], c1=["Small", "Sweet"]),
        dict(name="pineapple", r="Last Round!", c0=["Spiky leaves!"], c1=["Big", "Bumpy", "Yellow inside"]),
    ],
    names=dict(banana="Banana", pear="Pear", cherries="Cherries", pineapple="Pineapple"),
    ans=dict(banana=["A banana!", "Great job!"], pear=["A pear!", "Yes!"],
             cherries=["Cherries!", "Two red cherries!"], pineapple=["A pineapple!", "Wow!"]),
    after=dict(banana=["Soft", "Sweet inside!"], pear=["Sweet", "Juicy!"],
               cherries=["Best friends", "Holding hands!"], pineapple=["You guessed them all!", "Hooray!"]),
    miss_t="What's Missing?", newgame="A new game!", close="Close your eyes...", nums=["1", "2", "3"], open="Open!",
    gone="Which fruit is gone?", pear_found="The pear!", hiding_b="Bunny was hiding it!",
    silly="Silly Bunny!", back="Let's put it back!", great_look="Great looking!",
    rem_t="Let's Remember!", best="Which do you like best?",
    bye_t="Bye-Bye, Friends!", wash="Wash your fruit!", snack="Enjoy a yummy snack!", kind="Be kind!",
)

# ---------------- colors and layout ----------------
RED, GOLD, GREEN, PURP = "#D9534A", "#D99A00", "#3FA34D", "#8A5CC8"
PINK, TEAL, ORNG, BROWN = "#D9467A", "#1E9AA0", "#E0742A", "#9A6034"
YT = "#E8467C"
MX, MS = 185, 0.68
BX, BS = 900, 0.5
CX = 565          # center of the stage
RIM = 1210        # basket rim line
BK = 1.3          # basket scale
FRUITS = ["banana", "pear", "cherries", "pineapple"]
FCOL = dict(banana=GOLD, pear=GREEN, cherries=RED, pineapple=ORNG)
PEEK = dict(banana=(-5, -0.95), pear=(22, 0.0), cherries=(-78, 0.0), pineapple=(50, 0.0))   # (center y below rim, rotation)
TRAY = [(300, 1015), (470, 1015), (640, 1015), (810, 1015)]

# ---------------- small helpers ----------------
def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

def kfrom(t, t0, d=0.45):
    return ease_out((t - t0) / d) if t >= t0 else 0.0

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

def pills(ctx, t, items, y=690, size=62, x=540):
    """items: (label, color, t_in, t_out) shown one after another in the same spot."""
    for lab, col, a, b in items:
        pill(ctx, x, y, lab, col, kfrom(t, a, 0.4) * (1 - ramp(t, b - 0.25, b)), size)

def seq(items, end):
    """[(label, color, t_in)] -> pills items, each lasting until the next one starts."""
    out = []
    for i, (lab, col, a) in enumerate(items):
        b = items[i + 1][2] - 0.05 if i + 1 < len(items) else end
        out.append((lab, col, a, b))
    return out

def titles(ctx, t, items):
    """items: (label, color, t_on); each title replaces the one before it."""
    for i, (lab, col, a) in enumerate(items):
        b = items[i + 1][2] if i + 1 < len(items) else 1e9
        if not (a <= t < b): continue
        ctx.push_group(); title(ctx, lab, (t - a + 0.1) if a > 0 else 5.0, col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, b - 0.4, b))

def glow(ctx, x, y, r, k, T, col="#FFE066"):
    if k <= 0: return
    for rr, al in ((1.0, 0.22), (0.72, 0.32)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(T * 5)), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col, al * k)); ctx.fill()

def q_cue(ctx, x, y, k, T, s=1.0):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 78, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(9); c.stroke()
        text(c, TXT["q"], 0, 38, 112, YT)
    glow(ctx, x, y, 130 * s, 0.6 * k, T, "#FFE3EC")
    pop(ctx, x, y, k, s * (1 + 0.06 * math.sin(T * 2 * pi * 0.9)), d)

def mattw(ctx, T, mo, x=MX, s=MS, left=0.25, right=0.25, hop=0.0, look=0.0, wave_on=0.0, cheer=0.0, point=0.0):
    l = left + (2.5 - left) * cheer
    r = right + (2.5 - right) * cheer
    r = r + (1.6 - r) * point
    r = r + (wave_angle(T) - r) * wave_on
    matt(ctx, x, GROUND, s, T, left=l, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None):
    bunny(ctx, x, GROUND, s, T, wave=wave, hop=hop, flip=True)

def bwave(T):
    return 2.2 + 0.3 * math.sin(T * 5)

# ---------------- faces ----------------
def eyes(ctx, pts, r, T, seed=0.0):
    b = blink(T, seed)
    for x, y in pts:
        ellipse(ctx, x, y, r, r * 1.25 * b); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()
        if b > 0.5:
            ctx.new_path(); ctx.arc(x - r * 0.35, y - r * 0.45, r * 0.38, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()

def blush(ctx, pts, r):
    for x, y in pts:
        ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F28C9B", 0.5)); ctx.fill()

def smile(ctx, x, y, w):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(x, y - w * 0.45, w * 0.7, pi * 0.25, pi * 0.75)
    ctx.set_source_rgba(*hexc("#7A3A33")); ctx.set_line_width(5); ctx.stroke()

def face(ctx, x, y, s, T, seed=0.0):
    eyes(ctx, [(x - 20 * s, y), (x + 20 * s, y)], 7 * s, T, seed)
    blush(ctx, [(x - 36 * s, y + 16 * s), (x + 36 * s, y + 16 * s)], 9 * s)
    smile(ctx, x, y + 22 * s, 16 * s)

# ---------------- fruits (centered at 0,0, about 260 px tall) ----------------
def shine(ctx, x, y, rx, ry, rot=-0.5):
    ellipse(ctx, x, y, rx, ry, rot); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()

def banana(ctx, T, fc=True):
    def body():
        ctx.new_path(); ctx.move_to(-122, -46)
        ctx.curve_to(-92, 98, 92, 98, 126, -66)
        ctx.curve_to(132, -84, 118, -88, 112, -72)
        ctx.curve_to(78, 4, -72, 4, -100, -58)
        ctx.curve_to(-106, -70, -124, -62, -122, -46); ctx.close_path()
    body(); fs(ctx, "#FFD93D", lw=6)
    ctx.save(); body(); ctx.clip()
    ctx.new_path(); ctx.move_to(-110, -20); ctx.curve_to(-70, 75, 70, 75, 115, -35)
    ctx.set_source_rgba(*hexc("#F2B82A", 0.8)); ctx.set_line_width(16); ctx.stroke(); ctx.restore()
    ctx.new_path(); ctx.arc(-118, -50, 9, 0, 2 * pi); ctx.set_source_rgba(*hexc("#7A5230")); ctx.fill()
    rrect(ctx, 110, -100, 22, 34, 8); fs(ctx, "#8FAE3A", lw=4)
    if fc: face(ctx, 0, 22, 1.0, T, 0.3)

def pear(ctx, T, fc=True):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -100); ctx.curve_to(2, -120, 8, -135, 16, -150)
    ctx.set_source_rgba(*hexc("#7A5230")); ctx.set_line_width(12); ctx.stroke()
    ellipse(ctx, 50, -132, 36, 17, -0.4); fs(ctx, "#4FB05A", lw=4)
    ctx.new_path(); ctx.move_to(0, -108)
    ctx.curve_to(46, -108, 58, -60, 54, -28); ctx.curve_to(118, 6, 118, 140, 0, 140)
    ctx.curve_to(-118, 140, -118, 6, -54, -28); ctx.curve_to(-58, -60, -46, -108, 0, -108); ctx.close_path()
    fs(ctx, "#B5DB5C", lw=6)
    shine(ctx, -50, 20, 16, 34, 0.3)
    if fc: face(ctx, 0, 60, 1.0, T, 0.8)

def cherries(ctx, T, fc=True, lean=0.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for x0 in (-58, 58):
        ctx.new_path(); ctx.move_to(x0, 18)
        ctx.curve_to(x0 * 0.8, -40, 0, -80, 6, -118)
        ctx.set_source_rgba(*hexc("#5E8C2E")); ctx.set_line_width(9); ctx.stroke()
    ellipse(ctx, 44, -112, 40, 18, -0.3); fs(ctx, "#4FB05A", lw=4)
    for i, x0 in enumerate((-58, 58)):
        ctx.new_path(); ctx.arc(x0, 72, 60, 0, 2 * pi); fs(ctx, "#E3364A", lw=6)
        shine(ctx, x0 - 22, 48, 11, 20, -0.5)
        if fc:
            lk = lean * (1 if i == 0 else -1)
            face(ctx, x0 + lk * 8, 78, 0.75, T, 0.5 + i)

def pineapple(ctx, T, fc=True):
    for j, (a, ln) in enumerate(((-0.55, 95), (-0.25, 120), (0.0, 135), (0.25, 120), (0.55, 95))):
        ctx.save(); ctx.translate(0, -58); ctx.rotate(a + 0.03 * math.sin(T * 2 + j))
        ctx.new_path(); ctx.move_to(-17, 0); ctx.curve_to(-14, -ln * 0.6, -4, -ln * 0.9, 0, -ln)
        ctx.curve_to(4, -ln * 0.9, 14, -ln * 0.6, 17, 0); ctx.close_path()
        fs(ctx, ("#3E9E4A", "#57B85A")[j % 2], lw=4); ctx.restore()
    ellipse(ctx, 0, 52, 92, 115); fs(ctx, "#F6B93B", lw=6)
    ctx.save(); ellipse(ctx, 0, 52, 92, 115); ctx.clip()
    ctx.set_source_rgba(*hexc("#C98A1E", 0.75)); ctx.set_line_width(5)
    for k in range(-6, 7):
        ctx.new_path(); ctx.move_to(k * 42 - 150, -80); ctx.line_to(k * 42 + 150, 190); ctx.stroke()
        ctx.new_path(); ctx.move_to(k * 42 + 150, -80); ctx.line_to(k * 42 - 150, 190); ctx.stroke()
    ctx.restore()
    shine(ctx, -46, 10, 14, 32, 0.25)
    if fc:
        rrect(ctx, -52, 36, 104, 62, 30); ctx.set_source_rgba(*hexc("#FFE08A", 0.9)); ctx.fill()
        face(ctx, 0, 56, 0.9, T, 1.7)

DRAW = dict(banana=banana, pear=pear, cherries=cherries, pineapple=pineapple)
def fruit(ctx, name, T, fc=True, **kw):
    DRAW[name](ctx, T, fc, **kw)

# ---------------- props ----------------
def basket_back(ctx):
    # handle and the dark inside of the basket (drawn behind the fruit)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(0, 10, 175, pi * 1.04, pi * 1.96)
    ctx.set_source_rgba(*hexc("#7A4E2A")); ctx.set_line_width(34); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 10, 175, pi * 1.04, pi * 1.96)
    ctx.set_source_rgba(*hexc("#C98B4E")); ctx.set_line_width(22); ctx.stroke()
    ellipse(ctx, 0, 0, 200, 34); ctx.set_source_rgba(*hexc("#6E4524")); ctx.fill()

def basket_front(ctx):
    ctx.new_path(); ctx.move_to(-205, 0); ctx.line_to(205, 0); ctx.line_to(165, 200); ctx.line_to(-165, 200); ctx.close_path()
    fs(ctx, "#D9A066", lw=6)
    ctx.save(); ctx.new_path(); ctx.move_to(-205, 0); ctx.line_to(205, 0); ctx.line_to(165, 200); ctx.line_to(-165, 200); ctx.close_path(); ctx.clip()
    for r in range(5):
        y = 22 + r * 40
        for k in range(-6, 7):
            x = k * 44 + (22 if r % 2 else 0)
            rrect(ctx, x - 18, y - 12, 36, 24, 11); ctx.set_source_rgba(*hexc("#C4874C", 0.9)); ctx.fill()
    ctx.restore()
    # checkered napkin band and rim
    rrect(ctx, -215, -14, 430, 34, 17); fs(ctx, "#B9773F", lw=5)
    ctx.save(); rrect(ctx, -150, 34, 300, 46, 10); ctx.clip()
    for k in range(-8, 8):
        ctx.rectangle(k * 20, 34, 10, 46); ctx.set_source_rgba(*hexc("#E8504A", 0.9)); ctx.fill()
    ctx.restore()
    rrect(ctx, -150, 34, 300, 46, 10); ctx.set_source_rgba(*hexc("#4A3B35", 0.3)); ctx.set_line_width(4); ctx.stroke()

def basket_with(ctx, T, name=None, rise=0.0, wig=0.0, scale_up=0.1):
    """Basket at (0,0)=rim center. rise: 0 = peeking, 1 = fully out above the basket."""
    basket_back(ctx)
    if name:
        py, rot = PEEK[name]
        ty = -190
        y = py + (ty - py) * ease(rise) + 5 * math.sin(T * 2.4) * (1 - rise)
        s = 1.0 + scale_up * ease(rise)
        r = rot * (1 - ease(rise)) + 0.08 * wig * math.sin(T * 9)
        ctx.save()
        if rise < 1:
            ctx.rectangle(-400, -900, 800, 905); ctx.clip()
        ctx.translate(0, y); ctx.rotate(r); ctx.scale(s, s)
        fruit(ctx, name, T, fc=rise > 0.3)
        ctx.restore()
    basket_front(ctx)

def tray(ctx):
    rrect(ctx, 195, 880, 720, 250, 60); fs(ctx, "#FFFFFF", "#C9B8A8", 6)
    rrect(ctx, 220, 905, 670, 200, 46); ctx.set_source_rgba(*hexc("#F7EFE4")); ctx.fill()

def empty_spot(ctx, x, y, k, T):
    if k <= 0: return
    ctx.save(); ctx.set_dash([18, 14])
    ctx.new_path(); ctx.arc(x, y, 72 + 3 * math.sin(T * 4), 0, 2 * pi)
    ctx.set_source_rgba(*hexc(YT, 0.8 * k)); ctx.set_line_width(7); ctx.stroke(); ctx.restore()

def card(ctx, x, y, name, label, col, k, T, lit=0.0, w=250, h=270):
    if k <= 0: return
    def d(c):
        if lit > 0:
            glow(c, 0, 0, 180, lit, T, "#FFF2B8")
        rrect(c, -w / 2, -h / 2, w, h, 30); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
        c.set_source_rgba(*hexc(col)); c.set_line_width(8 + 4 * lit); c.stroke()
        c.save(); c.translate(0, -h * 0.1); c.scale(0.58, 0.58); fruit(c, name, T); c.restore()
        fit_text(c, label, 0, h / 2 - 20, 44, w - 30, col)
    pop(ctx, x, y, k, 1.0 + 0.08 * lit, d)

# ---------------- orchard background ----------------
TREE_FRUIT = [(-150, -40), (-60, -120), (40, -60), (130, -10), (-100, 70), (10, 40), (110, 110), (-20, -170), (160, -110)]
GRASS_FL = [(int(x), int(y)) for x, y in zip(np.random.default_rng(42).uniform(30, 1050, 16), np.random.default_rng(43).uniform(1660, 1890, 16))]
def tree(ctx, x, y, r, T, col, seed):
    rrect(ctx, x - 34, y + r * 0.5, 68, 420, 26); fs(ctx, "#9A6A44")
    for dx, dy, rr in ((-0.45, 0.1, 0.62), (0.45, 0.12, 0.62), (0, -0.3, 0.72), (0, 0.25, 0.7)):
        ctx.new_path(); ctx.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#5DB35E")); ctx.fill()
    ctx.new_path(); ctx.arc(x - 0.2 * r, y - 0.25 * r, 0.42 * r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#79C774")); ctx.fill()
    for i, (fx, fy) in enumerate(TREE_FRUIT):
        sw = math.sin(T * 1.3 + i + seed) * 2
        ctx.new_path(); ctx.arc(x + fx * r / 230 + sw, y + fy * r / 230, 20, 0, 2 * pi); fs(ctx, col, lw=3)
        ctx.new_path(); ctx.arc(x + fx * r / 230 + sw - 6, y + fy * r / 230 - 6, 5, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

def orchard(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, 1300)
    g.add_color_stop_rgb(0, *hexc("#9ED6F7")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF6E0")[:3])
    ctx.set_source(g); ctx.paint()
    for r, a in ((170, 0.12), (125, 0.2)):
        ctx.new_path(); ctx.arc(930, 420, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(930, 420, 85, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    for x0, y, s, sp in ((120, 150, 0.8, 7), (620, 110, 0.7, 5), (380, 820, 0.6, 6)):
        x = (x0 + T * sp) % 1500 - 200
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1210); ctx.curve_to(300, 1130, 650, 1150, 1080, 1200)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#B4E0A6")); ctx.fill()
    tree(ctx, 40, 860, 230, T, "#E8504A", 0.0)
    tree(ctx, 1050, 830, 220, T, "#F2A33A", 2.0)
    ctx.new_path(); ctx.move_to(0, 1290); ctx.curve_to(350, 1255, 700, 1265, 1080, 1290)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#86CC7F")); ctx.fill()
    # checkered picnic blanket
    tl, tr, br, bl = (90, 1330), (990, 1330), (1075, 1640), (5, 1640)
    ctx.new_path(); ctx.move_to(*tl); ctx.line_to(*tr); ctx.line_to(*br); ctx.line_to(*bl); ctx.close_path()
    ctx.set_source_rgba(*hexc("#FFF8F0")); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.move_to(*tl); ctx.line_to(*tr); ctx.line_to(*br); ctx.line_to(*bl); ctx.close_path(); ctx.clip()
    n, m = 10, 4
    for i in range(n):
        for j in range(m):
            if (i + j) % 2: continue
            def P(u, v):
                x0 = tl[0] + (bl[0] - tl[0]) * v; x1 = tr[0] + (br[0] - tr[0]) * v
                return x0 + (x1 - x0) * u, tl[1] + (bl[1] - tl[1]) * v
            pts = [P(i / n, j / m), P((i + 1) / n, j / m), P((i + 1) / n, (j + 1) / m), P(i / n, (j + 1) / m)]
            ctx.new_path(); ctx.move_to(*pts[0])
            for p in pts[1:]: ctx.line_to(*p)
            ctx.close_path(); ctx.set_source_rgba(*hexc("#F07A7A", 0.85)); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.move_to(*tl); ctx.line_to(*tr); ctx.line_to(*br); ctx.line_to(*bl); ctx.close_path()
    ctx.set_source_rgba(*hexc("#C9574F", 0.6)); ctx.set_line_width(6); ctx.stroke()
    for i, (x, y) in enumerate(GRASS_FL):
        if 1330 < y < 1645 and 0 < x < 1080: continue
        c = ("#FFFFFF", "#FFD3E0", "#FFF3A0")[i % 3]
        sway = math.sin(T * 1.2 + i) * 2
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + sway + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.new_path(); ctx.arc(x + sway, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()

# ---------------- scenes ----------------
def basket_at(ctx, T, name=None, rise=0.0, wig=0.0, k=1.0, s=BK, x=CX, scale_up=0.1):
    draw_at(ctx, x, RIM, lambda c: basket_with(c, T, name, rise, wig, scale_up), s, k)

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    orchard(ctx, T)
    if s == 1:
        # hook: the picnic basket with pineapple leaves wiggling out, fruits floating around a "?"
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        glow(ctx, CX, 1050, 360, 0.8 * kfrom(t, 0.0, 0.4), T, "#FFF2B8")
        basket_at(ctx, T, "pineapple", 0.0, 1.0, kfrom(t, 0.0, 0.3))
        for j, nm in enumerate(["banana", "cherries", "pear"]):
            a = T * 0.6 + j * 2 * pi / 3
            x = CX + 290 * math.cos(a); y = 900 + 60 * math.sin(a)
            draw_at(ctx, x, y, lambda c, nm=nm: fruit(c, nm, T), 0.66 * kfrom(t, 0.1 + 0.15 * j, 0.4), 1.0)
        q_cue(ctx, CX, 900, kfrom(t, 0.1, 0.4), T, 0.95)
        if t > 0.4: sparkles(ctx, T, T0 + 0.4, CX, 1050, 280, n=8, life=1.8)
        if t > m1[1]: sparkles(ctx, T, T0 + m1[1], CX, 1050, 300, n=8, life=1.8)
        title(ctx, TXT["title"], 5.0 if t > 0.05 else 0.0, RED)
        pills(ctx, t, seq([(TXT["hook"], PINK, 0.1), (TXT["game"], GREEN, s1), (TXT["guess"], PURP, m1[1])], dur + 1))
        mattw(ctx, T, mo, wave_on=1.0 - ramp(t, s1 + 1.2, s1 + 1.7), hop=hop_at(t, m1[1], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, s2 + 0.3, 14, 1.2), wave=bwave(T) if t > s2 else None)
    elif s == 2:
        # picnic under the fruit trees; the basket wiggles: fruits are hiding
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; s3 = s2 + 1.2
        titles(ctx, t, [(TXT["picnic_t"], RED, 0.0)])
        pills(ctx, t, seq([(TXT["picnic"], RED, 0.3), (TXT["healthy"], ORNG, s1),
                           (TXT["strong"], TEAL, m1[1]), (TXT["hiding"], PURP, s2)], dur + 1))
        wig = beat(t, [s2 + 0.4, s2 + 1.2], 0.6)
        basket_at(ctx, T, None, 0.0, 0.0, 1.0)
        if wig > 0:
            draw_at(ctx, CX, RIM, lambda c: basket_with(c, T), BK, 1.0, rot=0.04 * math.sin(T * 14) * wig)
        # tree fruits glow when "fruit trees" is said
        glow(ctx, 60, 860, 230, 0.6 * beat(t, [1.0], 1.6), T, "#FFF2B8")
        glow(ctx, 1030, 830, 220, 0.6 * beat(t, [1.4], 1.6), T, "#FFF2B8")
        if t > m1[1]:
            floating_hearts(ctx, T, T0 + m1[1], CX, 1000, n=5, life=2.6)
        if t > s3:
            for j in range(3):
                bob = 10 * math.sin(T * 3 + j)
                q_cue(ctx, CX - 190 + j * 190, 900 + bob, kfrom(t, s3 + j * 0.25, 0.4), T, 0.55)
        mattw(ctx, T, mo, cheer=ramp(t, m1[1], m1[1] + 0.3) * (1 - ramp(t, s2 - 0.3, s2)), point=ramp(t, s2, s2 + 0.3) * (1 - ramp(t, s3 + 0.5, s3 + 0.8)),
              hop=hop_at(t, s1 + 0.2, 8, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, s3 + 0.3, 12, 1.2))
    elif s in (3, 5, 7, 9):
        # a round: a fruit peeks out of the basket, clues, your turn
        rnd = (s - 3) // 2
        R = TXT["rounds"][rnd]; name = R["name"]; col = FCOL[name]
        m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        titles(ctx, t, [(R["r"], col, 0.0), (TXT["yourturn"], YT, m2[1])])
        items = [(TXT["look"], PURP, 0.3)]
        for j, c0 in enumerate(R["c0"]):
            items.append((c0, col, m0[j + 1]))
        for j, c1 in enumerate(R["c1"]):
            items.append((c1, col, m1[j]))
        items += [(TXT["what"], PURP, s2), (TXT["yourturn"], YT, m2[1])]
        pills(ctx, t, seq(items, dur + 1))
        peek_in = ramp(t, 0.2, 0.9)
        wig = beat(t, m1, 0.6)
        draw_at(ctx, CX, RIM, lambda c: basket_with(c, T, name if peek_in > 0 else None, 0.0, wig), BK, 1.0)
        if peek_in < 1:   # the fruit slides up into its peek spot
            pass
        glow(ctx, CX, RIM - 70, 200, 0.5 * beat(t, [m0[1] + 0.2], 1.4), T, "#FFF2B8")
        q_cue(ctx, CX, 880, kfrom(t, m2[1] - 0.1, 0.5), T)
        mattw(ctx, T, mo, look=0.4, hop=hop_at(t, m2[1], 6, 0.8), point=ramp(t, m0[1], m0[1] + 0.3) * (1 - ramp(t, s2, s2 + 0.3)))
        bunny_t(ctx, T, hop=beat(t, m1, 0.5) * 10)
    elif s in (4, 6, 8, 10):
        # the answer: the fruit jumps out of the basket
        rnd = (s - 4) // 2
        name = FRUITS[rnd]; col = FCOL[name]
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        rv = m0[1] - 0.25
        rise = ramp(t, rv, rv + 0.8)
        lean = ramp(t, s1, s1 + 0.6) if name == "cherries" else 0.0
        def bw(c):
            basket_back(c)
            py, rot = PEEK[name]
            y = py + (-190 - py) * ease(rise) - (hop_at(t, s1 + 0.3, 16, 1.2) if rise >= 1 else 0)
            c.save()
            if rise < 1: c.rectangle(-400, -900, 800, 905); c.clip()
            c.translate(0, y); c.rotate(rot * (1 - ease(rise))); sc_ = 1.0 + 0.1 * ease(rise); c.scale(sc_, sc_)
            if name == "cherries": cherries(c, T, rise > 0.3, lean)
            else: fruit(c, name, T, fc=rise > 0.3)
            c.restore()
            basket_front(c)
        draw_at(ctx, CX, RIM, bw, BK)
        if t > rv + 0.4: sparkles(ctx, T, T0 + rv + 0.4, CX, RIM - 250, 280, n=8, life=2.0)
        if name == "cherries" and t > s1 + 0.4:
            floating_hearts(ctx, T, T0 + s1 + 0.4, CX, RIM - 380, n=4, life=2.4)
        A = TXT["ans"][name]; Af = TXT["after"][name]
        titles(ctx, t, [(TXT["letssee"], col, 0.0), (TXT["names"][name], col, m0[1])])
        items = [(TXT["letssee"], PURP, 0.2), (A[0], col, m0[1]), (A[1], GREEN, m0[2]), (Af[0], col, m1[0]), (Af[1], col, m1[1])]
        cheer = ramp(t, rv + 0.3, rv + 0.7) * (1 - ramp(t, s1 + 0.2, s1 + 0.6))
        bh = hop_at(t, rv + 0.3, 16, 1.4)
        if name == "pineapple":
            cheer = max(cheer, ramp(t, m1[1], m1[1] + 0.3))
            for j in range(3):
                bh += hop_at(t, m1[1] + 0.2 + j * 0.55, 34, 0.5)
            if t > m1[1]: sparkles(ctx, T, T0 + m1[1], 540, 1000, 330, n=10, life=2.2)
            if t > m1[1]: floating_hearts(ctx, T, T0 + m1[1] + 0.3, BX - 20, 1150, n=4, life=2.4)
        pills(ctx, t, seq(items, dur + 1))
        mattw(ctx, T, mo, cheer=cheer, hop=hop_at(t, rv + 0.3, 12, 1.2))
        bunny_t(ctx, T, hop=bh)
    elif s == 11:
        # what's missing? four fruits on a tray; close your eyes; the pear is gone
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        s3 = L[3]["start"]; m3 = marks(sc, 3)
        openm = m2[4]
        titles(ctx, t, [(TXT["miss_t"], PURP, 0.0), (TXT["yourturn"], YT, m3[1])])
        items = [(TXT["newgame"], PURP, 0.3)]
        for j, nm in enumerate(FRUITS):
            items.append((TXT["names"][nm], FCOL[nm], m1[j]))
        items += [(TXT["close"], PURP, s2)] + [(TXT["nums"][j], PURP, m2[j + 1]) for j in range(3)]
        items += [(TXT["open"], GREEN, openm), (TXT["gone"], PURP, s3), (TXT["yourturn"], YT, m3[1])]
        tray(ctx)
        for j, nm in enumerate(FRUITS):
            x, y = TRAY[j]
            k = kfrom(t, 0.4 + 0.2 * j, 0.5)
            if nm == "pear" and t > openm - 0.6:
                continue
            draw_at(ctx, x, y - 8 * beat(t, [m1[j]], 0.6), lambda c, nm=nm: fruit(c, nm, T), 0.58 * (0.7 + 0.3 * k) * (1 + 0.1 * beat(t, [m1[j]], 0.6)), k)
        empty_spot(ctx, TRAY[1][0], TRAY[1][1], kfrom(t, m3[1] - 0.2, 0.5), T)
        q_cue(ctx, 640, 1240, kfrom(t, m3[1] - 0.1, 0.5), T, 0.8)
        mattw(ctx, T, mo, x=140, s=0.56, look=0.3, hop=hop_at(t, openm, 8, 0.8))
        bunny_t(ctx, T, x=930, s=0.44, hop=hop_at(t, openm, 12, 0.9))
        # eyes closed: a soft lavender veil with sleepy eyes and the counting
        veil = ramp(t, m2[0] + 0.3, m2[0] + 0.8) * (1 - ramp(t, openm - 0.15, openm + 0.25))
        if veil > 0:
            ctx.set_source_rgba(*hexc("#B8A6E0", 0.9 * veil)); ctx.paint()
            ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for ex in (420, 660):
                ctx.new_path(); ctx.arc(ex, 1000, 70, pi * 0.15, pi * 0.85)
                ctx.set_source_rgba(*hexc("#5B4A8A", veil)); ctx.set_line_width(16); ctx.stroke()
                for kk in range(3):
                    a = pi * (0.3 + 0.2 * kk)
                    ctx.new_path(); ctx.move_to(ex + 70 * math.cos(a), 1000 + 70 * math.sin(a))
                    ctx.line_to(ex + 96 * math.cos(a), 1000 + 96 * math.sin(a)); ctx.set_line_width(9); ctx.stroke()
            ctx.restore()
            for j in range(3):
                kn = kfrom(t, m2[j + 1] - 0.1, 0.35)
                if kn > 0:
                    ctx.push_group(); text(ctx, TXT["nums"][j], 360 + j * 180, 1290, 130, "#FFFFFF"); ctx.pop_group_to_source()
                    ctx.paint_with_alpha(kn * veil)
        pills(ctx, t, seq(items, dur + 1))
        if t > openm: sparkles(ctx, T, T0 + openm, 540, 1000, 300, n=8, life=1.6)
    elif s == 12:
        # the pear was with Bunny! It goes back to the tray
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = m1[1] + 1.0
        titles(ctx, t, [(TXT["letssee"], PURP, 0.0), (TXT["names"]["pear"], GREEN, m0[1]), (TXT["great_look"], GREEN, s2)])
        pills(ctx, t, seq([(TXT["letssee"], PURP, 0.2), (TXT["pear_found"], GREEN, m0[1]), (TXT["hiding_b"], PINK, m0[2]),
                           (TXT["silly"], ORNG, s1), (TXT["back"], TEAL, m1[1]), (TXT["great_look"], GREEN, s2)], dur + 1))
        tray(ctx)
        for j, nm in enumerate(FRUITS):
            if nm == "pear": continue
            x, y = TRAY[j]
            draw_at(ctx, x, y, lambda c, nm=nm: fruit(c, nm, T), 0.58)
        back = ramp(t, m1[1] + 0.2, m1[1] + 1.2)
        empty_spot(ctx, TRAY[1][0], TRAY[1][1], 1 - ramp(t, m1[1] + 0.9, m1[1] + 1.2), T)
        bunny_t(ctx, T, x=930, s=0.44, hop=hop_at(t, m0[2], 16, 1.4) + hop_at(t, s2, 12, 1.0))
        pk = kfrom(t, m0[1] - 0.2, 0.5)
        if pk > 0:
            sx, sy = 845, 1215
            tx, ty = TRAY[1]
            e = ease(back)
            x = sx + (tx - sx) * e; y = sy + (ty - sy) * e - math.sin(e * pi) * 160
            draw_at(ctx, x, y, lambda c: pear(c, T), 0.5 + 0.08 * e, pk)
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], sx, sy, 150, n=6, life=1.6)
            if t > m1[1] + 1.2: sparkles(ctx, T, T0 + m1[1] + 1.2, tx, ty, 160, n=8, life=1.8)
        mattw(ctx, T, mo, x=140, s=0.56, cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s1, 10, 1.0))
    elif s == 13:
        # recap: four fruit cards one by one
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        titles(ctx, t, [(TXT["rem_t"], GREEN, 0.0)])
        items = [(TXT["rem_t"], GREEN, 0.3)]
        items += [(TXT["names"][nm], FCOL[nm], m1[j]) for j, nm in enumerate(FRUITS)]
        items += [(TXT["best"], PINK, s2)]
        pills(ctx, t, seq(items, dur + 1))
        pos = [(405, 900), (685, 900), (405, 1180), (685, 1180)]
        for j, nm in enumerate(FRUITS):
            x, y = pos[j]
            card(ctx, x, y, nm, TXT["names"][nm], FCOL[nm], kfrom(t, m1[j] - 0.1, 0.5), T,
                 lit=beat(t, [m1[j] + 0.1], 1.0) + 0.4 * ramp(t, s2, s2 + 0.4))
        if t > s2: sparkles(ctx, T, T0 + s2, 545, 1040, 320, n=10, life=2.0)
        mattw(ctx, T, mo, x=150, s=0.56, cheer=ramp(t, s2, s2 + 0.3) * (1 - ramp(t, s2 + 1.6, s2 + 2.0)), hop=hop_at(t, s2, 10, 1.2))
        bunny_t(ctx, T, x=930, s=0.44, hop=beat(t, m1, 0.5) * 10)
    else:
        # goodbye: the four fruits bounce and say bye too
        m0 = marks(sc, 0); s1 = L[1]["start"]
        titles(ctx, t, [(TXT["bye_t"], RED, 0.0)])
        pills(ctx, t, seq([(TXT["wash"], TEAL, 0.3), (TXT["snack"], ORNG, m0[1]), (TXT["kind"], PINK, s1)], dur + 1))
        basket_at(ctx, T, None, 0.0, 0.0, 1.0)
        for j, nm in enumerate(FRUITS):
            x = 355 + j * 140
            y = RIM - 95 - abs(math.sin(T * 2.4 + j * 0.8)) * 26
            draw_at(ctx, x, y, lambda c, nm=nm: fruit(c, nm, T), 0.56, kfrom(t, 0.3 + 0.2 * j, 0.5))
        floating_hearts(ctx, T, T0 + 0.5, CX, 950, n=6, life=3.2)
        if t > s1: floating_hearts(ctx, T, T0 + s1 + 1.5, CX, 950, n=6, life=3.2)
        mattw(ctx, T, mo, wave_on=1.0, hop=hop_at(t, 0.3, 10, 1.0))
        bunny_t(ctx, T, wave=bwave(T), hop=hop_at(t, s1 + 2.5, 12, 1.2))
