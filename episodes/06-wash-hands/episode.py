"""Episode 6: Washing Hands with Matt."""
from lib import *

TITLE = "Washing Hands with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# "Your turn" questions end a scene; the answer opens the next scene in the same setting,
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi there! Today, let's learn how to wash our hands!"),
    (1, N, "Bunny is here to wash with us, too."),
    (2, N, "Matt played in the garden. Oh! His hands are a little messy."),
    (2, M, "Time to wash my hands!"),
    (2, N, "We wash our hands to keep them clean and healthy."),
    (3, N, "First, we turn on the water."),
    (3, M, "Splash, splash!"),
    (3, N, "We wet our hands with water."),
    (3, N, "The water feels cool and nice."),
    (4, N, "Next, we need some soap."),
    (4, M, "My hands need some soap!"),
    (4, N, "Where is the soap?|Can you point to the soap?"),
    (5, N, "There it is! Great pointing!"),
    (5, N, "Matt pumps the soap,|and rubs his hands together."),
    (5, M, "Look at all the bubbles!"),
    (6, N, "We scrub the fronts,|the backs,|between the fingers,|and the thumbs!"),
    (6, N, "Let's scrub and count to ten.|Can you count with Matt?"),
    (7, M, "One,|two,|three,|four,|five,|six,|seven,|eight,|nine,|ten!"),
    (7, N, "Great scrubbing, friends!"),
    (8, N, "Now we rinse the bubbles away."),
    (8, M, "Bye-bye, bubbles!"),
    (8, N, "Then we dry our hands with a soft towel."),
    (8, M, "All clean!"),
    (8, N, "Matt's hands are fresh and clean!"),
    (9, N, "Bunny wants clean paws, too!"),
    (9, M, "Let's help Bunny!"),
    (9, N, "What comes first?|Water,|or the towel?"),
    (10, N, "Water comes first!|Then soap,|scrub,|rinse,|and dry!"),
    (10, N, "Bunny's paws are clean and soft."),
    (10, M, "Hooray, Bunny!"),
    (11, N, "When do we wash our hands?"),
    (11, N, "Before we eat,|after we play,|and after we blow our nose."),
    (11, M, "Clean hands, happy me!"),
    (11, N, "Soap and water keep our hands healthy."),
    (12, N, "Let's remember!|Water,|soap,|scrub,|rinse,|and dry!"),
    (12, N, "Clean hands help us stay healthy."),
    (12, M, "I love clean hands!"),
    (13, N, "Thank you for washing hands with Matt and Bunny!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

TEAL = "#2BA597"
BLUE = "#3D8BD9"
PURP = "#8E6BD1"
PINK = "#D9517C"
ORNG = "#E0742A"
YT = "#D9517C"     # your turn

MX, MS = 185, 0.85     # Matt's usual place and size
BX, BS = 880, 0.78     # Bunny's usual place and size
# bathroom layout
BMX = 330              # Matt stands beside the sink
BBX, BBS = 900, 0.62   # Bunny watches from the side
WASH = 1.4             # Matt's arm angle with his hand under the tap
SPOUT_X = 522
IX, IY, IR = 600, 820, 160   # close-up circle of hands

def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

def lend(sc, li):
    l = sc["lines"][li]; return l["start"] + l["dur"]

def kfrom(t, t0, d=0.45):
    return ease_out((t - t0) / d) if t >= t0 else 0.0

def pop(ctx, x, y, k, s, draw, alpha=1.0):
    if k <= 0 or alpha <= 0: return
    sc = s * (0.55 + 0.45 * ease_out(k))
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group(); draw(ctx); ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(1, k * 1.6) * alpha); ctx.restore()

def pulse(t, a, b):
    if a <= t < b:
        return 1 + 0.08 * math.sin(2 * pi * 1.0 * (t - a)) * ramp(t, a, a + 0.3)
    return 1.0

def glow(ctx, x, y, r, col, t, a, b):
    if not (a <= t < b): return
    k = ramp(t, a, a + 0.4) * (1 - ramp(t, b - 0.3, b))
    for rr, al in ((1.35, 0.16), (1.15, 0.22)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(2 * pi * (t - a))), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col, al * k)); ctx.fill()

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

def hop_at(t, t0, amp=18, dur=1.6):
    if t < t0 or t > t0 + dur: return 0.0
    return abs(math.sin((t - t0) * pi / 0.5)) * amp * (1 - ramp(t, t0 + dur - 0.3, t0 + dur))

def matt_hand(x, s, T, ang, hop=0.0, side=1):
    """Where Matt's hand is for arm angle `ang` (side=1 viewer's right, -1 viewer's left)."""
    bob = math.sin(T * 2.2) * 4
    return x + side * (78 + math.sin(ang) * 150) * s, GROUND - hop + (-310 + bob + math.cos(ang) * 150) * s

def arc_path(p, a, b, lift=130):
    p = ease(p)
    return a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p - lift * math.sin(p * pi)

def bub(ctx, x, y, label, t, a, b, tail=-1, color="#FFFFFF", tcol="#3A3348"):
    if t < a or t > b + 0.4: return
    k = ramp(t, a, a + 0.5); out = 1 - ramp(t, b, b + 0.4)
    ctx.push_group(); bubble(ctx, x, y, label, k, tail, color, tcol); ctx.pop_group_to_source(); ctx.paint_with_alpha(out)

def title2(ctx, t, a_label, a_col, b_label, b_col, t_switch):
    if t < t_switch:
        ctx.push_group(); title(ctx, a_label, t, a_col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, t_switch - 0.4, t_switch))
    else:
        title(ctx, b_label, t - t_switch + 0.1, b_col)

def poly(ctx, pts):
    ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.close_path()

def shine(ctx, x, y, rx, ry):
    ellipse(ctx, x, y, rx, ry, 0.5); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()

def draw_at(ctx, x, y, f, s=1.0, alpha=1.0):
    if alpha <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group(); f(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha); ctx.restore()

def fit_text(ctx, s, x, y, size, maxw, col):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    if w > maxw: size = size * maxw / w
    text(ctx, s, x, y, size, col)

# ---------------- bubbles ----------------
def one_bubble(ctx, x, y, r, a=1.0):
    if r <= 0.5 or a <= 0: return
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi)
    ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#8FC3E8", 0.9 * a)); ctx.set_line_width(max(2, r * 0.14)); ctx.stroke()
    ctx.new_path(); ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.22, 0, 2 * pi)
    ctx.set_source_rgba(1, 1, 1, 0.95 * a); ctx.fill()

def bubbles(ctx, T, cx, cy, n, k, spread=60, seed=0, size=1.0, a=1.0):
    """A soapy cluster that grows with k (0..1)."""
    if k <= 0 or a <= 0: return
    for i in range(n):
        ki = max(0.0, min(1.0, k * n - i * 0.7))
        if ki <= 0: continue
        ang = i * 2.39996 + seed
        rr = spread * (0.25 + 0.75 * ((i * 0.618) % 1))
        x = cx + math.cos(ang + math.sin(T * 0.6 + i) * 0.15) * rr
        y = cy + math.sin(ang) * rr * 0.7 + math.sin(T * 1.5 + i) * 3
        one_bubble(ctx, x, y, (8 + (i % 4) * 5) * size * ease_out(ki), a)

def rising_bubbles(ctx, T, n=12, y0=650, y1=1300, a=0.85, speed=0.10):
    for i in range(n):
        p = (T * speed + i / n) % 1
        x = 80 + (i * 83) % 860 + math.sin(T + i) * 20
        y = y1 - p * (y1 - y0)
        one_bubble(ctx, x, y, 14 + (i % 3) * 8, a * math.sin(p * pi))

# ---------------- props ----------------
def drop_path(ctx, s=1.0):
    ctx.new_path(); ctx.move_to(0, -46 * s)
    ctx.curve_to(18 * s, -20 * s, 34 * s, 0, 34 * s, 14 * s)
    ctx.arc(0, 14 * s, 34 * s, 0, pi)
    ctx.curve_to(-34 * s, 0, -18 * s, -20 * s, 0, -46 * s); ctx.close_path()

def icon_drop(ctx):
    drop_path(ctx, 1.0); fs(ctx, "#5DB8F0", lw=4)
    shine(ctx, -12, 10, 6, 12)

def soap_bottle(ctx, press=0.0):
    """Origin at the bottom centre."""
    p = press * 9
    rrect(ctx, -10, -124, 20, 28, 5); fs(ctx, "#FFFFFF", lw=4)
    rrect(ctx, -48, -138 + p, 40, 13, 6); fs(ctx, PURP, lw=4)
    rrect(ctx, -17, -142 + p, 34, 20, 7); fs(ctx, PURP, lw=4)
    rrect(ctx, -40, -102, 80, 102, 22); fs(ctx, "#C3A4F2", lw=5)
    rrect(ctx, -27, -78, 54, 46, 12); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    for x, y, r in ((-8, -56, 9), (9, -48, 7), (4, -64, 5)):
        ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#8FC3E8")); ctx.set_line_width(3); ctx.stroke()
    shine(ctx, -24, -20, 6, 14)

def icon_soap(ctx):
    ctx.save(); ctx.translate(6, 48); ctx.scale(0.62, 0.62); soap_bottle(ctx); ctx.restore()

def icon_scrub(ctx):
    for x, y, r in ((-22, 10, 24), (18, -6, 30), (26, 28, 16), (-30, -24, 14), (-2, -34, 12)):
        one_bubble(ctx, x, y, r)

def icon_rinse(ctx):
    for x, y, s in ((-28, -6, 0.55), (0, 14, 0.6), (28, -6, 0.55)):
        ctx.save(); ctx.translate(x, y); drop_path(ctx, s); fs(ctx, "#7FD3C6", lw=3); ctx.restore()

def towel(ctx, col="#F7A35C"):
    """Origin at the top centre."""
    rrect(ctx, -60, 0, 120, 190, 18); fs(ctx, col, lw=5)
    for y in (138, 160):
        ctx.rectangle(-58, y, 116, 9); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
    rrect(ctx, -60, 0, 120, 30, 14); ctx.set_source_rgba(*hexc("#E08A45", 0.6)); ctx.fill()

def icon_towel(ctx):
    ctx.save(); ctx.scale(0.42, 0.42); ctx.translate(0, -95); towel(ctx); ctx.restore()

def apple(ctx, r=36):
    ctx.new_path(); ctx.move_to(0, -r * 0.7)
    ctx.curve_to(r * 0.6, -r * 1.15, r * 1.25, -r * 0.6, r * 1.05, r * 0.2)
    ctx.curve_to(r * 0.9, r * 0.9, r * 0.35, r * 1.05, 0, r * 0.9)
    ctx.curve_to(-r * 0.35, r * 1.05, -r * 0.9, r * 0.9, -r * 1.05, r * 0.2)
    ctx.curve_to(-r * 1.25, -r * 0.6, -r * 0.6, -r * 1.15, 0, -r * 0.7); ctx.close_path()
    fs(ctx, "#E8504A", lw=4)
    shine(ctx, -r * 0.45, -r * 0.3, r * 0.14, r * 0.26)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, -r * 0.7); ctx.line_to(r * 0.08, -r * 1.15)
    ctx.set_source_rgba(*hexc("#7A4A2A")); ctx.set_line_width(r * 0.14); ctx.stroke()
    ellipse(ctx, r * 0.35, -r * 1.05, r * 0.3, r * 0.14, -0.4); fs(ctx, "#6CC25C", lw=3)

def icon_apple(ctx):
    ctx.save(); ctx.translate(0, 6); apple(ctx, 38); ctx.restore()

def icon_ball(ctx):
    ball(ctx, 0, 0, 40, 0.4)

def icon_tissue(ctx):
    ctx.new_path(); ctx.move_to(-22, -6)
    ctx.curve_to(-30, -40, -6, -52, 0, -34); ctx.curve_to(8, -56, 34, -40, 22, -6); ctx.close_path()
    fs(ctx, "#FFFFFF", lw=4)
    rrect(ctx, -46, -8, 92, 50, 12); fs(ctx, "#9FD8FF", lw=4)
    heart(ctx, 0, 16, 10); ctx.set_source_rgba(*hexc("#FF8FA8")); ctx.fill()

def hand(ctx, mirror=False, back=False):
    """Close-up cartoon hand, fingers up, origin at palm centre. Thumb on the outside."""
    ctx.save()
    if mirror: ctx.scale(-1, 1)
    ellipse(ctx, 56, 4, 18, 40, -0.55); fs(ctx, SKIN, SKIN_D, 4)
    for fx, ln in ((-36, 58), (-12, 70), (12, 68), (36, 56)):
        rrect(ctx, fx - 11, -44 - ln, 22, ln + 24, 11); fs(ctx, SKIN, SKIN_D, 4)
        if back:
            rrect(ctx, fx - 7, -40 - ln, 14, 16, 7); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    rrect(ctx, -48, -58, 96, 112, 34); fs(ctx, SKIN, SKIN_D, 4)
    if not back:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(SKIN_D, 0.45)); ctx.set_line_width(4)
        ctx.new_path(); ctx.arc(-6, 30, 34, pi * 1.15, pi * 1.55); ctx.stroke()
    rrect(ctx, -34, 44, 68, 60, 14); fs(ctx, SKIN, SKIN_D, 4)
    rrect(ctx, -46, 92, 92, 44, 16); fs(ctx, "#2BB3A3", lw=4)
    ctx.restore()

def mud_spots(ctx, a):
    if a <= 0: return
    for x, y, rx, ry in ((-14, -10, 12, 9), (18, 18, 9, 7), (4, -36, 7, 6), (-22, 26, 7, 5)):
        ellipse(ctx, x, y, rx, ry); ctx.set_source_rgba(*hexc("#8B5E3C", 0.85 * a)); ctx.fill()

def hands_view(ctx, T, rub=0.0, back=False, mud=0.0, bub=0.0, drops=0.0, part=None, pk=0.0, shinek=0.0):
    """Contents of the close-up circle, drawn around (0,0)."""
    d = 10 * math.sin(T * 2 * pi * 1.3) * rub
    ctx.save(); ctx.scale(0.9, 0.9)
    if part and pk > 0:
        spots = {"front": ((-50, 30, 62), (50, 30, 62)),
                 "back": ((-50, 0, 70), (50, 0, 70)),
                 "fingers": ((-50, -80, 50), (50, -80, 50)),
                 "thumbs": ((-106, 34, 36), (106, 34, 36))}[part]
        for x, y, r in spots:
            for rr, al in ((1.3, 0.25), (1.05, 0.35)):
                ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(T * 6)), 0, 2 * pi)
                ctx.set_source_rgba(*hexc("#FFE066", al * pk)); ctx.fill()
    for side in (-1, 1):
        ctx.save(); ctx.translate(side * (50 - d), 30); ctx.rotate(-side * 0.12)
        hand(ctx, mirror=(side < 0), back=back)
        mud_spots(ctx, mud)
        ctx.restore()
    bubbles(ctx, T, 0, 10, 18, bub, spread=120, seed=0.4, size=1.1)
    if drops > 0:
        for i in range(9):
            p = (T * 1.4 + i / 9) % 1
            x = -110 + (i * 53) % 220
            y = -170 + p * 330
            ctx.save(); ctx.translate(x, y); drop_path(ctx, 0.28)
            ctx.set_source_rgba(*hexc("#6EC1F0", 0.8 * drops * math.sin(p * pi))); ctx.fill(); ctx.restore()
    if shinek > 0:
        for i, (x, y) in enumerate(((-80, -100), (90, -60), (-20, -150), (40, 90))):
            star(ctx, x, y, 18 + 6 * (i % 2), T + i)
            ctx.set_source_rgba(*hexc("#FFD45A", shinek * (0.6 + 0.4 * math.sin(T * 4 + i)))); ctx.fill()
    ctx.restore()

def inset(ctx, k, draw, col=BLUE, x=IX, y=IY, r=IR):
    """Round close-up window."""
    if k <= 0: return
    s = 0.6 + 0.4 * ease_out(k)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#EAF6FD")); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.arc(0, 0, r - 6, 0, 2 * pi); ctx.clip(); draw(ctx); ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(10); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

# ---------------- settings ----------------
def tile_wall(ctx):
    ctx.save()
    rrect(ctx, 250, 690, 760, 760, 34); ctx.set_source_rgba(*hexc("#E3F3F8")); ctx.fill_preserve(); ctx.clip()
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(5)
    for x in range(250, 1011, 76):
        ctx.new_path(); ctx.move_to(x, 690); ctx.line_to(x, 1450); ctx.stroke()
    for y in range(690, 1451, 76):
        ctx.new_path(); ctx.move_to(250, y); ctx.line_to(1010, y); ctx.stroke()
    ctx.rectangle(250, 1300, 760, 150); ctx.set_source_rgba(*hexc("#BFE3EE", 0.8)); ctx.fill()
    ctx.restore()
    rrect(ctx, 250, 690, 760, 760, 34); ctx.set_source_rgba(*hexc("#9CCBDB")); ctx.set_line_width(6); ctx.stroke()

def bath_mat(ctx):
    ellipse(ctx, 560, 1495, 420, 50); ctx.set_source_rgba(*hexc("#CFE6F7", 0.95)); ctx.fill()
    ellipse(ctx, 560, 1495, 380, 38); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(5); ctx.stroke()

def sink(ctx):
    rrect(ctx, 556, 1320, 72, 182, 22); fs(ctx, "#F4F8FB", "#7C93A6")
    ctx.new_path(); ctx.move_to(440, 1276); ctx.curve_to(452, 1372, 732, 1372, 750, 1276); ctx.close_path()
    fs(ctx, "#F4F8FB", "#7C93A6")
    # tap
    rrect(ctx, 606, 1148, 28, 120, 10); fs(ctx, "#C9D3DC", "#6E8496")
    rrect(ctx, 512, 1148, 122, 26, 13); fs(ctx, "#C9D3DC", "#6E8496")
    rrect(ctx, SPOUT_X - 13, 1160, 26, 30, 7); fs(ctx, "#C9D3DC", "#6E8496")
    ellipse(ctx, 620, 1138, 28, 12); fs(ctx, "#A8BBCB", "#6E8496")
    rrect(ctx, 420, 1258, 350, 30, 14); fs(ctx, "#FFFFFF", "#7C93A6")

def towel_rack(ctx):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(800, 806); ctx.line_to(940, 806)
    ctx.set_source_rgba(*hexc("#A8BBCB")); ctx.set_line_width(12); ctx.stroke()
    for x in (800, 940):
        ctx.new_path(); ctx.arc(x, 806, 12, 0, 2 * pi); fs(ctx, "#C9D3DC", "#6E8496", 4)

def stream(ctx, x, y0, y1, k, T):
    if k <= 0: return
    yb = y0 + (y1 - y0) * k
    rrect(ctx, x - 11, y0, 22, max(22, yb - y0), 11); ctx.set_source_rgba(*hexc("#8ED0F5", 0.8)); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(4)
    ctx.new_path()
    for i in range(12):
        yy = y0 + 8 + i * (yb - y0 - 16) / 11
        ctx.line_to(x - 3 + 2.5 * math.sin(T * 14 + i), yy)
    ctx.stroke()

def splash(ctx, T, x, y, k):
    if k <= 0: return
    for i in range(6):
        p = (T * 1.8 + i / 6) % 1
        side = -1 if i % 2 else 1
        dx = side * (20 + 40 * p) * (0.6 + 0.2 * (i % 3)); dy = -50 * math.sin(p * pi)
        ctx.save(); ctx.translate(x + dx, y + dy); drop_path(ctx, 0.22)
        ctx.set_source_rgba(*hexc("#6EC1F0", 0.85 * k * (1 - p))); ctx.fill(); ctx.restore()

def tree(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -24, -220, 48, 220, 14); fs(ctx, "#A86F42")
    for dx, dy, r in ((0, -300, 110), (-85, -240, 80), (85, -240, 80), (0, -210, 90)):
        ctx.new_path(); ctx.arc(dx, dy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#6DBE6A")); ctx.fill()
    for dx, dy in ((-40, -320), (50, -280), (-70, -230), (30, -210)):
        ctx.new_path(); ctx.arc(dx, dy, 13, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7A35C")); ctx.fill()
    ctx.restore()

def flower(ctx, col="#FF9EC0", s=1.0):
    ctx.save(); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(6, 40, -6, 80, 0, 120)
    ctx.set_source_rgba(*hexc("#4FA64A")); ctx.set_line_width(10); ctx.stroke()
    ellipse(ctx, 18, 70, 22, 10, -0.5); fs(ctx, "#6CC25C", lw=3)
    for k in range(6):
        a = k * pi / 3
        ellipse(ctx, 28 * math.cos(a), 28 * math.sin(a), 22, 16, a); fs(ctx, col, lw=4)
    ctx.new_path(); ctx.arc(0, 0, 17, 0, 2 * pi); fs(ctx, "#FFD45A", lw=4)
    ctx.restore()

def garden_bed(ctx, T):
    ellipse(ctx, 600, 1475, 230, 42); fs(ctx, "#A4774F", "#7A5536", 5)
    for x, c, s in ((480, "#FF9EC0", 0.6), (560, "#FFD45A", 0.55), (650, "#B9A2F0", 0.6), (720, "#FFB27A", 0.5)):
        ctx.save(); ctx.translate(x, 1460 - 120 * s + math.sin(T * 1.2 + x) * 2); flower(ctx, c, s); ctx.restore()
    # little pail and spade
    ctx.save(); ctx.translate(800, 1470)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(0, -62, 40, pi, 2 * pi); ctx.set_source_rgba(*hexc("#4A3B35", 0.6)); ctx.set_line_width(5); ctx.stroke()
    poly(ctx, [(-44, -62), (44, -62), (34, 10), (-34, 10)]); fs(ctx, "#5DB8F0", lw=5)
    ctx.rectangle(-40, -40, 80, 10); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.restore()

def rug(ctx, col="#F6D7C3"):
    ellipse(ctx, 540, 1490, 420, 55); ctx.set_source_rgba(*hexc(col, 0.9)); ctx.fill()
    ellipse(ctx, 540, 1490, 380, 42); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(5); ctx.stroke()

def stool_bowl(ctx, x=540):
    for lx in (x - 70, x + 50):
        rrect(ctx, lx, 1390, 20, 110, 8); fs(ctx, "#A86F42")
    rrect(ctx, x - 90, 1370, 180, 28, 12); fs(ctx, "#C98B55")
    ctx.new_path(); ctx.move_to(x - 86, 1312); ctx.curve_to(x - 80, 1380, x + 80, 1380, x + 86, 1312); ctx.close_path()
    fs(ctx, "#FFFFFF", "#7C93A6")
    ellipse(ctx, x, 1314, 82, 14); fs(ctx, "#9FD8FF", "#7C93A6", 4)

def blanket(ctx):
    ctx.save()
    poly(ctx, [(120, 1420), (960, 1420), (1040, 1600), (40, 1600)])
    ctx.set_source_rgba(*hexc("#CDE8C4")); ctx.fill_preserve(); ctx.clip()
    ctx.set_source_rgba(1, 1, 1, 0.55)
    for i in range(12):
        x = 40 + i * 90
        poly(ctx, [(x + 40 - (i * 4), 1420), (x + 75 - (i * 4), 1420), (x + 60, 1600), (x + 20, 1600)]); ctx.fill()
    for y in (1450, 1520):
        ctx.rectangle(0, y, 1080, 28); ctx.fill()
    ctx.restore()

# ---------------- cards ----------------
def card(words, col, icon_fn, w=260, h=220, fsize=54):
    def d(ctx):
        rrect(ctx, -w / 2, -h / 2, w, h, 34); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.stroke()
        ctx.save(); ctx.translate(0, -h / 2 + 72); icon_fn(ctx); ctx.restore()
        fit_text(ctx, words, 0, h / 2 - 30, fsize, w - 36, col)
    return d

WATER = ("water", BLUE, icon_drop)
SOAP = ("soap", PURP, icon_soap)
SCRUB = ("scrub", PINK, icon_scrub)
RINSE = ("rinse", TEAL, icon_rinse)
DRY = ("dry", ORNG, icon_towel)
TOWEL = ("towel", ORNG, icon_towel)
EAT = ("eat", "#E8504A", icon_apple)
PLAY = ("play", BLUE, icon_ball)
NOSE = ("nose", TEAL, icon_tissue)

# ---------------- bathroom ----------------
def bathroom(ctx, T, water=0.0, press=0.0, soap_glow=None, t=0.0, towel_on_rack=True):
    tile_wall(ctx); bath_mat(ctx); towel_rack(ctx)
    if towel_on_rack:
        draw_at(ctx, 870, 800, towel)
    sink(ctx)
    if soap_glow:
        glow(ctx, 715, 1205, 80, "#FFFFFF", t, *soap_glow)
    sp = pulse(t, *soap_glow) if soap_glow else 1.0
    draw_at(ctx, 715, 1260, lambda c: soap_bottle(c, press), sp)

def bath_chars(ctx, T, ra, mo, hop=0.0, bunny_hop=0.0, bunny_wave=None):
    matt(ctx, BMX, GROUND, MS, T, right=ra, mouth=mo, hop=hop)
    bunny(ctx, BBX, GROUND, BBS, T, hop=bunny_hop, wave=bunny_wave)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    background(ctx, T)
    s = sc["scene"]; L = sc["lines"]
    D = sc["dur"]
    mo = mouth_at(sc, t)
    if s == 1:
        title(ctx, "Washing Hands", t, TEAL)
        rising_bubbles(ctx, T, n=12, y0=660, y1=1350)
        pop(ctx, 540, 800 + math.sin(T * 1.4) * 8, kfrom(t, L[1]["start"] + 1.6, 0.6), 1.0,
            lambda c: (c.scale(1.4, 1.4), icon_scrub(c)))
        on = ramp(t, 1.0, 1.5) * (1 - ramp(t, L[1]["start"] + 1.5, L[1]["start"] + 2.0))
        matt(ctx, 380, GROUND, 0.95, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo)
        bk = kfrom(t, L[1]["start"] + 1.0, 0.8)
        if bk > 0:
            ctx.push_group()
            bunny(ctx, 820, GROUND, 0.8, T, wave=(1.2 + 0.3 * math.sin(T * 2 * pi * 0.8)) if t > L[2]["start"] else None)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(bk)
    elif s == 2:
        title(ctx, "Messy Hands", t, "#B0703A")
        tree(ctx, 900, 1330, 0.85)
        garden_bed(ctx, T)
        x, sm = 300, MS
        up = ramp(t, L[0]["start"] + 2.2, L[0]["start"] + 2.9) * (1 - ramp(t, L[2]["start"] + 0.2, L[2]["start"] + 0.9))
        a = 0.25 + (1.3 - 0.25) * up
        hb = hop_at(t, L[1]["start"] + 0.1, 14, 1.4)
        matt(ctx, x, GROUND, sm, T, left=a, right=a, mouth=mo, hop=hb)
        for side in (-1, 1):
            hx, hy = matt_hand(x, sm, T, a, hb, side)
            ctx.save(); ctx.translate(hx, hy); ctx.scale(0.6, 0.6); mud_spots(ctx, 1.0); ctx.restore()
        bunny(ctx, BX, GROUND, BS, T)
        bub(ctx, 330, 860, "wash time!", t, L[1]["start"] + 0.1, L[2]["start"] + 0.2)
        ck = kfrom(t, L[2]["start"] + 0.8, 0.6)
        inset(ctx, ck, lambda c: hands_view(c, T, shinek=1.0), col=TEAL, x=640, y=830, r=150)
    elif s == 3:
        title(ctx, "Wet Hands", t, BLUE)
        wk = ramp(t, L[0]["start"] + 1.0, L[0]["start"] + 1.6)
        bathroom(ctx, T, t=t)
        ra = 0.25 + (WASH - 0.25) * ramp(t, L[0]["start"] + 1.6, L[0]["start"] + 2.4)
        bath_chars(ctx, T, ra, mo)
        stream(ctx, SPOUT_X, 1190, 1300, wk, T)
        hx, hy = matt_hand(BMX, MS, T, WASH)
        splash(ctx, T, hx, hy - 20, ramp(t, L[0]["start"] + 2.4, L[0]["start"] + 2.8))
        ik = kfrom(t, L[2]["start"] - 0.2, 0.6)
        inset(ctx, ik, lambda c: hands_view(c, T, mud=1.0, drops=1.0), col=BLUE)
    elif s == 4:
        title2(ctx, t, "Add Soap", PURP, "Your Turn!", YT, L[2]["start"])
        wait = (lend(sc, 2) + 0.2, D + 1)
        bathroom(ctx, T, soap_glow=wait, t=t)
        bath_chars(ctx, T, 0.25, mo)
        qk = kfrom(t, marks(sc, 2)[1], 0.5)
        if qk > 0:
            ctx.save(); ctx.translate(IX, IY); ps = pulse(t, *wait); ctx.scale(ps, ps)
            bubble(ctx, 0, 0, "?", qk); ctx.restore()
    elif s == 5:
        title(ctx, "Soap!", t, PURP)
        mk = marks(sc, 1)
        press = ramp(t, mk[0] + 0.2, mk[0] + 0.5) * (1 - ramp(t, mk[0] + 0.6, mk[0] + 0.9))
        bathroom(ctx, T, press=press, soap_glow=(0, L[1]["start"]), t=t)
        sparkles(ctx, T, sc["start"] + 0.3, 715, 1190, 90, n=5, life=1.8)
        ra = 0.25 + (WASH - 0.25) * ramp(t, mk[0] - 0.4, mk[0] + 0.3)
        hb = hop_at(t, L[2]["start"] + 0.1, 12, 1.4)
        bath_chars(ctx, T, ra, mo, hop=hb, bunny_hop=hb * 0.8)
        hx, hy = matt_hand(BMX, MS, T, max(0.25, ra), hb)
        dp = ramp(t, mk[0] + 0.6, mk[0] + 1.4)
        if 0 < dp < 1:
            x, y = arc_path(dp, (672, 1124), (hx, hy - 20), 60)
            ellipse(ctx, x, y, 14, 11); fs(ctx, "#E3D2FF", PURP, 3)
        rub = ramp(t, mk[1] - 0.2, mk[1] + 0.4)
        bk = ramp(t, mk[1], L[2]["start"] + 1.5)
        bubbles(ctx, T, hx, hy - 10, 10, bk, spread=45, seed=1.0, size=0.8)
        ik = kfrom(t, mk[1] - 0.3, 0.6)
        inset(ctx, ik, lambda c: hands_view(c, T, rub=rub, mud=1 - bk, bub=bk), col=PURP)
        if t > L[2]["start"]:
            for i in range(6):
                p = ((t - L[2]["start"]) * 0.35 + i / 6) % 1
                one_bubble(ctx, IX - 170 + (i * 67) % 340, IY - 120 - p * 140, 12 + (i % 3) * 6,
                           math.sin(p * pi) * ramp(t, L[2]["start"], L[2]["start"] + 0.5))
    elif s == 6:
        title2(ctx, t, "Scrub, Scrub!", PINK, "Your Turn!", YT, L[1]["start"])
        bathroom(ctx, T, t=t)
        bath_chars(ctx, T, WASH, mo)
        hx, hy = matt_hand(BMX, MS, T, WASH)
        bubbles(ctx, T, hx, hy - 10, 10, 1.0, spread=45, seed=1.0, size=0.8)
        mk = marks(sc, 0)
        parts = ("front", "back", "fingers", "thumbs")
        part, pk = None, 0.0
        for i in range(4):
            a = mk[i] - 0.1; b = mk[i + 1] - 0.1 if i < 3 else lend(sc, 0) + 0.6
            if a <= t < b:
                part = parts[i]; pk = ramp(t, a, a + 0.3) * (1 - ramp(t, b - 0.25, b))
        back = mk[1] - 0.1 <= t < mk[2] - 0.1
        inset(ctx, 1.0, lambda c: hands_view(c, T, rub=1.0, back=back, bub=0.6, part=part, pk=pk), col=PINK)
        wait = (lend(sc, 1) + 0.2, D + 1)
        qk = kfrom(t, marks(sc, 1)[1], 0.5)
        if qk > 0:
            ctx.save(); ctx.translate(250, 760); ps = pulse(t, *wait); ctx.scale(ps, ps)
            bubble(ctx, 0, 0, "1, 2, 3...", qk); ctx.restore()
    elif s == 7:
        title(ctx, "Count to Ten", t, PINK)
        bathroom(ctx, T, t=t)
        hb = hop_at(t, L[1]["start"] + 0.1, 14, 1.4)
        bath_chars(ctx, T, WASH, mo, hop=hb, bunny_hop=hb * 0.8,
                   bunny_wave=(1.3 + 0.2 * math.sin(T * 4)) if hb > 0 else None)
        hx, hy = matt_hand(BMX, MS, T, WASH, hb)
        bubbles(ctx, T, hx, hy - 10, 10, 1.0, spread=45, seed=1.0, size=0.8)
        mk = marks(sc, 0)
        n = sum(1 for m in mk if t >= m - 0.1)
        inset(ctx, 1.0, lambda c: hands_view(c, T, rub=1.0 if t < L[1]["start"] else 0.3, bub=0.6 + 0.04 * n), col=PINK)
        for i, m in enumerate(mk):
            k = kfrom(t, m - 0.1, 0.4)
            if k <= 0: continue
            a = -pi / 2 + i * 2 * pi / 10
            bx, by = IX + math.cos(a) * (IR + 42), IY + math.sin(a) * (IR + 42)
            one_bubble(ctx, bx, by, 26 * k)
            ctx.save(); ctx.translate(bx, by + 10); text(ctx, str(i + 1), 0, 0, 28 * k, PINK); ctx.restore()
        if n > 0:
            cur = n - 1
            k = kfrom(t, mk[cur] - 0.1, 0.35)
            fade = 1 - ramp(t, L[1]["start"] - 0.3, L[1]["start"] + 0.2)
            if fade > 0:
                ctx.push_group()
                ctx.save(); ctx.translate(215, 790); sc2 = 0.7 + 0.3 * k; ctx.scale(sc2, sc2)
                one_bubble(ctx, 0, 0, 95)
                text(ctx, str(n), 0, 42, 120, PINK)
                ctx.restore()
                ctx.pop_group_to_source(); ctx.paint_with_alpha(fade)
        sparkles(ctx, T, sc["start"] + L[1]["start"] + 0.1, IX, IY, 170)
    elif s == 8:
        title2(ctx, t, "Rinse", TEAL, "Dry", ORNG, L[2]["start"])
        towel_k = ramp(t, L[2]["start"] + 0.4, L[2]["start"] + 1.6)
        back_k = ramp(t, L[3]["start"] + 0.2, L[3]["start"] + 1.2)
        moving = towel_k > 0 and back_k < 1
        bathroom(ctx, T, t=t, towel_on_rack=not moving)
        wk = ramp(t, L[0]["start"] + 0.4, L[0]["start"] + 1.0) * (1 - ramp(t, L[2]["start"] - 0.2, L[2]["start"] + 0.3))
        ra = WASH if t < L[2]["start"] + 0.3 else WASH - (WASH - 0.25) * ramp(t, L[2]["start"] + 0.3, L[2]["start"] + 1.0)
        hb = hop_at(t, L[3]["start"] + 0.1, 14, 1.4)
        bath_chars(ctx, T, ra, mo, hop=hb, bunny_hop=hb * 0.8,
                   bunny_wave=(1.3 + 0.2 * math.sin(T * 4)) if hb > 0 else None)
        stream(ctx, SPOUT_X, 1190, 1300, wk, T)
        hx, hy = matt_hand(BMX, MS, T, ra, hb)
        bk = 1 - ramp(t, L[0]["start"] + 1.0, L[1]["start"] + 0.6)
        bubbles(ctx, T, hx, hy - 10, 10, 1.0, spread=45, seed=1.0, size=0.8, a=bk)
        drops = wk
        shinek = ramp(t, L[3]["start"], L[3]["start"] + 0.5)
        inset(ctx, 1.0, lambda c: hands_view(c, T, rub=0.5 * (1 - shinek), bub=bk, drops=drops, shinek=shinek), col=TEAL)
        if L[1]["start"] - 0.2 < t < L[2]["start"] + 0.5:
            for i in range(7):
                p = ((t - L[1]["start"] + 0.2) * 0.4 + i / 7) % 1
                one_bubble(ctx, IX - 180 + (i * 61) % 360, IY - 100 - p * 160, 12 + (i % 3) * 6,
                           math.sin(p * pi) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.5)))
        if moving:
            pat = math.sin(T * 2 * pi * 1.2) * 18 * ramp(t, L[2]["start"] + 1.6, L[2]["start"] + 1.9)
            if back_k <= 0:
                x, y = arc_path(towel_k, (870, 800), (IX + pat, IY - 90), 40)
            else:
                x, y = arc_path(back_k, (IX, IY - 90), (870, 800), 40)
            draw_at(ctx, x, y, towel, 0.85)
        sparkles(ctx, T, sc["start"] + L[3]["start"] + 0.1, IX, IY, 170)
    elif s in (9, 10):
        rug(ctx, "#E6F2D6")
        tree(ctx, 900, 1250, 0.7)
        stool_bowl(ctx)
        if s == 9:
            title2(ctx, t, "Bunny's Turn", "#D9558E", "Your Turn!", YT, L[2]["start"])
            mk = marks(sc, 2)
            wait = (lend(sc, 2) + 0.2, D + 1)
            for i, (x, c) in enumerate(((320, WATER), (720, TOWEL))):
                ps = 1 + (pulse(t, *wait) - 1) * (1 if i == 0 else -1)
                pop(ctx, x, 800 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i + 1] - 0.1, 0.5), ps, card(*c))
            qk = kfrom(t, mk[0], 0.5)
            if qk > 0:
                ctx.save(); ctx.translate(520, 1060); ps = pulse(t, *wait); ctx.scale(ps, ps)
                bubble(ctx, 0, 0, "?", qk); ctx.restore()
            matt(ctx, MX, GROUND, MS, T, mouth=mo)
            bunny(ctx, BX, GROUND, BS, T, wave=(1.2 + 0.25 * math.sin(T * 2 * pi * 0.8)) if t < L[0]["start"] + 2.2 and t > L[0]["start"] + 0.2 else None)
        else:
            title(ctx, "Water First!", t, BLUE)
            mk = marks(sc, 0)
            for i, c in enumerate((WATER, SOAP, SCRUB, RINSE, DRY)):
                x = 140 + i * 175
                on = (mk[i] - 0.1, mk[i + 1] - 0.1) if i < 4 else (mk[4] - 0.1, lend(sc, 0) + 0.5)
                ps = pulse(t, *on) if on[0] <= t < on[1] else 1.0
                pop(ctx, x, 800 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i] - 0.1, 0.5), 0.62 * ps, card(*c, w=250, h=270, fsize=60))
            hb_b = hop_at(t, L[1]["start"] + 0.2, 18, 1.8)
            hb_m = hop_at(t, L[2]["start"] + 0.1, 18, 1.4)
            wv = ramp(t, L[2]["start"], L[2]["start"] + 0.4)
            matt(ctx, MX, GROUND, MS, T, right=0.25 + 2.2 * wv, mouth=mo, hop=hb_m)
            bunny(ctx, BX, GROUND, BS, T, hop=hb_b + hb_m * 0.8, wave=(1.3 + 0.2 * math.sin(T * 4)) if (hb_b > 0 or hb_m > 0) else None)
            sparkles(ctx, T, sc["start"] + L[1]["start"] + 0.2, BX, 1180, 120)
            floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.2, 540, 1150, n=5)
    elif s == 11:
        title(ctx, "When Do We Wash?", t, TEAL)
        tree(ctx, 900, 1300, 0.8)
        blanket(ctx)
        mk = marks(sc, 1)
        for i, (x, c) in enumerate(((210, EAT), (480, PLAY), (750, NOSE))):
            on = (mk[i] - 0.1, mk[i + 1] - 0.1) if i < 2 else (mk[2] - 0.1, lend(sc, 1) + 0.5)
            ps = pulse(t, *on) if on[0] <= t < on[1] else 1.0
            pop(ctx, x, 790 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i] - 0.1, 0.5), 0.92 * ps, card(*c, w=240, h=220))
        qk = kfrom(t, L[0]["start"] + 0.3, 0.5) * (1 - ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.2))
        if qk > 0:
            ctx.save(); ctx.translate(480, 790); bubble(ctx, 0, 0, "When?", qk); ctx.restore()
        hb = hop_at(t, L[2]["start"] + 0.1, 16, 1.4)
        matt(ctx, MX, GROUND, MS, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mo, hop=hb)
        bunny(ctx, BX, GROUND, BS, T, hop=hb * 0.8)
        sparkles(ctx, T, sc["start"] + L[2]["start"] + 0.2, MX + 140, 1050, 110)
    elif s == 12:
        title(ctx, "Let's Remember!", t, TEAL)
        rising_bubbles(ctx, T, n=10, y0=700, y1=1350, a=0.6)
        mk = marks(sc, 0)
        pos = ((200, 740), (450, 740), (700, 740), (325, 965), (575, 965))
        for i, c in enumerate((WATER, SOAP, SCRUB, RINSE, DRY)):
            x, y = pos[i]
            pop(ctx, x, y + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i + 1] - 0.1, 0.5), 0.8, card(*c, w=250, h=230))
        hm = hop_at(t, L[2]["start"] + 0.1, 16, L[2]["dur"])
        matt(ctx, 180, GROUND, 0.7, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mo, hop=hm)
        bunny(ctx, 830, GROUND, 0.65, T, hop=hm * 0.9)
        floating_hearts(ctx, T, sc["start"] + L[1]["start"] + 0.3, 540, 1250, n=5)
    elif s == 13:
        title(ctx, "See You Next Time!", t, "#F08A3C")
        rising_bubbles(ctx, T, n=12, y0=660, y1=1300)
        for i in range(6):
            p = ((T * 0.12 + i / 6) % 1)
            x = 120 + (i * 151) % 800 + math.sin(T + i) * 20
            y = 680 + p * 560
            star(ctx, x, y, 22, T * 0.4 + i); ctx.set_source_rgba(*hexc(("#FFD45A", "#FFB3C6")[i % 2], 0.85 * math.sin(p * pi))); ctx.fill()
        on = ramp(t, 0.2, 0.7)
        matt(ctx, 430, GROUND, 1.0, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mo)
        bunny(ctx, 800, GROUND, 0.85, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
    caption(ctx, sc, t)
