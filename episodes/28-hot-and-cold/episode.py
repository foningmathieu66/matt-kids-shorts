"""Episode 28: Hot and Cold with Matt — a lesson with examples.
The hook splits the screen: a steaming red cocoa mug on the warm side, a pink ice
cream on the cool side ("Hot or cold?"). Outside in a snowy yard Matt's nose gets
chilly: snow, ice and ice cream are cold, so Matt puts on a hat, a scarf and
mittens (Bunny gets a scarf) and everyone shivers "brrr!". Back in a cozy room
with snow at the window: the sun, soup and cocoa are hot (steam!). Hot things can
hurt, so we don't touch and ask a grown-up; Matt waits for it to cool and blows
gently on his soup ("whoo!"). On a hot sunny day he wears a sun hat and drinks
cool water. Then a Hot-or-Cold guessing game, a sorting game with a red HOT
basket and a blue COLD basket, a recap, and a cozy goodbye by the snowy window."""
from lib import *

TITLE = "Hot and Cold with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi! Today, we learn|hot|and cold!"),
    (1, N, "Is it hot?|Or is it cold?"),
    (2, N, "Matt and Bunny go outside.|Look! Snow!"),
    (2, N, "Snow is cold.|Ice is cold.|Ice cream is cold, too!"),
    (2, M, "Brrr! My nose is cold!"),
    (3, N, "When it is cold,|we wear warm clothes.|A hat,|a scarf,|and mittens!"),
    (3, N, "Your turn!|Hug yourself and shiver...|brrr!|Great job!"),
    (4, N, "Now, back inside.|Ahh, nice and warm!"),
    (4, N, "The sun is hot.|Soup is hot.|Cocoa is hot."),
    (4, M, "I see steam! It's hot!"),
    (5, N, "Hot things can hurt.|So we do not touch.|We ask a grown-up to help."),
    (5, M, "I wait for it to cool down."),
    (6, N, "Soup too hot?|Blow on it gently."),
    (6, N, "Your turn!|Blow...|whoo...|whoo...|Great job!"),
    (6, N, "Now it is warm,|not too hot."),
    (6, M, "Yum! Just right!"),
    (7, N, "On a hot, sunny day,|we wear a sun hat,|and drink cool water."),
    (7, M, "Ahh! Nice and cool!"),
    (8, N, "Let's play a game!|Hot or cold?"),
    (8, N, "Look! Ice cream!|Is it hot or cold?|Your turn!"),
    (9, N, "Hmm...|Cold!|Ice cream is cold!"),
    (9, N, "Next, a cup of cocoa.|Hot or cold?|Your turn!"),
    (9, N, "Hmm...|Hot!|Cocoa is hot!"),
    (9, M, "You are so smart!"),
    (10, N, "Let's sort!|Sun,|hot!|Snowman,|cold!|Soup,|hot!|Ice cube,|cold!"),
    (10, M, "We did it!"),
    (11, N, "Let's remember!|Snow and ice are cold.|Sun and soup are hot.|Don't touch hot things.|Wear warm clothes in the cold."),
    (11, M, "Hot and cold, now we know!"),
    (12, N, "Snow outside,|warm and cozy inside."),
    (12, N, "Bye-bye, friends!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

# on-screen words (kept together so translations only swap TXT)
TXT = dict(
    title="Hot and Cold", hook="Hot or cold?", hot="Hot!", cold="Cold!", hotorcold="Is it hot or cold?",
    outside_t="Outside", outside="Let's go outside!", snow="Look! Snow!",
    snow_c="Snow is cold", ice_c="Ice is cold", icecream_c="Ice cream is cold!", nose="Brrr! My nose is cold!",
    snow_w="Snow", ice_w="Ice", icecream_w="Ice cream",
    clothes_t="Warm Clothes", whencold="When it is cold...", warmclothes="We wear warm clothes",
    hat="A hat", scarf="A scarf", mittens="And mittens!",
    yourturn="Your Turn!", shiver="Hug and shiver...", brrr="Brrr!", great="Great job!", great_t="Great Job!",
    inside_t="Inside", inside="Back inside!", warm="Nice and warm!",
    sun_c="The sun is hot", soup_c="Soup is hot", cocoa_c="Cocoa is hot", steam="I see steam! It's hot!",
    sun_w="Sun", soup_w="Soup", cocoa_w="Cocoa",
    careful_t="Be Careful", hurt="Hot things can hurt", notouch="We do not touch", grownup="Ask a grown-up to help",
    wait="I wait for it to cool",
    blow_t="Blow Gently", toohot="Soup too hot?", blowgently="Blow on it gently", blow="Blow...", whoo="Whoo...",
    nowwarm="Now it is warm", nottoo="Not too hot!", justright="Yum! Just right!",
    sunny_t="A Hot Day", hotday="On a hot, sunny day", sunhat="We wear a sun hat", water="And drink cool water",
    cool="Ahh! Nice and cool!",
    game_t="Hot or Cold?", game="Let's play a game!", look_ic="Look! Ice cream!",
    hmm="Hmm...", ic_cold="Ice cream is cold!", next="Next: a cup of cocoa", cocoa_hot="Cocoa is hot!", smart="You are so smart!",
    sort_t="Let's Sort!", sun_n="Sun", snowman_n="Snowman", soup_n="Soup", cube_n="Ice cube", didit="We did it!",
    HOT="HOT", COLD="COLD",
    rem_t="Let's Remember!", rem=["Snow and ice are cold", "Sun and soup are hot", "Don't touch hot things", "Wear warm clothes"],
    short=["Cold", "Hot", "No touch", "Warm clothes"], weknow="Hot and cold, now we know!",
    bye_t="Bye-Bye, Friends!", snowout="Snow outside...", cozy="Warm and cozy inside!", bye="Bye-bye, friends!",
)

# ---------------- small helpers ----------------
def marks(sc, li):
    l = sc["lines"][li]
    return [l["start"] + m for m in l["marks"]]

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

def q_cue(ctx, x, y, k, T, s=1.0):
    """Soft 'your turn' cue: a big pink question mark that breathes."""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 78, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(YT)); c.set_line_width(9); c.stroke()
        text(c, "?", 0, 38, 112, YT)
    glow(ctx, x, y, 130 * s, 0.6 * k, T, "#FFE3EC")
    pop(ctx, x, y, k, s * (1 + 0.06 * math.sin(T * 2 * pi * 0.9)), d)

def act_cue(ctx, x, y, k, T, f, col):
    """'your turn' action badge: a soft colored circle with a white action symbol"""
    if k <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, 110, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill_preserve()
        c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(10); c.stroke()
        f(c)
    glow(ctx, x, y, 170, 0.6 * k, T, "#FFF2B8")
    pop(ctx, x, y, k, 1 + 0.06 * math.sin(T * 2 * pi * 0.9), d)

def label_tag(ctx, x, y, s, col, k, maxw=220, size=44):
    def d(c):
        c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        w = min(c.text_extents(s).x_advance, maxw) + 34
        rrect(c, -w / 2, -32, w, 64, 32); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve()
        c.set_source_rgba(*hexc(col)); c.set_line_width(5); c.stroke()
        fit_text(c, s, 0, 15, size, maxw, col)
    pop(ctx, x, y, k, 1.0, d)

def fly(ctx, t, t0, d, p0, p1, f, s0=1.0, s1=0.6, arc_h=220):
    p = seq(t, t0, d)
    if p <= 0: return 0.0
    e = ease(p)
    x = lerp(p0[0], p1[0], e); y = lerp(p0[1], p1[1], e) - arc_h * math.sin(pi * e)
    if p < 1: draw_at(ctx, x, y, f, lerp(s0, s1, e), 1.0)
    return p

# ---------------- colors and layout ----------------
HOT, COLD = "#E5533D", "#2F8FD8"
GREEN, ORNG, BLUE, PINK, YT, GOLD, TEAL, BROWN, PURP = ("#3FA34D", "#E0742A", "#2F78C4", "#D9467A", "#D9517C",
                                                       "#E89A12", "#1E9AA0", "#9A5B2E", "#8A5CC8")
MX, MS = 170, 0.7
BX, BS = 870, 0.5

# ---------------- Matt and Bunny with clothes ----------------
def matt_dressed(ctx, T, mo, x=MX, s=MS, hat=0.0, scarf=0.0, mitt=0.0, sunhat=0.0, nose=0.0, shiver=0.0,
                 left=0.25, right=0.25, hop=0.0, look=0.0, wave_on=0.0, hold=None):
    jx = shiver * 4 * math.sin(T * 38)
    r = right + (wave_angle(T) - right) * wave_on
    matt(ctx, x + jx, GROUND, s, T, left=left, right=r, mouth=mo, hop=hop, look=look)
    bob = math.sin(T * 2.2) * 4; hx = look * 8
    ctx.save(); ctx.translate(x + jx, GROUND - hop); ctx.scale(s, s); ctx.translate(0, bob)
    if nose > 0:
        ellipse(ctx, hx, -442, 16, 12); ctx.set_source_rgba(*hexc("#F07A8C", 0.85 * nose)); ctx.fill()
    if scarf > 0:
        k = ease_out(scarf)
        ctx.push_group()
        rrect(ctx, -84, -386, 168, 50, 24); fs(ctx, "#E0483F", "#8A2A25", 5)
        for sx in (-44, 0, 44):
            ctx.rectangle(sx - 8, -384, 16, 46); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()
        rrect(ctx, 26, -356, 46, 40 + 100 * k, 18); fs(ctx, "#E0483F", "#8A2A25", 5)
        ctx.rectangle(30, -300 + 100 * k - 40, 38, 14); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, scarf * 1.6))
    if mitt > 0:
        for sx, ang in ((-78, -left), (78, r)):
            ex = sx + math.sin(ang) * 150; ey = -310 + math.cos(ang) * 150
            ctx.save(); ctx.translate(ex, ey); ctx.scale(0.5 + 0.5 * ease_out(mitt), 0.5 + 0.5 * ease_out(mitt))
            ctx.push_group()
            ellipse(ctx, 0, 0, 32, 36); fs(ctx, "#3D7BD8", "#1F4F86", 5)
            ellipse(ctx, (-24 if sx < 0 else 24), -6, 13, 18); fs(ctx, "#3D7BD8", "#1F4F86", 4)
            rrect(ctx, -32, 18, 64, 18, 8); fs(ctx, "#FFFFFF", "#1F4F86", 3)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, mitt * 1.6)); ctx.restore()
    for k, f in ((hat, beanie), (sunhat, sun_hat)):
        if k <= 0: continue
        ctx.save(); ctx.translate(hx * 0.3, -470)
        sc = 0.6 + 0.4 * ease_out(k); ctx.translate(0, -60); ctx.scale(sc, sc); ctx.translate(0, 60 - 40 * (1 - ease_out(k)))
        ctx.push_group(); f(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()
    ctx.restore()
    if hold is not None:
        f, hs = hold
        hx_ = x + jx + (78 + math.sin(r) * 150) * s
        hy_ = GROUND - hop + (-310 + math.cos(r) * 150 + bob) * s
        draw_at(ctx, hx_ + 6, hy_ - 70 * hs, f, hs)

def beanie(c):
    """warm hat in head-local units (head center at origin, radius 135)"""
    c.new_path(); c.arc(0, -80, 150, pi, 2 * pi); c.close_path(); fs(c, "#E0483F", "#8A2A25", 6)
    for i in range(5):
        c.new_path(); c.move_to(-100 + i * 50, -95); c.line_to(-80 + i * 40, -205)
        c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(10); c.stroke()
    rrect(c, -162, -104, 324, 52, 24); fs(c, "#F7F2EA", "#8A2A25", 5)
    c.new_path(); c.arc(0, -238, 38, 0, 2 * pi); fs(c, "#FFFFFF", "#8A2A25", 5)

def sun_hat(c):
    ellipse(c, 0, -92, 240, 46); fs(c, "#F3D27A", "#9A6B2E", 6)
    c.new_path(); c.arc(0, -100, 118, pi, 2 * pi); c.close_path(); fs(c, "#F6DC8E", "#9A6B2E", 6)
    rrect(c, -116, -132, 232, 30, 10); c.set_source_rgba(*hexc("#E0606E")); c.fill()
    c.new_path(); c.arc(80, -118, 22, 0, 2 * pi); fs(c, "#FFB3C6", "#9A6B2E", 3)

def bunny_t(ctx, T, x=BX, s=BS, hop=0.0, wave=None, scarf=0.0, shiver=0.0):
    jx = shiver * 3 * math.sin(T * 36 + 1)
    bunny(ctx, x + jx, GROUND, s, T, wave=wave, hop=hop, flip=True)
    if scarf > 0:
        bob = math.sin(T * 2.2 + 1.3) * 4
        ctx.save(); ctx.translate(x + jx, GROUND - hop); ctx.scale(-s, s); ctx.translate(0, bob)
        ctx.push_group()
        rrect(ctx, -78, -228, 156, 40, 20); fs(ctx, "#FF8FB1", "#B0476A", 5)
        rrect(ctx, 30, -205, 40, 30 + 70 * ease_out(scarf), 16); fs(ctx, "#FF8FB1", "#B0476A", 5)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, scarf * 1.6)); ctx.restore()

# ---------------- settings ----------------
_rng = np.random.default_rng(28)
SNOW = [(float(x), float(y), float(r), float(sp)) for x, y, r, sp in
        zip(_rng.uniform(0, 1080, 60), _rng.uniform(0, 1920, 60), _rng.uniform(5, 12, 60), _rng.uniform(40, 90, 60))]

def snowfall(ctx, T, x0=0, x1=1080, y0=0, y1=1920, a=0.9, n=60):
    for i, (x, y, r, sp) in enumerate(SNOW[:n]):
        xx = x0 + (x + 25 * math.sin(T * 0.8 + i)) % (x1 - x0)
        yy = y0 + (y + T * sp) % (y1 - y0)
        ctx.new_path(); ctx.arc(xx, yy, r, 0, 2 * pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()

def pine(ctx, x, y, s):
    rrect(ctx, x - 14 * s, y - 30 * s, 28 * s, 60 * s, 6 * s); fs(ctx, "#8A5B3A", lw=3)
    for i, (w, hh) in enumerate(((120, 0), (95, -70), (70, -135))):
        yy = y - 20 * s + hh * s
        ctx.new_path(); ctx.move_to(x - w * s, yy); ctx.line_to(x, yy - 110 * s); ctx.line_to(x + w * s, yy); ctx.close_path()
        ctx.set_source_rgba(*hexc("#3E8E5A")); ctx.fill()
        ctx.new_path(); ctx.move_to(x - w * 0.55 * s, yy - 50 * s); ctx.line_to(x, yy - 110 * s); ctx.line_to(x + w * 0.55 * s, yy - 50 * s)
        ctx.curve_to(x + 20 * s, yy - 40 * s, x - 20 * s, yy - 60 * s, x - w * 0.55 * s, yy - 50 * s); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()

def snowy_yard(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc("#BFDDF7")[:3]); g.add_color_stop_rgb(1, *hexc("#F2F8FF")[:3])
    ctx.set_source(g); ctx.paint()
    for r, a in ((130, 0.15), (95, 0.25)):
        ctx.new_path(); ctx.arc(930, 330, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF1C2", a)); ctx.fill()
    ctx.new_path(); ctx.arc(930, 330, 70, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFF4CF")); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1280); ctx.curve_to(300, 1180, 650, 1220, 1080, 1250)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#E6F0FB")); ctx.fill()
    for x, y, s in ((60, 1290, 1.0), (300, 1250, 0.75), (720, 1255, 0.8), (1020, 1280, 1.05)):
        pine(ctx, x, y, s)
    # little snowy house far away
    rrect(ctx, 470, 1170, 130, 95, 6); fs(ctx, "#F2C79A", "#9A6B45", 3)
    ctx.new_path(); ctx.move_to(455, 1180); ctx.line_to(535, 1110); ctx.line_to(615, 1180); ctx.close_path(); fs(ctx, "#FFFFFF", "#9AA8B8", 3)
    rrect(ctx, 520, 1205, 30, 30, 4); ctx.set_source_rgba(*hexc("#FFD97A")); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1390); ctx.curve_to(300, 1350, 700, 1370, 1080, 1400)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#FAFDFF")); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1620); ctx.curve_to(350, 1590, 700, 1610, 1080, 1630)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#EAF3FC")); ctx.fill()
    snowfall(ctx, T)

def cozy_room(ctx, T, snow=1.0):
    ctx.set_source_rgba(*hexc("#F8DFC2")); ctx.paint()
    for i in range(12):
        ctx.rectangle(i * 96 + 30, 0, 36, 1400); ctx.set_source_rgba(*hexc("#F3D3B0", 0.55)); ctx.fill()
    # window with snow outside (right side)
    wx, wy, ww, wh = 640, 740, 360, 400
    rrect(ctx, wx - 22, wy - 22, ww + 44, wh + 44, 24); fs(ctx, "#C98C5A", "#7A5236", 5)
    ctx.save(); rrect(ctx, wx, wy, ww, wh, 12); ctx.clip()
    g = cairo.LinearGradient(0, wy, 0, wy + wh)
    g.add_color_stop_rgb(0, *hexc("#A9CCEE")[:3]); g.add_color_stop_rgb(1, *hexc("#E4F0FB")[:3])
    ctx.set_source(g); ctx.paint()
    pine(ctx, wx + 90, wy + 340, 0.8); pine(ctx, wx + 270, wy + 360, 0.65)
    ctx.new_path(); ctx.move_to(wx, wy + 330); ctx.curve_to(wx + 120, wy + 300, wx + 240, wy + 320, wx + ww, wy + 310)
    ctx.line_to(wx + ww, wy + wh); ctx.line_to(wx, wy + wh); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    if snow > 0: snowfall(ctx, T, wx, wx + ww, wy, wy + wh, 0.95 * snow, 30)
    ctx.restore()
    ctx.rectangle(wx + ww / 2 - 8, wy, 16, wh); ctx.rectangle(wx, wy + wh / 2 - 8, ww, 16)
    ctx.set_source_rgba(*hexc("#C98C5A")); ctx.fill()
    rrect(ctx, wx - 40, wy + wh + 10, ww + 80, 30, 12); fs(ctx, "#D9A06A", "#7A5236", 4)
    for sx in (wx - 70, wx + ww + 30):   # soft curtains
        rrect(ctx, sx, wy - 50, 40, wh + 90, 20); fs(ctx, "#F28C7A", "#B0473A", 4)
    # a framed heart picture on the left wall
    rrect(ctx, 150, 760, 170, 150, 14); fs(ctx, "#FFF8EE", "#9A6B45", 8)
    heart(ctx, 235, 838, 38); ctx.set_source_rgba(*hexc("#FF8FA8")); ctx.fill()
    # floor and rug
    ctx.rectangle(0, 1380, W, H - 1380); ctx.set_source_rgba(*hexc("#D9A878")); ctx.fill()
    for i in range(1, 8):
        ctx.rectangle(0, 1380 + i * 70, W, 4); ctx.set_source_rgba(*hexc("#B98656", 0.6)); ctx.fill()
    ctx.rectangle(0, 1372, W, 14); ctx.set_source_rgba(*hexc("#B98656")); ctx.fill()
    ellipse(ctx, 540, 1560, 460, 95); ctx.set_source_rgba(*hexc("#E8735E")); ctx.fill()
    ellipse(ctx, 540, 1560, 380, 70); ctx.set_source_rgba(*hexc("#F4A07E")); ctx.fill()

def sunflower(c, T, g=1.0):
    if g <= 0: return
    hh = 380 * ease_out(min(1, g * 1.3))
    c.new_path(); c.move_to(0, 0); c.line_to(0, -hh); c.set_source_rgba(*hexc("#4E9F3D")); c.set_line_width(18); c.stroke()
    for sgn, yy in ((-1, 0.3), (1, 0.5)):
        if hh > 380 * yy: ellipse(c, sgn * 50, -hh * yy, 56, 22, sgn * 0.5); c.set_source_rgba(*hexc("#5DB34B")); c.fill()
    bl = ease_out(max(0, (g - 0.3) / 0.7))
    if bl > 0:
        c.save(); c.translate(0, -hh); c.rotate(T * 0.2)
        for k in range(14):
            a = k * 2 * pi / 14
            ellipse(c, 70 * bl * math.cos(a), 70 * bl * math.sin(a), 40 * bl, 17 * bl, a); fs(c, "#FFD23F", lw=3)
        c.new_path(); c.arc(0, 0, 48 * bl, 0, 2 * pi); fs(c, "#9A5B2E", lw=4)
        for k in range(7):
            a = k * 2 * pi / 7
            c.new_path(); c.arc(26 * bl * math.cos(a), 26 * bl * math.sin(a), 5 * bl, 0, 2 * pi); c.set_source_rgba(*hexc("#6E3F1E")); c.fill()
        c.restore()

def summer_yard(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc("#FFE08A")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF6DE")[:3])
    ctx.set_source(g); ctx.paint()
    ctx.save(); ctx.translate(900, 380); ctx.rotate(T * 0.15)
    for i in range(12):
        ctx.rotate(pi / 6); ctx.new_path(); ctx.move_to(-22, 150); ctx.line_to(0, 230); ctx.line_to(22, 150); ctx.close_path()
        ctx.set_source_rgba(*hexc("#FFC93C", 0.8)); ctx.fill()
    ctx.restore()
    for r, a in ((190, 0.18), (150, 0.28)):
        ctx.new_path(); ctx.arc(900, 380, r, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFD95A", a)); ctx.fill()
    ctx.new_path(); ctx.arc(900, 380, 120, 0, 2 * pi); ctx.set_source_rgba(*hexc("#FFCF3F")); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 1300); ctx.curve_to(300, 1220, 700, 1240, 1080, 1290)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#B5DE8C")); ctx.fill()
    for x in (60, 980):
        draw_at(ctx, x, 1420, lambda c: sunflower(c, T, 1.0), 0.75)
    ctx.new_path(); ctx.move_to(0, 1420); ctx.curve_to(300, 1380, 700, 1400, 1080, 1430)
    ctx.line_to(1080, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc("#8FCF6A")); ctx.fill()
    for i in range(18):
        x = 40 + (i * 61) % 1020; y = 1600 + (i * 47) % 260
        for k in range(5):
            a = k * 2 * pi / 5
            ctx.new_path(); ctx.arc(x + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, 2 * pi)
            ctx.set_source_rgba(*hexc(("#FFFFFF", "#FFB3C6", "#FFE36E")[i % 3])); ctx.fill()
        ctx.new_path(); ctx.arc(x, y, 6, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()

def split_room(ctx, T):
    """warm side on the left, cool side on the right, wooden floor"""
    g = cairo.LinearGradient(0, 0, 0, 1400)
    g.add_color_stop_rgb(0, *hexc("#FFCFA0")[:3]); g.add_color_stop_rgb(1, *hexc("#FFF0DC")[:3])
    ctx.save(); ctx.rectangle(0, 0, 540, 1400); ctx.clip(); ctx.set_source(g); ctx.paint()
    ctx.translate(60, 150); ctx.rotate(T * 0.12)
    for i in range(10):
        ctx.rotate(pi / 5); ctx.new_path(); ctx.move_to(-40, 0); ctx.line_to(0, 900); ctx.line_to(40, 0); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.22); ctx.fill()
    ctx.restore()
    g2 = cairo.LinearGradient(0, 0, 0, 1400)
    g2.add_color_stop_rgb(0, *hexc("#B9DCFA")[:3]); g2.add_color_stop_rgb(1, *hexc("#EEF7FF")[:3])
    ctx.save(); ctx.rectangle(540, 0, 540, 1400); ctx.clip(); ctx.set_source(g2); ctx.paint()
    snowfall(ctx, T, 540, 1080, 0, 1400, 0.85, 30)
    ctx.restore()
    ctx.new_path(); ctx.move_to(540, 0)
    for y in range(0, 1401, 100):
        ctx.line_to(540 + 14 * math.sin(y / 100 * pi + T), y)
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(12); ctx.stroke()
    ctx.rectangle(0, 1380, W, H - 1380); ctx.set_source_rgba(*hexc("#E2BD92")); ctx.fill()
    for i in range(1, 8):
        ctx.rectangle(0, 1380 + i * 70, W, 4); ctx.set_source_rgba(*hexc("#C49A6C", 0.6)); ctx.fill()
    ctx.rectangle(0, 1372, W, 14); ctx.set_source_rgba(*hexc("#C49A6C")); ctx.fill()

# ---------------- props (drawn around the origin, about 200-260 px tall) ----------------
def steam(c, T, x, y, k, n=3, h=120, gap=38):
    if k <= 0: return
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * gap
        p = (T * 0.6 + i * 0.33) % 1.0
        c.new_path()
        for j in range(13):
            yy = y - j * h / 12
            c.line_to(xx + 12 * math.sin(j * 0.9 - T * 4 + i), yy)
        a = k * (0.85 - 0.3 * p)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgba(*hexc("#B9A9C8", 0.45 * a)); c.set_line_width(18); c.stroke_preserve()
        c.set_source_rgba(1, 1, 1, a); c.set_line_width(11); c.stroke()

def mug(c, T, st=1.0, col="#E0533D"):
    c.new_path(); c.arc(84, 0, 40, -pi / 2, pi / 2); c.set_source_rgba(*hexc("#8A2A25", 0.6)); c.set_line_width(26); c.stroke()
    c.new_path(); c.arc(84, 0, 40, -pi / 2, pi / 2); c.set_source_rgba(*hexc(col)); c.set_line_width(18); c.stroke()
    rrect(c, -85, -90, 170, 180, 32); fs(c, col, "#8A2A25", 6)
    ellipse(c, 0, -84, 78, 16); fs(c, "#7A4A2E", "#8A2A25", 4)
    heart(c, 0, 5, 30); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    steam(c, T, 0, -110, st)

def soup(c, T, st=1.0):
    c.new_path(); c.move_to(110, 120); c.line_to(150, -10)
    c.set_source_rgba(*hexc("#8E99A6")); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.arc(0, -10, 130, 0, pi); c.close_path(); fs(c, "#4FA3E8", "#1F5F96", 6)
    rrect(c, -50, 110, 100, 22, 10); fs(c, "#3A8BD0", "#1F5F96", 4)
    ellipse(c, 0, -10, 130, 26); fs(c, "#FFF3E0", "#1F5F96", 5)
    ellipse(c, 0, -10, 112, 18); c.set_source_rgba(*hexc("#F2A541")); c.fill()
    for dx, dy, col in ((-50, -12, "#E8603F"), (10, -6, "#5DB34B"), (55, -14, "#E8603F"), (-15, -18, "#FFE07A")):
        c.new_path(); c.arc(dx, dy, 9, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill()
    for i in range(3):
        c.new_path(); c.arc(-60 + i * 60, 50, 10, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    steam(c, T, 0, -40, st, n=3, h=130, gap=50)

def icecream(c):
    c.new_path(); c.move_to(-62, -20); c.line_to(62, -20); c.line_to(0, 150); c.close_path(); fs(c, "#E8B46A", "#9A6B2E", 6)
    c.save(); c.new_path(); c.move_to(-62, -20); c.line_to(62, -20); c.line_to(0, 150); c.close_path(); c.clip()
    c.set_source_rgba(*hexc("#B9853F")); c.set_line_width(5)
    for i in range(-4, 5):
        c.new_path(); c.move_to(i * 30 - 80, -20); c.line_to(i * 30 + 80, 150); c.stroke()
        c.new_path(); c.move_to(i * 30 + 80, -20); c.line_to(i * 30 - 80, 150); c.stroke()
    c.restore()
    c.new_path(); c.arc(0, -55, 66, 0, 2 * pi); fs(c, "#FF9EC0", "#B0476A", 6)
    c.new_path(); c.arc(0, -135, 54, 0, 2 * pi); fs(c, "#FFF6E8", "#B0907A", 6)
    for dx, dy, col in ((-30, -60, "#5DB8E8"), (20, -40, "#FFE07A"), (25, -80, "#8FD18A"), (-20, -140, "#FF9EC0"), (18, -120, "#5DB8E8")):
        rrect(c, dx - 9, dy - 4, 18, 8, 4); c.set_source_rgba(*hexc(col)); c.fill()
    c.new_path(); c.arc(0, -198, 17, 0, 2 * pi); fs(c, "#E0483F", "#8A2A25", 4)
    c.new_path(); c.arc(-24, -78, 14, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.5); c.fill()

def icecube(c):
    rrect(c, -90, -90, 180, 180, 34); fs(c, "#CDEBFF", "#4F8FC8", 7)
    rrect(c, -64, -64, 128, 128, 24); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    c.new_path(); c.move_to(-50, -40); c.line_to(-50, 30); c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(14)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    star(c, 48, -48, 18); c.set_source_rgba(1, 1, 1, 0.95); c.fill()

def snowflake(c, r=90, col="#4F9FE0"):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6):
        a = i * pi / 3
        ca, sa = math.cos(a), math.sin(a)
        c.new_path(); c.move_to(0, 0); c.line_to(r * ca, r * sa)
        for f in (0.5, 0.78):
            bx, by = r * f * ca, r * f * sa
            for d in (-0.6, 0.6):
                c.move_to(bx, by); c.line_to(bx + 0.28 * r * math.cos(a + d), by + 0.28 * r * math.sin(a + d))
        c.set_source_rgba(*hexc(col)); c.set_line_width(r * 0.13); c.stroke()
    c.new_path(); c.arc(0, 0, r * 0.16, 0, 2 * pi); c.set_source_rgba(*hexc(col)); c.fill()

def sunp(c, T=0.0, r=85):
    c.save(); c.rotate(T * 0.3)
    for i in range(10):
        c.rotate(pi / 5); c.new_path(); c.move_to(-16, r + 10); c.line_to(0, r + 50); c.line_to(16, r + 10); c.close_path()
        c.set_source_rgba(*hexc("#FFB52E")); c.fill()
    c.restore()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); fs(c, "#FFD23F", "#E89A12", 6)
    c.new_path(); c.arc(-28, -30, 18, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.5); c.fill()

def snowman(c, T=0.0):
    """friendly snowman, origin near the middle (about 360 px tall)"""
    c.save(); c.translate(0, 170)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sgn in (-1, 1):
        c.new_path(); c.move_to(sgn * 55, -215); c.line_to(sgn * 130, -265 + 8 * math.sin(T * 2))
        c.move_to(sgn * 110, -255); c.line_to(sgn * 125, -290)
        c.set_source_rgba(*hexc("#8A5B3A")); c.set_line_width(10); c.stroke()
    c.new_path(); c.arc(0, -80, 90, 0, 2 * pi); fs(c, "#FFFFFF", "#9AA8B8", 6)
    c.new_path(); c.arc(0, -205, 66, 0, 2 * pi); fs(c, "#FFFFFF", "#9AA8B8", 6)
    for yy in (-225, -195, -100):
        c.new_path(); c.arc(0, yy, 8, 0, 2 * pi); c.set_source_rgba(*hexc("#4A4A5A")); c.fill()
    c.new_path(); c.arc(0, -305, 52, 0, 2 * pi); fs(c, "#FFFFFF", "#9AA8B8", 6)
    rrect(c, -66, -270, 132, 26, 12); fs(c, "#2F8FD8", "#1F4F86", 4)
    rrect(c, 22, -258, 28, 60, 10); fs(c, "#2F8FD8", "#1F4F86", 4)
    for ex in (-18, 18):
        c.new_path(); c.arc(ex, -318, 7, 0, 2 * pi); c.set_source_rgba(*hexc("#3A3348")); c.fill()
    c.new_path(); c.move_to(0, -308); c.line_to(42, -298); c.line_to(0, -294); c.close_path(); c.set_source_rgba(*hexc("#FF8A3D")); c.fill()
    c.new_path(); c.arc(0, -300, 22, pi * 0.25, pi * 0.75); c.set_source_rgba(*hexc("#3A3348")); c.set_line_width(5); c.stroke()
    for ex in (-30, 30):
        c.new_path(); c.arc(ex, -292, 9, 0, 2 * pi); c.set_source_rgba(*hexc("#F28C9B", 0.5)); c.fill()
    c.restore()

def glass(c):
    c.new_path(); c.move_to(-55, -90); c.line_to(55, -90); c.line_to(44, 90); c.line_to(-44, 90); c.close_path()
    c.set_source_rgba(*hexc("#E6F6FF", 0.9)); c.fill_preserve(); c.set_source_rgba(*hexc("#4F8FC8")); c.set_line_width(6); c.stroke()
    c.new_path(); c.move_to(-50, -40); c.line_to(50, -40); c.line_to(44, 86); c.line_to(-44, 86); c.close_path()
    c.set_source_rgba(*hexc("#7CC6EE")); c.fill()
    rrect(c, -28, -20, 34, 34, 8); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
    c.new_path(); c.move_to(20, -125); c.line_to(10, 60); c.set_source_rgba(*hexc("#FF8FB1")); c.set_line_width(10); c.stroke()

def handsoff(c):
    """open hand with a soft 'no touching' ring"""
    rrect(c, -50, -30, 100, 110, 36); fs(c, SKIN, SKIN_D, 5)
    for i, (dx, hh) in enumerate(((-36, 80), (-12, 95), (12, 95), (36, 80))):
        rrect(c, dx - 11, -30 - hh, 22, hh + 20, 11); fs(c, SKIN, SKIN_D, 4)
    rrect(c, -78, -10, 22, 70, 11); c.save(); c.translate(-62, 10); c.rotate(0.5); rrect(c, -11, -40, 22, 70, 11); fs(c, SKIN, SKIN_D, 4); c.restore()
    c.new_path(); c.arc(0, -10, 130, 0, 2 * pi); c.set_source_rgba(*hexc("#E0606E")); c.set_line_width(20); c.stroke()
    c.new_path(); c.move_to(-92, -102); c.line_to(92, 82); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def clock(c, T=0.0):
    c.new_path(); c.arc(0, 0, 90, 0, 2 * pi); fs(c, "#FFFFFF", "#8A5CC8", 8)
    for i in range(12):
        a = i * pi / 6
        c.new_path(); c.arc(72 * math.cos(a), 72 * math.sin(a), 5, 0, 2 * pi); c.set_source_rgba(*hexc("#8A5CC8")); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ang, ln, lw in ((T * 0.3, 40, 10), (T * 2.0, 62, 7)):
        c.new_path(); c.move_to(0, 0); c.line_to(ln * math.sin(ang), -ln * math.cos(ang))
        c.set_source_rgba(*hexc("#3A3348")); c.set_line_width(lw); c.stroke()

def wind(c, T, k=1.0):
    """gentle blowing swirls going to the right"""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, (dy, ln) in enumerate(((-40, 150), (0, 190), (40, 140))):
        p = (T * 1.6 + i * 0.3) % 1.0
        x0 = -90 + 40 * p
        c.new_path(); c.move_to(x0, dy)
        c.curve_to(x0 + ln * 0.4, dy - 20, x0 + ln * 0.7, dy + 20, x0 + ln, dy)
        c.arc(x0 + ln, dy - 16, 16, pi / 2, pi * 2.2)
        c.set_source_rgba(1, 1, 1, k * (0.9 - 0.4 * p)); c.set_line_width(14); c.stroke()

def table(ctx, x=540, y=1290, w=520):
    for lx in (x - w / 2 + 40, x + w / 2 - 70):
        rrect(ctx, lx, y + 20, 30, GROUND - y - 20, 8); fs(ctx, "#B97B4E", "#7A5236", 4)
    rrect(ctx, x - w / 2, y - 10, w, 44, 16); fs(ctx, "#D69A66", "#7A5236", 5)
    rrect(ctx, x - w / 2 + 20, y - 18, w - 40, 14, 7); ctx.set_source_rgba(*hexc("#FFF6E8")); ctx.fill()

def basket(c, col, label):
    rrect(c, -130, -150, 260, 150, 36); fs(c, col, "#3A3348", 6)
    c.save(); rrect(c, -130, -150, 260, 150, 36); c.clip()
    for i in range(-6, 7):
        c.new_path(); c.move_to(i * 40, -150); c.line_to(i * 40 + 60, 0); c.set_source_rgba(1, 1, 1, 0.18); c.set_line_width(10); c.stroke()
    c.restore()
    rrect(c, -142, -168, 284, 34, 16); fs(c, col, "#3A3348", 5)
    fit_text(c, label, 0, -55, 64, 220, "#FFFFFF")

def hotcold_card(c, col, f, T):
    c.new_path(); c.arc(0, 0, 100, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(10); c.stroke()
    draw_at(c, 0, 0, lambda cc: f(cc, T), 0.62)

def icon_hot(c, T=0.0): sunp(c, T, 80)
def icon_cold(c, T=0.0): snowflake(c, 105, COLD)
def icon_soup(c, T=0.0): draw_at(c, 0, 30, lambda cc: soup(cc, T, 1.0), 0.85)
def icon_noto(c, T=0.0): draw_at(c, 0, 10, handsoff, 0.85)
def icon_hat(c, T=0.0): draw_at(c, 0, 150, beanie, 0.7)
REM_ICONS = [icon_cold, icon_soup, icon_noto, icon_hat]
REMCOL = [COLD, HOT, PINK, PURP]

def icon_card(c, f, col, T, r=150, lit=0.0):
    c.new_path(); c.arc(6, 10, r, 0, 2 * pi); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
    c.set_source_rgba(*hexc(col)); c.set_line_width(10 + 4 * lit); c.stroke()
    draw_at(c, 0, 0, lambda cc: f(cc, T), r / 135)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    T = sc["start"] + t
    s = sc["scene"]; L = sc["lines"]
    mo = mouth_at(sc, t)
    T0 = T - t
    dur = sc["dur"]
    if s == 1:
        # hook: steaming cocoa on the warm side, ice cream on the cool side
        m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2)
        split_room(ctx, T)
        hk = max(beat(t, [m1[1]], 1.4), beat(t, [m2[0]], 1.4)); ck = max(beat(t, [m1[2]], 1.4), beat(t, [m2[1]], 1.4))
        glow(ctx, 360, 930, 230, 0.7 * kfrom(t, 0.0, 0.4) + 0.3 * hk, T, "#FFE0B0")
        glow(ctx, 770, 930, 230, 0.7 * kfrom(t, 0.0, 0.4) + 0.3 * ck, T, "#DDEFFF")
        pop(ctx, 360, 930 + 10 * math.sin(T * 2), kfrom(t, 0.0, 0.45), 1.3 + 0.08 * hk, lambda c: mug(c, T, 1.0))
        pop(ctx, 770, 965 + 10 * math.sin(T * 2 + 1), kfrom(t, 0.25, 0.45), 1.1 + 0.08 * ck, icecream)
        if t > m1[1]: sparkles(ctx, T, T0 + m1[1], 360, 930, 160, n=6, life=1.6)
        if t > m1[2]: sparkles(ctx, T, T0 + m1[2], 770, 930, 160, n=6, life=1.6)
        title(ctx, TXT["title"], t, HOT)
        pills(ctx, t, [(TXT["hook"], PURP, 0.2, m1[1] - 0.05), (TXT["hot"], HOT, m1[1], m1[2] - 0.05),
                       (TXT["cold"], COLD, m1[2], s2 - 0.05), (TXT["hotorcold"], PURP, s2, dur + 1)], y=650)
        matt_dressed(ctx, T, mo, wave_on=(1.0 - ramp(t, L[1]["start"] + 0.4, L[1]["start"] + 0.9)), look=0.4,
                     hop=hop_at(t, m1[1], 10, 1.0), right=0.25 + 1.6 * hk)
        bunny_t(ctx, T, hop=hop_at(t, 1.6, 14, 1.2) + hop_at(t, m1[2], 12, 1.0),
                wave=2.2 + 0.3 * math.sin(T * 5) if t < 2.8 else None)
    elif s == 2:
        # snowy yard: snow, ice and ice cream are cold
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        snowy_yard(ctx, T)
        title(ctx, TXT["outside_t"], t, COLD)
        pills(ctx, t, [(TXT["outside"], COLD, 0.3, m0[1] - 0.05), (TXT["snow"], COLD, m0[1], s1 - 0.05),
                       (TXT["snow_c"], COLD, m1[0], m1[1] - 0.05), (TXT["ice_c"], COLD, m1[1], m1[2] - 0.05),
                       (TXT["icecream_c"], COLD, m1[2], s2 - 0.05), (TXT["nose"], PINK, s2, dur + 1)], y=650)
        bk = kfrom(t, m0[1] - 0.1, 0.5) * (1 - ramp(t, s1 - 0.4, s1))
        glow(ctx, 540, 960, 180, bk, T, "#FFFFFF")
        pop(ctx, 540, 960, bk, 1.4, lambda c: snowflake(c, 100, COLD), 1.0)
        for j, (f, x, sc_, lab) in enumerate(((lambda c: snowflake(c, 90, COLD), 395, 1.1, TXT["snow_w"]),
                                              (icecube, 600, 1.0, TXT["ice_w"]), (icecream, 805, 0.8, TXT["icecream_w"]))):
            k = kfrom(t, m1[j] - 0.1, 0.45)
            if k <= 0: continue
            lit = beat(t, [m1[j] + 0.1], 1.2)
            if lit > 0: glow(ctx, x, 980, 130, lit, T, "#DDEFFF")
            pop(ctx, x, 980 + 8 * math.sin(T * 2 + j), k, sc_ * (1 + 0.06 * lit), f)
            label_tag(ctx, x, 1165, lab, COLD, k)
        sh = ramp(t, s2, s2 + 0.3) * (1 - ramp(t, dur - 0.6, dur - 0.2))
        matt_dressed(ctx, T, mo, look=0.5, nose=ramp(t, s2, s2 + 0.4), shiver=sh, left=0.25 - 0.4 * sh, right=0.25 - 0.4 * sh,
                     hop=hop_at(t, m0[1], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[1], 14, 1.2) + hop_at(t, m1[2], 10, 1.0), shiver=sh)
    elif s == 3:
        # warm clothes: hat, scarf, mittens; your turn: hug yourself and shiver, brrr!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
        snowy_yard(ctx, T)
        titles(ctx, t, [(TXT["clothes_t"], PURP, 0.0), (TXT["yourturn"], YT, s1), (TXT["great_t"], GREEN, m1[3])])
        pills(ctx, t, [(TXT["whencold"], COLD, 0.3, m0[1] - 0.05), (TXT["warmclothes"], PURP, m0[1], m0[2] - 0.05),
                       (TXT["hat"], HOT, m0[2], m0[3] - 0.05), (TXT["scarf"], HOT, m0[3], m0[4] - 0.05),
                       (TXT["mittens"], COLD, m0[4], s1 - 0.05), (TXT["yourturn"], YT, s1, m1[1] - 0.05),
                       (TXT["shiver"], COLD, m1[1], m1[2] - 0.05), (TXT["brrr"], COLD, m1[2], m1[3] - 0.05),
                       (TXT["great"], PINK, m1[3], dur + 1)], y=650)
        # the clothes pop up in a row, then hop onto Matt
        def scarf_icon(c):
            rrect(c, -110, -30, 220, 60, 28); fs(c, "#E0483F", "#8A2A25", 5)
            for sx in (-55, 0, 55):
                c.rectangle(sx - 10, -28, 20, 56); c.set_source_rgba(1, 1, 1, 0.75); c.fill()
            rrect(c, 40, 0, 56, 120, 22); fs(c, "#E0483F", "#8A2A25", 5)
        def mitt_icon(c):
            for sx in (-60, 60):
                ellipse(c, sx, 0, 48, 58); fs(c, "#3D7BD8", "#1F4F86", 5)
                ellipse(c, sx - 36 if sx < 0 else sx + 36, -10, 18, 26); fs(c, "#3D7BD8", "#1F4F86", 4)
                rrect(c, sx - 48, 34, 96, 28, 12); fs(c, "#FFFFFF", "#1F4F86", 4)
        row = ((lambda c: draw_at(c, 0, 120, beanie, 0.8), 400, 1000), (scarf_icon, 600, 990), (mitt_icon, 810, 1000))
        for j, (f, x, y) in enumerate(row):
            k = kfrom(t, m0[2 + j] - 0.1, 0.45) * (1 - ramp(t, m0[2 + j] + 0.9, m0[2 + j] + 1.3))
            glow(ctx, x, y, 120, k, T, "#FFF2B8")
            pop(ctx, x, y, k, 0.95, f)
        hat = ramp(t, m0[2] + 0.8, m0[2] + 1.2); scarf = ramp(t, m0[3] + 0.8, m0[3] + 1.2); mitt = ramp(t, m0[4] + 0.8, m0[4] + 1.2)
        for j, ta in enumerate(m0[2:5]):
            if t > ta + 1.1: sparkles(ctx, T, T0 + ta + 1.1, (MX, MX, MX)[j], (1100, 1250, 1350)[j], 90, n=5, life=1.2)
        # your turn: a snowflake badge
        yk = kfrom(t, m1[1] - 0.1, 0.4) * (1 - ramp(t, m1[3] - 0.2, m1[3]))
        act_cue(ctx, 540, 1000, yk, T, lambda c: snowflake(c, 70, "#FFFFFF"), COLD)
        if t > m1[3]: sparkles(ctx, T, T0 + m1[3], 540, 1000, 200, n=10, life=2.0)
        sh = ramp(t, m1[1], m1[1] + 0.3) * (1 - ramp(t, m1[3], m1[3] + 0.3))
        matt_dressed(ctx, T, mo, look=0.5, hat=hat, scarf=scarf, mitt=mitt, shiver=sh,
                     left=0.25 - 0.45 * sh, right=0.25 - 0.45 * sh, hop=hop_at(t, m1[3], 12, 1.2))
        bunny_t(ctx, T, scarf=scarf, shiver=sh, hop=hop_at(t, m0[3] + 1.0, 12, 1.0) + hop_at(t, m1[3], 14, 1.2))
    elif s == 4:
        # back inside: the sun, soup and cocoa are hot; steam!
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]
        cozy_room(ctx, T)
        glow(ctx, 540, 1100, 520, 0.35 * kfrom(t, m0[1], 0.8), T, "#FFD9A0")
        title(ctx, TXT["inside_t"], t, HOT)
        pills(ctx, t, [(TXT["inside"], HOT, 0.3, m0[1] - 0.05), (TXT["warm"], ORNG, m0[1], s1 - 0.05),
                       (TXT["sun_c"], HOT, m1[0], m1[1] - 0.05), (TXT["soup_c"], HOT, m1[1], m1[2] - 0.05),
                       (TXT["cocoa_c"], HOT, m1[2], s2 - 0.05), (TXT["steam"], ORNG, s2, dur + 1)], y=650)
        stk = 1.0 + 0.6 * beat(t, [s2], 2.0)
        for j, (f, x, y, sc_, lab) in enumerate(((lambda c: sunp(c, T, 80), 395, 975, 0.95, TXT["sun_w"]),
                                                 (lambda c: soup(c, T, stk), 605, 1010, 0.8, TXT["soup_w"]),
                                                 (lambda c: mug(c, T, stk), 815, 1000, 0.85, TXT["cocoa_w"]))):
            k = kfrom(t, m1[j] - 0.1, 0.45)
            if k <= 0: continue
            lit = beat(t, [m1[j] + 0.1], 1.2) + (0.5 * beat(t, [s2], 2.0) if j else 0)
            if lit > 0: glow(ctx, x, y, 130, min(1, lit), T, "#FFE0B0")
            pop(ctx, x, y + 8 * math.sin(T * 2 + j), k, sc_, f)
            label_tag(ctx, x, 1175, lab, HOT, k)
        matt_dressed(ctx, T, mo, look=0.5, left=0.25 + 1.8 * beat(t, [m0[1]], 1.6), right=0.25 + 1.8 * beat(t, [m0[1]], 1.6) + 1.3 * ramp(t, s2, s2 + 0.3),
                     hop=hop_at(t, m0[1], 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[1], 12, 1.2) + hop_at(t, s2, 10, 1.0))
    elif s == 5:
        # be careful: hot things can hurt; we don't touch; ask a grown-up; wait for it to cool
        m0 = marks(sc, 0); s1 = L[1]["start"]
        cozy_room(ctx, T)
        title(ctx, TXT["careful_t"], t, PINK)
        pills(ctx, t, [(TXT["hurt"], HOT, 0.3, m0[1] - 0.05), (TXT["notouch"], PINK, m0[1], m0[2] - 0.05),
                       (TXT["grownup"], PURP, m0[2], s1 - 0.05), (TXT["wait"], PURP, s1, dur + 1)], y=650)
        table(ctx)
        cool = ramp(t, s1 + 0.5, dur - 0.5)
        draw_at(ctx, 540, 1170, lambda c: mug(c, T, 1.0 - 0.7 * cool), 1.0)
        hk = kfrom(t, m0[1] - 0.1, 0.45) * (1 - ramp(t, m0[2] - 0.3, m0[2]))
        glow(ctx, 540, 930, 150, hk, T, "#FFE3EC")
        pop(ctx, 540, 930, hk, 0.8, handsoff)
        gk = kfrom(t, m0[2] - 0.1, 0.45) * (1 - ramp(t, s1 - 0.3, s1))
        if gk > 0:
            glow(ctx, 540, 930, 150, gk, T, "#F1E6FF")
            pop(ctx, 540, 930 + 6 * math.sin(T * 2), gk, 1.0, lambda c: (heart(c, 0, 0, 70), c.set_source_rgba(*hexc("#FF8FA8")), c.fill()))
        ck = kfrom(t, s1 - 0.1, 0.45)
        pop(ctx, 540, 930, ck, 0.9, lambda c: clock(c, T))
        if t > dur - 1.4: sparkles(ctx, T, T0 + dur - 1.4, 540, 1120, 120, n=6, life=1.4)
        matt_dressed(ctx, T, mo, look=0.6, left=0.25, right=0.25 + 0.5 * ramp(t, m0[1], m0[1] + 0.3) * (1 - ramp(t, m0[2], m0[2] + 0.3)),
                     hop=hop_at(t, s1, 8, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[2], 10, 1.0))
    elif s == 6:
        # blow gently on the soup: whoo, whoo; now it is warm, just right
        m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; s3 = L[3]["start"]
        cozy_room(ctx, T)
        titles(ctx, t, [(TXT["blow_t"], TEAL, 0.0), (TXT["yourturn"], YT, s1), (TXT["great_t"], GREEN, m1[4])])
        pills(ctx, t, [(TXT["toohot"], HOT, 0.3, m0[1] - 0.05), (TXT["blowgently"], TEAL, m0[1], s1 - 0.05),
                       (TXT["yourturn"], YT, s1, m1[1] - 0.05), (TXT["blow"], TEAL, m1[1], m1[2] - 0.05),
                       (TXT["whoo"], TEAL, m1[2], m1[4] - 0.05), (TXT["great"], PINK, m1[4], s2 - 0.05),
                       (TXT["nowwarm"], ORNG, s2, L[2]["start"] + L[2]["marks"][1] - 0.05),
                       (TXT["nottoo"], ORNG, L[2]["start"] + L[2]["marks"][1], s3 - 0.05), (TXT["justright"], PINK, s3, dur + 1)], y=650)
        table(ctx)
        blows = [m0[1] + 0.3, m1[2], m1[3]]
        st = 1.0 - 0.25 * ramp(t, blows[0], blows[0] + 0.8) - 0.25 * ramp(t, blows[1], blows[1] + 0.8) - 0.25 * ramp(t, blows[2], blows[2] + 0.8)
        draw_at(ctx, 560, 1230, lambda c: soup(c, T, st), 0.95)
        bw = max(beat(t, [blows[0]], 1.4), beat(t, [blows[1]], 0.9), beat(t, [blows[2]], 0.9))
        if bw > 0: draw_at(ctx, 360, 1110, lambda c: wind(c, T, bw), 1.0, bw)
        yk = kfrom(t, m1[1] - 0.1, 0.4) * (1 - ramp(t, m1[4] - 0.2, m1[4]))
        act_cue(ctx, 560, 930, yk, T, lambda c: draw_at(c, -10, 0, lambda cc: wind(cc, T, 1.0), 0.8), TEAL)
        if t > m1[4]: sparkles(ctx, T, T0 + m1[4], 560, 980, 200, n=10, life=2.0)
        if t > s3: floating_hearts(ctx, T, T0 + s3, 560, 1050, n=5, life=2.2)
        matt_dressed(ctx, T, mo, look=0.7, right=0.25 + 1.0 * ramp(t, s3, s3 + 0.3), hop=hop_at(t, m1[4], 10, 1.2) + hop_at(t, s3, 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m1[4], 12, 1.2) + hop_at(t, s3, 10, 1.0))
    elif s == 7:
        # a hot sunny day: sun hat and cool water
        m0 = marks(sc, 0); s1 = L[1]["start"]
        summer_yard(ctx, T)
        title(ctx, TXT["sunny_t"], t, ORNG)
        pills(ctx, t, [(TXT["hotday"], HOT, 0.3, m0[1] - 0.05), (TXT["sunhat"], ORNG, m0[1], m0[2] - 0.05),
                       (TXT["water"], COLD, m0[2], s1 - 0.05), (TXT["cool"], COLD, s1, dur + 1)], y=650)
        hk = kfrom(t, m0[1] - 0.1, 0.45) * (1 - ramp(t, m0[1] + 0.9, m0[1] + 1.3))
        glow(ctx, 540, 990, 140, hk, T, "#FFF2B8")
        pop(ctx, 540, 1090, hk, 0.8, sun_hat)
        wk = kfrom(t, m0[2] - 0.1, 0.45) * (1 - ramp(t, m0[2] + 0.9, m0[2] + 1.3))
        glow(ctx, 540, 990, 140, wk, T, "#DDEFFF")
        pop(ctx, 540, 990, wk, 1.1, glass)
        hat = ramp(t, m0[1] + 0.8, m0[1] + 1.2)
        holdk = t > m0[2] + 1.0
        if t > m0[1] + 1.1: sparkles(ctx, T, T0 + m0[1] + 1.1, MX, 1080, 90, n=5, life=1.2)
        if t > s1: floating_hearts(ctx, T, T0 + s1, 520, 1150, n=4, life=2.2)
        matt_dressed(ctx, T, mo, look=0.5, sunhat=hat, right=0.25 + 1.7 * ramp(t, m0[2] + 0.8, m0[2] + 1.1),
                     hold=(glass, 0.55) if holdk else None, hop=hop_at(t, s1, 10, 1.0))
        bunny_t(ctx, T, hop=hop_at(t, m0[1] + 1.0, 12, 1.0) + hop_at(t, s1, 12, 1.0))
    elif s in (8, 9):
        # Hot or Cold game: guess, then the item flies to the right card
        split_room(ctx, T)
        HX, CX, CY = 390, 745, 1130
        IY = 880
        if s == 8:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1)
            titles(ctx, t, [(TXT["game_t"], PURP, 0.0), (TXT["yourturn"], YT, m1[2])])
            pills(ctx, t, [(TXT["game"], PURP, 0.3, m0[1] - 0.05), (TXT["hook"], PURP, m0[1], s1 - 0.05),
                           (TXT["look_ic"], COLD, s1, m1[1] - 0.05), (TXT["hotorcold"], PURP, m1[1], m1[2] - 0.05),
                           (TXT["yourturn"], YT, m1[2], dur + 1)], y=650)
            hlit = beat(t, [m0[1] + 0.2], 0.8); clit = beat(t, [m0[1] + 0.9], 0.8)
            k = kfrom(t, s1 - 0.1, 0.5)
            glow(ctx, 540, IY, 140, k, T, "#FFFFFF")
            pop(ctx, 540, IY + 8 * math.sin(T * 2), k, 0.85, icecream)
            q_cue(ctx, 585, CY, kfrom(t, m1[2] - 0.1, 0.5), T, 0.8)
        else:
            m0 = marks(sc, 0); s1 = L[1]["start"]; m1 = marks(sc, 1); s2 = L[2]["start"]; m2 = marks(sc, 2); s3 = L[3]["start"]
            titles(ctx, t, [(TXT["yourturn"], YT, 0.0), (TXT["great_t"], GREEN, m0[1]), (TXT["yourturn"], YT, m1[2]),
                            (TXT["great_t"], GREEN, m2[1])])
            pills(ctx, t, [(TXT["hmm"], YT, 0.2, m0[1] - 0.05), (TXT["cold"], COLD, m0[1], m0[2] - 0.05),
                           (TXT["ic_cold"], COLD, m0[2], s1 - 0.05), (TXT["next"], HOT, s1, m1[1] - 0.05),
                           (TXT["hook"], PURP, m1[1], m1[2] - 0.05), (TXT["yourturn"], YT, m1[2], s2 - 0.05),
                           (TXT["hmm"], YT, s2, m2[1] - 0.05), (TXT["hot"], HOT, m2[1], m2[2] - 0.05),
                           (TXT["cocoa_hot"], HOT, m2[2], s3 - 0.05), (TXT["smart"], PINK, s3, dur + 1)], y=650)
            q_cue(ctx, 585, CY, (1 - ramp(t, m0[1] - 0.3, m0[1])) + kfrom(t, m1[2] - 0.1, 0.5) * (1 - ramp(t, m2[1] - 0.3, m2[1])), T, 0.8)
            if t < m0[1]: pop(ctx, 540, IY + 8 * math.sin(T * 2), 1.0, 0.85, icecream)
            fly(ctx, t, m0[1], 0.9, (540, IY), (CX, CY), icecream, 0.85, 0.3, 160)
            if s1 - 0.1 < t < m2[1]:
                k = kfrom(t, s1 - 0.1, 0.5)
                glow(ctx, 540, IY, 140, k, T, "#FFFFFF")
                pop(ctx, 540, IY + 8 * math.sin(T * 2), k, 1.0, lambda c: mug(c, T, 1.0))
            fly(ctx, t, m2[1], 0.9, (540, IY), (HX, CY), lambda c: mug(c, T, 1.0), 1.0, 0.3, 160)
            hlit = beat(t, [m2[1] + 0.9], 1.4); clit = beat(t, [m0[1] + 0.9], 1.4)
            if t > m0[1] + 0.9: sparkles(ctx, T, T0 + m0[1] + 0.9, CX, CY, 150, n=8, life=1.6)
            if t > m2[1] + 0.9: sparkles(ctx, T, T0 + m2[1] + 0.9, HX, CY, 150, n=8, life=1.6)
            if t > s3: floating_hearts(ctx, T, T0 + s3, 540, 1250, n=5, life=2.4)
        for x, col, f, lab, lit in ((HX, HOT, icon_hot, TXT["HOT"], hlit), (CX, COLD, icon_cold, TXT["COLD"], clit)):
            if lit > 0: glow(ctx, x, CY, 150, lit, T, "#FFF2B8")
            draw_at(ctx, x, CY, lambda c, col=col, f=f: hotcold_card(c, col, f, T), 0.85 + 0.08 * lit)
            label_tag(ctx, x, CY + 112, lab, col, 1.0, size=48)
        if s == 8:
            matt_dressed(ctx, T, mo, look=0.5, hop=hop_at(t, 0.4, 10, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, s1, 12, 1.0))
        else:
            matt_dressed(ctx, T, mo, look=0.5, wave_on=ramp(t, s3, s3 + 0.3) * (1 - ramp(t, dur - 0.8, dur - 0.4)),
                         hop=hop_at(t, m0[1] + 0.9, 12, 1.0) + hop_at(t, m2[1] + 0.9, 12, 1.0))
            bunny_t(ctx, T, hop=hop_at(t, m0[1] + 0.9, 14, 1.0) + hop_at(t, m2[1] + 0.9, 14, 1.0) + hop_at(t, s3 + 0.3, 12, 1.0))
    elif s == 10:
        # sorting game: HOT basket and COLD basket
        m0 = marks(sc, 0); s1 = L[1]["start"]
        split_room(ctx, T)
        title(ctx, TXT["sort_t"], t, PURP)
        items = [(lambda c: sunp(c, T, 80), TXT["sun_n"], 1, 1.1), (snowman, TXT["snowman_n"], 0, 0.75),
                 (lambda c: soup(c, T, 1.0), TXT["soup_n"], 1, 0.95), (icecube, TXT["cube_n"], 0, 1.05)]
        pl = [(TXT["sort_t"], PURP, 0.3, m0[1] - 0.05)]
        for j, (f, nm, hot, sz) in enumerate(items):
            a, b = m0[1 + 2 * j], m0[2 + 2 * j]
            nxt = m0[3 + 2 * j] - 0.05 if j < 3 else s1 - 0.05
            pl += [(nm + "...", PURP, a, b - 0.05), (TXT["hot"] if hot else TXT["cold"], HOT if hot else COLD, b, nxt)]
        pl.append((TXT["didit"], PINK, s1, dur + 1))
        pills(ctx, t, pl, y=650)
        HB, CB = 400, 680
        hl = 0.0; cl = 0.0
        for j, (f, nm, hot, sz) in enumerate(items):
            a, b = m0[1 + 2 * j], m0[2 + 2 * j]
            if a - 0.1 < t < b:
                k = kfrom(t, a - 0.1, 0.45)
                glow(ctx, 540, 960, 150, k, T, "#FFFFFF")
                pop(ctx, 540, 960 + 8 * math.sin(T * 2), k, sz, f)
            fly(ctx, t, b, 0.8, (540, 960), (HB if hot else CB, 1360), f, sz, sz * 0.45, 120)
            lt = beat(t, [b + 0.8], 1.0)
            if hot: hl = max(hl, lt)
            else: cl = max(cl, lt)
            if t > b + 0.8: sparkles(ctx, T, T0 + b + 0.8, HB if hot else CB, 1300, 110, n=6, life=1.2)
        for x, col, lab, lit in ((HB, HOT, TXT["HOT"], hl), (CB, COLD, TXT["COLD"], cl)):
            if lit > 0: glow(ctx, x, 1400, 160, lit, T, "#FFF2B8")
            draw_at(ctx, x, 1500, lambda c, col=col, lab=lab: basket(c, col, lab), 0.85 + 0.05 * lit)
        if t > s1: floating_hearts(ctx, T, T0 + s1, 540, 1150, n=6, life=2.4)
        arms = beat(t, [m0[2], m0[6]], 0.8)
        matt_dressed(ctx, T, mo, look=0.5, left=0.25 + 1.9 * ramp(t, s1, s1 + 0.3), right=0.25 + 1.5 * arms + 1.9 * ramp(t, s1, s1 + 0.3),
                     hop=hop_at(t, s1, 12, 1.2))
        bunny_t(ctx, T, hop=beat_hop(t, [m0[4] + 0.8, m0[8] + 0.8], 14) + hop_at(t, s1, 12, 1.2),
                wave=(2.2 + 0.3 * math.sin(T * 5)) if beat(t, [m0[4], m0[8]], 1.0) > 0.2 else None)
    elif s == 11:
        # recap: four cards one by one
        m0 = marks(sc, 0); s1 = L[1]["start"]
        split_room(ctx, T)
        title(ctx, TXT["rem_t"], t, PINK)
        PX = [(200, 900), (420, 830), (660, 830), (880, 900)]
        for j in range(4):
            k = kfrom(t, m0[j + 1] - 0.1, 0.45)
            if k <= 0: continue
            lit = beat(t, [m0[j + 1] + 0.2], 0.9) + 0.3 * ramp(t, s1, s1 + 0.4)
            x, y0 = PX[j]; y = y0 + 6 * math.sin(T * 2 + j)
            if lit > 0: glow(ctx, x, y, 120, min(1, lit), T, "#FFF2B8")
            pop(ctx, x, y, k, 0.62 + 0.04 * min(1, lit), lambda c, j=j: icon_card(c, REM_ICONS[j], REMCOL[j], T, 150, min(1, lit)))
            label_tag(ctx, x, y0 + 135, TXT["short"][j], REMCOL[j], k, maxw=215, size=42)
        items = [(TXT["rem_t"], PINK, 0.3, m0[1] - 0.15)]
        items += [(TXT["rem"][j], REMCOL[j], m0[j + 1] - 0.1, (m0[j + 2] - 0.05) if j < 3 else s1 - 0.05) for j in range(4)]
        items.append((TXT["weknow"], GREEN, s1, dur + 1))
        pills(ctx, t, items, y=650)
        if t > s1: floating_hearts(ctx, T, T0 + s1, 540, 1200, n=5, life=2.4)
        up = ramp(t, s1, s1 + 0.3)
        matt_dressed(ctx, T, mo, look=0.4, left=0.25 + 1.9 * up, right=0.25 + 1.9 * up,
                     hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, m0[1:5], 10))
        bunny_t(ctx, T, hop=hop_at(t, s1, 12, 1.4) + beat_hop(t, m0[1:5], 10))
    else:
        # goodbye: snow outside the window, cozy inside with cocoa
        m0 = marks(sc, 0); s1 = L[1]["start"]
        cozy_room(ctx, T, snow=1.0)
        title(ctx, TXT["bye_t"], t, HOT)
        pills(ctx, t, [(TXT["snowout"], COLD, 0.3, m0[1] - 0.05), (TXT["cozy"], HOT, m0[1], s1 - 0.05),
                       (TXT["bye"], PINK, s1, dur + 1)], y=650)
        wl = beat(t, [m0[0] + 0.3], 1.8)
        if wl > 0: glow(ctx, 820, 940, 240, wl, T, "#FFFFFF")
        table(ctx, 540, 1300, 420)
        draw_at(ctx, 470, 1210, lambda c: mug(c, T, 0.8), 0.6)
        draw_at(ctx, 610, 1210, lambda c: mug(c, T, 0.8, "#3D7BD8"), 0.6)
        if t > m0[1]: glow(ctx, 540, 1180, 220, 0.5 * kfrom(t, m0[1], 0.8), T, "#FFD9A0")
        floating_hearts(ctx, T, T0 + s1, 540, 1000, n=6, life=3.0)
        if t > s1 + 3.0: floating_hearts(ctx, T, T0 + s1 + 3.0, 540, 1000, n=6, life=3.0)
        matt_dressed(ctx, T, mo, wave_on=ramp(t, s1 - 0.3, s1), look=0.4, hop=hop_at(t, m0[1], 10, 1.0))
        bunny_t(ctx, T, wave=(2.2 + 0.3 * math.sin(T * 5)) if t > s1 - 0.3 else None, hop=hop_at(t, m0[1], 12, 1.0))
