"""Episode 21: Up and Down, In and Out — a tiny garden-picnic story.
Bunny's red balloon floats UP into the apple tree; Matt pulls the string and it
comes DOWN. Then they pack the picnic basket (IN), take Bunny's carrot OUT,
and meet a little turtle whose head goes in and out (an in-or-out guess)."""
from lib import *

TITLE = "Up and Down, In and Out with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn|up and down,|in and out!"),
    (1, N, "And here comes Bunny,|with a big red balloon!"),
    (2, N, "Matt and Bunny are having a picnic|in the garden."),
    (2, N, "Whoosh!|The balloon floats up,|up,|up!"),
    (2, N, "Oh!|It's stuck in the tree."),
    (2, M, "Don't worry, Bunny.|We can fix it!"),
    (3, N, "Look!|The balloon is up.|Up means high!"),
    (3, N, "The sun is up,|and the bird is up, too!"),
    (3, N, "Your turn!|Point up,|way up high!"),
    (4, N, "Up high!|Great job!"),
    (4, M, "Now, how can we bring the balloon down?"),
    (4, N, "The string hangs low.|Matt gently pulls."),
    (5, N, "Down,|down,|down!|The balloon comes down!"),
    (5, N, "Down means low,|near the ground."),
    (5, M, "Here you go, Bunny!"),
    (5, N, "Your turn!|Touch the ground!"),
    (6, N, "Wonderful!|Bunny hops up and down!"),
    (6, N, "Up,|down,|up,|down!|Hop, hop!"),
    (7, M, "Now, let's pack the picnic!"),
    (7, N, "In means inside.|The apple goes in!"),
    (7, N, "The sandwich,|the cup.|In,|in,|in!"),
    (8, N, "Oh!|Where is Bunny's carrot?"),
    (8, M, "It's in the basket!|Let's take it out."),
    (8, N, "Out means outside.|The carrot comes out!"),
    (9, N, "A little turtle says hello!"),
    (9, N, "Its head goes in.|Peekaboo!|And out again!"),
    (9, N, "Your turn!|Is the turtle's head in,|or out?"),
    (10, N, "Let's see.|In!|Great job!"),
    (10, N, "They fixed it together.|Picnic time!"),
    (10, M, "Up,|down,|in,|out.|What a fun day!"),
    (11, N, "Let's remember!"),
    (11, N, "Up is high.|Down is low.|In is inside.|Out is outside!"),
    (11, M, "You did great today!"),
    (12, N, "Bye-bye, turtle!|Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Up, Down, In, Out!", hook="Where will it go?", updown="Up and down", inout="In and out",
    picnic_t="Picnic Day!", up3="Up, up, up!", whoosh="Whoosh!", stuck="Stuck!", fix="We can fix it!",
    up_t="Up", high="Up means high!", sun="The sun is up!", bird="The bird is up!", yourturn="Your Turn!",
    pointup="Point up high!", great="Great job!", how="Bring it down?", low="The string hangs low",
    pull="Gently pull!", down_t="Down", down3="Down, down, down!", lowg="Down means low!", here="Here you go!",
    touch="Touch the ground!", wonderful="Wonderful!", hop_t="Hop, Hop!",
    words=["Up", "Down", "In", "Out"], defs=["high", "low", "inside", "outside"],
    in_t="In", pack="Let's pack!", inside="In means inside!", apple="Apple", sandwich="Sandwich", cup="Cup",
    out_t="Out", carrot="Where's the carrot?", takeout="Let's take it out!", outside="Out means outside!",
    turtle_t="Hello, Turtle!", peek="Peekaboo!", again="Out again!", inq="In or out?",
    yes_in="In!", together="Together!", fun="What a fun day!", rem_t="Let's Remember!", did="You did great!",
    bye_t="Bye-Bye, Friends!",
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

def title2(ctx, t, a_label, a_col, b_label, b_col, t_switch):
    if t < t_switch:
        ctx.push_group(); title(ctx, a_label, t, a_col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, t_switch - 0.4, t_switch))
    else:
        title(ctx, b_label, t - t_switch + 0.1, b_col)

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
    tw = min(ctx.text_extents(w).x_advance, 520)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 520, col)

PILL_X, PILL_Y = 560, 1172

def pill(ctx, x, y, w, col, k, size=58):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def pills(ctx, t, items, y=None, size=58, x=None):
    """items: (label, color, t_in, t_out) shown one after another in the same spot."""
    y = PILL_Y if y is None else y; x = PILL_X if x is None else x
    for lab, col, a, b in items:
        pill(ctx, x, y, lab, col, kfrom(t, a, 0.4) * (1 - ramp(t, b - 0.25, b)), size)

def ear_cue(ctx, x, y, k, T):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 66, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(8); c.stroke()
        text(c, "?", 0, 32, 96, YT)
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

def glow(ctx, x, y, r, k, T, col="#FFE066"):
    if k <= 0: return
    for rr, al in ((1.0, 0.22), (0.72, 0.32)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(T * 5)), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col, al * k)); ctx.fill()

def burst(ctx, x, y, k, col="#FFD45A", r=60):
    if k <= 0 or k >= 1: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(8):
        a = i * pi / 4 + 0.2
        r0 = r * (0.4 + 0.6 * k); r1 = r0 + r * 0.45
        ctx.new_path(); ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a))
        ctx.set_source_rgba(*hexc(col, 1 - k)); ctx.set_line_width(9); ctx.stroke()

def bk(t, m, d=0.6):
    return (t - m) / d if m <= t <= m + d else 0.0

def say(ctx, x, y, label, t, a, b, tail=-1, col="#FFFFFF", tcol="#3A3348"):
    """Speech bubble shown from a to b."""
    k = kfrom(t, a, 0.4) * (1 - ramp(t, b - 0.25, b))
    bubble(ctx, x, y, label, k, tail, col, tcol)


# ---------------- colors and on-screen words ----------------
GREEN, ORNG, BLUE, PINK, YT, PURP, RED = "#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C", "#8E6BD1", "#E8504A"
WCOL = [GREEN, ORNG, BLUE, PINK]          # up, down, in, out

# ---------------- layout ----------------
MX, MS = 180, 0.7
BX, BS = 425, 0.5
BX2 = 880                                 # Bunny's spot when the basket is center stage
CX = 540
STUCK = (705, 780)                        # balloon caught in the apple tree
SNAG = (655, 968)                         # where the string loops over the low branch
HANG = (682, 1200)                        # the low end of the string Matt can reach
BASK_X, BASK_Y = 590, 1482                # small basket on the blanket

def mattw(ctx, T, t, mo, x=None, s=None, ground=GROUND, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, ground, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def matt_hand(T, x, s, a, hop=0.0):
    bob = math.sin(T * 2.2) * 4
    return (x + s * (78 + math.sin(a) * 150), GROUND - hop + s * (-310 + bob + math.cos(a) * 150))

def bunny_paw(T, x, s, w, hop=0.0):
    bob = math.sin(T * 2.2 + 1.3) * 4
    return (x + s * (78 + 78 * math.sin(w)), GROUND - hop + s * (-185 + bob + 78 * math.cos(w)))

# ---------------- props ----------------
def balloon(ctx, x, y, r, T, col=RED, sway=True):
    """Big shiny balloon centered at x, y; returns the knot point."""
    rot = 0.06 * math.sin(T * 1.3) if sway else 0.0
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path(); ctx.move_to(0, r * 1.12); ctx.curve_to(r * 0.9, r * 1.0, r * 1.05, -r * 0.4, r * 0.75, -r * 0.85)
    ctx.curve_to(r * 0.4, -r * 1.25, -r * 0.4, -r * 1.25, -r * 0.75, -r * 0.85)
    ctx.curve_to(-r * 1.05, -r * 0.4, -r * 0.9, r * 1.0, 0, r * 1.12); ctx.close_path()
    fs(ctx, col, "#8E2B26", 5)
    ellipse(ctx, -r * 0.38, -r * 0.5, r * 0.16, r * 0.3, 0.5); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    ctx.new_path(); ctx.move_to(-r * 0.12, r * 1.26); ctx.line_to(r * 0.12, r * 1.26); ctx.line_to(0, r * 1.1); ctx.close_path()
    fs(ctx, col, "#8E2B26", 3)
    ctx.restore()
    return (x - math.sin(rot) * r * 1.26, y + math.cos(rot) * r * 1.26)

def string(ctx, pts, a=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.move_to(*pts[0])
    for i in range(1, len(pts)):
        x0, y0 = pts[i - 1]; x1, y1 = pts[i]
        ctx.curve_to(x0 + (x1 - x0) * 0.3 + 10, y0 + (y1 - y0) * 0.3, x0 + (x1 - x0) * 0.7 - 10, y0 + (y1 - y0) * 0.7, x1, y1)
    ctx.set_source_rgba(*hexc("#6B5A55", 0.9 * a)); ctx.set_line_width(4); ctx.stroke()

def arrow(c, col, length=220, w=70, down=False):
    """Thick friendly arrow centered at 0,0 pointing up (or down)."""
    c.save()
    if down: c.rotate(pi)
    h = length / 2
    c.new_path(); c.move_to(0, -h); c.line_to(w * 1.05, -h + w * 1.15); c.line_to(w * 0.42, -h + w * 1.15)
    c.line_to(w * 0.42, h); c.line_to(-w * 0.42, h); c.line_to(-w * 0.42, -h + w * 1.15); c.line_to(-w * 1.05, -h + w * 1.15); c.close_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND); fs(c, col, "#3A3348", 6)
    c.restore()

def small_box(c, col="#C98A4B"):
    rrect(c, -80, -40, 160, 110, 14); fs(c, col, "#7A5230", 5)
    c.new_path(); c.rectangle(-80, -40, 160, 22); c.set_source_rgba(*hexc("#7A5230", 0.35)); c.fill()

def icon(c, i, T=0.0):
    """Icons for the four words: up arrow, down arrow, arrow into a box, arrow out of a box."""
    if i == 0:
        arrow(c, WCOL[0], 200, 66)
    elif i == 1:
        arrow(c, WCOL[1], 200, 66, down=True)
    elif i == 2:
        small_box(c); c.save(); c.translate(0, -40 + 18 * math.sin(T * 3)); c.scale(0.55, 0.55); arrow(c, WCOL[2], 200, 60, down=True); c.restore()
    else:
        small_box(c); c.save(); c.translate(0, -90 - 18 * math.sin(T * 3)); c.scale(0.55, 0.55); arrow(c, WCOL[3], 200, 60); c.restore()

def word_card(c, i, T, w=300, h=270):
    rrect(c, -w / 2 + 6, -h / 2 + 9, w, h, 36); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 36); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(WCOL[i])); c.set_line_width(9); c.stroke()
    c.save(); rrect(c, -w / 2, -h / 2, w, h, 36); c.clip()
    c.new_path(); c.rectangle(-w / 2, h / 2 - h * 0.27, w, h * 0.27); c.set_source_rgba(*hexc(WCOL[i])); c.fill(); c.restore()
    fit_text(c, TXT["words"][i], 0, h / 2 - h * 0.075, 56 * h / 270, w - 30, "#FFFFFF")
    draw_at(c, 0, -h * 0.12, lambda cc: icon(cc, i, T), 0.62 * h / 270)

def apple(c, T=0.0, r=60):
    c.new_path(); c.move_to(0, -r * 0.7)
    c.curve_to(r * 0.9, -r * 1.2, r * 1.3, r * 0.1, r * 0.55, r * 0.9); c.curve_to(r * 0.25, r * 1.05, -r * 0.25, r * 1.05, -r * 0.55, r * 0.9)
    c.curve_to(-r * 1.3, r * 0.1, -r * 0.9, -r * 1.2, 0, -r * 0.7); c.close_path(); fs(c, "#E8504A", "#8E2B26", 4)
    rrect(c, -4, -r * 1.1, 8, r * 0.45, 4); c.set_source_rgba(*hexc("#7A5230")); c.fill()
    ellipse(c, r * 0.32, -r * 0.92, r * 0.3, r * 0.14, -0.4); fs(c, "#5CBF5C", "#2E7A2E", 3)
    ellipse(c, -r * 0.35, -r * 0.2, r * 0.12, r * 0.24, 0.4); c.set_source_rgba(1, 1, 1, 0.45); c.fill()

def sandwich(c, T=0.0):
    for dy, col in ((22, "#F2C27A"), (6, "#7CC35A"), (-6, "#F7D9A8")):
        c.new_path(); c.move_to(-80, dy + 18); c.line_to(80, dy + 18); c.line_to(0, dy - 62); c.close_path()
        c.set_line_join(cairo.LINE_JOIN_ROUND); fs(c, col, "#A87E3A", 4)
    c.new_path(); c.move_to(-70, 2); c.curve_to(-40, 12, -20, -6, 0, 4); c.curve_to(20, 14, 40, -4, 70, 4)
    c.set_source_rgba(*hexc("#5CB85C")); c.set_line_width(8); c.stroke()

def cup(c, T=0.0):
    c.new_path(); c.move_to(-50, -60); c.line_to(50, -60); c.line_to(38, 60); c.line_to(-38, 60); c.close_path(); fs(c, "#5BB0F0", "#2F78C4", 5)
    c.new_path(); c.arc(56, 0, 24, -pi / 2, pi / 2); c.set_source_rgba(*hexc("#2F78C4")); c.set_line_width(9); c.stroke()
    for j in range(3):
        c.new_path(); c.arc(-24 + j * 24, -18, 8, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.75); c.fill()

def carrot(c, T=0.0):
    c.new_path(); c.move_to(-32, -50); c.curve_to(-30, 0, -10, 60, 0, 80); c.curve_to(10, 60, 30, 0, 32, -50); c.close_path()
    fs(c, "#F2994A", "#B8661E", 4)
    for y in (-20, 10, 40):
        c.new_path(); c.move_to(-18 + abs(y) * 0.1, y); c.line_to(-4, y + 4); c.set_source_rgba(*hexc("#B8661E", 0.7)); c.set_line_width(3); c.stroke()
    for a in (-0.5, 0.0, 0.5):
        ellipse(c, math.sin(a) * 30, -78, 11, 30, a); fs(c, "#5CBF5C", "#2E7A2E", 3)

FOOD = [apple, sandwich, cup]

def basket(ctx, x, y, s, T, part="all", lid=0.0):
    """Woven picnic basket; draw 'back' then contents then 'front'."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if part in ("back", "all"):
        ctx.new_path(); ctx.arc(0, -120, 92, pi, 2 * pi); ctx.set_source_rgba(*hexc("#8A5A2B")); ctx.set_line_width(18); ctx.stroke()
        ctx.new_path(); ctx.arc(0, -120, 92, pi, 2 * pi); ctx.set_source_rgba(*hexc("#C98A4B")); ctx.set_line_width(11); ctx.stroke()
        ellipse(ctx, 0, -120, 112, 22); ctx.set_source_rgba(*hexc("#6B4320")); ctx.fill()
    if part in ("front", "all"):
        ctx.new_path(); ctx.move_to(-112, -120); ctx.line_to(112, -120); ctx.line_to(92, 0); ctx.line_to(-92, 0); ctx.close_path()
        fs(ctx, "#D9A05B", "#7A5230", 5)
        ctx.save(); ctx.new_path(); ctx.move_to(-112, -120); ctx.line_to(112, -120); ctx.line_to(92, 0); ctx.line_to(-92, 0); ctx.close_path(); ctx.clip()
        for j in range(5):
            ctx.new_path(); ctx.rectangle(-120, -112 + j * 24, 240, 10); ctx.set_source_rgba(*hexc("#B97E3E", 0.75)); ctx.fill()
        ctx.restore()
        rrect(ctx, -120, -132, 240, 22, 11); fs(ctx, "#C98A4B", "#7A5230", 4)
        # little red-and-white cloth peeking out
        ctx.new_path(); ctx.move_to(-70, -130); ctx.curve_to(-50, -150, -20, -150, 0, -132); ctx.close_path(); fs(ctx, "#FF8A8A", "#C04848", 3)
    ctx.restore()

def basket_top(x, y, s):
    return (x, y - 125 * s)

def bird(ctx, x, y, s, T, flap=0.0, look=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * look, s)
    for fx in (-10, 10):
        ctx.new_path(); ctx.move_to(fx, 40); ctx.line_to(fx, 58); ctx.set_source_rgba(*hexc("#E0742A")); ctx.set_line_width(5); ctx.stroke()
    ellipse(ctx, 0, 0, 52, 44); fs(ctx, "#6EB6F0", "#2F78C4", 4)
    ellipse(ctx, 8, 14, 30, 22); ctx.set_source_rgba(*hexc("#DDF0FF")); ctx.fill()
    ctx.new_path(); ctx.move_to(-46, -6); ctx.line_to(-76, -22); ctx.line_to(-70, 6); ctx.close_path(); fs(ctx, "#4E9FE0", "#2F78C4", 3)
    ctx.save(); ctx.translate(-6, -2); ctx.rotate(-0.2 - 0.9 * flap); ellipse(ctx, -14, 0, 30, 18); fs(ctx, "#4E9FE0", "#2F78C4", 3); ctx.restore()
    ctx.new_path(); ctx.arc(20, -18, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()
    ctx.new_path(); ctx.arc(18, -20, 2.5, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.new_path(); ctx.move_to(44, -12); ctx.line_to(64, -4); ctx.line_to(44, 2); ctx.close_path(); fs(ctx, "#FFB347", "#C97A1E", 3)
    ctx.new_path(); ctx.arc(30, -2, 8, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F28C9B", 0.5)); ctx.fill()
    ctx.restore()

def turtle(ctx, x, ground, s, T, head=1.0, walk=0.0, happy=0.0):
    """Little green turtle facing left; head 0 = tucked in, 1 = out."""
    ctx.save(); ctx.translate(x, ground); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 120, 14); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    for j, fx in enumerate((-70, -25, 30, 75)):
        lift = max(0, math.sin(walk * 8 + j * pi / 2)) * 10 * min(1, walk)
        ellipse(ctx, fx, -16 - lift, 20, 18); fs(ctx, "#8CCB6A", "#4E8A35", 4)
    # head and neck (behind shell rim)
    hx = -105 - 55 * head
    if head > 0.05:
        rrect(ctx, hx + 20, -62, 90 * head + 30, 36, 18); fs(ctx, "#8CCB6A", "#4E8A35", 4)
        ctx.new_path(); ctx.arc(hx, -62, 38, 0, 2 * pi); fs(ctx, "#8CCB6A", "#4E8A35", 4)
        b = blink(T, 0.7)
        if happy > 0.5:
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(hx - 10, -66, 8, pi * 1.1, pi * 1.9)
            ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.set_line_width(5); ctx.stroke()
        else:
            ellipse(ctx, hx - 10, -68, 7, 9 * b); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()
            if b > 0.5:
                ctx.new_path(); ctx.arc(hx - 12, -71, 2.6, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        ctx.new_path(); ctx.arc(hx - 4, -50, 14, pi * 0.2, pi * 0.8); ctx.set_source_rgba(*hexc("#3D6B28")); ctx.set_line_width(4); ctx.stroke()
        ctx.new_path(); ctx.arc(hx + 14, -52, 8, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F28C9B", 0.55)); ctx.fill()
    # shell
    ctx.new_path(); ctx.move_to(-118, -22); ctx.curve_to(-110, -150, 110, -150, 118, -22); ctx.close_path(); fs(ctx, "#5AAE5A", "#2E7A2E", 5)
    ctx.save(); ctx.new_path(); ctx.move_to(-118, -22); ctx.curve_to(-110, -150, 110, -150, 118, -22); ctx.close_path(); ctx.clip()
    for cx_, cy_ in ((-55, -70), (0, -95), (55, -70), (-28, -40), (28, -40)):
        ctx.new_path()
        for k in range(6):
            a = k * pi / 3; ctx.line_to(cx_ + 26 * math.cos(a), cy_ + 22 * math.sin(a))
        ctx.close_path(); ctx.set_source_rgba(*hexc("#8CCB6A", 0.75)); ctx.fill()
    ctx.restore()
    rrect(ctx, -124, -30, 248, 18, 9); fs(ctx, "#E6C36A", "#A88A35", 4)
    ctx.restore()

def hand_touch(c, T=0.0):
    """A small hand patting the grass."""
    p = abs(math.sin(T * 4))
    c.save(); c.translate(0, -16 * p)
    for j, (fx, fl) in enumerate(((-24, 44), (-8, 52), (8, 50), (24, 42))):
        rrect(c, fx - 8, 0, 16, fl + 10, 8); fs(c, "#F2C29A", "#B07A55", 3)
    ellipse(c, 0, 0, 34, 30); fs(c, "#F2C29A", "#B07A55", 3)
    c.restore()
    for j in range(5):
        c.new_path(); c.move_to(-50 + j * 25, 70); c.line_to(-44 + j * 25, 45); c.line_to(-38 + j * 25, 70)
        c.set_source_rgba(*hexc("#3E9A43")); c.fill()

def hand_up(c, T=0.0):
    """A hand pointing up."""
    c.save(); c.translate(0, -10 * abs(math.sin(T * 3)))
    rrect(c, -9, -96, 18, 70, 9); fs(c, "#F2C29A", "#B07A55", 3)
    ellipse(c, 0, 0, 36, 32); fs(c, "#F2C29A", "#B07A55", 3)
    for fx in (-14, 4, 20):
        ellipse(c, fx, -24, 10, 12); fs(c, "#F2C29A", "#B07A55", 3)
    c.restore()

# ---------------- the garden ----------------
CLOUDS3 = [(110, 690, 0.65, 6), (600, 640, 0.55, 4)]
FLWR3 = [(int(x), int(y)) for x, y in zip(np.random.default_rng(31).uniform(30, 1050, 24), np.random.default_rng(32).uniform(1590, 1890, 24))]
APPLES = [(760, 700), (930, 760), (980, 880), (820, 900), (700, 880), (900, 660)]

def sun(ctx, T, glow_k=0.0):
    x, y = 150, 705
    if glow_k > 0: glow(ctx, x, y, 150, glow_k, T)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(10):
        a = i * pi / 5 + T * 0.15
        ctx.new_path(); ctx.move_to(x + 78 * math.cos(a), y + 78 * math.sin(a)); ctx.line_to(x + 100 * math.cos(a), y + 100 * math.sin(a))
        ctx.set_source_rgba(*hexc("#FFD95A")); ctx.set_line_width(9); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, 64, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()

def tree(ctx, T):
    trunk = "#9A6A44"
    ctx.new_path(); ctx.move_to(840, 1440); ctx.curve_to(850, 1250, 835, 1100, 845, 950); ctx.line_to(905, 950)
    ctx.curve_to(905, 1100, 890, 1250, 910, 1440); ctx.close_path(); fs(ctx, trunk, "#5E3E26", 5)
    # the low branch where the balloon string catches
    ctx.new_path(); ctx.move_to(850, 1060); ctx.curve_to(780, 1010, 720, 985, 640, 962)
    ctx.curve_to(720, 975, 790, 990, 852, 1030); ctx.close_path(); fs(ctx, trunk, "#5E3E26", 4)
    ellipse(ctx, 640, 958, 26, 14, -0.2); fs(ctx, "#7CC35A", "#3E8A35", 3)
    sw = math.sin(T * 0.9) * 4
    for cx_, cy_, r in ((700, 820, 120), (840, 720, 150), (960, 820, 130), (860, 880, 140), (760, 700, 105)):
        ctx.new_path(); ctx.arc(cx_ + sw, cy_, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#5DB35A")); ctx.fill()
    for cx_, cy_, r in ((730, 790, 80), (860, 690, 95), (930, 820, 85), (800, 860, 70)):
        ctx.new_path(); ctx.arc(cx_ + sw - 15, cy_ - 15, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#79C774")); ctx.fill()
    for ax, ay in APPLES:
        ctx.new_path(); ctx.arc(ax + sw, ay, 17, 0, 2 * pi); fs(ctx, "#E8504A", "#8E2B26", 3)

def blanket(ctx):
    ctx.new_path(); ctx.move_to(300, 1440); ctx.line_to(820, 1440); ctx.line_to(880, 1560); ctx.line_to(240, 1560); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.save(); ctx.clip()
    for j in range(12):
        ctx.new_path(); ctx.rectangle(230 + j * 56, 1430, 28, 140); ctx.set_source_rgba(*hexc("#F07A7A", 0.75)); ctx.fill()
    for j in range(4):
        ctx.new_path(); ctx.rectangle(220, 1440 + j * 32, 680, 14); ctx.set_source_rgba(*hexc("#F07A7A", 0.55)); ctx.fill()
    ctx.restore()

def garden(ctx, T, sun_k=0.0, picnic=True, tree_on=True):
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc("#9FD6F7")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF6E0")[:3])
    ctx.set_source(g); ctx.paint()
    sun(ctx, T, sun_k)
    for x0, y, s, sp in CLOUDS3:
        x = (x0 + T * sp) % 1300 - 150
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s + 200, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1310); ctx.curve_to(260, 1230, 480, 1260, 640, 1320); ctx.curve_to(800, 1270, 960, 1240, 1080, 1290)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#B5E0A4")); ctx.fill()
    # hedge with little pink flowers
    for i in range(12):
        ctx.new_path(); ctx.arc(-20 + i * 100, 1380, 70, pi, 2 * pi); ctx.set_source_rgba(*hexc("#6CBF66")); ctx.fill()
    for i in range(12):
        ctx.new_path(); ctx.arc(20 + i * 100, 1352, 8, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD3E0")); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1380, W, H - 1380); ctx.set_source_rgba(*hexc("#86CC79")); ctx.fill()
    if tree_on: tree(ctx, T)
    for i, (x, y) in enumerate(FLWR3):
        c = ("#FFFFFF", "#FFF3A0", "#C9B8FF")[i % 3]
        sway = math.sin(T * 1.2 + i) * 2
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + sway + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.new_path(); ctx.arc(x + sway, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
    if picnic: blanket(ctx)

def swirl(ctx, x, y, k, T):
    """Soft wind swirl lines drifting right."""
    if k <= 0 or k >= 1: return
    a = math.sin(k * pi)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(3):
        xx = x + k * 300 + j * 30; yy = y + j * 60
        ctx.new_path(); ctx.move_to(xx - 120, yy); ctx.curve_to(xx - 60, yy - 30, xx, yy + 20, xx + 40, yy - 10)
        ctx.arc(xx + 40, yy - 30, 20, pi / 2, 2.2 * pi)
        ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.set_line_width(9); ctx.stroke()

def bunny_balloon(ctx, T, x, hop=0.0, w=2.6, flip=False, bal=True):
    bunny(ctx, x, GROUND, BS, T, wave=w, hop=hop)
    if bal:
        px, py = bunny_paw(T, x, BS, w, hop)
        bx, by = px + 50, py - 330
        kx, ky = balloon(ctx, bx, by, 82, T)
        string(ctx, [(kx, ky), (px, py)])

def tied_balloon(ctx, T, x, y, s):
    tx, ty = basket_top(x, y, s)
    hx, hy = tx + 60 * s, ty - 80 * s
    bx, by = hx + 70, hy - 330 + 8 * math.sin(T * 1.5)
    kx, ky = balloon(ctx, bx, by, 70, T)
    string(ctx, [(kx, ky), (hx, hy)])

def food_in_basket(ctx, x, y, s, T, show):
    tx, ty = basket_top(x, y, s)
    if show[0] > 0: draw_at(ctx, tx - 50 * s, ty - 15 * s, apple, 0.55 * s * 1.6)
    if show[1] > 0: draw_at(ctx, tx + 10 * s, ty - 20 * s, sandwich, 0.5 * s * 1.6)
    if show[2] > 0: draw_at(ctx, tx + 60 * s, ty - 25 * s, cup, 0.45 * s * 1.6)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    if s == 1:
        # hook: a big shiny red balloon floats up with a green UP arrow; Matt waves right away
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        garden(ctx, T)
        basket(ctx, BASK_X, BASK_Y, 0.8, T)
        title(ctx, TXT["title"], t, PINK)
        mv = ease(seq(t, m2[1], 1.2))
        bk_ = L[2]["start"]
        bxx = lerp(1250, BX, ease_out((t - bk_) / 1.0)) if t > bk_ else 1300
        hopb = hop_at(t, bk_, 22, 1.4)
        px, py = bunny_paw(T, bxx, BS, 2.6, hopb)
        k = kfrom(t, 0.0, 0.5)
        bx = lerp(CX, px + 50, mv); by = lerp(900 - 40 * ease_out(seq(t, 0.0, 1.6)), py - 330, mv); br = lerp(150, 82, mv)
        glow(ctx, bx, by, br * 1.9, 0.6 * k * (1 - mv), T, "#FFE58A")
        ak = kfrom(t, 0.25, 0.5) * (1 - ramp(t, m2[0], m2[0] + 0.4))
        pop(ctx, 300, 920 - 30 * math.sin(T * 3), ak, 1.0, lambda c: arrow(c, GREEN, 230, 72))
        if k > 0:
            ctx.save(); ctx.translate(bx, by); sc_ = 0.5 + 0.5 * k; ctx.scale(sc_, sc_)
            kx, ky = balloon(ctx, 0, 0, br, T); ctx.restore()
            kx, ky = bx + (kx) * sc_, by + ky * sc_
            if t > bk_:
                string(ctx, [(kx, ky), (px, py)], ramp(t, bk_, bk_ + 0.5))
            else:
                string(ctx, [(kx, ky), (kx + 10, ky + 160)])
        pills(ctx, t, [(TXT["hook"], PINK, 0.3, m1[1] - 0.05), (TXT["updown"], GREEN, m1[1], m1[2] - 0.05),
                       (TXT["inout"], BLUE, m1[2], bk_ + 0.3)], y=1190, x=600)
        mattw(ctx, T, t, mo, wave_on=1.0 - 0.6 * ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.7), look=0.3,
              left=0.25 + 2.5 * ramp(t, m1[1] - 0.2, m1[1] + 0.2) * (1 - ramp(t, m1[2], m1[2] + 0.4)))
        bunny(ctx, bxx, GROUND, BS, T, hop=hopb, wave=2.6)
    elif s == 2:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2); m3 = marks(sc, 3)
        garden(ctx, T)
        basket(ctx, BASK_X, BASK_Y, 0.8, T)
        title2(ctx, t, TXT["picnic_t"], GREEN, TXT["up3"], GREEN, m1[1])
        swirl(ctx, 120, 1050, seq(t, m1[0], 1.6), T)
        hold = t < m1[1]
        px, py = bunny_paw(T, BX, BS, 2.6 if hold else 1.8)
        start = (px + 50, py - 330)
        pts = [start, (610, 1080), (660, 920), STUCK]
        stage = 0.0
        for j, m in enumerate(m1[1:4]):
            stage = j + ease(seq(t, m, 0.9)) if t >= m else stage
        stage = max(0.0, stage)
        i0 = min(int(stage), 2); f = stage - i0 if stage < 3 else 1.0
        if stage >= 3: i0, f = 2, 1.0
        bx = lerp(pts[i0][0], pts[i0 + 1][0], f); by = lerp(pts[i0][1], pts[i0 + 1][1], f)
        if t < m1[1]: bx, by = start
        kx, ky = balloon(ctx, bx, by, 82, T)
        if hold:
            string(ctx, [(kx, ky), (px, py)])
        else:
            caught = ramp(t, m1[3] + 0.4, m1[3] + 1.0)
            end = (lerp(kx + 20, HANG[0], caught), lerp(ky + 220, HANG[1], caught))
            if caught > 0: string(ctx, [(kx, ky), SNAG, end])
            else: string(ctx, [(kx, ky), end])
        for j, m in enumerate(m1[1:4]):
            if m < t < m + 1.0: sparkles(ctx, T, T0 + m, bx, by, 110, n=5, life=1.0)
        if t > L[2]["start"]:
            glow(ctx, SNAG[0], SNAG[1], 60, 0.6 * (1 - ramp(t, L[3]["start"], L[3]["start"] + 0.6)), T)
        pills(ctx, t, [(TXT["whoosh"], BLUE, m1[0], m1[1] - 0.05), (TXT["up3"], GREEN, m1[1], L[2]["start"] - 0.05),
                       (TXT["stuck"], ORNG, m2[1], L[3]["start"] - 0.05), (TXT["fix"], GREEN, m3[1], sc["dur"] + 1)], y=1200, x=430)
        mattw(ctx, T, t, mo, look=0.5, left=0.25 + 2.4 * ramp(t, m3[1] - 0.2, m3[1] + 0.2), hop=hop_at(t, m3[1], 12, 1.0))
        bunny(ctx, BX, GROUND, BS, T, wave=2.6 if hold else 1.8, hop=hop_at(t, m0[0] + 0.3, 12, 1.0) + hop_at(t, m3[1] + 0.2, 10, 1.0))
    elif s in (3, 4):
        garden(ctx, T, sun_k=0.0)
        basket(ctx, BASK_X, BASK_Y, 0.8, T)
        kx, ky = balloon(ctx, *STUCK, 82, T)
        if s == 3:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
            title2(ctx, t, TXT["up_t"], GREEN, TXT["yourturn"], YT, m2[0])
            string(ctx, [(kx, ky), SNAG, HANG])
            glow(ctx, STUCK[0], STUCK[1], 150, 0.5 * ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[1]["start"] - 0.3, L[1]["start"])), T)
            ak = kfrom(t, m0[1], 0.5)
            pop(ctx, 470, 860 - 25 * abs(math.sin(T * 2.5)), ak, 1.0, lambda c: arrow(c, GREEN, 230, 72))
            sun(ctx, T, 0.8 * ramp(t, m1[0], m1[0] + 0.4) * (1 - ramp(t, m1[1], m1[1] + 0.4)))
            bglow = ramp(t, m1[1], m1[1] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4))
            glow(ctx, 590, 930, 80, 0.8 * bglow, T)
            bird(ctx, 590, 915 - hop_at(t, m1[1], 10, 1.0), 0.7, T, flap=0.5 + 0.5 * math.sin(T * 9) if m1[1] < t < m1[1] + 1 else 0.0)
            pop(ctx, 300, 980, kfrom(t, m2[1], 0.5), 1.0, hand_up)
            pills(ctx, t, [(TXT["high"], GREEN, m0[2], L[1]["start"] - 0.05), (TXT["sun"], ORNG, m1[0], m1[1] - 0.05),
                           (TXT["bird"], BLUE, m1[1], L[2]["start"] - 0.05), (TXT["pointup"], YT, m2[1], sc["dur"] + 1)], y=1210, x=470)
            point = ramp(t, m2[1] - 0.2, m2[1] + 0.2)
            mattw(ctx, T, t, mo, look=0.6, right=0.25 + (2.45 - 0.25) * min(1, point + ramp(t, m0[2], m0[2] + 0.3) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3))))
            bunny(ctx, BX, GROUND, BS, T, wave=(2.9 + 0.15 * math.sin(T * 4)) if t > m2[1] else None, hop=hop_at(t, m2[1] + 0.2, 10, 1.4))
        else:
            m0 = marks(sc, 0); m2 = marks(sc, 2)
            title2(ctx, t, TXT["great"], GREEN, TXT["down_t"], ORNG, L[1]["start"])
            walk = ease(seq(t, L[1]["start"] + 0.3, 1.8))
            mx = lerp(MX, 560, walk)
            arm_up = ramp(t, m2[1] - 0.4, m2[1])
            a = 0.25 + (2.45 - 0.25) * arm_up
            hx, hy = matt_hand(T, mx, MS, a)
            end = (lerp(HANG[0], hx, arm_up), lerp(HANG[1], hy, arm_up) + 14 * beat(t, [m2[1] + 0.4, m2[1] + 1.1], 0.5))
            string(ctx, [(kx, ky), SNAG, end])
            glow(ctx, HANG[0], HANG[1], 60, 0.8 * ramp(t, m2[0], m2[0] + 0.3) * (1 - arm_up), T)
            bird(ctx, 590, 915, 0.7, T)
            if t < L[1]["start"]: sparkles(ctx, T, T0 + m0[1], 300, 950, 140, n=6, life=1.8)
            pop(ctx, 400, 830 + 25 * abs(math.sin(T * 2.5)), kfrom(t, L[1]["start"] + 0.2, 0.5) * (1 - ramp(t, m2[1], m2[1] + 0.4)),
                0.7, lambda c: arrow(c, ORNG, 230, 72, down=True))
            pills(ctx, t, [(TXT["great"], GREEN, m0[1], L[1]["start"] - 0.05)], y=1230, x=430)
            mattw(ctx, T, t, mo, x=mx, look=0.6, right=a, hop=hop_at(t, m0[1], 12, 1.0) if t < L[1]["start"] else 0.0,
                  left=0.25 + 2.4 * ramp(t, m0[0], m0[0] + 0.2) * (1 - ramp(t, m0[1] + 0.5, m0[1] + 0.8)))
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[0], 12, 1.4), wave=(1.6 + 0.3 * math.sin(T * 5)) if t < L[1]["start"] else None)
            pills(ctx, t, [(TXT["how"], ORNG, L[1]["start"] + 0.2, m2[0] - 0.05),
                           (TXT["low"], BLUE, m2[0], m2[1] - 0.05), (TXT["pull"], ORNG, m2[1], sc["dur"] + 1)], y=1005, x=390)
    elif s == 5:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m3 = marks(sc, 3)
        garden(ctx, T)
        basket(ctx, BASK_X, BASK_Y, 0.8, T)
        title2(ctx, t, TXT["down_t"], ORNG, TXT["yourturn"], YT, m3[0])
        bird(ctx, 590, 915, 0.7, T)
        mx = lerp(560, MX, ease(seq(t, L[2]["start"] + 0.7, 1.5)))
        give = ease(seq(t, L[2]["start"], 1.2))
        a = lerp(2.45, 1.4, give)
        hx, hy = matt_hand(T, mx, MS, a)
        # balloon comes down in three steps, then floats over to Bunny
        st = 0.0
        for j, m in enumerate(m0[:3]):
            if t >= m: st = j + ease(seq(t, m, 0.8))
        p = st / 3
        free = (lerp(STUCK[0], hx + 60, p), lerp(STUCK[1], hy - 300, p))
        bw = lerp(1.8, 2.6, give)
        px, py = bunny_paw(T, BX, BS, bw)
        bx = lerp(free[0], px + 50, give); by = lerp(free[1], py - 330, give)
        mattw(ctx, T, t, mo, x=mx, look=-0.3, right=a, left=0.25 + 0.4 * beat(t, m0[:3], 0.5))
        kx, ky = balloon(ctx, bx, by, 82, T)
        sx = lerp(hx, px, give); sy = lerp(hy, py, give)
        if p < 0.34 and give == 0:
            string(ctx, [(kx, ky), (lerp(SNAG[0], kx, p * 3), lerp(SNAG[1], ky + 120, p * 3)), (sx, sy)])
        else:
            string(ctx, [(kx, ky), (sx, sy)])
        for m in m0[:3]:
            if m < t < m + 0.6: burst(ctx, 400, 830, bk(t, m, 0.6), ORNG, 80)
        dk = kfrom(t, m0[0], 0.5) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.3))
        pop(ctx, 400, 830 + 30 * beat(t, m0[:3], 0.5), dk, 0.7, lambda c: arrow(c, ORNG, 230, 72, down=True))
        pop(ctx, 340, 1330, kfrom(t, m3[1], 0.5), 1.1, hand_touch)
        if L[2]["start"] + 0.8 < t < L[3]["start"] + 0.6: floating_hearts(ctx, T, T0 + L[2]["start"] + 0.8, BX + 30, 1150, n=4, life=2.0)
        bunny(ctx, BX, GROUND, BS, T, wave=bw, hop=hop_at(t, L[2]["start"] + 1.0, 14, 1.2) + 10 * beat(t, [m3[1] + 0.3, m3[1] + 1.0], 0.5))
        pills(ctx, t, [(TXT["down3"], ORNG, m0[0], L[1]["start"] - 0.05), (TXT["lowg"], ORNG, m1[0], L[2]["start"] - 0.05),
                       (TXT["here"], GREEN, L[2]["start"], m3[0] - 0.05), (TXT["touch"], YT, m3[1], sc["dur"] + 1)], y=1005, x=390)
    elif s == 6:
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        garden(ctx, T)
        basket(ctx, BASK_X, BASK_Y, 0.8, T)
        bird(ctx, 590, 915, 0.7, T)
        title2(ctx, t, TXT["wonderful"], GREEN, TXT["hop_t"], PINK, m1[0])
        if t < L[1]["start"]: sparkles(ctx, T, T0 + m0[0], 290, 1100, 150, n=7, life=2.0)
        # up / down chant: Bunny hops on up, lands on down
        hop = 0.0; cur = -1
        for j, m in enumerate(m1[:4]):
            if t >= m - 0.15: cur = j
        if 0 <= cur and t < m1[4] + 1.5:
            hop = (90 if cur % 2 == 0 else 0) * ease_out(seq(t, m1[cur] - 0.15, 0.35)) if cur % 2 == 0 else 90 * (1 - ease(seq(t, m1[cur] - 0.15, 0.35)))
        if t > m1[4] - 0.1: hop = hop_at(t, m1[4] - 0.1, 30, 1.8)
        if t < L[1]["start"] + 3.2 and t < m1[0]: hop = hop_at(t, m0[1], 20, 2.2)
        for j, m in enumerate(m1[:4]):
            up = j % 2 == 0
            k = kfrom(t, m - 0.1, 0.35) * (1 - ramp(t, m + 0.75, m + 0.95))
            pop(ctx, 310, 960, k, 0.75, lambda c, up=up: arrow(c, GREEN if up else ORNG, 230, 72, down=not up))
            pill(ctx, 440, 1180, TXT["words"][0 if up else 1], GREEN if up else ORNG, k, 64)
        pills(ctx, t, [(TXT["wonderful"], GREEN, m0[0], m0[1] - 0.05)], y=1180, x=440)
        mattw(ctx, T, t, mo, look=0.4, left=0.25 + 0.8 * beat(t, m1, 0.5), right=0.25 + 0.8 * beat(t, m1, 0.5),
              hop=hop_at(t, m1[4] - 0.1, 20, 1.8))
        bunny_balloon(ctx, T, BX, hop=hop)
    elif s in (7, 8):
        # close-up: the picnic basket center stage, balloon tied to the handle
        garden(ctx, T, picnic=True)
        BXc, BYc, BSc = 560, 1470, 1.4
        basket(ctx, BXc, BYc, BSc, T, part="back")
        tx, ty = basket_top(BXc, BYc, BSc)
        if s == 7:
            m1 = marks(sc, 1); m2 = marks(sc, 2)
            title2(ctx, t, TXT["pack"], BLUE, TXT["in_t"], BLUE, m1[0])
            drops = [m1[1] + 1.0, m2[0] + 0.6, m2[1] + 0.4]
            appear = [m1[1] - 0.2, m2[0] - 0.2, m2[1] - 0.25]
            inside = [t > d + 0.55 for d in drops]
            food_in_basket(ctx, BXc, BYc, BSc, T, [1.0 if v else 0.0 for v in inside])
            for j in range(3):
                k = kfrom(t, appear[j], 0.4)
                if k <= 0 or inside[j]: continue
                p = ease(seq(t, drops[j], 0.55))
                y = lerp(930, ty + 30, p); sc_ = lerp(1.25, 0.7, p)
                draw_at(ctx, CX + 10, y + 6 * math.sin(T * 2) * (1 - p), FOOD[j], sc_ * (0.6 + 0.4 * ease_out(k)), min(1, k * 1.6))
            basket(ctx, BXc, BYc, BSc, T, part="front")
            for j, d in enumerate(drops):
                burst(ctx, tx, ty - 10, bk(t, d + 0.5, 0.6), BLUE, 110)
            ik = kfrom(t, m1[0], 0.4) * (1 - ramp(t, sc["dur"] - 0.6, sc["dur"]))
            pop(ctx, 390, 1010 + 18 * math.sin(T * 3), ik, 0.55, lambda c: arrow(c, BLUE, 230, 72, down=True))
            pills(ctx, t, [(TXT["pack"], GREEN, L[0]["start"] + 0.2, m1[0] - 0.05), (TXT["inside"], BLUE, m1[0], m1[1] - 0.05),
                           (TXT["apple"], RED, m1[1], m2[0] - 0.05), (TXT["sandwich"], GREEN, m2[0], m2[1] - 0.05),
                           (TXT["cup"], BLUE, m2[1], m2[2] - 0.05), (TXT["words"][2] + "!", BLUE, m2[2], sc["dur"] + 1)], y=760, x=470)
            mattw(ctx, T, t, mo, look=0.5, left=0.25 + 0.6 * beat(t, m2[2:], 0.5), right=0.25 + 1.0 * ramp(t, m1[0], m1[0] + 0.3) * (1 - ramp(t, m2[2], m2[2] + 0.3)))
            bunny(ctx, BX2, GROUND, BS, T, hop=hop_at(t, m2[2], 12, 1.6), flip=True)
        else:
            m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
            food_in_basket(ctx, BXc, BYc, BSc, T, [1, 1, 1])
            title2(ctx, t, TXT["carrot"], ORNG, TXT["out_t"], PINK, m1[1])
            out = ease_out(seq(t, m2[1] + 0.1, 0.8))
            give = ease(seq(t, m2[1] + 1.8, 0.9))
            if out <= 0 and t > m1[0]:
                draw_at(ctx, tx + 40, ty - 8 + 6 * math.sin(T * 6), carrot, 0.7, 1.0, rot=0.6)
            basket(ctx, BXc, BYc, BSc, T, part="front")
            if out > 0:
                bxp, byp = bunny_paw(T, BX2, BS, 2.3); bxp = 2 * BX2 - bxp
                cx_ = lerp(lerp(tx + 40, CX, out), bxp - 20, give); cy_ = lerp(lerp(ty - 8, 900, out), byp - 40, give)
                draw_at(ctx, cx_, cy_, carrot, lerp(lerp(0.7, 1.5, out), 0.6, give), 1.0, rot=lerp(0.6, 0.0, out))
                if give < 1: burst(ctx, CX, 900, bk(t, m2[1] + 0.5, 0.7), PINK, 140)
            ok = kfrom(t, m2[0], 0.4) * (1 - ramp(t, sc["dur"] - 0.6, sc["dur"]))
            pop(ctx, 390, 1010 - 18 * math.sin(T * 3), ok, 0.55, lambda c: arrow(c, PINK, 230, 72))
            if L[0]["start"] + 0.3 < t < L[1]["start"] + 0.5:
                for j in range(2):
                    q = kfrom(t, L[0]["start"] + 0.3 + j * 0.3, 0.4)
                    pop(ctx, BX2 - 60 + j * 90, 1140 - j * 40 + 8 * math.sin(T * 3 + j), q * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), 1.0,
                        lambda c: (c.new_path(), c.arc(0, 0, 50, 0, 2 * pi), fs(c, "#FFFFFF", ORNG, 6), text(c, "?", 0, 26, 76, ORNG)))
            pills(ctx, t, [(TXT["carrot"], ORNG, m0[1], L[1]["start"] - 0.05), (TXT["takeout"], PINK, m1[1], m2[0] - 0.05),
                           (TXT["outside"], PINK, m2[0], sc["dur"] + 1)], y=760, x=470)
            point = ramp(t, m1[0] - 0.2, m1[0] + 0.2) * (1 - ramp(t, m2[0], m2[0] + 0.4))
            mattw(ctx, T, t, mo, look=0.5, right=0.25 + 0.9 * point)
            bunny(ctx, BX2, GROUND, BS, T, flip=True, wave=2.3 if give > 0 else None, hop=hop_at(t, m2[1] + 2.5, 14, 1.4))
        tied = (BXc, BYc, BSc)
        hx, hy = tx + 95 * BSc, ty - 60 * BSc
        kx, ky = balloon(ctx, hx + 60, hy - 360 + 8 * math.sin(T * 1.5), 70, T)
        string(ctx, [(kx, ky), (hx, hy)])
    elif s == 9:
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        garden(ctx, T)
        basket(ctx, 505, BASK_Y, 0.75, T)
        tied_balloon(ctx, T, 505, BASK_Y, 0.75)
        title2(ctx, t, TXT["turtle_t"], GREEN, TXT["yourturn"], YT, m2[0])
        walk = seq(t, 0.2, 2.2)
        tx_ = lerp(1250, 750, ease_out(walk))
        head = 1.0
        head -= ease(seq(t, m1[0] + 0.6, 0.5)) * (1 - ease(seq(t, m1[2], 0.5)))
        head -= ease(seq(t, m2[1] + 0.3, 0.5))
        head = max(0.0, head)
        turtle(ctx, tx_, GROUND - 10, 1.0, T, head=head, walk=(T * 0.6) if walk < 1 else 0.0)
        if m1[1] < t < m1[1] + 1.0: sparkles(ctx, T, T0 + m1[1], 750, 1370, 130, n=5, life=1.0)
        ear_cue(ctx, 750, 1170, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        say(ctx, 700, 1240, TXT["peek"], t, m1[1], m1[2], tail=1)
        pills(ctx, t, [(TXT["turtle_t"], GREEN, L[0]["start"] + 0.2, m1[0] - 0.05), (TXT["words"][2], BLUE, m1[0] + 0.5, m1[1] - 0.05),
                       (TXT["again"], PINK, m1[2] + 0.2, m2[0] - 0.05), (TXT["inq"], YT, m2[1], sc["dur"] + 1)], y=880, x=470)
        mattw(ctx, T, t, mo, x=160, look=0.6, wave_on=ramp(t, L[0]["start"] + 0.2, L[0]["start"] + 0.5) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.3)))
        bunny(ctx, 335, GROUND, BS, T, hop=hop_at(t, m1[2] + 0.2, 12, 1.2))
    elif s == 10:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        garden(ctx, T)
        title2(ctx, t, TXT["great"], GREEN, TXT["picnic_t"], PINK, L[1]["start"])
        basket(ctx, 505, BASK_Y, 0.75, T)
        food_in_basket(ctx, 505, BASK_Y, 0.75, T, [1, 1, 1])
        tied_balloon(ctx, T, 505, BASK_Y, 0.75)
        head = ease(seq(t, L[1]["start"] + 0.3, 0.6))
        turtle(ctx, 750, GROUND - 10, 1.0, T, head=head, happy=1.0 if t > L[1]["start"] + 0.9 else 0.0)
        pill(ctx, 750, 1250, TXT["yes_in"], BLUE, kfrom(t, m0[1], 0.4) * (1 - ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.2)), 62)
        if t < L[1]["start"]: sparkles(ctx, T, T0 + m0[2], 750, 1370, 150, n=7, life=2.0)
        if t > m1[1]: floating_hearts(ctx, T, T0 + m1[1], 480, 1180, n=5, life=2.6)
        for i in range(4):
            k = kfrom(t, m2[i] - 0.1, 0.4) if i < len(m2) else 0
            pop(ctx, 165 + i * 210, 830 + 8 * math.sin(T * 2 + i), k, 0.8 + 0.06 * beat(t, [m2[i]], 0.5), lambda c, i=i: word_card(c, i, T, 250, 225))
        pills(ctx, t, [(TXT["together"], GREEN, m1[0], m1[1] - 0.05), (TXT["fun"], PINK, m2[4], sc["dur"] + 1)], y=1130, x=470)
        mattw(ctx, T, t, mo, x=160, look=0.4, hop=hop_at(t, m2[4], 12, 1.4),
              right=0.25 + 2.2 * beat(t, [m2[0]], 0.9), left=0.25 + 0.6 * beat(t, [m2[1]], 0.8))
        bunny(ctx, 335, GROUND, BS, T, hop=hop_at(t, m1[1], 12, 1.4) + hop_at(t, m2[4], 12, 1.2), wave=2.0 + 0.3 * math.sin(T * 5) if t > m2[4] else None)
    elif s == 11:
        m1 = marks(sc, 1)
        garden(ctx, T, tree_on=False)
        title(ctx, TXT["rem_t"], t, PINK)
        GX = [360, 740]; GY = [780, 1105]
        for i in range(4):
            k = kfrom(t, m1[i] - 0.1, 0.45)
            x = GX[i % 2]; y = GY[i // 2]
            if 0 < k < 1: glow(ctx, x, y, 150, 1 - k, T)
            g = 0.5 * ramp(t, L[2]["start"], L[2]["start"] + 0.4)
            if g > 0: glow(ctx, x, y, 160, g, T)
            pop(ctx, x, y + 5 * math.sin(T * 2 + i), k, 0.82 + 0.05 * beat(t, [m1[i] + 0.3], 0.6), lambda c, i=i: word_card(c, i, T))
            dk = kfrom(t, m1[i] + 0.6, 0.4)
            if dk > 0: pill(ctx, x, y + 145, TXT["defs"][i], WCOL[i], dk, 40)
        if t > L[2]["start"]: floating_hearts(ctx, T, T0 + L[2]["start"], 540, 1230, n=5, life=2.4)
        mattw(ctx, T, t, mo, x=140, s=0.62, look=0.5, left=0.25 + 2.0 * ramp(t, L[2]["start"], L[2]["start"] + 0.3), hop=hop_at(t, L[2]["start"], 12, 1.4))
        bunny(ctx, 555, GROUND, BS, T, hop=hop_at(t, L[2]["start"], 12, 1.4), wave=2.2 if t > L[2]["start"] else None)
        turtle(ctx, 810, GROUND - 10, 0.7, T, head=1.0, happy=1.0)
    else:
        m0 = marks(sc, 0)
        garden(ctx, T)
        basket(ctx, BASK_X, BASK_Y, 0.8, T)
        title(ctx, TXT["bye_t"], t, PINK)
        floating_hearts(ctx, T, T0 + 0.6, 540, 1150, n=6, life=3.0)
        if t > 3.6: floating_hearts(ctx, T, T0 + 3.6, 540, 1150, n=6, life=3.0)
        bird(ctx, 590, 915, 0.7, T, flap=0.5 + 0.5 * math.sin(T * 8))
        turtle(ctx, 740, GROUND - 10, 0.7, T, head=1.0, happy=1.0)
        mattw(ctx, T, t, mo, wave_on=1.0, look=0.4, hop=hop_at(t, 0.5, 10, 1.0))
        bunny_balloon(ctx, T, BX, hop=hop_at(t, m0[1], 12, 1.0))
