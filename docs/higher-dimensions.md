# Cedra in higher dimensions: the Galois orbit

*Olivier Cedrati, November 2026*

A one-dimensional Kronecker sequence cannot fill the square: the pairs $(\lbrace n\alpha\rbrace, \lbrace(n+1)\alpha\rbrace)$ lie on two lines. To sample in $d$ dimensions one needs $d$ numbers $\theta_1, \dots, \theta_d$ such that $1, \theta_1, \dots, \theta_d$ are linearly independent over $\mathbb{Q}$. Cedra comes with natural partners, its **Galois conjugates**. This note proves that their logarithms are independent, using a prime number hidden in the minimal polynomial, and then measures honestly how good the resulting point sets are. Numbers are reproduced by [`cedra_multidim.py`](../cedra_multidim.py) and covered by [`test_cedra.py`](../test_cedra.py).

## The Galois orbit

$C$ lives in $K = \mathbb{Q}(\sqrt{2}, \sqrt{3})$, whose Galois group has four elements (the sign changes of $\sqrt{2}$ and $\sqrt{3}$). The four conjugates are the roots of $P(x) = 4x^4 + 32x^3 + 36x^2 - 112x - 167$:

| | expression | value | $\ln\lvert C_i\rvert$ |
|---|---|---|---|
| $C_1 = C$ | $\sqrt{3} + \tfrac{3}{2}\sqrt{2} - 2$ | 1.853371 | 0.617006 |
| $C_2$ | $\sqrt{3} - \tfrac{3}{2}\sqrt{2} - 2$ | -2.389270 | 0.870988 |
| $C_3$ | $-\sqrt{3} + \tfrac{3}{2}\sqrt{2} - 2$ | -1.610730 | 0.476688 |
| $C_4 = -(C + 4)$ | $-\sqrt{3} - \tfrac{3}{2}\sqrt{2} - 2$ | -5.853371 | 1.767018 |

## Theorem D

$$\boxed{\ 1,\ \ln\lvert C_1\rvert,\ \ln\lvert C_2\rvert,\ \ln\lvert C_3\rvert,\ \ln\lvert C_4\rvert \text{ are linearly independent over } \mathbb{Q}\ }$$

Consequently, by Weyl's criterion, the sequence $\big(\lbrace n \ln\lvert C_1\rvert\rbrace, \dots, \lbrace n \ln\lvert C_4\rvert\rbrace\big)$ is equidistributed in $[0,1)^4$, and so is every sub-family in lower dimension.

### The prime 167

The key is the constant term of $P$.

- $2C$ is an algebraic integer, and its norm is $N(2C) = 2^4 \prod C_i = 16 \cdot (-167/4) = -668 = -2^2 \cdot 167$.
- $167$ is prime, $167 \equiv 7 \pmod 8$ and $167 \equiv -1 \pmod{12}$, so 2 and 3 are both squares modulo 167. Hence 167 **splits completely** in $K$, into four distinct prime ideals of norm 167, which the Galois group permutes simply transitively. Equivalently, $P$ has four distinct roots modulo 167: $0, 39, 124, 163$.

**Lemma.** Each $C_i$ is divisible by exactly one prime $\mathfrak{p}_i$ above 167, with multiplicity 1, and the $\mathfrak{p}_i$ are pairwise distinct.

*Proof.* The ideal $(2C_1)$ has norm $668 = 4 \cdot 167$, and each prime above 167 has norm 167. So exactly one of them, $\mathfrak{p}_1$, divides $2C_1$, with exponent 1; since 2 is prime to 167, the same holds for $C_1$. Applying the Galois automorphism $g_i$ that sends $C_1$ to $C_i$, the prime $\mathfrak{p}_i = g_i(\mathfrak{p}_1)$ is the only one above 167 that divides $C_i$. The $g_i$ are distinct and act simply transitively, so the $\mathfrak{p}_i$ are distinct. $\square$

### Proof of Theorem D

Suppose $c_0 + \sum_i c_i \ln\lvert C_i\rvert = 0$ with integers $c_i$ (clear denominators).

- If $c_0 \neq 0$: $e^{-c_0} = \prod_i \lvert C_i\rvert^{c_i}$ is algebraic, which contradicts the Lindemann theorem ($e^a$ is transcendental for every nonzero algebraic $a$).
- If $c_0 = 0$: $\prod_i C_i^{c_i} = \pm 1$. Taking the $\mathfrak{p}_j$-adic valuation, the lemma gives $c_j = 0$ for every $j$. $\square$

**A two-line proof in dimension 2.** For the pair $(C_1, C_2)$ alone, there is an elementary argument. The automorphism $\sqrt{2} \mapsto -\sqrt{2}$ swaps $C_1$ and $C_2$. So a relation $C_1^a C_2^b = \pm 1$ implies $C_2^a C_1^b = \pm 1$. Multiplying and dividing gives $(C_1C_2)^{a+b} = \pm 1$ and $(C_1/C_2)^{a-b} = \pm 1$. Since $\lvert C_1C_2\rvert = 4\sqrt{3} - 2.5 \approx 4.43$ and $\lvert C_1/C_2\rvert \approx 0.78$ are not 1, we get $a = b = 0$.

## How good are these point sets?

Theorem D guarantees convergence, not speed. We measure the $L^2$ star discrepancy (Warnock's exact formula; lower is better) against standard constructions.

**Dimension 2**

| point set | N = 500 | N = 2000 |
|---|---|---|
| Cedra $(\ln C_1, \ln\lvert C_2\rvert)$ | $7.3 \times 10^{-3}$ | $1.6 \times 10^{-3}$ |
| Cedra $(\ln C_1, \ln\lvert C_3\rvert)$ | $1.6 \times 10^{-2}$ | $1.9 \times 10^{-3}$ |
| R2 (plastic number) | $3.7 \times 10^{-3}$ | $\mathbf{6.6 \times 10^{-4}}$ |
| $(\sqrt{2}, \sqrt{3})$ | $3.9 \times 10^{-3}$ | $1.1 \times 10^{-3}$ |
| Halton (2, 3) | $\mathbf{2.6 \times 10^{-3}}$ | $7.4 \times 10^{-4}$ |
| pseudo-random | $1.8 \times 10^{-2}$ | $5.9 \times 10^{-3}$ |

**Dimension 4**, N = 1500

| point set | $L^2$ star discrepancy |
|---|---|
| Cedra, all four conjugates | $4.6 \times 10^{-3}$ |
| $(\sqrt{2}, \sqrt{3}, \sqrt{5}, \sqrt{7})$ | $2.8 \times 10^{-3}$ |
| Halton (2, 3, 5, 7) | $\mathbf{1.4 \times 10^{-3}}$ |
| pseudo-random | $5.2 \times 10^{-3}$ |

**Simultaneous approximation.** The 2D analogue of the near-periods is an $n$ for which both $\lVert n\theta_1\rVert$ and $\lVert n\theta_2\rVert$ are small. Dirichlet's theorem gives infinitely many $n$ with $n \max(\lVert n\theta_1\rVert, \lVert n\theta_2\rVert)^2 \le 1$. A pair is *badly approximable* when this quantity stays bounded below, which is what makes a 2D Kronecker sequence uniform. The smallest values up to $n = 2 \times 10^6$:

| pair | smallest $n \max(\cdot)^2$ | at $n$ |
|---|---|---|
| R2 (plastic number, cubic field) | 0.172 | 31 572 |
| Cedra $(\ln C_1, \ln\lvert C_2\rvert)$ | 0.076 | 248 |
| $(\sqrt{2}, \sqrt{3})$ | 0.015 | 326 491 |

R2 comes from a cubic field, so the pair is provably badly approximable (Perron, Cassels). That explains why it wins. The Cedra pair is transcendental, so, like almost every pair (Khintchine), it is expected *not* to be badly approximable, though this is not proven.

## Littlewood products

The **Littlewood conjecture** (1930s, open) states that for every pair $(a, b)$,
$$\inf_{n \ge 1}\ n\thinspace\lVert na\rVert\thinspace\lVert nb\rVert = 0.$$
It is known for almost every pair (Gallagher), the possible exceptions form a set of Hausdorff dimension 0 (Einsiedler, Katok, Lindenstrauss), and it holds automatically when $a$ or $b$ is not badly approximable. Explicit pairs for which it is proven are rare (de Mathan, Adamczewski–Bugeaud).

For the Cedra pair $a = \ln C_1$, $b = \ln\lvert C_2\rvert$, the conjecture would follow from the unboundedness of the partial quotients of $\ln C$, which is expected but not known. What can be done is to exhibit explicit witnesses. For $n = q_k$, a convergent denominator of $a$,
$$q_k \lVert q_k a\rVert\thinspace\lVert q_k b\rVert \thickspace<\thickspace\frac{\lVert q_k b\rVert}{a_{k+1}} \thickspace\le\thickspace\frac{1}{2\thinspace a_{k+1}},$$
so every large partial quotient produces a small Littlewood product.

**Brute force** up to $n = 10^7$: the best value for the Cedra pair is already reached at $n = 47$ ($2.1 \times 10^{-3}$, thanks to $a_8 = 29$), and nothing better appears up to $10^7$. R2 reaches $1.2 \times 10^{-4}$ and $(\sqrt{2}, \sqrt{3})$ reaches $1.8 \times 10^{-3}$.

**Along the convergents** (computed with 6 000 digits, so every value is certified):

| $k$ | digits of $n = q_k$ | $n\thinspace\lVert na\rVert\thinspace\lVert nb\rVert$ | cause |
|---|---|---|---|
| 7 | 2 ($n = 47$) | $2.1 \times 10^{-3}$ | $a_8 = 29$ |
| 30 | 14 | $2.6 \times 10^{-4}$ | |
| 135 | 67 | $2.6 \times 10^{-5}$ | $a_{136} = 8\thinspace388$ |
| 748 | 379 | $1.5 \times 10^{-5}$ | |
| 4090 | 2 117 | $\mathbf{1.5 \times 10^{-7}}$ | $a_{4091} = 73\thinspace852$ |

So there is an explicit integer $n$ with 2 117 digits such that $n\thinspace\lVert n \ln C_1\rVert\thinspace\lVert n \ln\lvert C_2\rvert\rVert < 1.5 \times 10^{-7}$. This is evidence for the conjecture on this pair, not a proof: a proof would need infinitely many such witnesses with values tending to 0. Reproduced by [`cedra_littlewood.py`](../cedra_littlewood.py).

## Conclusion

- **Proven:** the Galois orbit of $C$ yields a 4-dimensional Kronecker sequence that is equidistributed, through a short argument combining the prime $167$ and Lindemann's theorem.
- **Measured:** these point sets beat random sampling in 2D, but not standard low-discrepancy constructions (R2, Halton). In 4D, at N = 1500, they are at the level of random sampling.
- **Explicit:** an integer with 2 117 digits gives a Littlewood product below $1.5 \times 10^{-7}$ for the Cedra pair, a certified witness in a direction where explicit examples are rare.
- For practical quasi-Monte Carlo in several dimensions, use R2 or Halton/Sobol. The interest of the Cedra orbit is structural, not numerical.
