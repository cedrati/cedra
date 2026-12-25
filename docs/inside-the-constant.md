# Inside the constant

*Olivier Cedrati, with Claude (Anthropic), December 2026*

$C = \sqrt3 + \sqrt2 + \sqrt{1/2} - 2$ was made up for fun. Does it hide something? This note opens it. It finds one thing in geometry and one in arithmetic, and it says what is only luck.

<p align="center">
  <img src="../images/inside.svg" alt="Left: a cube with its long diagonal in blue, and the hexagon that cuts it in the middle in red. Right: a sunflower of 1,500 seeds with 47 clear arms." width="820">
</p>

## 1. There is a cube inside

Take a cube with edges of length 1.

- Its long diagonal has length $\sqrt3$.
- Cut the cube at the middle of this diagonal, at a right angle. The cut is a **regular hexagon**, whose corners are the middles of six edges. Its sides have length $\sqrt{1/2}$, so half of its perimeter is $3\sqrt{1/2} = \sqrt2 + \sqrt{1/2}$.

> **C = the diagonal + half of the belt around it − two edges.**

The two lengths go together. They are the two halves of one product:

$$C + 2 = \sqrt{3/2}\thickspace(\sqrt2 + \sqrt3).$$

*Proof.* $\sqrt{3/2}\cdot\sqrt2 = \sqrt3$, and $\sqrt{3/2}\cdot\sqrt3 = 3/\sqrt2 = \sqrt2 + \sqrt{1/2}$. $\square$

The square of $\sqrt2 + \sqrt3$ is $5 + 2\sqrt6$. This is the fundamental unit of the numbers built on $\sqrt6$: it plays there the part that the golden ratio plays for $\sqrt5$. So the made-up constant has a clean core, and the final − 2 is what hides it.

Two consequences:

- $(C+2)^2 = \frac{15}{2} + 3\sqrt6$, which gives the minimal polynomial of $C$ in one line: with $u = C + 2$, $4u^4 - 60u^2 + 9 = 0$.
- The half belt plus the diagonal, times the half belt minus the diagonal, is exactly $3/2$.

The hexagon and the identity are checked in Lean ([`Detectors.lean`](../lean/Detectors.lean): `belt_spec`, `constant`).

## 2. It leaves Fibonacci for Lucas

The best fractions of the golden ratio's number $1/\varphi$ are quotients of Fibonacci numbers: 3/5, 5/8, 8/13, 13/21… The logarithm $\alpha = \ln C$ starts in the same way, up to 8/13. The next one is

**29/47**, and 29 and 47 are two consecutive *Lucas* numbers:

$$2, 1, 3, 4, 7, 11, 18, 29, 47, 76, \ldots$$

The Lucas numbers follow the same rule as Fibonacci (each one is the sum of the two before), with another start.

*Proof.* The continued fraction of $\alpha$ is $[0; 1, 1, 1, 1, 1, 1, 3, 29, \ldots]$. The fraction $[0; 3]$ is $1/3$, and adding a "1" in front sends $a/b$ to $b/(a+b)$. From 1 and 3, this rule produces 3/4, 4/7, 7/11, 11/18, 18/29, 29/47. $\square$

Then comes the large quotient 29, and $\alpha$ stays very close to 29/47: $47\alpha = 29 - 0.0007$. So Cedra walks with Fibonacci for a while, steps aside to Lucas, and stays there for a long time. This is the origin of the near-period 47 of [Theorem A](near-periods.md), of the number that [counts the pieces of a window](unique-or-not.md), and of the [early break in the standard map](what-sees-the-twins.md#the-edge-of-chaos).

**One can see it.** Place seeds on a disc as a sunflower does, but turn by $\alpha$ of a turn from one seed to the next, instead of $1/\varphi$. With the golden ratio, the spirals change all the time. With Cedra, 47 arms appear and stay, because the seed $n + 47$ falls in almost the same direction as the seed $n$: a quarter of a degree away.

## 3. What is only luck

- **The golden look.** $\ln C$ and $1/\varphi$ differ by 0.00103. We listed the numbers $p\sqrt3 + q\sqrt2 + r\sqrt{1/2} + d$, with $p, q, r, d$ from $-2$ to $2$, between 1.5 and 2.2. There are 41 formulas, and $C$ is the closest to the golden ratio among them. But in a list like this one, we expect about 0.2 formula that close. It is a nice find, not a mystery.
- **Lucas.** A number that starts with six 1s has a 3 next about once in twelve, and then a quotient of 29 or more once in twenty or thirty.
- **Other constants.** We looked for simple relations between $C$, or $\ln C$, and 15 famous constants ($\pi$, $e$, $\varphi$, the plastic number, $\zeta(3)$…). The best ones are off by 0.0002. Random numbers do just as well. So there is no sign of a hidden link.
- **An exact link with the golden ratio is impossible.** $\ln C$ is transcendental, and $1/\varphi$ is algebraic.

The cube is another matter: it is exact. But a formula made of $\sqrt2$, $\sqrt3$ and $\sqrt{1/2}$ was likely to speak of a cube, where these lengths live. The surprise is that they fit into one simple figure.
