"""Draws images/spacetime.svg: the trip behind the constant, and the golden speed.

Usage: python3 images/make_spacetime.py   (from the root of the repository)
"""
from math import sqrt
import os

BLUE, RED, GREY, INK, GOLD = "#2f6fde", "#d9553f", "#8a94a6", "#1d2433", "#c58a12"
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 480" font-family="system-ui, sans-serif">',
       '<title>A trip through spacetime of total duration C + 2, and the golden speed</title>',
       '<rect width="820" height="480" rx="14" fill="#ffffff"/>']


def text(x, y, s, colour=INK, size=14, weight=400, anchor="start"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{colour}" text-anchor="{anchor}">{s}</text>')


def line(a, b, c, d, colour, width, dash=""):
    out.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{colour}" stroke-width="{width}" stroke-linecap="round"{dash}/>')


text(40, 36, "The trip", size=17, weight=600)
u, x0, y0 = 88, 80, 420                                   # one unit, and the departure
far, trip, back = sqrt(3), 3 / sqrt(2), sqrt(3)
line(x0, y0, x0, y0 - 4.05 * u, GREY, 2)
line(x0, y0, x0 + 2.2 * u, y0, GREY, 2)
line(x0 + far * u, y0, x0 + far * u, y0 - trip * u, "#c3cad6", 2, ' stroke-dasharray="3 6"')
line(x0, y0, x0 + far * u, y0 - trip * u, RED, 5)
line(x0 + far * u, y0 - trip * u, x0, y0 - (trip + back) * u, BLUE, 5)
for x, y in ((0, 0), (far, trip), (0, trip + back)):
    out.append(f'<circle cx="{x0 + x * u:.1f}" cy="{y0 - y * u:.1f}" r="6" fill="{INK}"/>')
text(x0 + far * u + 12, y0 - 88, "ship at 82 % of the", RED)
text(x0 + far * u + 12, y0 - 70, "speed of light: 3/√2", RED)
text(x0 + 84, y0 - 3.1 * u, "light coming back: √3", BLUE)
text(x0 + 12, y0 - 4.05 * u + 8, "Earth sees the arrival: C + 2", INK, 14, 600)
text(x0 - 10, y0 + 22, "Earth", anchor="middle")
text(x0 + far * u, y0 + 22, "goal, at √3", anchor="middle")
text(x0 - 14, y0 - 1.6 * u, "time", GREY, 13, anchor="end")

text(430, 36, "The golden speed", size=17, weight=600)
ax, ay, w, h = 470, 420, 300, 330


def total(v):
    return sqrt((1 + v) / (1 - v)) / v


def place(v, t):
    return ax + (v - 0.2) / 0.8 * w, ay - (t - 2) / 5 * h


line(ax, ay, ax + w, ay, GREY, 2)
line(ax, ay, ax, ay - h, GREY, 2)
pts = [place(0.2 + i / 500, total(0.2 + i / 500)) for i in range(1, 400)]
pts = [p for p in pts if p[1] > ay - h]
out.append('<polyline points="' + " ".join("%.1f,%.1f" % p for p in pts) + f'" fill="none" stroke="{INK}" stroke-width="3"/>')
g, s = (sqrt(5) - 1) / 2, sqrt(2 / 3)
for v, colour in ((g, GOLD), (s, RED)):
    x, y = place(v, total(v))
    line(x, ay, x, y, colour, 2, ' stroke-dasharray="3 6"')
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{colour}"/>')
x, y = place(g, total(g))
text(x - 12, y + 32, "earliest at", GOLD, 14, 600, "end")
text(x - 12, y + 50, "1/φ = 0.618", GOLD, 14, 600, "end")
text(x, ay + 22, "1/φ", GOLD, anchor="middle")
x, y = place(s, total(s))
text(x - 14, y - 8, "C + 2", RED, 14, 600, "end")
text(x, ay + 22, "0.816", RED, anchor="middle")
text(ax + w, ay + 44, "speed of the ship (light = 1)", GREY, 13, anchor="end")
text(ax - 8, ay - h - 14, "when Earth sees the arrival", GREY, 13)
for t in (3, 4, 5, 6):
    text(ax - 10, place(.2, t)[1] + 5, str(t), GREY, 13, anchor="end")
out.append('</svg>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "spacetime.svg"), "w").write("\n".join(out) + "\n")
