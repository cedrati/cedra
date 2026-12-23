"""Draw images/lemon.svg: a blue lemon in coloured pencil. The hatching angles and gaps follow the Cedra rotation."""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from cedra import ALPHA  # noqa: E402

rng = random.Random(7)
CX, CY, TILT = 210, 178, math.radians(-20)
out = []


def radius(t):
    """Lemon outline in its own frame: an oval with a nose at each end."""
    x, y = 122 * math.cos(t), 82 * math.sin(t)
    nose = 27 * math.exp(-(math.sin(t) / 0.20) ** 2) * (1 if math.cos(t) > 0 else 0.55)
    return x + math.copysign(nose, math.cos(t)), y


def place(x, y):
    return CX + x * math.cos(TILT) - y * math.sin(TILT), CY + x * math.sin(TILT) + y * math.cos(TILT)


EDGE = [radius(2 * math.pi * i / 720) for i in range(720)]


def inside(poly, x, y):
    c, j = False, len(poly) - 1
    for i in range(len(poly)):
        (xi, yi), (xj, yj) = poly[i], poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            c = not c
        j = i
    return c


def stroke(points, colour, width, opacity):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    out.append(f'<path d="{d}" stroke="{colour}" stroke-width="{width:.1f}" opacity="{opacity:.2f}"/>')


def hatch(poly, frame, angle, gap, colour, width, opacity, shade, bend=0.0, seed=1):
    """Pencil strokes inside poly; shade(x, y) in [0, 1] is the chance to keep a piece of stroke."""
    ca, sa = math.cos(angle), math.sin(angle)
    n, s = seed, -200.0
    while s < 200:
        n += 1
        s += gap * (0.55 + 0.9 * ((n * ALPHA) % 1))
        run, u, wob = [], -200.0, rng.uniform(-1, 1)
        while u < 200:
            v = s + bend * u * u / 200 + wob * math.sin(u / 23 + n) + rng.uniform(-.35, .35)
            x, y = u * ca - v * sa, u * sa + v * ca
            if inside(poly, x, y) and rng.random() < shade(x, y):
                run.append(frame(x, y))
            else:
                if len(run) > 2:
                    stroke(run, colour, width * rng.uniform(.75, 1.25), opacity * rng.uniform(.7, 1.1))
                run = []
            u += 6
        if len(run) > 2:
            stroke(run, colour, width, opacity)


def clamp(v):
    return max(0.0, min(1.0, v))


def light(x, y):          # 0 in the highlight (upper left), 1 in the shadow
    return clamp(math.hypot((x + 42) / 150, (y + 38) / 92))


# shadow on the table
SH = [(150 * math.cos(2 * math.pi * i / 200), 17 * math.sin(2 * math.pi * i / 200)) for i in range(200)]
hatch(SH, lambda x, y: (CX + 16 + x, 283 + y), 0.05, 5, "#7d8aa5", 1.5, .45, lambda x, y: .97)
# paper, so that the drawing also works on a dark page
def paper(points):
    out.append('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + 'Z" fill="#f6faff"/>')


paper([place(x, y) for x, y in EDGE[::6]])
# colour layers, light to dark
hatch(EDGE, place, 0.95, 4.2, "#7fb8f5", 3.4, .62, lambda x, y: .55 + .45 * clamp(light(x, y) * 2.4), .10, 3)
hatch(EDGE, place, 0.70, 4.6, "#3f8df0", 2.4, .60, lambda x, y: .995 if light(x, y) > .34 else .30, .12, 11)
hatch(EDGE, place, 1.25, 5.2, "#1f5fd0", 2.0, .58, lambda x, y: .99 if light(x, y) > .68 else .10, .10, 23)
hatch(EDGE, place, 0.35, 5.0, "#173f9c", 1.8, .55, lambda x, y: .98 if light(x, y) > .98 else .0, .10, 41)
# pores
k = 0
for i in range(1, 420):
    x, y = ((i * ALPHA) % 1 - .5) * 260, (i / 420 - .5) * 160
    if inside(EDGE, x * 1.08, y * 1.10) and light(x, y) > .25 and rng.random() < .30:
        px, py = place(x, y)
        a = rng.uniform(0, 6.28)
        stroke([(px, py), (px + 2.6 * math.cos(a), py + 2.6 * math.sin(a))], "#12337f", 1.6, .55)
# outline, drawn three times by a hand that does not quite repeat itself
for r in range(3):
    ph, pts = rng.uniform(0, 6), []
    for i in range(0, 745, 6):
        x, y = EDGE[i % 720]
        w = 1 + .010 * math.sin(i / 61 + ph) + .005 * math.sin(i / 17 + 2 * ph)
        pts.append(place(x * w, y * w))
    stroke(pts, "#122c6b", (2.4, 1.6, 1.1)[r], (.85, .6, .5)[r])
# stem and leaf, at the left nose
bx, by = place(-138, 0)
for r in range(3):
    stroke([(bx + rng.uniform(-1, 1), by), (bx - 9, by - 13 + r), (bx - 12 + r, by - 27)], "#4a3b2a", 3 - .6 * r, .8)
tx, ty, la = bx - 11, by - 26, math.radians(-84)
LEAF = [(52 + 52 * math.cos(t), 21 * math.sin(t) * (1 - .35 * math.cos(t))) for t in (2 * math.pi * i / 160 for i in range(160))]


def leaf(x, y):
    return tx + x * math.cos(la) - y * math.sin(la), ty + x * math.sin(la) + y * math.cos(la)


paper([leaf(x, y) for x, y in LEAF[::4]])
hatch(LEAF, leaf, 0.9, 3.8, "#7ccfa0", 2.8, .7, lambda x, y: .97, .0, 5)
hatch(LEAF, leaf, 1.2, 4.6, "#2f9a68", 1.9, .65, lambda x, y: .96 if y > 0 else .25, .0, 17)
for r in range(2):
    stroke([leaf(x * (1 + .008 * r), y * (1 + .05 * r) + rng.uniform(-.4, .4)) for x, y in LEAF + LEAF[:3]], "#17573b", 2 - .7 * r, .8)
stroke([leaf(2 + 4 * i, 1.5 * math.sin(i / 7)) for i in range(25)], "#17573b", 1.6, .75)
for i in range(1, 6):
    for sgn in (-1, 1):
        stroke([leaf(16 * i, 0), leaf(16 * i + 8, sgn * 6), leaf(16 * i + 13, sgn * 11)] if i < 5 else [leaf(80, 0), leaf(86, sgn * 4)], "#17573b", 1, .55)

with open(os.path.join(HERE, "lemon.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="30 38 370 274" fill="none" stroke-linecap="round" stroke-linejoin="round">\n'
            '<title>A blue lemon in coloured pencil</title>\n' + "\n".join(out) + "\n</svg>\n")
