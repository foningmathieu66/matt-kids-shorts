"""Episode 41: Tidy Up in the Backyard — a tiny gentle story.
Second pass through lesson 11 (tidying up toys). Episode 11 was a tidy-up chant in a playroom;
this one is a little story outdoors, in Matt's sunny backyard late in the afternoon.
After a long day of play, toys are all over the grass, and Bunny can't find her little blue boat.
Matt has an idea: let's tidy up, then we can find it! Every toy has a home (a basket, a toy chest
and a sandbox). The ball bounces into the basket (your turn: basket or sandbox?), three blocks go
into the toy chest, the bucket and spade go to the sandbox, Teddy goes to the toy chest (your turn:
chest or basket?), and when Matt lifts the big yellow truck... there is Bunny's blue boat!
Then children tidy up with actions (pick it up, put it home, clap), a "which toy is not home yet?"
game (a little red drum by the flowers), a recap with three cards, and a sunset goodbye while the
boat floats in a little pool.
The hook: a big blue toy chest pops open under the title and toys bounce out, with
"Where do toys go?"."""
from lib import *

TITLE = "Tidy Up in the Backyard"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Your-turn questions end a scene and the answer opens the next one ("Let's see..."),
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn to tidy up our toys!"),
    (1, N, "Let's go to the backyard!"),
    (2, N, "Matt and Bunny played outside all afternoon."),
    (2, N, "Now, toys are everywhere!"),
    (2, N, "Oh! Bunny can't find her little blue boat."),
    (3, M, "Don't worry, Bunny!|Let's tidy up together.|Then we can find it!"),
    (3, N, "Every toy has a home.|A basket,|a toy chest,|and a sandbox!"),
    (4, N, "First, the red ball.|Bounce,|bounce!"),
    (4, N, "Where does the ball go?|In the basket,|or in the sandbox?|Your turn!"),
    (5, N, "Let's see...|In the basket!"),
    (5, M, "Bounce,|bounce,|in!"),
    (5, N, "The blocks go in the toy chest.|One,|two,|three!"),
    (6, N, "Bunny picks up the bucket and the spade."),
    (6, N, "They go in the sandbox.|Pat,|pat!"),
    (6, M, "Great helping, Bunny!"),
    (7, N, "Here is Teddy, on the soft grass."),
    (7, N, "Where does Teddy go?|In the toy chest,|or in the basket?|Your turn!"),
    (8, N, "Let's see...|In the toy chest!"),
    (8, M, "Night-night, Teddy!"),
    (8, N, "Now, the big yellow truck.|Matt lifts it up, and..."),
    (9, N, "Look!|Something blue!"),
    (9, N, "It's Bunny's little boat!|Hooray!"),
    (9, M, "Tidying up helped us find it!"),
    (10, N, "Your turn! Let's tidy up, too.|Pick up a toy...|put it in its home...|and clap! All done!"),
    (10, N, "Great job, friends!"),
    (11, N, "Look closely!|One toy is not home yet."),
    (11, N, "Can you find it?|Your turn!"),
    (12, N, "Let's see...|The little red drum!"),
    (12, M, "Into the toy chest.|All done!"),
    (12, N, "The backyard is tidy.|Hooray!"),
    (13, N, "Let's remember!|The ball in the basket.|Teddy in the toy chest.|The bucket in the sandbox."),
    (13, M, "Every toy has a home!"),
    (14, N, "The sun is setting.|Bunny's boat floats in the little pool.|Bye-bye, friends!"),
    (14, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Tidy Up Time!", hook="Where do toys go?", go_out="To the backyard!",
    yard_t="Matt's Backyard", played="Fun all afternoon!", everywhere="Toys everywhere!", boat_q="Where is the blue boat?",
    idea_t="Let's Tidy Up!", worry="Don't worry, Bunny!", together="Let's tidy up together!", find="Then we can find it!",
    home="Every toy has a home", homes=["basket", "toy chest", "sandbox"],
    ball_t="The Red Ball", ball="First, the red ball!", bounce="Bounce, bounce!", where_ball="Where does the ball go?",
    basket="basket?", sandbox="sandbox?", chest="toy chest?", yourturn="Your Turn!",
    letssee="Let's see...", in_basket="In the basket!", in_bin="Bounce, bounce, in!", blocks="Blocks in the toy chest!",
    count=["1", "2", "3"],
    bucket_t="Bucket and Spade", bucket="Bunny picks them up!", in_sand="In the sandbox!", pat="Pat, pat!", helping="Great helping!",
    teddy_t="Here Is Teddy", teddy="Teddy is on the grass.", where_teddy="Where does Teddy go?",
    in_chest="In the toy chest!", night="Night-night, Teddy!", truck="The big yellow truck!", lifts="Matt lifts it up...",
    found_t="Look!", blue="Something blue!", boat="Bunny's little boat!", hooray="Hooray!", helped="Tidying up helped!",
    you_t="Your Turn!", you_too="Let's tidy up, too!", pick="Pick up a toy...", put="Put it in its home...", clap="Clap! All done!",
    great="Great job, friends!",
    game_t="Find It!", closely="Look closely!", not_home="One toy is not home yet.", can_find="Can you find it?",
    drum="The little red drum!", into="Into the toy chest!", done="All done!", tidy="The backyard is tidy!",
    rem_t="Let's Remember!", cards=["Ball", "Teddy", "Bucket"], card_homes=["basket", "toy chest", "sandbox"],
    every="Every toy has a home!",
    bye_t="Bye-Bye, Friends!", sunset="The sun is setting...", floats="The boat floats!", bye="Bye-bye, friends!",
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


def act_cue(ctx, x, y, k, T, f, col):
    """'your turn' action badge: a soft colored circle with a white action symbol"""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 110, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill_preserve()
        c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(10); c.stroke()
        f(c)
    glow(ctx, x, y, 170, 0.6 * k, T, "#FFF2B8")
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)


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

def fly(ctx, t, t0, d, p0, p1, f, s0=1.0, s1=0.6, arc_h=220, rot=0.0):
    """prop flies along an arc from p0 to p1 between t0 and t0+d; returns progress"""
    p = seq(t, t0, d)
    if p <= 0: return 0.0
    e = ease(p)
    x = lerp(p0[0], p1[0], e); y = lerp(p0[1], p1[1], e) - arc_h * math.sin(pi * e)
    if p < 1: draw_at(ctx, x, y, f, lerp(s0, s1, e), 1.0, rot * e)
    return p


def chant_board(ctx, t, T, lines, ms, col, y0=718, dy=78, size=64, until=1e9, cx=540, w=720):
    """the chant lines stack up on a soft board, one per beat; the newest line glows"""
    k0 = kfrom(t, ms[0] - 0.4, 0.5) * (1 - ramp(t, until - 0.3, until))
    if k0 <= 0: return
    h = dy * len(lines) + 44
    ctx.push_group()
    rrect(ctx, cx - w / 2, y0 - 72, w, h, 40); ctx.set_source_rgba(1, 1, 1, 0.88); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.stroke()
    for j, ln in enumerate(lines):
        k = kfrom(t, ms[j] - 0.12, 0.35)
        if k <= 0: continue
        lit = beat(t, [ms[j] + 0.1], 1.1)
        ctx.save(); ctx.translate(cx, y0 + j * dy); sc = 0.8 + 0.2 * k + 0.08 * lit; ctx.scale(sc, sc)
        fit_text(ctx, ln, 0, size * 0.36, size, w - 80, col if lit > 0.2 else "#3A3348")
        ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k0)


def word_card(c, T, word, col, icon):
    """big recap card: a kind word with its little picture"""
    rrect(c, -170, -190, 340, 380, 40); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(10); c.stroke()
    draw_at(c, 0, -50, lambda cc: icon(cc, T), 1.05)
    fit_text(c, word, 0, 130, 62, 300, col)



# ---------------- colors and layout ----------------
GREEN, ORNG, BLUE, PINK, YT, GOLD, TEAL, PURP, RED = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                    "#E89A12", "#1E9AA0", "#8A5CC8", "#E0483F")
MX, MS = 190, 0.7
BX, BS = 900, 0.5
FENCE = 1180                      # where the fence meets the grass

def mix_hex(a, b, p):
    ca, cb = hexc(a), hexc(b)
    return "#" + "".join(f"{int(255 * (ca[i] + (cb[i] - ca[i]) * p)):02X}" for i in range(3))

def mattw(ctx, T, t, mo, x=None, wave_on=0.0, left=0.25, right=0.25, hop=0.0, look=0.4, s=1.0):
    x = MX if x is None else x
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x, GROUND, MS * s, T, left=left, right=r, mouth=mo, hop=hop, look=look)

def bunny_t(ctx, T, x=BX, hop=0.0, wave=None, s=1.0):
    bunny(ctx, x, GROUND, BS * s, T, wave=wave, hop=hop, flip=True)

def bwave(T):
    return 2.3 + 0.3 * math.sin(T * 5)

# ---------------- props (bottom-center at 0,0 unless noted) ----------------
def toy_chest(c, T=0.0, lid=0.0, inside=None, col="#4FA3E0"):
    """big blue toy chest, 300 wide; lid 0 = closed, 1 = open; inside() drawn peeking out of it"""
    ellipse(c, 0, 4, 170, 16); c.set_source_rgba(0, 0, 0, 0.12); c.fill()
    if lid > 0.05:
        ellipse(c, 0, -170, 140, 20 * lid); c.set_source_rgba(*hexc("#23476E")); c.fill()
    if inside is not None:
        c.save(); c.rectangle(-200, -420, 400, 260); c.clip(); inside(c); c.restore()
    rrect(c, -150, -170, 300, 170, 24); fs(c, col, "#24507A", lw=6)
    c.new_path(); c.rectangle(-150, -128, 300, 22); c.set_source_rgba(*hexc("#FFD45A")); c.fill()
    star(c, 0, -62, 36, 0.1 * math.sin(T * 2)); fs(c, "#FFD45A", "#B5861A", lw=4)
    for sx in (-110, 110):
        c.new_path(); c.arc(sx, -62, 12, 0, 2 * pi); c.set_source_rgba(*hexc("#FFFFFF", 0.7)); c.fill()
    c.save(); c.translate(155, -168); c.rotate(lid * 1.25)
    rrect(c, -310, -44, 310, 46, 20); fs(c, "#6CB8EE", "#24507A", lw=6)
    c.restore()

def basket(c, T=0.0, inside=None):
    """wicker basket with a handle, 250 wide"""
    ellipse(c, 0, 4, 140, 14); c.set_source_rgba(0, 0, 0, 0.12); c.fill()
    c.new_path(); c.arc(0, -128, 108, pi, 2 * pi)
    c.set_source_rgba(*hexc("#8A5A2E")); c.set_line_width(22); c.stroke()
    c.new_path(); c.arc(0, -128, 108, pi, 2 * pi); c.set_source_rgba(*hexc("#D9A066")); c.set_line_width(14); c.stroke()
    if inside is not None:
        inside(c)
    c.new_path(); c.move_to(-122, -128); c.line_to(122, -128); c.line_to(96, 0); c.line_to(-96, 0); c.close_path()
    fs(c, "#E2B074", "#8A5A2E", lw=6)
    c.save(); c.new_path(); c.move_to(-122, -128); c.line_to(122, -128); c.line_to(96, 0); c.line_to(-96, 0); c.close_path(); c.clip()
    for y in range(-110, 0, 26):
        c.new_path(); c.move_to(-130, y); c.line_to(130, y); c.set_source_rgba(*hexc("#B57D45", 0.7)); c.set_line_width(5); c.stroke()
    for x in range(-120, 130, 34):
        c.new_path(); c.move_to(x, -130); c.line_to(x * 0.8, 0); c.set_source_rgba(*hexc("#B57D45", 0.45)); c.set_line_width(4); c.stroke()
    c.restore()
    rrect(c, -132, -146, 264, 28, 14); fs(c, "#C98B55", "#8A5A2E", lw=5)

def sandbox(c, T=0.0, inside=None):
    """wooden sandbox, 340 wide"""
    ellipse(c, 0, 6, 190, 18); c.set_source_rgba(0, 0, 0, 0.12); c.fill()
    rrect(c, -170, -110, 340, 60, 16); fs(c, "#B97A45", "#7A4E2A", lw=5)
    ellipse(c, 0, -84, 150, 26); c.set_source_rgba(*hexc("#F2D98C")); c.fill()
    for x, y in ((-80, -88), (30, -80), (95, -92)):
        ellipse(c, x, y, 20, 5); c.set_source_rgba(*hexc("#E3C56E")); c.fill()
    if inside is not None:
        inside(c)
    rrect(c, -170, -72, 340, 72, 16); fs(c, "#D9A066", "#7A4E2A", lw=5)
    for x in (-160, 136):
        rrect(c, x, -118, 24, 118, 8); fs(c, "#C98B55", "#7A4E2A", lw=4)

def bucket(c, T=0.0, col="#F2545B"):
    """toy bucket, 100 wide"""
    c.new_path(); c.arc(0, -96, 44, pi, 2 * pi); c.set_source_rgba(*hexc("#4A3B35", 0.7)); c.set_line_width(7); c.stroke()
    c.new_path(); c.move_to(-50, -96); c.line_to(50, -96); c.line_to(38, 0); c.line_to(-38, 0); c.close_path(); fs(c, col, "#8A2A30", lw=5)
    rrect(c, -54, -104, 108, 18, 9); fs(c, "#FF8A8F", "#8A2A30", lw=4)
    star(c, 0, -46, 20); c.set_source_rgba(1, 1, 1, 0.85); c.fill()

def spade(c, T=0.0):
    """toy spade, standing up, 140 tall"""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, -40); c.line_to(0, -140); c.set_source_rgba(*hexc("#B5861A")); c.set_line_width(18); c.stroke()
    c.new_path(); c.move_to(0, -40); c.line_to(0, -140); c.set_source_rgba(*hexc("#F7D046")); c.set_line_width(11); c.stroke()
    rrect(c, -22, -152, 44, 20, 10); fs(c, "#F7D046", "#B5861A", lw=4)
    ellipse(c, 0, -24, 30, 34); fs(c, "#4FA3E0", "#24507A", lw=5)

def teddy(c, T=0.0):
    """soft brown teddy bear sitting, about 260 tall"""
    BR, BRL, LN = "#C68B59", "#EBC79E", "#7A5236"
    ellipse(c, 0, 4, 90, 12); c.set_source_rgba(0, 0, 0, 0.12); c.fill()
    ellipse(c, 0, -80, 66, 78); fs(c, BR, LN)
    ellipse(c, 0, -70, 40, 48); c.set_source_rgba(*hexc(BRL)); c.fill()
    for sx in (-1, 1):
        ellipse(c, sx * 46, -22, 30, 24); fs(c, BR, LN)
        ellipse(c, sx * 46, -18, 16, 13); c.set_source_rgba(*hexc(BRL)); c.fill()
        ellipse(c, sx * 66, -100, 20, 36, -sx * 0.5); fs(c, BR, LN)
    for sx in (-1, 1):
        c.new_path(); c.arc(sx * 44, -232, 22, 0, 2 * pi); fs(c, BR, LN)
        c.new_path(); c.arc(sx * 44, -232, 11, 0, 2 * pi); c.set_source_rgba(*hexc(BRL)); c.fill()
    c.new_path(); c.arc(0, -185, 60, 0, 2 * pi); fs(c, BR, LN)
    ellipse(c, 0, -168, 26, 19); c.set_source_rgba(*hexc(BRL)); c.fill()
    b = blink(T, 0.7)
    for sx in (-1, 1):
        ellipse(c, sx * 22, -195, 7, 9 * b); c.set_source_rgba(*hexc("#2A1E1A")); c.fill()
        c.new_path(); c.arc(sx * 40, -168, 9, 0, 2 * pi); c.set_source_rgba(*hexc("#F28C9B", 0.5)); c.fill()
    ellipse(c, 0, -176, 9, 6); c.set_source_rgba(*hexc("#4A3B35")); c.fill()
    c.new_path(); c.arc(0, -166, 9, pi * 0.15, pi * 0.85); c.set_source_rgba(*hexc("#4A3B35")); c.set_line_width(4); c.stroke()
    # little bow
    for sx in (-1, 1):
        c.new_path(); c.move_to(0, -128); c.line_to(sx * 26, -142); c.line_to(sx * 26, -114); c.close_path(); fs(c, "#F2545B", "#8A2A30", lw=3)
    c.new_path(); c.arc(0, -128, 7, 0, 2 * pi); c.set_source_rgba(*hexc("#F2545B")); c.fill()

def truck(c, T=0.0):
    """big yellow toy dump truck, about 280 wide"""
    ellipse(c, 0, 4, 150, 14); c.set_source_rgba(0, 0, 0, 0.12); c.fill()
    rrect(c, -135, -78, 270, 34, 12); fs(c, "#8A8F98", "#4A4F58", lw=5)
    c.new_path(); c.move_to(-140, -170); c.line_to(25, -170); c.line_to(25, -78); c.line_to(-112, -78); c.close_path(); fs(c, "#F7A541", "#9A5A12", lw=6)
    for x in (-95, -55, -15):
        c.new_path(); c.move_to(x, -158); c.line_to(x, -92); c.set_source_rgba(*hexc("#E08A22")); c.set_line_width(6); c.stroke()
    rrect(c, 32, -162, 104, 90, 20); fs(c, "#F7D046", "#9A7A12", lw=6)
    rrect(c, 54, -148, 62, 42, 10); fs(c, "#BFE6FF", "#4A7A9A", lw=4)
    for x in (-82, 82):
        c.new_path(); c.arc(x, -32, 32, 0, 2 * pi); fs(c, "#4A4F58", "#2A2F38", lw=5)
        c.new_path(); c.arc(x, -32, 13, 0, 2 * pi); c.set_source_rgba(*hexc("#D8DCE3")); c.fill()

def boat(c, T=0.0):
    """little blue toy boat with a white sail, 240 wide"""
    c.new_path(); c.move_to(0, -54); c.line_to(0, -200); c.set_source_rgba(*hexc("#8A5A2E")); c.set_line_width(9); c.stroke()
    c.new_path(); c.move_to(8, -196); c.line_to(8, -70); c.line_to(98, -70); c.close_path(); fs(c, "#FFFFFF", "#7A8A9A", lw=5)
    c.new_path(); c.move_to(-6, -186); c.line_to(-6, -76); c.line_to(-70, -76); c.close_path(); fs(c, "#FFF3C4", "#9A8A5A", lw=4)
    c.new_path(); c.move_to(0, -200); c.line_to(36, -190); c.line_to(0, -180); c.close_path(); c.set_source_rgba(*hexc("#F2545B")); c.fill()
    c.new_path(); c.move_to(-120, -60); c.line_to(120, -60); c.line_to(80, 0); c.line_to(-80, 0); c.close_path(); fs(c, "#4FA3E0", "#24507A", lw=6)
    c.new_path(); c.rectangle(-104, -40, 196, 10); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    for x in (-50, 0, 50):
        c.new_path(); c.arc(x, -22, 7, 0, 2 * pi); c.set_source_rgba(*hexc("#FFFFFF")); c.fill()

def cube(c, T=0.0, col="#F2545B"):
    """toy block, 84 wide"""
    rrect(c, -42, -84, 84, 84, 14); fs(c, col, "#4A3B35", lw=4)
    star(c, 0, -42, 20); c.set_source_rgba(1, 1, 1, 0.85); c.fill()

def drum(c, T=0.0):
    """little red toy drum with two sticks, 150 wide"""
    rrect(c, -72, -110, 144, 110, 18); fs(c, "#E0483F", "#8A2A30", lw=5)
    c.new_path()
    for i in range(7):
        x = -72 + i * 24; c.line_to(x, -96 if i % 2 == 0 else -18)
    c.set_source_rgba(*hexc("#FFD45A")); c.set_line_width(7); c.stroke()
    ellipse(c, 0, -110, 72, 20); fs(c, "#FFF6E0", "#8A2A30", lw=5)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 30, -130); c.rotate(sx * 0.7)
        c.new_path(); c.move_to(0, 0); c.line_to(0, -80); c.set_source_rgba(*hexc("#C98B55")); c.set_line_width(9); c.stroke()
        c.new_path(); c.arc(0, -84, 11, 0, 2 * pi); c.set_source_rgba(*hexc("#F7D046")); c.fill()
        c.restore()

def leaves(c, T=0.0):
    """soft pile of green leaves, 240 wide"""
    cols = ("#7CCB6C", "#5FB35A", "#9AD98A", "#6CC07A")
    for i, (x, y, a) in enumerate(((-80, -20, 0.4), (70, -22, -0.5), (-30, -40, 0.1), (30, -38, -0.2),
                                   (-100, -8, 0.9), (100, -10, -0.9), (0, -55, 0.0), (-50, -6, 0.6), (50, -8, -0.6))):
        ellipse(c, x, y, 50, 22, a + 0.05 * math.sin(T * 2 + i)); fs(c, cols[i % 4], "#2E7A35", lw=3)

def pool(c, T=0.0):
    """little round paddling pool, 360 wide"""
    ellipse(c, 0, 0, 185, 50); fs(c, "#FF9EB5", "#B84A6A", lw=6)
    ellipse(c, 0, -18, 160, 36); c.set_source_rgba(*hexc("#8FD3F7")); c.fill()
    for i in range(3):
        ellipse(c, -60 + i * 60 + 10 * math.sin(T * 2 + i), -18, 26, 5); c.set_source_rgba(1, 1, 1, 0.6); c.fill()

# icons centered at 0,0 for round cards
def ic_basket(c, T=0.0): draw_at(c, 0, 75, basket, 0.62)
def ic_chest(c, T=0.0): draw_at(c, 0, 72, lambda cc: toy_chest(cc, T), 0.6)
def ic_sand(c, T=0.0): draw_at(c, 0, 50, sandbox, 0.55)
def ic_ball(c, T=0.0): ball(c, 0, 0, 62, 0.4)
def ic_teddy(c, T=0.0): draw_at(c, 0, 92, lambda cc: teddy(cc, T), 0.66)
def ic_bucket(c, T=0.0):
    draw_at(c, -26, 64, bucket, 1.0); draw_at(c, 52, 64, spade, 0.85, rot=0.3)
def ic_pick(c, T=0.0):
    draw_at(c, 0, 40, lambda cc: cube(cc, T, "#4FA3E0"), 1.1)
    arrow(c, pi, "#FFFFFF", 0.55)
def ic_home(c, T=0.0): draw_at(c, 0, 62, lambda cc: toy_chest(cc, T, lid=0.6), 0.55)

# ---------------- the backyard ----------------
FLOWERS2 = [(int(x), int(y), i) for i, (x, y) in enumerate(zip(np.random.default_rng(11).uniform(20, 1060, 16),
                                                                   np.random.default_rng(12).uniform(1600, 1890, 16)))]
def backyard(ctx, T, eve=0.0):
    g = cairo.LinearGradient(0, 0, 0, FENCE)
    g.add_color_stop_rgb(0, *hexc(mix_hex("#9FD3F5", "#B9A6E8", eve))[:3])
    g.add_color_stop_rgb(1, *hexc(mix_hex("#FFF0D2", "#FFC79A", eve))[:3])
    ctx.set_source(g); ctx.paint()
    sy = 560 + 330 * eve
    for r, a in ((190, 0.12), (140, 0.2)):
        ctx.new_path(); ctx.arc(860, sy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(860, sy, 90, 0, 2 * pi); ctx.set_source_rgba(*hexc(mix_hex("#FFD95A", "#FF9F5A", eve))); ctx.fill()
    for x0, y, s, sp in ((120, 720, 0.9, 7), (640, 820, 0.7, 5), (380, 640, 0.6, 6)):
        x = (x0 + T * sp) % 1400 - 160
        ctx.set_source_rgba(1, 1, 1, 0.9 - 0.25 * eve)
        for dx, dy, r in ((0, 0, 50), (50, -22, 60), (105, 0, 50), (50, 14, 50)):
            ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # tree on the left, behind Matt
    rrect(ctx, 50, 760, 64, 440, 26); fs(ctx, "#9A6A3E", "#6A4524", lw=5)
    for (cx, cy, r, col) in ((40, 700, 120, "#5FB35A"), (150, 660, 110, "#6CC07A"), (80, 590, 110, "#7CCB6C"), (-20, 610, 90, "#6CC07A")):
        ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    for (ax, ay) in ((120, 640), (40, 690), (160, 720)):
        ctx.new_path(); ctx.arc(ax, ay, 14, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F2545B")); ctx.fill()
    # white picket fence
    ctx.new_path(); ctx.rectangle(0, 1000, W, 24); ctx.set_source_rgba(*hexc("#EFE3D2")); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1110, W, 24); ctx.set_source_rgba(*hexc("#EFE3D2")); ctx.fill()
    for x in range(-10, W + 40, 74):
        ctx.new_path(); ctx.move_to(x + 6, FENCE); ctx.line_to(x + 6, 960); ctx.line_to(x + 31, 930); ctx.line_to(x + 56, 960)
        ctx.line_to(x + 56, FENCE); ctx.close_path(); fs(ctx, "#FFF9F0", "#C9B8A0", lw=4)
    # flowers by the fence
    for i in range(12):
        x = 40 + i * 92 + (i % 3) * 12; y = 1150 + (i % 2) * 18
        c = ("#FFB3C6", "#FFF3A0", "#C9B6FF")[i % 3]
        ctx.new_path(); ctx.move_to(x, y + 40); ctx.line_to(x, y); ctx.set_source_rgba(*hexc("#4E9A4E")); ctx.set_line_width(5); ctx.stroke()
        for k in range(5):
            a = k * 2 * pi / 5 + 0.2 * math.sin(T + i)
            ctx.new_path(); ctx.arc(x + 13 * math.cos(a), y + 13 * math.sin(a), 11, 0, 2 * pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.new_path(); ctx.arc(x, y, 8, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
    # grass
    g2 = cairo.LinearGradient(0, FENCE, 0, H)
    g2.add_color_stop_rgb(0, *hexc(mix_hex("#9BD88A", "#8CC08A", eve))[:3]); g2.add_color_stop_rgb(1, *hexc(mix_hex("#6FC06A", "#5FA06A", eve))[:3])
    ctx.new_path(); ctx.rectangle(0, FENCE + 10, W, H - FENCE); ctx.set_source(g2); ctx.fill()
    for j in range(5):
        y = FENCE + 40 + j * 150
        ctx.new_path(); ctx.move_to(0, y); ctx.curve_to(300, y - 20, 700, y + 20, W, y - 6)
        ctx.set_source_rgba(1, 1, 1, 0.08); ctx.set_line_width(40); ctx.stroke()
    for x, y, i in FLOWERS2:
        for k in range(3):
            ctx.new_path(); ctx.move_to(x + (k - 1) * 10, y); ctx.line_to(x + (k - 1) * 16 + 3 * math.sin(T + i), y - 26)
            ctx.set_source_rgba(*hexc("#4E9A4E", 0.7)); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def homes_row(ctx, T, ks, y=930, lit=(0, 0, 0), labels=True):
    """the three homes as round cards: basket, toy chest, sandbox"""
    icons = (ic_basket, ic_chest, ic_sand); cols = (ORNG, BLUE, GOLD); xs = (300, 540, 780)
    for i in range(3):
        if ks[i] <= 0: continue
        glow(ctx, xs[i], y, 150, 0.6 * lit[i], T, "#FFF2B8")
        pop(ctx, xs[i], y, ks[i], 0.72 * (1 + 0.06 * lit[i]), lambda c, i=i: icon_card(c, icons[i], cols[i], T, lit=lit[i]))
        if labels: label_tag(ctx, xs[i], y + 150, TXT["homes"][i], cols[i], ks[i], maxw=210, size=38)

def choice(ctx, T, t, k, a, b, ia, ib, ca, cb, lit_a=0.0, lit_b=0.0, y=960):
    """two choice cards left and right"""
    for x, ic, cl, lab, lit in ((330, ia, ca, a, lit_a), (750, ib, cb, b, lit_b)):
        glow(ctx, x, y, 170, 0.6 * lit, T, "#FFF2B8")
        pop(ctx, x, y, k, 0.8 * (1 + 0.07 * lit), lambda c, ic=ic, cl=cl, lit=lit: icon_card(c, ic, cl, T, lit=lit))
        label_tag(ctx, x, y + 150, lab, cl, k, maxw=220, size=40)

def num_dot(c, s, col):
    c.new_path(); c.arc(0, 0, 62, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(6); c.stroke()
    text(c, s, 0, 26, 76, "#FFFFFF")

def chant_hop(t, ms, amp=14):
    return amp * beat(t, ms, 0.5)

# ---------------- scenes ----------------
CH = (560, 1470)     # toy chest spot when it stands on the grass
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: the big blue toy chest pops open and toys bounce out
        s1 = L[1]["start"]; s2 = L[2]["start"]
        backyard(ctx, T)
        ck = kfrom(t, 0.0, 0.5)
        lid = ease(seq(t, 0.5, 0.5))
        glow(ctx, 540, 1250, 360, 0.9 * kfrom(t, 0.5, 0.4), T, "#FFF2B8")
        pop(ctx, 540, 1480, ck, 1.35, lambda c: toy_chest(c, T, lid))
        burst(ctx, 540, 1200, seq(t, 0.6, 0.6), "#FFD45A", 200)
        toys = ((lambda c: ball(c, 0, -50, 50, T), (430, 1050), 0.7),
                (lambda c: teddy(c, T), (560, 1000), 0.85),
                (lambda c: cube(c, T, "#6CC56C"), (680, 1080), 0.8),
                (lambda c: boat(c, T), (760, 950), 1.0))
        for i, (f, (tx, ty), d) in enumerate(toys):
            p = seq(t, 0.7 + i * 0.18, d)
            if p <= 0: continue
            e = ease_out(p)
            x = lerp(540, tx, e); y = lerp(1300, ty, e) - 160 * math.sin(pi * min(1, p * 1.0)) * (1 - e) + 8 * math.sin(T * 3 + i) * e
            draw_at(ctx, x, y, f, 0.5 + 0.35 * e)
        if t > 0.7: sparkles(ctx, T, T0 + 0.7, 540, 1050, 300, n=8, life=1.8)
        title(ctx, TXT["title"], t, BLUE)
        pills(ctx, t, [(TXT["hook"], PURP, 0.15, s2 - 0.05), (TXT["go_out"], GREEN, s2, dur + 1)], y=650)
        mattw(ctx, T, t, mo, wave_on=1.0 - ramp(t, s1 + 0.6, s1 + 1.1), hop=hop_at(t, s2 + 0.2, 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 0.8, 14, 1.2) + hop_at(t, s2 + 0.3, 10, 1.0), wave=bwave(T) if t < 3.0 else None)
    elif s == 2:
        # the messy backyard; Bunny misses her blue boat
        s1 = L[1]["start"]; s2 = L[2]["start"]
        backyard(ctx, T)
        titles(ctx, t, [(TXT["yard_t"], GREEN, 0.0)])
        pills(ctx, t, [(TXT["played"], ORNG, 0.3, s1 - 0.05), (TXT["everywhere"], RED, s1, s2 - 0.05),
                       (TXT["boat_q"], BLUE, s2, dur + 1)], y=650)
        k = kfrom(t, s1 - 0.3, 0.5)
        mess = ((lambda c: truck(c, T), 540, 1340, 1.05, 0.0), (lambda c: ball(c, 0, -45, 45, 0.5), 740, 1250, 1.3, 0.0),
                (lambda c: cube(c, T, "#F2545B"), 400, 1580, 1.2, 0.2), (lambda c: cube(c, T, "#4FA3E0"), 520, 1620, 1.2, -0.3),
                (lambda c: cube(c, T, "#F7D046"), 640, 1585, 1.2, 0.1), (lambda c: teddy(c, T), 770, 1640, 0.75, 0.0),
                (lambda c: bucket(c, T), 380, 1300, 1.2, 0.3), (lambda c: spade(c, T), 680, 1450, 1.1, -1.2))
        for i, (f, x, y, sc_, r) in enumerate(mess):
            kk = kfrom(t, s1 - 0.3 + i * 0.12, 0.4)
            if kk > 0: draw_at(ctx, x, y - 30 * (1 - kk), f, sc_ * (0.6 + 0.4 * kk), kk, rot=r)
        if k > 0 and t < s2 + 0.2: sparkles(ctx, T, T0 + s1, 540, 1400, 260, n=8, life=1.8)
        # thought bubble with the boat and a question mark
        tk = kfrom(t, s2 + 0.3, 0.5)
        if tk > 0:
            def tb(c):
                for (x, y, r) in ((70, 150, 16), (40, 110, 24)):
                    c.new_path(); c.arc(x, y, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
                c.new_path(); c.arc(0, 0, 105, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
                c.set_source_rgba(*hexc(BLUE)); c.set_line_width(7); c.stroke()
                draw_at(c, -10, 60, lambda cc: boat(cc, T), 0.55)
                text(c, "?", 70, 0, 70, BLUE)
            pop(ctx, 830, 960 + 6 * math.sin(T * 2), tk, 1.0, tb)
        mattw(ctx, T, t, mo, look=0.6, hop=hop_at(t, 0.3, 10, 1.0), left=0.25 + 0.5 * ramp(t, s1, s1 + 0.3), right=0.25 + 0.5 * ramp(t, s1, s1 + 0.3))
        bunny_t(ctx, T, hop=hop_at(t, 0.3, 12, 1.0), wave=1.4 + 0.2 * math.sin(T * 3) if t > s2 + 0.3 else None)
    elif s == 3:
        # Matt's idea; every toy has a home
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        backyard(ctx, T)
        titles(ctx, t, [(TXT["idea_t"], BLUE, 0.0)])
        pills(ctx, t, [(TXT["worry"], TEAL, 0.3, m0[1] - 0.05), (TXT["together"], GREEN, m0[1], m0[2] - 0.05),
                       (TXT["find"], BLUE, m0[2], s1 - 0.05), (TXT["home"], PURP, s1, dur + 1)], y=650)
        ik = kfrom(t, 0.3, 0.4) * (1 - ramp(t, s1 - 0.4, s1))
        if ik > 0:
            def bulb(c):
                c.new_path(); c.arc(0, 0, 70, 0, 2 * pi); c.set_source_rgba(*hexc("#FFE066")); c.fill_preserve()
                c.set_source_rgba(*hexc("#B5861A")); c.set_line_width(6); c.stroke()
                rrect(c, -26, 60, 52, 34, 8); fs(c, "#B9C2CC", "#6A727C", lw=4)
            glow(ctx, 330, 900, 150, ik, T, "#FFF2B8")
            pop(ctx, 330, 900, ik, 1.0 + 0.05 * math.sin(T * 4), bulb)
            floating_hearts(ctx, T, T0 + m0[2], 600, 1150, n=4, life=2.4)
        lit = tuple(beat(t, [m1[i + 1] + 0.1], 1.2) for i in range(3))
        homes_row(ctx, T, [kfrom(t, m1[i + 1] - 0.15, 0.45) for i in range(3)], y=920, lit=lit)
        mattw(ctx, T, t, mo, look=0.6, left=0.25 + 2.3 * ramp(t, 0.2, 0.5) * (1 - ramp(t, m0[1], m0[1] + 0.3)),
              right=0.25 + 1.6 * ramp(t, m0[1], m0[1] + 0.3) * (1 - ramp(t, s1, s1 + 0.3)), hop=hop_at(t, m0[1], 12, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[2], 14, 1.2) + chant_hop(t, m1[1:4], 10), wave=bwave(T) if m0[2] < t < s1 else None)
    elif s == 4:
        # the red ball bounces; where does it go?
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        backyard(ctx, T)
        titles(ctx, t, [(TXT["ball_t"], RED, 0.0)])
        pills(ctx, t, [(TXT["ball"], RED, 0.3, m0[1] - 0.05), (TXT["bounce"], ORNG, m0[1], s1 - 0.05),
                       (TXT["where_ball"], PURP, s1, m1[3] - 0.05), (TXT["yourturn"], YT, m1[3], dur + 1)], y=650)
        hb = beat(t, m0[1:3], 0.6)
        by = 1430 - 180 * hb
        bk = kfrom(t, 0.2, 0.5)
        ctx.new_path(); ellipse(ctx, 540, 1440, 70 * (1 - 0.3 * hb), 12); ctx.set_source_rgba(0, 0, 0, 0.12 * bk); ctx.fill()
        sball = 1.0 - 0.45 * ramp(t, s1 - 0.3, s1 + 0.3)
        ybx = lerp(by, 1250, ramp(t, s1 - 0.3, s1 + 0.3))
        pop(ctx, 540, ybx - 95 * sball, bk, sball, lambda c: ball(c, 0, 0, 95, T * 2))
        ck = kfrom(t, m1[1] - 0.2, 0.45)
        choice(ctx, T, t, ck, TXT["basket"], TXT["sandbox"], ic_basket, ic_sand, ORNG, GOLD,
               beat(t, [m1[1] + 0.1], 1.0), beat(t, [m1[2] + 0.1], 1.0), y=940)
        q_cue(ctx, 540, 960, kfrom(t, m1[3] - 0.1, 0.45), T)
        mattw(ctx, T, t, mo, look=0.6, hop=hop_at(t, 0.3, 10, 1.0) + chant_hop(t, m0[1:3], 8))
        bunny_t(ctx, T, hop=hop_at(t, 0.3, 12, 1.0) + chant_hop(t, m0[1:3], 12))
    elif s == 5:
        # in the basket! then three blocks into the toy chest
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        backyard(ctx, T)
        titles(ctx, t, [(TXT["ball_t"], RED, 0.0), (TXT["blocks"], BLUE, s2)])
        pills(ctx, t, [(TXT["letssee"], PURP, 0.3, m0[1] - 0.05), (TXT["in_basket"], ORNG, m0[1], s1 - 0.05),
                       (TXT["in_bin"], GREEN, s1, s2 - 0.05), (TXT["blocks"], BLUE, s2, dur + 1)], y=650)
        BK = (430, 1470); CK = (700, 1480)
        ck = kfrom(t, m0[1] - 0.2, 0.45)
        cardk = kfrom(t, 0.1, 0.4) * (1 - ramp(t, m0[1] - 0.2, m0[1] + 0.2))
        choice(ctx, T, t, cardk, TXT["basket"], TXT["sandbox"], ic_basket, ic_sand, ORNG, GOLD, beat(t, [m0[1] + 0.1], 1.0), 0.0, y=940)
        # ball bounces on Matt's beats, then lands in the basket
        pin = seq(t, m1[2] - 0.2, 0.6)
        def b_in(c):
            if pin >= 1: ball(c, 0, -150, 52, 0.3)
        blk_cols = ("#F2545B", "#F7D046", "#6CC56C")
        def c_in(c):
            for i in range(3):
                if t > m2[i + 1] + 0.3: draw_at(c, -60 + i * 60, -150 - (i % 2) * 20, lambda cc, i=i: cube(cc, T, blk_cols[i]), 0.85)
        pop(ctx, BK[0], BK[1], ck, 1.15, lambda c: basket(c, T, b_in))
        lid = ramp(t, s2 - 0.3, s2 + 0.2)
        pop(ctx, CK[0], CK[1], kfrom(t, s2 - 0.4, 0.45), 0.85, lambda c: toy_chest(c, T, lid, c_in))
        if pin < 1 and t > s1 - 0.3:
            hb = beat(t, m1[0:2], 0.5)
            pop(ctx, 470, 1250 - 120 * hb, 1.0, 1.0, lambda c: ball(c, 0, 0, 52, T * 2), 1.0 if pin <= 0 else 0.0)
        fly(ctx, t, m1[2] - 0.2, 0.6, (470, 1250), (BK[0], BK[1] - 172), lambda c: ball(c, 0, 0, 52, T * 2), 1.0, 1.0, 120)
        burst(ctx, BK[0], BK[1] - 170, seq(t, m1[2] + 0.4, 0.6), "#FFD45A", 90)
        for i in range(3):
            fly(ctx, t, m2[i + 1] - 0.3, 0.6, (420 + i * 90, 1590), (CK[0] - 51 + i * 51, CK[1] - 130),
                lambda c, i=i: cube(c, T, blk_cols[i]), 0.9, 0.72, 200)
            if t > m2[i + 1] + 0.3:
                pop(ctx, 430 + i * 110, 900, kfrom(t, m2[i + 1] - 0.1, 0.4), 1.0, lambda c, i=i: num_dot(c, TXT["count"][i], blk_cols[i]))
            elif t <= m2[i + 1] - 0.3 and t > s2 - 0.4:
                draw_at(ctx, 420 + i * 90, 1590, lambda cc, i=i: cube(cc, T, blk_cols[i]), 0.9, kfrom(t, s2 - 0.4, 0.4))
        mattw(ctx, T, t, mo, look=0.6, right=0.25 + 1.2 * ramp(t, s1, s1 + 0.3) * (1 - ramp(t, s2, s2 + 0.3)),
              hop=hop_at(t, m0[1], 12, 1.0) + chant_hop(t, m2[1:4], 8))
        bunny_t(ctx, T, hop=hop_at(t, m1[2] + 0.4, 14, 1.2) + chant_hop(t, m2[1:4], 12), wave=bwave(T) if m1[2] + 0.4 < t < s2 else None)
    elif s == 6:
        # Bunny carries the bucket and the spade to the sandbox
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        backyard(ctx, T)
        titles(ctx, t, [(TXT["bucket_t"], GOLD, 0.0)])
        pills(ctx, t, [(TXT["bucket"], PINK, 0.3, s1 - 0.05), (TXT["in_sand"], GOLD, s1, m1[1] - 0.05),
                       (TXT["pat"], ORNG, m1[1], s2 - 0.05), (TXT["helping"], GREEN, s2, dur + 1)], y=650)
        SB = (540, 1470)
        pin = seq(t, s1 - 0.1, 0.8)
        def sb_in(c):
            if pin >= 1:
                draw_at(c, -60, -70, bucket, 1.0); draw_at(c, 60, -60, spade, 0.95, rot=0.35)
        pop(ctx, SB[0], SB[1], kfrom(t, 0.1, 0.5), 1.4, lambda c: sandbox(c, T, sb_in))
        if pin <= 0:
            lift = ramp(t, 0.8, 1.4)
            draw_at(ctx, 790, 1380 - 60 * lift + 6 * math.sin(T * 5) * lift, bucket, 1.0, kfrom(t, 0.2, 0.4))
            draw_at(ctx, 720, 1390 - 60 * lift + 6 * math.sin(T * 5 + 1) * lift, spade, 0.95, kfrom(t, 0.2, 0.4), rot=-0.3)
        fly(ctx, t, s1 - 0.1, 0.8, (790, 1320), (SB[0] - 84, SB[1] - 98), bucket, 1.0, 1.4, 160)
        fly(ctx, t, s1 - 0.1, 0.8, (720, 1330), (SB[0] + 84, SB[1] - 84), spade, 0.95, 1.33, 180)
        pats = m1[1:3]
        for i, m in enumerate(pats):
            b = beat(t, [m + 0.1], 0.7)
            if b > 0:
                for k in range(5):
                    a = -pi / 2 + (k - 2) * 0.45
                    ctx.new_path(); ctx.arc(SB[0] + (i * 2 - 1) * 70 + 50 * math.cos(a) * (1 + b * 0.4), SB[1] - 120 + 50 * math.sin(a) * (1 + b * 0.4), 7, 0, 2 * pi)
                    ctx.set_source_rgba(*hexc("#E3C56E", b)); ctx.fill()
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 1300, 230, n=8, life=2.0)
        floating_hearts(ctx, T, T0 + s2 + 0.2, 820, 1150, n=4, life=2.4)
        mattw(ctx, T, t, mo, look=0.7, left=0.25 + 2.2 * ramp(t, s2, s2 + 0.3), right=0.25 + 2.2 * ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 12, 1.2))
        bunny_t(ctx, T, hop=hop_at(t, 0.7, 10, 0.8) + chant_hop(t, pats, 12) + hop_at(t, s2 + 0.3, 12, 1.0),
                wave=bwave(T) if t > s2 + 0.3 else None)
    elif s == 7:
        # here is Teddy; where does Teddy go?
        s1 = L[1]["start"]; m1 = marks(sc, 1)
        backyard(ctx, T)
        titles(ctx, t, [(TXT["teddy_t"], ORNG, 0.0)])
        pills(ctx, t, [(TXT["teddy"], ORNG, 0.3, s1 - 0.05), (TXT["where_teddy"], PURP, s1, m1[3] - 0.05),
                       (TXT["yourturn"], YT, m1[3], dur + 1)], y=650)
        st = 1.25 - 0.55 * ramp(t, s1 - 0.3, s1 + 0.3)
        ty = lerp(1500, 1330, ramp(t, s1 - 0.3, s1 + 0.3))
        glow(ctx, 540, 1350, 230, 0.6 * kfrom(t, 0.3, 0.5) * (1 - ramp(t, s1 - 0.3, s1)), T, "#FFE3C4")
        pop(ctx, 540, ty, kfrom(t, 0.2, 0.5), st, lambda c: teddy(c, T))
        floating_hearts(ctx, T, T0 + 0.8, 540, 1150, n=3, life=2.2)
        choice(ctx, T, t, kfrom(t, m1[1] - 0.2, 0.45), TXT["chest"], TXT["basket"], ic_chest, ic_basket, BLUE, ORNG,
               beat(t, [m1[1] + 0.1], 1.0), beat(t, [m1[2] + 0.1], 1.0), y=940)
        q_cue(ctx, 540, 960, kfrom(t, m1[3] - 0.1, 0.45), T)
        mattw(ctx, T, t, mo, look=0.6, hop=hop_at(t, 0.3, 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 0.5, 12, 1.0))
    elif s == 8:
        # in the toy chest! night-night, Teddy. Then Matt lifts the big yellow truck
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
        backyard(ctx, T)
        titles(ctx, t, [(TXT["teddy_t"], ORNG, 0.0), (TXT["truck"], GOLD, s2)])
        pills(ctx, t, [(TXT["letssee"], PURP, 0.3, m0[1] - 0.05), (TXT["in_chest"], BLUE, m0[1], s1 - 0.05),
                       (TXT["night"], PURP, s1, s2 - 0.05), (TXT["truck"], GOLD, s2, m2[1] - 0.05), (TXT["lifts"], TEAL, m2[1], dur + 1)], y=650)
        CK = (720, 1480); TR = (470, 1500)
        cardk = kfrom(t, 0.1, 0.4) * (1 - ramp(t, m0[1] - 0.2, m0[1] + 0.2))
        choice(ctx, T, t, cardk, TXT["chest"], TXT["basket"], ic_chest, ic_basket, BLUE, ORNG, beat(t, [m0[1] + 0.1], 1.0), 0.0, y=940)
        pin = seq(t, m0[1] + 0.1, 0.8)
        lid = ramp(t, m0[1] - 0.3, m0[1]) * (1 - ramp(t, s1 + 1.0, s1 + 1.5))
        def c_in(c):
            if pin >= 1 and lid > 0.2: draw_at(c, 0, -110, lambda cc: teddy(cc, T), 0.5)
        pop(ctx, CK[0], CK[1], kfrom(t, m0[1] - 0.3, 0.45), 0.85, lambda c: toy_chest(c, T, lid, c_in))
        if pin <= 0 and t > m0[1] - 0.3:
            draw_at(ctx, 560, 1330, lambda c: teddy(c, T), 0.6)
        fly(ctx, t, m0[1] + 0.1, 0.8, (560, 1330), (CK[0], CK[1] - 190), lambda c: teddy(c, T), 0.6, 0.5, 160)
        if s1 < t < s1 + 2.0:
            for i in range(3):
                tt = t - s1 - i * 0.4
                if 0 < tt < 1.6:
                    text(ctx, "z", CK[0] + 60 + i * 30 + tt * 20, CK[1] - 220 - tt * 70, 50 + i * 8, PURP)
        # the truck: appears, then lifts to show a little pile of leaves
        trk = kfrom(t, s2 - 0.3, 0.45)
        lift = ease(seq(t, m2[1] + 0.3, 1.0))
        if trk > 0:
            draw_at(ctx, TR[0] + 10, TR[1] - 4, leaves, 0.95, trk * ramp(t, m2[1], m2[1] + 0.3))
            if t > m2[1] + 0.5:
                draw_at(ctx, TR[0] + 30, TR[1] - 44 - 20 * lift, lambda c: boat(c, T), 0.32, 0.9 * ramp(t, m2[1] + 0.8, m2[1] + 1.3), rot=-0.3)
                draw_at(ctx, TR[0] + 10, TR[1] - 4, leaves, 0.95, 0.85)
            pop(ctx, TR[0] - 60 * lift, TR[1] - 260 * lift, trk, 1.0, lambda c: truck(c, T))
        mattw(ctx, T, t, mo, look=0.7, left=0.25 + 1.6 * ramp(t, m2[1], m2[1] + 0.4), right=0.25 + 0.6 * ramp(t, m2[1], m2[1] + 0.4),
              hop=hop_at(t, m0[1], 12, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[1] + 0.8, 12, 1.0))
    elif s == 9:
        # something blue... Bunny's little boat!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        backyard(ctx, T)
        titles(ctx, t, [(TXT["found_t"], BLUE, 0.0)])
        pills(ctx, t, [(TXT["found_t"], BLUE, 0.3, m0[1] - 0.05), (TXT["blue"], BLUE, m0[1], s1 - 0.05),
                       (TXT["boat"], BLUE, s1, m1[1] - 0.05), (TXT["hooray"], ORNG, m1[1], s2 - 0.05), (TXT["helped"], GREEN, s2, dur + 1)], y=650)
        up = ease_out(seq(t, s1 - 0.2, 0.8))
        glow(ctx, 540, 1250, 320, 0.9 * kfrom(t, m0[1] - 0.2, 0.5), T, "#DDEBFF")
        draw_at(ctx, 480, 1496, leaves, 0.95, 1 - ramp(t, s1, s1 + 0.6))
        bx = lerp(500, 540, up); by = lerp(1456, 1330, up)
        draw_at(ctx, bx, by + 6 * math.sin(T * 3) * up, lambda c: boat(c, T), lerp(0.32, 1.6, up), 1.0, rot=-0.3 * (1 - up) + 0.06 * math.sin(T * 2) * up)
        if t < s1:
            draw_at(ctx, 480, 1496, leaves, 0.95, 0.8 * (1 - ramp(t, m0[1], m0[1] + 0.6)))
        burst(ctx, 540, 1200, seq(t, m1[1], 0.7), "#FFD45A", 220)
        if t > m1[1]: sparkles(ctx, T, T0 + m1[1], 540, 1150, 300, n=10, life=2.0)
        floating_hearts(ctx, T, T0 + m1[1] + 0.2, 800, 1150, n=5, life=2.6)
        cheer = ramp(t, m1[1] - 0.2, m1[1] + 0.2)
        mattw(ctx, T, t, mo, look=0.6, left=0.25 + 2.3 * cheer, right=0.25 + 2.3 * cheer, hop=hop_at(t, m1[1], 14, 1.6))
        bunny_t(ctx, T, hop=hop_at(t, s1, 16, 2.2) + hop_at(t, s2 + 0.5, 10, 1.0), wave=bwave(T) if t > s1 else None)
    elif s == 10:
        # your turn: pick it up, put it home, clap
        m0 = marks(sc, 0); s1 = L[1]["start"]
        backyard(ctx, T)
        titles(ctx, t, [(TXT["you_t"], YT, 0.0)])
        pills(ctx, t, [(TXT["you_too"], YT, 0.3, m0[1] - 0.05), (TXT["pick"], BLUE, m0[1], m0[2] - 0.05),
                       (TXT["put"], PURP, m0[2], m0[3] - 0.05), (TXT["clap"], ORNG, m0[3], s1 - 0.05), (TXT["great"], GREEN, s1, dur + 1)], y=650)
        a1 = kfrom(t, m0[1] - 0.1, 0.4) * (1 - ramp(t, m0[2] - 0.3, m0[2]))
        a2 = kfrom(t, m0[2] - 0.1, 0.4) * (1 - ramp(t, m0[3] - 0.3, m0[3]))
        a3 = kfrom(t, m0[3] - 0.1, 0.4) * (1 - ramp(t, s1 + 0.3, s1 + 0.7))
        ctx.save(); ctx.translate(540, 1000); ctx.scale(1.45, 1.45)
        act_cue(ctx, 0, 0, a1, T, lambda c: ic_pick(c, T), BLUE)
        act_cue(ctx, 0, 0, a2, T, lambda c: ic_home(c, T), PURP)
        act_cue(ctx, 0, 0, a3, T, lambda c: hands(c, abs(math.sin(T * 5))), "#FFC94D")
        ctx.restore()
        if t > s1: sparkles(ctx, T, T0 + s1, 540, 1000, 260, n=10, life=2.0)
        pick = ramp(t, m0[1], m0[1] + 0.4) * (1 - ramp(t, m0[2], m0[2] + 0.3))
        put = ramp(t, m0[2], m0[2] + 0.4) * (1 - ramp(t, m0[3], m0[3] + 0.3))
        clap = ramp(t, m0[3], m0[3] + 0.3)
        mattw(ctx, T, t, mo, look=0.5, left=0.25 + 1.4 * pick + 0.9 * put + 2.3 * clap, right=0.25 + 1.4 * pick + 0.9 * put + 2.3 * clap,
              hop=hop_at(t, m0[3], 14, 2.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[3], 14, 2.0) + 6 * beat(t, m0[1:3], 0.6), wave=bwave(T) if t > m0[3] else None)
    elif s == 11:
        # game: one toy is not home yet (the little red drum by the flowers)
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        backyard(ctx, T)
        titles(ctx, t, [(TXT["game_t"], ORNG, 0.0)])
        pills(ctx, t, [(TXT["closely"], PURP, 0.3, m0[1] - 0.05), (TXT["not_home"], ORNG, m0[1], s1 - 0.05),
                       (TXT["can_find"], PURP, s1, m1[1] - 0.05), (TXT["yourturn"], YT, m1[1], dur + 1)], y=650)
        def b_in(c): ball(c, 0, -150, 52, 0.3)
        def c_in(c): draw_at(c, 0, -110, lambda cc: teddy(cc, T), 0.5)
        def s_in(c): draw_at(c, -60, -70, bucket, 1.0); draw_at(c, 60, -60, spade, 0.95, rot=0.35)
        draw_at(ctx, 420, 1500, lambda c: basket(c, T, b_in), 0.8)
        draw_at(ctx, 690, 1505, lambda c: toy_chest(c, T, 0.0), 0.72)
        draw_at(ctx, 560, 1330, lambda c: sandbox(c, T, s_in), 0.75)
        draw_at(ctx, 840, 1250, drum, 0.6)
        # a soft magnifier glides around while children look
        mk = kfrom(t, m0[0] + 0.2, 0.4) * (1 - ramp(t, m1[1] - 0.3, m1[1]))
        if mk > 0:
            a = (t - 0.2) * 0.9
            mx, my = 560 + 230 * math.cos(a), 1080 + 90 * math.sin(a * 1.3)
            def mag(c):
                c.new_path(); c.arc(0, 0, 70, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.25); c.fill_preserve()
                c.set_source_rgba(*hexc(PURP)); c.set_line_width(14); c.stroke()
                c.new_path(); c.move_to(50, 50); c.line_to(110, 110); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(22); c.stroke()
            pop(ctx, mx, my, mk, 0.9, mag)
        q_cue(ctx, 540, 900, kfrom(t, m1[1] - 0.1, 0.45), T)
        mattw(ctx, T, t, mo, look=0.6, hop=hop_at(t, 0.3, 10, 1.0), right=0.25 + 0.6 * ramp(t, m0[1], m0[1] + 0.3))
        bunny_t(ctx, T, x=960, hop=hop_at(t, 0.3, 12, 1.0))
    elif s == 12:
        # the little red drum! into the toy chest; all tidy
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        backyard(ctx, T)
        titles(ctx, t, [(TXT["game_t"], ORNG, 0.0), (TXT["done"], GREEN, s2)])
        pills(ctx, t, [(TXT["letssee"], PURP, 0.3, m0[1] - 0.05), (TXT["drum"], RED, m0[1], s1 - 0.05),
                       (TXT["into"], BLUE, s1, m1[1] - 0.05), (TXT["done"], GREEN, m1[1], s2 - 0.05), (TXT["tidy"], GREEN, s2, dur + 1)], y=650)
        def b_in(c): ball(c, 0, -150, 52, 0.3)
        pin = seq(t, s1 + 0.2, 0.8)
        lid = ramp(t, s1 - 0.2, s1 + 0.2) * (1 - ramp(t, m1[1], m1[1] + 0.4))
        def c_in(c):
            draw_at(c, -50, -110, lambda cc: teddy(cc, T), 0.5)
            if pin >= 1: draw_at(c, 60, -130, drum, 0.6)
        def s_in(c): draw_at(c, -60, -70, bucket, 1.0); draw_at(c, 60, -60, spade, 0.95, rot=0.35)
        draw_at(ctx, 420, 1500, lambda c: basket(c, T, b_in), 0.8)
        draw_at(ctx, 560, 1330, lambda c: sandbox(c, T, s_in), 0.75)
        draw_at(ctx, 690, 1505, lambda c: toy_chest(c, T, lid, c_in), 0.72)
        dk = beat(t, [m0[1] + 0.1], 1.4)
        if pin <= 0:
            glow(ctx, 840, 1210, 140, dk, T, "#FFE3E0")
            draw_at(ctx, 840, 1250, drum, 0.6 * (1 + 0.2 * dk))
        fly(ctx, t, s1 + 0.2, 0.8, (840, 1250), (690 + 43, 1505 - 130 * 0.72 - 30), drum, 0.6, 0.45, 180)
        if t > m0[1]: sparkles(ctx, T, T0 + m0[1], 840, 1180, 120, n=6, life=1.6)
        burst(ctx, 690, 1330, seq(t, m1[1], 0.6), "#FFD45A", 120)
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 1250, 320, n=12, life=2.2)
        floating_hearts(ctx, T, T0 + m2[1], 540, 1150, n=5, life=2.6)
        cheer = ramp(t, m2[1] - 0.2, m2[1] + 0.2)
        mattw(ctx, T, t, mo, look=0.6, left=0.25 + 2.3 * cheer, right=0.25 + 1.2 * ramp(t, s1, s1 + 0.3) * (1 - cheer) + 2.3 * cheer,
              hop=hop_at(t, m2[1], 14, 1.6))
        bunny_t(ctx, T, x=960, hop=hop_at(t, m0[1], 12, 1.0) + hop_at(t, m2[1], 14, 1.6), wave=bwave(T) if t > m2[1] else None)
    elif s == 13:
        # recap: three cards (ball - basket, Teddy - toy chest, bucket - sandbox)
        m0 = marks(sc, 0); s1 = L[1]["start"]
        backyard(ctx, T)
        titles(ctx, t, [(TXT["rem_t"], PURP, 0.0)])
        pills(ctx, t, [(TXT["rem_t"], PURP, 0.3, m0[1] - 0.05), (TXT["every"], GREEN, s1, dur + 1)], y=650)
        toys = (ic_ball, ic_teddy, ic_bucket); homes = (ic_basket, ic_chest, ic_sand); cols = (ORNG, BLUE, GOLD)
        for i in range(3):
            y = 830 + i * 235
            k = kfrom(t, m0[i + 1] - 0.1, 0.45)
            lit = beat(t, [m0[i + 1] + 0.1], 1.4)
            if k <= 0: continue
            def row(c, i=i, lit=lit):
                rrect(c, -330, -105, 660, 210, 50); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
                c.set_source_rgba(*hexc(cols[i])); c.set_line_width(8 + 4 * lit); c.stroke()
                draw_at(c, -230, 0, lambda cc: toys[i](cc, T), 0.95)
                arrow(c, pi / 2, cols[i], 0.55)
                draw_at(c, 230, 0, lambda cc: homes[i](cc, T), 0.95)
            glow(ctx, 540, y, 260, 0.5 * lit, T, "#FFF2B8")
            pop(ctx, 540, y, k, 1.0 * (1 + 0.04 * lit), row)
            label_tag(ctx, 540, y + 82, TXT["card_homes"][i], cols[i], k, maxw=230, size=36)
        if t > s1: sparkles(ctx, T, T0 + s1, 540, 1050, 330, n=10, life=2.0)
        mattw(ctx, T, t, mo, x=110, s=0.85, look=0.5, hop=hop_at(t, s1, 12, 1.2), wave_on=ramp(t, s1, s1 + 0.3))
        bunny_t(ctx, T, x=975, s=0.85, hop=hop_at(t, s1, 12, 1.2) + 6 * beat(t, m0[1:4], 0.6))
    else:
        # goodbye at sunset: the boat floats in the little pool
        m0 = marks(sc, 0); s1 = L[1]["start"]
        ev = ramp(t, 0.2, 3.0)
        backyard(ctx, T, eve=ev)
        titles(ctx, t, [(TXT["bye_t"], PINK, 0.0)])
        pills(ctx, t, [(TXT["sunset"], ORNG, 0.3, m0[1] - 0.05), (TXT["floats"], BLUE, m0[1], m0[2] - 0.05),
                       (TXT["bye"], PINK, m0[2], dur + 1)], y=650)
        PL = (560, 1400)
        pk = kfrom(t, 0.2, 0.5)
        pop(ctx, PL[0], PL[1], pk, 1.45, lambda c: pool(c, T))
        bk = kfrom(t, m0[1] - 0.2, 0.6)
        bxx = PL[0] + 60 * math.sin(T * 0.8)
        if bk > 0:
            draw_at(ctx, bxx, PL[1] - 30 + 5 * math.sin(T * 2.5), lambda c: boat(c, T), 0.85, bk, rot=0.06 * math.sin(T * 2))
        if t > m0[1]: sparkles(ctx, T, T0 + m0[1], PL[0], 1300, 200, n=8, life=2.0)
        floating_hearts(ctx, T, T0 + m0[2], 540, 1150, n=6, life=3.0)
        mattw(ctx, T, t, mo, look=0.4, wave_on=ramp(t, m0[2] - 0.2, m0[2] + 0.2), hop=hop_at(t, m0[2], 10, 1.2))
        bunny_t(ctx, T, wave=bwave(T) if t > m0[2] else None, hop=hop_at(t, m0[2] + 0.2, 12, 1.2))
