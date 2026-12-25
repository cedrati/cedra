# Homometric twins: one diffraction, two quasicrystals

*Olivier Cedrati, with Claude (Anthropic), December 2026*

[Theorem C](diffraction.md) gives the diffraction of a Cedra model set exactly. Can we go back, from the diffraction to the quasicrystal? **No.** This note builds pairs of different Cedra quasicrystals with exactly the same diffraction. The larger the construction, the more alike the twins are. The finite sets behind them come from a companion project, [Homometry](https://github.com/cedrati/Homometry). Numbers are reproduced by [`cedra_twins.py`](../cedra_twins.py) and covered by [`test_cedra.py`](../test_cedra.py).

That windows with the same covariogram give model sets with the same diffraction is due to Baake and Grimm (2007). What is added here is an explicit family for the Cedra rotation, and a measure of how close the twins are. We have not found this family used in this way, but our search was short.

## Construction

Let $s \ge 10$, and let $K$ be the set formed by $0$, the integers from $3$ to $s-4$, and $s-1, s, s+5$. Put

$$A = K \cup \lbrace1, s+1\rbrace, \qquad B = K \cup \lbrace s-2, s+4\rbrace.$$

These sets have $s$ points and diameter $s + 5$. They have the same multiset of differences, and they are not related by a shift or a reflection (proved in Homometry, note 04, and checked there in Lean).

Cut the circle into $2(s+6)$ cells of width $e = 1/(2(s+6))$, and take the windows

$$W_A = \bigcup_{a \in A} [ae, (a+1)e), \qquad W_B = \bigcup_{b \in B} [be, (b+1)e).$$

The twins are $\Lambda_A = \lbrace n : \lbrace n\alpha\rbrace\in W_A\rbrace$ and $\Lambda_B = \lbrace n : \lbrace n\alpha\rbrace\in W_B\rbrace$, with $\alpha = \ln C$. Both have density $se$.

## Theorem E

> 1. $\Lambda_A$ and $\Lambda_B$ have the same autocorrelation, hence the same diffraction.
> 2. They are not related by a translation or a reflection, even after changing a set of density zero.
> 3. They have a proportion $1 - 2/s$ of their points in common.
> 4. Their three-point correlations agree for all pairs of lags $(m_1, m_2)$, except a set of density at most $90/(s+6)^2$.

So, as $s$ grows, the twins become as close as we like, in positions and in three-point correlations, while the diffraction never separates them.

**Proof of 1.** By Weyl's theorem, $\eta(m) = \lambda(W \cap (W - m\alpha))$. The window lies in an arc of length $(s+6)e = 1/2$, so $W$ and its translate cannot meet on both sides of the circle. With $m\alpha \equiv te$ and $|t| \le s + 6$, this gives
$$\eta(m) = e \sum_{p, q} \max(0,\ 1 - |t - (q - p)|),$$
where $p, q$ run over $A$, or over $B$. The sum only depends on the multiset of differences $q - p$. The diffraction is the Fourier transform of $\eta$. $\square$

**Proof of 2.** Suppose $\Lambda_B = \pm\Lambda_A + c$ up to density zero. By equidistribution, $W_B = \pm W_A + c\alpha$ up to measure zero. Each window has only one gap of length at least $1/2$ on the circle, so its two outer ends are sent to the outer ends of the other. Hence $B$ is a shift or a reflection of $A$, which is false. $\square$

**Proof of 3.** $A$ and $B$ share the $s - 2$ points of $K$. $\square$

**Proof of 4.** As in the proof of 1, the density of the $n$ with $n, n + m_1, n + m_2 \in \Lambda$ is
$$e \sum_{p,q,r} h\big(u - (q-p),\ v - (r-p)\big), \qquad m_1\alpha \equiv ue,\ m_2\alpha \equiv ve,$$
where $h(x, y) = \lambda([0,1) \cap ([0,1) - x) \cap ([0,1) - y))$. This function vanishes outside the hexagon $|x|, |y|, |x - y| < 1$, whose area is 3. Terms with a repeated point only depend on the differences, so they are the same for $A$ and $B$. Let $M$ be the number of pairs $(q - p, r - p)$, with $p, q, r$ distinct, that occur a different number of times in $A$ and in $B$. The correlations can only differ when $(u, v)$ lies in one of $M$ hexagons, of total area at most $3Me^2$ on the torus. By equidistribution of $(m_1\alpha, m_2\alpha)$, this bounds the density of such lags.

It remains to see that $M \le 120$. By the tiling identity of Homometry (note 20, checked in Lean), $A(y) = P(y)Q(y)$ and $B(y) = P(1/y)Q(y)$ up to a shift, with $P = 1 - y^2 + y^3$ and $Q = N/(1-y)$, where $N$ has four terms. So the difference is $(\langle P\rangle - \langle P^\circ\rangle)\langle Q\rangle = -W\langle N\rangle$, where $W$ is a sum of six monomials. All exponents have the form $su + v$, where the coordinates of $u$ are $-1, 0, 1$ and those of $v$ are at most 8, so $M$ is the same for all $s \ge 17$. The script gives $M = 120$ there, and $M \le 120$ for $10 \le s \le 16$. Finally $3 \cdot 120 \cdot e^2 = 90/(s+6)^2$. $\square$

## The smallest twins ($s = 10$)

$A = \lbrace0,1,3,4,5,6,9,10,11,15\rbrace$, $B = \lbrace0,3,4,5,6,8,9,10,14,15\rbrace$, $e = 1/32$.

```
Λ_A:    7 10 13    17 18 20 23 26    31 33 36    41 44    54 57 60    64 65 67 70 73    78 80
Λ_B:  4 7 10 13 15 17 18 20 23    28 31    36 38 41 44 51 54 57 60 62 64 65 67 70    75 78
```

**Same two-point correlations** ($N = 10^6$):

| lag $m$ | 1 | 2 | 3 | 5 | 13 | 47 |
|---|---|---|---|---|---|---|
| $\Lambda_A$ | 0.02326 | 0.06250 | 0.18022 | 0.12500 | 0.22817 | 0.30966 |
| $\Lambda_B$ | 0.02326 | 0.06250 | 0.18023 | 0.12500 | 0.22817 | 0.30967 |
| theory | 0.02326 | 0.06250 | 0.18023 | 0.12500 | 0.22818 | 0.30967 |

**Different three-point correlations.** The pattern $n, n+2, n+3$ **never** occurs in $\Lambda_A$. In $\Lambda_B$ it occurs with density 0.0160, first at $15, 17, 18$. No diffraction experiment can see this, but [primes and electrons can](what-sees-the-twins.md).

## Larger twins

| $s$ | points in common | lags $(m_1, m_2)$ where three-point correlations can differ |
|---|---|---|
| 10 | 80 % | at most 35.2 % |
| 20 | 90 % | at most 13.3 % |
| 50 | 96 % | at most 2.9 % |
| 100 | 98 % | at most 0.8 % |

## What is known

- Baake and Grimm: *Homometric model sets and window covariograms*, Z. Kristallogr. 222 (2007), 54–58, [arXiv:math/0610411](https://arxiv.org/abs/math/0610411). The principle behind point 1, with a planar example.
- Deng and Moody: *How model sets can be determined by their two-point and three-point correlations*, 2009, [arXiv:0901.4381](https://arxiv.org/abs/0901.4381). For real internal spaces, as here, the two- and three-point correlations together determine the model set, up to translation and density zero. So the twins **must** differ in their three-point correlations. Theorem E shows that this difference can be as rare as we like.

**Next.** [When is diffraction enough?](unique-or-not.md) tells which quasicrystals have twins, and how many.

Nothing here uses the transcendence of $\ln C$: the same construction works for every irrational rotation.
