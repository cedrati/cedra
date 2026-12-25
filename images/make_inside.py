"""Draws images/inside.svg: the cube behind the constant, and the sunflower with 47 arms.

Usage: python3 images/make_inside.py   (from the root of the repository)
"""
from math import cos, pi, sin, sqrt
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from cedra import ALPHA_DEC

BLUE, RED, GREY, INK = "#2f6fde", "#d9553f", "#8a94a6", "#1d2433"
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 470" font-family="system-ui, sans-serif">',
       '<title>The cube behind the Cedra constant, and a sunflower drawn with it</title>',
       '<rect width="820" height="470" rx="14" fill="#ffffff"/>',
       f'<text x="40" y="36" font-size="17" font-weight="600" fill="{INK}">A cube, its diagonal, its belt</text>',
       f'<text x="430" y="36" font-size="17" font-weight="600" fill="{INK}">A sunflower with 47 arms</text>']


def see(p, size=205, cx=205, cy=235):
    x, y, z = (v - 0.5 for v in p)
    t, u = 0.42, 0.33
    x, y = x * cos(t) - y * sin(t), x * sin(t) + y * cos(t)
    return cx + size * x, cy - size * (z * cos(u) + y * sin(u))


def line(p, q, colour, width, dash=""):
    (a, b), (c, d) = see(p), see(q)
    out.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{colour}" stroke-width="{width}"'
               f' stroke-linecap="round"{dash}/>')


corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
for p in corners:
    for i in range(3):
        if p[i] == 0:
            line(p, tuple(1 if k == i else v for k, v in enumerate(p)), "#c3cad6", 2)
belt = [(1, .5, 0), (.5, 1, 0), (0, 1, .5), (0, .5, 1), (.5, 0, 1), (1, 0, .5)]
out.append('<polygon points="' + " ".join("%.1f,%.1f" % see(p) for p in belt) + f'" fill="{RED}" fill-opacity="0.10"/>')
for i, p in enumerate(belt):
    half = i < 3
    line(p, belt[(i + 1) % 6], RED, 5 if half else 2, "" if half else ' stroke-dasharray="3 6"')
line((0, 0, 0), (1, 1, 1), BLUE, 5)
out += [f'<text x="40" y="400" font-size="14" fill="{BLUE}">diagonal: √3</text>',
        f'<text x="160" y="400" font-size="14" fill="{RED}">half of the belt: 3/√2</text>',
        f'<text x="40" y="428" font-size="14" fill="{INK}">C = diagonal + half belt − 2 edges = 1.8533…</text>']

turn, cx, cy, r = 2 * pi * float(ALPHA_DEC), 610, 222, 158
seeds = 1500
for n in range(1, seeds + 1):
    d = r * sqrt(n / seeds)
    colour = BLUE if n % 47 == 0 else RED if n % 47 == 1 else GREY
    out.append(f'<circle cx="{cx + d * cos(n * turn):.1f}" cy="{cy + d * sin(n * turn):.1f}"'
               f' r="{2.9 if colour != GREY else 2.1}" fill="{colour}"/>')
out += [f'<text x="430" y="400" font-size="14" fill="{INK}">Seed n is turned by n × ln C. Every 47th seed comes</text>',
        f'<text x="430" y="420" font-size="14" fill="{INK}">back to almost the same direction (0.25° away).</text>', '</svg>']
open(os.path.join(os.path.dirname(__file__), "inside.svg"), "w").write("\n".join(out) + "\n")
