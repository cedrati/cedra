# What sees the twins? Primes, electrons, and the edge of chaos

*Olivier Cedrati, with Claude (Anthropic), December 2026*

[Theorem E](homometric-twins.md) gives two different Cedra quasicrystals, A and B, with exactly the same diffraction. X-rays cannot tell them apart. This note looks for detectors that can.

| Detector | Does it tell A from B? | Status |
|---|---|---|
| X-rays (all pairs of points) | no | Theorem E |
| primes, one at a time | no | Vinogradov, 1937 |
| primes in progressions $p, p+d, p+2d$ | **yes**: 1/32 against 17/512 | Theorem I |
| an electron on the chain | **yes**, at every strength | Theorem J |

A last section measures how the rotation number of Cedra resists chaos, next to the golden ratio.

Numbers are reproduced by [`cedra_detectors.py`](../cedra_detectors.py) and [`cedra_chaos.c`](../cedra_chaos.c), and covered by [`test_cedra.py`](../test_cedra.py). Status: written proofs, not reviewed by a human; two finite steps are checked in Lean ([`Detectors.lean`](../lean/Detectors.lean)). We found no earlier text on these two questions, but our search was short, and we claim no novelty.

## Setting

$\alpha = \ln C$. The circle is cut into 32 cells, and the twins are the smallest ones of Theorem E:

$$A = \lbrace0,1,3,4,5,6,9,10,11,15\rbrace, \qquad B = \lbrace0,3,4,5,6,8,9,10,14,15\rbrace.$$

$\Lambda_A$ is the set of the integers $n$ such that $n\alpha$, modulo 1, falls in a cell of $A$. The same for $B$. Both have density $10/32$.

## A pattern that B never shows

> The pattern $n, n+16, n+48$ has density $0.02255$ in $\Lambda_A$. It **never** occurs in $\Lambda_B$.

*Proof.* Measure positions in cells. A step of 16 moves back by $\delta = 320 - 512\alpha = 4.0928\ldots$ cells, and a step of 48 by $3\delta = 12.278\ldots$ cells. Suppose that $n$, $n+16$, $n+48$ fall in the cells $p$, $q$, $r$ of $B$. Then $p - q$ is 4 or 5, and $p - r$ is 12 or 13. In $B$, the second condition leaves only $p = 15$ and $r = 3$, and then the first one leaves $q = 10$. So the position $x$ of $n$ satisfies $x < 11 + \delta < 15.1$ and $x \ge 3 + 3\delta > 15.2$, a contradiction. $\square$

This is `Detectors.never_in_B` in Lean, where the bounds $4.09 < \delta < 4.1$ are an assumption. In $A$, the cells $15, 11, 3$ are all present, which gives the density.

In the same way, Theorem E showed that $n, n+2, n+3$ never occurs in $\Lambda_A$ and has density $0.01599$ in $\Lambda_B$.

## Primes

Now keep only the prime numbers in each quasicrystal. Up to 20 million:

| | in A | in B |
|---|---|---|
| share of the 1,270,607 primes | 0.3120 | 0.3113 |
| pairs of primes $p, p+6$ | 20,356 | 20,096 |
| triples of primes $p, p+16, p+48$ | **339** | **0** |

The first line tends to $10/32 = 0.3125$ for both: this is Vinogradov's theorem on the numbers $p\alpha$. The second line should give the same count for both in the long run; nothing is proved for a fixed gap, since we do not even know that there are infinitely many pairs. In the third line, the zero is the pattern above. Whether the 339 grows without end is not known either.

For progressions, everything can be proved.

> **Theorem I.** Among the progressions $p, p+d, p+2d$ made of odd primes up to $N$, with $d > 0$, the share that lies in $\Lambda_A$ tends to $1/32$, and the share that lies in $\Lambda_B$ tends to $17/512$. The second is larger by one sixteenth.

*Proof.* Let $f$ be the indicator of the window, with Fourier coefficients $c_a$. Approximate it from above and from below by trigonometric polynomials; since a window is a finite union of arcs, the error is as small as we like. We are left with sums, over the progressions $p_1, p_2, p_3$ of primes, of $e^{2i\pi\alpha(ap_1 + bp_2 + cp_3)}$, where $a, b, c$ are integers.

Put $S(\theta) = \sum_{p \le N} (\ln p)\thickspace e^{2i\pi p\theta}$. With the usual weights, the sum is the integral over $\theta$ of $S(\theta + a\alpha)\thickspace S(\theta + c\alpha)\thickspace S(b\alpha - 2\theta)$. Fix $\varepsilon > 0$. By Vinogradov and Siegel–Walfisz, there is $Q$, which only depends on $\varepsilon$, such that $|S(\beta)| \le \varepsilon N$ unless $\beta$ is at distance at most $Q/N$ from a fraction with denominator at most $Q$.

- If the three factors are larger than $\varepsilon N$ for the same $\theta$, then $(a - c)\alpha$ and $(2a + b)\alpha$ are at distance $O(Q/N)$ from fractions with bounded denominators. As $\alpha$ is irrational, for $N$ large this forces $c = a$ and $b = -2a$.
- Otherwise one factor is at most $\varepsilon N$ for every $\theta$. Bourgain's estimate, that the integral of $|S|^{5/2}$ is $O(N^{3/2})$, and Hölder's inequality bound the integral by $O(\varepsilon^{1/2} N^2)$, which is negligible.

When $c = a$ and $b = -2a$, the exponential is 1 on every progression, because $p_1 + p_3 = 2p_2$. So the share tends to $\sum_a c_a^2\thinspace c_{-2a}$. This is the share of the progressions $x, x+t, x+2t$ of the circle that lie in the window.

It remains to compute it for cells. For three cells $p, q, r$, the chance that $x + z = 2y$ is possible depends on $k = p + r - 2q$ only: the weight is $1/2$ for $k = 0$, $1/4$ for $k = \pm1$, and 0 otherwise. Counting in $A$ and $B$ gives $128/4096$ and $136/4096$. $\square$

The last count is `Detectors.progressions` in Lean. The rest uses classical theorems that are not in Lean. The convergence is slow:

| $N$ | primes, in A | primes, in B | all integers, in A | all integers, in B |
|---|---|---|---|---|
| $3 \times 10^5$ | 0.0311 | 0.0337 | 0.0312 | 0.0332 |
| $10^7$ | 0.0311 | 0.0328 | 0.0313 | 0.0332 |
| limit | 0.03125 | 0.03320 | 0.03125 | 0.03320 |

*What this does not say.* Cedra teaches nothing new about primes. It is the other way round: the primes are used as a detector. They work here because a progression looks at three points at a time.

## An electron on the chain

Put an electron on the integers. It hops from each site to its two neighbours, and a site of $\Lambda$ costs the energy $s$. This is the standard "tight-binding" model:

$$(H\psi)(n) = \psi(n+1) + \psi(n-1) + s\thickspace 1_\Lambda(n)\thickspace\psi(n).$$

The *density of states* tells which share of the energy levels lies below each energy.

> **Theorem J.** For every strength $s \ne 0$, the electron has different densities of states on $\Lambda_A$ and on $\Lambda_B$. Their first eight moments are equal, and the ninth moments differ by
> $$\mu_9(B) - \mu_9(A) = 18\thinspace s^3\thickspace (2d_B - d_A) = 0.15694\ldots\thickspace s^3,$$
> where $d_B = 0.01599$ and $d_A = 0.02326$ are the densities of the pattern $n, n+1, n+3$ in B and in A.

*Proof.* The moment $\mu_m$ is the average over $n$ of the diagonal entry of $H^m$. It is a sum over the closed walks of $m$ steps, where each step is a hop, or a stay on a site of $\Lambda$ that gives a factor $s$. So a walk counts the density of the pattern formed by the sites where it stays.

- *One or two different sites.* The density is the same for A and B: this is what the diffraction says.
- *Three different sites or more.* The walk spans at least two steps, so it has at least 4 hops. With 4 hops, it stays inside three neighbours $n, n+1, n+2$. That pattern has density 0 in both. With 6 hops or more, three stays need at least 9 steps.

So the moments 1 to 8 agree. In the ninth, the only walks left have 6 hops and 3 stays on different sites. If they stay inside three neighbours, they count 0. Otherwise they go straight from $n$ to $n+3$ and back, and stay on $n$, on $n+3$, and once on $n+1$ or on $n+2$. The middle site is crossed twice, so there are 2 cyclic walks for each of the two patterns, and 9 starting points. This gives $18\thinspace s^3$ times the total density of the patterns $n, n+1, n+3$ and $n, n+2, n+3$. This total is $d_A + 0$ in A and $2d_B$ in B. A bounded density of states is determined by its moments, so the two are different. $\square$

The program computes the nine moments exactly, as sums over all walks: the first eight are equal, and the ninth agrees with the formula.

**The peaks open the gaps.** Forbidden energies, or *gaps*, can only appear where the share of states below is $j\alpha$ modulo 1: the same labels $j$ as the diffraction peaks. When $s$ is small, the width of a gap only depends, to first order, on the intensity of its peak, so the twins look alike. When $s$ grows, the phases enter, and the twins separate:

| gap $j$ | share of states below | width in A, $s = 0.1$ | width in B, $s = 0.1$ | width in A, $s = 0.5$ | width in B, $s = 0.5$ |
|---|---|---|---|---|---|
| 1 | 0.6170 | 0.039 | 0.038 | 0.159 | 0.153 |
| 2 | 0.2340 | 0.009 | 0.009 | 0.043 | 0.026 |
| 3 | 0.8510 | 0.008 | 0.008 | **0.002** | **0.024** |
| 5 | 0.0850 | – | – | **0.012** | **0.001** |

(Chain of 4 million sites; the widths are computed, not proved, and the smallest ones are slightly overestimated.)

One image, two materials: an energy can be forbidden in one twin and allowed in the other.

## The edge of chaos

The *standard map* is the simplest model of the passage from order to chaos:

$$y' = y - \frac{K}{2\pi}\sin(2\pi x), \qquad x' = x + y'.$$

At $K = 0$, each point turns forever with its own rotation number. When $K$ grows, the curves of regular motion break one after the other. Greene (1979) found that the golden one is the last to break, near $K = 0.971635$. His method follows the periodic orbits given by the best fractions $p/q$ of the rotation number, and looks for the $K$ where their *residue* reaches about 1/4.

| golden ratio $p/q$ | $K$ | | Cedra $p/q$ | $K$ |
|---|---|---|---|---|
| 55/89 | 0.97165 | | 5/8 | 0.96903 |
| 89/144 | 0.97163 | | 8/13 | 0.97263 |
| 233/377 | 0.97163 | | 29/47 | 0.96643 |
| 610/987 | 0.97164 | | 849/1376 | 0.93528 |
| | | | 878/1423 | 0.93474 |
| | | | 3483/5645 | 0.93474 |
| | | | 4361/7068 | 0.93460 |

Cedra follows the golden ratio up to 8/13, then falls. **Its curve breaks near $K = 0.935$, well before the golden one.** The reason is the large quotient 29 that follows 29/47 in the continued fraction: $\alpha$ is too close to the fraction $29/47$, and the resonance of period 47 eats the curve. This is the near-period 47 seen once more.

*Status.* Measured, in quadruple precision. In double precision, the results are already wrong in the third digit at $q = 1376$. Greene's criterion is only proved in part, and the next large quotient of $\alpha$, 34, comes just after 7068: it can lower the value a little more.

## References

- J. M. Greene, *A method for determining a stochastic transition*, J. Math. Phys. 20 (1979), 1183–1201. Not read directly.
- A. Berretti, G. Gentile, [*Scaling of the critical function for the standard map*](https://arxiv.org/abs/math/0305220) (2003): how the threshold falls near a rational rotation number. Abstract only.
- S. Hesseling, F. Ramírez, [*Duffin–Schaeffer examples, real residue systems, and Bohr-set primes*](https://arxiv.org/abs/2602.23511) (2026), and S. Jain, [*Additive problems with primes from a thin Bohr set*](https://arxiv.org/abs/2508.12139) (2025): primes selected by a rotation, and their progressions. Abstracts only.
- N. Macé, A. Jagannathan, F. Piéchon, [*Gap structure of 1D cut and project Hamiltonians*](https://arxiv.org/abs/1704.06463) (2017): gaps and their labels. Abstract only.
- U. Grimm, M. Baake, [*Homometric point sets and inverse problems*](https://arxiv.org/abs/0808.0094) (2008): model sets with one diffraction. Read in part.
- J. Bourgain, *On $\Lambda(p)$-subsets of squares*, Israel J. Math. 67 (1989), and B. Green, *Roth's theorem in the primes*, Ann. of Math. 161 (2005): the estimate used for Theorem I. Not read directly.
