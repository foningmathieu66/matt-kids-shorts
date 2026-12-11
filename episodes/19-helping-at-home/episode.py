"""Episode 19: Helping at Home with Matt — an original helping chant with actions, in a sunny living room."""
from lib import *

TITLE = "Helping at Home with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format: an original rhythmic chant with actions to copy. In a sunny living
# room, Matt and Bunny do four little jobs: water the plants, match the socks,
# feed the fish and sweep the floor. Each job fills a gold star on the helper
# chart on the wall. The chorus "Helping hands, helping hands, clap, clap, clap!"
# comes back with claps. "Your turn" moments: wiggle your fingers like rain,
# find the matching sock, and sway side to side like a broom.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we help at home.|Helping is fun!"),
    (1, N, "And here comes Bunny,|ready to help too!"),
    (2, N, "Big or small,|we can all be helpers."),
    (2, M, "Let's learn a helping chant!|Clap with me!"),
    (2, N, "Helping hands,|helping hands,|clap,|clap,|clap!"),
    (3, N, "Job one.|Water the plants."),
    (3, M, "Pour,|pour!|Grow, little plant!"),
    (3, N, "Your turn!|Wiggle your fingers,|like gentle rain."),
    (4, N, "Drip,|drop,|drip,|drop.|Great job!"),
    (4, M, "Look!|A new flower!"),
    (4, N, "Helping hands,|helping hands,|clap,|clap,|clap!"),
    (5, N, "Job two.|Match the socks."),
    (5, M, "This sock has blue stripes.|Where is its friend?"),
    (5, N, "Your turn!|Which sock is the match?"),
    (6, N, "Let's see.|This one!|Blue stripes!|Great job!"),
    (6, M, "Two socks make a pair!|Into the basket they go."),
    (7, N, "Job three.|Feed the fish."),
    (7, M, "Just a little sprinkle.|Sprinkle,|sprinkle!"),
    (7, N, "Not too much.|Now the fish is happy!"),
    (8, N, "Job four.|Sweep the floor."),
    (8, M, "Swish,|swoosh,|side to side!"),
    (8, N, "Your turn!|Sway side to side,|like a broom."),
    (9, N, "Swish,|swoosh,|swish,|swoosh.|Great job!"),
    (9, M, "The floor is clean and shiny!"),
    (10, N, "Now, all together!"),
    (10, M, "Pour the water,|match the socks,|feed the fish,|sweep, sweep, sweep!"),
    (10, N, "Helping hands,|helping hands,|I can help at home!"),
    (11, N, "Let's remember!"),
    (11, N, "Water the plants,|match the socks,|feed the fish,|and sweep the floor!"),
    (11, M, "Helping makes everyone happy!"),
    (12, N, "Thank you for helping, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Helping at Home!", hook="Let's help!", fun="Helping is fun!", chart="Helpers",
    helpers_t="We Can Help!", chant_t="Helping Chant!", big="Big or small!", all="We all help!",
    clapwith="Clap with me!", hands="Helping hands!", claps="Clap, clap, clap!",
    job_t=["Water the Plants", "Match the Socks", "Feed the Fish", "Sweep the Floor"],
    words=["water", "socks", "fish", "sweep"],
    pour="Pour, pour!", grow="Grow, little plant!", yourturn="Your Turn!", wiggle="Wiggle your fingers!",
    drip="Drip, drop!", great="Great job!", flower="A new flower!",
    stripes="Blue stripes!", friend="Where is its friend?", which="Which sock matches?",
    thisone="This one!", pair="A pair!", basket="Into the basket!",
    sprinkle="Sprinkle, sprinkle!", little="A little sprinkle", toomuch="Not too much!", happyfish="Happy fish!",
    swish="Swish, swoosh!", side="Side to side!", sway="Sway side to side!", clean="Clean and shiny!",
    together="All together!", athome="I can help at home!",
    rem_t="Let's Remember!", happy="Everyone is happy!", thanks="Thank you, helpers!", bye_t="Bye-Bye, Friends!",
)

COL = ["#3FA34D", "#3D8BD9", "#F28A2E", "#8E6BD1"]     # one color per job
TCOL = ["#2E8A3B", "#2F78C4", "#E0742A", "#7A55C2"]
PINK, GREEN, YT, NAVY, ORNG, TEAL = "#D9467A", "#3FA34D", "#D9517C", "#4B4F9C", "#E0742A", "#1F9688"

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

def pill(ctx, x, y, w, col, k, size=58):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def pills(ctx, t, items, y=None, size=58):
    """items: (label, color, t_in, t_out) shown one after another in the same spot."""
    y = PILL_Y if y is None else y
    for lab, col, a, b in items:
        pill(ctx, PILL_X, y, lab, col, kfrom(t, a, 0.4) * (1 - ramp(t, b - 0.25, b)), size)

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

def clap_pose(t, ms, d=0.4):
    """Arm angle for clapping up high on the given beats."""
    return 2.55 + 0.45 * beat(t, ms, d)

# ---------------- layout ----------------
MX, MS = 160, 0.7
BX, BS = 905, 0.52
CX, CY = 530, 880                  # main stage for the props
PILL_X, PILL_Y = 575, 1170
CHART_X, CHART_Y, CHART_W, CHART_H = 795, 650, 160, 470
OX = [370, 545, 720]
ROW_Y = [CHART_Y + 112 + i * 92 for i in range(4)]

def mattw(ctx, T, t, mo, x=None, s=None, ground=GROUND, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, ground, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

# ---------------- the sunny living room ----------------
LEAVES = [(-80, -30, 0.4, "#A9C46A"), (-35, -14, -0.5, "#C98B55"), (15, -30, 0.9, "#E0A872"), (55, -10, -0.2, "#A9C46A"),
          (-55, 2, 1.3, "#C98B55"), (85, -28, 0.3, "#E0A872"), (-10, -44, -1.0, "#C9A56A"), (30, 4, 0.6, "#C98B55")]
PILE_X, PILE_Y = 545, 1452
PAN_X, PAN_Y = 720, 1462

def window(ctx, T):
    wx, wy, ww, wh = 60, 640, 280, 320
    rrect(ctx, wx, wy, ww, wh, 30)
    sg = cairo.LinearGradient(0, wy, 0, wy + wh)
    sg.add_color_stop_rgb(0, *hexc("#8FD0F7")[:3]); sg.add_color_stop_rgb(1, *hexc("#D8F1FF")[:3])
    ctx.set_source(sg); ctx.fill()
    ctx.save(); rrect(ctx, wx, wy, ww, wh, 30); ctx.clip()
    x = (T * 6) % 420 - 120
    ctx.set_source_rgba(1, 1, 1, 0.95)
    for dx, dy, r in ((0, 0, 26), (26, -12, 32), (56, 0, 26)):
        ctx.new_path(); ctx.arc(wx + x + dx, 715 + dy, r, 0, 2 * pi); ctx.fill()
    # a round green tree and a hill outside
    ctx.new_path(); ctx.move_to(wx, 900); ctx.curve_to(140, 860, 240, 870, wx + ww, 890); ctx.line_to(wx + ww, wy + wh); ctx.line_to(wx, wy + wh); ctx.close_path()
    ctx.set_source_rgba(*hexc("#9ED68E")); ctx.fill()
    ctx.new_path(); ctx.rectangle(244, 820, 16, 70); ctx.set_source_rgba(*hexc("#A27A55")); ctx.fill()
    for dx, dy, r in ((0, 0, 44), (-30, 20, 34), (30, 20, 34)):
        ctx.new_path(); ctx.arc(252 + dx, 800 + dy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#5FBF6A")); ctx.fill()
    ctx.restore()
    rrect(ctx, wx, wy, ww, wh, 30); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(14); ctx.stroke()
    ctx.new_path(); ctx.move_to(wx + ww / 2, wy); ctx.line_to(wx + ww / 2, wy + wh); ctx.set_line_width(8); ctx.stroke()
    ctx.new_path(); ctx.move_to(wx, wy + wh / 2); ctx.line_to(wx + ww, wy + wh / 2); ctx.stroke()
    # sunny yellow curtains
    for x0, s_ in ((wx - 26, 1), (wx + ww + 26, -1)):
        ctx.new_path(); ctx.move_to(x0, wy - 36); ctx.line_to(x0 + s_ * 64, wy - 36)
        ctx.curve_to(x0 + s_ * 36, wy + 130, x0 + s_ * 74, wy + 250, x0 + s_ * 46, wy + wh + 36)
        ctx.line_to(x0, wy + wh + 36); ctx.close_path(); fs(ctx, "#FFE07A", "#C9A22E", 4)
    rrect(ctx, wx - 46, wy - 50, ww + 92, 18, 9); fs(ctx, "#C98B55")
    # sunbeam on the wall
    ctx.new_path(); ctx.move_to(wx + ww, wy + 20); ctx.line_to(wx + ww + 260, wy + 300); ctx.line_to(wx + ww + 200, wy + 420); ctx.line_to(wx + ww, wy + wh - 10); ctx.close_path()
    ctx.set_source_rgba(*hexc("#FFF6C8", 0.35)); ctx.fill()

def helper_chart(ctx, ks, T, hi=-1, alpha=1.0, glow_all=0.0):
    if alpha <= 0: return
    ctx.push_group()
    x, y, w, h = CHART_X, CHART_Y, CHART_W, CHART_H
    rrect(ctx, x + 6, y + 8, w, h, 24); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.fill()
    rrect(ctx, x, y, w, h, 24); fs(ctx, "#FFFBF0", "#C98B55", 6)
    ctx.save(); rrect(ctx, x, y, w, h, 24); ctx.clip()
    ctx.new_path(); ctx.rectangle(x, y, w, 64); ctx.set_source_rgba(*hexc(ORNG)); ctx.fill(); ctx.restore()
    fit_text(ctx, TXT["chart"], x + w / 2, y + 45, 38, w - 24, "#FFFFFF")
    for px in (x + 22, x + w - 22):
        ctx.new_path(); ctx.arc(px, y + 14, 8, 0, 2 * pi); fs(ctx, "#E8504A", "#9C3A35", 2)
    for i in range(4):
        cy = ROW_Y[i]; k = ks[i]
        ctx.new_path(); ctx.arc(x + 45, cy, 34, 0, 2 * pi); ctx.set_source_rgba(*hexc(COL[i], 0.18)); ctx.fill()
        draw_at(ctx, x + 45, cy, lambda c, i=i: ICONS[i](c, T), 0.2)
        g = glow_all + (0.6 + 0.3 * math.sin(T * 6) if i == hi and k > 0 else 0)
        if g > 0: glow(ctx, x + 118, cy, 46, min(1, g), T)
        ctx.new_path(); ctx.arc(x + 118, cy, 28, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc("#C9B8A6")); ctx.set_line_width(4); ctx.set_dash([8, 7]); ctx.stroke(); ctx.set_dash([])
        if k > 0:
            star(ctx, x + 118, cy, 32 * (0.5 + 0.5 * ease_out(k)), 0.1 * math.sin(T * 2 + i)); fs(ctx, "#FFD45A", "#C99A10", 3)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

def room(ctx, T, dust=0.0, shine=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc("#FFE9CF")[:3]); g.add_color_stop_rgb(1, *hexc("#FFD7B5")[:3])
    ctx.set_source(g); ctx.rectangle(0, 0, W, 1400); ctx.fill()
    # soft wallpaper stripes
    for x in range(30, W, 90):
        ctx.new_path(); ctx.rectangle(x, 0, 28, 1400); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.fill()
    window(ctx, T)
    # skirting board and wooden floor
    ctx.new_path(); ctx.rectangle(0, 1390, W, 22); ctx.set_source_rgba(*hexc("#FFFFFF", 0.85)); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1412, W, H - 1412); ctx.set_source_rgba(*hexc("#E6BE8A")); ctx.fill()
    rows_ = (1412, 1490, 1590, 1710, 1840)
    for i in range(4):
        y0, y1 = rows_[i], rows_[i + 1]
        ctx.new_path(); ctx.rectangle(0, y1, W, 5); ctx.set_source_rgba(*hexc("#D1A56E")); ctx.fill()
        for x in range((i * 170) % 340, W, 340):
            ctx.new_path(); ctx.rectangle(x, y0, 5, y1 - y0); ctx.set_source_rgba(*hexc("#D1A56E", 0.7)); ctx.fill()
    # round rug
    ellipse(ctx, 540, 1640, 430, 90); ctx.set_source_rgba(*hexc("#F6B8C6")); ctx.fill()
    ellipse(ctx, 540, 1640, 360, 68); ctx.set_source_rgba(*hexc("#FBD5DE")); ctx.fill()
    # teal sofa behind Bunny
    rrect(ctx, 770, 1190, 330, 150, 50); fs(ctx, "#5FB7C9", "#3B8796")
    rrect(ctx, 750, 1300, 370, 120, 40); fs(ctx, "#6CC3D4", "#3B8796")
    for cx_ in (830, 1000):
        rrect(ctx, cx_ - 60, 1230, 120, 90, 30); fs(ctx, "#FFE07A" if cx_ < 900 else "#F6B8C6", "#B89A5A", 4)
    rrect(ctx, 735, 1270, 60, 150, 28); fs(ctx, "#5FB7C9", "#3B8796")
    # floor shine after sweeping
    if shine > 0:
        for i, (x, y) in enumerate(((380, 1460), (560, 1500), (700, 1450), (470, 1550), (640, 1560))):
            k = 0.5 + 0.5 * math.sin(T * 5 + i * 1.3)
            star(ctx, x, y, (14 + 8 * k) * shine, 0.2); ctx.set_source_rgba(1, 1, 1, 0.85 * shine * k); ctx.fill()

def dust_pile(ctx, T, gone):
    """Little leaves and crumbs on the floor; 'gone' 0..1 is how much has been swept up."""
    n = len(LEAVES)
    for i, (dx, dy, r, col) in enumerate(LEAVES):
        p = gone * n - i                       # each leaf flies to the dustpan in turn
        if p >= 1: continue
        f = ease(max(0.0, p))
        x = lerp(PILE_X + dx, PAN_X, f); y = lerp(PILE_Y + dy, PAN_Y - 20, f) - math.sin(f * pi) * 90
        ellipse(ctx, x, y, 24 * (1 - 0.4 * f), 13 * (1 - 0.4 * f), r + f * 4); fs(ctx, col, "#8A6A45", 2)

def dustpan(ctx, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(PAN_X, PAN_Y); s = 0.6 + 0.4 * ease_out(k); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-60, -40); ctx.line_to(60, -40); ctx.line_to(70, 10); ctx.line_to(-70, 10); ctx.close_path(); fs(ctx, "#3D8BD9", "#2A5F9A", 4)
    rrect(ctx, 50, -60, 80, 18, 9); fs(ctx, "#3D8BD9", "#2A5F9A", 4)
    ctx.restore()

# ---------------- props (centre at 0,0) ----------------
def watering_can(c, T=0.0):
    rrect(c, -90, -60, 180, 130, 34); fs(c, "#5CC26B", "#2E7A3A", 5)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.arc(25, -60, 58, pi, 2 * pi); c.set_source_rgba(*hexc("#2E7A3A", 0.6)); c.set_line_width(24); c.stroke()
    c.new_path(); c.arc(25, -60, 58, pi, 2 * pi); c.set_source_rgba(*hexc("#5CC26B")); c.set_line_width(16); c.stroke()
    c.new_path(); c.move_to(-82, 10); c.line_to(-180, -66); c.line_to(-166, -84); c.line_to(-82, -34); c.close_path(); fs(c, "#5CC26B", "#2E7A3A", 4)
    ellipse(c, -178, -80, 14, 22, -0.9); fs(c, "#FFD23F", "#C99A10", 3)
    heart(c, 5, 5, 26); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
SPOUT = (-190, -86)

def spout_tip(x, y, s, rot):
    sx, sy = SPOUT
    return x + s * (sx * math.cos(rot) - sy * math.sin(rot)), y + s * (sx * math.sin(rot) + sy * math.cos(rot))

def plant_pot(c, T=0.0, grow=0.0, bloom=0.0):
    hgt = 70 + 80 * grow
    sway = 0.04 * math.sin(T * 1.6)
    c.save(); c.rotate(sway)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, 0); c.curve_to(-8, -hgt * 0.4, 8, -hgt * 0.7, 0, -hgt)
    c.set_source_rgba(*hexc("#3D8A45")); c.set_line_width(12); c.stroke()
    for side, yy in ((-1, 0.35), (1, 0.6)):
        ellipse(c, side * 34, -hgt * yy, 32, 14, side * -0.5); fs(c, "#5FBF6A", "#3D8A45", 3)
    if bloom > 0.02:
        b = ease_out(bloom)
        for i in range(6):
            a = i * pi / 3 + 0.3
            ellipse(c, 30 * b * math.cos(a), -hgt + 30 * b * math.sin(a), 24 * b, 16 * b, a); fs(c, "#FF8FA8", "#D9467A", 3)
        c.new_path(); c.arc(0, -hgt, 18 * (0.5 + 0.5 * b), 0, 2 * pi); fs(c, "#FFD23F", "#C99A10", 3)
    else:
        ellipse(c, 0, -hgt - 8, 14, 20); fs(c, "#7ACB6E", "#3D8A45", 3)
        ellipse(c, 0, -hgt - 22, 8, 9); c.set_source_rgba(*hexc("#FF8FA8")); c.fill()
    c.restore()
    c.new_path(); c.move_to(-66, 8); c.line_to(66, 8); c.line_to(52, 110); c.line_to(-52, 110); c.close_path(); fs(c, "#E08A5C", "#9C4E2E", 4)
    rrect(c, -78, -12, 156, 30, 12); fs(c, "#E89A6C", "#9C4E2E", 4)
    ellipse(c, 0, -10, 62, 8); c.set_source_rgba(*hexc("#7A5236")); c.fill()

def drops(ctx, x0, y0, x1, y1, t, t_on, t_off, n=7, col="#6FC3F0"):
    """A stream of water drops from (x0,y0) to (x1,y1) between t_on and t_off."""
    if t < t_on or t > t_off + 0.8: return
    for i in range(n):
        ph = ((t - t_on) * 1.6 + i / n) % 1.0
        born = t - ph / 1.6
        if born < t_on or born > t_off: continue
        x = lerp(x0, x1, ph) + math.sin(i * 2.1) * 12 * ph; y = lerp(y0, y1, ph) + 60 * ph * ph
        ctx.save(); ctx.translate(x, y)
        ctx.new_path(); ctx.move_to(0, -14); ctx.curve_to(8, -2, 10, 6, 0, 10); ctx.curve_to(-10, 6, -8, -2, 0, -14); ctx.close_path()
        ctx.set_source_rgba(*hexc(col, 0.9 * (1 - 0.3 * ph))); ctx.fill(); ctx.restore()

def cloud(c, T=0.0):
    c.set_source_rgba(1, 1, 1, 1)
    for dx, dy, r in ((-60, 10, 44), (-10, -18, 58), (50, 6, 46), (0, 20, 48)):
        c.new_path(); c.arc(dx, dy, r, 0, 2 * pi); c.set_source_rgba(*hexc("#9FC4E0", 0.6)); c.set_line_width(8); c.stroke_preserve()
    for dx, dy, r in ((-60, 10, 44), (-10, -18, 58), (50, 6, 46), (0, 20, 48)):
        c.new_path(); c.arc(dx, dy, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()

SOCKS = [("#E8504A", "dots"), ("#3D8BD9", "stripes"), ("#FFD23F", "plain")]
def sock_path(c):
    c.new_path(); c.move_to(-75, -100); c.line_to(5, -100); c.line_to(5, 20)
    c.curve_to(5, 20, 75, 12, 75, 58); c.curve_to(75, 96, 35, 100, -5, 100); c.line_to(-40, 100)
    c.curve_to(-80, 100, -75, 66, -75, 46); c.close_path()

def sock(c, col="#3D8BD9", pat="stripes", T=0.0):
    sock_path(c); c.set_source_rgba(*hexc(col)); c.fill()
    c.save(); sock_path(c); c.clip()
    if pat == "stripes":
        for y in (-55, -15, 25, 65):
            c.new_path(); c.rectangle(-90, y, 180, 18); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    elif pat == "dots":
        for x, y in ((-50, -50), (-15, -20), (-55, 10), (-20, 45), (20, 70), (50, 50), (-40, 80)):
            c.new_path(); c.arc(x, y, 10, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    c.new_path(); c.rectangle(-90, -100, 120, 26); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    ellipse(c, 52, 66, 32, 34); c.set_source_rgba(1, 1, 1, 0.25); c.fill()
    c.restore()
    sock_path(c); c.set_source_rgba(*hexc("#3A3348", 0.45)); c.set_line_width(5); c.stroke()

def basket_back(c):
    ellipse(c, 0, -10, 160, 34); fs(c, "#B9834F", "#8A5A2E", 4)
    ellipse(c, 0, -6, 140, 24); c.set_source_rgba(*hexc("#7A5236")); c.fill()

def basket_front(c):
    c.new_path(); c.move_to(-160, -10); c.curve_to(-160, 30, -150, 130, -120, 140); c.line_to(120, 140)
    c.curve_to(150, 130, 160, 30, 160, -10); c.curve_to(120, 24, -120, 24, -160, -10); c.close_path(); fs(c, "#E0A872", "#8A5A2E", 5)
    c.save(); c.new_path(); c.move_to(-160, -10); c.curve_to(-160, 30, -150, 130, -120, 140); c.line_to(120, 140)
    c.curve_to(150, 130, 160, 30, 160, -10); c.curve_to(120, 24, -120, 24, -160, -10); c.close_path(); c.clip()
    c.set_source_rgba(*hexc("#B9834F", 0.6)); c.set_line_width(4)
    for y in (40, 75, 110):
        c.new_path(); c.move_to(-170, y); c.line_to(170, y); c.stroke()
    for x in range(-140, 160, 40):
        c.new_path(); c.move_to(x, 0); c.line_to(x, 150); c.stroke()
    c.restore()

def fish_bowl(c, T=0.0, speed=1.0, happy=0.0):
    R = 170
    c.new_path(); c.arc(0, 0, R, 0, 2 * pi); c.set_source_rgba(*hexc("#DDF3FF", 0.85)); c.fill()
    c.save(); c.new_path(); c.arc(0, 0, R - 4, 0, 2 * pi); c.clip()
    c.new_path(); c.rectangle(-R, -R + 52, 2 * R, 2 * R); c.set_source_rgba(*hexc("#9FD8FF", 0.85)); c.fill()
    c.new_path(); c.rectangle(-R, R - 60, 2 * R, 60); c.set_source_rgba(*hexc("#F3DFA2")); c.fill()
    for i, (x, col) in enumerate(((-90, "#F6B8C6"), (-40, "#B7A6F2"), (30, "#FFFFFF"), (85, "#9FD8FF"), (120, "#F6B8C6"))):
        c.new_path(); c.arc(x, R - 58, 13, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill()
    for x in (-110, 100):
        c.new_path(); c.move_to(x, R - 50)
        for j in range(5):
            c.line_to(x + 14 * math.sin(T * 2 + j + x), R - 50 - j * 26)
        c.set_source_rgba(*hexc("#5FBF6A")); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    # the fish
    ph = T * 0.9 * speed
    fx = 75 * math.sin(ph); fy = 10 * math.sin(ph * 2.1) + 10
    d = 1 if math.cos(ph) >= 0 else -1
    c.save(); c.translate(fx, fy); c.scale(d, 1)
    wag = 0.25 * math.sin(T * 8 * speed)
    c.save(); c.translate(-40, 0); c.rotate(wag)
    c.new_path(); c.move_to(4, 0); c.line_to(-34, -26); c.line_to(-26, 0); c.line_to(-34, 26); c.close_path(); fs(c, "#FFB35C", "#C9651E", 3)
    c.restore()
    ellipse(c, 0, 0, 50, 34); fs(c, "#F28A2E", "#C9651E", 4)
    ellipse(c, -6, 6, 16, 9, -0.4); c.set_source_rgba(*hexc("#FFB35C")); c.fill()
    c.new_path(); c.arc(24, -8, 7, 0, 2 * pi); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
    c.new_path(); c.arc(22, -10, 2.5, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
    c.new_path(); c.arc(32, 6, 8, pi * 0.15, pi * 0.85); c.set_source_rgba(*hexc("#8A3B1E")); c.set_line_width(3.5); c.stroke()
    c.restore()
    for i in range(4):
        p = ((T * 0.5 * speed) + i / 4) % 1.0
        c.new_path(); c.arc(fx + d * 50 + 10 * math.sin(p * 8 + i), fy - 20 - p * 170, 6 + 3 * (i % 2), 0, 2 * pi)
        c.set_source_rgba(1, 1, 1, 0.7 * (1 - p)); c.set_line_width(3); c.stroke()
    if happy > 0:
        for i in range(3):
            p = ((T * 0.6) + i / 3) % 1.0
            heart(c, fx + 20 * (i - 1), fy - 50 - p * 90, 12); c.set_source_rgba(*hexc("#FF8FA8", 0.9 * happy * math.sin(p * pi))); c.fill()
    c.restore()
    c.new_path(); c.arc(0, 0, R, 0, 2 * pi); c.set_source_rgba(*hexc("#7FB8D9")); c.set_line_width(7); c.stroke()
    ellipse(c, 0, -R + 22, 112, 20); c.set_source_rgba(*hexc("#7FB8D9")); c.set_line_width(6); c.stroke()
    c.new_path(); c.arc(0, 0, R - 26, pi * 1.08, pi * 1.32); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def food_jar(c, T=0.0):
    rrect(c, -34, -44, 68, 92, 16); fs(c, "#FFF3B0", "#B89A5A", 4)
    rrect(c, -40, -62, 80, 26, 10); fs(c, "#F28A2E", "#A8521E", 4)
    for x, y in ((-12, 0), (10, 14), (-6, 24), (14, -10)):
        c.new_path(); c.rectangle(x, y, 8, 8); c.set_source_rgba(*hexc("#E0A040")); c.fill()

def flakes(ctx, x, y, t, ms, surf):
    for j, m in enumerate(ms):
        if t < m: continue
        for i in range(6):
            tt = t - m - i * 0.05
            if tt < 0: continue
            fall = min(tt * 360, surf - y)
            sink = max(0.0, tt - (surf - y) / 360) * 22
            a = 1 - ramp(tt, 2.4, 3.2)
            if a <= 0: continue
            xx = x + (i - 2.5) * 12 + j * 14 + math.sin(tt * 3 + i) * 6
            ctx.new_path(); ctx.rectangle(xx, y + fall + sink, 9, 9); ctx.set_source_rgba(*hexc(("#E0A040", "#F28A2E", "#C98B55")[i % 3], a)); ctx.fill()

def broom(c, T=0.0):
    rrect(c, -9, 0, 18, 330, 9); fs(c, "#C98B55", "#8A5A2E", 3)
    c.new_path(); c.move_to(-42, 340); c.line_to(42, 340); c.line_to(72, 452); c.line_to(-72, 452); c.close_path(); fs(c, "#F4C95D", "#B8902A", 4)
    c.set_source_rgba(*hexc("#C9A22E", 0.7)); c.set_line_width(3)
    for i in range(-4, 5):
        c.new_path(); c.move_to(i * 9, 350); c.line_to(i * 15, 446); c.stroke()
    rrect(c, -46, 318, 92, 30, 10); fs(c, "#E8504A", "#9C3A35", 3)

def hands_icon(c, T=0.0, close=0.0):
    """Two friendly open hands with a heart between them."""
    for side, cuff in ((-1, "#2BB3A3"), (1, "#F6B8C6")):
        c.save(); c.translate(side * (95 - 45 * close), 10); c.rotate(side * (0.28 - 0.2 * close))
        rrect(c, -50, 70, 100, 50, 20); fs(c, cuff, "#4A3B35", 4)
        rrect(c, -46, -80, 92, 160, 44); fs(c, "#F2C29A", "#B07A55", 4)
        ellipse(c, -side * 52, 10, 20, 44, -side * 0.5); fs(c, "#F2C29A", "#B07A55", 4)
        for fx in (-24, 0, 24):
            c.new_path(); c.move_to(fx, -78); c.line_to(fx, -40); c.set_source_rgba(*hexc("#B07A55", 0.5)); c.set_line_width(4); c.stroke()
        c.restore()
    p = 1 + 0.06 * math.sin(T * 4)
    c.save(); c.translate(0, -120); c.scale(p, p); heart(c, 0, 0, 44); fs(c, "#FF8FA8", "#D9467A", 4); c.restore()

def can_icon(c, T=0.0):
    c.save(); c.translate(40, 30); c.scale(0.75, 0.75); watering_can(c, T); c.restore()
    c.save(); c.translate(-80, 30); c.scale(0.55, 0.55); plant_pot(c, T, 0.6, 1.0); c.restore()

def socks_icon(c, T=0.0):
    c.save(); c.translate(-40, 0); c.scale(0.95, 0.95); sock(c, "#3D8BD9", "stripes"); c.restore()
    c.save(); c.translate(45, 10); c.scale(0.95, 0.95); sock(c, "#3D8BD9", "stripes"); c.restore()

def fish_icon(c, T=0.0):
    c.save(); c.scale(0.68, 0.68); fish_bowl(c, T); c.restore()

def broom_icon(c, T=0.0):
    c.save(); c.translate(20, -120); c.rotate(-0.35); c.scale(0.55, 0.55); broom(c, T); c.restore()
    for i, (dx, dy, r, col) in enumerate(LEAVES[:4]):
        ellipse(c, -60 + dx * 0.7, 105 + dy * 0.5, 14, 8, r); c.set_source_rgba(*hexc(col)); c.fill()

ICONS = [can_icon, socks_icon, fish_icon, broom_icon]

def job_card(c, i, T, w=260, h=250, hi=0.0):
    rrect(c, -w / 2, -h / 2, w, h, 32); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(COL[i])); c.set_line_width(8); c.stroke()
    c.save(); rrect(c, -w / 2, -h / 2, w, h, 32); c.clip()
    c.new_path(); c.rectangle(-w / 2, h / 2 - h * 0.24, w, h * 0.24); c.set_source_rgba(*hexc(COL[i])); c.fill(); c.restore()
    s = h / 250
    draw_at(c, 0, -h * 0.1, lambda cc: ICONS[i](cc, T), 0.62 * s)
    fit_text(c, TXT["words"][i], 0, h / 2 - h * 0.07, 44 * s, w - 30, "#FFFFFF")

def chorus(ctx, t, T, ms, x=CX, y=CY, alpha=1.0, s=1.0):
    """The helping-hands chant: hands pop in, then clap on the 'clap' beats."""
    k = kfrom(t, ms[0] - 0.15, 0.5)
    if k <= 0 or alpha <= 0: return
    claps = ms[2:5] if len(ms) >= 5 else []
    cl = beat(t, claps, 0.4)
    glow(ctx, x, y - 30, 230 * s, 0.5 * k * alpha, T, "#FFE58A")
    pop(ctx, x, y + 6 * math.sin(T * 2), k, s * (1 + 0.05 * beat(t, ms[:2], 0.5)), lambda c: hands_icon(c, T, cl), alpha)
    for m in claps:
        burst(ctx, x, y - 20, bk(t, m, 0.5), "#FFD45A", 190 * s)

def chorus_pills(ctx, t, ms, end):
    if len(ms) >= 5:
        pills(ctx, t, [(TXT["hands"], PINK, ms[0], ms[2] - 0.05), (TXT["claps"], ORNG, ms[2], end)])
    else:
        pills(ctx, t, [(TXT["hands"], PINK, ms[0], ms[2] - 0.05), (TXT["athome"], GREEN, ms[2], end)])

def chorus_arms(t, ms):
    """Matt's arm angle during the chorus (clap up high), or None."""
    if len(ms) < 5 or t < ms[2] - 0.4: return None
    up = ramp(t, ms[2] - 0.4, ms[2] - 0.1)
    return 0.25 + (clap_pose(t, ms[2:5]) - 0.25) * up

def your_turn_hint(ctx, kind, x, y, k, T):
    """Action cue for a copy-me 'your turn': wiggly fingers with rain, or a side-to-side arrow."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 92, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(8); c.stroke()
        if kind == "rain":
            rrect(c, -46, -52, 92, 46, 22); fs(c, "#F2C29A", "#B07A55", 4)
            for j in range(4):
                fx = -33 + j * 22; wig = 8 * math.sin(T * 12 + j * 1.4)
                rrect(c, fx - 8, -14, 16, 40 + wig, 8); fs(c, "#F2C29A", "#B07A55", 3)
            for j in range(3):
                p = (T * 1.2 + j / 3) % 1.0
                c.new_path(); c.arc(-30 + j * 30, 40 + p * 34, 7, 0, 2 * pi); c.set_source_rgba(*hexc("#6FC3F0", 1 - p)); c.fill()
        else:
            sh = 14 * math.sin(T * 4)
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
            c.new_path(); c.move_to(-52 + sh, 0); c.line_to(52 + sh, 0); c.set_source_rgba(*hexc(COL[3])); c.set_line_width(14); c.stroke()
            for sd in (-1, 1):
                c.new_path(); c.move_to(sd * 62 + sh, 0); c.line_to(sd * 36 + sh, -24); c.line_to(sd * 36 + sh, 24); c.close_path(); c.fill()
    pop(ctx, x, y, k, 1 + 0.05 * math.sin(T * 2 * pi * 0.9), d)

def done_upto(n):
    return [1.0 if i < n else 0.0 for i in range(4)]

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    if s == 1:
        # hook: a big green watering can pours and a flower pops open right away
        room(ctx, T)
        title(ctx, TXT["title"], t, GREEN)
        out = 1 - ramp(t, L[1]["start"] - 0.3, L[1]["start"] + 0.3)
        tilt = -0.45 * ramp(t, 0.05, 0.35) * (1 - ramp(t, 1.7, 2.1))
        cx_, cy_ = CX + 230, 660
        tx, ty = spout_tip(cx_, cy_, 1.0, tilt)
        bloom = kfrom(t, 1.0, 0.7)
        glow(ctx, CX, 860, 260, 0.6 * kfrom(t, 0.9, 0.5), T, "#FFE58A")
        pop(ctx, CX, 960, kfrom(t, 0.0, 0.35), 1.3, lambda c: plant_pot(c, T, 0.8, bloom))
        drops(ctx, tx, ty, CX - 10, 900, t, 0.25, 1.6, 8)
        if out > 0:
            draw_at(ctx, cx_, cy_ + 4 * math.sin(T * 2), watering_can, 1.0, kfrom(t, 0.0, 0.3) * out, tilt)
        burst(ctx, CX, 790, bk(t, 1.05, 0.7), "#FF8FA8", 150)
        if t > 1.0: sparkles(ctx, T, T0 + 1.0, CX, 790, 170, n=8, life=2.4)
        m1 = marks(sc, 1)
        pills(ctx, t, [(TXT["hook"], GREEN, 0.5, m1[1] - 0.1), (TXT["fun"], PINK, m1[1], L[2]["start"] + 0.2)])
        bk_ = L[2]["start"]
        bxx = lerp(1250, BX, ease_out((t - bk_) / 1.0)) if t > bk_ else 1300
        mattw(ctx, T, t, mo, wave_on=1.0 - 0.7 * ramp(t, L[1]["start"] + 0.4, L[1]["start"] + 0.9), look=0.3,
              left=0.25 + 1.9 * ramp(t, m1[1] - 0.2, m1[1] + 0.2) * (1 - ramp(t, bk_, bk_ + 0.4)), hop=hop_at(t, m1[1], 12, 1.0))
        bunny(ctx, bxx, GROUND, BS, T, hop=hop_at(t, bk_, 22, 1.4), wave=(1.5 + 0.3 * math.sin(T * 5)) if t > bk_ + 1.0 else None)
    elif s == 2:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        room(ctx, T)
        rows = [kfrom(t, L[0]["start"] + 0.6 + i * 0.15, 0.4) for i in range(4)]
        helper_chart(ctx, [0.0] * 4, T, alpha=kfrom(t, L[0]["start"] + 0.2, 0.5))
        for i in range(4):
            if 0 < rows[i] < 1: glow(ctx, CHART_X + 45, ROW_Y[i], 50, 1 - rows[i], T)
        title2(ctx, t, TXT["helpers_t"], PINK, TXT["chant_t"], ORNG, L[1]["start"])
        hk = kfrom(t, L[0]["start"] + 0.2, 0.5) * (1 - ramp(t, m2[0] - 0.4, m2[0]))
        if hk > 0:
            def bigheart(c):
                heart(c, 0, 0, 150); fs(c, "#FF8FA8", "#D9467A", 6)
                c.new_path(); c.arc(-60, -60, 26, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
            pop(ctx, CX, CY + 10, hk, 1 + 0.05 * math.sin(T * 4) + 0.08 * beat(t, m1[1:] + [m1[1] + 0.55], 0.4), bigheart)
        claps0 = [m1[1] + 0.2, m1[1] + 0.75]
        for m in claps0: burst(ctx, CX, CY, bk(t, m, 0.5), "#FFD45A", 200)
        chorus(ctx, t, T, m2)
        pills(ctx, t, [(TXT["big"], PINK, m0[0] + 0.2, m0[1] - 0.05), (TXT["all"], GREEN, m0[1], L[1]["start"] + 0.2),
                       (TXT["clapwith"], ORNG, m1[1], m2[0] - 0.05)])
        chorus_pills(ctx, t, m2, sc["dur"] + 1)
        ca = chorus_arms(t, m2)
        c1 = ramp(t, m1[1] - 0.3, m1[1]) * (1 - ramp(t, m1[1] + 1.2, m1[1] + 1.5))
        arms = ca if ca is not None else 0.25 + (clap_pose(t, claps0) - 0.25) * c1
        mattw(ctx, T, t, mo, left=arms, right=arms, hop=hop_at(t, m1[0], 10, 1.0), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[1], 14, 1.2) + 6 * beat(t, m2[2:], 0.4),
              wave=(2.3 + 0.3 * beat(t, m2[2:], 0.4)) if t > m2[2] - 0.3 else None)
    elif s == 3:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        room(ctx, T)
        helper_chart(ctx, done_upto(0), T)
        glow(ctx, CHART_X + 45, ROW_Y[0], 50, 0.6 * ramp(t, m0[1] - 0.2, m0[1] + 0.2) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), T)
        title(ctx, TXT["job_t"][0], t, TCOL[0])
        grow = 0.35 * kfrom(t, m1[2], 0.9)
        pop(ctx, CX - 50, 980, kfrom(t, L[0]["start"] + 0.2, 0.5), 1.15, lambda c: plant_pot(c, T, grow, 0.0))
        cx_, cy_, cs = CX + 150, 680, 0.85
        tilt = -0.45 * ramp(t, m1[0] - 0.25, m1[0] + 0.05) * (1 - ramp(t, m1[2] + 0.4, m1[2] + 0.8))
        tilt += -0.1 * beat(t, m1[:2], 0.4)
        ck = kfrom(t, L[0]["start"] + 0.4, 0.5) * (1 - ramp(t, L[2]["start"] - 0.3, L[2]["start"] + 0.2))
        tx, ty = spout_tip(cx_, cy_, cs, tilt)
        if ck > 0:
            drops(ctx, tx, ty, CX - 60, 900, t, m1[0], m1[2] + 0.3, 8)
            draw_at(ctx, cx_, cy_ + 4 * math.sin(T * 2), watering_can, cs, ck, tilt)
        if t > m1[2]: sparkles(ctx, T, T0 + m1[2], CX - 50, 840, 120, n=6, life=2.0)
        your_turn_hint(ctx, "rain", CX + 140, 730, kfrom(t, m2[1], 0.5), T)
        pills(ctx, t, [(TXT["words"][0], TCOL[0], m0[1], L[1]["start"] - 0.05), (TXT["pour"], COL[0], m1[0], m1[2] - 0.05),
                       (TXT["grow"], TCOL[0], m1[2], L[2]["start"]), (TXT["wiggle"], YT, m2[1], sc["dur"] + 1)])
        point = ramp(t, L[0]["start"] + 0.2, L[0]["start"] + 0.6) * (1 - ramp(t, lend(sc, 0) + 0.3, lend(sc, 0) + 0.7))
        wig = ramp(t, m2[1] - 0.3, m2[1] + 0.1)
        up = 2.6 + 0.12 * math.sin(T * 14)
        mattw(ctx, T, t, mo, right=0.25 + 1.4 * point + (up - 0.25) * wig, left=0.25 + (up - 0.25) * wig, look=0.4,
              hop=hop_at(t, m1[2], 10, 1.0))
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m1[2], 14, 1.2), wave=(2.4 + 0.15 * math.sin(T * 14)) if t > m2[1] else None)
    elif s == 4:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        room(ctx, T)
        ks = done_upto(0); ks[0] = kfrom(t, m0[4], 0.45)
        helper_chart(ctx, ks, T, hi=0 if t > m0[4] else -1)
        burst(ctx, CHART_X + 118, ROW_Y[0], bk(t, m0[4], 0.6), COL[0], 70)
        title2(ctx, t, TXT["yourturn"], YT, TXT["job_t"][0], TCOL[0], m0[4])
        grow = 0.35 + 0.65 * ease(seq(t, m0[0], m0[4] - m0[0] + 0.3))
        bloom = kfrom(t, m0[4] - 0.1, 0.7)
        pk = 1 - ramp(t, m2[0] - 0.45, m2[0] - 0.05)
        if pk > 0:
            draw_at(ctx, CX - 50, 980, lambda c: plant_pot(c, T, grow, bloom), 1.15, pk)
            ck = kfrom(t, L[0]["start"] - 0.2, 0.5) * (1 - ramp(t, m0[4] + 0.2, m0[4] + 0.7))
            if ck > 0:
                draw_at(ctx, CX - 50, 650 + 5 * math.sin(T * 1.5), cloud, 1.0, ck * pk)
                for m in m0[:4]:
                    drops(ctx, CX - 50, 690, CX - 50, 860, t, m - 0.1, m + 0.5, 6)
            burst(ctx, CX - 50, 740, bk(t, m0[4], 0.7), "#FF8FA8", 140)
            if t > m0[4]: sparkles(ctx, T, T0 + m0[4], CX - 50, 760, 150, n=8, life=2.2)
        if m0[4] < t < m0[4] + 3: floating_hearts(ctx, T, T0 + m0[4], 540, 1080, n=5)
        chorus(ctx, t, T, m2)
        pills(ctx, t, [(TXT["drip"], COL[0], m0[0], m0[4] - 0.05), (TXT["great"], GREEN, m0[4], L[1]["start"] + 0.1),
                       (TXT["flower"], PINK, m1[1], m2[0] - 0.05)])
        chorus_pills(ctx, t, m2, sc["dur"] + 1)
        cheer = ramp(t, m0[4], m0[4] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        ca = chorus_arms(t, m2)
        rain = 1 - ramp(t, m0[0], m0[0] + 0.5)
        up = 2.6 + 0.12 * math.sin(T * 14)
        base = 0.25 + (up - 0.25) * rain + 2.0 * cheer
        point = ramp(t, m1[0], m1[0] + 0.3) * (1 - ramp(t, m2[0] - 0.4, m2[0]))
        mattw(ctx, T, t, mo, left=ca if ca is not None else base, right=ca if ca is not None else base + 1.2 * point,
              hop=hop_at(t, m0[4], 14, 1.3), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[4], 16, 1.3) + 6 * beat(t, m2[2:], 0.4),
              wave=2.2 if cheer > 0.5 else ((2.3 + 0.3 * beat(t, m2[2:], 0.4)) if t > m2[2] - 0.3 else None))
    elif s == 5:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        room(ctx, T)
        helper_chart(ctx, done_upto(1), T)
        glow(ctx, CHART_X + 45, ROW_Y[1], 50, 0.6 * ramp(t, m0[1] - 0.2, m0[1] + 0.2) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), T)
        title2(ctx, t, TXT["job_t"][1], TCOL[1], TXT["yourturn"], YT, m2[0])
        tk = kfrom(t, L[0]["start"] + 0.3, 0.5)
        glow(ctx, CX, 760, 170, 0.5 * tk * (1 + 0.3 * beat(t, [m1[0] + 0.3], 0.8)), T, "#9FD8FF")
        pop(ctx, CX, 760 + 6 * math.sin(T * 1.8), tk, 1.25 + 0.08 * beat(t, [m1[0] + 0.3], 0.8), lambda c: sock(c, *SOCKS[1]), 1.0)
        for i in range(3):
            k = kfrom(t, m1[1] - 0.2 + i * 0.2, 0.45)
            pop(ctx, OX[i], 1030 + 6 * math.sin(T * 2 + i), k, 0.9, lambda c, i=i: sock(c, *SOCKS[i]))
        ear_cue(ctx, 710, 730, kfrom(t, lend(sc, 2) + 0.05, 0.5), T)
        pills(ctx, t, [(TXT["words"][1], TCOL[1], m0[1], L[1]["start"] - 0.05), (TXT["stripes"], COL[1], m1[0] + 0.2, m1[1] - 0.05),
                       (TXT["friend"], TCOL[1], m1[1], m2[1] - 0.05), (TXT["which"], YT, m2[1], sc["dur"] + 1)], y=1205, size=54)
        point = ramp(t, m2[1] - 0.2, m2[1] + 0.2)
        mattw(ctx, T, t, mo, right=0.25 + 1.4 * point + 1.2 * ramp(t, m1[0], m1[0] + 0.3) * (1 - ramp(t, m1[1], m1[1] + 0.4)), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m1[1], 12, 1.0))
    elif s == 6:
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        room(ctx, T)
        ks = done_upto(1); ks[1] = kfrom(t, m0[3], 0.45)
        helper_chart(ctx, ks, T, hi=1 if t > m0[3] else -1)
        burst(ctx, CHART_X + 118, ROW_Y[1], bk(t, m0[3], 0.6), COL[1], 70)
        title2(ctx, t, TXT["yourturn"], YT, TXT["job_t"][1], TCOL[1], m0[1])
        drop_k = ease(seq(t, m1[1], 0.8))                 # the pair goes into the basket
        bkk = kfrom(t, L[1]["start"], 0.5)
        if bkk > 0:
            pop(ctx, CX, 1060, bkk, 1.0, basket_back)
        fly = ease(seq(t, m0[2], 0.8))
        # target sock slides a little to the left to make room for its friend
        tx_ = CX - 60 * fly; ty_ = 760
        px_ = lerp(OX[1], CX + 65, fly); py_ = lerp(1030, 770, fly) - math.sin(fly * pi) * 80
        ps = lerp(0.9, 1.25, fly)
        dy = drop_k * 270; sh = 1 - 0.35 * drop_k
        a_in = 1 - ramp(t, m1[1] + 0.75, m1[1] + 0.95) if bkk > 0 else 1.0
        if t > m0[1] and t < m0[2] + 0.8:
            glow(ctx, px_, py_, 130, 0.8, T)
        if fly >= 1: glow(ctx, CX, 765 + dy, 200 * sh, 0.5 * (1 - drop_k), T)
        draw_at(ctx, tx_, ty_ + dy, lambda c: sock(c, *SOCKS[1]), 1.25 * sh, 1.0 if drop_k < 1 else 0.0, -0.08 * fly)
        lift = 0.08 * beat(t, [m0[1]], 0.8)
        draw_at(ctx, px_, py_ + dy, lambda c: sock(c, *SOCKS[1]), (ps + lift) * sh, 1.0 if drop_k < 1 else 0.0, 0.08 * fly)
        if drop_k >= 1:
            draw_at(ctx, CX - 30, 1030, lambda c: sock(c, *SOCKS[1]), 0.65, 1.0, -0.3)
            draw_at(ctx, CX + 30, 1030, lambda c: sock(c, *SOCKS[1]), 0.65, 1.0, 0.3)
        for i in (0, 2):
            a = 1 - ramp(t, m0[1] + 0.2, m0[2])
            draw_at(ctx, OX[i], 1030 + 6 * math.sin(T * 2 + i), lambda c, i=i: sock(c, *SOCKS[i]), 0.9, a)
        if bkk > 0:
            pop(ctx, CX, 1060, bkk, 1.0, basket_front)
        burst(ctx, CX, 770, bk(t, m0[2] + 0.75, 0.7), "#FFD45A", 200)
        burst(ctx, CX, 1050, bk(t, m1[1] + 0.8, 0.6), "#9FD8FF", 160)
        if m0[3] < t < m0[3] + 3: floating_hearts(ctx, T, T0 + m0[3], 540, 960, n=5)
        pills(ctx, t, [(TXT["thisone"], YT, m0[1], m0[2] - 0.05), (TXT["stripes"], COL[1], m0[2], m0[3] - 0.05),
                       (TXT["great"], GREEN, m0[3], L[1]["start"] + 0.1), (TXT["pair"], TCOL[1], m1[0] + 0.1, m1[1] - 0.05),
                       (TXT["basket"], ORNG, m1[1], sc["dur"] + 1)], y=1250 if bkk > 0 else PILL_Y)
        cheer = ramp(t, m0[3], m0[3] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4))
        mattw(ctx, T, t, mo, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer + 1.3 * ramp(t, m0[1] - 0.2, m0[1]) * (1 - ramp(t, m0[3] - 0.3, m0[3])),
              hop=hop_at(t, m0[3], 14, 1.3), look=0.4)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[3], 16, 1.3) + hop_at(t, m1[1] + 0.8, 12, 1.0), wave=2.2 if cheer > 0.5 else None)
    elif s == 7:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        room(ctx, T)
        ks = done_upto(2); ks[2] = kfrom(t, m2[1], 0.45)
        helper_chart(ctx, ks, T, hi=2 if t > m2[1] else -1)
        glow(ctx, CHART_X + 45, ROW_Y[2], 50, 0.6 * ramp(t, m0[1] - 0.2, m0[1] + 0.2) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), T)
        burst(ctx, CHART_X + 118, ROW_Y[2], bk(t, m2[1], 0.6), COL[2], 70)
        title(ctx, TXT["job_t"][2], t, TCOL[2])
        bowl_y = 920
        speed = 1.0 + 1.2 * ramp(t, m1[1] + 0.6, m1[1] + 1.2)
        happy = ramp(t, m2[1], m2[1] + 0.5)
        pop(ctx, CX, bowl_y, kfrom(t, L[0]["start"] + 0.2, 0.5), 1.12, lambda c: fish_bowl(c, T, speed, happy))
        jk = kfrom(t, L[1]["start"] - 0.2, 0.5) * (1 - ramp(t, L[2]["start"] + 0.5, L[2]["start"] + 1.0))
        shake = beat(t, m1[1:3] + [m1[0] + 0.9], 0.45)
        jx, jy = CX + 80, 660
        if jk > 0:
            draw_at(ctx, jx, jy, food_jar, 0.9, jk, -1.6 * shake - 0.3 * jk)
        flakes(ctx, jx - 40, jy + 10, t, [m1[0] + 0.9, m1[1], m1[2]], bowl_y - 130)
        if t > m2[1]: sparkles(ctx, T, T0 + m2[1], CX, bowl_y, 200, n=8, life=2.2)
        pills(ctx, t, [(TXT["words"][2], TCOL[2], m0[1], L[1]["start"] - 0.05), (TXT["little"], COL[2], m1[0], m1[1] - 0.05),
                       (TXT["sprinkle"], TCOL[2], m1[1], L[2]["start"]), (TXT["toomuch"], PINK, m2[0], m2[1] - 0.05),
                       (TXT["happyfish"], GREEN, m2[1], sc["dur"] + 1)])
        arm = 0.25 + 1.5 * ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.2) * (1 - ramp(t, lend(sc, 1), lend(sc, 1) + 0.4)) + 0.3 * shake
        mattw(ctx, T, t, mo, right=arm, look=0.4, hop=hop_at(t, m2[1], 12, 1.1))
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m2[1], 16, 1.2) + 4 * beat(t, m1[1:3], 0.45),
              wave=(1.6 + 0.4 * math.sin(T * 12)) if m1[1] - 0.1 < t < lend(sc, 1) else None)
    elif s in (8, 9):
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        if s == 8:
            m2 = marks(sc, 2)
            sweeps = m1[:2]
            gone = 0.0; shine = 0.0
        else:
            sweeps = m0[:4]
            gone = sum(ease(seq(t, m, 0.6)) for m in m0[:4]) / 4
            shine = kfrom(t, m0[4], 0.8)
        room(ctx, T, shine=shine)
        ks = done_upto(3)
        if s == 9: ks[3] = kfrom(t, m0[4], 0.45)
        helper_chart(ctx, ks, T, hi=3 if (s == 9 and t > m0[4]) else -1)
        if s == 8:
            glow(ctx, CHART_X + 45, ROW_Y[3], 50, 0.6 * ramp(t, m0[1] - 0.2, m0[1] + 0.2) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5)), T)
            title2(ctx, t, TXT["job_t"][3], TCOL[3], TXT["yourturn"], YT, m2[0])
        else:
            burst(ctx, CHART_X + 118, ROW_Y[3], bk(t, m0[4], 0.6), COL[3], 70)
            title2(ctx, t, TXT["yourturn"], YT, TXT["job_t"][3], TCOL[3], m0[4])
        dustpan(ctx, kfrom(t, 0.2 if s == 8 else 0.0, 0.5))
        dust_pile(ctx, T, gone)
        # the broom sways side to side on the beats
        rot = 0.0
        for j, m in enumerate(sweeps):
            sgn = 1 if j % 2 == 0 else -1
            rot += sgn * 0.3 * beat(t, [m], 0.9)
        if s == 8:
            rot += 0.3 * math.sin((t - m1[2]) * 2 * pi / 1.4) * ramp(t, m1[2] - 0.1, m1[2] + 0.3) * (1 - ramp(t, L[2]["start"] + 0.2, L[2]["start"] + 0.6))
            rot += 0.22 * math.sin(T * 2 * pi / 1.6) * ramp(t, m2[1], m2[1] + 0.4)
        bk_ = kfrom(t, L[0]["start"] + 0.2, 0.5)
        draw_at(ctx, CX + 15, 985, broom, 1.0, bk_, rot)
        if s == 8:
            your_turn_hint(ctx, "sway", CX + 170, 720, kfrom(t, m2[1], 0.5), T)
            pills(ctx, t, [(TXT["words"][3], TCOL[3], m0[1], L[1]["start"] - 0.05), (TXT["swish"], COL[3], m1[0], m1[2] - 0.05),
                           (TXT["side"], TCOL[3], m1[2], L[2]["start"]), (TXT["sway"], YT, m2[1], sc["dur"] + 1)])
            sway = 22 * math.sin(T * 2 * pi / 1.6) * ramp(t, m2[1], m2[1] + 0.4)
            mattw(ctx, T, t, mo, x=MX + sway, left=0.25 + 0.5 * ramp(t, m2[1], m2[1] + 0.4), right=0.25 + 0.5 * ramp(t, m2[1], m2[1] + 0.4), look=0.4 + 0.3 * math.sin(T * 2 * pi / 1.6) * ramp(t, m2[1], m2[1] + 0.4))
            bunny(ctx, BX - sway * 0.8, GROUND, BS, T, hop=4 * beat(t, m1, 0.45))
        else:
            for m in m0[:4]:
                burst(ctx, PAN_X, PAN_Y - 30, bk(t, m + 0.55, 0.5), "#C98B55", 60)
            if t > m0[4]: sparkles(ctx, T, T0 + m0[4], 540, 1470, 200, n=8, life=2.4)
            if m0[4] < t < m0[4] + 3: floating_hearts(ctx, T, T0 + m0[4], 540, 1100, n=5)
            pills(ctx, t, [(TXT["swish"], COL[3], m0[0], m0[4] - 0.05), (TXT["great"], GREEN, m0[4], L[1]["start"] + 0.1),
                           (TXT["clean"], TCOL[3], L[1]["start"] + 0.2, sc["dur"] + 1)])
            cheer = ramp(t, m0[4], m0[4] + 0.4) * (1 - ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.6))
            sway0 = 22 * math.sin(T * 2 * pi / 1.6) * (1 - ramp(t, m0[0], m0[0] + 0.8))
            point = ramp(t, L[1]["start"] + 0.3, L[1]["start"] + 0.6)
            mattw(ctx, T, t, mo, x=MX + sway0, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer + 1.2 * point, hop=hop_at(t, m0[4], 14, 1.3), look=0.4)
            bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m0[4], 16, 1.3), wave=2.2 if cheer > 0.5 else None)
    elif s == 10:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        room(ctx, T, shine=0.6)
        helper_chart(ctx, [1.0] * 4, T, alpha=1 - ramp(t, 0.2, 0.7))
        title2(ctx, t, TXT["together"], ORNG, TXT["chant_t"], PINK, m2[0])
        POS = [(475, 770), (720, 770), (475, 1015), (720, 1015)]
        out = 1 - ramp(t, m2[0] - 0.4, m2[0] + 0.1)
        for i in range(4):
            x, y = POS[i]
            k = kfrom(t, L[0]["start"] + 0.2 + i * 0.15, 0.45)
            lit = beat(t, [m1[i]], 0.9)
            if i == 3: lit = max(lit, beat(t, [m1[3] + 0.45, m1[3] + 0.9], 0.45))
            on = m1[i] - 0.1 < t < (m1[i + 1] - 0.1 if i < 3 else lend(sc, 1) + 0.2)
            if on: glow(ctx, x, y - 20 * lit, 150, 0.7, T, COL[i])
            pop(ctx, x, y - 20 * lit, k, 0.88 + 0.08 * lit, lambda c, i=i: job_card(c, i, T), out)
            burst(ctx, x, y, bk(t, m1[i], 0.6), COL[i], 140)
        chorus(ctx, t, T, m2, y=CY + 20)
        if t > m2[2]:
            floating_hearts(ctx, T, T0 + m2[2], 540, 1060, n=7, life=3.2)
            sparkles(ctx, T, T0 + m2[2], CX, CY - 40, 230, n=8, life=2.4)
        chorus_pills(ctx, t, m2, sc["dur"] + 1)
        beats = m1
        cheer = ramp(t, m2[2] - 0.2, m2[2] + 0.2)
        mattw(ctx, T, t, mo, x=125, left=0.25 + 0.5 * beat(t, beats, 0.5) + 2.0 * cheer, right=0.25 + 1.2 * beat(t, beats, 0.6) + 2.0 * cheer,
              hop=6 * beat(t, beats, 0.45) + hop_at(t, m2[2], 14, 1.4), look=0.4)
        bunny(ctx, 940, GROUND, BS, T, hop=6 * beat(t, beats, 0.45) + hop_at(t, m2[2], 16, 1.4), wave=(2.0 + 0.3 * math.sin(T * 6)) if t > m2[2] - 0.2 else None)
    elif s == 11:
        room(ctx, T, shine=0.4)
        ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
        title(ctx, TXT["rem_t"], t, GREEN)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        pos = [(335, 820), (745, 820), (335, 1120), (745, 1120)]
        dk = kfrom(t, m2[0] - 0.1, 0.5)
        for i in range(4):
            x, y = pos[i]
            k = kfrom(t, m1[i] - 0.1, 0.45)
            on = (m1[i] - 0.1 < t < (m1[i + 1] - 0.1 if i < 3 else lend(sc, 1) + 0.3))
            if on: glow(ctx, x, y, 170, 0.6, T)
            pop(ctx, x, y, k, 1 + 0.1 * beat(t, [m1[i]], 0.5), lambda c, i=i: job_card(c, i, T, w=300, h=270), 1 - 0.6 * dk)
            burst(ctx, x, y, bk(t, m1[i], 0.6), COL[i], 150)
        if dk > 0:
            glow(ctx, 540, 960, 300, dk * 0.8, T, "#FFE58A")
            pop(ctx, 540, 990, dk, 1.0, lambda c: hands_icon(c, T))
            pill(ctx, 540, 1300, TXT["happy"], PINK, dk, 58)
            sparkles(ctx, T, T0 + m2[0], 540, 900, 220, n=8, life=2.6)
        mattw(ctx, T, t, mo, x=120, s=0.5, ground=GROUND + 60, right=0.25 + 0.3 * beat(t, m1, 0.5), hop=4 * beat(t, m1, 0.45) + hop_at(t, m2[0], 10, 1.2))
        bunny(ctx, 960, GROUND + 60, 0.38, T, hop=4 * beat(t, m1, 0.5), wave=(1.2 + 0.4 * math.sin(T * 7)) if t > lend(sc, 1) else None)
    elif s == 12:
        room(ctx, T, shine=0.5)
        helper_chart(ctx, [1.0] * 4, T, glow_all=0.4 + 0.2 * math.sin(T * 3))
        title2(ctx, t, TXT["thanks"], PINK, TXT["bye_t"], ORNG, L[1]["start"])
        pop(ctx, 520, 900, kfrom(t, 0.3, 0.6), 0.9, lambda c: hands_icon(c, T))
        sparkles(ctx, T, T0 + 0.4, 520, 850, 200, n=8, life=2.6)
        on = ramp(t, 0.2, 0.7)
        mattw(ctx, T, t, mo, wave_on=on, look=0.3)
        bunny(ctx, BX, GROUND, BS, T, flip=True, wave=1.4 + 0.25 * math.sin(T * 2 * pi * 0.9))
        if t > L[1]["start"]:
            floating_hearts(ctx, T, T0 + L[1]["start"], 540, 1180, n=5, life=3.5)
    caption(ctx, sc, t)
