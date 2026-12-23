"""Draw images/twins.svg from the actual data: the two quasicrystals and their common diffraction."""
import cmath
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from cedra import ALPHA  # noqa: E402
from cedra_twins import cells, twin_sets, twin_words  # noqa: E402

W, X0, X1, N = 820, 40, 780, 80
A, B = twin_sets(10)
WORDS = twin_words(N, 10)
COMMON, ONLY = "#8a94a6", ("#2f6fde", "#e0662f")


def intensity(points, j):
    e = 1 / cells(10)
    if j == 0:
        return (len(points) * e) ** 2
    s = sum(cmath.exp(-2j * math.pi * j * a * e) for a in points)
    return abs(s) ** 2 * (math.sin(math.pi * j * e) / (math.pi * j)) ** 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 400" font-family="system-ui, sans-serif">',
       '<title>Two different Cedra quasicrystals and their common diffraction pattern</title>',
       f'<rect width="{W}" height="400" rx="14" fill="#ffffff"/>',
       '<text x="40" y="36" font-size="17" font-weight="600" fill="#1d2433">Two different quasicrystals</text>']
for row, word in enumerate(WORDS):
    y = 76 + 46 * row
    out.append(f'<line x1="{X0}" y1="{y}" x2="{X1}" y2="{y}" stroke="#dfe3ea"/>')
    out.append(f'<text x="18" y="{y + 5}" font-size="15" font-weight="600" fill="{ONLY[row]}">{"AB"[row]}</text>')
    for n in range(N):
        if word[n]:
            shared = WORDS[1 - row][n]
            x = X0 + (X1 - X0) * n / (N - 1)
            out.append(f'<circle cx="{x:.1f}" cy="{y}" r="{4 if shared else 5.5}" fill="{COMMON if shared else ONLY[row]}"/>')
out.append('<text x="40" y="162" font-size="13" fill="#5b6475">Grey: points in both. Colour: points in only one of them.</text>')
out.append('<text x="40" y="208" font-size="17" font-weight="600" fill="#1d2433">One diffraction pattern</text>')
base, top = 362, 226
for j in range(-150, 151):
    ia, ib = intensity(A, j), intensity(B, j)
    assert abs(ia - ib) < 1e-12
    h = (base - top) * min(1, math.sqrt(ia / intensity(A, 0)))
    if h > 0.6:
        x = X0 + (X1 - X0) * ((j * ALPHA + 0.5) % 1)
        out.append(f'<line x1="{x:.1f}" y1="{base}" x2="{x:.1f}" y2="{base - h:.1f}" stroke="#1d2433" stroke-width="1.6"/>')
out.append(f'<line x1="{X0}" y1="{base}" x2="{X1}" y2="{base}" stroke="#aab2c0"/>')
out.append('<text x="40" y="384" font-size="13" fill="#5b6475">Peak heights are amplitudes. A and B give the same peaks, at the same places, with the same heights.</text>')
out.append('</svg>')
with open(os.path.join(HERE, "twins.svg"), "w") as f:
    f.write("\n".join(out) + "\n")
