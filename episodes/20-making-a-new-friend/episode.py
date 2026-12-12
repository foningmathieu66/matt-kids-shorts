"""Episode 20: Making a New Friend — a lesson with examples at a sunny playground.
Matt and Bunny meet Pip, a shy little duck who is new today, and learn four
friendly steps: smile and wave, say your name, ask to play, share your toys."""
from lib import *

TITLE = "Making a New Friend with Matt"
N, M = "af_heart", "am_michael"
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn|how to make a new friend!"),
    (1, N, "And here comes Bunny!|Hop, hop, hop!"),
    (2, N, "Look at the playground.|Someone new is here!"),
    (2, M, "That's Pip, the little duck.|Pip is new today."),
    (2, N, "Pip feels a little shy.|Let's help Pip feel welcome!"),
    (2, M, "There are four friendly steps.|Let's learn them!"),
    (3, N, "Step one.|Smile and wave."),
    (3, M, "Hello, Pip!"),
    (3, N, "Look!|Pip smiles and waves back!"),
    (3, N, "Your turn!|Give a big smile,|and wave hello!"),
    (4, N, "Wave,|wave,|wave!|Great job!"),
    (4, M, "What a friendly wave!"),
    (4, N, "Step two.|Say your name."),
    (4, M, "Hi, I'm Matt.|What's your name?"),
    (5, N, "Pip says,|Hi, I'm Pip!"),
    (5, M, "Nice to meet you, Pip!"),
    (5, N, "Your turn!|What's your name?|Say it out loud!"),
    (6, N, "Ooh,|what a lovely name!|Nice to meet you!"),
    (6, N, "Step three.|Ask to play."),
    (6, M, "Pip, do you want to play with me?"),
    (6, N, "Pip nods.|Yes,|yes!"),
    (7, N, "Step four.|Share your toys."),
    (7, M, "Here, Pip.|You can use my shovel."),
    (7, N, "Scoop,|pat,|scoop,|pat!|A sandcastle!"),
    (7, M, "We made it together!"),
    (8, N, "Now Bunny wants to meet Pip too!"),
    (8, N, "What should Bunny do first?|Your turn!"),
    (9, N, "Smile and wave!|You got it!"),
    (9, M, "Then say your name,|and ask to play!"),
    (9, N, "Hooray!|Now Pip has two new friends!"),
    (10, N, "Let's all play together!"),
    (10, N, "Swing,|swing,|up so high!"),
    (10, M, "Playing with friends is so much fun!"),
    (11, N, "Let's remember!"),
    (11, N, "Smile and wave,|say your name,|ask to play,|and share your toys!"),
    (11, M, "A new friend makes playtime brighter!"),
    (12, N, "Bye-bye, Pip!|Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="A New Friend!", hook="Who is new?", make="Let's make a friend!", hop="Hop, hop!",
    who_t="Who Is New?", steps_t="4 Friendly Steps", someone="Someone new!", pip="This is Pip!",
    shy="A little shy", welcome="Let's help!", learn="Let's learn!",
    stepn=["Step 1", "Step 2", "Step 3", "Step 4"],
    steps=["Smile and wave", "Say your name", "Ask to play", "Share your toys"],
    hello="Hello, Pip!", hi="Hi!", wavesback="Pip waves back!", yourturn="Your Turn!",
    smile="Big smile!", wavehello="Wave hello!", wave3="Wave, wave!", great="Great job!", friendly="Friendly wave!",
    imatt="I'm Matt!", yourname="What's your name?", ipip="I'm Pip!", nice="Nice to meet you!",
    sayit="Say it out loud!", tag="HELLO", lovely="Lovely name!", play="Want to play?", yes="Yes!",
    here="Here, Pip!", share="Sharing!", scoop="Scoop!", pat="Pat!", castle="A sandcastle!", together="Together!",
    bunny_t="Bunny's Turn!", first="What comes first?", gotit="You Got It!", newfriends="New Friends!",
    play_t="Let's Play!", swing="Swing, swing!", high="Up so high!", fun="So much fun!",
    rem_t="Let's Remember!", bye_t="Bye-Bye, Friends!",
)

COL = ["#F2994A", "#3D8BD9", "#3FA34D", "#D9467A"]     # one color per step
TCOL = ["#E07A2A", "#2F78C4", "#2E8A3B", "#C23A6A"]
PINK, GREEN, YT, ORNG, BLUE, PURP = "#D9467A", "#3FA34D", "#D9517C", "#E0742A", "#2F78C4", "#8E6BD1"
YEL, YEL_D, BEAK = "#FFD84D", "#C99A2E", "#FF9F43"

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

# ---------------- layout ----------------
MX, MS = 165, 0.7
PX, PS = 690, 0.8
BX, BS = 905, 0.52
CX, CY = 530, 960
FLAG_X = [215, 395, 575, 755]
FLAG_Y = 640

def mattw(ctx, T, t, mo, x=None, s=None, ground=GROUND, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.0):
    x = MX if x is None else x; s = MS if s is None else s
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, ground, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

# ---------------- Pip, the little duck (original character) ----------------
def pip(ctx, x, ground, s, T, wave=0.0, shy=0.0, nod=0.0, hop=0.0, happy=0.0):
    ctx.save(); ctx.translate(x, ground - hop); ctx.scale(s, s)
    bob = math.sin(T * 2.2 + 2.1) * 4
    ctx.save(); ctx.translate(0, hop / s); ellipse(ctx, 0, 0, 92, 15); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill(); ctx.restore()
    for fx in (-34, 34):
        ellipse(ctx, fx, -10, 34, 13); fs(ctx, BEAK, "#B8661E", 4)
    ctx.translate(0, bob)
    # left wing (behind body edge)
    ellipse(ctx, -84, -112, 24, 46, 0.35 - 0.25 * shy); fs(ctx, "#F7C93A", YEL_D, 4)
    ellipse(ctx, 0, -105, 92, 86); fs(ctx, YEL, YEL_D)
    ellipse(ctx, 0, -92, 56, 52); ctx.set_source_rgba(*hexc("#FFF0A8")); ctx.fill()
    # right wing: waves
    ctx.save(); ctx.translate(76, -140); ctx.rotate(-(0.35 + wave * 1.3) + 0.25 * shy)
    ellipse(ctx, 0, 40, 24, 46); fs(ctx, "#F7C93A", YEL_D, 4); ctx.restore()
    # head
    hy = -238 + 8 * shy + 10 * nod
    ctx.save(); ctx.translate(0, hy); ctx.rotate(0.1 * shy)
    for dx, r in ((-14, 0.5), (0, 0.0), (14, -0.5)):
        ellipse(ctx, dx, -82, 9, 20, r); fs(ctx, YEL, YEL_D, 4)
    ctx.new_path(); ctx.arc(0, 0, 78, 0, 2 * pi); fs(ctx, YEL, YEL_D)
    b = blink(T, 2.3)
    ey = -8 + 6 * shy
    for ex in (-28, 28):
        if happy > 0.5:
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(ex, ey + 6, 12, pi * 1.1, pi * 1.9)
            ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.set_line_width(6); ctx.stroke()
        else:
            ellipse(ctx, ex, ey, 11, 14 * b); ctx.set_source_rgba(*hexc("#2A1E1A")); ctx.fill()
            if b > 0.5:
                ctx.new_path(); ctx.arc(ex - 4, ey - 5, 4.5, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    for ex in (-50, 50):
        ctx.new_path(); ctx.arc(ex, 18, 14, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F28C9B", 0.5 + 0.2 * shy)); ctx.fill()
    ellipse(ctx, 0, 22, 28, 13); fs(ctx, BEAK, "#B8661E", 4)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(0, 18, 24, pi * 0.15, pi * 0.85)
    ctx.set_source_rgba(*hexc("#B8661E")); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    ctx.restore()

def pip_def(ctx, T, t, x=None, **kw):
    pip(ctx, PX if x is None else x, GROUND, PS, T, **kw)

# ---------------- props ----------------
BALL_COLS = ["#E8504A", "#FFD23F", "#3D8BD9", "#3FA34D", "#F2994A", "#8E6BD1"]
def beach_ball(c, T=0.0, r=120, rot=0.0):
    for i in range(6):
        a0 = rot + i * pi / 3; a1 = a0 + pi / 3
        c.new_path(); c.move_to(0, 0); c.arc(0, 0, r, a0, a1); c.close_path()
        c.set_source_rgba(*hexc(BALL_COLS[i])); c.fill()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(*hexc("#4A3B35", 0.5)); c.set_line_width(6); c.stroke()
    c.new_path(); c.arc(0, 0, r * 0.2, 0, 2 * pi); fs(c, "#FFFFFF", lw=4)
    c.new_path(); c.arc(-r * 0.42, -r * 0.45, r * 0.16, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.55); c.fill()

def hand(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for j, (fx, fl) in enumerate(((-24, 44), (-8, 52), (8, 50), (24, 42))):
        rrect(c, fx - 8, -18 - fl, 16, fl + 10, 8); fs(c, "#F2C29A", "#B07A55", 3)
    ellipse(c, 0, 0, 34, 30); fs(c, "#F2C29A", "#B07A55", 3)
    ellipse(c, -34, 0, 9, 22, -0.8); fs(c, "#F2C29A", "#B07A55", 3)
    c.restore()

def smiley(c, x, y, r):
    c.new_path(); c.arc(x, y, r, 0, 2 * pi); fs(c, "#FFD45A", "#C99A10", 4)
    for ex in (-0.33, 0.33):
        ellipse(c, x + ex * r, y - 0.18 * r, r * 0.09, r * 0.13); c.set_source_rgba(*hexc("#3A3348")); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.arc(x, y + 0.02 * r, r * 0.5, pi * 0.18, pi * 0.82)
    c.set_source_rgba(*hexc("#3A3348")); c.set_line_width(r * 0.09); c.stroke()

def icon_wave(c, T=0.0):
    smiley(c, -22, 12, 58)
    hand(c, 52, -30, 0.78, 0.3 * math.sin(T * 6))

def name_tag(c, T=0.0, label=None, w=170, h=120, heart_k=0.0, q=False):
    rrect(c, -w / 2, -h / 2, w, h, 20); fs(c, "#FFFFFF", "#4A3B35", 5)
    c.save(); rrect(c, -w / 2, -h / 2, w, h, 20); c.clip()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h * 0.36); c.set_source_rgba(*hexc("#E8504A")); c.fill(); c.restore()
    fit_text(c, TXT["tag"], 0, -h / 2 + h * 0.27, h * 0.24, w - 24, "#FFFFFF")
    if q:
        text(c, "?", 0, h * 0.36, h * 0.48, YT)
    elif heart_k > 0:
        heart(c, 0, h * 0.14, h * 0.2 * (0.5 + 0.5 * ease_out(heart_k))); fs(c, "#FF7A9A", "#D9467A", 3)
    elif label:
        fit_text(c, label, 0, h * 0.34, h * 0.34, w - 24, "#3A3348")
    else:
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path()
        c.move_to(-w * 0.3, h * 0.2); c.curve_to(-w * 0.15, h * 0.05, -w * 0.05, h * 0.3, w * 0.08, h * 0.16)
        c.curve_to(w * 0.18, h * 0.06, w * 0.24, h * 0.26, w * 0.3, h * 0.16)
        c.set_source_rgba(*hexc(BLUE)); c.set_line_width(7); c.stroke()

def icon_name(c, T=0.0):
    c.save(); c.rotate(-0.08); name_tag(c, T); c.restore()

def icon_play(c, T=0.0):
    draw_at(c, -28, 22, lambda cc: beach_ball(cc, T, 58, T * 0.6), 1.0)
    c.save(); c.translate(50, -48)
    rrect(c, -40, -36, 80, 66, 30); fs(c, "#FFFFFF", "#4A3B35", 4)
    c.new_path(); c.move_to(-18, 26); c.line_to(-30, 48); c.line_to(2, 28); c.close_path(); c.set_source_rgba(1, 1, 1, 1); c.fill()
    text(c, "?", 0, 18, 52, GREEN); c.restore()

def bucket(c, T=0.0, col="#3D8BD9"):
    c.new_path(); c.move_to(-46, -40); c.line_to(46, -40); c.line_to(34, 44); c.line_to(-34, 44); c.close_path(); fs(c, col)
    rrect(c, -52, -50, 104, 18, 9); fs(c, "#7FB8EE")
    c.new_path(); c.arc(0, -40, 44, pi * 1.05, pi * 1.95); c.set_source_rgba(*hexc("#4A3B35", 0.6)); c.set_line_width(5); c.stroke()
    star(c, 0, 4, 16, 0.1); c.set_source_rgba(1, 1, 1, 0.85); c.fill()

def shovel(c, T=0.0):
    rrect(c, -7, -70, 14, 80, 7); fs(c, "#F2994A")
    rrect(c, -18, -86, 36, 20, 10); fs(c, "#F2994A")
    c.new_path(); c.move_to(-28, 10); c.line_to(28, 10); c.curve_to(30, 50, 10, 66, 0, 70); c.curve_to(-10, 66, -30, 50, -28, 10)
    c.close_path(); fs(c, "#E8504A")

def icon_share(c, T=0.0):
    draw_at(c, -30, 18, bucket, 0.95)
    draw_at(c, 52, 0, shovel, 0.85, 1.0, 0.45)

ICONS = [icon_wave, icon_name, icon_play, icon_share]

def step_card(c, i, T, w=330, h=300, label=True):
    rrect(c, -w / 2 + 6, -h / 2 + 9, w, h, 36); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 36); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(COL[i])); c.set_line_width(9); c.stroke()
    s = h / 300
    if label:
        c.save(); rrect(c, -w / 2, -h / 2, w, h, 36); c.clip()
        c.new_path(); c.rectangle(-w / 2, h / 2 - h * 0.25, w, h * 0.25); c.set_source_rgba(*hexc(COL[i])); c.fill(); c.restore()
        fit_text(c, TXT["steps"][i], 0, h / 2 - h * 0.075, 46 * s, w - 34, "#FFFFFF")
        draw_at(c, 0, -h * 0.12, lambda cc: ICONS[i](cc, T), 1.05 * s)
    else:
        draw_at(c, 0, 0, lambda cc: ICONS[i](cc, T), 1.2 * s)

def card_at(ctx, i, t, T, t_in, t_out=1e9, x=CX, y=CY, s=1.0, fly_to=None):
    """Big step card that pops in; if fly_to is given it shrinks into that point at t_out."""
    k = kfrom(t, t_in, 0.5)
    if k <= 0: return
    if fly_to is None:
        a = 1 - ramp(t, t_out - 0.3, t_out)
        pop(ctx, x, y + 6 * math.sin(T * 1.8), k, s, lambda c: step_card(c, i, T), a)
    else:
        p = ease(seq(t, t_out, 0.7))
        if p >= 1: return
        xx = lerp(x, fly_to[0], p); yy = lerp(y + 6 * math.sin(T * 1.8), fly_to[1], p)
        pop(ctx, xx, yy, k, s * lerp(1.0, 0.3, p), lambda c: step_card(c, i, T), 1 - 0.6 * p)

# ---------------- bunting with the four friendly steps ----------------
def bunting(ctx, T, show, done, hi=-1, alpha=1.0, glow_all=0.0):
    """show[i]: flag visible (0..1); done[i]: colored in (0..1)."""
    if alpha <= 0 or max(show) <= 0: return
    ctx.push_group()
    sk = max(show)
    ctx.new_path(); ctx.move_to(90, FLAG_Y - 10); ctx.curve_to(350, FLAG_Y + 40, 650, FLAG_Y + 40, 880, FLAG_Y - 10)
    ctx.set_source_rgba(*hexc("#8A6A55", 0.8 * sk)); ctx.set_line_width(5); ctx.stroke()
    for i in range(4):
        k = show[i]
        if k <= 0: continue
        x = FLAG_X[i]; y = FLAG_Y + 22 - (6 if i in (0, 3) else 0)
        sw = 0.04 * math.sin(T * 1.7 + i)
        ctx.save(); ctx.translate(x, y); ctx.rotate(sw); sc = 0.5 + 0.5 * ease_out(k); ctx.scale(sc, sc)
        g = glow_all + (0.55 + 0.35 * math.sin(T * 6) if i == hi else 0)
        if g > 0: glow(ctx, 0, 62, 86, min(1, g), T)
        ctx.new_path(); ctx.move_to(-62, 0); ctx.line_to(62, 0); ctx.line_to(62, 92); ctx.line_to(0, 132); ctx.line_to(-62, 92); ctx.close_path()
        d = done[i]
        ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
        if d > 0:
            ctx.set_source_rgba(*hexc(COL[i], 0.85 * ease_out(d))); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(COL[i])); ctx.set_line_width(6); ctx.stroke()
        ctx.new_path(); ctx.arc(0, 56, 44, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.9 if d > 0 else 0.0); ctx.fill()
        draw_at(ctx, 0, 58, lambda c, i=i: ICONS[i](c, T), 0.4, 0.45 + 0.55 * min(1, d + (1 if i == hi else 0)))
        if d > 0:
            star(ctx, 46, 8, 18 * ease_out(d), 0.1); fs(ctx, "#FFD45A", "#C99A10", 3)
        ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

def flag_pt(i):
    return (FLAG_X[i], FLAG_Y + 80)

# ---------------- the playground ----------------
CLOUDS2 = [(120, 470, 0.8, 7), (640, 430, 0.65, 5), (980, 520, 0.7, 6)]
FLWR = [(int(x), int(y)) for x, y in zip(np.random.default_rng(21).uniform(30, 1050, 22), np.random.default_rng(22).uniform(1580, 1880, 22))]
SBX, SBY, SBW = 268, 1448, 340      # sandbox
CASTLE_X, CASTLE_Y = 438, 1478

def slide(ctx):
    a = 0.92
    for x in (800, 856):
        rrect(ctx, x - 8, 1060, 16, 340, 8); ctx.set_source_rgba(*hexc("#4FA3E0", a)); ctx.fill()
    for j in range(6):
        rrect(ctx, 800, 1110 + j * 50, 56, 10, 5); ctx.set_source_rgba(*hexc("#7CC0EE", a)); ctx.fill()
    rrect(ctx, 790, 1050, 100, 24, 10); ctx.set_source_rgba(*hexc("#FFD23F", a)); ctx.fill()
    ctx.new_path(); ctx.move_to(880, 1062); ctx.curve_to(960, 1080, 980, 1330, 1080, 1380)
    ctx.line_to(1080, 1420); ctx.curve_to(960, 1370, 930, 1110, 878, 1090); ctx.close_path()
    ctx.set_source_rgba(*hexc("#FF8A5B", a)); ctx.fill()

def fence(ctx):
    for i in range(20):
        x = -10 + i * 58
        ctx.new_path(); ctx.move_to(x, 1395); ctx.line_to(x, 1312); ctx.line_to(x + 18, 1292); ctx.line_to(x + 36, 1312); ctx.line_to(x + 36, 1395); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.92); ctx.fill_preserve(); ctx.set_source_rgba(*hexc("#C8B8A8", 0.7)); ctx.set_line_width(3); ctx.stroke()
    for y in (1325, 1370):
        ctx.new_path(); ctx.rectangle(0, y, W, 12); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()

def sandcastle(ctx, k, T):
    """k 0..4 stages: base, middle, tower, flag."""
    x, y = CASTLE_X, CASTLE_Y
    if k <= 0: return
    def stage(j):
        return ease_out(min(1, max(0, k - j)))
    s0 = stage(0)
    if s0 > 0:
        h = 64 * s0
        ctx.new_path(); ctx.rectangle(x - 95, y - h, 190, h); fs(ctx, "#E9C27A", "#A87E3A", 4)
        for j in range(5):
            ctx.new_path(); ctx.rectangle(x - 95 + j * 42, y - h - 16 * s0, 22, 16 * s0); fs(ctx, "#E9C27A", "#A87E3A", 3)
    s1 = stage(1)
    if s1 > 0:
        h = 56 * s1
        ctx.new_path(); ctx.rectangle(x - 60, y - 80 - h, 120, h); fs(ctx, "#F0CF8E", "#A87E3A", 4)
        rrect(ctx, x - 16, y - 80 - h * 0.6, 32, h * 0.6, 14); ctx.set_source_rgba(*hexc("#A87E3A", 0.6)); ctx.fill()
    s2 = stage(2)
    if s2 > 0:
        h = 52 * s2
        ctx.new_path(); ctx.rectangle(x - 30, y - 136 - h, 60, h); fs(ctx, "#F5DBA3", "#A87E3A", 4)
        ctx.new_path(); ctx.move_to(x - 38, y - 136 - h); ctx.line_to(x, y - 136 - h - 34 * s2); ctx.line_to(x + 38, y - 136 - h); ctx.close_path()
        fs(ctx, "#E8504A", "#9C3A35", 3)
    s3 = stage(3)
    if s3 > 0:
        top = y - 222
        ctx.new_path(); ctx.move_to(x, top); ctx.line_to(x, top - 50 * s3); ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.set_line_width(4); ctx.stroke()
        ctx.new_path(); ctx.move_to(x, top - 50 * s3); ctx.line_to(x + 40 * s3, top - 40 * s3 + 4 * math.sin(T * 6)); ctx.line_to(x, top - 28 * s3); ctx.close_path()
        ctx.set_source_rgba(*hexc(PINK)); ctx.fill()

def sandbox(ctx, T, castle=0.0):
    rrect(ctx, SBX, SBY - 10, SBW, 88, 18); fs(ctx, "#C98B55", "#8A5A35", 5)
    rrect(ctx, SBX + 16, SBY + 2, SBW - 32, 56, 14); ctx.set_source_rgba(*hexc("#F3DCA6")); ctx.fill()
    for j in range(7):
        ctx.new_path(); ctx.arc(SBX + 40 + j * 45, SBY + 24 + (j % 2) * 14, 3, 0, 2 * pi); ctx.set_source_rgba(*hexc("#D8B978")); ctx.fill()
    sandcastle(ctx, castle, T)
    rrect(ctx, SBX - 6, SBY + 46, SBW + 12, 30, 12); fs(ctx, "#D99A62", "#8A5A35", 5)

def playground(ctx, T, castle=0.0, slide_on=True):
    g = cairo.LinearGradient(0, 0, 0, 1350)
    g.add_color_stop_rgb(0, *hexc("#9FD9FB")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF3DA")[:3])
    ctx.set_source(g); ctx.paint()
    for r, a in ((150, 0.12), (115, 0.2)):
        ctx.new_path(); ctx.arc(965, 205, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(965, 205, 82, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    for x0, y, s, sp in CLOUDS2:
        x = (x0 + T * sp) % 1400 - 160
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 50), (50, -22, 60), (105, 0, 50), (50, 14, 50)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # trees far back
    for tx, ty, r in ((60, 1170, 95), (1010, 1150, 90)):
        ctx.new_path(); ctx.rectangle(tx - 12, ty, 24, 150); ctx.set_source_rgba(*hexc("#A27A55")); ctx.fill()
        for dx, dy, rr in ((0, 0, r), (-r * 0.6, 30, r * 0.7), (r * 0.6, 30, r * 0.7)):
            ctx.new_path(); ctx.arc(tx + dx, ty + dy, rr, 0, 2 * pi); ctx.set_source_rgba(*hexc("#7CC97A")); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1290); ctx.curve_to(300, 1230, 700, 1250, 1080, 1280); ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(*hexc("#B5E3A8")); ctx.fill()
    fence(ctx)
    ctx.new_path(); ctx.rectangle(0, 1395, W, H - 1395); ctx.set_source_rgba(*hexc("#8ED183")); ctx.fill()
    if slide_on: slide(ctx)
    for i, (x, y) in enumerate(FLWR):
        c = ("#FFFFFF", "#FFD3E0", "#FFF3A0")[i % 3]
        sw = math.sin(T * 1.2 + i) * 2
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + sw + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.new_path(); ctx.arc(x + sw, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
    sandbox(ctx, T, castle)

def swing_set(ctx, T, ang, pip_fn):
    px, py, L = 560, 720, 400
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for x0, x1 in ((330, 280), (330, 380), (790, 740), (790, 840)):
        ctx.new_path(); ctx.move_to(x0, py); ctx.line_to(x1, 1490); ctx.set_source_rgba(*hexc("#E8504A")); ctx.set_line_width(22); ctx.stroke()
    ctx.new_path(); ctx.move_to(310, py); ctx.line_to(810, py); ctx.set_source_rgba(*hexc("#3D8BD9")); ctx.set_line_width(26); ctx.stroke()
    ctx.save(); ctx.translate(px, py); ctx.rotate(ang)
    for dx in (-70, 70):
        ctx.new_path(); ctx.move_to(dx, 0); ctx.line_to(dx, L); ctx.set_source_rgba(*hexc("#8A6A55")); ctx.set_line_width(7); ctx.stroke()
    pip_fn(ctx, 0, L - 6)
    rrect(ctx, -95, L - 10, 190, 26, 12); fs(ctx, "#FFD23F", "#B8901E", 4)
    ctx.restore()

def done_upto(n):
    return [1.0 if i < n else 0.0 for i in range(4)]
SHOW = [1.0] * 4

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    if s == 1:
        # hook: a big rainbow beach ball bounces in, Pip pops up waving
        playground(ctx, T)
        title(ctx, TXT["title"], t, PINK)
        drop = ease_out(seq(t, 0.0, 0.55))
        bnc = abs(math.sin(seq(t, 0.55, 1.2) * pi * 2)) * 60 * (1 - seq(t, 0.55, 1.2))
        by = lerp(560, 930, drop) - bnc + 6 * math.sin(T * 1.6) * ramp(t, 1.8, 2.4)
        glow(ctx, CX, 930, 250, 0.6 * kfrom(t, 0.4, 0.5), T, "#FFE58A")
        draw_at(ctx, CX, by, lambda c: beach_ball(c, T, 150, T * 0.8), 1.0, kfrom(t, 0.0, 0.25))
        burst(ctx, CX, 1000, bk(t, 0.55, 0.6), "#FFD45A", 200)
        if t > 0.5: sparkles(ctx, T, T0 + 0.5, CX, 900, 210, n=10, life=2.6)
        m1 = marks(sc, 1); m2 = marks(sc, 2)
        pills(ctx, t, [(TXT["hook"], PINK, 0.35, m1[1] - 0.1), (TXT["make"], GREEN, m1[1], m2[0] + 0.1),
                       (TXT["hop"], PURP, m2[1], sc["dur"] + 1)])
        bk_ = L[2]["start"]
        bxx = lerp(1250, BX, ease_out((t - bk_) / 1.2)) if t > bk_ else 1300
        mattw(ctx, T, t, mo, wave_on=1.0 - ramp(t, L[1]["start"] + 0.6, L[1]["start"] + 1.1), look=0.3,
              left=0.25 + 1.9 * ramp(t, m1[1] - 0.2, m1[1] + 0.2) * (1 - ramp(t, bk_, bk_ + 0.4)), hop=hop_at(t, m1[1], 12, 1.0))
        pk = kfrom(t, 0.15, 0.45)
        ctx.push_group()
        pip_def(ctx, T, t, wave=(1.6 + 0.35 * math.sin(T * 7)) * (1 - ramp(t, 3.0, 3.5)), hop=hop_at(t, 0.2, 16, 1.0))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(pk)
        bunny(ctx, bxx, GROUND, BS, T, hop=hop_at(t, bk_, 24, sc["dur"] - bk_), wave=(1.5 + 0.3 * math.sin(T * 5)) if t > m2[1] + 0.8 else None)
    elif s == 2:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2); m3 = marks(sc, 3)
        playground(ctx, T)
        show = [kfrom(t, L[3]["start"] + 0.3 + i * 0.35, 0.45) for i in range(4)]
        bunting(ctx, T, show, [0.0] * 4)
        title2(ctx, t, TXT["who_t"], PINK, TXT["steps_t"], ORNG, L[3]["start"])
        glow(ctx, PX, 1360, 170, 0.7 * ramp(t, m0[1] - 0.2, m0[1] + 0.3) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.5)), T)
        # Pip's name tag pops at the stage
        tk = kfrom(t, m1[0] + 0.3, 0.5) * (1 - ramp(t, L[3]["start"] - 0.4, L[3]["start"]))
        pop(ctx, CX, 950 + 6 * math.sin(T * 1.8), tk, 1.5, lambda c: name_tag(c, T, "Pip"))
        if L[2]["start"] + 1.8 < t < L[3]["start"] + 0.5: floating_hearts(ctx, T, T0 + m2[1], PX, 1190, n=4, life=2.4)
        pills(ctx, t, [(TXT["someone"], PINK, m0[1], L[1]["start"] - 0.05), (TXT["pip"], ORNG, m1[0] + 0.2, L[2]["start"] - 0.05),
                       (TXT["shy"], PURP, m2[0] + 0.2, m2[1] - 0.05), (TXT["welcome"], GREEN, m2[1], L[3]["start"] + 0.2),
                       (TXT["learn"], ORNG, m3[1], sc["dur"] + 1)])
        point = ramp(t, m1[0], m1[0] + 0.4) * (1 - ramp(t, m1[1] + 0.8, m1[1] + 1.2))
        mattw(ctx, T, t, mo, right=0.25 + 1.3 * point, left=0.25 + 1.0 * ramp(t, m3[1] - 0.2, m3[1] + 0.2), look=0.4,
              hop=hop_at(t, m3[1], 12, 1.0))
        shy = ramp(t, m2[0] - 0.3, m2[0] + 0.3) * (1 - ramp(t, m3[1], m3[1] + 0.6))
        pip_def(ctx, T, t, shy=shy, hop=hop_at(t, m3[1] + 0.2, 10, 1.0))
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m2[1], 12, 1.0))
    elif s == 3:
        m0 = marks(sc, 0); m2 = marks(sc, 2); m3 = marks(sc, 3)
        playground(ctx, T)
        bunting(ctx, T, SHOW, done_upto(0), hi=0)
        title2(ctx, t, TXT["stepn"][0], TCOL[0], TXT["yourturn"], YT, L[3]["start"])
        card_at(ctx, 0, t, T, L[0]["start"] + 0.1, L[1]["start"] - 0.1, fly_to=flag_pt(0))
        card_at(ctx, 0, t, T, L[3]["start"] + 0.1, s=0.9, y=CY - 20)
        say(ctx, 400, 965, TXT["hello"], t, L[1]["start"], L[2]["start"] + 0.4, tail=-1)
        say(ctx, 690, 1150, TXT["hi"], t, m2[1], L[3]["start"], tail=1)
        if m2[1] < t < L[3]["start"]: floating_hearts(ctx, T, T0 + m2[1] + 0.3, 600, 1120, n=4, life=2.2)
        ear_cue(ctx, 840, 880, kfrom(t, m3[2] + 0.4, 0.5), T)
        pills(ctx, t, [(TXT["steps"][0], TCOL[0], m0[1], L[1]["start"]),
                       (TXT["smile"], YT, m3[1], m3[2] - 0.05), (TXT["wavehello"], ORNG, m3[2], sc["dur"] + 1)])
        wv = ramp(t, L[1]["start"] - 0.3, L[1]["start"]) * (1 - ramp(t, L[2]["start"] + 0.5, L[2]["start"] + 0.9)) + ramp(t, m3[2], m3[2] + 0.3)
        mattw(ctx, T, t, mo, wave_on=min(1, wv), look=0.4)
        pip_def(ctx, T, t, wave=(1.6 + 0.35 * math.sin(T * 7)) * ramp(t, m2[1] - 0.2, m2[1] + 0.2) * (1 - ramp(t, L[3]["start"], L[3]["start"] + 0.4)),
                happy=1.0 if m2[1] < t < L[3]["start"] + 0.5 else 0.0, hop=hop_at(t, m2[1], 10, 1.0))
        bunny(ctx, BX, GROUND, BS, T, wave=(1.5 + 0.3 * math.sin(T * 5)) if t > m3[2] else None)
    elif s == 4:
        m0 = marks(sc, 0); m2 = marks(sc, 2); m3 = marks(sc, 3)
        playground(ctx, T)
        d = done_upto(0); d[0] = kfrom(t, m0[3], 0.5)
        bunting(ctx, T, SHOW, d, hi=1 if t > L[2]["start"] else -1)
        fx, fy = flag_pt(0); burst(ctx, fx, fy, bk(t, m0[3], 0.6), COL[0], 90)
        title2(ctx, t, TXT["yourturn"], YT, TXT["stepn"][1], TCOL[1], L[2]["start"])
        # a big waving hand waves on each "wave"
        hk = kfrom(t, L[0]["start"] - 0.2, 0.4) * (1 - ramp(t, L[2]["start"] - 0.4, L[2]["start"]))
        if hk > 0:
            glow(ctx, CX, CY, 200, 0.5 * hk, T, "#FFE58A")
            rot = 0.35 * math.sin(T * 6) + 0.25 * beat(t, m0[:3], 0.5)
            pop(ctx, CX, CY, hk, 1.0, lambda c: (smiley(c, -60, 40, 110), hand(c, 95, -60, 1.3, rot)))
        burst(ctx, CX, CY, bk(t, m0[3], 0.7), "#FF8FA8", 200)
        if t > m0[3]: sparkles(ctx, T, T0 + m0[3], CX, CY - 40, 200, n=8, life=2.2)
        card_at(ctx, 1, t, T, L[2]["start"] + 0.1, L[3]["start"] - 0.1, fly_to=flag_pt(1))
        say(ctx, 400, 965, TXT["imatt"], t, m3[0], m3[1] - 0.05, tail=-1)
        say(ctx, 400, 965, TXT["yourname"], t, m3[1], sc["dur"] + 1, tail=-1)
        pills(ctx, t, [(TXT["wave3"], ORNG, m0[0], m0[3] - 0.05), (TXT["great"], GREEN, m0[3], L[1]["start"] + 0.2),
                       (TXT["friendly"], PINK, L[1]["start"] + 0.2, L[2]["start"]), (TXT["steps"][1], TCOL[1], m2[1], L[3]["start"])])
        wv = 1 - ramp(t, m0[3] + 0.3, m0[3] + 0.7)
        cheer = ramp(t, m0[3], m0[3] + 0.4) * (1 - ramp(t, L[2]["start"], L[2]["start"] + 0.4))
        mattw(ctx, T, t, mo, wave_on=wv, left=0.25 + 2.0 * cheer, right=0.25 + 2.0 * cheer, look=0.4, hop=hop_at(t, m0[3], 14, 1.2))
        pip_def(ctx, T, t, wave=(1.6 + 0.35 * math.sin(T * 7)) * (1 - ramp(t, m0[3] + 0.3, m0[3] + 0.7)), happy=1.0 if m0[3] < t < L[2]["start"] else 0.0,
                hop=hop_at(t, m0[3], 14, 1.2))
        bunny(ctx, BX, GROUND, BS, T, wave=(1.5 + 0.3 * math.sin(T * 5)) if t < m0[3] + 0.6 else (2.2 if t < L[2]["start"] else None),
              hop=hop_at(t, m0[3], 14, 1.2))
    elif s == 5:
        m0 = marks(sc, 0); m2 = marks(sc, 2)
        playground(ctx, T)
        bunting(ctx, T, SHOW, done_upto(1), hi=1)
        title2(ctx, t, TXT["stepn"][1], TCOL[1], TXT["yourturn"], YT, L[2]["start"])
        say(ctx, 690, 1150, TXT["ipip"], t, m0[1], L[1]["start"] + 1.0, tail=1)
        # two name tags side by side
        tk = kfrom(t, L[1]["start"] - 0.2, 0.5) * (1 - ramp(t, L[2]["start"] - 0.3, L[2]["start"]))
        pop(ctx, CX - 150, 930 + 5 * math.sin(T * 1.8), tk, 1.2, lambda c: name_tag(c, T, "Matt"))
        pop(ctx, CX + 150, 930 + 5 * math.sin(T * 1.8 + 1), tk, 1.2, lambda c: name_tag(c, T, "Pip"))
        if L[1]["start"] < t < L[2]["start"] + 0.5: floating_hearts(ctx, T, T0 + L[1]["start"], CX, 1250, n=4, life=2.0)
        qk = kfrom(t, L[2]["start"] + 0.1, 0.5)
        pop(ctx, CX, CY - 10 + 6 * math.sin(T * 1.8), qk, 1.75 + 0.04 * math.sin(T * 2 * pi * 0.9), lambda c: name_tag(c, T, q=True))
        ear_cue(ctx, 845, 860, kfrom(t, m2[2] + 0.5, 0.5), T)
        pills(ctx, t, [(TXT["nice"], PINK, L[1]["start"] + 0.1, L[2]["start"]), (TXT["yourname"], YT, m2[1], m2[2] - 0.05),
                       (TXT["sayit"], ORNG, m2[2], sc["dur"] + 1)])
        mattw(ctx, T, t, mo, wave_on=ramp(t, L[1]["start"] - 0.2, L[1]["start"] + 0.1) * (1 - ramp(t, lend(sc, 1), lend(sc, 1) + 0.4)), look=0.4,
              right=0.25 + 1.3 * ramp(t, m2[1] - 0.2, m2[1] + 0.2))
        pip_def(ctx, T, t, wave=(1.5 + 0.3 * math.sin(T * 6)) * ramp(t, m0[1] - 0.2, m0[1] + 0.2) * (1 - ramp(t, L[1]["start"] + 0.6, L[1]["start"] + 1.0)),
                happy=1.0 if L[1]["start"] < t < L[2]["start"] else 0.0, hop=hop_at(t, m0[1], 10, 1.0))
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[1]["start"], 10, 1.0))
    elif s == 6:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m3 = marks(sc, 3)
        playground(ctx, T)
        d = done_upto(1); d[1] = kfrom(t, m0[1], 0.5); d[2] = kfrom(t, m3[1], 0.5)
        bunting(ctx, T, SHOW, d, hi=2 if t > L[1]["start"] else -1)
        burst(ctx, *flag_pt(1), bk(t, m0[1], 0.6), COL[1], 90); burst(ctx, *flag_pt(2), bk(t, m3[1], 0.6), COL[2], 90)
        title2(ctx, t, TXT["yourturn"], YT, TXT["stepn"][2], TCOL[2], L[1]["start"])
        tk = (1 - ramp(t, L[1]["start"] - 0.4, L[1]["start"]))
        if tk > 0:
            pop(ctx, CX, CY - 10 + 6 * math.sin(T * 1.8), 1.0, 1.75, lambda c: name_tag(c, T, heart_k=kfrom(t, m0[1], 0.5), q=t < m0[1]), tk)
            burst(ctx, CX, CY, bk(t, m0[1], 0.7), "#FF8FA8", 200)
            if t > m0[1]: sparkles(ctx, T, T0 + m0[1], CX, CY - 30, 200, n=8, life=2.2)
        card_at(ctx, 2, t, T, L[1]["start"] + 0.1, L[2]["start"] - 0.1, fly_to=flag_pt(2))
        say(ctx, 410, 965, TXT["play"], t, L[2]["start"], m3[0] + 0.6, tail=-1)
        say(ctx, 690, 1150, TXT["yes"], t, m3[1], sc["dur"] + 1, tail=1)
        bk_ = kfrom(t, L[2]["start"] - 0.2, 0.4)
        if bk_ > 0:
            draw_at(ctx, 315, 1400 - abs(math.sin(T * 3)) * 25, lambda c: beach_ball(c, T, 46, T), 1.0, bk_)
        if t > m3[1]: floating_hearts(ctx, T, T0 + m3[1], 560, 1130, n=5, life=2.4)
        pills(ctx, t, [(TXT["lovely"], PINK, m0[1], L[1]["start"]), (TXT["steps"][2], TCOL[2], m1[1], L[2]["start"])])
        nod = beat(t, [m3[0] + 0.5, m3[0] + 0.95, m3[1], m3[2]], 0.4)
        mattw(ctx, T, t, mo, right=0.25 + 1.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.3) * (1 - ramp(t, lend(sc, 2), lend(sc, 2) + 0.4)),
              left=0.25 + 2.0 * ramp(t, m3[1], m3[1] + 0.3), look=0.4, hop=hop_at(t, m3[1], 14, 1.6))
        pip_def(ctx, T, t, nod=nod, happy=1.0 if t > m3[1] or t < L[1]["start"] else 0.0, hop=hop_at(t, m3[1] + 0.2, 14, 1.6))
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m3[1], 14, 1.6), wave=2.2 if t > m3[2] else None)
    elif s == 7:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        stages = sum(kfrom(t, m, 0.4) for m in (m2[0], m2[1], m2[2], m2[4]))
        playground(ctx, T, castle=stages)
        d = done_upto(3); d[3] = kfrom(t, L[3]["start"], 0.5)
        bunting(ctx, T, SHOW, d, hi=3 if t < L[3]["start"] else -1, glow_all=0.5 * ramp(t, L[3]["start"] + 0.2, L[3]["start"] + 0.6))
        burst(ctx, *flag_pt(3), bk(t, L[3]["start"], 0.6), COL[3], 90)
        title2(ctx, t, TXT["stepn"][3], TCOL[3], TXT["together"], PINK, L[3]["start"])
        card_at(ctx, 3, t, T, L[0]["start"] + 0.1, L[1]["start"] - 0.1, fly_to=flag_pt(3))
        # the shovel goes from Matt to Pip
        sk = kfrom(t, L[1]["start"] - 0.1, 0.4)
        p = ease(seq(t, m1[0] + 0.5, 1.0))
        sx = lerp(285, 600, p); sy = lerp(1230, 1290, p) - math.sin(p * pi) * 90
        srot = lerp(0.3, -0.5, p) + 0.5 * beat(t, [m2[0], m2[2]], 0.5)
        if sk > 0:
            draw_at(ctx, sx, sy, shovel, 0.9, sk, srot)
            draw_at(ctx, 315, 1405 - 20 * beat(t, [m2[1], m2[3]], 0.5), bucket, 0.75, sk, 0.0)
        for m in m2[:4]:
            k = bk(t, m, 0.6)
            if k > 0:
                for j in range(5):
                    a = -pi * (0.15 + 0.7 * j / 4)
                    ctx.new_path(); ctx.arc(CASTLE_X + math.cos(a) * 90 * k, 1440 + math.sin(a) * 60 * k, 8 * (1 - k), 0, 2 * pi)
                    ctx.set_source_rgba(*hexc("#E9C27A", 1 - k)); ctx.fill()
        if t > m2[4]: sparkles(ctx, T, T0 + m2[4], CASTLE_X, 1290, 150, n=8, life=2.4)
        if t > L[3]["start"]: floating_hearts(ctx, T, T0 + L[3]["start"], 520, 1150, n=5, life=2.4)
        pills(ctx, t, [(TXT["steps"][3], TCOL[3], m0[1], L[1]["start"]), (TXT["here"], ORNG, m1[0], m1[1] - 0.05),
                       (TXT["share"], PINK, m1[1], L[2]["start"]), (TXT["scoop"], ORNG, m2[0], m2[1] - 0.05),
                       (TXT["pat"], BLUE, m2[1], m2[2] - 0.05), (TXT["scoop"], ORNG, m2[2], m2[3] - 0.05),
                       (TXT["pat"], BLUE, m2[3], m2[4] - 0.05), (TXT["castle"], GREEN, m2[4], L[3]["start"]),
                       (TXT["together"], PINK, L[3]["start"] + 0.1, sc["dur"] + 1)])
        give = ramp(t, m1[0], m1[0] + 0.4) * (1 - ramp(t, m1[0] + 1.4, m1[0] + 1.8))
        mattw(ctx, T, t, mo, right=0.25 + 1.3 * give, left=0.25 + 2.0 * ramp(t, L[3]["start"], L[3]["start"] + 0.3), look=0.5,
              hop=sum(hop_at(t, m, 8, 0.5) for m in m2[1::2]) + hop_at(t, L[3]["start"], 14, 1.4))
        pip_def(ctx, T, t, happy=1.0 if t > m1[1] else 0.0, hop=sum(hop_at(t, m, 8, 0.5) for m in m2[0::2][:2]) + hop_at(t, L[3]["start"], 14, 1.4),
                wave=0.9 * beat(t, [m2[0], m2[2]], 0.5))
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, m2[4], 16, 1.4), wave=2.2 if t > L[3]["start"] else None)
    elif s == 8:
        m1 = marks(sc, 1)
        playground(ctx, T, castle=4.0)
        bunting(ctx, T, SHOW, [1.0] * 4)
        title2(ctx, t, TXT["bunny_t"], PURP, TXT["yourturn"], YT, m1[1])
        glow(ctx, BX, 1360, 150, 0.7 * ramp(t, L[0]["start"], L[0]["start"] + 0.4) * (1 - ramp(t, L[1]["start"] + 0.5, L[1]["start"] + 1.0)), T)
        order = [3, 0, 2]
        OX = [255, 495, 735]
        for j, i in enumerate(order):
            k = kfrom(t, L[1]["start"] + 0.2 + j * 0.25, 0.45)
            pop(ctx, OX[j], 920 + 6 * math.sin(T * 2 + j), k, 0.66, lambda c, i=i: step_card(c, i, T))
        ear_cue(ctx, 495, 1130, kfrom(t, m1[1] + 0.3, 0.5), T)
        pills(ctx, t, [(TXT["first"], PURP, m1[0] + 0.3, m1[1] + 0.2)], y=1150)
        mattw(ctx, T, t, mo, look=0.5, right=0.25 + 1.3 * ramp(t, L[0]["start"], L[0]["start"] + 0.4) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)))
        pip_def(ctx, T, t)
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[0]["start"] + 0.3, 22, 1.6))
    elif s == 9:
        m0 = marks(sc, 0); m1 = marks(sc, 1); m2 = marks(sc, 2)
        playground(ctx, T, castle=4.0)
        bunting(ctx, T, SHOW, [1.0] * 4, glow_all=0.5 * ramp(t, m2[1], m2[1] + 0.4))
        title2(ctx, t, TXT["gotit"], GREEN, TXT["newfriends"], PINK, L[2]["start"])
        order = [3, 0, 2]; OX = [255, 495, 735]
        out = 1 - ramp(t, L[1]["start"] - 0.3, L[1]["start"])
        for j, i in enumerate(order):
            if out <= 0: break
            if i == 0:
                glow(ctx, OX[j], 920, 170, 0.8 * kfrom(t, L[0]["start"] - 0.1, 0.4) * out, T)
                pop(ctx, OX[j], 920 + 6 * math.sin(T * 2), 1.0, 0.66 + 0.12 * kfrom(t, L[0]["start"], 0.5), lambda c: step_card(c, 0, T), out)
            else:
                pop(ctx, OX[j], 920, 1.0, 0.66, lambda c, i=i: step_card(c, i, T), out * (1 - 0.65 * ramp(t, L[0]["start"], L[0]["start"] + 0.4)))
        burst(ctx, OX[1], 920, bk(t, L[0]["start"], 0.7), "#FFD45A", 160)
        if t > m0[1]: sparkles(ctx, T, T0 + m0[1], OX[1], 900, 170, n=8, life=2.0)
        # then: say your name, ask to play
        for j, (i, m) in enumerate(((1, m1[0]), (2, m1[1]))):
            k = kfrom(t, m, 0.45) * (1 - ramp(t, L[2]["start"] - 0.3, L[2]["start"]))
            pop(ctx, 340 + j * 340, 930 + 6 * math.sin(T * 2 + j), k, 0.72, lambda c, i=i: step_card(c, i, T))
        if t > L[2]["start"]:
            floating_hearts(ctx, T, T0 + L[2]["start"], 540, 1100, n=6, life=2.6)
            hk = kfrom(t, L[2]["start"], 0.5)
            pop(ctx, CX, 900, hk, 1.0 + 0.05 * math.sin(T * 4), lambda c: (heart(c, 0, 0, 140), fs(c, "#FF8FA8", "#D9467A", 6)))
        pills(ctx, t, [(TXT["steps"][0], TCOL[0], m0[0] + 0.1, m0[1] - 0.05), (TXT["great"], GREEN, m0[1], L[1]["start"] - 0.1)], y=1150)
        cheer = ramp(t, m2[0], m2[0] + 0.3)
        mattw(ctx, T, t, mo, look=0.5, left=0.25 + 2.1 * cheer, right=0.25 + 2.1 * cheer, hop=hop_at(t, m2[0], 16, 2.0))
        pip_def(ctx, T, t, wave=(1.5 + 0.3 * math.sin(T * 6)) * ramp(t, L[0]["start"] + 0.4, L[0]["start"] + 0.8) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.4)),
                happy=1.0 if t > L[0]["start"] + 0.4 else 0.0, hop=hop_at(t, m2[0] + 0.2, 16, 2.0))
        bunny(ctx, BX, GROUND, BS, T, wave=(1.5 + 0.3 * math.sin(T * 5)) if t < L[1]["start"] + 0.2 else (2.2 if t > m2[0] else None),
              hop=hop_at(t, m2[0], 16, 2.0))
    elif s == 10:
        m1 = marks(sc, 1)
        playground(ctx, T, castle=4.0)
        title(ctx, TXT["play_t"], t, GREEN)
        amp = 0.16 + 0.14 * ramp(t, m1[0], m1[2] + 0.3)
        ang = amp * math.sin((T - T0) * 2 * pi / 1.6)
        sk = kfrom(t, 0.1, 0.5)
        ctx.push_group()
        swing_set(ctx, T, ang, lambda c, x, y: pip(c, x, y, 0.62, T, wave=1.0 + 0.2 * math.sin(T * 4), happy=1.0))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(sk)
        if t > L[2]["start"]: floating_hearts(ctx, T, T0 + L[2]["start"], 560, 1000, n=5, life=2.4)
        pills(ctx, t, [(TXT["swing"], ORNG, m1[0], m1[2] - 0.05),
                       (TXT["high"], BLUE, m1[2], L[2]["start"]), (TXT["fun"], PINK, L[2]["start"] + 0.1, sc["dur"] + 1)], y=640)
        cl = 0.25 + 2.3 * ramp(t, m1[0] - 0.3, m1[0]) + 0.3 * beat(t, m1, 0.5)
        mattw(ctx, T, t, mo, left=cl, right=cl, look=0.5, hop=hop_at(t, L[2]["start"], 12, 1.4))
        bunny(ctx, BX, GROUND, BS, T, wave=2.2 + 0.3 * beat(t, m1, 0.5), hop=hop_at(t, m1[0], 12, 3.0))
    elif s == 11:
        m1 = marks(sc, 1)
        playground(ctx, T, castle=4.0)
        title(ctx, TXT["rem_t"], t, PINK)
        GX = [400, 690]; GY = [790, 1040]
        for i in range(4):
            k = kfrom(t, m1[i] - 0.1, 0.45)
            x = GX[i % 2]; y = GY[i // 2]
            if 0 < k < 1: glow(ctx, x, y, 150, 1 - k, T)
            g = 0.5 * ramp(t, L[2]["start"], L[2]["start"] + 0.4)
            if g > 0: glow(ctx, x, y, 160, g, T)
            pop(ctx, x, y + 5 * math.sin(T * 2 + i), k, 0.78 + 0.05 * beat(t, [m1[i] + 0.3], 0.6), lambda c, i=i: step_card(c, i, T))
        if t > L[2]["start"]: floating_hearts(ctx, T, T0 + L[2]["start"], 545, 1190, n=5, life=2.4)
        mattw(ctx, T, t, mo, look=0.5, left=0.25 + 2.0 * ramp(t, L[2]["start"], L[2]["start"] + 0.3), hop=hop_at(t, L[2]["start"], 12, 1.4),
              wave_on=ramp(t, m1[0] - 0.2, m1[0] + 0.1) * (1 - ramp(t, m1[1] - 0.2, m1[1])))
        pip_def(ctx, T, t, happy=1.0, hop=hop_at(t, L[2]["start"] + 0.2, 12, 1.4))
        bunny(ctx, BX, GROUND, BS, T, hop=hop_at(t, L[2]["start"], 12, 1.4), wave=2.2 if t > L[2]["start"] else None)
    else:
        m0 = marks(sc, 0)
        playground(ctx, T, castle=4.0)
        bunting(ctx, T, SHOW, [1.0] * 4, glow_all=0.3)
        title(ctx, TXT["bye_t"], t, PINK)
        floating_hearts(ctx, T, T0 + 0.6, 540, 1150, n=6, life=3.0)
        if t > 3.6: floating_hearts(ctx, T, T0 + 3.6, 540, 1150, n=6, life=3.0)
        hk = kfrom(t, 0.4, 0.6)
        pop(ctx, CX, 930, hk, 1.0 + 0.05 * math.sin(T * 3), lambda c: (heart(c, 0, 0, 130), fs(c, "#FF8FA8", "#D9467A", 6)))
        mattw(ctx, T, t, mo, wave_on=1.0, look=0.4, hop=hop_at(t, 0.5, 10, 1.0))
        pip_def(ctx, T, t, wave=1.6 + 0.35 * math.sin(T * 7), happy=1.0, hop=hop_at(t, m0[0] + 0.3, 12, 1.0))
        bunny(ctx, BX, GROUND, BS, T, wave=1.5 + 0.3 * math.sin(T * 5), hop=hop_at(t, m0[1], 12, 1.0))
