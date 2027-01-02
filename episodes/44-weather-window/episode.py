"""Episode 44: Weather Window — a lesson with examples in a cozy treehouse.
Through the big round window Matt and Bunny watch the weather change: sunny, rainy, windy."""
from lib import *

TITLE = "What's the Weather?"
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Format (44 mod 4 = 0): a lesson with examples. Setting: a cozy treehouse with a
# big round window. Your-turn moments end scenes 3, 5 and 7; the answer opens
# the next scene with "Let's see." Practice: a picture quiz and a weather dial.
N, M = "af_heart", "am_michael"   # narrator, Matt
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, let's learn about the weather!"),
    (1, N, "Bunny is here too!"),
    (2, N, "Weather is what the sky is doing outside."),
    (2, M, "Let's look out of our treehouse window!"),
    (2, N, "Today we learn three kinds of weather.|Sunny,|rainy,|and windy!"),
    (3, N, "Look!|The sun is big and bright."),
    (3, N, "The sky is blue,|and the air feels warm."),
    (3, M, "What's the weather?|Can you say it?"),
    (4, N, "Let's see.|Sunny!|Great job!"),
    (4, M, "On a sunny day,|I wear my sunglasses,|and drink cool water."),
    (4, N, "Bunny bounces a ball.|Boing,|boing!"),
    (5, N, "Oh!|Gray clouds roll in."),
    (5, N, "Pitter,|patter,|pitter,|patter."),
    (5, M, "What's the weather now?|What do you think?"),
    (6, N, "Let's see.|Rainy!|You got it!"),
    (6, M, "On a rainy day,|I wear my raincoat,|and we jump in puddles!"),
    (6, N, "Look at the raindrops slide down the window."),
    (7, N, "The rain stops.|Now, look at the tree."),
    (7, N, "The leaves go swish,|swish!|Whoosh!"),
    (7, M, "What's the weather?|Can you guess?"),
    (8, N, "Let's see.|Windy!|Well done!"),
    (8, M, "On a windy day,|I wear a cozy scarf,|and my pinwheel spins!"),
    (8, N, "Round and round,|round and round!"),
    (9, N, "Now, let's practice!|Look at the picture,|and say the weather."),
    (9, N, "The sun?|Sunny!|Raindrops?|Rainy!|Flying leaves?|Windy!"),
    (9, M, "You know them all!"),
    (10, N, "Let's spin the weather wheel!"),
    (10, M, "Round it goes...|stop!|Rainy!"),
    (10, N, "On a rainy day,|we wear a raincoat."),
    (11, N, "Let's remember!"),
    (11, N, "Sunny,|the sun shines.|Rainy,|the rain falls.|Windy,|the wind blows."),
    (11, M, "Every kind of weather can be fun!"),
    (12, N, "The sun goes down.|Good night, sky!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so a translation only swaps TXT)
TXT = dict(
    title="What's the Weather?", three="Sunny, Rainy, Windy",
    sunny="Sunny", rainy="Rainy", windy="Windy",
    sunny_x="Sunny!", rainy_x="Rainy!", windy_x="Windy!",
    intro_t="Weather Window", sky="What is the sky doing?",
    bright="big and bright", warm="warm air",
    yourturn="Your Turn!", letssee="Let's see...", great="Great job!", gotit="You got it!", welldone="Well done!",
    sunglasses="sunglasses", water="cool water", ball="boing, boing!",
    clouds="gray clouds", patter="pitter, patter",
    raincoat="raincoat", puddle="puddle jump!", slide="drip, drip...",
    tree="Look at the tree!", swish="swish, whoosh!",
    scarf="cozy scarf", pinwheel="pinwheel", round="round and round!",
    prac_t="Say the Weather!", look="Look and say!", all3="You know them all!",
    wheel_t="Weather Wheel", spin="Round it goes...", stop="Stop!",
    rem_t="Let's Remember!", rem=["the sun shines", "the rain falls", "the wind blows"],
    fun="Every weather can be fun!",
    bye_t="Bye-Bye, Friends!", night="Good night, sky!",
)

TEAL, PINK, PURP, ORNG, GOLD, BLUE, GREEN = "#1E9C8F", "#D9517C", "#8E6BD1", "#E0742A", "#E8A317", "#2F78C4", "#3FA34D"
YT = PINK   # your turn
SUNC, RAINC, WINDC = "#E8A317", "#2F78C4", "#1E9C8F"

MX, MS = 250, 0.75
BX, BS = 830, 0.56
WX, WY, WR = 540, 740, 290    # the round window
PY = 985                      # word pills sit in the lower window, above the characters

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

def beat(t, ms, d=0.5):
    v = 0.0
    for m in ms:
        if m - 0.15 <= t <= m - 0.15 + d:
            v = max(v, math.sin((t - (m - 0.15)) / d * pi))
    return v

def fit_text(ctx, s, x, y, size, maxw, col):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    if w > maxw: size = size * maxw / w
    text(ctx, s, x, y, size, col)

def word_pill(ctx, w, col, size=58, maxw=760):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    tw = min(ctx.text_extents(w).x_advance, maxw)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, maxw, col)

def pill(ctx, x, y, w, col, k, size=58, maxw=760):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size, maxw); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def pills(ctx, t, items, y=None, size=62, x=540):
    """items: (label, color, t_in, t_out) shown one after another in the same spot."""
    if y is None: y = PY
    for lab, col, a, b in items:
        pill(ctx, x, y, lab, col, kfrom(t, a, 0.4) * (1 - ramp(t, b - 0.25, b)), size)

def glow(ctx, x, y, r, k, T, col="#FFE066"):
    if k <= 0: return
    for rr, al in ((1.0, 0.22), (0.72, 0.32)):
        ctx.new_path(); ctx.arc(x, y, r * rr * (1 + 0.05 * math.sin(T * 5)), 0, 2 * pi)
        ctx.set_source_rgba(*hexc(col, al * k)); ctx.fill()

def titles(ctx, t, items):
    for i, (lab, col, a) in enumerate(items):
        b = items[i + 1][2] if i + 1 < len(items) else 1e9
        if not (a <= t < b): continue
        ctx.push_group(); title(ctx, lab, (t - a + 0.1) if a > 0 else 5.0, col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, b - 0.4, b))

def burst(ctx, x, y, k, col="#FFD45A", r=70):
    if k <= 0 or k >= 1: return
    for i in range(8):
        a = i * pi / 4 + 0.2
        r0 = r * (0.4 + 0.9 * ease_out(k)); r1 = r0 + 34 * (1 - k)
        ctx.new_path(); ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a))
        ctx.set_source_rgba(*hexc(col, 1 - k)); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def sparkles(ctx, T, t0, cx, cy, spread=150, n=6, life=2.4):
    if T < t0: return
    for i in range(n):
        tt = T - t0 - i * 0.15
        if tt < 0 or tt > life: continue
        p = tt / life
        a = i * 2 * pi / n + 0.3
        r = spread * (0.3 + 0.7 * ease_out(p))
        star(ctx, cx + r * math.cos(a), cy + r * math.sin(a) - 40 * p, 18 * (1 - p * 0.5), T * 2)
        ctx.set_source_rgba(*hexc(("#FFD45A", "#FFFFFF", "#FFB3C6")[i % 3], math.sin(p * pi))); ctx.fill()

def dots(ctx, t, t0, y=1235):
    """calm countdown dots during a your-turn pause"""
    for j in range(3):
        k = kfrom(t, t0 + 0.2 + j * 0.45, 0.3)
        if k > 0:
            ctx.new_path(); ctx.arc(470 + j * 70, y, 16 * k, 0, 2 * pi); ctx.set_source_rgba(*hexc(YT, 0.8)); ctx.fill()

def mixc(c1, c2, p):
    a = hexc(c1) if isinstance(c1, str) else c1; b = hexc(c2) if isinstance(c2, str) else c2
    return tuple(a[i] + (b[i] - a[i]) * p for i in range(3))

# ---------------- the treehouse ----------------
BULBS = ["#FF8FA8", "#FFD45A", "#8FD3FB", "#9BE07F", "#C8A8FF"]
def treehouse(ctx, T, night=0.0):
    # wooden plank wall
    ctx.set_source_rgb(*mixc("#EBC596", "#B99A86", night * 0.5)); ctx.paint()
    for i in range(10):
        x = i * 120
        if i % 2:
            ctx.new_path(); ctx.rectangle(x, 0, 120, 1400); ctx.set_source_rgba(1, 1, 1, 0.08); ctx.fill()
        ctx.new_path(); ctx.move_to(x, 0); ctx.line_to(x, 1400); ctx.set_source_rgba(*hexc("#9C6B43", 0.35)); ctx.set_line_width(4); ctx.stroke()
        for y in (330 + (i % 3) * 260, 980 + (i % 2) * 200):
            ctx.new_path(); ctx.arc(x + 60, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#9C6B43", 0.35)); ctx.fill()
    # string lights across the top
    ctx.new_path(); ctx.move_to(-20, 175)
    ctx.curve_to(300, 250, 780, 250, 1100, 175); ctx.set_source_rgba(*hexc("#6B4A3A", 0.6)); ctx.set_line_width(4); ctx.stroke()
    for i in range(11):
        p = (i + 0.5) / 11; x = -20 + 1120 * p
        y = 175 + 4 * 0.75 * p * (1 - p) * 75 * 1.33 + 8
        tw = 0.75 + 0.25 * math.sin(T * 2 + i * 1.7)
        ctx.new_path(); ctx.arc(x, y, 24, 0, 2 * pi); ctx.set_source_rgba(*hexc(BULBS[i % 5], 0.25 * tw)); ctx.fill()
        ellipse(ctx, x, y + 4, 11, 15); ctx.set_source_rgba(*hexc(BULBS[i % 5], 0.95)); ctx.fill()
    # floor
    ctx.new_path(); ctx.rectangle(0, 1380, W, H - 1380); ctx.set_source_rgb(*mixc("#C98F5A", "#8F6E5C", night * 0.5)); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1380, W, 16); ctx.set_source_rgba(*hexc("#9C6B43")); ctx.fill()
    for y in (1480, 1600, 1720, 1840):
        ctx.new_path(); ctx.move_to(0, y); ctx.line_to(W, y); ctx.set_source_rgba(*hexc("#8A5A3A", 0.35)); ctx.set_line_width(4); ctx.stroke()
    # round rug
    ellipse(ctx, 540, 1560, 470, 95); ctx.set_source_rgba(*hexc("#F3A6B8")); ctx.fill()
    ellipse(ctx, 540, 1560, 380, 74); ctx.set_source_rgba(*hexc("#FFE3A8")); ctx.fill()
    ellipse(ctx, 540, 1560, 280, 52); ctx.set_source_rgba(*hexc("#A9DCEB")); ctx.fill()

def sky_view(ctx, T, sun=1.0, gray=0.0, rain=0.0, wind=0.0, night=0.0, drops=0.0, leaves=0.0, rainbow=0.0):
    """everything seen through the round window (clipped)"""
    ctx.save(); ctx.new_path(); ctx.arc(WX, WY, WR, 0, 2 * pi); ctx.clip()
    top = mixc(mixc("#7CC8F7", "#8F9CB0", gray), "#24305E", night)
    bot = mixc(mixc("#DDF3FF", "#C9D2DC", gray), "#6B5FA0", night)
    g = cairo.LinearGradient(0, WY - WR, 0, WY + WR)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    ctx.set_source(g); ctx.paint()
    # stars and moon at night
    if night > 0:
        for i in range(14):
            x = WX - 250 + (i * 137) % 500; y = WY - 240 + (i * 89) % 300
            tw = 0.6 + 0.4 * math.sin(T * 2.5 + i)
            star(ctx, x, y, 9 + (i % 3) * 3, 0); ctx.set_source_rgba(1, 0.96, 0.75, night * tw); ctx.fill()
        ctx.push_group()
        ctx.new_path(); ctx.arc(WX + 140, WY - 130, 60, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF3B8")); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_CLEAR)
        ctx.new_path(); ctx.arc(WX + 170, WY - 150, 52, 0, 2 * pi); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(night)
    # sun (no face)
    sa = sun * (1 - gray) * (1 - night)
    if sa > 0:
        sx, sy = WX + 130, WY - 110 + 200 * (1 - sun)
        for r, a in ((150, 0.16), (115, 0.25)):
            ctx.new_path(); ctx.arc(sx, sy, r * (1 + 0.04 * math.sin(T * 3)), 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a * sa)); ctx.fill()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(12)
        for i in range(10):
            a = i * pi / 5 + T * 0.3
            ctx.new_path(); ctx.move_to(sx + 96 * math.cos(a), sy + 96 * math.sin(a)); ctx.line_to(sx + 122 * math.cos(a), sy + 122 * math.sin(a))
            ctx.set_source_rgba(*hexc("#FFC93C", sa)); ctx.stroke()
        ctx.new_path(); ctx.arc(sx, sy, 80, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD24A", sa)); ctx.fill()
        ctx.new_path(); ctx.arc(sx - 22, sy - 24, 26, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.35 * sa); ctx.fill()
    # rainbow
    if rainbow > 0:
        for j, c in enumerate(("#F07D7D", "#F7B36B", "#F7E07A", "#8FD98A", "#7EB8F2", "#B59AF0")):
            ctx.new_path(); ctx.arc(WX, WY + 260, 330 - j * 24, pi, 2 * pi); ctx.set_source_rgba(*hexc(c, 0.8 * rainbow)); ctx.set_line_width(24); ctx.stroke()
    # far hills
    ctx.new_path(); ctx.move_to(WX - WR, WY + 170); ctx.curve_to(WX - 120, WY + 110, WX + 80, WY + 190, WX + WR, WY + 130)
    ctx.line_to(WX + WR, WY + WR); ctx.line_to(WX - WR, WY + WR); ctx.close_path()
    ctx.set_source_rgb(*mixc(mixc("#9ED69A", "#8FAE92", gray), "#3E4F6E", night)); ctx.fill()
    # clouds: white puffy ones, then gray rain clouds
    sp = 8 + 60 * wind
    for x0, y, s in ((0, WY - 170, 0.8), (330, WY - 60, 0.6), (180, WY + 40, 0.5)):
        x = WX - WR - 150 + (x0 + T * sp) % (2 * WR + 300)
        ctx.set_source_rgba(1, 1, 1, 0.9 * (1 - gray) * (1 - night * 0.7))
        for dx, dy, r in ((0, 0, 55), (55, -25, 65), (115, 0, 55), (55, 15, 55)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    if gray > 0:
        for x, y, s in ((WX - 230, WY - 200, 1.2), (WX - 20, WY - 230, 1.35), (WX + 190, WY - 190, 1.15), (WX - 110, WY - 120, 1.0), (WX + 90, WY - 110, 1.05)):
            xx = x + 14 * math.sin(T * 0.6 + x) + (1 - gray) * -260
            for dx, dy, r, c in ((0, 0, 70, "#9AA5B4"), (70, -30, 80, "#A7B1BF"), (140, 0, 70, "#9AA5B4"), (70, 20, 70, "#B3BCC8")):
                ctx.new_path(); ctx.arc(xx + dx * s - 70 * s, y + dy * s, r * s, 0, 2 * pi); ctx.set_source_rgba(*hexc(c, gray)); ctx.fill()
    # tree outside (left side), swaying in the wind
    sway = wind * (0.06 * math.sin(T * 3.2) + 0.05)
    ctx.save(); ctx.translate(WX - 200, WY + WR + 20); ctx.rotate(sway * 0.4)
    rrect(ctx, -26, -330, 52, 340, 20); ctx.set_source_rgb(*mixc("#8A5A3A", "#4A3B50", night)); ctx.fill()
    ctx.rotate(sway)
    for dx, dy, r in ((-40, -360, 95), (60, -390, 90), (10, -470, 100), (-90, -450, 70), (110, -300, 70)):
        ctx.new_path(); ctx.arc(dx, dy, r, 0, 2 * pi); ctx.set_source_rgb(*mixc(mixc("#5DBB63", "#6E9C72", gray * 0.5), "#34506A", night)); ctx.fill()
    for dx, dy, r in ((-10, -400, 40), (70, -430, 30), (-70, -420, 28)):
        ctx.new_path(); ctx.arc(dx, dy, r, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.13); ctx.fill()
    ctx.restore()
    # flying leaves
    if leaves > 0:
        for i in range(12):
            p = ((T * (0.35 + 0.05 * (i % 3)) + i * 0.083) % 1.0)
            x = WX - WR - 40 + p * (2 * WR + 80); y = WY - 200 + (i * 53) % 330 + 40 * math.sin(T * 3 + i)
            ctx.save(); ctx.translate(x, y); ctx.rotate(T * 4 + i)
            ellipse(ctx, 0, 0, 22, 11); ctx.set_source_rgba(*hexc(("#6CC070", "#F2B33D", "#E8804A")[i % 3], leaves)); ctx.fill()
            ctx.restore()
    # wind swirls
    if wind > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(8)
        for i in range(3):
            x = WX - WR - 100 + (i * 260 + T * 220) % (2 * WR + 200); yy = WY - 120 + i * 110
            ctx.new_path(); ctx.move_to(x - 110, yy); ctx.curve_to(x - 50, yy - 20, x, yy + 20, x + 50, yy)
            ctx.arc(x + 50, yy - 22, 22, pi / 2, pi * 2.1); ctx.set_source_rgba(1, 1, 1, 0.75 * wind); ctx.stroke()
    # rain streaks
    if rain > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(6)
        for i in range(34):
            x = WX - WR + (i * 71) % (2 * WR); y = WY - WR + ((i * 137 + T * 620) % (2 * WR + 80)) - 40
            ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x - 8, y + 34); ctx.set_source_rgba(*hexc("#E9F4FF", 0.85 * rain)); ctx.stroke()
    # drops on the glass sliding down
    if drops > 0:
        for i in range(10):
            x = WX - 220 + (i * 97) % 440; y = WY - 200 + ((i * 113 + T * (30 + 12 * (i % 3))) % 420)
            ellipse(ctx, x, y, 12, 16); ctx.set_source_rgba(1, 1, 1, 0.55 * drops); ctx.fill()
            ctx.new_path(); ctx.arc(x - 4, y - 5, 4, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.9 * drops); ctx.fill()
            ctx.new_path(); ctx.move_to(x, y - 16); ctx.line_to(x, y - 60); ctx.set_source_rgba(1, 1, 1, 0.25 * drops); ctx.set_line_width(5); ctx.stroke()
    # glass shine
    ctx.new_path(); ctx.arc(WX - 150, WY - 150, 70, pi * 1.0, pi * 1.5); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()
    # window frame
    ctx.new_path(); ctx.arc(WX, WY, WR + 24, 0, 2 * pi); ctx.set_source_rgba(*hexc("#A5683E")); ctx.set_line_width(48); ctx.stroke()
    ctx.new_path(); ctx.arc(WX, WY, WR + 48, 0, 2 * pi); ctx.set_source_rgba(*hexc("#6B4A3A", 0.5)); ctx.set_line_width(5); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    for (x0, y0, x1, y1) in ((WX, WY - WR, WX, WY + WR), (WX - WR, WY, WX + WR, WY)):
        ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgba(*hexc("#B97A4A")); ctx.set_line_width(20); ctx.stroke()
    # sill
    rrect(ctx, WX - 250, WY + WR + 30, 500, 44, 18); fs(ctx, "#C2875A", "#6B4A3A", lw=4)

# ---------------- weather icons and props (drawn around 0,0, about +-110) ----------------
def sun_icon(c, T=0.0, r=58):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(12)
    for i in range(8):
        a = i * pi / 4 + T * 0.5
        c.new_path(); c.move_to((r + 16) * math.cos(a), (r + 16) * math.sin(a)); c.line_to((r + 42) * math.cos(a), (r + 42) * math.sin(a))
        c.set_source_rgba(*hexc("#FFB92E")); c.stroke()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); fs(c, "#FFD24A", lw=5)

def cloud(c, x, y, s, col):
    for dx, dy, r in ((-50, 8, 40), (0, -18, 52), (50, 8, 40), (0, 20, 42)):
        c.new_path(); c.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill()

def rain_icon(c, T=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, dx in enumerate((-50, -10, 30, 60)):
        y = 50 + ((T * 90 + i * 22) % 60)
        c.new_path(); c.move_to(dx, y); c.curve_to(dx - 14, y + 22, dx + 14, y + 22, dx, y)
        ellipse(c, dx, y + 14, 11, 14); c.set_source_rgba(*hexc("#4FA3E0")); c.fill()
    cloud(c, 0, -20, 1.25, "#8E9BAE")
    cloud(c, 0, -26, 1.12, "#A9B4C3")

def wind_icon(c, T=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(14)
    for i, (y, l) in enumerate(((-45, 160), (5, 190), (55, 130))):
        ph = 10 * math.sin(T * 4 + i)
        c.new_path(); c.move_to(-100 + ph, y); c.line_to(-100 + l + ph - 40, y)
        c.arc(-100 + l + ph - 40, y - 24, 24, pi / 2, pi * 2.0)
        c.set_source_rgba(*hexc(("#3FBFAE", "#1E9C8F", "#63CFC0")[i])); c.stroke()
    for i in range(2):
        c.save(); c.translate(60 + 20 * i, -70 + 110 * i); c.rotate(T * 3 + i)
        ellipse(c, 0, 0, 20, 10); c.set_source_rgba(*hexc(("#6CC070", "#F2B33D")[i])); c.fill(); c.restore()

ICONS = [sun_icon, rain_icon, wind_icon]
KCOL = [SUNC, RAINC, WINDC]

def sunglasses(c, T=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(-30, -12); c.curve_to(-12, -26, 12, -26, 30, -12); c.set_source_rgba(*hexc("#E8507A")); c.set_line_width(12); c.stroke()
    for sx in (-1, 1):
        c.new_path(); c.move_to(sx * 95, -20); c.line_to(sx * 122, -40); c.set_source_rgba(*hexc("#E8507A")); c.set_line_width(12); c.stroke()
        rrect(c, sx * 62 - 52, -42, 104, 84, 36); fs(c, "#E8507A", lw=4)
        rrect(c, sx * 62 - 40, -30, 80, 60, 26); c.set_source_rgba(*hexc("#3A3348")); c.fill()
        c.new_path(); c.move_to(sx * 62 - 22, -14); c.line_to(sx * 62 - 6, -22); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(8); c.stroke()

def water(c, T=0.0):
    c.new_path(); c.move_to(-58, -90); c.line_to(58, -90); c.line_to(44, 95); c.line_to(-44, 95); c.close_path()
    c.set_source_rgba(*hexc("#E8F6FF", 0.9)); c.fill_preserve(); c.set_source_rgba(*hexc("#6B8FB0", 0.7)); c.set_line_width(6); c.stroke()
    lv = -30 + 4 * math.sin(T * 3)
    c.new_path(); c.move_to(-53, lv); c.curve_to(-20, lv - 8, 20, lv + 8, 53, lv); c.line_to(44, 92); c.line_to(-44, 92); c.close_path()
    c.set_source_rgba(*hexc("#7CC8F7", 0.85)); c.fill()
    for i, (x, y) in enumerate(((-15, 40), (18, 10), (0, 65))):
        rrect(c, x - 16, y - 16, 32, 32, 8); c.set_source_rgba(1, 1, 1, 0.75); c.fill()
    c.new_path(); c.move_to(20, -140); c.line_to(0, 20); c.set_source_rgba(*hexc("#FF8FA8")); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def raincoat(c, T=0.0):
    YEL, LN = "#FFCF3A", "#8A6A2A"
    # sleeves
    for sx in (-1, 1):
        c.save(); c.translate(sx * 62, -40); c.rotate(sx * 0.35)
        rrect(c, -22, 0, 44, 120, 20); fs(c, YEL, LN, lw=4); c.restore()
    # hood
    c.new_path(); c.arc(0, -78, 50, pi, 2 * pi); c.close_path(); fs(c, YEL, LN, lw=4)
    # body
    c.new_path(); c.move_to(-58, -70); c.line_to(58, -70); c.line_to(82, 110); c.line_to(-82, 110); c.close_path(); fs(c, YEL, LN, lw=4)
    c.new_path(); c.move_to(0, -70); c.line_to(0, 110); c.set_source_rgba(*hexc(LN, 0.5)); c.set_line_width(4); c.stroke()
    for y in (-30, 15, 60):
        c.new_path(); c.arc(14, y, 8, 0, 2 * pi); c.set_source_rgba(*hexc("#3D8BD9")); c.fill()
    for sx in (-1, 1):
        rrect(c, sx * 44 - 20, 50, 40, 30, 8); c.set_source_rgba(*hexc("#F0B92A")); c.fill()

def puddle(c, T=0.0):
    ellipse(c, 0, 50, 125, 38); c.set_source_rgba(*hexc("#7CC8F7")); c.fill()
    ellipse(c, 0, 50, 90, 24); c.set_source_rgba(*hexc("#A8DDF7")); c.fill()
    # boots jumping in
    hop = abs(math.sin(T * 3)) * 40
    for sx in (-1, 1):
        rrect(c, sx * 34 - 22, -80 - hop, 44, 90, 14); fs(c, "#E8504A", lw=4)
        ellipse(c, sx * 34 + sx * 10, 12 - hop, 34, 16); fs(c, "#E8504A", lw=4)
    k = 1 - hop / 40
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(8)
    for a in (-2.6, -2.0, -1.1, -0.5):
        c.new_path(); c.move_to(110 * math.cos(a), 40 + 60 * math.sin(a)); c.line_to(140 * math.cos(a), 40 + 85 * math.sin(a))
        c.set_source_rgba(*hexc("#4FA3E0", 0.9 * k)); c.stroke()

def scarf(c, T=0.0):
    """a striped scarf hanging over a peg, its ends fluttering a little"""
    fl = 8 * math.sin(T * 4)
    RED = "#E8504A"
    c.new_path(); c.arc(0, -95, 12, 0, 2 * pi); fs(c, "#8A5A3A", lw=3)
    for sx, ln in ((-1, 150), (1, 125)):
        x0 = sx * 34
        c.save(); c.translate(x0, -92); c.rotate(sx * 0.08 + 0.03 * math.sin(T * 4 + sx))
        rrect(c, -30, 0, 60, ln, 14); fs(c, RED, lw=4)
        for y in range(18, ln - 10, 34):
            c.new_path(); c.rectangle(-28, y, 56, 14); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(6); c.set_source_rgba(*hexc(RED))
        for j in range(5):
            c.new_path(); c.move_to(-24 + j * 12, ln); c.line_to(-24 + j * 12 + fl * 0.3, ln + 20); c.stroke()
        c.restore()
    c.new_path(); c.move_to(-64, -92); c.curve_to(-40, -128, 40, -128, 64, -92); c.line_to(4, -92); c.close_path(); fs(c, RED, lw=4)

def pinwheel(c, T=0.0, spin=1.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, 0); c.line_to(0, 150); c.set_source_rgba(*hexc("#8A5A3A")); c.set_line_width(12); c.stroke()
    c.save(); c.translate(0, -20); c.rotate(T * 5 * spin)
    for i, col in enumerate(("#E8504A", "#FFD24A", "#3D8BD9", "#4DB35E")):
        c.save(); c.rotate(i * pi / 2)
        c.new_path(); c.move_to(0, 0); c.line_to(0, -95); c.curve_to(50, -95, 75, -50, 0, 0); c.close_path(); fs(c, col, lw=4)
        c.restore()
    c.new_path(); c.arc(0, 0, 14, 0, 2 * pi); fs(c, "#FFFFFF", lw=4)
    c.restore()

def card(c, icon, label, col, T, b=0.0):
    rrect(c, -160, -160, 320, 320, 46); c.set_source_rgba(1, 1, 1, 0.94); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(8); c.stroke()
    c.save(); c.translate(0, -28); s = 1 + 0.1 * b; c.scale(s, s); icon(c, T); c.restore()
    fit_text(c, label, 0, 128, 54, 290, col)

def prop_card(ctx, x, y, icon, label, col, T, k, s=1.0, b=0.0):
    pop(ctx, x, y, k, s, lambda c: card(c, icon, label, col, T, b))

def bounce_ball(ctx, T, t, t0, k):
    if k <= 0: return
    h = abs(math.sin((t - t0) * pi * 1.2)) * 170
    ctx.push_group()
    ellipse(ctx, 650, 1500, 46 - h * 0.08, 10); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    ball(ctx, 650, 1455 - h, 45, T * 3)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k)

# ---------------- weather wheel ----------------
DX, DY, DR = 420, 740, 220
def wheel(ctx, T, ang, hi=-1):
    ctx.new_path(); ctx.arc(DX, DY, DR + 18, 0, 2 * pi); fs(ctx, "#FFFFFF", "#6B4A3A", lw=6)
    for i in range(3):
        a0 = -pi / 2 + i * 2 * pi / 3 - pi / 3; a1 = a0 + 2 * pi / 3
        ctx.new_path(); ctx.move_to(DX, DY); ctx.arc(DX, DY, DR, a0, a1); ctx.close_path()
        ctx.set_source_rgba(*hexc(("#FFF1B8", "#CFE6FA", "#CDEFE9")[i])); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(KCOL[i], 0.8)); ctx.set_line_width(5); ctx.stroke()
        am = (a0 + a1) / 2
        ctx.save(); ctx.translate(DX + DR * 0.6 * math.cos(am), DY + DR * 0.6 * math.sin(am))
        s = 0.62 * (1 + (0.15 + 0.05 * math.sin(T * 6)) * (i == hi)); ctx.scale(s, s)
        ICONS[i](ctx, T); ctx.restore()
    # arrow
    ctx.save(); ctx.translate(DX, DY); ctx.rotate(ang)
    ctx.new_path(); ctx.move_to(-16, 20); ctx.line_to(-12, -DR * 0.72); ctx.line_to(-34, -DR * 0.72); ctx.line_to(0, -DR * 0.95)
    ctx.line_to(34, -DR * 0.72); ctx.line_to(12, -DR * 0.72); ctx.line_to(16, 20); ctx.close_path(); fs(ctx, "#E8504A", lw=4)
    ctx.restore()
    ctx.new_path(); ctx.arc(DX, DY, 30, 0, 2 * pi); fs(ctx, "#FFD24A", lw=4)

def wheel_angle(t, spins):
    """spins: list of (t_start, t_stop, target index); the arrow spins, then settles on the target."""
    ang = 0.0
    for a, b, idx in spins:
        target = idx * 2 * pi / 3
        if t < a: break
        base = ang; goal = target + 2 * pi * 2
        while goal - base < 4 * pi: goal += 2 * pi
        p = ease_out(seq(t, a, b - a))
        ang = lerp(base, goal, p) if t < b else goal
    return ang

# ---------------- characters ----------------
def mattw(ctx, T, mo, left=0.25, right=0.25, hop=0.0, look=0.4, wave_on=0.0, s=1.0, x=MX):
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, MS * s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, hop=0.0, wave=None, s=1.0, x=BX):
    bunny(ctx, x, GROUND, BS * s, T, wave=wave, hop=hop, flip=True)

def bwave(T):
    return 2.3 + 0.3 * math.sin(T * 5)

POINT = pi * 0.68   # Matt points up at the window

# ---------------- scenes ----------------
def weather_state(s, t, sc):
    L = sc["lines"]
    st = dict(sun=1.0, gray=0.0, rain=0.0, wind=0.0, night=0.0, drops=0.0, leaves=0.0, rainbow=0.0)
    if s == 2:
        st.update(sun=0.7)
    elif s == 3:
        st.update(sun=lerp(0.35, 1.0, ease(seq(t, 0.3, 1.8))))
    elif s == 5:
        g = ease(seq(t, marks(sc, 0)[1] - 0.3, 2.0))
        st.update(gray=g, rain=ease(seq(t, L[1]["start"] - 0.4, 1.2)), drops=ease(seq(t, L[1]["start"], 2.0)))
    elif s in (6,):
        st.update(gray=1.0, rain=1.0, drops=1.0)
    elif s == 7:
        stop = 1 - ease(seq(t, 0.4, 1.4))
        w = ease(seq(t, marks(sc, 0)[1] - 0.2, 1.2))
        st.update(gray=stop, rain=stop, drops=stop, wind=w, leaves=ease(seq(t, L[1]["start"], 1.0)), sun=0.75)
    elif s == 8:
        st.update(wind=1.0, leaves=1.0, sun=0.75)
    elif s in (9, 10, 11):
        st.update(sun=0.8)
    elif s == 12:
        n = ease(seq(t, 0.3, 2.6))
        st.update(sun=1 - n, night=n)
    return st

def your_turn(ctx, t, T, sc, li, y=PY):
    """question pill + pink 'Your Turn!' + dots after the question line"""
    m = marks(sc, li)
    pills(ctx, t, [(TXT["yourturn"], YT, m[-1], sc["dur"] + 1)], y=y, size=70)
    dots(ctx, t, lend(sc, li))
    if t > m[-1]:
        p = 1 + 0.08 * math.sin(T * 5)
        ctx.save(); ctx.translate(WX, WY); ctx.scale(p, p)
        ctx.new_path(); ctx.arc(0, 0, 95, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.85 * kfrom(t, m[-1], 0.4)); ctx.fill()
        ctx.push_group(); text(ctx, "?", 0, 50, 150, YT); ctx.pop_group_to_source(); ctx.paint_with_alpha(kfrom(t, m[-1], 0.4))
        ctx.restore()

def answer(ctx, t, T, T0, sc, i, word, praise):
    """'Let's see... Sunny! Great job!' opening of an answer scene"""
    m = marks(sc, 0)
    prop_card(ctx, WX, WY, ICONS[i], TXT[["sunny", "rainy", "windy"][i]], KCOL[i], T,
              kfrom(t, m[1] - 0.15, 0.45) * (1 - ramp(t, sc["lines"][1]["start"] - 0.3, sc["lines"][1]["start"] + 0.1)), 1.15, beat(t, [m[1]], 0.7))
    burst(ctx, WX, WY, seq(t, m[1] - 0.05, 0.7), KCOL[i], 190)
    pills(ctx, t, [(TXT["letssee"], PURP, 0.5, m[1] - 0.05), (word, KCOL[i], m[1], m[2] - 0.05), (praise, GREEN, m[2], sc["lines"][1]["start"] + 0.3)], y=PY, size=72)
    if t > m[2]: sparkles(ctx, T, T0 + m[2], WX, WY, 260, n=8, life=2.0)

def examples(ctx, t, T, sc, li, items, y=765):
    """props pop in a row over the window on the marks of line li; items: (icon, label, col, mark index)"""
    m = marks(sc, li)
    n = len(items)
    for j, (icon, lab, col, mi) in enumerate(items):
        x = 540 + (j - (n - 1) / 2) * 330
        prop_card(ctx, x, y, icon, lab, col, T, kfrom(t, m[mi] - 0.1, 0.45), 0.95, beat(t, [m[mi]], 0.7))

def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    st = weather_state(s, t, sc)
    treehouse(ctx, T, st["night"] * 0.6)
    sky_view(ctx, T, **st)
    if s == 1:
        # hook: a big bright sun pops up in the window; three weather bubbles pop around it
        s1 = L[1]["start"]; s2 = L[2]["start"]
        k = kfrom(t, 0.05, 0.6)
        glow(ctx, WX, WY, 330, 0.8 * k, T, "#FFF2B0")
        pop(ctx, WX, WY + 10, k, 1.55, lambda c: sun_icon(c, T))
        for j, (x, y) in enumerate(((210, 700), (870, 700), (540, 1105))):
            kk = kfrom(t, 0.35 + j * 0.3, 0.5)
            def bub(c, j=j):
                c.new_path(); c.arc(0, 0, 118, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.93); c.fill_preserve()
                c.set_source_rgba(*hexc(KCOL[j])); c.set_line_width(8); c.stroke()
                c.save(); c.scale(0.72, 0.72); ICONS[j](c, T); c.restore()
            pop(ctx, x, y + 8 * math.sin(T * 2 + j), kk * (1 - ramp(t, s2 - 0.3, s2 + 0.2)) if j == 2 else kk, 0.95, bub)
        if t > 0.6: sparkles(ctx, T, T0 + 0.6, WX, WY, 340, n=10, life=2.0)
        titles(ctx, t, [(TXT["title"], TEAL, 0.0)])
        pills(ctx, t, [(TXT["three"], PURP, s2, dur + 1)], y=PY, size=62)
        mattw(ctx, T, mo, wave_on=1 - ramp(t, s1 + 1.2, s1 + 1.7), hop=hop_at(t, s1 + 0.2, 10, 1.0), look=0.5)
        bunny_t(ctx, T, hop=hop_at(t, 0.6, 14, 1.4) + hop_at(t, s2 + 0.2, 14, 1.2), wave=bwave(T) if t > s2 else None)
    elif s == 2:
        m2 = marks(sc, 2); s1 = L[1]["start"]
        titles(ctx, t, [(TXT["intro_t"], TEAL, 0.0)])
        pills(ctx, t, [(TXT["sky"], PURP, 0.5, m2[1] - 0.2)], y=PY, size=58)
        glow(ctx, WX, WY, 330, 0.5 * ramp(t, s1, s1 + 0.4) * (1 - ramp(t, m2[1] - 0.5, m2[1])), T, "#FFFFFF")
        for j in range(3):
            x = 540 + (j - 1) * 330
            prop_card(ctx, x, 765, ICONS[j], TXT[["sunny", "rainy", "windy"][j]], KCOL[j], T, kfrom(t, m2[1 + j] - 0.1, 0.45), 0.95, beat(t, [m2[1 + j]], 0.7))
        point = ramp(t, s1, s1 + 0.4) * (1 - ramp(t, lend(sc, 1), lend(sc, 1) + 0.4))
        mattw(ctx, T, mo, right=lerp(0.25, POINT, point), look=0.6, hop=hop_at(t, m2[3], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, s1 + 0.2, 10, 1.0) + hop_at(t, m2[3], 14, 1.2))
    elif s == 3:
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        glow(ctx, WX + 130, WY - 110, 230, 0.6 * ramp(t, m0[1], m0[1] + 0.6), T, "#FFF2B0")
        pills(ctx, t, [(TXT["bright"], GOLD, m0[1], m1[1] - 0.05), (TXT["warm"], ORNG, m1[1], L[2]["start"] - 0.05)], y=PY, size=66)
        your_turn(ctx, t, T, sc, 2)
        s2 = L[2]["start"]
        mattw(ctx, T, mo, right=lerp(0.25, POINT, ramp(t, m0[0], m0[0] + 0.4) * (1 - ramp(t, m0[1] + 1.2, m0[1] + 1.6))),
              left=0.25 + 0.6 * ramp(t, s2, s2 + 0.3), look=0.5)
        bunny_t(ctx, T, hop=hop_at(t, m1[1], 8, 1.0), wave=bwave(T) if t > lend(sc, 2) else None)
    elif s == 4:
        m1 = marks(sc, 1); m2 = marks(sc, 2); s2 = L[2]["start"]
        answer(ctx, t, T, T0, sc, 0, TXT["sunny_x"], TXT["great"])
        a = 1 - ramp(t, s2 - 0.2, s2 + 0.2)
        if a > 0:
            ctx.push_group()
            examples(ctx, t, T, sc, 1, [(sunglasses, TXT["sunglasses"], SUNC, 1), (water, TXT["water"], BLUE, 2)])
            ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
        pills(ctx, t, [(TXT["ball"], ORNG, m2[1], dur + 1)], y=PY, size=66)
        bounce_ball(ctx, T, t, s2, ramp(t, s2, s2 + 0.4))
        mattw(ctx, T, mo, look=0.5, hop=hop_at(t, marks(sc, 0)[1], 12, 1.2),
              right=0.25 + 0.6 * beat(t, [m1[1], m1[2]], 0.9))
        bunny_t(ctx, T, hop=hop_at(t, marks(sc, 0)[1], 14, 1.2) + 30 * beat(t, m2[1:], 0.6), x=BX + 20)
    elif s == 5:
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        pills(ctx, t, [(TXT["clouds"], "#6B7A90", m0[1], L[1]["start"] - 0.05)], y=PY, size=66)
        pill(ctx, 540, PY, TXT["patter"], RAINC, kfrom(t, m1[0], 0.4) * (1 - ramp(t, L[2]["start"] - 0.25, L[2]["start"])) * (1 + 0.08 * beat(t, m1, 0.5)), 66)
        your_turn(ctx, t, T, sc, 2)
        s2 = L[2]["start"]
        mattw(ctx, T, mo, look=0.5, right=lerp(0.25, POINT, ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, m0[1] + 1.4, m0[1] + 1.8))),
              left=0.25 + 0.6 * ramp(t, s2, s2 + 0.3))
        bunny_t(ctx, T, hop=8 * beat(t, m1, 0.5))
    elif s == 6:
        m1 = marks(sc, 1); s2 = L[2]["start"]
        answer(ctx, t, T, T0, sc, 1, TXT["rainy_x"], TXT["gotit"])
        a = 1 - ramp(t, s2 - 0.2, s2 + 0.2)
        if a > 0:
            ctx.push_group()
            examples(ctx, t, T, sc, 1, [(raincoat, TXT["raincoat"], GOLD, 1), (puddle, TXT["puddle"], BLUE, 2)])
            ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
        glow(ctx, WX, WY, 300, 0.35 * ramp(t, s2, s2 + 0.5), T, "#DDEEFF")
        pills(ctx, t, [(TXT["slide"], RAINC, s2 + 0.2, dur + 1)], y=PY, size=66)
        mattw(ctx, T, mo, look=0.5, hop=hop_at(t, marks(sc, 0)[1], 12, 1.2) + hop_at(t, m1[2], 16, 1.4),
              right=lerp(0.25, POINT, ramp(t, s2, s2 + 0.4)))
        bunny_t(ctx, T, hop=hop_at(t, marks(sc, 0)[1], 14, 1.2) + hop_at(t, m1[2], 18, 1.4))
    elif s == 7:
        m0 = marks(sc, 0); m1 = marks(sc, 1)
        pills(ctx, t, [(TXT["tree"], GREEN, m0[1], L[1]["start"] - 0.05), (TXT["swish"], WINDC, L[1]["start"], L[2]["start"] - 0.05)], y=PY, size=66)
        your_turn(ctx, t, T, sc, 2)
        s2 = L[2]["start"]
        mattw(ctx, T, mo, look=0.5, right=lerp(0.25, POINT, ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, L[1]["start"] + 1.0, L[1]["start"] + 1.4))),
              left=0.25 + 0.6 * ramp(t, s2, s2 + 0.3))
        bunny_t(ctx, T, hop=10 * beat(t, m1, 0.6))
    elif s == 8:
        m1 = marks(sc, 1); m2 = marks(sc, 2); s2 = L[2]["start"]
        answer(ctx, t, T, T0, sc, 2, TXT["windy_x"], TXT["welldone"])
        a = 1 - ramp(t, s2 - 0.2, s2 + 0.2)
        if a > 0:
            ctx.push_group()
            examples(ctx, t, T, sc, 1, [(scarf, TXT["scarf"], "#E8504A", 1), (lambda c, T: pinwheel(c, T, 1.0), TXT["pinwheel"], GREEN, 2)])
            ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
        k = kfrom(t, s2 - 0.2, 0.5)
        if k > 0:
            glow(ctx, WX, WY, 260, 0.6 * k, T, "#FFFFFF")
            pop(ctx, WX, WY + 10, k, 1.7, lambda c: pinwheel(c, T, 2.2))
        pills(ctx, t, [(TXT["round"], GREEN, m2[0], dur + 1)], y=PY, size=66)
        mattw(ctx, T, mo, look=0.5, hop=hop_at(t, marks(sc, 0)[1], 12, 1.2),
              left=0.25 + 0.5 * math.sin(T * 4) * ramp(t, s2, s2 + 0.3), right=0.25 - 0.5 * math.sin(T * 4) * ramp(t, s2, s2 + 0.3))
        bunny_t(ctx, T, hop=hop_at(t, marks(sc, 0)[1], 14, 1.2) + 14 * beat(t, m2, 0.7), wave=bwave(T) if t > s2 else None)
    elif s == 9:
        m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]
        titles(ctx, t, [(TXT["prac_t"], PURP, 0.0)])
        pills(ctx, t, [(TXT["look"], PURP, m0[1], m1[0] - 0.2), (TXT["all3"], GREEN, s2, dur + 1)], y=PY, size=66)
        for j in range(3):
            q = m1[2 * j]; a_ = m1[2 * j + 1]
            x = 540 + (j - 1) * 330
            on = kfrom(t, q - 0.15, 0.45)
            def qcard(c, j=j):
                rrect(c, -160, -160, 320, 320, 46); c.set_source_rgba(1, 1, 1, 0.94); c.fill_preserve()
                c.set_source_rgba(*hexc(KCOL[j])); c.set_line_width(8); c.stroke()
                c.save(); c.translate(0, -28); ICONS[j](c, T); c.restore()
                if t >= a_ - 0.05:
                    fit_text(c, TXT[["sunny_x", "rainy_x", "windy_x"][j]], 0, 128, 56, 290, KCOL[j])
                else:
                    text(c, "?", 0, 138, 70, YT)
            pop(ctx, x, 765, on, 0.95 * (1 + 0.08 * beat(t, [a_], 0.7)), qcard)
            burst(ctx, x, 765, seq(t, a_ - 0.05, 0.7), KCOL[j], 170)
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 765, 420, n=12, life=2.2)
        mattw(ctx, T, mo, look=0.5, hop=hop_at(t, s2, 14, 1.6), left=0.25 + 2.3 * ramp(t, s2, s2 + 0.4), right=0.25 + 2.3 * ramp(t, s2, s2 + 0.4))
        bunny_t(ctx, T, hop=8 * beat(t, m1[1::2], 0.6) + hop_at(t, s2, 16, 1.6))
    elif s == 10:
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        titles(ctx, t, [(TXT["wheel_t"], ORNG, 0.0)])
        k = kfrom(t, 0.2, 0.6)
        ang = wheel_angle(t, [(m1[0], m1[1] + 0.1, 1)])
        hi = 1 if t >= m1[1] else -1
        ctx.save(); ctx.translate(DX, DY); sc_ = 0.6 + 0.4 * k; ctx.scale(sc_, sc_); ctx.translate(-DX, -DY)
        ctx.push_group(); wheel(ctx, T, ang, hi); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.5)); ctx.restore()
        prop_card(ctx, 830, 740, raincoat, TXT["raincoat"], GOLD, T, kfrom(t, m2[1] - 0.2, 0.45), 0.75, beat(t, [m2[1]], 0.7))
        pills(ctx, t, [(TXT["spin"], ORNG, m1[0], m1[1] - 0.05), (TXT["rainy_x"], RAINC, m1[2], dur + 1)], y=PY, size=70)
        burst(ctx, DX, DY, seq(t, m1[2] - 0.05, 0.7), RAINC, 260)
        if t > m2[1]: sparkles(ctx, T, T0 + m2[1], 830, 740, 180, n=6, life=2.0)
        mattw(ctx, T, mo, look=0.5, hop=hop_at(t, m1[2], 10, 1.0),
              right=lerp(0.25, POINT, ramp(t, m1[0], m1[0] + 0.3) * (1 - ramp(t, m1[2] + 0.6, m1[2] + 1.0))))
        bunny_t(ctx, T, hop=hop_at(t, m1[2], 14, 1.2))
    elif s == 11:
        m1 = marks(sc, 1); s2 = L[2]["start"]
        titles(ctx, t, [(TXT["rem_t"], TEAL, 0.0)])
        for j in range(3):
            k = kfrom(t, m1[2 * j] - 0.15, 0.45)
            b = beat(t, [m1[2 * j], m1[2 * j + 1]], 0.7)
            def rcard(c, j=j):
                rrect(c, -330, -72, 660, 144, 60); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
                c.set_source_rgba(*hexc(KCOL[j])); c.set_line_width(8); c.stroke()
                c.save(); c.translate(-250, 0); c.scale(0.5, 0.5); ICONS[j](c, T); c.restore()
                fit_text(c, TXT[["sunny", "rainy", "windy"][j]], 40, -8, 60, 420, KCOL[j])
                if t >= m1[2 * j + 1] - 0.1:
                    fit_text(c, TXT["rem"][j], 40, 48, 40, 420, "#5A4E60")
            pop(ctx, 540, 590 + j * 145, k, 0.95 + 0.05 * b, rcard)
        pills(ctx, t, [(TXT["fun"], PURP, s2, dur + 1)], y=995, size=56)
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 1230, 260, n=8, life=2.2)
        mattw(ctx, T, mo, look=0.5, hop=hop_at(t, s2, 12, 1.6), left=0.25 + 2.3 * ramp(t, s2, s2 + 0.4), right=0.25 + 2.3 * ramp(t, s2, s2 + 0.4))
        bunny_t(ctx, T, hop=6 * beat(t, m1, 0.5) + hop_at(t, s2, 14, 1.6))
    elif s == 12:
        m0 = marks(sc, 0); s1 = L[1]["start"]
        titles(ctx, t, [(TXT["bye_t"], TEAL, 0.0)])
        pills(ctx, t, [(TXT["night"], PURP, m0[1], dur + 1)], y=PY, size=66)
        floating_hearts(ctx, T, T0 + s1 + 0.5, 540, 1330, n=5, life=2.6)
        mattw(ctx, T, mo, look=0.5, wave_on=ramp(t, s1 - 0.2, s1 + 0.2))
        bunny_t(ctx, T, wave=bwave(T) if t > s1 else None, hop=hop_at(t, s1 + 0.3, 10, 1.2))
