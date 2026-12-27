"""Episode 38: Who Is Hiding in the Barn? — a farm animal sounds game.
Second pass through lesson 8 (farm animal sounds). Episode 8 was an outdoor lesson with
examples; this one is a guessing game inside a cozy red barn. Three "who is hiding?" rounds
(a cow behind a hay bale, a duck in the water trough, a pig behind the stall door): children
hear the sound, guess, then the animal is revealed. Then a matching game with cards
(sheep, horse, hen: who says neigh? who says baa?), a move-like-the-animals practice
(stomp like a horse, wiggle like a pig), a recap with sound cards, and goodbye.
The hook: a big golden hay bale with a wiggling cow tail and a "Moo!" bubble under the title."""
from lib import *

TITLE = "Who Is Hiding in the Barn?"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Your-turn answers open the next scene with "Let's see...",
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, let's play a farm game!|Who is hiding?"),
    (1, N, "Listen to the sounds,|and guess the animal!"),
    (2, N, "Matt and Bunny are in the big red barn."),
    (2, N, "The animals are hiding!|Shh..."),
    (2, M, "Let's listen with our ears!"),
    (2, N, "When you hear a sound,|say who it is!"),
    (3, N, "Look at the big hay bale.|Something is behind it!"),
    (3, N, "Listen...|Moo,|moo!"),
    (3, N, "Who says moo?|Your turn!"),
    (4, N, "Let's see...|It's a cow!|The cow says moo!"),
    (4, M, "Moo! Hello, cow! Great job, friends!"),
    (5, N, "Now look at the water trough."),
    (5, N, "Listen...|Quack,|quack!"),
    (5, N, "Who says quack?|Your turn!"),
    (6, N, "Let's see...|It's a duck!|The duck says quack!"),
    (6, M, "Quack, quack! Let's flap our wings!"),
    (6, N, "Flap,|flap,|flap!"),
    (7, N, "Look! A curly tail,|behind the door."),
    (7, N, "Listen...|Oink,|oink!"),
    (7, N, "Who is it?|Your turn!"),
    (8, N, "Let's see...|It's a pig!|The pig says oink!"),
    (8, M, "Oink, oink! What a happy pig!"),
    (8, N, "The pig has a curly tail!"),
    (9, N, "Now, a matching game!"),
    (9, N, "Here is a sheep,|a horse,|and a hen."),
    (9, N, "Who says,|neigh?|Your turn!"),
    (10, N, "Let's see...|The horse!|The horse says neigh!"),
    (10, N, "And who says baa?|The sheep!|Baa!"),
    (10, M, "You are so good at this!"),
    (11, N, "Now, let's be farm animals!"),
    (11, N, "Stomp like a horse,|and say neigh!"),
    (11, N, "Wiggle like a pig,|and say oink!"),
    (11, M, "Great job, farm friends!"),
    (12, N, "Let's remember!"),
    (12, N, "Cow, moo!|Duck, quack!|Pig, oink!|Horse, neigh!|Sheep, baa!"),
    (12, M, "I love the farm!"),
    (13, N, "Thank you for playing in the barn!"),
    (13, N, "Bye-bye, duck!|Bye-bye, pig!"),
    (13, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Who Is Hiding?", q="?",
    hook="Who says moo?", game="A farm game!", guess="Listen and guess!",
    barn_t="In the Barn", barn="The big red barn", hiding="Animals are hiding!", shh="Shh...",
    listen="Let's listen!", say="Say who it is!",
    r1="Round 1", r2="Round 2", r3="Round 3", yourturn="Your turn!",
    bale="Behind the hay!", listen2="Listen...", moo="Moo, moo!", who_moo="Who says moo?",
    letssee="Let's see...", cow="A cow!", great="Great job!",
    trough="The water trough", quack="Quack, quack!", who_quack="Who says quack?",
    duck="A duck!", flap="Flap, flap, flap!", flap_t="Flap Your Wings!",
    tail="A curly tail!", oink="Oink, oink!", who_oink="Who is it?", pig="A pig!", happy="A happy pig!",
    match_t="Matching Game", match="Who says it?", names=["Sheep", "Horse", "Hen"],
    who_neigh="Who says neigh?", horse="The horse!", who_baa="Who says baa?", sheep="The sheep!",
    sogood="So good!",
    move_t="Be Farm Animals!", move="Let's move!", stomp="Stomp like a horse!",
    wiggle="Wiggle like a pig!", farmfriends="Great job, farm friends!",
    rem_t="Let's Remember!", love="I love the farm!",
    bye_t="Bye-Bye, Friends!", thanks="Thanks for playing!", byebye="Bye-bye!", kind="Be kind!",
    sounds=dict(cow="Moo!", duck="Quack!", pig="Oink!", horse="Neigh!", sheep="Baa!", hen="Cluck!"),
    recap=[("cow", "Cow"), ("duck", "Duck"), ("pig", "Pig"), ("horse", "Horse"), ("sheep", "Sheep")],
)

# ---------------- colors and layout ----------------
RED, BLUE, GOLD, BROWN = "#D9534A", "#2F78C4", "#D99A00", "#9A6034"
PINK, GREEN, TEAL, PURP, ORNG = "#D9467A", "#3FA34D", "#1E9AA0", "#8A5CC8", "#E0742A"
YT = "#E8467C"
MX, MS = 185, 0.68
BX, BS = 900, 0.5
CX = 565          # center of the stage
STAGE = 1340      # floor line where the props stand
ACOL = dict(cow=BLUE, duck=GOLD, pig=PINK, horse=BROWN, sheep=PURP, hen=ORNG)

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

def poly(ctx, pts):
    ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.close_path()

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

def music_notes(ctx, T, t0, x, y, col, n=3, life=1.6):
    if T < t0: return
    for i in range(n):
        tt = T - t0 - i * 0.3
        if tt < 0 or tt > life: continue
        p = tt / life
        xx = x + p * 70 + i * 34 + math.sin(tt * 4 + i) * 10; yy = y - p * 130
        a = math.sin(p * pi) * 0.9
        ctx.new_path(); ellipse(ctx, xx, yy, 14, 11, -0.3); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
        ctx.rectangle(xx + 10, yy - 42, 5, 42); ctx.fill()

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

def sound_bubble(ctx, x, y, label, k, T, col, s=1.45):
    """A sound word in a bubble with soft sound waves on both sides."""
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); x = y = 0
    for side in (-1, 1):
        for j in range(3):
            ph = (T * 1.4 + j / 3) % 1.0
            mid = 0.0 if side > 0 else pi
            ctx.new_path(); ctx.arc(x, y, 150 + ph * 90, mid - 0.45, mid + 0.45)
            ctx.set_source_rgba(*hexc(col, 0.55 * k * (1 - ph))); ctx.set_line_width(9)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    bubble(ctx, x, y, label, k, tail=-1, color="#FFFFFF", tcol=col)
    ctx.restore()

def mattw(ctx, T, mo, x=MX, s=MS, left=0.25, right=0.25, hop=0.0, look=0.0, wave_on=0.0, cheer=0.0, flap=0.0):
    l = left + (2.5 - left) * cheer
    r = right + (2.5 - right) * cheer
    if flap > 0:
        f = 1.25 + 0.45 * math.sin(T * 2 * pi * 1.6)
        l = l + (f - l) * flap; r = r + (f - r) * flap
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
        ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F28C9B", 0.45)); ctx.fill()

def smile_or_talk(ctx, x, y, w, talk, line="#7A3A33"):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if talk > 0.06:
        ellipse(ctx, x, y + 2, w * 0.55, 4 + w * 0.5 * talk); ctx.set_source_rgba(*hexc("#8A3B3B")); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(line)); ctx.set_line_width(4); ctx.stroke()
    else:
        ctx.new_path(); ctx.arc(x, y - w * 0.45, w * 0.7, pi * 0.25, pi * 0.75)
        ctx.set_source_rgba(*hexc(line)); ctx.set_line_width(5); ctx.stroke()

# ---------------- animals (feet at y=0, facing left) ----------------
def cow(ctx, T, talk=0.0):
    W_, LN = "#FFFFFF", "#6E625C"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    sw = math.sin(T * 2.0) * 0.12
    ctx.new_path(); ctx.move_to(150, -215); ctx.curve_to(200, -190, 185 + sw * 40, -130, 190 + sw * 60, -95)
    ctx.set_source_rgba(*hexc(LN)); ctx.set_line_width(9); ctx.stroke()
    ellipse(ctx, 190 + sw * 60, -88, 14, 20); ctx.set_source_rgba(*hexc("#5A4A44")); ctx.fill()
    for lx in (60, -115):       # back legs
        rrect(ctx, lx, -135, 38, 135, 16); fs(ctx, "#EDE7E2", LN, 4)
        rrect(ctx, lx, -24, 38, 24, 9); ctx.set_source_rgba(*hexc("#6B5550")); ctx.fill()
    ellipse(ctx, 0, -190, 168, 100); fs(ctx, W_, LN)
    ctx.save(); ellipse(ctx, 0, -190, 166, 98); ctx.clip()
    for x, y, rx, ry in ((45, -215, 48, 36), (-55, -148, 34, 26), (118, -150, 32, 42), (-15, -268, 32, 20)):
        ellipse(ctx, x, y, rx, ry, 0.3); ctx.set_source_rgba(*hexc("#4A3B35")); ctx.fill()
    ctx.restore()
    ellipse(ctx, 30, -100, 34, 20); fs(ctx, "#F7B9B0", "#D98A8A", 3)   # udder
    for lx in (-85, 30):        # front legs
        rrect(ctx, lx, -125, 38, 125, 16); fs(ctx, W_, LN, 4)
        rrect(ctx, lx, -24, 38, 24, 9); ctx.set_source_rgba(*hexc("#6B5550")); ctx.fill()
    hx, hy = -165, -280 + talk * 4
    # horns and ears
    for d in (-1, 1):
        ctx.new_path(); ctx.move_to(hx + d * 30, hy - 62); ctx.curve_to(hx + d * 40, hy - 100, hx + d * 58, hy - 100, hx + d * 60, hy - 92)
        ctx.curve_to(hx + d * 55, hy - 80, hx + d * 50, hy - 70, hx + d * 48, hy - 58); ctx.close_path(); fs(ctx, "#FFF1C9", "#B8A27A", 3)
        ellipse(ctx, hx + d * 85, hy - 30, 38, 17, d * -0.35); fs(ctx, W_, LN, 4)
        ellipse(ctx, hx + d * 88, hy - 30, 22, 8, d * -0.35); ctx.set_source_rgba(*hexc("#F7B9B0")); ctx.fill()
    ellipse(ctx, hx, hy, 76, 80); fs(ctx, W_, LN)
    ctx.save(); ellipse(ctx, hx, hy, 74, 78); ctx.clip()
    ellipse(ctx, hx + 40, hy - 55, 32, 24); ctx.set_source_rgba(*hexc("#4A3B35")); ctx.fill(); ctx.restore()
    eyes(ctx, [(hx - 28, hy - 18), (hx + 28, hy - 18)], 12, T, 0.7)
    blush(ctx, [(hx - 56, hy + 12), (hx + 56, hy + 12)], 14)
    ellipse(ctx, hx, hy + 42, 60, 38); fs(ctx, "#F7C4BB", "#D98A8A", 4)
    for d in (-1, 1):
        ellipse(ctx, hx + d * 22, hy + 30, 7, 10); ctx.set_source_rgba(*hexc("#C77F77")); ctx.fill()
    smile_or_talk(ctx, hx, hy + 60, 26, talk)
    # collar and bell
    ctx.new_path(); ctx.arc(hx + 5, hy + 30, 72, pi * 0.3, pi * 0.62); ctx.set_source_rgba(*hexc("#3D8BD9")); ctx.set_line_width(10); ctx.stroke()
    ctx.new_path(); ctx.arc(hx + 30, hy + 108, 17, 0, 2 * pi); fs(ctx, "#FFD45A", "#B8862A", 4)

def pig(ctx, T, talk=0.0):
    P, PD, LN = "#F9B9C8", "#F290A8", "#B06A7A"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(165, -160, 16, pi * 0.9, pi * 2.6 + math.sin(T * 3) * 0.3)
    ctx.set_source_rgba(*hexc(PD)); ctx.set_line_width(8); ctx.stroke()
    for lx in (55, -105):
        rrect(ctx, lx, -70, 40, 70, 16); fs(ctx, PD, LN, 4)
    ellipse(ctx, 10, -135, 158, 102); fs(ctx, P, LN)
    ellipse(ctx, 40, -175, 70, 30, -0.2); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    for lx in (-70, 30):
        rrect(ctx, lx, -62, 40, 62, 16); fs(ctx, P, LN, 4)
        rrect(ctx, lx, -16, 40, 16, 7); ctx.set_source_rgba(*hexc("#C97D8C")); ctx.fill()
    hx, hy = -130, -200 + talk * 4
    for d in (-1, 1):
        poly(ctx, [(hx + d * 30, hy - 62), (hx + d * 78, hy - 108), (hx + d * 72, hy - 38)]); fs(ctx, P, LN, 4)
        poly(ctx, [(hx + d * 42, hy - 62), (hx + d * 70, hy - 90), (hx + d * 66, hy - 50)]); ctx.set_source_rgba(*hexc(PD)); ctx.fill()
    ctx.new_path(); ctx.arc(hx, hy, 82, 0, 2 * pi); fs(ctx, P, LN)
    eyes(ctx, [(hx - 30, hy - 22), (hx + 30, hy - 22)], 11, T, 1.9)
    blush(ctx, [(hx - 56, hy + 18), (hx + 56, hy + 18)], 14)
    ellipse(ctx, hx, hy + 14, 38, 27); fs(ctx, PD, LN, 4)
    for d in (-1, 1):
        ellipse(ctx, hx + d * 13, hy + 14, 7, 10); ctx.set_source_rgba(*hexc("#B0566C")); ctx.fill()
    smile_or_talk(ctx, hx, hy + 58, 24, talk)

def duck(ctx, T, talk=0.0, flap=0.0, float_=False):
    Wh, LN, OR = "#FFFFFF", "#8A9AA6", "#F7A23B"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if not float_:
        for fx in (-25, 30):
            ctx.new_path(); ctx.move_to(fx, -50); ctx.line_to(fx, -8); ctx.set_source_rgba(*hexc(OR)); ctx.set_line_width(9); ctx.stroke()
            poly(ctx, [(fx - 26, 0), (fx + 6, -14), (fx + 14, 0)]); fs(ctx, OR, "#C8742A", 3)
    poly(ctx, [(95, -120), (160, -165), (130, -90)]); fs(ctx, Wh, LN, 4)
    ellipse(ctx, 10, -100, 118, 70); fs(ctx, Wh, LN)
    # wing (flaps up)
    ctx.save(); ctx.translate(-10, -125); ctx.rotate(-0.15 - flap * 0.9)
    ellipse(ctx, 50, 22, 62, 36, 0.15); fs(ctx, "#EEF2F5", LN, 4)
    for i in range(3):
        ctx.new_path(); ctx.arc(70 + i * 18, 28, 18, pi * 0.2, pi * 0.8); ctx.set_source_rgba(*hexc(LN, 0.5)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    ellipse(ctx, -60, -150, 42, 50); ctx.set_source_rgba(*hexc(Wh)); ctx.fill()
    hx, hy = -72, -215 + talk * 3
    ctx.new_path(); ctx.arc(hx, hy, 62, 0, 2 * pi); fs(ctx, Wh, LN)
    ctx.new_path(); ctx.arc(hx, hy, 62, pi * 0.62, pi * 0.9); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(10); ctx.stroke()
    # little tuft
    ctx.new_path(); ctx.move_to(hx - 4, hy - 60); ctx.curve_to(hx - 10, hy - 85, hx + 14, hy - 90, hx + 12, hy - 72)
    ctx.set_source_rgba(*hexc(LN)); ctx.set_line_width(5); ctx.stroke()
    eyes(ctx, [(hx - 24, hy - 14), (hx + 24, hy - 14)], 10, T, 2.6)
    blush(ctx, [(hx - 44, hy + 16), (hx + 44, hy + 16)], 11)
    op = talk * 16
    ellipse(ctx, hx, hy + 32 + op, 30, 11); fs(ctx, "#F08A2E", "#C8742A", 3)
    if op > 1:
        ellipse(ctx, hx, hy + 26 + op * 0.5, 22, op * 0.45); ctx.set_source_rgba(*hexc("#8A3B3B")); ctx.fill()
    ellipse(ctx, hx, hy + 20, 38, 14); fs(ctx, OR, "#C8742A", 3)
    ellipse(ctx, hx - 12, hy + 15, 9, 3); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

def sheep(ctx, T, talk=0.0):
    F, LN, FACE, LEG = "#FFFDF7", "#B8ABA2", "#D9C2B2", "#6B5F64"
    for lx in (-100, -45, 35, 90):
        rrect(ctx, lx, -95, 28, 95, 12); fs(ctx, LEG, "#4A3B35", 3)
    bumps = [(math.cos(a) * 150, -160 + math.sin(a) * 92) for a in [i * 2 * pi / 14 for i in range(14)]]
    for x, y in bumps:
        ctx.new_path(); ctx.arc(x, y, 44, 0, 2 * pi); fs(ctx, F, LN, 4)
    ellipse(ctx, 0, -160, 152, 94); ctx.set_source_rgba(*hexc(F)); ctx.fill()
    for i in range(6):
        ctx.new_path(); ctx.arc(-70 + i * 30, -150 + (i % 2) * 30, 16, pi * 1.1, pi * 1.9)
        ctx.set_source_rgba(*hexc(LN, 0.45)); ctx.set_line_width(3); ctx.stroke()
    hx, hy = -150, -215 + talk * 4
    for d in (-1, 1):
        ellipse(ctx, hx + d * 68, hy - 4, 34, 14, d * -0.25); fs(ctx, FACE, "#9C8270", 4)
    ellipse(ctx, hx, hy, 58, 68); fs(ctx, FACE, "#9C8270")
    for i, (dx, dy) in enumerate(((-34, -60), (-10, -74), (16, -70), (36, -56), (2, -52))):
        ctx.new_path(); ctx.arc(hx + dx, hy + dy, 24, 0, 2 * pi); fs(ctx, F, LN, 3)
    eyes(ctx, [(hx - 22, hy - 8), (hx + 22, hy - 8)], 10, T, 0.3)
    blush(ctx, [(hx - 38, hy + 18), (hx + 38, hy + 18)], 11)
    ellipse(ctx, hx, hy + 22, 10, 7); ctx.set_source_rgba(*hexc("#8A5A55")); ctx.fill()
    smile_or_talk(ctx, hx, hy + 44, 20, talk)

def hen(ctx, T, talk=0.0):
    B, BD, LN = "#F2A65A", "#D9803A", "#A8602A"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for fx in (-25, 25):
        ctx.new_path(); ctx.move_to(fx, -40); ctx.line_to(fx, 0); ctx.set_source_rgba(*hexc("#F0B23A")); ctx.set_line_width(8); ctx.stroke()
        for d in (-1, 0, 1):
            ctx.new_path(); ctx.move_to(fx, 0); ctx.line_to(fx + d * 14 - 6, 6); ctx.stroke()
    for i, a in enumerate((-0.9, -0.5, -0.1)):
        ellipse(ctx, 95 + i * 8, -170 + i * 20, 22, 62, a); fs(ctx, ("#B9532A", "#D9803A", "#B9532A")[i], LN, 3)
    ctx.new_path(); ctx.arc(10, -115, 98, 0, 2 * pi); fs(ctx, B, LN)
    ellipse(ctx, 40, -110, 55, 38, -0.2); fs(ctx, BD, LN, 3)
    hx, hy = -55, -210 + talk * 3
    for dx, dy in ((-20, -54), (0, -64), (20, -54)):
        ctx.new_path(); ctx.arc(hx + dx, hy + dy, 17, 0, 2 * pi); fs(ctx, "#E0473F", "#A8302A", 3)
    ctx.new_path(); ctx.arc(hx, hy, 56, 0, 2 * pi); fs(ctx, B, LN)
    eyes(ctx, [(hx - 22, hy - 10), (hx + 22, hy - 10)], 10, T, 3.1)
    blush(ctx, [(hx - 38, hy + 16), (hx + 38, hy + 16)], 10)
    op = talk * 12
    poly(ctx, [(hx - 13, hy + 10), (hx + 13, hy + 10), (hx, hy + 24)]); fs(ctx, "#F7C23B", "#C8942A", 3)
    if op > 1:
        poly(ctx, [(hx - 11, hy + 14 + op), (hx + 11, hy + 14 + op), (hx, hy + 26 + op)]); fs(ctx, "#F7C23B", "#C8942A", 3)
    ellipse(ctx, hx + 4, hy + 36 + op, 8, 11); ctx.set_source_rgba(*hexc("#E0473F")); ctx.fill()

def chick(ctx, T, talk=0.0, seed=0.0):
    Y, LN = "#FFE066", "#C8A23A"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for fx in (-10, 10):
        ctx.new_path(); ctx.move_to(fx, -14); ctx.line_to(fx, 0); ctx.set_source_rgba(*hexc("#F0A23A")); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -48, 38, 0, 2 * pi); fs(ctx, Y, LN, 3)
    ctx.new_path(); ctx.move_to(-4, -84); ctx.curve_to(-8, -100, 8, -102, 6, -88); ctx.set_source_rgba(*hexc(LN)); ctx.set_line_width(3); ctx.stroke()
    ellipse(ctx, 18, -40, 16, 11, -0.3); fs(ctx, "#FFD23A", LN, 2)
    eyes(ctx, [(-13, -56), (13, -56)], 6, T, seed)
    op = talk * 7
    poly(ctx, [(-8, -44), (8, -44), (0, -36)]); ctx.set_source_rgba(*hexc("#F08A2E")); ctx.fill()
    if op > 1:
        poly(ctx, [(-7, -42 + op), (7, -42 + op), (0, -34 + op)]); ctx.set_source_rgba(*hexc("#F08A2E")); ctx.fill()

def horse(ctx, T, talk=0.0, trot=0.0):
    H_, HD, MANE, LN = "#C68A5A", "#A8703F", "#5A3A28", "#6B4630"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    sw = math.sin(T * 2.2) * 0.1
    ctx.new_path(); ctx.move_to(160, -265); ctx.curve_to(220, -250, 200 + sw * 50, -170, 210 + sw * 80, -120)
    ctx.set_source_rgba(*hexc(MANE)); ctx.set_line_width(26); ctx.stroke()
    lifts = [trot * max(0, math.sin(T * 2 * pi * 2.0 + p)) * 22 for p in (0, pi, pi, 0)]
    for i, lx in enumerate((-90, 85)):      # back-side legs
        ll = lifts[i * 2 + 1]
        rrect(ctx, lx, -180 - ll, 34, 180, 14); fs(ctx, HD, LN, 4)
        rrect(ctx, lx, -24 - ll, 34, 24, 8); ctx.set_source_rgba(*hexc("#4A3B35")); ctx.fill()
    ellipse(ctx, 0, -235, 168, 82); fs(ctx, H_, LN)
    for i, lx in enumerate((-120, 55)):
        ll = lifts[i * 2]
        rrect(ctx, lx, -180 - ll, 36, 180, 14); fs(ctx, H_, LN, 4)
        rrect(ctx, lx, -24 - ll, 36, 24, 8); ctx.set_source_rgba(*hexc("#4A3B35")); ctx.fill()
    poly(ctx, [(-150, -260), (-185, -390), (-120, -420), (-60, -280)]); ctx.set_source_rgba(*hexc(H_)); ctx.fill()
    ctx.new_path(); ctx.move_to(-185, -390); ctx.line_to(-150, -262); ctx.set_source_rgba(*hexc(LN, 0.55)); ctx.set_line_width(5); ctx.stroke()
    for i in range(6):
        ctx.new_path(); ctx.arc(-118 + i * 11, -405 + i * 24, 22, 0, 2 * pi); ctx.set_source_rgba(*hexc(MANE)); ctx.fill()
    hx, hy = -165, -440 + talk * 4
    for d in (-1, 1):
        poly(ctx, [(hx + d * 18, hy - 60), (hx + d * 36, hy - 112), (hx + d * 48, hy - 50)]); fs(ctx, H_, LN, 4)
    ellipse(ctx, hx, hy, 58, 74); fs(ctx, H_, LN)
    for dx, dy in ((-14, -70), (6, -76), (22, -66)):
        ctx.new_path(); ctx.arc(hx + dx, hy + dy, 18, 0, 2 * pi); ctx.set_source_rgba(*hexc(MANE)); ctx.fill()
    poly(ctx, [(hx - 8, hy - 40), (hx + 8, hy - 40), (hx, hy - 14)]); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    eyes(ctx, [(hx - 26, hy - 18), (hx + 26, hy - 18)], 11, T, 1.4)
    ellipse(ctx, hx, hy + 48, 48, 34); fs(ctx, "#EBCBA8", LN, 4)
    blush(ctx, [(hx - 46, hy + 14), (hx + 46, hy + 14)], 11)
    for d in (-1, 1):
        ellipse(ctx, hx + d * 18, hy + 40, 6, 9); ctx.set_source_rgba(*hexc("#8A5A40")); ctx.fill()
    smile_or_talk(ctx, hx, hy + 66, 20, talk)


PS = 1.18         # prop scale on the stage
ANIM = dict(cow=cow, pig=pig, duck=duck, sheep=sheep, hen=hen, horse=horse)
# bounding box of each animal drawing at scale 1: (x0, x1, height); feet at y=0
BBOX = dict(cow=(-240, 200, 380), pig=(-240, 185, 310), duck=(-135, 160, 305),
            sheep=(-220, 195, 290), horse=(-225, 235, 555), hen=(-112, 118, 280))

def icon(c, name, T, bw, bh, talk=0.0, **kw):
    """Draw an animal centered in a bw x bh box around the origin."""
    x0, x1, h = BBOX[name]
    s = min(bw / (x1 - x0), bh / h)
    c.save(); c.translate(-(x0 + x1) / 2 * s, h * s / 2); c.scale(s, s)
    ANIM[name](c, T, talk, **kw); c.restore()

# ---------------- the barn ----------------
_rng = np.random.default_rng(38)
STRAW = [(float(x), float(y), float(a), float(l)) for x, y, a, l in
         zip(_rng.uniform(0, 1080, 70), _rng.uniform(STAGE + 20, 1900, 70), _rng.uniform(-0.6, 0.6, 70), _rng.uniform(26, 60, 70))]
BALE_STRAW = [(float(x), float(y), float(a)) for x, y, a in
              zip(_rng.uniform(-200, 200, 26), _rng.uniform(-255, -25, 26), _rng.uniform(-0.5, 0.5, 26))]
MOTES = [(float(x), float(y), float(p)) for x, y, p in zip(_rng.uniform(120, 700, 14), _rng.uniform(700, 1250, 14), _rng.uniform(0, 6, 14))]

def barn(ctx, T):
    # plank walls
    g = cairo.LinearGradient(0, 0, 0, STAGE)
    g.add_color_stop_rgb(0, *hexc("#B5683F")[:3]); g.add_color_stop_rgb(1, *hexc("#D28A57")[:3])
    ctx.set_source(g); ctx.paint()
    for i in range(13):
        x = i * 90
        ctx.rectangle(x, 0, 90, STAGE); ctx.set_source_rgba(1, 1, 1, 0.05 if i % 2 else 0.0); ctx.fill()
        ctx.new_path(); ctx.move_to(x, 0); ctx.line_to(x, STAGE); ctx.set_source_rgba(*hexc("#7A4028", 0.35)); ctx.set_line_width(4); ctx.stroke()
    # rafters
    for y in (150, 1010):
        ctx.rectangle(0, y, W, 34); ctx.set_source_rgba(*hexc("#8A4A2C")); ctx.fill()
        ctx.rectangle(0, y + 28, W, 6); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    # window with sky (left)
    wx, wy, ww, wh = 110, 775, 220, 210
    rrect(ctx, wx - 16, wy - 16, ww + 32, wh + 32, 18); ctx.set_source_rgba(*hexc("#F4E6D0")); ctx.fill()
    ctx.rectangle(wx, wy, ww, wh)
    gs = cairo.LinearGradient(0, wy, 0, wy + wh); gs.add_color_stop_rgb(0, *hexc("#9ED6F7")[:3]); gs.add_color_stop_rgb(1, *hexc("#D8F0FF")[:3])
    ctx.set_source(gs); ctx.fill()
    ctx.save(); ctx.rectangle(wx, wy, ww, wh); ctx.clip()
    ctx.new_path(); ctx.arc(wx + 180, wy + 70, 38, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A")); ctx.fill()
    cx_ = wx + (T * 10) % (ww + 200) - 100
    ctx.set_source_rgba(1, 1, 1, 0.95)
    for dx, dy, r in ((0, 0, 26), (26, -12, 30), (54, 0, 26)):
        ctx.new_path(); ctx.arc(cx_ + dx, wy + 150 + dy, r, 0, 2 * pi); ctx.fill()
    ctx.new_path(); ctx.move_to(wx, wy + wh); ctx.curve_to(wx + 80, wy + 190, wx + 170, wy + 200, wx + ww, wy + 215)
    ctx.line_to(wx + ww, wy + wh); ctx.close_path(); ctx.set_source_rgba(*hexc("#86CC7E")); ctx.fill()
    ctx.restore()
    ctx.rectangle(wx + ww / 2 - 8, wy, 16, wh); ctx.set_source_rgba(*hexc("#F4E6D0")); ctx.fill()
    ctx.rectangle(wx, wy + wh / 2 - 8, ww, 16); ctx.fill()
    # soft light beam from the window
    poly(ctx, [(wx + ww, wy), (wx + ww, wy + wh), (760, STAGE + 120), (980, STAGE + 120)])
    ctx.set_source_rgba(1, 0.96, 0.8, 0.10); ctx.fill()
    # hanging lantern (right), soft glow
    lx, ly = 930, 700
    ctx.new_path(); ctx.move_to(lx, 184); ctx.line_to(lx, ly - 70); ctx.set_source_rgba(*hexc("#5A3A28")); ctx.set_line_width(5); ctx.stroke()
    glow(ctx, lx, ly, 120, 0.7, T, "#FFE9A8")
    rrect(ctx, lx - 42, ly - 60, 84, 110, 18); fs(ctx, "#FFE38A", "#6B4630", 6)
    rrect(ctx, lx - 52, ly - 78, 104, 24, 10); fs(ctx, "#4A3B35", "#2A1E1A", 3)
    rrect(ctx, lx - 52, ly + 42, 104, 22, 10); fs(ctx, "#4A3B35", "#2A1E1A", 3)
    # straw floor
    gf = cairo.LinearGradient(0, STAGE, 0, H)
    gf.add_color_stop_rgb(0, *hexc("#E3BE6A")[:3]); gf.add_color_stop_rgb(1, *hexc("#F2D58E")[:3])
    ctx.rectangle(0, STAGE, W, H - STAGE); ctx.set_source(gf); ctx.fill()
    ctx.rectangle(0, STAGE - 6, W, 12); ctx.set_source_rgba(*hexc("#8A4A2C", 0.6)); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for x, y, a, l in STRAW:
        ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + math.cos(a) * l, y + math.sin(a) * l)
        ctx.set_source_rgba(*hexc("#C99A3A", 0.7)); ctx.set_line_width(4); ctx.stroke()
    # a small hay pile at the back right
    for dx, dy, r in ((960, STAGE - 30, 90), (1050, STAGE - 50, 100), (880, STAGE - 10, 60)):
        ctx.new_path(); ctx.arc(dx, dy, r, pi, 2 * pi); ctx.close_path(); fs(ctx, "#EBC45A", "#B98A2A", 4)
    # floating dust motes in the light
    for x, y, p in MOTES:
        yy = y - (T * 12 + p * 40) % 120
        ctx.new_path(); ctx.arc(x + 10 * math.sin(T * 0.7 + p), yy, 4, 0, 2 * pi)
        ctx.set_source_rgba(1, 0.97, 0.85, 0.35 + 0.25 * math.sin(T * 2 + p)); ctx.fill()

# ---------------- hiding places ----------------
def hay_bale(c):
    rrect(c, -230, -280, 460, 280, 44); fs(c, "#EBC45A", "#B98A2A", 6)
    rrect(c, -210, -268, 420, 60, 30); c.set_source_rgba(1, 1, 1, 0.22); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for x, y, a in BALE_STRAW:
        c.new_path(); c.move_to(x, y); c.line_to(x + math.cos(a) * 34, y + math.sin(a) * 34)
        c.set_source_rgba(*hexc("#C99A3A", 0.8)); c.set_line_width(4); c.stroke()
    for x in (-115, 115):
        c.rectangle(x - 9, -282, 18, 282); c.set_source_rgba(*hexc("#B0563A")); c.fill()

def cow_tail_peek(c, T):
    """The cow's ears, horns and tail peek over the top of the bale (drawn before it)."""
    w = math.sin(T * 3.0) * 18
    e = math.sin(T * 2.3) * 0.12
    for d, x in ((-1, -190), (1, -70)):
        poly(c, [(x - 14 * d - 20, -250), (x + d * 6, -318), (x + 14 * d + 20, -250)]); fs(c, "#FFF1C9", "#B8A27A", 4)
    for d, x in ((-1, -235), (1, -25)):
        ellipse(c, x, -272, 40, 18, d * (-0.45) + e * d); fs(c, "#FFFFFF", "#6E625C", 4)
        ellipse(c, x, -272, 24, 9, d * (-0.45) + e * d); c.set_source_rgba(*hexc("#F7B9B0")); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(150, -240); c.curve_to(165, -300, 190 + w * 0.4, -330, 200 + w, -360)
    c.set_source_rgba(*hexc("#6E625C")); c.set_line_width(11); c.stroke()
    ellipse(c, 203 + w, -372, 17, 24, w / 60); c.set_source_rgba(*hexc("#5A4A44")); c.fill()

def trough(c):
    for x in (-180, 150):
        rrect(c, x, -40, 30, 40, 8); fs(c, "#7A4A2C", "#4A2E1C", 3)
    rrect(c, -220, -155, 440, 125, 22); fs(c, "#A8703F", "#5A3A28", 6)
    for y in (-118, -78):
        c.new_path(); c.move_to(-205, y); c.line_to(205, y); c.set_source_rgba(*hexc("#5A3A28", 0.4)); c.set_line_width(4); c.stroke()
    rrect(c, -206, -162, 412, 26, 13); c.set_source_rgba(*hexc("#7FC4F0")); c.fill()
    c.new_path(); c.move_to(-150, -152); c.line_to(-70, -152); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(5); c.stroke()

def stall_back(c):
    rrect(c, -220, -380, 440, 380, 10); c.set_source_rgba(*hexc("#7A4028", 0.55)); c.fill()

def stall_front(c, open_k):
    for x in (-240, 210):
        rrect(c, x, -420, 32, 420, 10); fs(c, "#8A4A2C", "#4A2E1C", 4)
    rrect(c, -240, -430, 482, 34, 10); fs(c, "#8A4A2C", "#4A2E1C", 4)
    # the door swings open on its left hinge
    f = math.cos(ease(open_k) * pi * 0.46)
    x0, x1 = -208, -208 + 418 * f
    if f > 0.02:
        poly(c, [(x0, -360), (x1, -360 - 30 * (1 - f)), (x1, 0 + 20 * (1 - f)), (x0, 0)])
        fs(c, "#D0574A", "#7A2E26", 5)
        c.save(); poly(c, [(x0, -360), (x1, -360 - 30 * (1 - f)), (x1, 0 + 20 * (1 - f)), (x0, 0)]); c.clip()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc("#F4E6D0")); c.set_line_width(20)
        c.new_path(); c.move_to(x0 + 18, -340); c.line_to(x1 - 18 * f, -18); c.stroke()
        c.new_path(); c.move_to(x0 + 18, -18); c.line_to(x1 - 18 * f, -340); c.stroke()
        c.rectangle(x0, -360, 418 * f, 22); c.fill(); c.rectangle(x0, -22, 418 * f, 22); c.fill()
        c.restore()

def pig_tail_peek(c, T):
    w = math.sin(T * 3.4) * 0.4
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc("#E8789A")); c.set_line_width(14)
    c.new_path(); c.move_to(195, -170); c.line_to(232, -170); c.stroke()
    c.new_path(); c.arc(248, -190, 21, pi * 0.6 + w, pi * 2.5 + w); c.stroke()

# ---------------- cards ----------------
def card(ctx, x, y, name, label, col, k, T, lit=0.0, fade=1.0, w=250, h=290, talk=0.0, word=None):
    if k <= 0 or fade <= 0: return
    def d(c):
        if lit > 0:
            glow(c, 0, 0, 190, lit, T, "#FFF2B8")
        rrect(c, -w / 2, -h / 2, w, h, 30); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
        c.set_source_rgba(*hexc(col)); c.set_line_width(8 + 4 * lit); c.stroke()
        c.save(); c.translate(0, -h * 0.12); icon(c, name, T, w * 0.8, h * 0.6, talk); c.restore()
        fit_text(c, word if word else label, 0, h / 2 - 22, 46, w - 30, col)
    pop(ctx, x, y, k, 1.0 + 0.1 * lit, d, fade)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    barn(ctx, T)
    if s == 1:
        # hook: a big hay bale with a wiggling cow tail and a "Moo!" bubble
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        glow(ctx, CX, 1150, 330, 0.8 * kfrom(t, 0.0, 0.4), T, "#FFF2B8")
        wig = 0.03 * math.sin(T * 6) * (1 if (t % 3.0) < 1.2 else 0)
        draw_at(ctx, CX, STAGE, lambda c: (cow_tail_peek(c, T), hay_bale(c)), PS, kfrom(t, 0.0, 0.3), rot=wig)
        bk = kfrom(t, 0.15, 0.4) * (0.9 + 0.1 * math.sin(T * 5))
        sound_bubble(ctx, CX - 60, 835, TXT["sounds"]["cow"], bk, T, BLUE)
        music_notes(ctx, T, T0 + 0.3, CX + 170, 900, BLUE)
        if t > 0.4: sparkles(ctx, T, T0 + 0.4, CX, 1180, 280, n=8, life=1.8)
        if t > m1[1]: sparkles(ctx, T, T0 + m1[1], CX, 1150, 300, n=8, life=1.8)
        title(ctx, TXT["title"], 5.0 if t > 0.05 else 0.0, RED)
        pills(ctx, t, [(TXT["hook"], PINK, 0.1, s1 - 0.05), (TXT["game"], GREEN, s1, s2 - 0.05), (TXT["guess"], PURP, s2, dur + 1)])
        mattw(ctx, T, mo, wave_on=1.0 - ramp(t, s1 + 1.2, s1 + 1.7), hop=hop_at(t, m1[1], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 0.6, 14, 1.2), wave=bwave(T) if t < 3.0 else None)
    elif s == 2:
        # the three hiding places wiggle; listening ears
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; s3 = L[3]["start"]
        titles(ctx, t, [(TXT["barn_t"], RED, 0.0)])
        pills(ctx, t, [(TXT["barn"], RED, 0.3, s1 - 0.05), (TXT["hiding"], ORNG, s1, m1[1] - 0.05), (TXT["shh"], PURP, m1[1], s2 - 0.05),
                       (TXT["listen"], TEAL, s2, s3 - 0.05), (TXT["say"], PINK, s3, dur + 1)])
        spots = [(395, lambda c: hay_bale(c)), (625, lambda c: trough(c)), (838, lambda c: (stall_back(c), stall_front(c, 0.0)))]
        for j, (x, f) in enumerate(spots):
            k = kfrom(t, 0.4 + j * 0.3, 0.5)
            wig = 0.05 * math.sin(T * 7 + j) * beat(t, [s1 + 0.3 + j * 0.4], 1.0)
            draw_at(ctx, x, STAGE, f, 0.5 * (0.7 + 0.3 * k), k, rot=wig)
        if t > s2:
            for j in range(3):
                ph = ((T - T0 - s2) * 0.8 + j / 3) % 1.0
                for side in (-1, 1):
                    mid = 0.0 if side > 0 else pi
                    ctx.new_path(); ctx.arc(CX, 1000, 70 + ph * 120, mid - 0.5, mid + 0.5)
                    ctx.set_source_rgba(*hexc(TEAL, 0.6 * (1 - ph) * ramp(t, s2, s2 + 0.4))); ctx.set_line_width(10)
                    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            music_notes(ctx, T, T0 + s2 + 0.3, CX - 40, 1010, TEAL)
        mattw(ctx, T, mo, look=0.3 * math.sin(T * 1.2), hop=hop_at(t, s3, 8, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, s2 + 0.3, 12, 1.2))
    elif s in (3, 5, 7):
        # a round: something is hiding, we hear its sound, your turn
        rnd = (s - 1) // 2
        m0 = marks(sc, 0); m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        name = ("cow", "duck", "pig")[rnd - 1]
        col = ACOL[name]
        word = (TXT["moo"], TXT["quack"], TXT["oink"])[rnd - 1]
        who = (TXT["who_moo"], TXT["who_quack"], TXT["who_oink"])[rnd - 1]
        first = (TXT["bale"], TXT["trough"], TXT["tail"])[rnd - 1]
        titles(ctx, t, [((TXT["r1"], TXT["r2"], TXT["r3"])[rnd - 1], col, 0.0), (TXT["yourturn"], YT, m2[1])])
        pills(ctx, t, [(first, ORNG, 0.3, m1[0] - 0.05), (TXT["listen2"], TEAL, m1[0], m1[1] - 0.05), (word, col, m1[1], s2 - 0.05),
                       (who, PURP, s2, m2[1] - 0.05), (TXT["yourturn"], YT, m2[1], dur + 1)])
        wig = beat(t, m1[1:], 0.6)
        if name == "cow":
            draw_at(ctx, CX, STAGE, lambda c: (cow_tail_peek(c, T), hay_bale(c)), PS, rot=0.03 * math.sin(T * 9) * wig)
            if len(m0) > 1: glow(ctx, CX + 240, STAGE - 440, 90, beat(t, [m0[1]], 1.4), T, "#FFF2B8")
        elif name == "duck":
            ctx.save(); ctx.rectangle(0, 0, W, STAGE - 60 * PS); ctx.clip()
            draw_at(ctx, CX - 10, STAGE + (175 - 25 * wig + 10 * math.sin(T * 2.5)) * PS, lambda c: duck(c, T, 0.0, 0.0, True), 1.1 * PS)
            ctx.restore()
            draw_at(ctx, CX, STAGE, trough, PS)
            for j in range(3):   # little water ripples
                ph = (T * 0.7 + j / 3) % 1.0
                ellipse(ctx, CX + 90, STAGE - 150 * PS, 30 + ph * 100, 6 + ph * 10); ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - ph)); ctx.set_line_width(3); ctx.stroke()
        else:
            draw_at(ctx, CX, STAGE, lambda c: (stall_back(c), pig_tail_peek(c, T), stall_front(c, 0.06 * wig)), PS)
            glow(ctx, CX + 240 * PS, STAGE - 184 * PS, 70, beat(t, [m0[0] + 0.3], 1.6), T, "#FFF2B8")
        for j, m in enumerate(m1[1:]):
            k = kfrom(t, m - 0.1, 0.3) * (1 - ramp(t, m + 1.1, m + 1.4))
            sound_bubble(ctx, CX + (-80 if j == 0 else 60), 840 - j * 10, TXT["sounds"][name], k, T, col)
            music_notes(ctx, T, T0 + m, CX + 170, 900, col)
        q_cue(ctx, CX, 860, kfrom(t, m2[1] - 0.1, 0.5), T)
        mattw(ctx, T, mo, look=0.4, hop=hop_at(t, m2[1], 6, 0.8))
        bunny_t(ctx, T, hop=beat(t, m1[1:], 0.5) * 10)
    elif s in (4, 6, 8):
        # the answer: the hiding animal comes out
        rnd = (s - 2) // 2
        m0 = marks(sc, 0); s1 = L[1]["start"]
        name = ("cow", "duck", "pig")[rnd - 1]
        col = ACOL[name]
        rv = m0[1] - 0.2
        rk = ramp(t, rv, rv + 0.8)
        talk = beat(t, [m0[2] + 0.9], 0.7) * 0.8
        if name == "cow":
            if rk < 1:
                draw_at(ctx, CX - 260 * rk, STAGE + 40 * rk, lambda c: (cow_tail_peek(c, T) if rk < 0.1 else None, hay_bale(c)), (1.0 - 0.3 * rk) * PS, 1 - rk)
            pop(ctx, CX + 20, STAGE, kfrom(t, rv + 0.2, 0.6), 1.1, lambda c: cow(c, T, talk + beat(t, [s1 + 0.1], 0.6)))
        elif name == "duck":
            fl = 0.0
            if len(L) > 2:
                fl = beat(t, marks(sc, 2), 0.55) + 0.6 * beat(t, [L[1]["start"] + 2.0], 1.2)
            ctx.save(); ctx.rectangle(0, 0, W, STAGE - 60 * PS); ctx.clip()
            yy = STAGE + (175 - 225 * ease_out(rk)) * PS
            draw_at(ctx, CX - 10, yy + 6 * math.sin(T * 2.5), lambda c: duck(c, T, talk, fl, True), 1.1 * PS)
            ctx.restore()
            draw_at(ctx, CX, STAGE, trough, PS)
            if fl > 0.3:
                for j in range(4):
                    ctx.new_path(); ctx.arc(CX - 160 + j * 100, STAGE - 170 - 30 * fl - (j % 2) * 20, 9, 0, 2 * pi)
                    ctx.set_source_rgba(*hexc("#9FD8FF", 0.8 * fl)); ctx.fill()
        else:
            draw_at(ctx, CX, STAGE, lambda c: (stall_back(c), c.save(), c.translate(15, 0), pig(c, T, talk), c.restore(), stall_front(c, rk)), PS)
        if t > rv + 0.2: sparkles(ctx, T, T0 + rv + 0.2, CX, 1100, 270, n=8, life=2.0)
        title_end = (TXT["great"], TXT["flap_t"], TXT["great"])[rnd - 1]
        titles(ctx, t, [(TXT["letssee"], col, 0.0), ((TXT["cow"], TXT["duck"], TXT["pig"])[rnd - 1], col, m0[1]), (title_end, GREEN, s1)])
        answer = (TXT["cow"], TXT["duck"], TXT["pig"])[rnd - 1]
        word = TXT["sounds"][name]
        items = [(TXT["letssee"], PURP, 0.2, m0[1] - 0.05), (answer, col, m0[1], m0[2] - 0.05), (word, col, m0[2], s1 - 0.05)]
        if name == "duck":
            s2 = L[2]["start"]
            items += [(TXT["sounds"]["duck"] + " " + TXT["sounds"]["duck"], col, s1, s2 - 0.05), (TXT["flap"], TEAL, s2, dur + 1)]
            flap = ramp(t, s1 + 1.6, s1 + 2.0)
        else:
            if name == "pig":
                s2 = L[2]["start"]
                items += [(TXT["happy"], GREEN, s1, s2 - 0.05), (TXT["tail"], PINK, s2, dur + 1)]
                glow(ctx, CX + 180 * PS, STAGE - 160 * PS, 70, beat(t, [s2 + 0.8], 1.6), T, "#FFF2B8")
            else:
                items += [(TXT["great"], GREEN, s1, dur + 1)]
            flap = 0.0
        pills(ctx, t, items)
        mattw(ctx, T, mo, cheer=ramp(t, rv + 0.3, rv + 0.7) * (1 - ramp(t, s1 + 1.2, s1 + 1.6)) * (1 - flap), flap=flap,
              hop=hop_at(t, rv + 0.3, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, rv + 0.3, 16, 1.4) + (beat(t, marks(sc, 2), 0.5) * 12 if name == "duck" else 0))
    elif s == 9:
        # matching game: three cards; who says neigh?
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        titles(ctx, t, [(TXT["match_t"], PURP, 0.0), (TXT["yourturn"], YT, m2[2])])
        pills(ctx, t, [(TXT["match"], PURP, 0.3, s1 - 0.05), (TXT["names"][0], ACOL["sheep"], m1[0], m1[1] - 0.05),
                       (TXT["names"][1], ACOL["horse"], m1[1], m1[2] - 0.05), (TXT["names"][2], ACOL["hen"], m1[2], s2 - 0.05),
                       (TXT["who_neigh"], PURP, s2, m2[2] - 0.05), (TXT["yourturn"], YT, m2[2], dur + 1)])
        names = ["sheep", "horse", "hen"]
        for j, nm in enumerate(names):
            card(ctx, 275 + j * 265, 940, nm, TXT["names"][j], ACOL[nm], kfrom(t, m1[j] - 0.1, 0.5), T, lit=beat(t, [m1[j] + 0.1], 1.0))
        sound_bubble(ctx, CX, 1190, TXT["sounds"]["horse"], kfrom(t, m2[1] - 0.1, 0.3) * (1 - ramp(t, m2[2] - 0.2, m2[2] + 0.1)), T, BROWN)
        q_cue(ctx, CX, 1200, kfrom(t, m2[2] - 0.1, 0.5), T)
        mattw(ctx, T, mo, look=0.3, hop=hop_at(t, s1, 6, 0.8))
        bunny_t(ctx, T, hop=beat(t, m1, 0.5) * 10)
    elif s == 10:
        # answers: the horse, then the sheep
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        titles(ctx, t, [(TXT["letssee"], PURP, 0.0), (TXT["horse"], BROWN, m0[1]), (TXT["who_baa"], PURP, s1),
                        (TXT["sheep"], PURP, m1[1]), (TXT["sogood"], GREEN, s2)])
        pills(ctx, t, [(TXT["letssee"], PURP, 0.2, m0[1] - 0.05), (TXT["horse"], BROWN, m0[1], m0[2] - 0.05),
                       (TXT["sounds"]["horse"], BROWN, m0[2], s1 - 0.05), (TXT["who_baa"], PURP, s1, m1[1] - 0.05),
                       (TXT["sheep"], PURP, m1[1], m1[2] - 0.05), (TXT["sounds"]["sheep"], PURP, m1[2], s2 - 0.05),
                       (TXT["sogood"], GREEN, s2, dur + 1)])
        names = ["sheep", "horse", "hen"]
        horse_on = ramp(t, m0[1] - 0.2, m0[1] + 0.2) * (1 - ramp(t, s1 - 0.3, s1 + 0.2))
        sheep_on = ramp(t, m1[1] - 0.2, m1[1] + 0.2) * (1 - ramp(t, s2 + 0.5, s2 + 1.0))
        dim = max(horse_on, sheep_on)
        lits = [sheep_on, horse_on, 0.0]
        for j, nm in enumerate(names):
            fade = 1.0 - 0.6 * dim * (1 - lits[j])
            word = TXT["sounds"][nm] if lits[j] > 0.5 else None
            talk = beat(t, [m0[2] + 0.1], 0.6) if nm == "horse" else (beat(t, [m1[2] + 0.1], 0.6) if nm == "sheep" else 0.0)
            card(ctx, 275 + j * 265, 940, nm, TXT["names"][j], ACOL[nm], 1.0, T, lit=lits[j], fade=fade, talk=talk, word=word)
        if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 540, 940, 200, n=8, life=1.8)
        if t > m1[1]: sparkles(ctx, T, T0 + m1[1], 275, 940, 200, n=8, life=1.8)
        mattw(ctx, T, mo, cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, m0[1], 14, 1.0) + hop_at(t, m1[1], 14, 1.0))
    elif s == 11:
        # practice: stomp like a horse, wiggle like a pig
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]
        titles(ctx, t, [(TXT["move_t"], GREEN, 0.0)])
        pills(ctx, t, [(TXT["move"], GREEN, 0.3, s1 - 0.05), (TXT["stomp"], BROWN, s1, m1[1] - 0.05), (TXT["sounds"]["horse"], BROWN, m1[1], s2 - 0.05),
                       (TXT["wiggle"], PINK, s2, m2[1] - 0.05), (TXT["sounds"]["pig"], PINK, m2[1], s3 - 0.05), (TXT["farmfriends"], GREEN, s3, dur + 1)])
        hk = kfrom(t, s1 - 0.2, 0.5) * (1 - ramp(t, s2 - 0.3, s2))
        stomping = s1 < t < s2
        if hk > 0:
            pop(ctx, CX + 30, STAGE, hk, 0.8, lambda c: horse(c, T, beat(t, [m1[1] + 0.1], 0.7), 1.0 if stomping else 0.0))
        pk = kfrom(t, s2 - 0.1, 0.5)
        if pk > 0:
            wig = 0.12 * math.sin(T * 2 * pi * 1.5) * (1 if t < s3 + 1 else 0)
            pop(ctx, CX + 20, STAGE, pk, 0.85, lambda c: (c.rotate(wig), pig(c, T, beat(t, [m2[1] + 0.1], 0.7))))
        if t > s3: sparkles(ctx, T, T0 + s3, CX, 1100, 260, n=8, life=1.8)
        st = 0.0
        if stomping:
            st = abs(math.sin((t - s1) * pi * 2.0)) * 14
        sway = 0.0
        if s2 < t < s3 + 0.5:
            sway = 0.5 * math.sin(T * 2 * pi * 1.5)
        mattw(ctx, T, mo, hop=st, look=sway, left=0.25 + 0.4 * abs(sway), right=0.25 + 0.4 * abs(sway),
              cheer=ramp(t, s3, s3 + 0.3))
        bunny_t(ctx, T, hop=st * 0.9 + hop_at(t, s3, 14, 1.2))
    elif s == 12:
        # recap: five sound cards one by one
        m1 = marks(sc, 1); s1 = L[1]["start"]; s2 = L[2]["start"]
        titles(ctx, t, [(TXT["rem_t"], GREEN, 0.0)])
        items = [(TXT["rem_t"], GREEN, 0.3, m1[0] - 0.05)]
        for j, (nm, lab) in enumerate(TXT["recap"]):
            items.append((lab + ", " + TXT["sounds"][nm], ACOL[nm], m1[j] - 0.05, (m1[j + 1] - 0.05) if j < 4 else s2 - 0.05))
        items.append((TXT["love"], RED, s2, dur + 1))
        pills(ctx, t, items)
        pos = [(260, 900), (540, 900), (820, 900), (400, 1170), (680, 1170)]
        for j, (nm, lab) in enumerate(TXT["recap"]):
            x, y = pos[j]
            card(ctx, x, y, nm, lab, ACOL[nm], kfrom(t, m1[j] - 0.1, 0.5), T, lit=beat(t, [m1[j] + 0.1], 1.0) + 0.4 * ramp(t, s2, s2 + 0.4),
                 w=230, h=250, word=TXT["sounds"][nm], talk=beat(t, [m1[j] + 0.4], 0.6))
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 1030, 320, n=10, life=2.0)
        mattw(ctx, T, mo, x=150, s=0.56, cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.2))
        bunny_t(ctx, T, x=930, s=0.44, hop=beat(t, m1, 0.5) * 10)
    else:
        # goodbye: the duck and the pig come to wave too
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        titles(ctx, t, [(TXT["bye_t"], RED, 0.0)])
        pills(ctx, t, [(TXT["thanks"], ORNG, 0.3, s1 - 0.05), (TXT["byebye"], PURP, s1, s2 - 0.05), (TXT["kind"], PINK, s2, dur + 1)])
        dh = hop_at(t, m1[0], 14, 1.2); ph = hop_at(t, m1[1], 14, 1.2)
        draw_at(ctx, 430, STAGE - dh, lambda c: duck(c, T, 0.0, 0.5 + 0.5 * math.sin(T * 2 * pi * 1.2)), 0.8, kfrom(t, 0.3, 0.6))
        draw_at(ctx, 700, STAGE - ph, lambda c: pig(c, T, 0.0), 0.62, kfrom(t, 0.6, 0.6))
        floating_hearts(ctx, T, T0 + 0.5, CX, 1000, n=6, life=3.2)
        if t > s1: floating_hearts(ctx, T, T0 + s1 + 1.5, CX, 1000, n=6, life=3.2)
        mattw(ctx, T, mo, wave_on=1.0, hop=hop_at(t, 0.3, 10, 1.0))
        bunny_t(ctx, T, wave=bwave(T), hop=hop_at(t, s2 + 2.5, 12, 1.2))
