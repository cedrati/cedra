<p align="center">
  <img src="images/lemon.svg" alt="A blue lemon drawn in coloured pencil" width="230">
</p>

<h1 align="center">Cedra</h1>

<p align="center"><b>One number close to the golden ratio's, and the quasicrystals it draws.</b></p>

<p align="center">
  <a href="#two-quasicrystals-one-diffraction">Start here</a> ·
  <a href="#main-results">Results</a> ·
  <a href="#usage">Try it</a> ·
  <a href="#open-questions">Open questions</a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg" alt="License: CC BY-NC 4.0"></a>
  <img src="https://img.shields.io/badge/python-3.8%2B-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/dependencies-none-brightgreen.svg" alt="No dependencies">
</p>

---

Cedra started for fun, in 2025, with a made-up constant:

<p align="center"><b>C = √3 + √2 + √½ − 2 ≈ 1.853371</b></p>

Take its logarithm, α = ln C ≈ 0.617006. It almost equals 1/φ ≈ 0.618034, the golden ratio's number. Now walk around a circle in steps of α, and mark the times *n* when you land in a chosen window. The marked times are **ordered, but they never repeat**: this is a one-dimensional *quasicrystal*.

This repository asks what such a simple rule can produce. Each result is either **proven** in a note or **measured** by a script, and every number can be reproduced with the Python standard library alone.

## Two quasicrystals, one diffraction

Real quasicrystals are studied with X-rays. The picture shows sharp peaks, but it only records the *differences* between positions. Is that enough to know the structure? **No:**

<p align="center">
  <img src="images/twins.svg" alt="Two rows of points, A and B. Most points are shared, a few are not. Below, one diffraction pattern with sharp peaks, common to both." width="820">
</p>

A and B are two different Cedra quasicrystals. Their diffraction is **exactly the same**. Yet the pattern n, n+2, n+3 never occurs in A, and it keeps coming back in B. To tell them apart, you must look at **three points at a time**.

The two can also be made as close as we like: 98 % of their points in common, or more, and still two different quasicrystals. [Read the note](docs/homometric-twins.md).

**So when is diffraction enough?** It depends on the window. With one piece, like the original Cedra, it is always enough. Twins can appear from three pieces on. The twins above, in a narrower window, go exactly by two, and other windows give 4, 8, 16… quasicrystals for one diffraction. And the diffraction itself tells the number of pieces. [Read the note](docs/unique-or-not.md).

**Can anything else see the difference?** Yes. X-rays look at points two by two. Prime numbers in progression look at them three by three, and they fall more often in B than in A. An electron sees it too: its density of energy levels is not the same in A and in B. **One image, two materials.** [Read the note](docs/what-sees-the-twins.md).

The windows come from a sister project, [Homometry](https://github.com/cedrati/Homometry), which studies finite sets with the same distances. The two projects were started separately and met here.

## Inside the constant

The constant was made up. It still hides a cube: **C = the long diagonal + half of the belt around it − two edges.** And a sunflower that turns by ln C, instead of the golden ratio, grows 47 clear arms.

<p align="center">
  <img src="images/inside.svg" alt="Left: a cube, its long diagonal and the hexagon that cuts it in the middle. Right: a sunflower of 1,500 seeds with 47 arms." width="820">
</p>

29 and 47 are Lucas numbers, the sister sequence of Fibonacci: Cedra starts with one and leaves with the other. The same cube can be read as a trip through spacetime: C + 2 is the moment when Earth sees a ship arrive. Try other speeds for the same distance on board: the arrival seen first is at 1/φ of the speed of light, **the golden ratio's number**.

**The four numbers √3, √2, √½ and 2 even fit in a single tile**, in the tiling of the space of velocities by hexagons, four at each corner:

<p align="center">
  <img src="images/key.svg" alt="A disc tiled by curved hexagons. In the central one, a line to a corner is marked √3, a line to the middle of a side √2 and √½, and a side 2." width="560">
</p>

[Read the note](docs/inside-the-constant.md).

## Main results

Cedra is algebraic of degree 4: C = √3 + (3/2)√2 − 2. The table lists what is known, and how.

| # | Statement | Status | Reference |
|---|---|---|---|
| 1 | *C* is algebraic of degree 4, with minimal polynomial 4x⁴ + 32x³ + 36x² − 112x − 167 | Proven | [`cedra_start.py`](cedra_start.py) |
| 2 | α = ln C is transcendental (Lindemann, Weierstrass) | Proven | [Why it looks golden](#why-it-looks-golden) |
| 3 | **Theorem A.** For every shift *q*, the density of *n* with w(n) ≠ w(n + q) is 2 min(‖qα‖, τ, 1 − τ) | Proven, verified to N = 10<sup>6</sup> | [near-periods](docs/near-periods.md) |
| 4 | **Theorem B.** In the Sturmian word, the near-period q<sub>k</sub> fails first at n = q<sub>k+1</sub> or at n = 1, depending on the sign of q<sub>k</sub>α − p<sub>k</sub> | Proven, verified | [near-periods](docs/near-periods.md) |
| 5 | **Theorem C.** The diffraction is pure point: a peak at each {jα}, of intensity sin²(πjτ) / (πj)², with an elementary proof | Proven, verified | [diffraction](docs/diffraction.md) |
| 6 | The Sturmian word is σ<sub>1</sub><sup>5</sup> ∘ σ<sub>3</sub> ∘ σ<sub>29</sub> ∘ σ<sub>1</sub> ∘ σ<sub>3</sub> ∘ ⋯ (1), where σ<sub>1</sub> is the Fibonacci substitution; it agrees with the Fibonacci word on exactly 32 letters | Proven, verified | [S-adic](docs/sturmian-sadic.md) |
| 7 | The Sturmian word is neither a substitution fixed point nor *k*-automatic | Proven (from 2) | [S-adic](docs/sturmian-sadic.md) |
| 8 | **Theorem D.** 1, ln │C<sub>1</sub>│, …, ln │C<sub>4</sub>│ (Galois conjugates) are linearly independent over ℚ, via the totally split prime 167 | Proven | [higher dimensions](docs/higher-dimensions.md) |
| 9 | An explicit integer with 2 117 digits gives the Littlewood product n · ‖n ln C<sub>1</sub>‖ · ‖n ln │C<sub>2</sub>│‖ < 1.5 × 10<sup>−7</sup> | Certified computation | [higher dimensions](docs/higher-dimensions.md#littlewood-products) |
| 10 | **Theorem E.** There are pairs of different Cedra quasicrystals with exactly the same diffraction, as close to each other as we like | Proven, verified to N = 10<sup>6</sup> | [homometric twins](docs/homometric-twins.md) |
| 11 | **Theorem F.** A quasicrystal whose window is one interval, like the original Cedra, has no twin | Proven; in Lean for equal cells | [when is diffraction enough](docs/unique-or-not.md) |
| 12 | **Theorem G.** In a window smaller than a third of the circle, the twins of Theorem E have no other twin | Proven, using Smyth's theorem; in Lean for equal cells | [when is diffraction enough](docs/unique-or-not.md) |
| 13 | **Theorem H.** Between the twins, each peak keeps its intensity and turns by an explicit angle, given by the tile of the plastic number | Proven, verified to N = 10<sup>6</sup> | [when is diffraction enough](docs/unique-or-not.md) |
| 14 | **Theorem I.** Among the progressions p, p+d, p+2d of primes, the share that lies in A tends to 1/32, and in B to 17/512 | Proven, using classical theorems on primes; the count of cells in Lean | [what sees the twins](docs/what-sees-the-twins.md) |
| 15 | **Theorem J.** An electron has different densities of states on A and on B, at every strength. The first eight moments agree, the ninth does not | Proven, moments computed exactly | [what sees the twins](docs/what-sees-the-twins.md#an-electron-on-the-chain) |
| 16 | C + 2 = √(3/2) · (√2 + √3): the diagonal of a cube plus half of its hexagonal belt | Proven, in Lean | [inside the constant](docs/inside-the-constant.md) |
| 17 | For a distance that measures 1 on board, Earth sees a ship arrive first when its speed is 1/φ of the speed of light | Proven, in Lean | [inside the constant](docs/inside-the-constant.md#3-the-cube-is-also-a-trip-through-spacetime) |
| 18 | The slowing of clocks in the hexagonal tile of velocities is √3 to a corner, √2 to a side (at the speed √½), and 2 between corners | Proven, in Lean | [inside the constant](docs/inside-the-constant.md#4-one-tile-holds-the-four-numbers) |
| 19 | In the standard map, the curve of Cedra breaks near K = 0.935, before the golden one (0.9716) | Measured | [the edge of chaos](docs/what-sees-the-twins.md#the-edge-of-chaos) |
| 20 | {n ln C} is about 5 times *less* uniform than {n/φ} at N = 10<sup>5</sup> | Measured | [`cedra_benchmark.py`](cedra_benchmark.py) |
| 21 | The continued fraction of ln C looks statistically typical (Khinchin, Lévy, Gauss–Kuzmin) | Measured, not provable with current methods | [near-periods](docs/near-periods.md) |

## Why it looks golden

**Continued fraction.** Everything is governed by

<p align="center"><b>α = [0; 1, 1, 1, 1, 1, 1, 3, 29, 1, 3, 1, 34, 2, …]</b></p>

with convergent denominators 1, 1, 2, 3, 5, 8, 13, 47, 1376, 1423, 5645, 7068, …

- The opening run of six 1s is shared with 1/φ = [0; 1, 1, 1, …]. It explains the "golden ratio flavour": Fibonacci-lag correlations, and a Sturmian word that starts like the Fibonacci word.
- The large partial quotients 29 and 34 explain three facts at once:
  - the approximation C ≈ e<sup>29/47</sup>, since 29/47 is the 7th convergent;
  - unusually sharp near-periods at 47 and 7068;
  - a discrepancy worse than that of 1/φ.

**Transcendence.** *C* is algebraic and C ≠ 0, 1, so ln C is transcendental by the Lindemann–Weierstrass theorem. In particular α is irrational, and {nα} is equidistributed (Weyl).

**Quasicrystal.** For a window W = [0, τ),

<p align="center"><b>S = { n integer : {nα} is in W }</b></p>

is a one-dimensional cut-and-project (model) set: an aperiodic Delone set with gaps 1 and 2 and density τ. Reading *n* as discrete time gives a *temporal quasicrystal*: deterministic and ordered, but never periodic.

| Window | Word | Factor complexity | Density |
|---|---|---|---|
| [0, α) | Sturmian | n + 1 | α ≈ 0.6170 |
| [0, 1/φ) | rotation coding, not Sturmian | 2n for n ≥ 3 | 1/φ ≈ 0.6180 |

## Usage

Requirements: Python 3.8 or later, no third-party package.

```bash
git clone https://github.com/cedrati/cedra.git
cd cedra
python3 -m unittest test_cedra      # run the test suite
python3 cedra_twins.py              # the two quasicrystals above
python3 cedra_unique.py             # when is diffraction enough?
python3 cedra_detectors.py          # primes, electrons, and the edge of chaos
python3 cedra_near_periods.py       # Theorems A and B; one script per note
```

```python
from cedra import ALPHA_DEC, kronecker, model_set, window_word, sadic_word

kronecker(3)                        # [0.617006..., 0.234012..., 0.851019...]
model_set(20)                       # [1, 2, 4, 5, 7, 9, 10, 12, 13, 15, 17, 18, 20]
window_word(10, window=ALPHA_DEC)   # Sturmian word: [0, 1, 0, 1, 1, 0, 1, 0, 1, 1]
sadic_word(13)                      # '1011010110110'
```

Constants are computed with `decimal` at 60 significant digits. With double-precision floats, {nα} would be off by 7 × 10<sup>−8</sup> at n = 10<sup>9</sup> and by 10<sup>−5</sup> at n = 10<sup>12</sup>.

## Numerical highlights

**Near-periods** (N = 10<sup>6</sup>, window 1/φ). The measured mismatch density matches Theorem A:

| shift *q* | 47 | 1376 | 1423 | 5645 |
|---|---|---|---|---|
| theory 2‖qα‖ | 1.415 × 10<sup>−3</sup> | 1.130 × 10<sup>−3</sup> | 2.846 × 10<sup>−4</sup> | 2.765 × 10<sup>−4</sup> |
| measured | 1.414 × 10<sup>−3</sup> | 1.130 × 10<sup>−3</sup> | 2.844 × 10<sup>−4</sup> | 2.756 × 10<sup>−4</sup> |

As a consequence, a finite test such as "no period in the first *N* bits" proves nothing: 20 000 bits of this word are exactly 7068-periodic.

**One-dimensional uniformity**, star discrepancy D* (lower is better):

| sequence | N = 10<sup>3</sup> | N = 10<sup>4</sup> | N = 10<sup>5</sup> |
|---|---|---|---|
| {n ln C} | 0.00622 | 0.00042 | 0.000148 |
| {n/φ} | **0.00134** | **0.00026** | **0.000030** |
| {n(√2 − 1)} | 0.00169 | 0.00027 | 0.000032 |
| pseudo-random (MT19937) | 0.0362 | 0.0110 | 0.0017 |

**Autocorrelation** of {nα}, exact value 1 − 6f(1 − f) with f = {kα}:

| lag *k* | 1 | 2 | 3 | 5 | 8 | 13 | 21 | 34 |
|---|---|---|---|---|---|---|---|---|
| correlation | -0.418 | -0.076 | +0.239 | +0.533 | +0.641 | +0.876 | +0.754 | +0.872 |

## Scope and limitations

- **Not a random number generator.** {nα} is deterministic, strongly correlated, and its consecutive pairs lie on two lines. It must never be used for cryptography. Its very low chi-squared (χ² = 2.44 against about 19 for random data, 20 bins) means *more regular than random*, not "more random".
- **Not the best low-discrepancy choice.** In 1D the golden ratio is optimal and Cedra is about 5 times worse. In 2D, the Cedra Galois orbit beats random sampling but not R2 or Halton; in 4D it is about as good as random (see [higher dimensions](docs/higher-dimensions.md)).
- **No physical claim.** "Temporal quasicrystal" refers here to a discrete-time mathematical model. The term is also used in physics for driven quantum systems, with which this work makes no connection. The electron and the spaceship are textbook models used to look at Cedra; they say nothing new about nature.
- **Not special to this constant.** The twins, and most theorems here, work for any irrational rotation. What belongs to Cedra are the explicit values, the cube, and the closeness to the golden ratio.
- **Not reviewed.** No mathematician has checked the notes. Claude (Anthropic) wrote the four notes of December 2026 (twins, when is diffraction enough, what sees the twins, inside the constant) and their code with the author.
- **Context.** The results on near-periods, diffraction, S-adic structure and homometric twins belong to the classical theory of rotation words and model sets. The notes give self-contained proofs and explicit values for this example; they do not claim new general theorems.

## Open questions

- **Twins of the Penrose tilings.** Planar quasicrystals can have twins as close as we like, and a tiling whose window is a regular octagon has none ([note](docs/unique-or-not.md#in-the-plane)). The Penrose tilings use several windows at the same time: do they have twins?
- **Wide windows.** Theorem G needs a window smaller than a third of the circle. Do the twins of Theorem E, which fill half of it, have another twin?
- **Continued fraction of ln C.** It looks typical over 11 393 partial quotients (geometric mean 2.708 against Khinchin's 2.685; q<sub>n</sub><sup>1/n</sup> = 3.295 against Lévy's 3.276), with a giant quotient a<sub>4091</sub> = 73 852. Nothing is known in general for logarithms of algebraic numbers.
- **Simultaneous approximation.** Is the pair (ln C<sub>1</sub>, ln │C<sub>2</sub>│) badly approximable? Up to n = 2 × 10<sup>6</sup> the normalised records stay above 0.076. Almost every pair is not badly approximable (Khintchine), so a negative answer is expected, but no proof is known.
- **Littlewood conjecture for the Cedra pair.** It would follow from unbounded partial quotients of ln C. Explicit witnesses go down to 1.5 × 10<sup>−7</sup> (an integer with 2 117 digits), but a proof is out of reach.

## Repository layout

```
cedra.py                     Core library: constants (60-digit decimal), sequences, words, measures
cedra_start.py               Constant, minimal polynomial, continued fraction
cedra_quasicrystal.py        Model set and Sturmian word, computed checks
cedra_near_periods.py        Theorems A and B, N = 10^6
cedra_diffraction.py         Theorem C: Bragg peaks, total intensity, autocorrelation
cedra_twins.py               Theorem E: two quasicrystals with one diffraction
cedra_unique.py              Theorems F, G, H: pieces of the window, phases, number of twins
cedra_detectors.py           Theorems I and J: primes and electrons on the twins, standard map
cedra_chaos.c                Standard map in quadruple precision (gcc)
cedra_sadic.py               S-adic construction, comparison with the Fibonacci word
cedra_multidim.py            Theorem D: Galois conjugates, 2D and 4D discrepancy
cedra_littlewood.py          Littlewood products, explicit witnesses along the convergents
cedra_continued_fraction.py  Continued fraction statistics of ln C
cedra_benchmark.py           1D discrepancy, chi-squared and autocorrelation benchmark
cedra_biquadratic.py         Side utility: scale-invariant solver for ax^4 + bx^2 + c = 0
test_cedra.py                Unit tests (55)
images/make_twins.py         Draws the figure of this page from the data
images/make_inside.py        Draws the cube and the sunflower
images/make_spacetime.py     Draws the trip and the golden speed
images/make_key.py           Draws the tiling of the space of velocities
images/make_lemon.py         Draws the blue lemon, with pencil strokes spaced by Cedra
docs/                        Mathematical notes with proofs
lean/                        Lean 4 proofs for windows made of equal cells
```

## Citation

```bibtex
@misc{cedrati2025cedra,
  author       = {Cedrati, Olivier},
  title        = {Cedra: an irrational rotation close to the golden ratio and its quasicrystals},
  year         = {2025},
  howpublished = {\url{https://github.com/cedrati/cedra}},
  note         = {Notes and code, revised December 2026}
}
```

## License

[CC BY-NC 4.0](LICENSE). © 2025 Olivier Cedrati.

**Contact:** [olivier@cedrati.fr](mailto:olivier@cedrati.fr)
