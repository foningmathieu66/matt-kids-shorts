"""Episode 4: Shapes with Matt (circle, square, triangle)."""
from lib import *

TITLE = "Shapes with Matt"
N, M = "af_heart", "am_michael"   # narrator, Matt
# (scene, voice, text). Last scene must be Matt's goodbye line.
# "Your turn" questions end a scene; the answer opens the next scene in the same setting,
# so the scene change gives children a calm pause to answer.
LINES = [
    (1, N, "Hello, friends! This is Matt."),
    (1, M, "Hi there! Today, let's learn three shapes:|circle,|square,|and triangle!"),
    (1, N, "Bunny is here to learn with us, too."),
    (2, N, "Our first shape is a circle.|A circle goes round and round."),
    (2, N, "A circle has no corners. It can roll!"),
    (2, N, "Here are two shapes.|Can you point to the circle?"),
    (3, N, "Let's see.|Yes! You found the circle!"),
    (3, M, "Round and round! I love circles!"),
    (3, N, "A ball is a circle,|and a cookie is a circle, too. Yum!"),
    (4, N, "Our next shape is a square."),
    (4, N, "A square has four sides.|One,|two,|three,|four!"),
    (4, N, "A square has corners, too.|Can you count the corners with Matt?"),
    (5, M, "Ready?|One,|two,|three,|four corners!"),
    (5, N, "Great counting!"),
    (5, N, "A window is a square,|and a gift box is a square, too."),
    (6, N, "Our third shape is a triangle."),
    (6, N, "A triangle has three sides.|One,|two,|three!"),
    (6, N, "It looks like a little mountain.|Can you say triangle with Matt?"),
    (7, M, "One, two, three.|Triangle!"),
    (7, N, "Great job! You said triangle!"),
    (7, N, "A pizza slice is a triangle,|and a party hat is, too!"),
    (7, M, "Triangles are fun!"),
    (8, N, "Let's play a matching game!|Circle,|square,|and triangle."),
    (8, N, "Where does the ball go?|In the circle!"),
    (9, N, "Where does the gift box go?|In the square!"),
    (9, N, "And the pizza slice?|In the triangle!"),
    (9, M, "We did it! Every shape has a home."),
    (10, N, "Now let's build a little house with shapes!"),
    (10, N, "A square for the house,|a triangle for the roof,|and a circle for the window!"),
    (10, M, "Look! We made a house!"),
    (11, N, "Let's remember!|Circle,|square,|and triangle!"),
    (11, N, "Shapes are all around us. What shapes can you find today?"),
    (11, M, "Circle, square, triangle! I know my shapes!"),
    (12, N, "Thank you for learning shapes with Matt and Bunny!"),
    (12, M, "Keep learning, and remember to be kind! See you next time!"),
]

ORG, ORG_T = "#F08A3C", "#D9702A"     # circle
BLU = "#3D8BD9"                        # square
GRN, GRN_T = "#5CBF6A", "#3E9E4C"     # triangle
TEAL = "#2BA597"
GOLD = "#FFD45A"
WOOD, WOOD_D = "#C98B55", "#A86F42"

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

def pulse(t, a, b):
    if a <= t < b:
        return 1 + 0.08 * math.sin(2 * pi * 1.0 * (t - a)) * ramp(t, a, a + 0.3)
    return 1.0

def glow(ctx, x, y, r, col, t, a, b):
    if not (a <= t < b): return
    k = ramp(t, a, a + 0.4) * (1 - ramp(t, b - 0.3, b))
    for rr, al in ((1.35, 0.12), (1.15, 0.18)):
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
        ctx.set_source_rgba(*hexc((GOLD, "#FFB3C6", "#9FD8FF")[i % 3], 0.9 * math.sin(p * pi))); ctx.fill()

def hop_at(t, t0, amp=18, dur=1.6):
    if t < t0 or t > t0 + dur: return 0.0
    return abs(math.sin((t - t0) * pi / 0.5)) * amp * (1 - ramp(t, t0 + dur - 0.3, t0 + dur))

def matt_wave(ctx, sc, t, T, x, s, a, b):
    on = ramp(t, a, a + 0.5) * (1 - ramp(t, b, b + 0.5))
    matt(ctx, x, GROUND, s, T, right=0.25 + (wave_angle(T) - 0.25) * on, mouth=mouth_at(sc, t))

# ---------------- shapes (drawn around the origin) ----------------
def tri_pts(r):
    return [(-r * 1.15, r * 0.8), (0, -r * 1.1), (r * 1.15, r * 0.8)]   # bottom-left, apex, bottom-right
def sq_pts(r):
    return [(-r, -r), (r, -r), (r, r), (-r, r)]

def shape_path(ctx, kind, r):
    if kind == "c":
        ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi)
    elif kind == "s":
        rrect(ctx, -r, -r, 2 * r, 2 * r, r * 0.1)
    else:
        p = tri_pts(r); ctx.new_path(); ctx.move_to(*p[0])
        for q in p[1:]: ctx.line_to(*q)
        ctx.close_path()

SHAPE_COL = {"c": ORG, "s": BLU, "t": GRN}
def shape(ctx, kind, r, col=None, lw=6):
    shape_path(ctx, kind, r); fs(ctx, col or SHAPE_COL[kind], lw=lw)
    hx, hy = {"c": (-0.4, -0.42), "s": (-0.55, -0.55), "t": (-0.28, 0.12)}[kind]
    ellipse(ctx, r * hx, r * hy, r * 0.11, r * 0.2, 0.55); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()

def edges(kind, r):
    p = sq_pts(r) if kind == "s" else tri_pts(r)
    return [(p[i], p[(i + 1) % len(p)]) for i in range(len(p))]

def centroid(kind, r):
    return (0, 0) if kind == "s" else (0, r * 0.5 / 3)

def side_line(ctx, p0, p1, k, alpha=1.0):
    if k <= 0 or alpha <= 0: return
    k = min(1, k)
    ex, ey = p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.move_to(*p0); ctx.line_to(ex, ey)
    ctx.set_source_rgba(*hexc(GOLD, alpha)); ctx.set_line_width(20); ctx.stroke()

def badge(ctx, x, y, label, k, col, alpha=1.0, r=38):
    if k <= 0 or alpha <= 0: return
    def d(c):
        c.new_path(); c.arc(0, 0, r, 0, 2 * pi); c.set_source_rgba(1, 1, 1, 0.97); c.fill_preserve()
        c.set_source_rgba(*hexc(col)); c.set_line_width(6); c.stroke()
        text(c, label, 0, r * 0.47, r * 1.3, col)
    pop(ctx, x, y, k, 1.0, d, alpha)

def outward(kind, r, px, py, dist):
    cx, cy = centroid(kind, r); dx, dy = px - cx, py - cy; n = math.hypot(dx, dy) or 1
    return px + dx / n * dist, py + dy / n * dist

# ---------------- props ----------------
def ball_d(rot=0.0):
    def d(c):
        c.new_path(); ball(c, 0, 0, 55, pi * 0.5 + rot)
    return d

def cookie(ctx, r=60):
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * pi); fs(ctx, "#E3B071", "#A8743F")
    ctx.new_path(); ctx.arc(0, 0, r * 0.82, 0, 2 * pi); ctx.set_source_rgba(*hexc("#EDC48A", 0.6)); ctx.fill()
    for x, y in ((-0.35, -0.3), (0.3, -0.38), (0.05, 0.05), (-0.42, 0.28), (0.38, 0.25), (0.0, 0.5)):
        ellipse(ctx, x * r, y * r, r * 0.1, r * 0.08, x); ctx.set_source_rgba(*hexc("#6B4A3A")); ctx.fill()

def window(ctx, r=70):
    rrect(ctx, -r, -r, 2 * r, 2 * r, 10); fs(ctx, "#FFFFFF", "#8A7F78")
    rrect(ctx, -r * 0.8, -r * 0.8, r * 1.6, r * 1.6, 6); ctx.set_source_rgba(*hexc("#BFE6FF")); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(r * 0.13)
    ctx.new_path(); ctx.move_to(0, -r * 0.8); ctx.line_to(0, r * 0.8); ctx.stroke()
    ctx.new_path(); ctx.move_to(-r * 0.8, 0); ctx.line_to(r * 0.8, 0); ctx.stroke()
    ellipse(ctx, -r * 0.45, -r * 0.5, r * 0.1, r * 0.2, 0.6); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()

def gift(ctx, r=60):
    rrect(ctx, -r, -r, 2 * r, 2 * r, r * 0.1); fs(ctx, "#B57EDC")
    ctx.rectangle(-r * 0.15, -r, r * 0.3, 2 * r); ctx.set_source_rgba(*hexc(GOLD)); ctx.fill()
    ctx.rectangle(-r, -r * 0.15, 2 * r, r * 0.3); ctx.fill()
    for sx in (-1, 1):
        ellipse(ctx, sx * r * 0.32, -r * 1.12, r * 0.32, r * 0.18, sx * 0.4); fs(ctx, GOLD, lw=4)
    ctx.new_path(); ctx.arc(0, -r * 1.05, r * 0.13, 0, 2 * pi); fs(ctx, "#F2B21E", lw=4)

def pizza(ctx, r=60):
    p = tri_pts(r)
    ctx.new_path(); ctx.move_to(*p[0]); ctx.line_to(*p[1]); ctx.line_to(*p[2]); ctx.close_path(); fs(ctx, "#FFD36A", "#C98A00")
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.move_to(p[0][0] + 4, p[0][1]); ctx.line_to(p[2][0] - 4, p[2][1])
    ctx.set_source_rgba(*hexc("#D89A55")); ctx.set_line_width(r * 0.3); ctx.stroke()
    for x, y in ((0, -0.2), (-0.4, 0.38), (0.4, 0.38)):
        ctx.new_path(); ctx.arc(x * r, y * r, r * 0.17, 0, 2 * pi); ctx.set_source_rgba(*hexc("#D9534F")); ctx.fill()

def party_hat(ctx, r=70):
    p = tri_pts(r)
    def path():
        ctx.new_path(); ctx.move_to(*p[0]); ctx.line_to(*p[1]); ctx.line_to(*p[2]); ctx.close_path()
    path(); fs(ctx, "#FF8FB1")
    ctx.save(); path(); ctx.clip()
    ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(r * 0.16)
    for i in range(-3, 4):
        ctx.new_path(); ctx.move_to(i * r * 0.55 - r, r); ctx.line_to(i * r * 0.55 + r, -r * 1.2); ctx.stroke()
    ctx.restore()
    ctx.new_path(); ctx.arc(0, p[1][1], r * 0.2, 0, 2 * pi); fs(ctx, GOLD, lw=4)

def table(ctx, top):
    for lx in (320, 734):
        rrect(ctx, lx, top + 20, 26, GROUND - top - 20, 8); fs(ctx, WOOD_D)
    rrect(ctx, 260, top, 560, 36, 14); fs(ctx, WOOD)

def card(kind, word, tcol):
    def d(ctx):
        rrect(ctx, -125, -160, 250, 320, 36); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(SHAPE_COL[kind])); ctx.set_line_width(9); ctx.stroke()
        ctx.save(); ctx.translate(0, -40); shape(ctx, kind, 62 if kind != "t" else 58); ctx.restore()
        text(ctx, word, 0, 105, 50, tcol)
    return d

def bunny_wave(T):
    return 1.2 + 0.3 * math.sin(T * 2 * pi * 0.8)

# ---------------- scenes ----------------
def draw_scene(ctx, sc, t):
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    T = sc["start"] + t
    background(ctx, T)
    s = sc["scene"]; L = sc["lines"]; D = sc["dur"]
    if s == 1:
        title(ctx, "Shapes with Matt", t, TEAL)
        mk = marks(sc, 1)
        for i, (kind, x) in enumerate((("c", 260), ("s", 540), ("t", 820))):
            pop(ctx, x, 770 + math.sin(T * 1.4 + i) * 8, kfrom(t, mk[i + 1] - 0.1, 0.5), 1.0,
                lambda c, kind=kind: shape(c, kind, 88 if kind != "t" else 82))
        matt_wave(ctx, sc, t, T, 470, 1.0, 1.0, L[1]["start"] + 1.5)
        bk = kfrom(t, L[2]["start"] - 0.2, 0.6)
        if bk > 0:
            bunny(ctx, 860, GROUND, 0.78, T, wave=bunny_wave(T) if t > L[2]["start"] + 0.3 else None)

    elif s in (2, 3):
        title(ctx, "Circle", t, ORG_T)
        TOP = 1040
        table(ctx, TOP)
        R = 140
        if s == 2:
            ck = kfrom(t, L[0]["start"] + 0.2, 0.6)
            m1 = marks(sc, 0)[1]
            trace = ramp(t, m1, m1 + 2.2)
            rp = ramp(t, L[1]["start"] + 1.0, L[1]["start"] + L[1]["dur"] + 0.6)
            dx = 120 * math.sin(2 * pi * rp)
            q0 = L[2]["start"]
            mv = ease(ramp(t, q0 - 0.2, q0 + 0.8))
            cx = 540 + dx - 150 * mv; scl = 1 - 0.25 * mv
            sq_k = kfrom(t, q0 + 0.3, 0.6); sq_a = 1
            wait = (marks(sc, 2)[1] + 1.2, D + 1)
            ps = pulse(t, *wait)
            hm = 0
        else:
            ck = 1; trace = 0; dx = 0
            mv = ease(ramp(t, L[1]["start"], L[1]["start"] + 1.0))
            cx = 390 + 150 * mv; scl = 0.75 + 0.1 * mv
            sq_k = 1; sq_a = 1 - ramp(t, L[1]["start"] - 0.4, L[1]["start"] + 0.2)
            wait = (-1, marks(sc, 0)[1])
            ps = pulse(t, 0, wait[1]) if t < wait[1] else 1.0
            hm = hop_at(t, L[1]["start"] + 0.2, 20, L[1]["dur"])
        cr = R * scl
        cy = TOP - cr
        glow(ctx, cx, cy, cr * 1.05, ORG, t, *wait)
        if ck > 0:
            g = (0.55 + 0.45 * ease_out(ck)) * ps
            ctx.save(); ctx.translate(cx, cy); ctx.scale(g, g)
            ctx.push_group(); shape(ctx, "c", cr)
            ctx.save(); ctx.rotate(dx / R); star(ctx, 0, -cr * 0.55, cr * 0.2); fs(ctx, GOLD, lw=4); ctx.restore()
            if 0 < trace:
                ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
                ctx.arc(0, 0, cr, -pi / 2, -pi / 2 + 2 * pi * trace)
                ctx.set_source_rgba(*hexc(GOLD, 1 - ramp(t, m1 + 2.6, m1 + 3.2))); ctx.set_line_width(18); ctx.stroke()
            ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, ck * 1.6)); ctx.restore()
            if 0 < trace < 1:
                a = -pi / 2 + 2 * pi * trace
                star(ctx, cx + cr * math.cos(a), cy + cr * math.sin(a), 24, T); fs(ctx, "#FFFFFF", GOLD, 4)
        pop(ctx, 700, TOP - 100, sq_k, 1.0, lambda c: shape(c, "s", 100), sq_a)
        if s == 3:
            sparkles(ctx, T, sc["start"] + marks(sc, 0)[1] + 0.1, cx, cy, 170)
            mk = marks(sc, 2)
            pop(ctx, 330, TOP - 55, kfrom(t, mk[0]), 1.0, ball_d(0.15 * math.sin(T * 1.2)))
            pop(ctx, 740, TOP - 58, kfrom(t, mk[1]), 1.0, cookie)
        point = ramp(t, wait[0] - 0.8, wait[0] - 0.3) * (1 - ramp(t, D - 0.6, D)) if s == 2 else 0
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + 1.2 * point, mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 885, GROUND, 0.78, T, hop=hm * 0.8, wave=(1.3 if hm > 0 else None))

    elif s in (4, 5):
        title(ctx, "Square", t, BLU)
        R = 135; cx, cy = 540, 830
        ek = edges("s", R)
        if s == 4:
            sk = kfrom(t, L[0]["start"] + 0.3, 0.6)
            mk = marks(sc, 1)
            side_k = [ramp(t, mk[i + 1] - 0.05, mk[i + 1] + 0.55) for i in range(4)]
            side_a = 1 - ramp(t, L[2]["start"], L[2]["start"] + 0.5)
            dots_k = kfrom(t, L[2]["start"] + 0.4, 0.5)
            wait = (marks(sc, 2)[1] + 1.0, D + 1)
            num_k = [0] * 4; num_a = 0; mv = 0
        else:
            sk = 1; side_k = [0] * 4; side_a = 0; dots_k = 1
            wait = (-1, marks(sc, 0)[1])
            mk = marks(sc, 0)
            num_k = [kfrom(t, mk[i + 1] - 0.05) for i in range(4)]
            num_a = 1 - ramp(t, L[2]["start"] - 0.3, L[2]["start"] + 0.3)
            mv = 0
        ps = pulse(t, *wait) if s == 4 else (pulse(t, 0, wait[1]) if t < wait[1] else 1.0)
        glow(ctx, cx, cy, R * 1.3, BLU, t, *wait)
        pop(ctx, cx, cy + math.sin(T * 1.2) * 5, sk, 1.0, lambda c: shape(c, "s", R))
        ctx.save(); ctx.translate(cx, cy + math.sin(T * 1.2) * 5)
        for i, (p0, p1) in enumerate(ek):
            side_line(ctx, p0, p1, side_k[i], side_a)
        for i, (p0, p1) in enumerate(ek):
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            bx, by = outward("s", R, mx, my, 72)
            badge(ctx, bx, by, str(i + 1), kfrom(t, marks(sc, 1)[i + 1] if s == 4 else 1e9), BLU, side_a)
        for i, (px, py) in enumerate(sq_pts(R)):
            dr = 22 * ps * (1 + 0.35 * num_k[i] * (1 - ramp(t, (mk[i + 1] if s == 5 else 0) + 0.3, (mk[i + 1] if s == 5 else 0) + 0.8)))
            if dots_k > 0:
                ctx.new_path(); ctx.arc(px, py, dr * ease_out(dots_k), 0, 2 * pi); fs(ctx, GOLD, "#C98A00", 4)
            bx, by = outward("s", R, px, py, 78)
            badge(ctx, bx, by, str(i + 1), num_k[i], BLU, num_a)
        ctx.restore()
        hm = 0; hb = 0; point = 0
        if s == 4:
            point = ramp(t, marks(sc, 2)[1] - 0.2, marks(sc, 2)[1] + 0.3) * (1 - ramp(t, D - 0.6, D))
        else:
            sparkles(ctx, T, sc["start"] + L[1]["start"] + 0.2, cx, cy, 200)
            mk2 = marks(sc, 2)
            pop(ctx, 410, 1160, kfrom(t, mk2[0]), 1.0, window)
            pop(ctx, 680, 1170, kfrom(t, mk2[1]), 1.0, gift)
            hb = hop_at(t, mk2[1] + 0.3, 16, 1.4)
            point = ramp(t, mk[1] - 0.3, mk[1]) * (1 - ramp(t, L[1]["start"], L[1]["start"] + 0.5))
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + 1.2 * point, mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 885, GROUND, 0.78, T, hop=hb, wave=(1.3 if hb > 0 else None))

    elif s in (6, 7):
        title(ctx, "Triangle", t, GRN_T)
        R = 140; cx, cy = 540, 850
        ek = edges("t", R)
        if s == 6:
            tk = kfrom(t, L[0]["start"] + 0.3, 0.6)
            mk = marks(sc, 1)
            side_k = [ramp(t, mk[i + 1] - 0.05, mk[i + 1] + 0.55) for i in range(3)]
            side_a = 1 - ramp(t, L[2]["start"] + 0.2, L[2]["start"] + 0.8)
            wait = (marks(sc, 2)[1] + 1.2, D + 1)
            hm = 0
        else:
            tk = 1; side_k = [0] * 3; side_a = 0; mk = [0] * 4
            wait = (-1, marks(sc, 0)[1])
            hm = hop_at(t, marks(sc, 0)[1], 20, 1.5) + hop_at(t, L[3]["start"] + 0.1, 20, L[3]["dur"])
        ps = pulse(t, *wait) if s == 6 else (pulse(t, 0, wait[1]) if t < wait[1] else 1.0)
        glow(ctx, cx, cy + 20, R * 1.25, GRN, t, *wait)
        yb = math.sin(T * 1.2) * 5
        if tk > 0:
            ctx.save(); ctx.translate(cx, cy + yb); ctx.scale(ps, ps)
            pop(ctx, 0, 0, tk, 1.0, lambda c: shape(c, "t", R))
            for i, (p0, p1) in enumerate(ek):
                side_line(ctx, p0, p1, side_k[i], side_a)
                mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
                bx, by = outward("t", R, mx, my, 70)
                badge(ctx, bx, by, str(i + 1), kfrom(t, mk[i + 1]) if s == 6 else 0, GRN_T, side_a)
            ctx.restore()
        if s == 7:
            sparkles(ctx, T, sc["start"] + marks(sc, 0)[1] + 0.1, cx, cy, 180)
            mk2 = marks(sc, 2)
            pop(ctx, 410, 1175, kfrom(t, mk2[0]), 1.0, pizza)
            pop(ctx, 680, 1170 + math.sin(T * 1.6) * 4, kfrom(t, mk2[1]), 1.0, party_hat)
        up = 0
        if s == 7:
            up = ramp(t, marks(sc, 0)[1] - 0.1, marks(sc, 0)[1] + 0.3) * (1 - ramp(t, L[1]["start"] + 0.5, L[1]["start"] + 1.0))
            up = max(up, ramp(t, L[3]["start"], L[3]["start"] + 0.4))
        matt(ctx, 185, GROUND, 0.85, T, right=0.25 + 2.2 * up, mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 885, GROUND, 0.78, T, hop=hm * 0.8, wave=(1.3 if hm > 0 else None))

    elif s in (8, 9):
        title(ctx, "Shape Match", t, TEAL)
        HY = 1245
        hx = {"c": 385, "s": 540, "t": 695}
        bk = kfrom(t, L[0]["start"] + 0.2, 0.6) if s == 8 else 1
        if bk > 0:
            ctx.push_group()
            for lx in (330, 724):
                rrect(ctx, lx, 1300, 26, GROUND - 1300, 8); fs(ctx, WOOD_D)
            rrect(ctx, 280, 1170, 520, 150, 28); fs(ctx, WOOD)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, bk * 1.6))
        if s == 8:
            mk = marks(sc, 0)
            hk = {"c": kfrom(t, mk[1]), "s": kfrom(t, mk[2]), "t": kfrom(t, mk[3])}
        else:
            hk = {"c": 1, "s": 1, "t": 1}
        for kind in ("c", "s", "t"):
            pop(ctx, hx[kind], HY, hk[kind], 1.0, lambda c, kind=kind: (shape_path(c, kind, 50 if kind != "t" else 44),
                c.set_source_rgba(*hexc("#6B4A3A")), c.fill_preserve(), c.set_source_rgba(*hexc(SHAPE_COL[kind])), c.set_line_width(7), c.stroke()))
        items_k = kfrom(t, L[0]["start"] + 0.4, 0.6) if s == 8 else 1
        def move(t0, sx, sy, ex, ey):
            p = ease(ramp(t, t0, t0 + 1.1))
            return sx + (ex - sx) * p, sy + (ey - sy) * p - 120 * math.sin(p * pi), p
        if s == 8:
            a_t = marks(sc, 1)[1]; b_t = c_t = 1e9
            a_q = (L[1]["start"], a_t); b_q = c_q = (-1, -1)
        else:
            a_t = -10; b_t = marks(sc, 0)[1]; c_t = marks(sc, 1)[1]
            a_q = (-1, -1); b_q = (L[0]["start"], b_t); c_q = (L[1]["start"], c_t)
        def item(x, y, p, q, draw, s0, s1):
            if items_k <= 0: return
            ps = pulse(t, *q) if q[0] >= 0 else 1
            glow(ctx, x, y, 85, "#FFFFFF", t, *q)
            sz = (s0 + (s1 - s0) * p) * ps * (0.55 + 0.45 * ease_out(items_k))
            ctx.save(); ctx.translate(x, y + math.sin(T * 1.6 + x) * 4 * (1 - p)); ctx.scale(sz, sz)
            ctx.push_group(); draw(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, items_k * 1.6)); ctx.restore()
        ax, ay, ap = move(a_t, 700, 860, hx["c"], HY)
        gx, gy, gp = move(b_t, 380, 870, hx["s"], HY + 4)
        zx, zy, zp = move(c_t, 540, 880, hx["t"], HY + 2)
        its = [(ax, ay, ap, a_q, ball_d(0.15 * math.sin(T)), 1.0, 0.78),
               (gx, gy, gp, b_q, gift, 1.0, 0.68),
               (zx, zy, zp, c_q, pizza, 1.1, 0.72)]
        for it in sorted(its, key=lambda it: 0 < it[2] < 1):   # the moving item is drawn on top
            item(*it)
        for tt, kind in ((a_t, "c"), (b_t, "s"), (c_t, "t")):
            sparkles(ctx, T, sc["start"] + tt + 1.1, hx[kind], HY - 20, 90, n=5, life=1.8)
        hm = hop_at(t, L[2]["start"] + 0.2, 20, L[2]["dur"]) if s == 9 else 0
        matt(ctx, 150, GROUND, 0.75, T, right=0.25 + (2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4) if s == 9 else 0),
             mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 905, GROUND, 0.7, T, hop=hm * 0.9, wave=(1.3 if hm > 0 else None))
        if s == 9:
            floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.5, 540, 1000, n=5)

    elif s == 10:
        title(ctx, "Shape House", t, "#F08A3C")
        mk = marks(sc, 1)
        def drop(k, x, y, draw):
            if k <= 0: return
            yy = y - (1 - ease_out(k)) * 300
            ctx.save(); ctx.translate(x, yy); ctx.push_group(); draw(ctx); ctx.pop_group_to_source()
            ctx.paint_with_alpha(min(1, k * 1.8)); ctx.restore()
        # little flowers beside the house
        for i, x in enumerate((372, 708)):
            k = ramp(t, L[2]["start"] - 0.4, L[2]["start"] + 0.6)
            if k > 0:
                for j in range(5):
                    a = j * 2 * pi / 5
                    ctx.new_path(); ctx.arc(x + 16 * math.cos(a) * k, 1470 + 16 * math.sin(a) * k, 12 * k, 0, 2 * pi)
                    ctx.set_source_rgba(*hexc(("#FFB3C6", "#9FD8FF")[i])); ctx.fill()
                ctx.new_path(); ctx.arc(x, 1470, 10 * k, 0, 2 * pi); ctx.set_source_rgba(*hexc("#F7B733")); ctx.fill()
        drop(ramp(t, mk[0] - 0.1, mk[0] + 0.8), 540, 1350, lambda c: shape(c, "s", 135, BLU))
        drop(ramp(t, mk[1] - 0.1, mk[1] + 0.8), 540, 1215 - 0.8 * 150, lambda c: shape(c, "t", 150, "#E8504A"))
        drop(ramp(t, mk[2] - 0.1, mk[2] + 0.8), 540, 1335, lambda c: (c.new_path(), c.arc(0, 0, 58, 0, 2 * pi), fs(c, "#FFF3A0", "#C98A00", 6),
             c.set_source_rgba(*hexc("#C98A00", 0.6)), c.set_line_width(6), c.new_path(), c.move_to(-58, 0), c.line_to(58, 0), c.stroke(),
             c.new_path(), c.move_to(0, -58), c.line_to(0, 58), c.stroke()))
        sparkles(ctx, T, sc["start"] + L[2]["start"] + 0.1, 540, 1150, 220)
        hm = hop_at(t, L[2]["start"] + 0.1, 18, L[2]["dur"] + 0.4)
        matt(ctx, 170, GROUND, 0.82, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 905, GROUND, 0.72, T, hop=hm * 0.9, wave=(1.3 if hm > 0 else None))
        floating_hearts(ctx, T, sc["start"] + L[2]["start"] + 0.6, 560, 880, n=5)

    elif s == 11:
        title(ctx, "Let's Remember!", t, TEAL)
        mk = marks(sc, 0)
        for i, (kind, word, tc, x) in enumerate((("c", "circle", ORG_T, 255), ("s", "square", BLU, 540), ("t", "triangle", GRN_T, 825))):
            pop(ctx, x, 830 + math.sin(T * 1.3 + i) * 6, kfrom(t, mk[i + 1] - 0.1, 0.5), 0.95, card(kind, word, tc))
        hm = hop_at(t, L[2]["start"] + 0.1, 16, L[2]["dur"])
        matt(ctx, 380, GROUND, 0.8, T, right=0.25 + 2.2 * ramp(t, L[2]["start"], L[2]["start"] + 0.4), mouth=mouth_at(sc, t), hop=hm)
        bunny(ctx, 720, GROUND, 0.8, T, hop=hm * 0.9)

    elif s == 12:
        title(ctx, "See You Next Time!", t, "#F08A3C")
        for i in range(12):
            p = ((T * 0.12 + i / 12) % 1)
            x = 80 + (i * 83) % 860 + math.sin(T + i) * 20
            y = 640 + p * 640
            a = 0.85 * math.sin(p * pi)
            ctx.save(); ctx.translate(x, y); ctx.rotate(T * 0.5 + i)
            shape_path(ctx, "cst"[i % 3], 16 + (i % 2) * 4)
            ctx.set_source_rgba(*hexc((ORG, BLU, GRN)[i % 3], a)); ctx.fill(); ctx.restore()
        matt_wave(ctx, sc, t, T, 430, 1.0, 0.2, 99)
        bunny(ctx, 820, GROUND, 0.85, T, wave=1.2 + 0.3 * math.sin(T * 2 * pi * 0.9))
    caption(ctx, sc, t)
