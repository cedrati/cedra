"""Draws images/key.svg: the tiling of the space of velocities whose tile holds the four terms of the constant.

Regular hexagons with four at each corner, in the Poincare disc. Usage: python3 images/make_key.py
"""
from cmath import exp, phase
from math import pi, sqrt, tanh, acosh
import os

BLUE, RED, GOLD, INK, GREY = "#2f6fde", "#d9553f", "#c58a12", "#1d2433", "#8a94a6"
CX, CY, RAD = 410, 330, 285
corner, middle = tanh(acosh(sqrt(3)) / 2), tanh(acosh(sqrt(2)) / 2)


def move(a, z):
    """Hyperbolic motion that sends 0 to a."""
    return (z + a) / (1 + a.conjugate() * z)


def arc(a, b, n=14):
    """Points of the hyperbolic segment from a to b."""
    w = move(-a, b)
    return [move(a, w * tanh(acosh((1 + abs(w) ** 2) / (1 - abs(w) ** 2)) * k / n / 2) / abs(w)) for k in range(n + 1)]


def mirror(a, b, z):
    """Reflection in the line through a and b."""
    w = move(-a, b)
    u = w / abs(w)
    return move(a, u * u * move(-a, z).conjugate())


def xy(z):
    return "%.1f,%.1f" % (CX + RAD * z.real, CY - RAD * z.imag)


first = tuple(corner * exp(1j * pi * k / 3) for k in range(6))
tiles, seen, layer = [(first, 0)], {(0.0, 0.0)}, [first]
for depth in range(1, 6):
    new = []
    for t in layer:
        for k in range(6):
            s = tuple(mirror(t[k], t[(k + 1) % 6], z) for z in t)
            c = sum(s) / 6
            key = (round(c.real, 5) + 0.0, round(c.imag, 5) + 0.0)
            if key not in seen and abs(c) < 0.995:
                seen.add(key)
                new.append(s)
                tiles.append((s, depth))
    layer = new

out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 830" font-family="system-ui, sans-serif">',
       '<title>The space of velocities tiled by hexagons, four at each corner</title>',
       '<rect width="820" height="830" rx="14" fill="#ffffff"/>',
       f'<circle cx="{CX}" cy="{CY}" r="{RAD}" fill="#eef3fb" stroke="{INK}" stroke-width="2"/>']
shade = ["#ffffff", "#dbe6f8", "#ffffff", "#dbe6f8", "#ffffff", "#dbe6f8"]
for t, depth in tiles:
    pts = [p for k in range(6) for p in arc(t[k], t[(k + 1) % 6], 14 if depth < 3 else 4)[:-1]]
    out.append(f'<polygon points="{" ".join(map(xy, pts))}" fill="{shade[depth]}" stroke="#7f9fd0" stroke-width="{max(0.3, 1.8 - 0.4 * depth):.1f}"/>')


def path(a, b, colour, width):
    out.append(f'<polyline points="{" ".join(xy(z) for z in arc(a, b))}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round"/>')


def dot(z, colour):
    x, y = xy(z).split(",")
    out.append(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{colour}" stroke="#fff" stroke-width="1.5"/>')


o, a, b, m = 0j, first[0], first[1], middle * exp(1j * pi / 6)
out.append(f'<polygon points="{" ".join(xy(z) for z in [o] + arc(a, m) )}" fill="{GOLD}" fill-opacity="0.35"/>')
path(o, a, BLUE, 5)
path(o, m, RED, 5)
path(a, b, INK, 5)
for z, c in ((o, INK), (a, BLUE), (b, INK), (m, RED)):
    dot(z, c)
rows = [(BLUE, "√3", "clocks slow down by √3 between the centre and a corner"),
        (RED, "√2", "clocks slow down by √2 between the centre and the middle of a side"),
        (RED, "√½", "the speed between the same two (light = 1)"),
        (INK, "2", "clocks slow down by 2 between two neighbouring corners")]
for k, (colour, name, meaning) in enumerate(rows):
    y = 662 + 30 * k
    out.append(f'<rect x="96" y="{y - 13}" width="26" height="6" rx="3" fill="{colour}"/>')
    out.append(f'<text x="136" y="{y - 4}" font-size="17" font-weight="600" fill="{colour}">{name}</text>')
    out.append(f'<text x="186" y="{y - 4}" font-size="16" fill="{INK}">{meaning}</text>')
out.append(f'<text x="{CX}" y="800" font-size="19" font-weight="600" text-anchor="middle" fill="{INK}">C = √3 + √2 + √½ − 2</text>')
out.append('</svg>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "key.svg"), "w").write("\n".join(out) + "\n")
if __name__ == "__main__":
    print(len(tiles), "hexagons")
