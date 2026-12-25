# When is diffraction enough?

*Olivier Cedrati, with Claude (Anthropic), December 2026*

[Theorem E](homometric-twins.md) says that two different Cedra quasicrystals can have the same diffraction. So diffraction is not always enough. This note asks **when** it is. The answer depends on the window, and first on its number of pieces.

| Window | Quasicrystals with the same diffraction |
|---|---|
| one piece, like the original Cedra | only itself (Theorem F) |
| two pieces, in less than a third of the circle | only itself (known, 2026) |
| three pieces | sometimes a twin |
| the twins of Theorem E, in less than a third of the circle | exactly two (Theorem G) |
| other windows | 2, 4, 8, … as many as we like (Proposition 1) |

Numbers are reproduced by [`cedra_unique.py`](../cedra_unique.py) and covered by [`test_cedra.py`](../test_cedra.py). Status: written proofs, not reviewed by a human. The finite statements for windows made of equal cells are checked in Lean ([`Pieces.lean`](../lean/Pieces.lean)). We claim no novelty.

## Setting

$\alpha = \ln C$. A *window* $W$ is a finite union of arcs of the circle, up to a set of measure zero, and $\Lambda_W = \lbrace n : \lbrace n\alpha\rbrace\in W\rbrace$. Its *covariogram* is $f_W(t) = \lambda(W \cap (W - t))$. The autocorrelation of $\Lambda_W$ is $\eta(m) = f_W(m\alpha)$. The points $m\alpha$ are dense and $f_W$ is continuous. So **two windows give the same diffraction exactly when they have the same covariogram.**

A shift or a reflection of the window never changes the diffraction. We call *twin* of $W$ a window with the same covariogram that is neither a shift nor a reflection of $W$. We only compare quasicrystals of this kind: same rotation, another window.

## The diffraction counts the pieces

**Lemma.** If $W$ has $p$ pieces, then for $t$ small enough,
$$f_W(t) = \lambda(W) - p\thinspace|t|.$$

*Proof.* When $W$ moves by $t$, less than the length of every piece and of every gap, each piece loses $|t|$ at one end. $\square$

So $p$ can be read in the diffraction. It can also be read in the word, with a near-period $q$: the density of $n$ with $w(n) \ne w(n+q)$ is $2p\thinspace\lVert q\alpha\rVert$ when $\lVert q\alpha\rVert$ is small enough. This extends [Theorem A](near-periods.md), where $p = 1$. **The near-period 47 of Cedra counts the pieces of the window** ($N = 10^6$, cells of width $1/64$):

| window | pieces | measured with $q = 47$ |
|---|---|---|
| one interval | 1 | 1.000 |
| record pair, A and B (below) | 3 | 3.000 and 3.000 |
| twins of Theorem E, $s = 10$, A and B | 4 | 4.000 and 4.000 |

## Theorem F: one piece, no twin

> If $W$ is an arc, it has no twin. In particular the original Cedra quasicrystals, with windows $[0, 1/\varphi)$ and $[0, \alpha)$, are determined by their diffraction, up to a shift of the window.

*Proof.* Let $W'$ have the same covariogram. By the lemma it has one piece, so it is an arc. Its length is $f_{W'}(0) = f_W(0)$. $\square$

## Two and three pieces

A recent paper, *Fourier phase retrieval for finite unions of intervals* ([arXiv:2606.19855](https://arxiv.org/abs/2606.19855), 2026), treats sets of the real line: one or two intervals are always determined, up to a shift or a reflection, and three are not always. This applies here to windows that fit in less than a third of the circle (see the first step of the proof of Theorem G).

Its example with three intervals is $[0,5] \cup [6,9] \cup [11,12]$ and $[0,1] \cup [2,8] \cup [10,12]$. Cut into unit cells, these are the sets
$$\lbrace0,1,2,3,4,6,7,8,11\rbrace\quad\text{and, after a reflection,}\quad \lbrace0,1,4,5,6,7,8,9,11\rbrace.$$
This is the record pair of [Homometry](https://github.com/cedrati/Homometry): 84 triples of cells on each side, and only 4 differ, the smallest number possible.

## Theorem G: the twins of Theorem E go by two

Take $A$ and $B$ as in Theorem E, with $s \ge 10$, and cells of width $e < 1/(3(s+6))$. In Theorem E the windows filled half of the circle; here they fit in less than a third.

> $W_B$ is the only twin of $W_A$, up to a shift or a reflection, among all finite unions of arcs.

*Proof.* Let $W'$ have the covariogram of $W_A$, and put $\ell = (s+6)e < 1/3$.

**1. Back to the line.** $f_{W'}$ vanishes for $\lVert t\rVert \ge \ell$, so two points of $W'$ are never more than $\ell$ apart on the circle. Then $W'$ lies in an arc of length at most $\ell$. Indeed, take a point $x$ of $W'$ and unroll the circle around it. All of $W'$ is in $[x - \ell, x + \ell]$. Two points of this interval at distance $d$ are at distance $\min(d, 1-d)$ on the circle, and $1 - d \ge 1 - 2\ell > \ell$, so $d \le \ell$. We may now work on the line.

**2. The ends.** Let $D_W$ be the sum of $y^{x}$ over the left ends $x$ of the pieces, minus the same sum over the right ends. Real exponents are allowed. Equal covariograms mean $D_{W'}D_{W'}^\circ = D_{W_A}D_{W_A}^\circ$, where $^\circ$ changes $y$ into $1/y$. With $y$ standing for one cell, $D_{W_A} = (1-y)A(y) = P\thinspace N$, with $P = 1 - y^2 + y^3$ and $N = 1 - y^{s-3} + y^s - y^{s+3}$ (Homometry, notes 20 and 23).

**3. $P$ cannot be split, even with finer cells.** The exponents that occur generate a free group of finite rank, in which one cell may be a multiple $k$ of a generator. So we need $P(u^k)$ to be irreducible for every $k$. The number $\theta = -1/\rho$ is a root of $P$, where $\rho \approx 1.3247$ is the plastic number. By the criterion of Capelli, it is enough that $\theta$ is not a $p$-th power in $\mathbb{Q}(\theta)$ for a prime $p$, and is not $-4c^4$.
   - If $\theta = \beta^p$, then $\beta$ is an algebraic integer of degree 3. It is not reciprocal, because its degree is odd and it is not $\pm 1$. By Smyth's theorem its Mahler measure is at least $\rho$, so that of $\theta$ is at least $\rho^p$. But it is $\rho$.
   - If $\theta = -4c^4$, taking norms gives $N(c)^4 = 1/64$, impossible for a rational number.

**4. Only four ends to place.** So $P$ divides $D_{W'}$ or $D_{W'}^\circ$. After a reflection, $D_{W'} = P\thinspace v$ and $v v^\circ = N N^\circ$, with $v(1) = 0$. The end of the proof is the one of note 23: the squares of the coefficients of $v$ add up to 4, so $v$ has two coefficients $+1$ and two $-1$. The distances 3, 6, $s-3$, $s$, $s+3$ then leave only $\pm N$ and $\pm N^\circ$, up to a shift. This gives $W_A$, or a reflection of $W_B$. $\square$

*What is checked.* For windows made of the same cells, Lean (`UnJumeau.un_seul_jumeau` in Homometry). For cells cut into 1 to 6 parts and $s = 10$ to $16$, a factorization by computer finds $A$ and $B$ only. Step 3 uses Smyth's theorem (1971), which is not in Lean.

For the wider windows of Theorem E, we do not know whether there is another twin.

## Proposition 1: as many as we like

> For every $k$ there are $2^{k-1}$ windows with the same covariogram, no two of them related by a shift or a reflection.

*Proof.* Take $S = T_0 + 8T_1 + 64T_2 + \dots + 8^{k-1}T_{k-1}$, where each $T_i$ is $\lbrace0,1,3\rbrace$ or its mirror image $\lbrace0,2,3\rbrace$. As a polynomial, $S(y) = \prod_i T_i(y^{8^i})$. Replacing one $T_i$ by its mirror image does not change $S(y)S(1/y)$, up to a shift inside the factor. So the $2^k$ sets have the same differences. They are different, because the digits in base 8 are unique, and a reflection changes all the $T_i$ at once. This leaves $2^{k-1}$ sets. Use them as windows, with cells small enough. $\square$

The sets of cells do not need to be this large: [Homometry](https://github.com/cedrati/Homometry) lists four sets of 14 cells with one list of distances (checked in Lean, `Pieces.four`).

## Theorem H: what the detector loses

A peak has an intensity and a phase. The detector records the intensity only.

> Let $e$ be the width of a cell, and $y = e^{-2i\pi j e}$. The peaks of $\Lambda_A$ and $\Lambda_B$ at $j\alpha$ have the same intensity, and their amplitudes satisfy
> $$a_B(j\alpha) = \frac{1 - y + y^3}{1 - y^2 + y^3}\thickspace  a_A(j\alpha).$$

*Proof.* $a_A(j\alpha) = \widehat{1_{W_A}}(j)$ is $A(y)$ times a factor that only depends on the cell, and the same for $B$. By Homometry (`Prix.passe_tout`, Lean), $(1 - y^2 + y^3)\thinspace B(y) = (1 - y + y^3)\thinspace A(y)$. The first factor has no zero of modulus 1. For $|y| = 1$, the two factors are mirror images, up to a power of $y$, so they have the same modulus. $\square$

The whole difference between the twins is this angle, and it does not depend on $s$ except through $e$ ($s = 10$, $e = 1/64$, $N = 10^6$):

| peak $j$ | intensity, A and B | phase shift, measured | formula |
|---|---|---|---|
| 1 | $1.997 \times 10^{-2}$ | −5.74° | −5.74° |
| 2 | $1.052 \times 10^{-2}$ | −12.18° | −12.18° |
| 3 | $3.12 \times 10^{-3}$ | −20.32° | −20.32° |
| 5 | $6.37 \times 10^{-4}$ | −50.78° | −50.79° |
| 6 | $7.02 \times 10^{-4}$ | −85.90° | −85.90° |

The tile $1 - y^2 + y^3$ vanishes at $-1/\rho$. So **the plastic number appears twice in this project**: it builds the twins, and it is the number behind R2, the sequence that beats Cedra in [dimension 2](higher-dimensions.md). We see no deeper link between the two.

## In the plane

The same questions make sense for planar quasicrystals built by cut and project with one window in a plane.

**Twins as close as we like.** Choose two independent vectors $v, w$ and a small parallelogram $R = [0,1)v + [0,1)w$. The windows $\bigcup_{a \in A}(R + av)$ and $\bigcup_{b \in B}(R + bv)$ have the same covariogram, because it only depends on the differences $a - a'$. They share a proportion $1 - 2/s$ of their area. They are not related by a translation or a point reflection, because their sections along $v$ would be. So planar quasicrystals also have twins as close as we like. These windows are thin strips, not the windows of famous tilings.

**A symmetric convex window has no twin.** Let $W$ be convex with a centre of symmetry, for example the regular octagon of the Ammann–Beenker tiling. Let $W'$ have the same covariogram. The set of differences of $W'$ lies in $W - W$, which is $W$ enlarged by 2, of area $4\lambda(W) = 4\lambda(W')$. By the Brunn–Minkowski inequality, its area is also at least $4\lambda(W')$, with equality only if $W'$ is convex and has a centre of symmetry. Then $W' - W' = 2W'$ up to a shift, so $W'$ is a shift of $W$. $\square$

For any convex window, Averkov and Bianchi proved that no *other convex* window has the same covariogram ([arXiv:0711.0572](https://arxiv.org/abs/0711.0572)). The Penrose tilings use several windows at the same time. **For them the question stays open here.**

## What is known

- Baake and Grimm (2007), [arXiv:math/0610411](https://arxiv.org/abs/math/0610411): homometric model sets and covariograms, with a planar example.
- Averkov and Bianchi (2009): convex windows in the plane.
- *Fourier phase retrieval for finite unions of intervals* (2026): one, two and three intervals. Read in part.
- C. J. Smyth (1971), and Capelli's criterion: classical, used in the proof of Theorem G.
- Theorem F, Proposition 1 and the octagon follow from standard arguments and are probably known. We have not found Theorem G or Theorem H for this family, but our search was short.
