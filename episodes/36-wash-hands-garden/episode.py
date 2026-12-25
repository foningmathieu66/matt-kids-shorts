"""Episode 36: Wash Your Hands in the Garden — a lesson with examples.
Second pass through lesson 6 (washing hands). Episode 6 was a game in a bathroom;
this one is a step-by-step lesson outdoors: Matt and Bunny plant flowers in the garden,
get muddy hands, and wash at a wooden garden wash stand with a tap, a blue basin,
a soap dish and a towel. Examples of when to wash (after playing outside, before eating,
after a sneeze), then the five steps (water, soap, scrub, rinse, dry) with close-ups of
Matt's hands, three your-turn moments (rub, count to ten, pat dry), a "what comes next?"
game while Bunny washes her paws, a picnic snack, a checklist recap and floating bubbles.
The hook: a big pink soap bar and rainbow bubbles pop in under the title."""
from lib import *

N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Your-turn questions in scenes 8 and 10 end the scene; the answer opens the next one,
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn to wash our hands!"),
    (1, N, "Soap and water make bubbles!"),
    (2, N, "Matt and Bunny are in the garden."),
    (2, M, "We planted pretty flowers!|Oh! Look at my hands."),
    (2, N, "Muddy hands!|Time to wash them clean."),
    (3, N, "When do we wash our hands?"),
    (3, N, "After playing outside,|before we eat,|and after a sneeze!"),
    (3, M, "Clean hands help us stay healthy!"),
    (4, N, "Step one:|water!"),
    (4, M, "I turn on the water,|and make my hands wet."),
    (4, N, "Splash, splash!"),
    (5, N, "Step two:|soap!"),
    (5, M, "A little soap on my hands.|Look, bubbles!"),
    (5, N, "Your turn!|Rub your hands together...|rub, rub, rub!|Great job!"),
    (6, N, "Step three:|scrub!"),
    (6, N, "Scrub the fronts,|the backs,|between the fingers,|and the thumbs!"),
    (7, N, "Your turn!|Let's scrub and count to ten!"),
    (7, N, "One,|two,|three,|four,|five,|six,|seven,|eight,|nine,|ten!"),
    (7, M, "Wonderful counting!"),
    (8, N, "Step four:|rinse!"),
    (8, M, "The water washes the bubbles away."),
    (8, N, "Where do the bubbles go?|Your turn!"),
    (9, N, "Down, down, down!|Bye-bye, bubbles!"),
    (9, N, "Step five:|dry!"),
    (9, M, "I pat my hands with a soft towel."),
    (9, N, "Your turn!|Pat, pat, pat!|Lovely!"),
    (10, N, "Now it's Bunny's turn!"),
    (10, N, "Water,|soap,|scrub...|What comes next?|Your turn!"),
    (11, N, "Rinse!|And then, dry!"),
    (11, M, "Great job, Bunny!|Your paws are clean!"),
    (11, N, "Clean hands!|Time for a picnic snack."),
    (12, N, "Let's remember!|Water,|soap,|scrub,|rinse,|and dry!"),
    (12, M, "Clean hands are happy hands!"),
    (13, N, "Look at all the bubbles!|Bye-bye, friends!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]
TITLE = "Wash Your Hands in the Garden"

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Wash Your Hands!", hook="What makes bubbles?", soapwater="Soap and water!",
    garden_t="In the Garden", planted="We planted flowers!", look="Look at my hands!", muddy="Muddy hands!", wash="Time to wash!",
    when_t="When Do We Wash?", whenq="When do we wash?", ex=["After playing", "Before eating", "After a sneeze"],
    healthy="Clean hands help us!",
    steps=["Water", "Soap", "Scrub", "Rinse", "Dry"], step_t=["Step 1: Water", "Step 2: Soap", "Step 3: Scrub", "Step 4: Rinse", "Step 5: Dry"],
    turnon="Turn on the water", wet="Wet hands", splash="Splash, splash!",
    littlesoap="A little soap", bubbles="Bubbles!", yourturn="Your Turn!", rub="Rub your hands...", rub3="Rub, rub, rub!",
    great="Great job!", great_t="Great Job!",
    parts=["Fronts", "Backs", "Fingers", "Thumbs"],
    count="Count to ten!", wonderful="Wonderful!",
    away="Bubbles wash away", where="Where do they go?",
    down="Down, down, down!", byebub="Bye-bye, bubbles!", towel="A soft towel", pat3="Pat, pat, pat!", lovely="Lovely!",
    bunny_t="Bunny's Turn", game_t="What Comes Next?", next="What comes next?",
    rinse="Rinse!", thendry="Then dry!", paws="Clean paws!", clean="Clean hands!", picnic_t="Picnic Time!", snack="Picnic snack!",
    rem_t="Let's Remember!", happy="Clean hands, happy hands!",
    bye_t="Bye-Bye, Friends!", allbub="So many bubbles!", bye="Bye-bye, friends!",
)

# ---------------- colors and layout ----------------
RED, BLUE, YEL, GOLD = "#E5533D", "#2F78C4", "#F2C230", "#D99A00"
PINK, GREEN, TEAL, PURP, ORNG = "#D9467A", "#3FA34D", "#1E9AA0", "#8A5CC8", "#E0742A"
YT = "#E8467C"
SCOL = [BLUE, PURP, TEAL, "#2A8FD6", ORNG]      # one color per step
MX, MS = 230, 0.7
BX, BS = 880, 0.5
SX = 560                 # wash stand centre
RIM = 1262               # basin rim height
SPOUT = (566, 1192)      # where the water comes out
IX, IY, IR = 560, 895, 190   # close-up circle
CHEER = 2.5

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

def q_cue(ctx, x, y, k, T):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 78, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(9); c.stroke()
        text(c, "?", 0, 38, 112, YT)
    glow(ctx, x, y, 130, 0.6 * k, T, "#FFE3EC")
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

def label_tag(ctx, x, y, s, col, k, maxw=220, size=40):
    def d(c):
        c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        w = min(c.text_extents(s).x_advance, maxw) + 30
        rrect(c, -w / 2, -30, w, 60, 30); c.set_source_rgba(1, 1, 1, 0.93); c.fill()
        fit_text(c, s, 0, 14, size, maxw, col)
    pop(ctx, x, y, k, 1.0, d)

def mattw(ctx, T, mo, x=MX, s=MS, left=0.25, right=0.25, hop=0.0, look=0.4, wave_on=0.0, cheer=0.0, wash=0.0):
    l = left + (CHEER - left) * cheer
    r = right + (CHEER - right) * cheer
    r = r + (1.25 + 0.08 * math.sin(T * 9) - r) * wash      # hand reaching into the basin
    r = r + (wave_angle(T) - r) * wave_on
    matt(ctx, x, GROUND, s, T, left=l, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None):
    bunny(ctx, x, GROUND, s, T, wave=wave, hop=hop, flip=True)

def bwave(T):
    return 2.2 + 0.3 * math.sin(T * 5)

# ---------------- bubbles and drops ----------------
def one_bubble(ctx, x, y, r, a=1.0, tint=None):
    if r <= 0.5 or a <= 0: return
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi)
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(tint or "#8FC3E8", 0.9 * a)); ctx.set_line_width(max(2, r * 0.12)); ctx.stroke()
    ctx.new_path(); ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.22, 0, 2 * pi)
    ctx.set_source_rgba(1, 1, 1, 0.95 * a); ctx.fill()

RAINBOW = ["#FF8FA8", "#FFB347", "#FFD43B", "#69DB7C", "#4DABF7", "#B197FC"]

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

def float_bubbles(ctx, T, n=14, y0=600, y1=1450, a=0.9, speed=0.09, big=1.0):
    for i in range(n):
        p = (T * speed + i / n) % 1
        x = 70 + (i * 131) % 880 + math.sin(T + i) * 25
        y = y1 - p * (y1 - y0)
        one_bubble(ctx, x, y, (18 + (i % 3) * 10) * big, a * math.sin(p * pi), RAINBOW[i % 6])

def drop_path(ctx, s=1.0):
    ctx.new_path(); ctx.move_to(0, -46 * s)
    ctx.curve_to(18 * s, -20 * s, 34 * s, 0, 34 * s, 14 * s)
    ctx.arc(0, 14 * s, 34 * s, 0, pi)
    ctx.curve_to(-34 * s, 0, -18 * s, -20 * s, 0, -46 * s); ctx.close_path()

# ---------------- props ----------------
def soap_bar(c, T=0.0):
    """Big pink soap bar, centred."""
    rrect(c, -95, -55, 190, 110, 48); fs(c, "#FF9EC0", "#C9577F", 6)
    rrect(c, -72, -36, 144, 60, 30); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    heart(c, 0, -4, 22); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    ellipse(c, -55, -30, 18, 8, -0.3); c.set_source_rgba(1, 1, 1, 0.8); c.fill()

def icon_water(c):
    drop_path(c, 1.25); fs(c, "#5DB8F0", lw=5)
    ellipse(c, -14, 12, 8, 15); c.set_source_rgba(1, 1, 1, 0.7); c.fill()

def icon_soap(c):
    c.save(); c.scale(0.55, 0.55); soap_bar(c); c.restore()

def icon_scrub(c):
    for x, y, r in ((-24, 12, 26), (18, -8, 32), (28, 30, 17), (-32, -26, 15), (-2, -38, 13)):
        one_bubble(c, x, y, r)

def icon_rinse(c):
    for x, y, s in ((-30, -6, 0.6), (0, 16, 0.65), (30, -6, 0.6)):
        c.save(); c.translate(x, y); drop_path(c, s); fs(c, "#7FD3C6", lw=3); c.restore()

def towel(c, col="#F7A35C"):
    """Origin at the top centre."""
    rrect(c, -60, 0, 120, 180, 18); fs(c, col, lw=5)
    for y in (128, 150):
        c.rectangle(-58, y, 116, 9); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
    rrect(c, -60, 0, 120, 28, 14); c.set_source_rgba(*hexc("#E08A45", 0.6)); c.fill()

def icon_dry(c):
    c.save(); c.scale(0.45, 0.45); c.translate(0, -90); towel(c); c.restore()

STEP_ICONS = [icon_water, icon_soap, icon_scrub, icon_rinse, icon_dry]

def icon_play(c):   # a red ball and a little spade
    ball(c, -14, 10, 44, 0.4)
    c.save(); c.translate(40, -20); c.rotate(0.5)
    rrect(c, -6, -60, 12, 60, 5); fs(c, "#B07A55", lw=3)
    c.new_path(); c.move_to(-20, 0); c.line_to(20, 0); c.line_to(14, 30); c.curve_to(6, 44, -6, 44, -14, 30); c.close_path(); fs(c, "#9AA7B5", lw=3)
    c.restore()

def strawberry(c, r=34):
    c.new_path(); c.move_to(0, r * 1.1)
    c.curve_to(-r * 1.2, r * 0.2, -r * 1.0, -r * 0.8, 0, -r * 0.6)
    c.curve_to(r * 1.0, -r * 0.8, r * 1.2, r * 0.2, 0, r * 1.1); c.close_path(); fs(c, "#F0524E", lw=4)
    for x, y in ((-12, -10), (12, -8), (0, 10), (-16, 14), (16, 16), (0, -22)):
        ellipse(c, x * r / 34, y * r / 34, 3, 4); c.set_source_rgba(1, 0.93, 0.6, 1); c.fill()
    for a in (-0.9, -0.3, 0.3, 0.9):
        ellipse(c, math.sin(a) * r * 0.4, -r * 0.7, r * 0.18, r * 0.36, a); fs(c, "#5CB85C", lw=3)

def icon_eat(c):    # plate with strawberries
    ellipse(c, 0, 18, 70, 26); fs(c, "#FFFFFF", lw=4)
    ellipse(c, 0, 16, 50, 16); c.set_source_rgba(*hexc("#EAF2F8")); c.fill()
    for x, y in ((-26, 0), (24, 2), (0, -14)):
        c.save(); c.translate(x, y); strawberry(c, 22); c.restore()

def icon_sneeze(c):  # tissue box with a heart
    c.new_path(); c.move_to(-22, -6)
    c.curve_to(-30, -42, -6, -54, 0, -36); c.curve_to(8, -58, 34, -42, 22, -6); c.close_path()
    fs(c, "#FFFFFF", lw=4)
    rrect(c, -50, -8, 100, 56, 14); fs(c, "#9FD8FF", lw=4)
    heart(c, 0, 18, 11); c.set_source_rgba(*hexc("#FF8FA8")); c.fill()

EX_ICONS = [icon_play, icon_eat, icon_sneeze]

def icon_card(c, f, col, r=105, lit=0.0, T=0.0):
    c.new_path(); c.arc(5, 8, r, 0, 2 * pi); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(9); c.stroke()
    c.save(); c.scale(r / 105, r / 105); f(c); c.restore()

def q_card(c, r=105):
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(YT)); c.set_line_width(9); c.set_dash([18, 12]); c.stroke(); c.set_dash([])
    text(c, "?", 0, r * 0.4, r * 1.2, YT)

# ---------------- hands close-up ----------------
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
    for x, y, rx, ry in ((-14, -10, 13, 10), (18, 18, 10, 8), (4, -40, 8, 7), (-22, 28, 8, 6), (-30, -70, 7, 6)):
        ellipse(ctx, x, y, rx, ry); ctx.set_source_rgba(*hexc("#8B5E3C", 0.85 * a)); ctx.fill()

def hands_view(ctx, T, rub=0.0, back=False, mud=0.0, bub=0.0, drops=0.0, part=None, pk=0.0, shinek=0.0, towel_k=0.0, pat=0.0):
    """Contents of the close-up circle, drawn around (0,0)."""
    d = 10 * math.sin(T * 2 * pi * 1.3) * rub
    ctx.save(); ctx.scale(0.88, 0.88)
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
    if towel_k > 0:
        ctx.save(); ctx.translate(0, -175 + 160 * ease_out(towel_k) + 14 * pat); ctx.rotate(0.05 * math.sin(T * 3))
        ctx.push_group(); rrect(ctx, -150, 0, 300, 150, 26); fs(ctx, "#F7A35C", lw=5)
        for y in (100, 122):
            ctx.rectangle(-148, y, 296, 10); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, towel_k * 1.5)); ctx.restore()
    if shinek > 0:
        for i, (x, y) in enumerate(((-90, -110), (95, -70), (-20, -160), (60, 110))):
            star(ctx, x, y, 18 + 6 * (i % 2), T + i)
            ctx.set_source_rgba(*hexc("#FFD45A", shinek * (0.6 + 0.4 * math.sin(T * 4 + i)))); ctx.fill()
    ctx.restore()

def inset(ctx, k, draw, col=BLUE, x=IX, y=IY, r=IR):
    """Round close-up window (a garden-green frame)."""
    if k <= 0: return
    s = 0.6 + 0.4 * ease_out(k)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    ctx.new_path(); ctx.arc(0, 0, r + 16, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#EAF6FD")); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.arc(0, 0, r - 6, 0, 2 * pi); ctx.clip(); draw(ctx); ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(10); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

# ---------------- the garden ----------------
TULIPS = [(40 + i * 92, ("#FF8FA8", "#FFD43B", "#B197FC", "#FF9F68")[i % 4]) for i in range(12)]

def garden(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, 1300)
    g.add_color_stop_rgb(0, *hexc("#9ED6F7")[:3]); g.add_color_stop_rgb(1, *hexc("#EAF8FF")[:3])
    ctx.set_source(g); ctx.paint()
    # soft sun at the top left (no face)
    for r, a in ((170, 0.12), (125, 0.2)):
        ctx.new_path(); ctx.arc(150, 860, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(150, 860, 82, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    for x0, y, s, sp in ((300, 760, 0.8, 6), (820, 960, 0.7, 4)):
        x = (x0 + T * sp) % 1400 - 160
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for dx, dy, r in ((0, 0, 50), (50, -22, 60), (105, 0, 50), (50, 14, 50)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # far hedge
    ctx.new_path(); ctx.move_to(0, 1130)
    for i in range(12):
        ctx.curve_to(i * 95 + 20, 1080, i * 95 + 75, 1080, i * 95 + 95, 1130)
    ctx.line_to(1080, 1300); ctx.line_to(0, 1300); ctx.close_path(); ctx.set_source_rgba(*hexc("#7CC383")); ctx.fill()
    # white picket fence
    for i in range(14):
        x = i * 80 + 10
        ctx.new_path(); ctx.move_to(x, 1340); ctx.line_to(x, 1175); ctx.line_to(x + 25, 1150); ctx.line_to(x + 50, 1175); ctx.line_to(x + 50, 1340)
        ctx.close_path(); fs(ctx, "#FFFDF7", "#C9B8A8", 4)
    for y in (1200, 1290):
        ctx.rectangle(0, y, 1080, 22); fs(ctx, "#F6F0E6", "#C9B8A8", 3)
    # grass
    ctx.new_path(); ctx.move_to(0, 1330); ctx.curve_to(300, 1310, 700, 1320, 1080, 1335)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#8ED081")); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1560); ctx.curve_to(400, 1530, 700, 1550, 1080, 1570)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#79C26E")); ctx.fill()
    # tulips along the fence
    for i, (x, col) in enumerate(TULIPS):
        sw = math.sin(T * 1.3 + i) * 3
        ctx.new_path(); ctx.move_to(x, 1360); ctx.line_to(x + sw, 1300)
        ctx.set_source_rgba(*hexc("#4E9F3D")); ctx.set_line_width(7); ctx.stroke()
        ctx.new_path(); ctx.move_to(x + sw - 18, 1300); ctx.line_to(x + sw - 18, 1278); ctx.line_to(x + sw - 9, 1288)
        ctx.line_to(x + sw, 1274); ctx.line_to(x + sw + 9, 1288); ctx.line_to(x + sw + 18, 1278); ctx.line_to(x + sw + 18, 1300)
        ctx.curve_to(x + sw + 18, 1316, x + sw - 18, 1316, x + sw - 18, 1300); ctx.close_path(); fs(ctx, col, lw=3)
    # a butterfly drifting
    bx = 760 + 160 * math.sin(T * 0.35); by = 1040 + 40 * math.sin(T * 0.9)
    f = 0.5 + 0.5 * abs(math.sin(T * 7))
    for sgn in (-1, 1):
        ellipse(ctx, bx + sgn * 13 * f, by, 14 * f, 18, sgn * 0.3); ctx.set_source_rgba(*hexc("#FFB3C6")); ctx.fill()
    ellipse(ctx, bx, by, 4, 12); ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.fill()

def pot(ctx, x, y, col, T, i=0, k=1.0):
    """Terracotta flower pot, base at (x,y)."""
    if k <= 0: return
    def d(c):
        sw = math.sin(T * 1.4 + i) * 0.05
        c.save(); c.rotate(sw)
        c.new_path(); c.move_to(0, -60); c.line_to(0, -150); c.set_source_rgba(*hexc("#4E9F3D")); c.set_line_width(9); c.stroke()
        ellipse(c, -22, -95, 20, 9, -0.5); c.set_source_rgba(*hexc("#5CB85C")); c.fill()
        for a in range(6):
            ang = a * pi / 3
            ellipse(c, 22 * math.cos(ang), -160 + 22 * math.sin(ang), 15, 15); fs(c, col, lw=3)
        c.new_path(); c.arc(0, -160, 12, 0, 2 * pi); c.set_source_rgba(*hexc("#F7B733")); c.fill()
        c.restore()
        c.new_path(); c.move_to(-50, -66); c.line_to(50, -66); c.line_to(38, 0); c.line_to(-38, 0); c.close_path(); fs(c, "#D9784A", lw=4)
        rrect(c, -58, -80, 116, 24, 8); fs(c, "#E58A5C", lw=4)
    pop(ctx, x, y, k, 1.0, d)

def stand(ctx, T, water=0.0, soap=1.0, towel_on=1.0, bub=0.0, handle=0.0, alpha=1.0):
    """Wooden garden wash stand with a tap, a blue basin, a soap dish and a towel."""
    if alpha <= 0: return
    ctx.push_group()
    WOOD, WOOD_D = "#C68A55", "#8E5B33"
    # legs
    for lx in (SX - 160, SX + 130):
        rrect(ctx, lx, RIM + 30, 30, GROUND - RIM - 30, 8); fs(ctx, WOOD, WOOD_D, 4)
    rrect(ctx, SX - 150, 1430, 300, 20, 8); fs(ctx, WOOD, WOOD_D, 4)
    # back board with the pipe
    rrect(ctx, SX - 30, 1125, 60, RIM - 1125, 12); fs(ctx, "#B9C7D3", "#7E8C99", 4)
    # tap: pipe arching over the basin
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(SX - 8, 1225); ctx.line_to(SX - 8, 1160); ctx.curve_to(SX - 8, 1128, SX + 10, 1128, SPOUT[0], SPOUT[1] - 20)
    ctx.set_source_rgba(*hexc("#7E8C99")); ctx.set_line_width(30); ctx.stroke()
    ctx.new_path(); ctx.move_to(SX - 8, 1225); ctx.line_to(SX - 8, 1160); ctx.curve_to(SX - 8, 1128, SX + 10, 1128, SPOUT[0], SPOUT[1] - 20)
    ctx.set_source_rgba(*hexc("#C8D6E2")); ctx.set_line_width(22); ctx.stroke()
    # round handle
    ctx.save(); ctx.translate(SX - 8, 1200); ctx.rotate(handle * pi / 2)
    for a in (0, pi / 2):
        ctx.save(); ctx.rotate(a); rrect(ctx, -34, -9, 68, 18, 9); fs(ctx, "#4DABF7", "#2F78C4", 3); ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, 12, 0, 2 * pi); fs(ctx, "#E3F2FD", "#2F78C4", 3)
    ctx.restore()
    # water stream
    if water > 0:
        h = (RIM - SPOUT[1] + 10) * min(1, water * 1.4)
        g = cairo.LinearGradient(SPOUT[0] - 14, 0, SPOUT[0] + 14, 0)
        g.add_color_stop_rgba(0, *hexc("#6EC1F0", 0.75 * water)); g.add_color_stop_rgba(0.5, *hexc("#D6F0FF", 0.9 * water))
        g.add_color_stop_rgba(1, *hexc("#6EC1F0", 0.75 * water))
        rrect(ctx, SPOUT[0] - 13, SPOUT[1] - 4, 26, h, 12); ctx.set_source(g); ctx.fill()
        for i in range(5):
            p = (T * 2.2 + i / 5) % 1
            ctx.new_path(); ctx.arc(SPOUT[0] - 40 + i * 20, RIM - 12 - 30 * math.sin(p * pi), 6, 0, 2 * pi)
            ctx.set_source_rgba(*hexc("#8FD3FF", 0.8 * water * math.sin(p * pi))); ctx.fill()
    # table top
    rrect(ctx, SX - 190, RIM + 4, 380, 34, 10); fs(ctx, WOOD, WOOD_D, 4)
    # blue basin
    ctx.new_path(); ctx.move_to(SX - 150, RIM - 34); ctx.line_to(SX + 150, RIM - 34)
    ctx.curve_to(SX + 140, RIM + 10, SX + 100, RIM + 14, SX + 80, RIM + 14); ctx.line_to(SX - 80, RIM + 14)
    ctx.curve_to(SX - 100, RIM + 14, SX - 140, RIM + 10, SX - 150, RIM - 34); ctx.close_path(); fs(ctx, "#74C0FC", "#2F78C4", 5)
    ellipse(ctx, SX, RIM - 34, 150, 16); fs(ctx, "#D0EBFF", "#2F78C4", 4)
    if water > 0:
        ellipse(ctx, SX, RIM - 33, 120 * water, 10 * water); ctx.set_source_rgba(*hexc("#8FD3FF", 0.7)); ctx.fill()
    bubbles(ctx, T, SX, RIM - 44, 14, bub, spread=110, seed=1.1, size=1.0)
    # soap dish on the right of the table
    ellipse(ctx, SX + 168, RIM - 2, 40, 10); fs(ctx, "#FFFFFF", "#9FB3C8", 3)
    if soap > 0:
        ctx.save(); ctx.translate(SX + 168, RIM - 20); ctx.scale(0.28, 0.28)
        ctx.push_group(); soap_bar(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(soap); ctx.restore()
    # towel on a hook on the right side
    ctx.new_path(); ctx.arc(SX + 178, RIM + 54, 7, 0, 2 * pi); ctx.set_source_rgba(*hexc("#8E5B33")); ctx.fill()
    if towel_on > 0:
        ctx.save(); ctx.translate(SX + 178, RIM + 50); ctx.rotate(0.04 * math.sin(T * 1.3)); ctx.scale(0.62, 0.62)
        ctx.push_group(); towel(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(towel_on); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

def picnic(ctx, T, k):
    """Checked picnic blanket with strawberries, sandwiches and cups."""
    if k <= 0: return
    ctx.push_group()
    y0, y1 = 1360, 1540
    ctx.new_path(); ctx.move_to(SX - 210, y0); ctx.line_to(SX + 210, y0); ctx.line_to(SX + 290, y1); ctx.line_to(SX - 290, y1); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.save(); ctx.clip()
    for i in range(-8, 9):
        ctx.new_path(); ctx.move_to(SX + i * 52, y0); ctx.line_to(SX + i * 72, y1); ctx.line_to(SX + i * 72 + 36, y1); ctx.line_to(SX + i * 52 + 26, y0); ctx.close_path()
        ctx.set_source_rgba(*hexc("#F26B6B", 0.55)); ctx.fill()
    for j in range(4):
        y = y0 + j * 45
        ctx.rectangle(0, y, 1080, 22); ctx.set_source_rgba(*hexc("#F26B6B", 0.45)); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.move_to(SX - 210, y0); ctx.line_to(SX + 210, y0); ctx.line_to(SX + 290, y1); ctx.line_to(SX - 290, y1); ctx.close_path()
    ctx.set_source_rgba(*hexc("#B94A4A", 0.6)); ctx.set_line_width(4); ctx.stroke()
    ctx.save(); ctx.translate(SX - 80, 1440); icon_eat(ctx); ctx.restore()
    for j, x in enumerate((SX + 90, SX + 150)):   # sandwich triangles
        ctx.new_path(); ctx.move_to(x - 40, 1470); ctx.line_to(x + 40, 1470); ctx.line_to(x, 1410 + j * 6); ctx.close_path(); fs(ctx, "#F4D9A0", "#B9894A", 4)
        ctx.new_path(); ctx.move_to(x - 30, 1462); ctx.line_to(x + 30, 1462); ctx.set_source_rgba(*hexc("#6CC25C")); ctx.set_line_width(6); ctx.stroke()
    for x, col in ((SX + 220, "#FFA94D"), (SX - 210, "#69DB7C")):
        rrect(ctx, x - 22, 1420, 44, 54, 10); fs(ctx, col, lw=4)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k))

def count_ring(ctx, x, y, n, k, T, col=TEAL):
    """Big number in a circle with ten dots around it; n dots are lit."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 135, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
        c.set_source_rgba(*hexc(col)); c.set_line_width(10); c.stroke()
        for i in range(10):
            a = -pi / 2 + i * 2 * pi / 10
            c.new_path(); c.arc(170 * math.cos(a), 170 * math.sin(a), 20, 0, 2 * pi)
            if i < n:
                c.set_source_rgba(*hexc(RAINBOW[i % 6])); c.fill_preserve(); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(4); c.stroke()
            else:
                c.set_source_rgba(1, 1, 1, 0.75); c.fill_preserve(); c.set_source_rgba(*hexc(col, 0.4)); c.set_line_width(4); c.stroke()
        if n > 0: text(c, str(n), 0, 52, 150, col)
    pop(ctx, x, y, k, 1.0, d)

def check_row(c, i, k_check, T, lit=0.0):
    """One row of the recap checklist (drawn relative to the row centre)."""
    col = SCOL[i]
    if lit > 0:
        rrect(c, -230, -44, 460, 88, 40); c.set_source_rgba(*hexc("#FFF2B8", 0.8 * lit)); c.fill()
    c.save(); c.translate(-165, 0); c.scale(0.4, 0.4); icon_card(c, STEP_ICONS[i], col); c.restore()
    fit_text(c, TXT["steps"][i], -10, 20, 58, 230, col)
    if k_check > 0:
        c.save(); c.translate(180, 0); s = 0.6 + 0.4 * ease_out(k_check); c.scale(s, s)
        c.new_path(); c.arc(0, 0, 34, 0, 2 * pi); c.set_source_rgba(*hexc(GREEN)); c.fill()
        c.new_path(); c.move_to(-16, 2); c.line_to(-4, 14); c.line_to(18, -12)
        c.set_source_rgba(1, 1, 1, 1); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.restore()

def checklist(ctx, t, T, times, k):
    if k <= 0: return
    ctx.push_group()
    rrect(ctx, 320, 700, 480, 500, 40); ctx.set_source_rgba(1, 1, 1, 0.94); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(TEAL)); ctx.set_line_width(8); ctx.stroke()
    for i in range(5):
        rk = kfrom(t, times[i] - 0.1, 0.4)
        if rk <= 0: continue
        ctx.save(); ctx.translate(560, 760 + i * 96)
        ctx.push_group(); check_row(ctx, i, kfrom(t, times[i] + 0.25, 0.35), T, beat(t, [times[i] + 0.1], 0.9)); ctx.pop_group_to_source()
        ctx.paint_with_alpha(min(1, rk * 1.6)); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6))

def card_row(ctx, t, T, ins, reveal_q=None, qk=0.0, xs=(180, 360, 540, 720, 900), y=900, r=78, lit=None):
    """Up to five step cards in a row. ins: start time per card (None = hidden)."""
    for i, ta in enumerate(ins):
        if ta is None: continue
        k = kfrom(t, ta - 0.1, 0.45)
        if k <= 0: continue
        yy = y + 6 * math.sin(T * 2 + i)
        if lit and lit[i] > 0: glow(ctx, xs[i], yy, r * 1.5, lit[i], T, "#FFF2B8")
        pop(ctx, xs[i], yy, k, 1.0, lambda c, i=i: icon_card(c, STEP_ICONS[i], SCOL[i], r))
        label_tag(ctx, xs[i], yy + r + 42, TXT["steps"][i], SCOL[i], k, maxw=150, size=38)
    if reveal_q is not None and qk > 0:
        pop(ctx, xs[reveal_q], y, qk, 1.0, lambda c: q_card(c, r))

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big pink soap bar and rainbow bubbles pop in under the title
        garden(ctx, T)
        stand(ctx, T)
        s1 = L[1]["start"]; s2 = L[2]["start"]
        glow(ctx, 540, 930, 320, 0.9 * kfrom(t, 0.0, 0.4), T, "#FFF2B8")
        for i in range(9):
            k = kfrom(t, 0.05 + i * 0.12, 0.5)
            a = i * 2 * pi / 9 + 0.4
            x = 540 + math.cos(a) * (210 + 30 * (i % 2)) + 10 * math.sin(T * 1.3 + i)
            y = 930 + math.sin(a) * 150 + 8 * math.sin(T * 1.7 + i)
            one_bubble(ctx, x, y, (40 + (i % 3) * 14) * ease_out(k), 1.0, RAINBOW[i % 6])
        pop(ctx, 540, 940 + 8 * math.sin(T * 2), kfrom(t, 0.0, 0.5), 1.6, lambda c: soap_bar(c, T))
        if t > 0.5: sparkles(ctx, T, T0 + 0.5, 540, 930, 260, n=8, life=1.8)
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 930, 280, n=10, life=2.0)
        title(ctx, TXT["title"], 5.0 if t > 0.05 else 0.0, TEAL)
        pills(ctx, t, [(TXT["hook"], BLUE, 0.1, s2 - 0.05), (TXT["soapwater"], PINK, s2, dur + 1)], y=650)
        float_bubbles(ctx, T, n=8, y0=700, y1=1300, a=0.7)
        mattw(ctx, T, mo, wave_on=1.0 - ramp(t, s1 + 0.8, s1 + 1.3), hop=hop_at(t, s2, 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 0.8, 14, 1.2), wave=bwave(T) if t < 3.0 else None)
    elif s == 2:
        # planting flowers in the garden; muddy hands in a close-up
        m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        garden(ctx, T)
        stand(ctx, T)
        titles(ctx, t, [(TXT["garden_t"], GREEN, 0.0), (TXT["muddy"], ORNG, m1[1])])
        pills(ctx, t, [(TXT["garden_t"], GREEN, 0.3, m1[0] - 0.05), (TXT["planted"], PINK, m1[0], m1[1] - 0.05),
                       (TXT["look"], BLUE, m1[1], s2 - 0.05), (TXT["muddy"], ORNG, s2, m2[1] - 0.05), (TXT["wash"], TEAL, m2[1], dur + 1)], y=650)
        # three new flower pots pop up in front
        for j, (x, col) in enumerate(((150, "#FF8FA8"), (400, "#FFD43B"), (720, "#B197FC"))):
            pot(ctx, x, 1700, col, T, j, kfrom(t, 0.4 + j * 0.35, 0.45) if t < m1[1] else 1.0)
        if m1[0] - 0.2 < t < m1[1]:
            sparkles(ctx, T, T0 + m1[0], 400, 1560, 180, n=8, life=1.8)
        ik = kfrom(t, m1[1] - 0.1, 0.45)
        inset(ctx, ik, lambda c: hands_view(c, T, mud=1.0), ORNG)
        mattw(ctx, T, mo, left=0.25 + 1.2 * ramp(t, m1[1] - 0.2, m1[1] + 0.2), right=0.25 + 1.2 * ramp(t, m1[1] - 0.2, m1[1] + 0.2),
              hop=hop_at(t, m1[0], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m1[0], 12, 1.0) + hop_at(t, m2[1], 12, 1.0))
    elif s == 3:
        # examples: when do we wash our hands?
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        garden(ctx, T)
        stand(ctx, T)
        titles(ctx, t, [(TXT["when_t"], PURP, 0.0)])
        items = [(TXT["whenq"], PURP, 0.3, m1[0] - 0.05)]
        cols = [RED, GREEN, BLUE]
        for j in range(3):
            items.append((TXT["ex"][j], cols[j], m1[j] - 0.05, (m1[j + 1] - 0.05) if j < 2 else s2 - 0.05))
        items.append((TXT["healthy"], TEAL, s2, dur + 1))
        pills(ctx, t, items, y=650)
        xs = (240, 540, 840)
        for j in range(3):
            k = kfrom(t, m1[j] - 0.1, 0.45)
            if k <= 0: continue
            lit = beat(t, [m1[j] + 0.1], 1.0) + 0.5 * ramp(t, s2, s2 + 0.4)
            y = 850 + 8 * math.sin(T * 2 + j)
            if lit > 0: glow(ctx, xs[j], y, 160, min(1, lit), T, "#FFF2B8")
            pop(ctx, xs[j], y, k, 1.0, lambda c, j=j: icon_card(c, EX_ICONS[j], cols[j], 110))
            label_tag(ctx, xs[j], y + 148, TXT["ex"][j], cols[j], k, maxw=250, size=40)
        if t > s2: floating_hearts(ctx, T, T0 + s2, 540, 1150, n=5, life=2.4)
        mattw(ctx, T, mo, cheer=ramp(t, s2, s2 + 0.3) * (1 - ramp(t, dur - 0.6, dur - 0.2)), hop=hop_at(t, s2, 10, 1.2))
        bunny_t(ctx, T, hop=beat(t, m1, 0.5) * 12)
    elif s == 4:
        # step one: water
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        on = ramp(t, s1 + 0.3, s1 + 0.8)
        garden(ctx, T)
        stand(ctx, T, water=on, handle=on)
        titles(ctx, t, [(TXT["step_t"][0], SCOL[0], 0.0)])
        pills(ctx, t, [(TXT["steps"][0], SCOL[0], m0[1], s1 - 0.05), (TXT["turnon"], BLUE, s1, m1[1] - 0.05),
                       (TXT["wet"], TEAL, m1[1], s2 - 0.05), (TXT["splash"], BLUE, s2, dur + 1)], y=650)
        pop(ctx, 540, 900, kfrom(t, m0[1] - 0.1, 0.45) * (1 - ramp(t, m1[1] - 0.4, m1[1])), 1.5, lambda c: icon_card(c, icon_water, SCOL[0], 110))
        inset(ctx, kfrom(t, m1[1] - 0.1, 0.45), lambda c: hands_view(c, T, mud=1 - 0.4 * ramp(t, m1[1], s2 + 1.0), drops=1.0, rub=0.3), SCOL[0])
        if t > s2: sparkles(ctx, T, T0 + s2, IX, IY, 230, n=8, life=1.6)
        mattw(ctx, T, mo, wash=ramp(t, s1, s1 + 0.4), hop=hop_at(t, s2, 8, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, s2, 12, 1.0))
    elif s == 5:
        # step two: soap; your turn: rub
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        garden(ctx, T)
        stand(ctx, T, soap=1.0 - ramp(t, s1, s1 + 0.3) + ramp(t, m1[1], m1[1] + 0.4), bub=ramp(t, m1[1], m1[1] + 1.5))
        titles(ctx, t, [(TXT["step_t"][1], SCOL[1], 0.0), (TXT["yourturn"], YT, s2), (TXT["great_t"], GREEN, m2[3])])
        pills(ctx, t, [(TXT["steps"][1], SCOL[1], m0[1], s1 - 0.05), (TXT["littlesoap"], PINK, s1, m1[1] - 0.05),
                       (TXT["bubbles"], BLUE, m1[1], s2 - 0.05), (TXT["yourturn"], YT, s2, m2[1] - 0.05),
                       (TXT["rub"], PURP, m2[1], m2[2] - 0.05), (TXT["rub3"], PURP, m2[2], m2[3] - 0.05), (TXT["great"], GREEN, m2[3], dur + 1)], y=650)
        pop(ctx, 540, 900, kfrom(t, m0[1] - 0.1, 0.45) * (1 - ramp(t, s1 - 0.1, s1 + 0.3)), 1.5, lambda c: icon_card(c, icon_soap, SCOL[1], 110))
        rubbing = ramp(t, m2[1], m2[1] + 0.3) * (1 - ramp(t, m2[3] + 0.3, m2[3] + 0.6))
        inset(ctx, kfrom(t, s1, 0.45), lambda c: hands_view(c, T, mud=0.6 * (1 - ramp(t, m1[1], m1[1] + 1.2)),
                                                             bub=ramp(t, m1[0] + 0.8, m1[1] + 0.6), rub=0.3 + 0.7 * rubbing), SCOL[1])
        if t > m1[1]: sparkles(ctx, T, T0 + m1[1], IX, IY, 230, n=8, life=1.6)
        if t > m2[3]: sparkles(ctx, T, T0 + m2[3], IX, IY, 240, n=10, life=1.8)
        mattw(ctx, T, mo, wash=ramp(t, s1, s1 + 0.4) * (1 - rubbing), left=0.25 + 0.9 * rubbing,
              right=0.25 + 0.9 * rubbing + 0.15 * math.sin(T * 12) * rubbing, hop=hop_at(t, m2[3], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m1[1], 12, 1.0) + hop_at(t, m2[3], 12, 1.0), wave=(1.6 + 0.3 * math.sin(T * 12)) if rubbing > 0.5 else None)
    elif s == 6:
        # step three: scrub fronts, backs, fingers and thumbs
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        garden(ctx, T)
        stand(ctx, T, bub=1.0)
        titles(ctx, t, [(TXT["step_t"][2], SCOL[2], 0.0)])
        items = [(TXT["steps"][2], SCOL[2], m0[1], m1[0] - 0.05)]
        pcols = [PINK, PURP, ORNG, BLUE]
        for j in range(4):
            items.append((TXT["parts"][j], pcols[j], m1[j] - 0.05, (m1[j + 1] - 0.05) if j < 3 else dur + 1))
        pills(ctx, t, items, y=650)
        part, pk = None, 0.0
        for j, name in enumerate(("front", "back", "fingers", "thumbs")):
            if t >= m1[j] - 0.1: part = name; pk = ramp(t, m1[j] - 0.1, m1[j] + 0.3)
        back = part == "back"
        inset(ctx, kfrom(t, 0.2, 0.45), lambda c: hands_view(c, T, bub=1.0 if part is None else 0.55, rub=0.7, back=back, part=part, pk=pk), SCOL[2])
        if t > m1[3] + 0.6: sparkles(ctx, T, T0 + m1[3] + 0.6, IX, IY, 240, n=8, life=1.8)
        mattw(ctx, T, mo, wash=1.0)
        bunny_t(ctx, T, hop=beat(t, m1, 0.5) * 12)
    elif s == 7:
        # your turn: scrub and count to ten
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        garden(ctx, T)
        stand(ctx, T, bub=1.0)
        titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["count"], TEAL, m0[1]), (TXT["wonderful"], GREEN, s2)])
        pills(ctx, t, [(TXT["yourturn"], YT, 0.3, m0[1] - 0.05), (TXT["count"], TEAL, m0[1], s2 - 0.05), (TXT["wonderful"], GREEN, s2, dur + 1)], y=650)
        n = sum(1 for m in m1 if t >= m - 0.05)
        rk = kfrom(t, m0[1] - 0.1, 0.45)
        inset(ctx, kfrom(t, 0.2, 0.45), lambda c: hands_view(c, T, bub=1.0, rub=1.0), SCOL[2], x=330, y=900, r=170)
        ctx.save()
        bump = beat(t, m1, 0.4)
        count_ring(ctx, 770, 900, n, rk * (1 + 0.06 * bump), T)
        ctx.restore()
        if t > s2: sparkles(ctx, T, T0 + s2, 770, 900, 260, n=10, life=2.0)
        if t > s2: floating_hearts(ctx, T, T0 + s2, 560, 1200, n=5, life=2.4)
        rubbing = ramp(t, m0[1], m0[1] + 0.3) * (1 - ramp(t, s2, s2 + 0.3))
        mattw(ctx, T, mo, left=0.25 + 0.9 * rubbing, right=0.25 + 0.9 * rubbing + 0.15 * math.sin(T * 12) * rubbing,
              cheer=ramp(t, s2, s2 + 0.3), hop=beat(t, m1, 0.4) * 8 + hop_at(t, s2, 10, 1.2))
        bunny_t(ctx, T, hop=beat(t, m1, 0.4) * 12)
    elif s == 8:
        # step four: rinse; bubbles wash away; question
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
        on = ramp(t, m0[1] + 0.2, m0[1] + 0.7)
        garden(ctx, T)
        stand(ctx, T, water=on, handle=on, bub=1.0 - 0.5 * ramp(t, s1, s2))
        titles(ctx, t, [(TXT["step_t"][3], SCOL[3], 0.0), (TXT["yourturn"], YT, m2[1])])
        pills(ctx, t, [(TXT["steps"][3], SCOL[3], m0[1], s1 - 0.05), (TXT["away"], BLUE, s1, s2 - 0.05),
                       (TXT["where"], PURP, s2, m2[1] - 0.05), (TXT["yourturn"], YT, m2[1], dur + 1)], y=650)
        wash_off = ramp(t, s1, s2 + 0.5)
        inset(ctx, kfrom(t, 0.2, 0.45), lambda c: hands_view(c, T, bub=1.0 - wash_off, drops=on, rub=0.4), SCOL[3])
        q_cue(ctx, 830, 1080, kfrom(t, m2[1] + 0.1, 0.4), T)
        mattw(ctx, T, mo, wash=1.0 - ramp(t, m2[0], m2[0] + 0.4), look=0.4)
        bunny_t(ctx, T, wave=(1.9 + 0.2 * math.sin(T * 3)) if t > m2[1] else None)
    elif s == 9:
        # answer: down the drain; step five: dry; your turn: pat
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; s3 = L[3]["start"]; m3 = marks(sc, 3)
        on = 1.0 - ramp(t, m0[1], m0[1] + 0.5)
        tw = ramp(t, s2, s2 + 0.4)
        garden(ctx, T)
        stand(ctx, T, water=on, handle=on, towel_on=1 - tw)
        titles(ctx, t, [(TXT["down"], BLUE, 0.0), (TXT["step_t"][4], SCOL[4], s1), (TXT["yourturn"], YT, s3), (TXT["lovely"], GREEN, m3[2])])
        pills(ctx, t, [(TXT["down"], BLUE, 0.2, m0[1] - 0.05), (TXT["byebub"], PURP, m0[1], s1 - 0.05), (TXT["steps"][4], SCOL[4], m1[1], s2 - 0.05),
                       (TXT["towel"], ORNG, s2, s3 - 0.05), (TXT["yourturn"], YT, s3, m3[1] - 0.05), (TXT["pat3"], ORNG, m3[1], m3[2] - 0.05),
                       (TXT["lovely"], GREEN, m3[2], dur + 1)], y=650)
        if t < s1 + 0.3:
            a = 1 - ramp(t, s1 - 0.2, s1 + 0.3)
            # bubbles slide down into the basin and away
            for i in range(10):
                p = (t * 0.55 + i / 10) % 1
                x = SX - 120 + (i * 61) % 240 + 20 * math.sin(T * 2 + i)
                y = 760 + p * (RIM - 760)
                one_bubble(ctx, x, y, 26 + (i % 3) * 12, a * math.sin(p * pi), RAINBOW[i % 6])
            for j in range(3):
                yy = 820 + j * 120 + 20 * math.sin(T * 4 + j)
                ctx.new_path(); ctx.move_to(SX - 34, yy); ctx.line_to(SX, yy + 36); ctx.line_to(SX + 34, yy)
                ctx.set_source_rgba(*hexc(BLUE, 0.8 * a * beat(t, [0.2 + j * 0.5, 1.7 + j * 0.5], 0.8))); ctx.set_line_width(12)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        pop(ctx, 540, 900, kfrom(t, m1[1] - 0.1, 0.45) * (1 - ramp(t, s2 - 0.1, s2 + 0.3)), 1.5, lambda c: icon_card(c, icon_dry, SCOL[4], 110))
        patting = ramp(t, m3[1], m3[1] + 0.2) * (1 - ramp(t, m3[2], m3[2] + 0.3))
        pats = [m3[1] + 0.05, m3[1] + 0.4, m3[1] + 0.75]
        inset(ctx, kfrom(t, s2, 0.45), lambda c: hands_view(c, T, towel_k=ramp(t, s2 + 0.2, s2 + 0.9) * (1 - ramp(t, m3[2], m3[2] + 0.5)),
                                                             pat=beat(t, pats + [s2 + 1.4, s2 + 1.9], 0.35), shinek=ramp(t, m3[2], m3[2] + 0.4)), SCOL[4])
        if t > m3[2]: sparkles(ctx, T, T0 + m3[2], IX, IY, 240, n=10, life=1.8)
        mattw(ctx, T, mo, left=0.25 + 0.9 * patting, right=0.25 + 0.9 * patting, hop=beat(t, pats, 0.35) * 8 + hop_at(t, m3[2], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 0.2, 12, 1.2) + beat(t, pats, 0.35) * 12)
    elif s == 10:
        # Bunny's turn: water, soap, scrub... what comes next?
        s1 = L[1]["start"]; m1 = marks(sc, 1)
        on = ramp(t, m1[0], m1[0] + 0.4)
        garden(ctx, T)
        stand(ctx, T, water=on * (1 - ramp(t, m1[1], m1[1] + 0.3)), handle=on * (1 - ramp(t, m1[1], m1[1] + 0.3)),
              bub=ramp(t, m1[1] + 0.2, m1[2] + 0.4), soap=1 - ramp(t, m1[1], m1[1] + 0.2) + ramp(t, m1[2], m1[2] + 0.3))
        titles(ctx, t, [(TXT["bunny_t"], PINK, 0.0), (TXT["game_t"], PURP, m1[3])])
        items = [(TXT["bunny_t"], PINK, 0.3, m1[0] - 0.05)]
        for j in range(3):
            items.append((TXT["steps"][j], SCOL[j], m1[j] - 0.05, m1[j + 1] - 0.05))
        items += [(TXT["next"], PURP, m1[3], m1[4] - 0.05), (TXT["yourturn"], YT, m1[4], dur + 1)]
        pills(ctx, t, items, y=650)
        card_row(ctx, t, T, [m1[0], m1[1], m1[2], None, None], reveal_q=3, qk=kfrom(t, m1[3] - 0.1, 0.45),
                 xs=(190, 370, 550, 730, 910), lit=[beat(t, [m1[j] + 0.1], 0.9) for j in range(3)] + [0, 0])
        # Bunny hops over to the stand and washes her paws
        bx = lerp(BX, 790, ease(seq(t, 0.3, 1.2)))
        washing = ramp(t, m1[0], m1[0] + 0.3) * (1 - ramp(t, m1[3], m1[3] + 0.4))
        if m1[1] < t < m1[3]: bubbles(ctx, T, 735, GROUND - 95, 10, ramp(t, m1[1], m1[2]), spread=40, seed=2.0, size=0.9)
        mattw(ctx, T, mo, look=0.6, hop=hop_at(t, 0.3, 8, 1.0), cheer=0.0)
        bunny_t(ctx, T, x=bx, hop=hop_at(t, 0.3, 20, 1.2), wave=(1.3 + 0.25 * math.sin(T * 10)) if washing > 0.5 else None)
    elif s == 11:
        # answer: rinse, then dry; clean paws; picnic snack
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        on = ramp(t, m0[0], m0[0] + 0.3) * (1 - ramp(t, m0[1] - 0.2, m0[1] + 0.2))
        pic = ramp(t, s2, s2 + 0.8)
        garden(ctx, T)
        stand(ctx, T, water=on, handle=on, bub=1 - ramp(t, m0[0], m0[1]), towel_on=1 - ramp(t, m0[1], m0[1] + 0.3) * (1 - ramp(t, s1 + 0.5, s1 + 0.9)),
              alpha=1 - pic)
        picnic(ctx, T, pic)
        titles(ctx, t, [(TXT["game_t"], PURP, 0.0), (TXT["paws"], PINK, s1), (TXT["picnic_t"], RED, s2)])
        pills(ctx, t, [(TXT["rinse"], SCOL[3], m0[0], m0[1] - 0.05), (TXT["thendry"], SCOL[4], m0[1], s1 - 0.05),
                       (TXT["great"], GREEN, s1, m1[1] - 0.05), (TXT["paws"], PINK, m1[1], s2 - 0.05),
                       (TXT["clean"], TEAL, s2, m2[1] - 0.05), (TXT["snack"], RED, m2[1], dur + 1)], y=650)
        rowk = 1 - ramp(t, s2 - 0.3, s2 + 0.1)
        if rowk > 0:
            ctx.push_group()
            card_row(ctx, t + 10, T, [0, 0, 0, None, None], xs=(190, 370, 550, 730, 910))
            card_row(ctx, t, T, [None, None, None, m0[0] + 0.1, m0[1] + 0.1], xs=(190, 370, 550, 730, 910),
                     reveal_q=3, qk=1 - ramp(t, m0[0] - 0.1, m0[0] + 0.15),
                     lit=[0, 0, 0, beat(t, [m0[0] + 0.2], 0.9), beat(t, [m0[1] + 0.2], 0.9)])
            ctx.pop_group_to_source(); ctx.paint_with_alpha(rowk)
        if t > m0[0]: sparkles(ctx, T, T0 + m0[0], 730, 900, 150, n=8, life=1.6)
        if s1 - 0.2 < t < s2 + 0.5:
            for i, (x, y) in enumerate(((760, 1250), (840, 1180), (930, 1260))):
                star(ctx, x, y, 18, T + i); ctx.set_source_rgba(*hexc("#FFD45A", 0.6 + 0.4 * math.sin(T * 4 + i))); ctx.fill()
        if t > m2[1]:
            pop(ctx, 540, 940 + 8 * math.sin(T * 2), kfrom(t, m2[1], 0.45), 2.0, lambda c: strawberry(c, 60))
            floating_hearts(ctx, T, T0 + m2[1], 540, 1150, n=6, life=2.4)
        bx = lerp(790, BX, ease(seq(t, s2 - 0.3, 1.0)))
        mattw(ctx, T, mo, look=0.6, cheer=ramp(t, s1, s1 + 0.3) * (1 - ramp(t, s2, s2 + 0.3)), hop=hop_at(t, m2[1], 12, 1.4))
        bunny_t(ctx, T, x=bx, hop=hop_at(t, s1, 14, 1.2) + hop_at(t, m2[1], 14, 1.4),
                wave=(1.3 + 0.25 * math.sin(T * 10)) if on > 0.5 else None)
    elif s == 12:
        # recap: a checklist with the five steps, one by one
        m0 = marks(sc, 0); s1 = L[1]["start"]
        garden(ctx, T)
        stand(ctx, T)
        title(ctx, TXT["rem_t"], t, PINK)
        checklist(ctx, t, T, m0[1:6], kfrom(t, 0.2, 0.45))
        items = [(TXT["rem_t"], PINK, 0.3, m0[1] - 0.1)]
        for j in range(5):
            items.append((TXT["steps"][j], SCOL[j], m0[j + 1] - 0.1, (m0[j + 2] - 0.1) if j < 4 else s1 - 0.05))
        items.append((TXT["happy"], GREEN, s1, dur + 1))
        pills(ctx, t, items, y=650)
        if t > s1: floating_hearts(ctx, T, T0 + s1, 560, 1250, n=5, life=2.4)
        mattw(ctx, T, mo, cheer=ramp(t, s1, s1 + 0.3), hop=hop_at(t, s1, 12, 1.4) + beat(t, m0[1:6], 0.45) * 8)
        bunny_t(ctx, T, hop=hop_at(t, s1, 12, 1.4) + beat(t, m0[1:6], 0.45) * 10)
    else:
        # goodbye: rainbow bubbles float up all over the garden
        m0 = marks(sc, 0); s1 = L[1]["start"]
        garden(ctx, T)
        stand(ctx, T, bub=1.0)
        float_bubbles(ctx, T, n=16, y0=650, y1=1450, a=0.95 * ramp(t, 0.0, 0.8), big=1.4)
        title(ctx, TXT["bye_t"], t, TEAL)
        pills(ctx, t, [(TXT["allbub"], BLUE, 0.3, m0[1] - 0.05), (TXT["bye"], PINK, m0[1], dur + 1)], y=650)
        if t > 1.0: sparkles(ctx, T, T0 + 1.0, 540, 950, 300, n=10, life=2.4)
        floating_hearts(ctx, T, T0 + s1, 540, 1150, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 540, 1150, n=6, life=3.0)
        mattw(ctx, T, mo, wave_on=ramp(t, m0[1] - 0.3, m0[1]), hop=hop_at(t, 0.6, 10, 1.0))
        bunny_t(ctx, T, wave=bwave(T) if t > m0[1] - 0.3 else None, hop=hop_at(t, 0.6, 12, 1.0))
