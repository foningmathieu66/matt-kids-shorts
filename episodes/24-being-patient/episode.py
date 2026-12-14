"""Episode 24: Being Patient with Matt — a lesson with examples in a cozy kitchen.
Matt and Bunny bake cookies and learn patience tricks while they wait: take a big,
slow breath (a bubble grows and shrinks), count slowly to five, and do something
fun while you wait (drawing while the cocoa cools). Then they wait their turn
for the sprinkles ("I can wait!"), play a Wait-and-Go statue game, and share
the cookies."""
from lib import *

TITLE = "Being Patient with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn|how to be patient!"),
    (1, N, "Being patient means|waiting calmly."),
    (2, N, "Matt and Bunny made cookies!|Into the oven they go."),
    (2, M, "Now we wait!"),
    (2, N, "Bunny wants a cookie now!|But cookies need time to bake."),
    (3, N, "Here is a patience trick.|Take a big, slow breath."),
    (3, N, "Your turn!|Breathe in...|and out.|Once more.|In...|and out."),
    (4, N, "Ahh, so calm.|Great job!"),
    (4, N, "Another trick.|Count slowly to five."),
    (4, N, "Your turn!|One,|two,|three,|four,|five."),
    (5, N, "Ding!|The cookies are ready!"),
    (5, N, "They need to cool down.|Let's wait a little more."),
    (5, M, "Waiting is worth it!"),
    (6, N, "Now, warm cocoa!|It is too hot to drink."),
    (6, N, "One more trick.|Do something fun while you wait."),
    (6, N, "Bunny draws a sun.|Matt draws a heart.|So much fun!"),
    (7, N, "Now the cocoa is just right.|Yummy!"),
    (7, N, "Time for sprinkles!|Bunny goes first."),
    (7, M, "I can wait for my turn."),
    (7, N, "Thank you, Bunny!|Now it's Matt's turn."),
    (8, N, "When we wait, we can say:|I can wait!"),
    (8, N, "Your turn!|Say it with Matt!"),
    (8, M, "I can wait!"),
    (8, N, "Great job!"),
    (9, N, "Let's play a game!|Wait and Go!"),
    (9, N, "When you hear wait,|stand still like a statue."),
    (9, N, "Wait...|wait...|wait...|Go! Jump!"),
    (10, N, "Again!|Wait...|wait...|Go! Clap!"),
    (10, N, "You waited so well!"),
    (10, N, "Now, a cookie for everyone!|Yummy!"),
    (11, N, "Let's remember!"),
    (11, N, "Breathe slowly.|Count to five.|Do something fun.|Wait your turn."),
    (11, M, "You are so patient!"),
    (12, N, "Bye-bye, cookies!|Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Be Patient!", hook="What's in the oven?", patient="Be patient!", calm="Wait calmly",
    cookies_t="Cookie Time!", wait_t="Now We Wait!", made="We made cookies!", into="Into the oven!",
    nowwait="Now we wait!", cookienow="Cookie now?", needtime="Cookies need time",
    trick_t="Patience Trick!", yourturn="Your Turn!", trick="A patience trick", breath="Big, slow breath",
    inb="Breathe in...", outb="...and out", once="Once more!",
    great_t="Great Job!", calm_t="Ahh, so calm", great="Great job!", trick2="Another trick!", count5="Count to five",
    nums=["One", "Two", "Three", "Four", "Five"],
    ding_t="Ding!", cool_t="Cooling Down", worth_t="Worth It!", ding="Ding!", ready="Cookies are ready!",
    cool="They need to cool", little="Wait a little more", worth="Waiting is worth it!",
    cocoa_t="Warm Cocoa", cocoa="Warm cocoa!", toohot="Too hot to drink!", trick3="One more trick!",
    fun="Do something fun!", sun="Bunny draws a sun", heart="Matt draws a heart", somuch="So much fun!",
    yummy_t="Yummy!", sprinkle_t="Sprinkles!", justright="Just right!", yummy="Yummy!", sprinkles="Time for sprinkles!",
    bunnyturn="Bunny goes first", icanwait="I can wait!", thanks="Thank you, Bunny!", mattturn="Matt's turn!",
    say_t="Say It!", whenwait="When we wait...", saywith="Say it with Matt!",
    game_t="Wait and Go!", game="Let's play a game!", statue="Stand still like a statue", wait_p="Wait...",
    gojump="Go! Jump!", again="Again!", goclap="Go! Clap!", well="You waited so well!", everyone="A cookie for everyone!",
    wait_s="WAIT", go_s="GO!",
    rem_t="Let's Remember!", rem=["Breathe slowly", "Count to five", "Do something fun", "Wait your turn"],
    rem_c=["Breathe slowly", "Count to five", "Do something fun", "Wait your turn"],
    sopatient="You are so patient!", bye_t="Bye-Bye, Friends!", bye="Bye-bye, cookies!",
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
    tw = min(ctx.text_extents(w).x_advance, 640)
    rrect(ctx, -tw / 2 - 34, -size * 0.92, tw + 68, size * 1.45, size * 0.72); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    fit_text(ctx, w, 0, size * 0.18, size, 640, col)

def pill(ctx, x, y, w, col, k, size=58):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k)
    ctx.push_group(); word_pill(ctx, w, col, size); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def pills(ctx, t, items, y=660, size=62, x=540):
    """items: (label, color, t_in, t_out) shown one after another in the same spot."""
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

def titles(ctx, t, items):
    """items: (label, color, t_on); each title replaces the one before it."""
    for i, (lab, col, a) in enumerate(items):
        b = items[i + 1][2] if i + 1 < len(items) else 1e9
        if not (a <= t < b): continue
        ctx.push_group(); title(ctx, lab, (t - a + 0.1) if a > 0 else 5.0, col); ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - ramp(t, b - 0.4, b))

def beat_hop(t, ms, amp=12):
    return amp * beat(t, ms, 0.45)

# ---------------- colors and layout ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, RED, BROWN, PURP = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                      "#E89A12", "#D9483B", "#9A5B2E", "#8A5CC8")
MX, MS = 170, 0.7
BX, BS = 880, 0.5
OX0, OX1, OTOP, OBOT = 370, 710, 880, 1440     # the big oven
HGX, HGY = 540, 780                             # hourglass spot (above the oven)

def mattw(ctx, T, t, mo, x=None, s=None, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None):
    bunny(ctx, x, GROUND, s, T, wave=wave, hop=hop, flip=True)

# ---------------- props ----------------
def cookie(c, r=40, bake=1.0, sprinkle=None, T=0.0):
    """bake 0 = pale dough, 1 = golden cookie. sprinkle: (amount 0..1, colors)."""
    dough, gold = hexc("#F6E3B8"), hexc("#E2A75A")
    col = tuple(dough[i] + (gold[i] - dough[i]) * bake for i in range(3))
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(*col, 1); c.fill_preserve()
    c.set_source_rgba(*hexc("#A8692E", 0.6 + 0.3 * bake)); c.set_line_width(max(3, r * 0.08)); c.stroke()
    c.new_path(); c.arc(-r * 0.25, -r * 0.3, r * 0.35, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.15); c.fill()
    for (x, y) in ((-0.4, -0.2), (0.3, -0.35), (0.05, 0.25), (-0.25, 0.45), (0.45, 0.2)):
        ellipse(c, x * r, y * r, r * 0.12, r * 0.1, x * 2); c.set_source_rgba(*hexc("#5A3420")); c.fill()
    if sprinkle:
        amt, cols = sprinkle
        n = int(26 * amt)
        for i in range(n):
            a = i * 2.39996; rr = r * 0.78 * math.sqrt((i * 0.618) % 1)
            x, y = rr * math.cos(a), rr * math.sin(a)
            c.save(); c.translate(x, y); c.rotate(i * 1.3)
            rrect(c, -r * 0.09, -r * 0.03, r * 0.18, r * 0.06, r * 0.03); c.set_source_rgba(*hexc(cols[i % len(cols)])); c.fill()
            c.restore()

def tray(c, bake, T=0.0, steam=0.0):
    rrect(c, -150, -20, 300, 40, 14); fs(c, "#C9CED6", "#6E7580", 4)
    for j, x in enumerate((-100, 0, 100)):
        draw_at(c, x, -30, lambda cc: cookie(cc, 40, bake), 1.0)
    if steam > 0:
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for j, x in enumerate((-100, 0, 100)):
            c.new_path()
            for i in range(20):
                yy = -80 - i * 6
                xx = x + 10 * math.sin(yy * 0.06 + T * 3 + j)
                c.line_to(xx, yy)
            c.set_source_rgba(1, 1, 1, 0.75 * steam); c.set_line_width(8); c.stroke()

def oven(ctx, T, on=0.0, bake=0.0, has_tray=True, ding=0.0):
    x0, x1, top, bot = OX0, OX1, OTOP, OBOT
    w = x1 - x0; cx = (x0 + x1) / 2
    # body
    rrect(ctx, x0 + 8, top + 10, w, bot - top, 26); ctx.set_source_rgba(0, 0, 0, 0.10); ctx.fill()
    rrect(ctx, x0, top, w, bot - top, 26); fs(ctx, "#FFFFFF", "#7C8794", 6)
    # stove top with two soft burners
    rrect(ctx, x0 - 10, top - 18, w + 20, 30, 12); fs(ctx, "#5D6672", "#3B424C", 4)
    for bx in (cx - 85, cx + 85):
        ellipse(ctx, bx, top - 22, 52, 10); ctx.set_source_rgba(*hexc("#3B424C")); ctx.fill()
    # control panel: knobs and a little light
    rrect(ctx, x0 + 20, top + 22, w - 40, 64, 16); ctx.set_source_rgba(*hexc("#E8EDF3")); ctx.fill()
    for kx in (x0 + 70, x0 + 140, x1 - 140, x1 - 70):
        ctx.new_path(); ctx.arc(kx, top + 54, 20, 0, 2 * pi); fs(ctx, "#FFFFFF", "#6E7580", 4)
        ctx.new_path(); ctx.move_to(kx, top + 54); ctx.line_to(kx, top + 38); ctx.set_source_rgba(*hexc("#6E7580")); ctx.set_line_width(5); ctx.stroke()
    lc = "#FF9A3C" if on > 0.5 else "#C9CED6"
    if ding > 0:
        glow(ctx, cx, top + 54, 46, ding, T, "#FFE066")
        lc = "#FFD23F"
    ctx.new_path(); ctx.arc(cx, top + 54, 14, 0, 2 * pi); fs(ctx, lc, "#6E7580", 3)
    # door handle
    rrect(ctx, x0 + 50, top + 108, w - 100, 20, 10); fs(ctx, "#C9CED6", "#6E7580", 4)
    # window
    wx0, wy0, ww, wh = x0 + 40, top + 150, w - 80, 300
    rrect(ctx, wx0, wy0, ww, wh, 22); ctx.set_source_rgba(*hexc("#5E5872")); ctx.fill()
    if on > 0:
        g = cairo.RadialGradient(cx, wy0 + wh / 2, 10, cx, wy0 + wh / 2, ww * 0.7)
        g.add_color_stop_rgba(0, 1.0, 0.82, 0.45, 0.95 * on); g.add_color_stop_rgba(1, 1.0, 0.6, 0.3, 0.55 * on)
        rrect(ctx, wx0, wy0, ww, wh, 22); ctx.set_source(g); ctx.fill()
    # rack and tray
    ctx.new_path(); ctx.move_to(wx0 + 10, wy0 + 205); ctx.line_to(wx0 + ww - 10, wy0 + 205)
    ctx.set_source_rgba(*hexc("#8A8F99")); ctx.set_line_width(5); ctx.stroke()
    if has_tray:
        draw_at(ctx, cx, wy0 + 190, lambda c: tray(c, bake), 0.82)
    rrect(ctx, wx0, wy0, ww, wh, 22); ctx.set_source_rgba(*hexc("#7C8794")); ctx.set_line_width(7); ctx.stroke()
    ctx.new_path(); ctx.move_to(wx0 + 30, wy0 + 30); ctx.line_to(wx0 + 90, wy0 + 30)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(8); ctx.stroke()
    # little feet
    for fx in (x0 + 40, x1 - 40):
        rrect(ctx, fx - 20, bot - 4, 40, 14, 6); ctx.set_source_rgba(*hexc("#5D6672")); ctx.fill()

def hourglass(c, p, T=0.0, s=1.0):
    """p = how much sand has fallen (0..1)."""
    c.save(); c.scale(s, s)
    for y in (-92, 92):
        rrect(c, -70, y - 12, 140, 24, 10); fs(c, "#B97A45", "#7A4E30", 4)
    for x in (-58, 58):
        rrect(c, x - 6, -84, 12, 168, 5); fs(c, "#C98D55", "#7A4E30", 3)
    def bulb():
        c.new_path(); c.move_to(-44, -80); c.curve_to(-44, -30, -8, -14, -8, 0); c.curve_to(-8, 14, -44, 30, -44, 80)
        c.line_to(44, 80); c.curve_to(44, 30, 8, 14, 8, 0); c.curve_to(8, -14, 44, -30, 44, -80); c.close_path()
    bulb(); c.set_source_rgba(*hexc("#E6F4FF", 0.85)); c.fill()
    c.save(); bulb(); c.clip()
    top_h = 70 * (1 - p); bot_h = 70 * p
    if top_h > 1:
        c.new_path(); c.rectangle(-50, -10 - top_h, 100, top_h); c.set_source_rgba(*hexc("#F7C548")); c.fill()
    if bot_h > 1:
        c.new_path(); c.move_to(-50, 80); c.line_to(-50, 80 - bot_h * 0.6); c.curve_to(-20, 80 - bot_h * 1.2, 20, 80 - bot_h * 1.2, 50, 80 - bot_h * 0.6)
        c.line_to(50, 80); c.close_path(); c.set_source_rgba(*hexc("#F7C548")); c.fill()
    if 0.01 < p < 0.99:
        for i in range(6):
            yy = (i * 14 + T * 60) % 80
            c.new_path(); c.arc(0, yy, 3, 0, 2 * pi); c.set_source_rgba(*hexc("#E8A92A")); c.fill()
    c.restore()
    bulb(); c.set_source_rgba(*hexc("#7FA7C8")); c.set_line_width(4); c.stroke()
    c.restore()

def mug(c, col, steam, T, seed=0):
    rrect(c, -55, -60, 110, 120, 22); fs(c, col, "#4A3B35", 5)
    c.new_path(); c.arc(62, 0, 28, -pi / 2, pi / 2); c.set_source_rgba(*hexc("#4A3B35", 0.55)); c.set_line_width(17); c.stroke()
    c.new_path(); c.arc(62, 0, 28, -pi / 2, pi / 2); c.set_source_rgba(*hexc(col)); c.set_line_width(11); c.stroke()
    ellipse(c, 0, -58, 50, 12); c.set_source_rgba(*hexc("#8B5A3C")); c.fill()
    heart(c, 0, 4, 16); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    if steam > 0:
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for j in (-1, 0, 1):
            c.new_path()
            for i in range(18):
                yy = -80 - i * 7
                c.line_to(j * 24 + 10 * math.sin(yy * 0.07 + T * 3 + j + seed), yy)
            c.set_source_rgba(1, 1, 1, 0.85 * steam); c.set_line_width(9); c.stroke()

def paper(c, kind, p, T=0.0):
    c.save(); c.rotate(-0.04 if kind == "sun" else 0.04)
    rrect(c, -125, -105, 250, 210, 14); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    rrect(c, -130, -112, 250, 210, 14); fs(c, "#FFFFFF", "#9C8E86", 4)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if kind == "sun":
        if p > 0:
            c.new_path(); c.arc(-5, -7, 42, -pi / 2, -pi / 2 + 2 * pi * min(1, p * 1.6))
            c.set_source_rgba(*hexc("#F2A516")); c.set_line_width(10); c.stroke()
        if p > 0.6:
            c.new_path(); c.arc(-5, -7, 34, 0, 2 * pi); c.set_source_rgba(*hexc("#FFD23F", min(1, (p - 0.6) * 4))); c.fill()
        n = int(max(0, (p - 0.45) / 0.55) * 8 + 0.001)
        for i in range(n):
            a = i * pi / 4
            c.new_path(); c.move_to(-5 + 56 * math.cos(a), -7 + 56 * math.sin(a)); c.line_to(-5 + 80 * math.cos(a), -7 + 80 * math.sin(a))
            c.set_source_rgba(*hexc("#F2A516")); c.set_line_width(9); c.stroke()
    else:
        if p > 0:
            pts = []
            for i in range(61):
                a = i / 60 * 2 * pi
                x = 16 * math.sin(a) ** 3; y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
                pts.append((x * 4.4 - 5, y * 4.4 - 8))
            m = max(2, int(61 * min(1, p * 1.3)))
            if p > 0.75:
                c.new_path()
                for x, y in pts: c.line_to(x, y)
                c.close_path(); c.set_source_rgba(*hexc("#FF8FA8", min(1, (p - 0.75) * 4))); c.fill()
            c.new_path()
            for x, y in pts[:m]: c.line_to(x, y)
            c.set_source_rgba(*hexc("#D9467A")); c.set_line_width(10); c.stroke()
    c.restore()

def crayon(c, col):
    c.save(); c.rotate(0.6)
    rrect(c, -12, -60, 24, 100, 6); fs(c, col, "#4A3B35", 3)
    c.new_path(); c.move_to(-12, -60); c.line_to(0, -86); c.line_to(12, -60); c.close_path(); fs(c, col, "#4A3B35", 3)
    rrect(c, -12, -30, 24, 40, 4); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
    c.restore()

def shaker(c, col):
    rrect(c, -38, -50, 76, 110, 18); fs(c, "#E9F6FF", "#7FA7C8", 4)
    c.save(); rrect(c, -38, -50, 76, 110, 18); c.clip()
    for i in range(40):
        x = -30 + (i * 37) % 60; y = 0 + (i * 53) % 55
        c.save(); c.translate(x, y); c.rotate(i)
        rrect(c, -7, -2.5, 14, 5, 2.5); c.set_source_rgba(*hexc(("#FF6F91", "#6EC6FF", "#FFD23F", "#7ED67A")[i % 4])); c.fill(); c.restore()
    c.restore()
    rrect(c, -40, -74, 80, 30, 10); fs(c, col, "#4A3B35", 4)
    for x in (-18, 0, 18):
        c.new_path(); c.arc(x, -66, 4, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()

def plate(c, n=3, T=0.0, sprinkle=None):
    ellipse(c, 0, 10, 170, 44); fs(c, "#FFFFFF", "#9FB6CC", 5)
    ellipse(c, 0, 6, 120, 28); c.set_source_rgba(*hexc("#EEF5FC")); c.fill()
    xs = {1: [0], 2: [-55, 55], 3: [-80, 0, 80]}[n]
    for j, x in enumerate(xs):
        draw_at(c, x, (-30 if n == 1 else -16) - (20 if j == 1 and n == 3 else 0), lambda cc: cookie(cc, 82 if n == 1 else 48, 1.0, sprinkle, T), 1.0)

def sign(c, kind, T=0.0):
    col = ORNG if kind == "wait" else GREEN
    c.new_path(); c.arc(6, 8, 132, 0, 2 * pi); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    c.new_path(); c.arc(0, 0, 132, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 1); c.set_line_width(12); c.stroke()
    if kind == "wait":
        for x in (-26, 26):
            rrect(c, x - 14, -66, 28, 84, 12); c.set_source_rgba(1, 1, 1, 1); c.fill()
        fit_text(c, TXT["wait_s"], 0, 78, 46, 200, "#FFFFFF")
    else:
        c.new_path(); c.move_to(-50, -60); c.line_to(54, -10); c.line_to(-50, 40); c.close_path(); c.set_source_rgba(1, 1, 1, 1); c.fill()
        fit_text(c, TXT["go_s"], 0, 92, 50, 200, "#FFFFFF")

def breath_bubble(ctx, T, k, size, col="#9FD8FF"):
    if k <= 0: return
    r = 70 + 90 * size
    ctx.push_group()
    ctx.new_path(); ctx.arc(540, 820, r + 16, 0, 2 * pi); ctx.set_source_rgba(*hexc(col, 0.35)); ctx.fill()
    ctx.new_path(); ctx.arc(540, 820, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#E9F6FF")); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(BLUE)); ctx.set_line_width(7); ctx.stroke()
    ctx.new_path(); ctx.arc(540 - r * 0.35, 820 - r * 0.4, r * 0.16, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k))

def count_dots(ctx, T, t, ms, k_all=1.0):
    xs = [160, 350, 540, 730, 920]
    for j in range(5):
        k = kfrom(t, ms[j] - 0.1, 0.45) * k_all
        lit = beat(t, [ms[j] + 0.15], 0.8)
        if lit > 0: glow(ctx, xs[j], 820, 100, lit, T)
        def d(c, j=j):
            c.new_path(); c.arc(0, 0, 76, 0, 2 * pi); c.set_source_rgba(*hexc(DOTC[j])); c.fill_preserve()
            c.set_source_rgba(1, 1, 1, 1); c.set_line_width(9); c.stroke()
            text(c, str(j + 1), 0, 34, 96, "#FFFFFF")
        pop(ctx, xs[j], 820 - 20 * lit, k, 1.0 + 0.1 * lit, d)

DOTC = ["#E8504A", "#F2A516", "#3FA34D", "#2F78C4", "#8A5CC8"]

# ---------------- the kitchen ----------------
TILE_C = ["#FFFFFF", "#DFF1F6"]
def kitchen(ctx, T, table=False):
    g = cairo.LinearGradient(0, 0, 0, 1200)
    g.add_color_stop_rgb(0, *hexc("#FFF4DC")[:3]); g.add_color_stop_rgb(1, *hexc("#FCE6C6")[:3])
    ctx.set_source(g); ctx.paint()
    # soft wallpaper dots
    for i in range(70):
        x = (i * 157) % 1080 + 30; y = (i * 97) % 1000 + 60
        ctx.new_path(); ctx.arc(x, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F4D2A8", 0.6)); ctx.fill()
    # window with a sunny garden (right)
    wx, wy, ww, wh = 735, 700, 290, 270
    rrect(ctx, wx - 16, wy - 16, ww + 32, wh + 32, 24); fs(ctx, "#FFFFFF", "#B98A5E", 5)
    sky = cairo.LinearGradient(0, wy, 0, wy + wh); sky.add_color_stop_rgb(0, *hexc("#9ED8FF")[:3]); sky.add_color_stop_rgb(1, *hexc("#DFF4FF")[:3])
    ctx.save(); rrect(ctx, wx, wy, ww, wh, 14); ctx.clip(); ctx.set_source(sky); ctx.paint()
    ctx.new_path(); ctx.arc(wx + 220, wy + 70, 34, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    cx_ = wx + (60 + T * 8) % 380 - 60
    ctx.set_source_rgba(1, 1, 1, 0.95)
    for dx, dy, r in ((0, 0, 26), (26, -10, 30), (54, 0, 26)):
        ctx.new_path(); ctx.arc(cx_ + dx, wy + 120 + dy, r, 0, 2 * pi); ctx.fill()
    ctx.new_path(); ctx.move_to(wx, wy + wh); ctx.curve_to(wx + 80, wy + 190, wx + 200, wy + 200, wx + ww, wy + 210)
    ctx.line_to(wx + ww, wy + wh); ctx.close_path(); ctx.set_source_rgba(*hexc("#8ED17F")); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.move_to(wx + ww / 2, wy); ctx.line_to(wx + ww / 2, wy + wh); ctx.move_to(wx, wy + wh / 2); ctx.line_to(wx + ww, wy + wh / 2)
    ctx.set_source_rgba(*hexc("#FFFFFF")); ctx.set_line_width(12); ctx.stroke()
    # curtains
    for side in (-1, 1):
        x = wx + (ww / 2) + side * (ww / 2 + 6)
        ctx.new_path(); ctx.move_to(x, wy - 30); ctx.line_to(x - side * 60, wy - 30); ctx.curve_to(x - side * 30, wy + 120, x - side * 70, wy + 200, x - side * 20, wy + wh + 20)
        ctx.line_to(x + side * 14, wy + wh + 20); ctx.close_path(); fs(ctx, "#FFB3C6", "#C9708A", 4)
    # shelf with jars (left)
    rrect(ctx, 40, 930, 300, 22, 8); fs(ctx, "#C98D55", "#7A4E30", 4)
    for j, (x, h, col, lid) in enumerate(((90, 100, "#FFE6A8", "#E8504A"), (180, 130, "#D9F2D0", "#3FA34D"), (270, 90, "#FFD3E0", "#2F78C4"))):
        rrect(ctx, x - 34, 930 - h, 68, h, 16); fs(ctx, col, "#9C8E86", 4)
        rrect(ctx, x - 38, 930 - h - 18, 76, 22, 8); fs(ctx, lid, "#4A3B35", 3)
    # hanging plant (top left)
    ctx.set_source_rgba(*hexc("#9C8E86")); ctx.set_line_width(3)
    for dx in (-30, 30):
        ctx.new_path(); ctx.move_to(190, 650); ctx.line_to(190 + dx, 760); ctx.stroke()
    rrect(ctx, 150, 760, 80, 60, 16); fs(ctx, "#E0742A", "#8E4A1A", 4)
    for i in range(5):
        a = pi * (0.15 + 0.175 * i)
        ellipse(ctx, 190 + 70 * math.cos(a) * 0.9, 770 + 40 * math.sin(a) - 30, 26, 12, a - pi / 2 + 0.1 * math.sin(T + i))
        fs(ctx, "#6CC85A", "#2E7A2E", 3)
    # tiled backsplash
    for row in range(3):
        for col in range(14):
            x = col * 80 - (40 if row % 2 else 0); y = 1060 + row * 48
            rrect(ctx, x + 3, y + 3, 74, 42, 8); ctx.set_source_rgba(*hexc(TILE_C[(row + col) % 2])); ctx.fill()
    # counter and cabinets
    rrect(ctx, -20, 1200, 1120, 36, 10); fs(ctx, "#E8C49A", "#9A6A3E", 5)
    ctx.new_path(); ctx.rectangle(0, 1236, 1080, 210); ctx.set_source_rgba(*hexc("#A9D8E6")); ctx.fill()
    for x in range(0, 1080, 180):
        rrect(ctx, x + 14, 1252, 152, 176, 16); fs(ctx, "#BDE3EE", "#6FA3B6", 4)
        ctx.new_path(); ctx.arc(x + 140, 1340, 9, 0, 2 * pi); ctx.set_source_rgba(*hexc("#6FA3B6")); ctx.fill()
    # floor
    ctx.new_path(); ctx.rectangle(0, 1440, 1080, 480); ctx.set_source_rgba(*hexc("#F7E1C2")); ctx.fill()
    for row in range(8):
        for col in range(10):
            if (row + col) % 2 == 0:
                ctx.new_path(); ctx.rectangle(col * 120 - (row % 2) * 0, 1440 + row * 70, 120, 70); ctx.set_source_rgba(*hexc("#F2D2A6")); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1440, 1080, 10); ctx.set_source_rgba(*hexc("#E3B98A")); ctx.fill()
    if table:
        # round kitchen table in front
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for lx in (420, 660):
            ctx.new_path(); ctx.move_to(lx, 1170); ctx.line_to(lx + (lx - 540) * 0.25, 1470)
            ctx.set_source_rgba(*hexc("#9A6A3E")); ctx.set_line_width(26); ctx.stroke()
        ellipse(ctx, 540, 1478, 200, 18); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.fill()
        ellipse(ctx, 540, 1172, 270, 46); fs(ctx, "#D99B5F", "#8A5A2B", 5)
        ellipse(ctx, 540, 1158, 270, 46); fs(ctx, "#F2C58A", "#8A5A2B", 5)
        ellipse(ctx, 540, 1158, 230, 34); ctx.set_source_rgba(*hexc("#FFE0B8", 0.6)); ctx.fill()

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: the oven glows with golden cookies, a big hourglass flips in with sparkles
        m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        kitchen(ctx, T)
        oven(ctx, T, on=1.0, bake=0.6 + 0.4 * seq(t, 0, 8))
        ck = kfrom(t, 0.0, 0.6); fly = ease(seq(t, 2.7, 0.9))
        if fly < 1:
            glow(ctx, 540, 850, 260, 0.9 * ck * (1 - fly), T)
            cx_, cy_ = 540, 850 + (OTOP + 300 - 850) * fly
            draw_at(ctx, cx_, cy_ + 8 * math.sin(T * 2.4) * (1 - fly),
                    lambda c: cookie(c, 150, 1.0, (0.9, ["#FF6F91", "#6EC6FF", "#FFD23F", "#7ED67A"]), T),
                    (0.55 + 0.45 * ck) * (1 - 0.75 * fly), min(1, ck * 1.5) * (1 - ramp(fly, 0.7, 1.0)), 0.15 * math.sin(T * 1.5))
            sparkles(ctx, T, T0 + 0.15, 540, 850, 230, n=10, life=2.2)
        k = kfrom(t, m1[1] - 0.2, 0.7)
        glow(ctx, HGX, HGY, 150, 0.8 * k, T)
        flip = pi * (1 - ease_out(seq(t, m1[1] - 0.2, 1.0)))
        draw_at(ctx, HGX, HGY, lambda c: hourglass(c, 0.15 + 0.5 * seq(t, m1[1], dur - m1[1]), T, 1.0), 0.6 + 0.4 * k, k, flip)
        if k > 0: sparkles(ctx, T, T0 + m1[1] - 0.1, HGX, HGY, 150, n=8, life=1.8)
        title(ctx, TXT["title"], t, PURP)
        pills(ctx, t, [(TXT["hook"], YT, 0.3, m1[1] - 0.05), (TXT["patient"], PURP, m1[1], s2 - 0.05),
                       (TXT["calm"], BLUE, m2[1] - 0.1, dur + 1)], y=640)
        mattw(ctx, T, t, mo, wave_on=1.0 - 0.7 * ramp(t, L[1]["start"] + 0.2, L[1]["start"] + 0.7), look=0.3)
        bunny_t(ctx, T, hop=hop_at(t, 0.4, 14, 1.2), wave=2.2 + 0.3 * math.sin(T * 5) if t < 2.6 else None)
    elif s == 2:
        # the cookie tray goes into the oven; now we wait; Bunny wants a cookie now
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
        kitchen(ctx, T)
        tin = seq(t, m0[1] + 0.2, 1.2)
        on = ramp(t, m0[1] + 1.2, m0[1] + 1.8)
        oven(ctx, T, on=on, bake=0.0, has_tray=tin >= 1)
        if tin < 1:
            k = kfrom(t, 0.2, 0.5)
            x = 540; y = 820 + 330 * ease(tin)
            draw_at(ctx, x, y, lambda c: tray(c, 0.0), 1.0 - 0.18 * ease(tin), min(1, k * 1.5) * (1 - ramp(tin, 0.75, 1.0)))
            if t < m0[1]: sparkles(ctx, T, T0 + 0.4, 540, 800, 170, n=6, life=1.6)
        hk = kfrom(t, s1, 0.5)
        if hk > 0:
            draw_at(ctx, HGX, HGY, lambda c: hourglass(c, 0.05 + 0.25 * seq(t, s1, dur - s1), T, 1.0), 0.6 + 0.4 * hk, hk)
        titles(ctx, t, [(TXT["cookies_t"], BROWN, 0.0), (TXT["wait_t"], PURP, s1)])
        pills(ctx, t, [(TXT["made"], BROWN, 0.3, m0[1] - 0.05), (TXT["into"], ORNG, m0[1], s1 - 0.05),
                       (TXT["nowwait"], PURP, s1, s2 - 0.05), (TXT["cookienow"], PINK, s2, m2[1] - 0.05),
                       (TXT["needtime"], BROWN, m2[1], dur + 1)], y=640)
        excited = ramp(t, s2, s2 + 0.3) * (1 - ramp(t, m2[1] + 0.3, m2[1] + 0.8))
        mattw(ctx, T, t, mo, look=0.4, right=0.25 + 1.2 * ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, s1 - 0.2, s1 + 0.2)),
              left=0.25 + 0.6 * ramp(t, s1, s1 + 0.3) * (1 - ramp(t, s2 - 0.3, s2)))
        bunny_t(ctx, T, hop=abs(math.sin(T * 7)) * 22 * excited, wave=2.3 + 0.3 * math.sin(T * 8) if excited > 0.5 else None)
        if excited > 0:
            draw_at(ctx, BX - 20, 1100, lambda c: (heart(c, 0, 0, 22), c.set_source_rgba(*hexc("#FF8FA8")), c.fill()), 1.0, excited)
    elif s == 3:
        # patience trick 1: a big, slow breath (a bubble grows and shrinks)
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        kitchen(ctx, T)
        oven(ctx, T, on=1.0, bake=0.15 + 0.25 * seq(t, 0, dur))
        titles(ctx, t, [(TXT["trick_t"], BLUE, 0.0), (TXT["yourturn"], YT, s1)])
        hk = 1 - ramp(t, m0[1] - 0.3, m0[1] + 0.1)
        draw_at(ctx, HGX, HGY, lambda c: hourglass(c, 0.3 + 0.1 * seq(t, 0, 3), T, 1.0), 1.0, hk)
        size = ramp(t, m1[1] - 0.1, m1[2] - 0.2) * (1 - ramp(t, m1[2], m1[3])) + ramp(t, m1[4] - 0.1, m1[5] - 0.2) * (1 - ramp(t, m1[5], dur - 0.6))
        if t > m0[1] - 0.3 and t < s1:
            size = 0.5 + 0.5 * math.sin((t - m0[1]) * 1.6)
        bk = kfrom(t, m0[1] - 0.2, 0.5)
        breath_bubble(ctx, T, bk, size)
        pills(ctx, t, [(TXT["trick"], BLUE, 0.3, m0[1] - 0.05), (TXT["breath"], BLUE, m0[1], s1 - 0.05),
                       (TXT["inb"], YT, m1[1] - 0.1, m1[2] - 0.05), (TXT["outb"], YT, m1[2], m1[3] - 0.05),
                       (TXT["once"], GREEN, m1[3], m1[4] - 0.05), (TXT["inb"], YT, m1[4] - 0.1, m1[5] - 0.05),
                       (TXT["outb"], YT, m1[5], dur + 1)], y=640)
        up = size if t > s1 else 0.0
        mattw(ctx, T, t, mo, look=0.4, left=0.25 + 1.6 * up, right=0.25 + 1.6 * up)
        bunny_t(ctx, T, wave=(1.0 + 1.3 * up) if up > 0.15 else None, hop=6 * up)
    elif s == 4:
        # so calm, great job; trick 2: count slowly to five
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        kitchen(ctx, T)
        oven(ctx, T, on=1.0, bake=0.4 + 0.4 * seq(t, 0, dur))
        titles(ctx, t, [(TXT["great_t"], GREEN, 0.0), (TXT["trick_t"], BLUE, s1), (TXT["yourturn"], YT, s2)])
        if t < s1:
            breath_bubble(ctx, T, 1 - ramp(t, m0[1], m0[1] + 0.5), 0.3 * (1 - ramp(t, 0, 1.0)))
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 540, 820, 170, n=8, life=1.8)
            floating_hearts(ctx, T, T0 + 0.4, 540, 1030, n=5, life=2.2)
        count_dots(ctx, T, t, m2, 1.0)
        dk = kfrom(t, m1[1] - 0.1, 0.5) * (1 - ramp(t, m2[0] - 0.5, m2[0] - 0.1))
        for j in range(5):
            pop(ctx, 160 + 190 * j, 820, dk, 0.75, lambda c, j=j: (c.new_path(), c.arc(0, 0, 70, 0, 2 * pi), c.set_source_rgba(*hexc(DOTC[j], 0.35)), c.fill()))
        items = [(TXT["calm_t"], BLUE, 0.3, m0[1] - 0.05), (TXT["great"], GREEN, m0[1], s1 - 0.05),
                 (TXT["trick2"], BLUE, s1 + 0.1, m1[1] - 0.05), (TXT["count5"], PURP, m1[1], m2[1] - 0.15)]
        items += [(TXT["nums"][j], DOTC[j], m2[1 + j] - 0.1, (m2[2 + j] - 0.05) if j < 4 else dur + 1) for j in range(5)]
        pills(ctx, t, items, y=640, size=64)
        hp = beat_hop(t, m2[1:], 12)
        mattw(ctx, T, t, mo, look=0.4, right=0.25 + 1.9 * beat(t, m2[1:], 0.5), left=0.25 + 2.0 * ramp(t, m0[1], m0[1] + 0.3) * (1 - ramp(t, s1, s1 + 0.4)), hop=hp)
        bunny_t(ctx, T, hop=hp + hop_at(t, m0[1], 10, 1.0), wave=2.2 if beat(t, m2[1:], 0.5) > 0.3 else None)
    elif s == 5:
        # ding! the cookies are ready; they cool on the counter; waiting is worth it
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        kitchen(ctx, T)
        ding = beat(t, [m0[0] + 0.1], 1.2)
        out = seq(t, m0[1] + 0.1, 1.0)
        oven(ctx, T, on=1.0 - ramp(t, m0[1], m0[1] + 0.6), bake=1.0, has_tray=out <= 0, ding=ding)
        burst(ctx, 540, OTOP + 54, seq(t, m0[0], 0.7), GOLD, 70)
        if out > 0:
            steam = 1 - 0.85 * ramp(t, m1[1], dur - 0.5)
            y = 1150 - 330 * ease(out)
            draw_at(ctx, 540, y, lambda c: tray(c, 1.0, T, steam if out >= 1 else 0.0), 0.82 + 0.43 * ease(out), min(1, out * 2))
            if out < 1 or t < m0[1] + 2.4: sparkles(ctx, T, T0 + m0[1] + 0.6, 540, 800, 190, n=8, life=1.8)
        titles(ctx, t, [(TXT["ding_t"], GOLD, 0.0), (TXT["cool_t"], BLUE, s1), (TXT["worth_t"], PINK, s2)])
        pills(ctx, t, [(TXT["ding"], GOLD, 0.1, m0[1] - 0.05), (TXT["ready"], BROWN, m0[1], s1 - 0.05),
                       (TXT["cool"], BLUE, s1, m1[1] - 0.05), (TXT["little"], PURP, m1[1], s2 - 0.05),
                       (TXT["worth"], PINK, s2, dur + 1)], y=600 if False else 640)
        if t > s2: floating_hearts(ctx, T, T0 + s2, 540, 1030, n=6, life=2.4)
        mattw(ctx, T, t, mo, look=0.4, hop=hop_at(t, m0[0], 14, 1.2), left=0.25 + 2.0 * ramp(t, s2, s2 + 0.3), right=0.25 + 2.0 * beat(t, [m0[0]], 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[0], 16, 1.2) + hop_at(t, s2, 10, 1.0), wave=2.2 + 0.3 * math.sin(T * 5) if t > s2 else None)
    elif s == 6:
        # warm cocoa at the table: too hot! trick 3: draw while we wait
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        kitchen(ctx, T, table=True)
        steam = 1.0
        mk = kfrom(t, 0.2, 0.5)
        pop(ctx, 420, 1065, mk, 1.2, lambda c: mug(c, "#FFB3C6", steam, T, 0))
        pop(ctx, 660, 1065, mk, 1.2, lambda c: mug(c, "#9FD8FF", steam, T, 2))
        titles(ctx, t, [(TXT["cocoa_t"], BROWN, 0.0), (TXT["trick_t"], BLUE, s1)])
        pk = kfrom(t, m1[1] - 0.1, 0.5)
        psun = seq(t, m2[0] + 0.1, m2[1] - m2[0] - 0.2) if t < m2[1] else 1.0
        phrt = seq(t, m2[1] + 0.1, 2.0)
        pop(ctx, 330, 860, pk, 1.0, lambda c: paper(c, "sun", psun, T))
        pop(ctx, 750, 860, pk, 1.0, lambda c: paper(c, "heart", phrt, T))
        if 0 < psun < 1:
            a = psun * 2 * pi * 1.6
            draw_at(ctx, 325 + 42 * math.cos(a - pi / 2), 853 + 42 * math.sin(a - pi / 2) - 30, lambda c: crayon(c, "#F2A516"), 1.0)
        if 0 < phrt < 1:
            draw_at(ctx, 745 + 30 * math.sin(T * 5), 850 + 20 * math.cos(T * 4) - 30, lambda c: crayon(c, "#D9467A"), 1.0)
        if psun >= 1 and t < m2[1] + 1.5: sparkles(ctx, T, T0 + m2[1] - 0.1, 330, 860, 120, n=6, life=1.4)
        if phrt >= 1: sparkles(ctx, T, T0 + m2[1] + 2.1, 750, 860, 120, n=6, life=1.4)
        pills(ctx, t, [(TXT["cocoa"], BROWN, 0.3, m0[1] - 0.05), (TXT["toohot"], RED, m0[1], s1 - 0.05),
                       (TXT["trick3"], BLUE, s1 + 0.1, m1[1] - 0.05), (TXT["fun"], GREEN, m1[1], s2 - 0.05),
                       (TXT["sun"], GOLD, m2[0], m2[1] - 0.05), (TXT["heart"], PINK, m2[1], m2[2] - 0.05), (TXT["somuch"], GREEN, m2[2], dur + 1)], y=640)
        mattw(ctx, T, t, mo, look=0.4, right=0.25 + 1.3 * ramp(t, m2[1], m2[1] + 0.3) + 0.2 * math.sin(T * 5) * ramp(t, m2[1], m2[1] + 0.3))
        bunny_t(ctx, T, wave=(1.3 + 0.2 * math.sin(T * 6)) if m2[0] < t < m2[1] + 0.5 else None, hop=hop_at(t, m0[1], 8, 0.8))
    elif s == 7:
        # cocoa just right, yummy; sprinkles: Bunny first, Matt waits, then Matt's turn
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; s3 = L[3]["start"]; m3 = marks(sc, 3)
        kitchen(ctx, T, table=True)
        steam = 1 - ramp(t, 0, 1.0)
        mk = 1 - ramp(t, s1 - 0.4, s1)
        if mk > 0:
            draw_at(ctx, 420, 1065, lambda c: mug(c, "#FFB3C6", steam, T, 0), 1.2, mk)
            draw_at(ctx, 660, 1065, lambda c: mug(c, "#9FD8FF", steam, T, 2), 1.2, mk)
        if t < s1: floating_hearts(ctx, T, T0 + m0[1], 540, 1000, n=5, life=2.0)
        ck = kfrom(t, s1, 0.5)
        sp1 = seq(t, m1[1] + 0.2, s2 - m1[1])
        sp2 = seq(t, m3[1] + 0.2, dur - m3[1] - 0.6)
        amt = 0.5 * sp1 + 0.5 * sp2
        pop(ctx, 540, 1110, ck, 1.45, lambda c: plate(c, 1, T, (amt, ["#FF6F91", "#6EC6FF", "#FFD23F", "#7ED67A"])))
        # the shaker: over the cookie on Bunny's side, then Matt's side
        shk = kfrom(t, m1[1] - 0.2, 0.5)
        if shk > 0:
            mid = ramp(t, s3 + 0.1, m3[1])
            sx = 650 - 220 * mid; sy = 880 - 40 * math.sin(mid * pi)
            shaking = (0 < sp1 < 1) or (0 < sp2 < 1)
            rot = (pi * 0.85 + 0.25 * math.sin(T * 14)) if shaking else pi * 0.85 * (1 - 0.6 * math.sin(mid * pi))
            draw_at(ctx, sx, sy, lambda c: shaker(c, PINK), 1.3, shk, rot)
            if shaking:
                for i in range(8):
                    yy = ((T * 260 + i * 37) % 150)
                    ctx.save(); ctx.translate(sx - 20 + 40 * ((i * 0.37) % 1), sy + 90 + yy); ctx.rotate(i)
                    rrect(ctx, -7, -2.5, 14, 5, 2.5); ctx.set_source_rgba(*hexc(("#FF6F91", "#6EC6FF", "#FFD23F", "#7ED67A")[i % 4], 1 - yy / 150)); ctx.fill(); ctx.restore()
        titles(ctx, t, [(TXT["yummy_t"], BROWN, 0.0), (TXT["sprinkle_t"], PINK, s1)])
        pills(ctx, t, [(TXT["justright"], GREEN, 0.3, m0[1] - 0.05), (TXT["yummy"], BROWN, m0[1], s1 - 0.05),
                       (TXT["sprinkles"], PINK, s1 + 0.1, m1[1] - 0.05), (TXT["bunnyturn"], PINK, m1[1], s2 - 0.05),
                       (TXT["icanwait"], PURP, s2, s3 - 0.05), (TXT["thanks"], GREEN, s3, m3[1] - 0.05),
                       (TXT["mattturn"], BLUE, m3[1], dur + 1)], y=640)
        bubble(ctx, 300, 930, TXT["icanwait"], kfrom(t, s2, 0.4) * (1 - ramp(t, s3 - 0.3, s3)), tail=-1)
        mattw(ctx, T, t, mo, look=0.4, left=0.25 + 0.5 * ramp(t, s2, s2 + 0.3) * (1 - ramp(t, s3, s3 + 0.3)),
              hop=hop_at(t, m3[1], 12, 1.2))
        bunny_t(ctx, T, wave=(2.2 + 0.3 * math.sin(T * 5)) if s3 < t < m3[1] + 0.3 else None, hop=hop_at(t, m1[1], 10, 1.0))
    elif s == 8:
        # "I can wait!" — say it with Matt
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        kitchen(ctx, T, table=True)
        draw_at(ctx, 540, 1110, lambda c: plate(c, 2, T, (0.9, ["#FF6F91", "#6EC6FF", "#FFD23F", "#7ED67A"])), 1.0)
        titles(ctx, t, [(TXT["say_t"], PURP, 0.0), (TXT["yourturn"], YT, s1)])
        bigk = kfrom(t, m0[1] - 0.1, 0.5)
        def big(c):
            rrect(c, -330, -110, 660, 220, 80); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
            c.set_source_rgba(*hexc(PURP)); c.set_line_width(10); c.stroke()
            fit_text(c, TXT["icanwait"], 0, 34, 104, 580, PURP)
        lit = beat(t, [m0[1] + 0.2, s2 + 0.2], 1.0)
        if lit > 0: glow(ctx, 540, 860, 300, lit, T)
        pop(ctx, 540, 860 + 6 * math.sin(T * 2), bigk, 1.0 + 0.06 * lit, big)
        ear_cue(ctx, 870, 1110, kfrom(t, m1[1], 0.4) * (1 - ramp(t, s2 - 0.3, s2)), T)
        pills(ctx, t, [(TXT["whenwait"], BLUE, 0.3, m0[1] - 0.05), (TXT["saywith"], YT, m1[1] - 0.1, s2 - 0.05),
                       (TXT["icanwait"], PURP, s2, L[3]["start"] - 0.05), (TXT["great"], GREEN, L[3]["start"], dur + 1)], y=640)
        if t > s2: sparkles(ctx, T, T0 + s2 + 0.2, 540, 860, 260, n=8, life=1.8)
        mattw(ctx, T, t, mo, look=0.4, left=0.25 + 2.2 * ramp(t, s2, s2 + 0.3), right=0.25 + 2.2 * ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2 + 0.8, 12, 1.2))
        bunny_t(ctx, T, wave=2.2 + 0.3 * math.sin(T * 5) if t > s2 else None, hop=hop_at(t, s2 + 0.8, 12, 1.2))
    elif s in (9, 10):
        # game: Wait and Go! freeze like a statue on "wait", move on "go"
        kitchen(ctx, T)
        oven(ctx, T, on=0.0, bake=1.0, has_tray=False)
        if s == 9:
            s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
            waits = m2[:3]; go = m2[3]; action = "jump"
            titles(ctx, t, [(TXT["game_t"], GREEN, 0.0), (TXT["yourturn"], YT, s2)])
            items = [(TXT["game"], GREEN, 0.3, s1 - 0.05), (TXT["statue"], ORNG, m1[1], s2 - 0.05)]
            items += [(TXT["wait_p"], ORNG, waits[0] - 0.1, go - 0.05), (TXT["gojump"], GREEN, go, dur + 1)]
            sk = kfrom(t, s1 + 0.2, 0.5)
            end = dur + 1
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
            waits = m0[1:3]; go = m0[3]; action = "clap"
            titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, s1)])
            items = [(TXT["again"], GREEN, 0.1, waits[0] - 0.05), (TXT["wait_p"], ORNG, waits[0] - 0.1, go - 0.05),
                     (TXT["goclap"], GREEN, go, s1 - 0.05), (TXT["well"], PINK, s1, s2 - 0.05),
                     (TXT["everyone"], BROWN, s2, dur + 1)]
            sk = 1.0
            end = s1 - 0.2
        frozen = waits[0] - 0.05 <= t < go
        kind = "go" if t >= go else "wait"
        sk2 = sk * (1 - ramp(t, end - 0.4, end))
        if sk2 > 0:
            puls = 1 + 0.05 * beat(t, waits + [go], 0.6)
            pop(ctx, 540, 830, sk2, puls, lambda c: sign(c, kind, T))
            if go <= t < go + 1.2: sparkles(ctx, T, T0 + go, 540, 830, 200, n=8, life=1.2)
        if s == 10 and t > s1:
            if t < s2 + 0.2: floating_hearts(ctx, T, T0 + s1, 540, 1030, n=6, life=2.4)
            pk = kfrom(t, s2, 0.5)
            pop(ctx, 540, 830, pk, 1.4, lambda c: plate(c, 3, T, (0.9, ["#FF6F91", "#6EC6FF", "#FFD23F", "#7ED67A"])))
            if pk > 0: sparkles(ctx, T, T0 + s2, 540, 840, 220, n=8, life=1.8)
        pills(ctx, t, items, y=640)
        Tf = T0 + waits[0] - 0.05 if frozen else T
        go_k = t >= go
        if action == "jump":
            hp = hop_at(t, go, 40, 2.0)
            arms = 2.4 * ramp(t, go, go + 0.3) if go_k else 0.25 * 0
            mattw(ctx, Tf, t, mo, look=0.4, hop=hp, left=0.25 + arms, right=0.25 + arms)
            bunny_t(ctx, Tf, hop=hop_at(t, go + 0.1, 46, 2.0), wave=2.4 if go_k else None)
        else:
            clap = ramp(t, go, go + 0.3) * (1 - ramp(t, s1 + 0.6, s1 + 1.0))
            sw = abs(math.sin(T * pi * 2.2)) * clap
            mattw(ctx, Tf, t, mo, look=0.4, left=0.25 + 1.4 * sw, right=0.25 + 1.4 * sw, hop=hop_at(t, s1, 12, 1.2) + hop_at(t, s2 + 0.4, 10, 1.0))
            bunny_t(ctx, Tf, wave=(2.0 + 0.5 * sw) if clap > 0.5 else None, hop=hop_at(t, s1, 12, 1.2) + hop_at(t, s2 + 0.4, 10, 1.0))
        if frozen:
            # gentle "statue" sparkle frame around both friends
            a = 0.6 + 0.2 * math.sin(T * 4)
            for x in (MX, BX):
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                for i in range(4):
                    ang = i * pi / 2 + T * 0.5
                    star(ctx, x + 150 * math.cos(ang), 1260 + 150 * math.sin(ang), 14, T)
                    ctx.set_source_rgba(*hexc("#FFD45A", a)); ctx.fill()
    elif s == 11:
        # recap: four cards appear one by one
        m1 = marks(sc, 1); s2 = L[2]["start"]
        kitchen(ctx, T, table=True)
        title(ctx, TXT["rem_t"], t, PINK)
        POS = [(420, 830), (760, 830), (420, 1090), (760, 1090)]
        for j in range(4):
            k = kfrom(t, m1[j] - 0.1, 0.45)
            lit = beat(t, [m1[j] + 0.2], 0.9) + 0.3 * ramp(t, s2, s2 + 0.4)
            if lit > 0: glow(ctx, POS[j][0], POS[j][1], 170, min(1, lit), T)
            pop(ctx, POS[j][0], POS[j][1] + 5 * math.sin(T * 2 + j), k, 1.0 + 0.06 * min(1, lit),
                lambda c, j=j: rcard(c, j, T))
        items = [(TXT["rem"][j], RCOL[j], m1[j] - 0.1, (m1[j + 1] - 0.05) if j < 3 else s2 - 0.05) for j in range(4)]
        items.append((TXT["sopatient"], PURP, s2, dur + 1))
        pills(ctx, t, items, y=640)
        if t > s2: floating_hearts(ctx, T, T0 + s2, 540, 1250, n=5, life=2.4)
        mattw(ctx, T, t, mo, x=150, s=0.6, look=0.5, left=0.25 + 2.0 * ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 12, 1.4) + beat_hop(t, m1, 10))
        bunny_t(ctx, T, x=930, s=0.44, hop=hop_at(t, s2, 12, 1.4) + beat_hop(t, m1, 10))
    else:
        m0 = marks(sc, 0)
        kitchen(ctx, T)
        oven(ctx, T, on=0.0, bake=1.0, has_tray=False)
        draw_at(ctx, 540, 820, lambda c: plate(c, 3, T, (0.9, ["#FF6F91", "#6EC6FF", "#FFD23F", "#7ED67A"])), 1.3 + 0.03 * math.sin(T * 2))
        title(ctx, TXT["bye_t"], t, PINK)
        pills(ctx, t, [(TXT["bye"], BROWN, 0.5, m0[1] - 0.05)], y=640)
        floating_hearts(ctx, T, T0 + 0.6, 540, 1010, n=6, life=3.0)
        if t > 3.6: floating_hearts(ctx, T, T0 + 3.6, 540, 1010, n=6, life=3.0)
        mattw(ctx, T, t, mo, wave_on=1.0, look=0.4, hop=hop_at(t, 0.5, 10, 1.0))
        bunny_t(ctx, T, wave=2.2 + 0.3 * math.sin(T * 5), hop=hop_at(t, m0[1], 12, 1.0))

RCOL = [BLUE, PURP, GREEN, PINK]
def rcard(c, j, T):
    w, h = 320, 230
    col = RCOL[j]
    rrect(c, -w / 2 + 6, -h / 2 + 9, w, h, 30); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 30); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(8); c.stroke()
    c.save(); rrect(c, -w / 2, -h / 2, w, h, 30); c.clip()
    c.new_path(); c.rectangle(-w / 2, h / 2 - 62, w, 62); c.set_source_rgba(*hexc(col)); c.fill(); c.restore()
    fit_text(c, TXT["rem_c"][j], 0, h / 2 - 18, 40, w - 30, "#FFFFFF")
    if j == 0:
        r = 46 + 8 * math.sin(T * 1.6)
        c.new_path(); c.arc(0, -30, r, 0, 2 * pi); c.set_source_rgba(*hexc("#E9F6FF")); c.fill_preserve()
        c.set_source_rgba(*hexc(BLUE)); c.set_line_width(6); c.stroke()
        c.new_path(); c.arc(-r * 0.35, -30 - r * 0.4, r * 0.16, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    elif j == 1:
        for i in range(5):
            x = -112 + i * 56
            c.new_path(); c.arc(x, -30, 24, 0, 2 * pi); c.set_source_rgba(*hexc(DOTC[i])); c.fill()
            text(c, str(i + 1), x, -16, 34, "#FFFFFF")
    elif j == 2:
        draw_at(c, -40, -28, lambda cc: paper(cc, "sun", 1.0, T), 0.38)
        draw_at(c, 70, -40, lambda cc: crayon(cc, "#3FA34D"), 0.8)
    else:
        draw_at(c, -50, -30, lambda cc: shaker(cc, PINK), 0.7, 1.0, 0.4)
        draw_at(c, 55, -20, lambda cc: cookie(cc, 46, 1.0, (0.9, ["#FF6F91", "#6EC6FF", "#FFD23F", "#7ED67A"]), T), 1.0)
