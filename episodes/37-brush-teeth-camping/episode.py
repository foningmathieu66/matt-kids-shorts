"""Episode 37: Brushing Teeth at the Campsite — a tiny gentle story.
Second pass through lesson 7 (brushing teeth). Episode 7 was a brushing chant at bedtime;
this one is a morning story outdoors: Matt and Bunny are camping by a lake. After blueberry
pancakes, Bunny smiles and her teeth have little blueberry bits. Matt helps her brush:
the brushing kit (toothbrush, toothpaste, a cup of water), a "find Bunny's toothbrush" your-turn
(spoon, toothbrush or sock?), a tiny dot of toothpaste, little circles on the top teeth
(your turn: circles with your hand), the bottom teeth (front, back and the chewing tops),
a sip of water to swish and spit (your turn: puff your cheeks), and a shiny clean smile.
Then "when do we brush?" (your turn) with the sky turning from morning to a starry night,
a recap row of four cards, and goodbye.
The hook: a big toothbrush with a swirl of toothpaste pops in under the title with
"What is this?"."""
from lib import *

N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# Your-turn questions in scenes 5 and 11 end the scene; the answer opens the next one,
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Good morning! Today, we brush our teeth!"),
    (1, N, "What is this?|A toothbrush!"),
    (2, N, "Matt and Bunny are camping by the lake."),
    (2, M, "Good morning, Bunny!|Breakfast was yummy!"),
    (2, N, "Blueberry pancakes!|Yum, yum!"),
    (3, N, "Bunny gives a big smile."),
    (3, N, "Oh! Look at Bunny's teeth.|Little blueberry bits!"),
    (3, M, "Let's brush our teeth,|and make them shiny!"),
    (4, N, "What do we need to brush?"),
    (4, N, "A toothbrush,|toothpaste,|and a cup of water!"),
    (4, M, "Our brushing kit is ready!"),
    (5, N, "Bunny has a pink toothbrush."),
    (5, N, "Can you find it?|A spoon,|a toothbrush,|or a sock?|Your turn!"),
    (6, N, "The toothbrush!|Great job!"),
    (6, N, "Now, just a tiny dot of toothpaste."),
    (6, M, "Squeeze, squeeze.|Just a little!"),
    (7, N, "First, the top teeth."),
    (7, M, "Little circles,|round and round!"),
    (7, N, "Your turn!|Make little circles with your hand.|Round and round!|Great job!"),
    (8, N, "Now, the bottom teeth."),
    (8, N, "Brush the front,|the back,|and the tops where we chew!"),
    (8, M, "Brush, brush, brush!"),
    (8, N, "Gently, gently.|Great brushing!"),
    (9, N, "Now, a sip of water."),
    (9, N, "Your turn!|Puff your cheeks,|swish, swish,|and spit!"),
    (9, M, "All done!"),
    (10, N, "Bunny smiles again."),
    (10, N, "Look!|Shiny, clean teeth!"),
    (10, M, "Hooray!|No more blueberry bits!"),
    (10, N, "Now Bunny can go and play!"),
    (11, N, "We brush our teeth every day."),
    (11, N, "When do we brush?|Your turn!"),
    (12, N, "In the morning,|and at night,|before bed!"),
    (12, M, "Two times a day!"),
    (12, N, "Every morning,|and every night!"),
    (13, N, "Let's remember!|Toothbrush,|a tiny dot,|little circles,|swish and spit!"),
    (13, M, "Shiny teeth, happy smile!"),
    (14, N, "Bye-bye, friends!"),
    (14, M, "Keep learning, and remember to be kind! See you next time!"),
]
TITLE = "Brushing Teeth at the Campsite"

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Brush Your Teeth!", hook="What is this?", brush="A toothbrush!",
    camp_t="Camping Morning", lake="Camping by the lake", gm="Good morning, Bunny!", yummy="Yummy breakfast!",
    pancakes="Blueberry pancakes!", yum="Yum, yum!",
    smile_t="Bunny's Smile", bigsmile="A big smile!", look="Look at the teeth!", bits="Blueberry bits!",
    letsbrush="Let's brush!", shiny="Make them shiny!",
    kit_t="Brushing Kit", need="What do we need?", kit=["Toothbrush", "Toothpaste", "Cup of water"], ready="Ready!",
    find_t="Find It!", pink="A pink toothbrush", find="Can you find it?", items=["Spoon", "Toothbrush", "Sock"],
    yourturn="Your Turn!", great="Great job!", great_t="Great Job!",
    dot_t="A Tiny Dot", tinydot="A tiny dot", squeeze="Squeeze, squeeze!", little="Just a little!",
    top_t="Top Teeth", top="Top teeth", circles="Little circles", round="Round and round!", handcircles="Circles with your hand!",
    bottom_t="Bottom Teeth", bottom="Bottom teeth", parts=["Front", "Back", "Chewing tops"], brush3="Brush, brush, brush!", gently="Gently, gently!",
    swish_t="Swish and Spit", sip="A sip of water", puff="Puff your cheeks!", swish="Swish, swish!", spit="And spit!", done="All done!",
    clean_t="Shiny Teeth!", again="Another big smile!", shinyclean="Shiny, clean teeth!", hooray="Hooray!", nobits="No more bits!",
    play="Time to play!",
    when_t="Every Day", everyday="Every day!", when="When do we brush?",
    mn_t="Morning and Night", morning="In the morning", night="At night", bed="Before bed!", two="Two times a day!",
    rem_t="Let's Remember!", rem=["Toothbrush", "Tiny dot", "Circles", "Swish"], happy="Shiny teeth, happy smile!",
    bye_t="Bye-Bye, Friends!", bye="Bye-bye, friends!",
)

# ---------------- colors and layout ----------------
RED, BLUE, YEL, GOLD = "#E5533D", "#2F78C4", "#F2C230", "#D99A00"
PINK, GREEN, TEAL, PURP, ORNG = "#D9467A", "#3FA34D", "#1E9AA0", "#8A5CC8", "#E0742A"
YT = "#E8467C"
BRUSH_B, BRUSH_P = "#3A8DDE", "#F27BA8"
BERRY = "#5B4A9E"
MX, MS = 230, 0.7
BX, BS = 880, 0.5
SX = 560                 # camping table centre
TOP = 1330               # table top
IX, IY, IR = 540, 890, 190   # close-up circle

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

def pills(ctx, t, items, y=650, size=62, x=540):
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
        c.new_path(); c.arc(0, 0, 70, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(9); c.stroke()
        text(c, "?", 0, 34, 100, YT)
    glow(ctx, x, y, 115, 0.6 * k, T, "#FFE3EC")
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

def label_tag(ctx, x, y, s, col, k, maxw=220, size=40):
    def d(c):
        c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        w = min(c.text_extents(s).x_advance, maxw) + 30
        rrect(c, -w / 2, -30, w, 60, 30); c.set_source_rgba(1, 1, 1, 0.93); c.fill()
        fit_text(c, s, 0, 14, size, maxw, col)
    pop(ctx, x, y, k, 1.0, d)

def one_bubble(ctx, x, y, r, a=1.0, tint=None):
    if r <= 0.5 or a <= 0: return
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * pi)
    ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(tint or "#9FC9E8", 0.9 * a)); ctx.set_line_width(max(2, r * 0.12)); ctx.stroke()
    ctx.new_path(); ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.22, 0, 2 * pi)
    ctx.set_source_rgba(1, 1, 1, 0.95 * a); ctx.fill()

def foam(ctx, T, cx, cy, n, k, spread=60, seed=0.0, size=1.0):
    if k <= 0: return
    for i in range(n):
        ki = max(0.0, min(1.0, k * n - i * 0.7))
        if ki <= 0: continue
        ang = i * 2.39996 + seed
        rr = spread * (0.25 + 0.75 * ((i * 0.618) % 1))
        x = cx + math.cos(ang) * rr
        y = cy + math.sin(ang) * rr * 0.6 + math.sin(T * 1.5 + i) * 3
        one_bubble(ctx, x, y, (7 + (i % 4) * 4) * size * ease_out(ki))

def float_bubbles(ctx, T, n=12, y0=650, y1=1400, a=0.9, speed=0.09, big=1.0):
    cols = ["#FF8FA8", "#FFB347", "#69DB7C", "#4DABF7", "#B197FC"]
    for i in range(n):
        p = (T * speed + i / n) % 1
        x = 70 + (i * 131) % 860 + math.sin(T + i) * 25
        y = y1 - p * (y1 - y0)
        one_bubble(ctx, x, y, (18 + (i % 3) * 10) * big, a * math.sin(p * pi), cols[i % 5])

def inset(ctx, k, draw, col=BLUE, x=IX, y=IY, r=IR, bg="#FFF6EE"):
    """Round close-up window."""
    if k <= 0: return
    s = 0.6 + 0.4 * ease_out(k)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    ctx.new_path(); ctx.arc(0, 0, r + 16, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(bg)); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.arc(0, 0, r - 6, 0, 2 * pi); ctx.clip(); draw(ctx); ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(10); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

def icon_card(c, f, col, r=105):
    c.new_path(); c.arc(5, 8, r, 0, 2 * pi); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(9); c.stroke()
    c.save(); c.scale(r / 105, r / 105); f(c); c.restore()

# ---------------- props ----------------
def toothbrush(c, col=BRUSH_B, paste=0.0, dot=0.0):
    """Horizontal toothbrush, origin at centre, head on the right, bristles up."""
    rrect(c, -160, -16, 240, 32, 16); fs(c, col, lw=4)
    rrect(c, -130, -8, 120, 16, 8); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    rrect(c, 60, -20, 110, 30, 14); fs(c, col, lw=4)
    rrect(c, 70, -62, 92, 44, 8); fs(c, "#FFFFFF", "#9FB3C8", 3)
    c.set_source_rgba(*hexc(col, 0.5)); c.set_line_width(4)
    for i in range(6):
        x = 78 + i * 15
        c.new_path(); c.move_to(x, -58); c.line_to(x, -24); c.stroke()
    if paste > 0:
        c.save(); c.translate(116, -62); c.scale(paste, paste)
        c.new_path(); c.move_to(-46, 0)
        c.curve_to(-50, -30, -20, -42, 0, -34); c.curve_to(20, -46, 52, -30, 46, 0); c.close_path()
        fs(c, "#FFFFFF", "#9FB3C8", 3)
        c.new_path(); c.move_to(-34, -12); c.curve_to(-14, -30, 14, -30, 34, -12)
        c.set_source_rgba(*hexc("#5CC8C0")); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.new_path(); c.move_to(-22, -28); c.curve_to(-8, -40, 10, -40, 22, -30)
        c.set_source_rgba(*hexc("#FF9EC0")); c.set_line_width(7); c.stroke()
        c.restore()
    if dot > 0:
        c.new_path(); c.arc(116, -62 - 14 * dot, 15 * dot, 0, 2 * pi); fs(c, "#FFFFFF", "#5CC8C0", 4)

def tube(c, squeeze=0.0):
    """Toothpaste tube, cap on the right; squeeze pinches the middle."""
    p = 10 * squeeze
    c.new_path(); c.move_to(-120, -40); c.line_to(60, -40 + p); c.line_to(80, -26); c.line_to(80, 26); c.line_to(60, 40 - p)
    c.line_to(-120, 40); c.close_path(); fs(c, "#FFFFFF", "#9FB3C8", 4)
    rrect(c, -132, -44, 22, 88, 6); fs(c, "#5CC8C0", lw=3)
    c.rectangle(-70, -26 + p * 0.5, 100, 18); c.set_source_rgba(*hexc("#5CC8C0")); c.fill()
    c.rectangle(-70, 4, 100, 10); c.set_source_rgba(*hexc("#FF9EC0")); c.fill()
    rrect(c, 80, -20, 40, 40, 8); fs(c, "#5CC8C0", lw=3)

def cup(c, col="#69DB7C", water=1.0, slosh=0.0, T=0.0):
    c.new_path(); c.move_to(-60, -70); c.line_to(60, -70); c.line_to(46, 70); c.line_to(-46, 70); c.close_path()
    c.set_source_rgba(*hexc(col, 0.35)); c.fill()
    if water > 0:
        c.save(); c.new_path(); c.move_to(-60, -70); c.line_to(60, -70); c.line_to(46, 70); c.line_to(-46, 70); c.close_path(); c.clip()
        top = 70 - 110 * water
        c.new_path(); c.move_to(-70, top + slosh * 22)
        c.curve_to(-20, top + slosh * 22 - 12 * math.sin(T * 6), 20, top - slosh * 22 + 12 * math.sin(T * 6), 70, top - slosh * 22)
        c.line_to(70, 80); c.line_to(-70, 80); c.close_path(); c.set_source_rgba(*hexc("#74C0FC", 0.85)); c.fill()
        c.restore()
    c.new_path(); c.move_to(-60, -70); c.line_to(60, -70); c.line_to(46, 70); c.line_to(-46, 70); c.close_path()
    c.set_source_rgba(*hexc(col)); c.set_line_width(8); c.stroke()
    c.new_path(); c.move_to(-40, -50); c.line_to(-32, 50); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(8); c.stroke()

def spoon(c):
    c.save(); c.rotate(-0.5)
    rrect(c, -14, -10, 28, 140, 12); fs(c, "#C9D3DC", "#7E8C99", 4)
    ellipse(c, 0, -60, 46, 64); fs(c, "#DCE4EB", "#7E8C99", 4)
    ellipse(c, -12, -76, 12, 20); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    c.restore()

def sock(c):
    c.new_path(); c.move_to(-40, -90); c.line_to(30, -90); c.line_to(30, 20)
    c.curve_to(30, 30, 70, 30, 76, 54); c.curve_to(82, 86, 40, 92, 10, 82)
    c.line_to(-30, 66); c.curve_to(-46, 60, -40, 40, -40, 30); c.close_path(); fs(c, "#FFC94D", lw=4)
    rrect(c, -46, -100, 82, 30, 10); fs(c, "#FF9F68", lw=4)
    for y in (-30, 10):
        c.rectangle(-40, y, 70, 12); c.set_source_rgba(*hexc("#FF9F68", 0.8)); c.fill()

def pancakes(c, berries=1.0):
    ellipse(c, 0, 50, 130, 34); fs(c, "#FFFFFF", "#9FB3C8", 4)
    ellipse(c, 0, 48, 100, 22); c.set_source_rgba(*hexc("#EAF2F8")); c.fill()
    for i in range(3):
        y = 30 - i * 26
        ellipse(c, 0, y + 8, 92, 24); fs(c, "#D9934A", "#A8652A", 3)
        ellipse(c, 0, y, 92, 24); fs(c, "#F2C27A", "#C98A45", 3)
    for x, y in ((-30, -50), (14, -58), (44, -46), (-6, -44), (30, -36), (-44, -40)):
        c.new_path(); c.arc(x, y, 11 * berries, 0, 2 * pi); fs(c, BERRY, lw=2)
        c.new_path(); c.arc(x - 3, y - 4, 3 * berries, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.6); c.fill()

def icon_brush(c):
    c.save(); c.rotate(-0.5); c.scale(0.5, 0.5); c.translate(-20, 30); toothbrush(c, BRUSH_B, paste=1.0); c.restore()

def icon_pinkbrush(c):
    c.save(); c.rotate(-0.5); c.scale(0.5, 0.5); c.translate(-20, 30); toothbrush(c, BRUSH_P); c.restore()

def icon_tube(c):
    c.save(); c.rotate(-0.35); c.scale(0.62, 0.62); tube(c); c.restore()

def icon_cup(c):
    c.save(); c.scale(0.8, 0.8); cup(c); c.restore()

def icon_spoon(c):
    c.save(); c.scale(0.75, 0.75); c.translate(0, -10); spoon(c); c.restore()

def icon_sock(c):
    c.save(); c.scale(0.75, 0.75); c.translate(-12, 4); sock(c); c.restore()

def icon_dot(c):
    c.save(); c.scale(0.5, 0.5); c.translate(-30, 60); toothbrush(c, BRUSH_B, dot=1.0); c.restore()

def icon_circles(c):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(10)
    for r, col in ((55, PURP), (30, "#B197FC")):
        c.new_path(); c.arc(0, 0, r, 0.3, 2 * pi - 0.3); c.set_source_rgba(*hexc(col)); c.stroke()
    c.new_path(); c.move_to(55 * math.cos(0.3) + 2, 55 * math.sin(0.3) + 22); c.line_to(55 * math.cos(0.3), 55 * math.sin(0.3))
    c.line_to(55 * math.cos(0.3) + 22, 55 * math.sin(0.3) + 2); c.set_source_rgba(*hexc(PURP)); c.stroke()

def icon_swish(c):
    c.save(); c.scale(0.6, 0.6); c.translate(0, 10); cup(c, "#4DABF7"); c.restore()
    for x, y in ((-62, -40), (64, -30), (-50, 20), (58, 24)):
        c.save(); c.translate(x, y); drop(c, 0.32); c.set_source_rgba(*hexc("#74C0FC")); c.fill(); c.restore()

def drop(c, s=1.0):
    c.new_path(); c.move_to(0, -46 * s)
    c.curve_to(18 * s, -20 * s, 34 * s, 0, 34 * s, 14 * s)
    c.arc(0, 14 * s, 34 * s, 0, pi)
    c.curve_to(-34 * s, 0, -18 * s, -20 * s, 0, -46 * s); c.close_path()

def icon_sun(c):
    for i in range(8):
        a = i * pi / 4
        c.new_path(); c.move_to(60 * math.cos(a), 60 * math.sin(a)); c.line_to(80 * math.cos(a), 80 * math.sin(a))
        c.set_source_rgba(*hexc("#FFB52E")); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.arc(0, 0, 46, 0, 2 * pi); fs(c, "#FFD43B", "#E0A800", 4)

def icon_moon(c):
    c.new_path(); c.arc(0, 0, 58, 0, 2 * pi); c.new_sub_path(); c.arc_negative(26, -16, 50, 2 * pi, 0)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(*hexc("#FFE08A")); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for x, y, r in ((44, -50, 12), (60, 30, 9), (20, 56, 8)):
        star(c, x, y, r); c.set_source_rgba(*hexc("#FFD43B")); c.fill()

# ---------------- the smile close-up ----------------
TOP_T = [(-125 + i * 50) for i in range(6)]
BOT_T = [(-100 + i * 40) for i in range(6)]
DOTS = [(-75, -52, 0), (25, -40, 0), (80, -56, 0), (-122, -44, 0), (-40, 36, 1), (60, 38, 1), (20, 32, 1)]

def mouth_path(c):
    c.new_path(); c.move_to(-160, -60); c.curve_to(-60, -86, 60, -86, 160, -60)
    c.curve_to(130, 110, -130, 110, -160, -60); c.close_path()

def smile_view(c, T, dots_top=1.0, dots_bot=1.0, foam_k=0.0, brush=None, bk=0.0, hl=None, hk=0.0, shine=0.0):
    """A big friendly smile with two rows of teeth, drawn around (0,0).
    brush: (x, y) of the brush head; hl: 'top' | 'bottom' | 'back' | 'chew' glow."""
    for sx in (-1, 1):
        c.new_path(); c.arc(sx * 175, -20, 38, 0, 2 * pi); c.set_source_rgba(*hexc("#F7A6B4", 0.45)); c.fill()
    mouth_path(c); c.set_source_rgba(*hexc("#B24A5C")); c.fill()
    c.save(); mouth_path(c); c.clip()
    ellipse(c, 0, 78, 90, 40); c.set_source_rgba(*hexc("#F28C9B")); c.fill()
    for x in TOP_T:
        rrect(c, x - 22, -96, 44, 76, 15); fs(c, "#FFFFFF", "#B8C4CF", 3)
    for x in BOT_T:
        rrect(c, x - 17, 16, 34, 44, 12); fs(c, "#FFFFFF", "#B8C4CF", 3)
    if hl and hk > 0:
        a = 0.4 * hk * (0.75 + 0.25 * math.sin(T * 5))
        c.set_source_rgba(*hexc("#FFE066", a))
        if hl == "top": rrect(c, -160, -96, 320, 76, 20); c.fill()
        elif hl == "bottom": rrect(c, -130, 14, 260, 48, 18); c.fill()
        elif hl == "back":
            for sx in (-1, 1):
                rrect(c, sx * 120 - 38, -96, 76, 160, 22); c.fill()
        elif hl == "chew": rrect(c, -130, 12, 260, 18, 9); c.fill()
    for x, y, row in DOTS:
        a = dots_top if row == 0 else dots_bot
        if a <= 0: continue
        c.new_path(); c.arc(x, y, 9, 0, 2 * pi); c.set_source_rgba(*hexc(BERRY, 0.9 * a)); c.fill()
    c.restore()
    mouth_path(c); c.set_source_rgba(*hexc("#E8788A")); c.set_line_width(16); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    if brush and bk > 0:
        bx, by = brush
        foam(c, T, bx, by + 10, 14, foam_k, spread=70, seed=0.7, size=1.1)
        c.save(); c.translate(bx - 110 * 0.75, by + 50); c.scale(0.75, 0.75)
        c.push_group(); toothbrush(c, BRUSH_P); c.pop_group_to_source(); c.paint_with_alpha(min(1, bk * 1.5)); c.restore()
    elif foam_k > 0:
        foam(c, T, 0, -20, 16, foam_k, spread=130, seed=0.7, size=1.1)
    if shine > 0:
        for i, (x, y) in enumerate(((-110, -70), (40, -74), (110, -40), (-30, 30), (70, 36))):
            star(c, x, y, 16 + 6 * (i % 2), T + i)
            c.set_source_rgba(*hexc("#FFD45A", shine * (0.6 + 0.4 * math.sin(T * 4 + i)))); c.fill()

def circle_pos(T, cx, cy, rx=34, ry=16, sp=8.0):
    return (cx + rx * math.cos(T * sp), cy + ry * math.sin(T * sp))

# ---------------- the campsite ----------------
PINES = [(50, 1290, 1.0), (140, 1310, 0.8), (1000, 1300, 0.95), (1060, 1320, 0.75)]

def camp(ctx, T, night=0.0, lantern=0.0):
    def mix(a, b, p):
        A, B = hexc(a), hexc(b); return tuple(A[i] + (B[i] - A[i]) * p for i in range(3))
    g = cairo.LinearGradient(0, 0, 0, 1250)
    g.add_color_stop_rgb(0, *mix("#9FD3F5", "#1E2B57", night)); g.add_color_stop_rgb(1, *mix("#FFE3C4", "#4A5A8E", night))
    ctx.set_source(g); ctx.paint()
    if night > 0:
        for i in range(26):
            x = (i * 197) % 1040 + 20; y = 640 + (i * 131) % 480
            star(ctx, x, y, 6 + (i % 3) * 3, 0.2 * i)
            ctx.set_source_rgba(1, 0.95, 0.75, night * (0.6 + 0.4 * math.sin(T * 2 + i))); ctx.fill()
        ctx.save(); ctx.translate(860, 820); ctx.push_group(); icon_moon(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(night); ctx.restore()
    if night < 1:
        sx, sy = 840, 1080
        for r, a in ((170, 0.14), (120, 0.22)):
            ctx.new_path(); ctx.arc(sx, sy, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFE58A", a * (1 - night))); ctx.fill()
        ctx.new_path(); ctx.arc(sx, sy, 80, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFCF4A", 1 - night)); ctx.fill()
        for x0, y, s, sp in ((260, 760, 0.8, 6), (700, 900, 0.6, 4)):
            x = (x0 + T * sp) % 1400 - 160
            ctx.set_source_rgba(1, 1, 1, 0.9 * (1 - night))
            for dx, dy, r in ((0, 0, 50), (50, -22, 60), (105, 0, 50), (50, 14, 50)):
                ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * pi); ctx.fill()
    # mountains
    for pts, col in ((((-60, 1200), (220, 1010), (480, 1200)), "#8DA6D6"), (((300, 1200), (620, 960), (940, 1200)), "#7C93C9"),
                     (((700, 1200), (960, 1040), (1160, 1200)), "#93ACDA")):
        (x0, y0), (x1, y1), (x2, y2) = pts
        ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1 - 30, y1 + 20); ctx.curve_to(x1 - 10, y1, x1 + 10, y1, x1 + 30, y1 + 20)
        ctx.line_to(x2, y2); ctx.close_path(); ctx.set_source_rgba(*mix(col, "#2E3B6B", night * 0.7)); ctx.fill()
        ctx.new_path(); ctx.move_to(x1 - 30, y1 + 20); ctx.curve_to(x1 - 10, y1, x1 + 10, y1, x1 + 30, y1 + 20)
        ctx.line_to(x1 + 50, y1 + 46); ctx.line_to(x1 + 18, y1 + 36); ctx.line_to(x1, y1 + 50); ctx.line_to(x1 - 18, y1 + 36)
        ctx.line_to(x1 - 50, y1 + 46); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.85 - 0.4 * night); ctx.fill()
    # lake
    ctx.rectangle(0, 1195, 1080, 80); ctx.set_source_rgba(*mix("#7EC8E3", "#3B5288", night)); ctx.fill()
    for i in range(7):
        x = (i * 160 + T * 12) % 1180 - 60
        ctx.new_path(); ctx.move_to(x, 1220 + (i % 3) * 18); ctx.line_to(x + 60, 1220 + (i % 3) * 18)
        ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    # grass
    ctx.new_path(); ctx.move_to(0, 1270); ctx.curve_to(300, 1250, 700, 1262, 1080, 1275)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*mix("#8ED081", "#3F6B55", night * 0.8)); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1560); ctx.curve_to(400, 1530, 700, 1550, 1080, 1570)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*mix("#79C26E", "#355E4A", night * 0.8)); ctx.fill()
    # pines
    for x, base, s in PINES:
        ctx.rectangle(x - 10 * s, base - 30 * s, 20 * s, 40 * s); ctx.set_source_rgba(*mix("#8E5B33", "#4A3A3A", night * 0.6)); ctx.fill()
        for j in range(3):
            y = base - 30 * s - j * 70 * s
            w = (80 - j * 18) * s
            ctx.new_path(); ctx.move_to(x - w, y); ctx.line_to(x, y - 110 * s); ctx.line_to(x + w, y); ctx.close_path()
            ctx.set_source_rgba(*mix("#3F9A5A", "#24523F", night * 0.8)); ctx.fill()
    # tent (behind Bunny)
    tx, tb = 800, 1345
    ctx.new_path(); ctx.move_to(tx - 150, tb); ctx.line_to(tx, tb - 230); ctx.line_to(tx + 150, tb); ctx.close_path()
    fs(ctx, mix_hex("#F59F4A", "#9A5A3A", night * 0.6), "#B06025", 5)
    ctx.new_path(); ctx.move_to(tx, tb - 190); ctx.line_to(tx - 55, tb); ctx.line_to(tx + 55, tb); ctx.close_path()
    ctx.set_source_rgba(*mix("#C8702A", "#6B3A2A", night * 0.6)); ctx.fill()
    ctx.new_path(); ctx.move_to(tx, tb - 190); ctx.line_to(tx + 70, tb); ctx.line_to(tx + 30, tb); ctx.close_path()
    ctx.set_source_rgba(*hexc("#FFC27A")); ctx.fill()
    if lantern > 0:   # a warm little lantern glow by the tent at night
        lx, ly = 660, 1300
        for r, a in ((90, 0.18), (55, 0.3)):
            ctx.new_path(); ctx.arc(lx, ly, r, 0, 2 * pi); ctx.set_source_rgba(1, 0.85, 0.45, a * lantern); ctx.fill()
        rrect(ctx, lx - 16, ly - 26, 32, 46, 8); ctx.set_source_rgba(1, 0.86, 0.5, lantern); ctx.fill()
        rrect(ctx, lx - 20, ly - 34, 40, 10, 4); ctx.set_source_rgba(0.35, 0.3, 0.35, lantern); ctx.fill()

def mix_hex(a, b, p):
    A, B = hexc(a), hexc(b)
    return "#%02X%02X%02X" % tuple(int(255 * (A[i] + (B[i] - A[i]) * p)) for i in range(3))

def table(ctx, T, plate=0.0, kit=1.0, jug=1.0):
    """Little wooden camping table with a water jug, a mug of toothbrushes and a plate."""
    WOOD, WOOD_D = "#C68A55", "#8E5B33"
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for a, b in (((SX - 120, TOP + 20), (SX + 110, GROUND - 6)), ((SX + 120, TOP + 20), (SX - 110, GROUND - 6))):
        ctx.new_path(); ctx.move_to(*a); ctx.line_to(*b); ctx.set_source_rgba(*hexc(WOOD_D)); ctx.set_line_width(22); ctx.stroke()
        ctx.new_path(); ctx.move_to(*a); ctx.line_to(*b); ctx.set_source_rgba(*hexc(WOOD)); ctx.set_line_width(15); ctx.stroke()
    rrect(ctx, SX - 165, TOP, 330, 30, 10); fs(ctx, WOOD, WOOD_D, 4)
    if jug > 0:   # blue water jug with a tap
        rrect(ctx, SX + 70, TOP - 118, 82, 118, 16); fs(ctx, "#4DABF7", "#2F78C4", 4)
        rrect(ctx, SX + 92, TOP - 134, 38, 20, 6); fs(ctx, "#FFFFFF", "#2F78C4", 3)
        rrect(ctx, SX + 52, TOP - 44, 24, 14, 5); fs(ctx, "#FFFFFF", "#2F78C4", 3)
        rrect(ctx, SX + 82, TOP - 104, 20, 70, 8); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()
    if kit > 0:   # mug with two toothbrushes
        ctx.save(); ctx.translate(SX - 100, TOP - 52)
        for col, rot in ((BRUSH_B, -0.25), (BRUSH_P, 0.25)):
            ctx.save(); ctx.rotate(-pi / 2 + rot); ctx.scale(0.42, 0.42); ctx.translate(40, 0); toothbrush(ctx, col); ctx.restore()
        rrect(ctx, -34, -20, 68, 72, 14); fs(ctx, "#FFD43B", "#D99A00", 4)
        ctx.new_path(); ctx.arc(38, 14, 18, -pi / 2, pi / 2); ctx.set_source_rgba(*hexc("#D99A00")); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()
    if plate > 0:
        ctx.save(); ctx.translate(SX - 10, TOP - 46); ctx.scale(0.55, 0.55)
        ctx.push_group(); pancakes(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(plate); ctx.restore()

# ---------------- characters with toothbrushes ----------------
def matt_hand(T, r, hop, x=MX, s=MS):
    bob = math.sin(T * 2.2) * 4
    return (x + s * (78 + math.sin(r) * 150), GROUND - hop + s * (bob - 310 + math.cos(r) * 150))

def mattw(ctx, T, mo, left=0.25, right=0.25, hop=0.0, look=0.4, wave_on=0.0, cheer=0.0, brush=0.0, brushing=0.0, hold=0.0):
    """brush: shows Matt's blue toothbrush at his mouth; hold: holds it out at his side."""
    l = left + (2.5 - left) * cheer
    r = right + (2.5 - right) * cheer
    r = r + (1.35 - r) * hold
    r = r + (2.55 + 0.08 * math.sin(T * 14) * brushing - r) * brush
    r = r + (wave_angle(T) - r) * wave_on
    matt(ctx, MX, GROUND, MS, T, left=l, right=r, mouth=mo, hop=hop, look=look)
    a = max(brush, hold) * (1 - wave_on)
    if a > 0.02:
        hx, hy = matt_hand(T, r, hop)
        ctx.save(); ctx.translate(hx, hy)
        if brush >= hold: ctx.rotate(pi - 0.1)
        else: ctx.rotate(-pi / 2 + 0.2)
        ctx.scale(0.36, 0.36); ctx.translate(120, 0)
        ctx.push_group(); toothbrush(ctx, BRUSH_B, paste=0.0); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, a * 1.5)); ctx.restore()

def bunny_paw(T, w, hop):
    bob = math.sin(T * 2.2 + 1.3) * 4
    return (BX - BS * (78 + 78 * math.sin(w)), GROUND - hop + BS * (bob - 185 + 78 * math.cos(w)))

def bunny_t(ctx, T, hop=0.0, wave=None, brush=0.0, brushing=0.0):
    w = wave
    if brush > 0.02:
        w = 2.35 + 0.1 * math.sin(T * 14 + 1) * brushing
    bunny(ctx, BX, GROUND, BS, T, wave=w, hop=hop, flip=True)
    if brush > 0.02:
        px, py = bunny_paw(T, w, hop)
        ctx.save(); ctx.translate(px, py); ctx.rotate(-0.15); ctx.scale(0.26, 0.26); ctx.translate(130, 0)
        ctx.push_group(); toothbrush(ctx, BRUSH_P); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, brush * 1.5)); ctx.restore()

def bwave(T):
    return 2.2 + 0.3 * math.sin(T * 5)

def card_row(ctx, t, T, ins, icons, cols, labels, xs=(210, 540, 850), y=900, r=105, lit=None, fade=None):
    for i, ta in enumerate(ins):
        k = kfrom(t, ta - 0.1, 0.45)
        if k <= 0: continue
        a = 1.0 if fade is None else fade[i]
        yy = y + 6 * math.sin(T * 2 + i)
        if lit and lit[i] > 0: glow(ctx, xs[i], yy, r * 1.5, lit[i], T, "#FFF2B8")
        pop(ctx, xs[i], yy, k, 1.0, lambda c, i=i: icon_card(c, icons[i], cols[i], r), a)
        if labels:
            ctx.push_group(); label_tag(ctx, xs[i], yy + r + 42, labels[i], cols[i], k, maxw=r * 2.2, size=40)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(a)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: a big toothbrush with a toothpaste swirl pops in under the title
        camp(ctx, T); table(ctx, T)
        s1 = L[1]["start"]; m2 = marks(sc, 2)
        glow(ctx, 540, 900, 330, 0.9 * kfrom(t, 0.0, 0.4), T, "#FFF2B8")
        for i in range(8):
            k = kfrom(t, 0.1 + i * 0.12, 0.5)
            a = i * 2 * pi / 8 + 0.4
            one_bubble(ctx, 540 + math.cos(a) * 260 + 10 * math.sin(T * 1.3 + i), 900 + math.sin(a) * 170 + 8 * math.sin(T * 1.7 + i),
                       (30 + (i % 3) * 12) * ease_out(k), 1.0, ("#FF8FA8", "#69DB7C", "#4DABF7", "#B197FC")[i % 4])
        pop(ctx, 530, 940 + 8 * math.sin(T * 2), kfrom(t, 0.0, 0.5), 1.45,
            lambda c: (c.rotate(-0.18 + 0.04 * math.sin(T * 2)), toothbrush(c, BRUSH_B, paste=1.0)))
        if t > 0.5: sparkles(ctx, T, T0 + 0.5, 560, 880, 270, n=8, life=1.8)
        if t > m2[1]: sparkles(ctx, T, T0 + m2[1], 560, 880, 290, n=10, life=2.0)
        title(ctx, TXT["title"], 5.0 if t > 0.05 else 0.0, BLUE)
        pills(ctx, t, [(TXT["hook"], PURP, 0.1, m2[1] - 0.05), (TXT["brush"], BLUE, m2[1], dur + 1)])
        mattw(ctx, T, mo, wave_on=1.0 - ramp(t, s1 + 1.0, s1 + 1.5), hop=hop_at(t, m2[1], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 0.8, 14, 1.2), wave=bwave(T) if t < 3.0 else None)
    elif s == 2:
        # breakfast at the campsite
        m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        camp(ctx, T); table(ctx, T, plate=1.0)
        titles(ctx, t, [(TXT["camp_t"], ORNG, 0.0)])
        pills(ctx, t, [(TXT["lake"], TEAL, 0.3, m1[0] - 0.05), (TXT["gm"], ORNG, m1[0], m1[1] - 0.05), (TXT["yummy"], PINK, m1[1], s2 - 0.05),
                       (TXT["pancakes"], PURP, s2, m2[1] - 0.05), (TXT["yum"], ORNG, m2[1], dur + 1)])
        k = kfrom(t, m1[1] - 0.2, 0.5)
        if k > 0:
            glow(ctx, 540, 900, 260, 0.8 * k, T, "#FFF2B8")
            pop(ctx, 540, 900 + 6 * math.sin(T * 2), k, 1.5, lambda c: pancakes(c))
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 880, 240, n=8, life=1.8)
        mattw(ctx, T, mo, wave_on=ramp(t, m1[0] - 0.2, m1[0]) * (1 - ramp(t, m1[1] - 0.2, m1[1] + 0.2)), hop=hop_at(t, m2[1], 10, 1.2))
        bunny_t(ctx, T, wave=bwave(T) if m1[0] < t < m1[1] + 0.3 else None, hop=hop_at(t, m2[1], 14, 1.2))
    elif s == 3:
        # Bunny smiles: little blueberry bits on her teeth
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        camp(ctx, T); table(ctx, T, plate=1.0)
        titles(ctx, t, [(TXT["smile_t"], PINK, 0.0)])
        pills(ctx, t, [(TXT["bigsmile"], PINK, 0.3, s1 - 0.05), (TXT["look"], BLUE, s1, m1[1] - 0.05), (TXT["bits"], PURP, m1[1], s2 - 0.05),
                       (TXT["letsbrush"], TEAL, s2, m2[1] - 0.05), (TXT["shiny"], GOLD, m2[1], dur + 1)])
        hk = beat(t, [m1[1] + 0.1], 1.4)
        inset(ctx, kfrom(t, 0.5, 0.5), lambda c: smile_view(c, T, dots_top=kfrom(t, m1[1] - 0.2, 0.6), dots_bot=kfrom(t, m1[1], 0.6),
                                                          hl="top" if hk > 0 else None, hk=hk), PINK)
        if t > m2[1]: sparkles(ctx, T, T0 + m2[1], IX, IY, 230, n=8, life=1.8)
        mattw(ctx, T, mo, hold=ramp(t, s2, s2 + 0.4), hop=hop_at(t, m2[1], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 0.5, 12, 1.0))
    elif s == 4:
        # the brushing kit
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        camp(ctx, T); table(ctx, T)
        titles(ctx, t, [(TXT["kit_t"], TEAL, 0.0)])
        cols = [BLUE, TEAL, GREEN]
        items = [(TXT["need"], PURP, 0.3, m1[0] - 0.05)]
        for j in range(3):
            items.append((TXT["kit"][j], cols[j], m1[j] - 0.05, (m1[j + 1] - 0.05) if j < 2 else s2 - 0.05))
        items.append((TXT["ready"], GOLD, s2, dur + 1))
        pills(ctx, t, items)
        lit = [beat(t, [m1[j] + 0.1], 1.0) + 0.5 * ramp(t, s2, s2 + 0.4) for j in range(3)]
        card_row(ctx, t, T, m1, [icon_brush, icon_tube, icon_cup], cols, TXT["kit"], lit=lit)
        if t > s2: sparkles(ctx, T, T0 + s2, 540, 900, 300, n=10, life=2.0)
        mattw(ctx, T, mo, cheer=ramp(t, s2, s2 + 0.3) * (1 - ramp(t, dur - 0.6, dur - 0.2)), hop=hop_at(t, s2, 10, 1.2))
        bunny_t(ctx, T, hop=beat(t, m1, 0.5) * 12)
    elif s == 5:
        # game: find Bunny's toothbrush (your turn)
        m1 = marks(sc, 1)
        camp(ctx, T); table(ctx, T)
        titles(ctx, t, [(TXT["find_t"], PURP, 0.0), (TXT["yourturn"], YT, m1[4])])
        cols = [ORNG, PINK, GOLD]
        pills(ctx, t, [(TXT["pink"], PINK, 0.3, m1[0] - 0.05), (TXT["find"], PURP, m1[0], m1[4] - 0.05), (TXT["yourturn"], YT, m1[4], dur + 1)])
        lit = [beat(t, [m1[j + 1] + 0.1], 0.9) for j in range(3)]
        card_row(ctx, t, T, [m1[1], m1[2], m1[3]], [icon_spoon, icon_pinkbrush, icon_sock], cols, TXT["items"], lit=lit)
        q_cue(ctx, 540, 1150, kfrom(t, m1[4] - 0.1, 0.5), T)
        mattw(ctx, T, mo, look=0.2)
        bunny_t(ctx, T, hop=hop_at(t, 0.4, 10, 1.0))
    elif s == 6:
        # answer, then a tiny dot of toothpaste
        m0 = marks(sc, 0); s1 = L[1]["start"]; s2 = L[2]["start"]; m2 = marks(sc, 2)
        camp(ctx, T); table(ctx, T)
        titles(ctx, t, [(TXT["great_t"], GREEN, 0.0), (TXT["dot_t"], TEAL, s1)])
        pills(ctx, t, [(TXT["items"][1], PINK, 0.2, m0[1] - 0.05), (TXT["great"], GREEN, m0[1], s1 - 0.05), (TXT["tinydot"], TEAL, s1, s2 - 0.05),
                       (TXT["squeeze"], BLUE, s2, m2[1] - 0.05), (TXT["little"], TEAL, m2[1], dur + 1)])
        out = ramp(t, s1 - 0.3, s1 + 0.2)
        fade = [0.25, 1.0, 0.25]
        if out < 1:
            card_row(ctx, t, T, [-1, -1, -1], [icon_spoon, icon_pinkbrush, icon_sock], [ORNG, PINK, GOLD], TXT["items"],
                     lit=[0, 1.0, 0], fade=[f * (1 - out) for f in fade])
        if t < s1 + 0.5: sparkles(ctx, T, T0 + 0.3, 540, 900, 200, n=8, life=1.8)
        sq = beat(t, marks(sc, 2)[:1] + [m2[0] + 0.7], 0.6)
        dotk = ramp(t, s2 + 0.4, s2 + 1.4)
        def paste_view(c):
            c.save(); c.translate(-10, 70); toothbrush(c, BRUSH_P, dot=dotk); c.restore()
            c.save(); c.translate(150 - 40 * ramp(t, s1, s1 + 0.6), -60); c.rotate(pi * 0.78); c.scale(0.9, 0.9); tube(c, squeeze=sq); c.restore()
        inset(ctx, kfrom(t, s1, 0.5), paste_view, TEAL)
        if t > m2[1]: sparkles(ctx, T, T0 + m2[1], IX + 60, IY, 160, n=6, life=1.6)
        mattw(ctx, T, mo, cheer=ramp(t, 0.2, 0.5) * (1 - ramp(t, s1 - 0.4, s1)), hold=ramp(t, s1, s1 + 0.4), hop=hop_at(t, 0.3, 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, 0.3, 14, 1.4))
    elif s == 7:
        # top teeth: little circles; your turn: circles with your hand
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        camp(ctx, T); table(ctx, T)
        titles(ctx, t, [(TXT["top_t"], BLUE, 0.0), (TXT["yourturn"], YT, s2), (TXT["great_t"], GREEN, m2[3])])
        pills(ctx, t, [(TXT["top"], BLUE, 0.3, s1 - 0.05), (TXT["circles"], PURP, s1, m1[1] - 0.05), (TXT["round"], PURP, m1[1], s2 - 0.05),
                       (TXT["yourturn"], YT, s2, m2[1] - 0.05), (TXT["handcircles"], PURP, m2[1], m2[3] - 0.05), (TXT["great"], GREEN, m2[3], dur + 1)])
        clean = ramp(t, s1, s2)
        ik = kfrom(t, 0.3, 0.5) * (1 - ramp(t, s2 - 0.2, s2 + 0.3))
        inset(ctx, ik, lambda c: smile_view(c, T, dots_top=1 - clean, dots_bot=1.0, foam_k=ramp(t, s1, s1 + 1.5),
                                            brush=circle_pos(T, 0, -58), bk=ramp(t, s1 - 0.3, s1), hl="top", hk=1 - ramp(t, s1, s1 + 0.6)), BLUE)
        ck = kfrom(t, s2, 0.5)
        if ck > 0:
            def ring(c):
                c.set_line_width(10); c.set_dash([22, 16]); c.new_path(); c.arc(0, 0, 150, 0, 2 * pi)
                c.set_source_rgba(*hexc(PURP, 0.8)); c.stroke(); c.set_dash([])
            pop(ctx, 540, 900, ck, 1.0, ring)
            ang = T * 3.2
            for j in range(5):
                a = ang - j * 0.22
                ctx.new_path(); ctx.arc(540 + 150 * math.cos(a), 900 + 150 * math.sin(a), (34 - j * 5) * ck, 0, 2 * pi)
                ctx.set_source_rgba(*hexc(("#FFD43B", "#FFB3C6", "#B197FC", "#9FD8FF", "#69DB7C")[j], 0.95 - j * 0.15)); ctx.fill()
            star(ctx, 540, 900, 60 * ck, T * 0.5); ctx.set_source_rgba(*hexc("#FFD45A", 0.9)); ctx.fill()
        if t > m2[3]: sparkles(ctx, T, T0 + m2[3], 540, 900, 260, n=10, life=1.8)
        circling = ramp(t, m2[1] - 0.2, m2[1] + 0.2) * (1 - ramp(t, m2[3], m2[3] + 0.3))
        b = ramp(t, s1 - 0.4, s1) * (1 - ramp(t, s2 - 0.3, s2))
        mattw(ctx, T, mo, brush=b, brushing=1.0, right=0.25 + circling * (1.9 + 0.45 * math.sin(T * 6)),
              cheer=ramp(t, m2[3], m2[3] + 0.3), hop=hop_at(t, m2[3], 10, 1.2))
        bunny_t(ctx, T, brush=b, brushing=1.0, wave=(2.0 + 0.45 * math.sin(T * 6 + 1)) if circling > 0.5 else None,
                hop=hop_at(t, m2[3], 12, 1.2))
    elif s == 8:
        # bottom teeth: front, back and the chewing tops
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        camp(ctx, T); table(ctx, T)
        titles(ctx, t, [(TXT["bottom_t"], TEAL, 0.0)])
        pcols = [PINK, PURP, ORNG]
        items = [(TXT["bottom"], TEAL, 0.3, m1[0] - 0.05)]
        for j in range(3):
            items.append((TXT["parts"][j], pcols[j], m1[j] - 0.05, (m1[j + 1] - 0.05) if j < 2 else s2 - 0.05))
        s3 = L[3]["start"]
        items.append((TXT["brush3"], BLUE, s2, s3 - 0.05)); items.append((TXT["gently"], GREEN, s3, dur + 1))
        pills(ctx, t, items)
        part = 0 if t < m1[1] - 0.1 else (1 if t < m1[2] - 0.1 else 2)
        if t < m1[0] - 0.1: bpos, hl = circle_pos(T, 0, 36), "bottom"
        elif part == 0: bpos, hl = circle_pos(T, 0, 36), "bottom"
        elif part == 1: bpos, hl = circle_pos(T, 110 * math.sin(T * 0.9), 0, 20, 30), "back"
        else: bpos, hl = (60 * math.sin(T * 6), 18), "chew"
        if t > s2: bpos, hl = circle_pos(T, 0, 0, 80, 40, 6.0), None
        hk = max(kfrom(t, 0.4, 0.5) * (1 - ramp(t, m1[0] - 0.4, m1[0] - 0.1)), beat(t, [m1[part] + 0.1], 1.4) if t > m1[0] - 0.1 else 0)
        inset(ctx, kfrom(t, 0.2, 0.5), lambda c: smile_view(c, T, dots_top=0.0, dots_bot=1 - ramp(t, 0.5, m1[2]), foam_k=1.0,
                                                          brush=bpos, bk=1.0, hl=hl, hk=hk), TEAL)
        if t > s2: sparkles(ctx, T, T0 + s2, IX, IY, 230, n=8, life=1.6)
        mattw(ctx, T, mo, brush=1.0, brushing=1.0)
        bunny_t(ctx, T, brush=1.0, brushing=1.0, hop=beat(t, m1, 0.5) * 10)
    elif s == 9:
        # a sip of water: swish and spit (your turn: puff your cheeks)
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        camp(ctx, T); table(ctx, T)
        titles(ctx, t, [(TXT["swish_t"], BLUE, 0.0), (TXT["yourturn"], YT, s1), (TXT["done"], GREEN, s2)])
        pills(ctx, t, [(TXT["sip"], BLUE, 0.3, s1 - 0.05), (TXT["yourturn"], YT, s1, m1[1] - 0.05), (TXT["puff"], PINK, m1[1], m1[2] - 0.05),
                       (TXT["swish"], BLUE, m1[2], m1[3] - 0.05), (TXT["spit"], TEAL, m1[3], s2 - 0.05), (TXT["done"], GREEN, s2, dur + 1)])
        slosh = math.sin(T * 7) * ramp(t, m1[2] - 0.1, m1[2] + 0.2) * (1 - ramp(t, m1[3] - 0.2, m1[3]))
        def swish_view(c):
            c.save(); c.translate(-50, 10); c.scale(1.3, 1.3); cup(c, "#4DABF7", water=0.75 - 0.3 * ramp(t, 0.6, 1.4), slosh=slosh, T=T); c.restore()
            pk = beat(t, [m1[1] + 0.1], 1.2)
            if pk > 0:
                for i, (x, y) in enumerate(((100, -90), (130, -30), (90, 30))):
                    c.new_path(); c.arc(x, y, 18 + 10 * pk, 0, 2 * pi); c.set_source_rgba(*hexc("#FFB3C6", 0.8 * pk)); c.fill()
            spit = ramp(t, m1[3], m1[3] + 1.2)
            if 0 < spit < 1:
                for i in range(6):
                    p = (spit * 1.6 + i / 6) % 1
                    c.save(); c.translate(80 + (i % 3) * 25, -120 + p * 220); drop(c, 0.32)
                    c.set_source_rgba(*hexc("#74C0FC", 0.9 * math.sin(p * pi))); c.fill(); c.restore()
        inset(ctx, kfrom(t, 0.2, 0.5), swish_view, BLUE, bg="#EAF6FD")
        if t > s2: sparkles(ctx, T, T0 + s2, IX, IY, 240, n=10, life=1.8)
        puff = beat(t, [m1[1] + 0.1], 1.2)
        sw = ramp(t, m1[2] - 0.1, m1[2] + 0.2) * (1 - ramp(t, m1[3], m1[3] + 0.3))
        mattw(ctx, T, mo, left=0.25 + 2.0 * puff + sw * 0.5 * (1 + math.sin(T * 7)), right=0.25 + 2.0 * puff + sw * 0.5 * (1 - math.sin(T * 7)),
              cheer=ramp(t, s2, s2 + 0.3), hop=hop_at(t, s2, 10, 1.2))
        bunny_t(ctx, T, hop=beat(t, m1[1:], 0.5) * 10 + hop_at(t, s2, 12, 1.2))
    elif s == 10:
        # shiny, clean teeth; Bunny goes to play
        s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]
        camp(ctx, T); table(ctx, T)
        titles(ctx, t, [(TXT["clean_t"], GOLD, 0.0), (TXT["play"], ORNG, s3)])
        pills(ctx, t, [(TXT["again"], PINK, 0.3, m1[1] - 0.05), (TXT["shinyclean"], GOLD, m1[1], s2 - 0.05), (TXT["hooray"], ORNG, s2, m2[1] - 0.05),
                       (TXT["nobits"], PURP, m2[1], s3 - 0.05), (TXT["play"], ORNG, s3, dur + 1)])
        ik = kfrom(t, 0.3, 0.5) * (1 - ramp(t, s3 - 0.2, s3 + 0.3))
        inset(ctx, ik, lambda c: smile_view(c, T, dots_top=0.0, dots_bot=0.0, shine=ramp(t, m1[1] - 0.2, m1[1] + 0.4)), GOLD)
        if m1[1] < t < s3: sparkles(ctx, T, T0 + m1[1], IX, IY, 240, n=10, life=2.0)
        bk = kfrom(t, s3, 0.5)
        if bk > 0:
            bx = 760 - 330 * ramp(t, s3, s3 + 2.5)
            by = 1420 - abs(math.sin((t - s3) * pi / 0.7)) * 140 * (1 - 0.4 * ramp(t, s3, dur))
            ctx.push_group(); ctx.new_path(); ball(ctx, bx, by, 46, (t - s3) * 3); ctx.pop_group_to_source(); ctx.paint_with_alpha(bk)
        if t > s2: floating_hearts(ctx, T, T0 + s2, 560, 1150, n=5, life=2.4)
        mattw(ctx, T, mo, cheer=ramp(t, s2, s2 + 0.3) * (1 - ramp(t, s3, s3 + 0.4)), hop=hop_at(t, s2, 12, 1.4))
        bunny_t(ctx, T, hop=hop_at(t, m1[1], 12, 1.0) + (abs(math.sin((t - s3) * pi / 0.7)) * 22 if t > s3 else 0))
    elif s == 11:
        # every day: when do we brush? (your turn)
        m1 = marks(sc, 1)
        camp(ctx, T); table(ctx, T)
        titles(ctx, t, [(TXT["when_t"], PURP, 0.0), (TXT["yourturn"], YT, m1[1])])
        pills(ctx, t, [(TXT["everyday"], PURP, 0.3, m1[0] - 0.05), (TXT["when"], BLUE, m1[0], m1[1] - 0.05), (TXT["yourturn"], YT, m1[1], dur + 1)])
        for j, (x, f, col) in enumerate(((330, icon_sun, GOLD), (750, icon_moon, PURP))):
            k = kfrom(t, m1[0] + j * 0.3, 0.5)
            pop(ctx, x, 880 + 6 * math.sin(T * 2 + j), k, 1.0, lambda c, f=f, col=col: icon_card(c, f, col, 115))
        q_cue(ctx, 540, 1110, kfrom(t, m1[1] - 0.1, 0.5), T)
        mattw(ctx, T, mo, brush=0.0, look=0.2)
        bunny_t(ctx, T, hop=hop_at(t, 0.4, 10, 1.0))
    elif s == 12:
        # morning and night: the sky turns to a starry night
        m0 = marks(sc, 0); s1 = L[1]["start"]
        night = ramp(t, m0[1] - 0.4, m0[1] + 0.8)
        camp(ctx, T, night=night, lantern=night); table(ctx, T)
        titles(ctx, t, [(TXT["mn_t"], PURP, 0.0)])
        pills(ctx, t, [(TXT["morning"], GOLD, 0.2, m0[1] - 0.05), (TXT["night"], PURP, m0[1], m0[2] - 0.05), (TXT["bed"], BLUE, m0[2], s1 - 0.05),
                       (TXT["two"], GREEN, s1, dur + 1)])
        lit = [beat(t, [m0[0] + 0.1], 1.6), beat(t, [m0[1] + 0.1], 2.2)]
        for j, (x, f, col) in enumerate(((330, icon_sun, GOLD), (750, icon_moon, PURP))):
            y = 880 + 6 * math.sin(T * 2 + j)
            if lit[j] > 0 or t > s1: glow(ctx, x, y, 170, max(lit[j], ramp(t, s1, s1 + 0.4)), T, "#FFF2B8")
            pop(ctx, x, y, 1.0, 1.0 + 0.08 * lit[j], lambda c, f=f, col=col: icon_card(c, f, col, 115))
        if t > s1:
            def two(c):
                c.new_path(); c.arc(0, 0, 72, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.96); c.fill_preserve()
                c.set_source_rgba(*hexc(GREEN)); c.set_line_width(9); c.stroke(); text(c, "2", 0, 36, 104, GREEN)
            pop(ctx, 540, 1100, kfrom(t, s1, 0.5), 1.0, two)
            sparkles(ctx, T, T0 + s1, 540, 1000, 260, n=10, life=2.0)
        mattw(ctx, T, mo, brush=ramp(t, m0[0] - 0.2, m0[0] + 0.2) * (1 - ramp(t, s1 - 0.3, s1)), brushing=1.0,
              cheer=ramp(t, s1, s1 + 0.3), hop=hop_at(t, s1, 10, 1.2))
        bunny_t(ctx, T, brush=ramp(t, m0[1] - 0.2, m0[1] + 0.2) * (1 - ramp(t, s1 - 0.3, s1)), brushing=1.0, hop=hop_at(t, s1, 12, 1.2))
    elif s == 13:
        # recap: four cards one by one
        m0 = marks(sc, 0); s1 = L[1]["start"]
        camp(ctx, T); table(ctx, T)
        title(ctx, TXT["rem_t"], t, PINK)
        cols = [BLUE, TEAL, PURP, "#2A8FD6"]
        items = [(TXT["rem_t"], PINK, 0.3, m0[1] - 0.1)]
        for j in range(4):
            items.append((TXT["rem"][j], cols[j], m0[j + 1] - 0.1, (m0[j + 2] - 0.1) if j < 3 else s1 - 0.05))
        items.append((TXT["happy"], GOLD, s1, dur + 1))
        pills(ctx, t, items)
        xs = (175, 395, 615, 835)
        lit = [beat(t, [m0[j + 1] + 0.1], 1.0) + 0.6 * ramp(t, s1, s1 + 0.4) for j in range(4)]
        card_row(ctx, t, T, m0[1:5], [icon_brush, icon_dot, icon_circles, icon_swish], cols, TXT["rem"], xs=xs, y=880, r=92, lit=lit)
        if t > s1: floating_hearts(ctx, T, T0 + s1, 540, 1200, n=5, life=2.4)
        mattw(ctx, T, mo, cheer=ramp(t, s1, s1 + 0.3), hop=hop_at(t, s1, 12, 1.4) + beat(t, m0[1:5], 0.45) * 8)
        bunny_t(ctx, T, hop=hop_at(t, s1, 12, 1.4) + beat(t, m0[1:5], 0.45) * 10)
    else:
        # goodbye: a shiny smile and bubbles over the lake
        s1 = L[1]["start"]
        camp(ctx, T); table(ctx, T)
        float_bubbles(ctx, T, n=14, y0=650, y1=1400, a=0.95 * ramp(t, 0.0, 0.8), big=1.3)
        title(ctx, TXT["bye_t"], t, BLUE)
        pills(ctx, t, [(TXT["bye"], PINK, 0.3, dur + 1)])
        glow(ctx, 540, 920, 260, 0.8 * kfrom(t, 0.2, 0.5), T, "#FFF2B8")
        pop(ctx, 470, 900 + 6 * math.sin(T * 2), kfrom(t, 0.3, 0.5), 1.05, lambda c: (c.rotate(-0.35), toothbrush(c, BRUSH_B, paste=1.0)))
        pop(ctx, 610, 960 + 6 * math.sin(T * 2 + 1), kfrom(t, 0.5, 0.5), 1.05, lambda c: (c.rotate(0.35), c.scale(-1, 1), toothbrush(c, BRUSH_P, paste=1.0)))
        if t > 0.8: sparkles(ctx, T, T0 + 0.8, 540, 930, 260, n=10, life=2.4)
        floating_hearts(ctx, T, T0 + s1, 540, 1150, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 540, 1150, n=6, life=3.0)
        mattw(ctx, T, mo, wave_on=ramp(t, 0.2, 0.6), hop=hop_at(t, 0.6, 10, 1.0))
        bunny_t(ctx, T, wave=bwave(T), hop=hop_at(t, 0.6, 12, 1.0))
