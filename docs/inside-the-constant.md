# Inside the constant

*Olivier Cedrati, with Claude (Anthropic), December 2026*

$C = \sqrt3 + \sqrt2 + \sqrt{1/2} - 2$ was made up for fun. Does it hide something? This note opens it. It finds a cube, a pair of Lucas numbers, a trip through spacetime, and one tile that holds the four numbers of the formula. It also says what is only luck.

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

## 3. The cube is also a trip through spacetime

*Special relativity in one space dimension. The speed of light is 1.*

<p align="center">
  <img src="../images/spacetime.svg" alt="Left: a ship leaves Earth at 82 percent of the speed of light, and the light of its arrival comes back; the total time is C + 2. Right: this time as a function of the speed, with its lowest point at 1 over phi." width="820">
</p>

**The cube.** In relativity, energy² = momentum² + mass². In the cube, diagonal² = (diagonal of a face)² + edge². So the cube describes a particle of mass 1, momentum $\sqrt2$ and energy $\sqrt3$. Its speed is $v = \sqrt{2/3}$, that is 81.6 % of the speed of light.

**The trip.** A ship leaves Earth at this speed. On board, the distance to the goal measures 1.

- On board, lengths along the way look shorter, by the factor $\sqrt3$. So for Earth, where the goal is at rest, it is at distance $\sqrt3$: **the diagonal**.
- The trip lasts $\sqrt3 / v = 3/\sqrt2$: **half of the belt**.
- The light of the arrival comes back in $\sqrt3$: **the diagonal** again.

> Earth sees the ship arrive after a time $3/\sqrt2 + \sqrt3 = C + 2$.

So $C$ is this time minus 2, and 2 is the time that light would need to go and come back over a distance of 1. This last step mixes the length measured on board with the clock of Earth, so we do not read more into it.

The number $\sqrt2 + \sqrt3$ of section 1 has a meaning too. It is the *Doppler factor* of this speed: light received from a source that comes at $v$ has its frequency multiplied by it. In general, the time above is the Doppler factor divided by the speed.

**The golden speed.** Keep the distance on board equal to 1, and change the speed. A slow ship takes too long. A very fast one has a very distant goal, seen from Earth. In between, one speed is the best:

> Earth sees the arrival as early as possible when the ship flies at $1/\varphi$ of the speed of light, where $\varphi$ is the golden ratio. The time is then $\varphi^{5/2} = 3.330\ldots$

*Proof.* The square of the time is $T^2 = \frac{1+v}{v^2(1-v)}$. With $g = 1/\varphi$, so that $g^2 + g = 1$,

$$(1+v)\thinspace g^5 - v^2(1-v) = (v - g)^2 (v + g^3).$$

The right side is at least 0, and it is 0 only for $v = g$. So $T^2 \ge 1/g^5 = \varphi^5$. $\square$

Nobody put the golden ratio in: it comes out of the trip. But it is the best speed of the whole family, not the speed of $C$. The ship of Cedra is faster, and arrives in 3.853 instead of 3.330. We see no link with the fact that $\ln C$ is close to $1/\varphi$.

**A grid that two observers share.** Apply the change of speed of the cube twice. The speed becomes $2\sqrt6/5$, or 98 % of the speed of light, clocks run exactly 5 times slower, and the Doppler factor is the unit $5 + 2\sqrt6$. In the spacetime with the interval $x^2 - 6t^2$, this change is

$$(x, t) \mapsto (5x + 12t,\ 2x + 5t).$$

It sends whole numbers to whole numbers, and so does its inverse. So the grid of integer points looks exactly the same to an observer at rest and to one at 98 % of the speed of light.

**The circle of Cedra as a small universe.** Speeds do not add up in relativity, but their *rapidities* do, and the rapidity is the logarithm of the Doppler factor. So $\ln C$ is the rapidity of a ship whose Doppler factor is $C$ (55 % of the speed of light), and $n \ln C$ is the rapidity after $n$ such pushes. Cedra keeps $n \ln C$ modulo 1. This is what happens in *Misner space*, a model universe where two states of motion that differ by a fixed push are declared to be the same one, here a push of rapidity 1. After 47 pushes, the ship is back to almost the same state: $C^{47} = 0.9993\thinspace e^{29}$.

*Status.* The trip, the golden speed and the grid are checked in Lean (`trip`, `golden_speed`, `grid`). All this is textbook relativity read in the cube: any two numbers with $a^2 - b^2 = 1$ give such a trip. It says nothing new about physics. We have not found the golden speed stated in this way, but our search was short. Quasicrystals in spacetime itself were built in 2026 by L. Boyle and S. Mygdalas ([*Spacetime quasicrystals*](https://arxiv.org/abs/2601.07769), abstract only). They are self-similar; the word of Cedra [is not](sturmian-sadic.md#what-transcendence-buys).

## 4. One tile holds the four numbers

The last section explained $C + 2$, and left the final − 2 aside. There is a figure where the four terms of the made-up formula all have a place.

<p align="center">
  <img src="../images/key.svg" alt="A disc tiled by curved hexagons, four at each corner. In the central hexagon, a line to a corner, a line to the middle of a side, and one side are drawn." width="640">
</p>

**The space of velocities.** Take all the possible velocities in a plane. The centre of the disc is an observer at rest, and the edge is the speed of light. The natural distance between two velocities is their relative rapidity, and with this distance the disc is a *hyperbolic plane*. It can be tiled by regular hexagons with **four at each corner**, which is impossible on a flat floor.

Between two velocities, clocks slow down by a factor $\gamma$. In one hexagon:

| from | to | what is read | value |
|---|---|---|---|
| the centre | a corner | the slowing of clocks | $\sqrt3$ |
| the centre | the middle of a side | the slowing of clocks | $\sqrt2$ |
| the centre | the middle of a side | the speed | $\sqrt{1/2}$ |
| a corner | the next corner | the slowing of clocks | $2$ |

> $C = \sqrt3 + \sqrt2 + \sqrt{1/2} - 2$ is written with four numbers of this one tile.

*Proof.* In the tiling with $p$ sides and $q$ tiles at each corner, the hyperbolic cosine of the distance is $\cot\frac{\pi}{p}\cot\frac{\pi}{q}$ from the centre to a corner, $\cos\frac{\pi}{q} / \sin\frac{\pi}{p}$ to the middle of a side, and this cosine is $\gamma$. For $p = 6$ and $q = 4$ this gives $\sqrt3$ and $\sqrt2$. The speed for $\gamma = \sqrt2$ is $\sqrt{1 - 1/2}$. Two neighbouring corners have energy $\sqrt3$ and momentum $\sqrt2$, 60° apart, so between them $\gamma = 3 - 2\cos 60° = 2$. $\square$

We tried all the tilings with $p$ and $q$ up to 59. This is the only one with $\sqrt3$ and $\sqrt2$ at these places.

**The key is one triangle.** Cut the hexagon into 12 equal pieces. Each is a triangle with angles 90°, 45° and 30° (in gold). In this geometry Pythagoras multiplies instead of adding, and for this triangle it says

$$\sqrt2 \cdot \sqrt{3/2} = \sqrt3.$$

This is the first step of the proof of section 1, and it is where the factor $\sqrt{3/2}$ of $C + 2$ comes from: it is the slowing of clocks along the third side. The angles 45° and 30° are those of a square and of a hexagon: the face and the belt of the cube.

M. C. Escher used the same tiling for his print *Circle Limit I*, according to [D. Dunham](https://www.d.umn.edu/~ddunham/notices/paper.html).

**Two smaller locks.** The same angles open other doors.

- $\sqrt2 + \sqrt3 = 2\cos 45° + 2\cos 30°$. This is the highest energy of an electron that hops on a small grid of 3 by 5 sites.
- The golden ship of section 3 has energy $\sqrt\varphi$ and momentum $1/\sqrt\varphi$ for a mass 1. This right triangle has the shape of *Kepler's triangle*, whose sides are $1, \sqrt\varphi, \varphi$.

*Status.* The four numbers and the product are checked in Lean (`key`). The formulas for the tilings are classical. Tilings of the space of velocities were studied by C. Criado and N. Alamo ([*Relativistic kinematic honeycombs*](https://link.springer.com/article/10.1023/A:1021264527657), 2002, abstract only). The four numbers are in the tile, but **we know no reason to add them in this way**: $\sqrt2$, $\sqrt3$ and 2 are frequent in figures made of squares and hexagons.

## 5. What is only luck

- **The golden look.** $\ln C$ and $1/\varphi$ differ by 0.00103. We listed the numbers $p\sqrt3 + q\sqrt2 + r\sqrt{1/2} + d$, with $p, q, r, d$ from $-2$ to $2$, between 1.5 and 2.2. There are 41 formulas, and $C$ is the closest to the golden ratio among them. But in a list like this one, we expect about 0.2 formula that close. It is a nice find, not a mystery.
- **Lucas.** A number that starts with six 1s has a 3 next about once in twelve, and then a quotient of 29 or more once in twenty or thirty.
- **Other constants.** We looked for simple relations between $C$, or $\ln C$, and 15 famous constants ($\pi$, $e$, $\varphi$, the plastic number, $\zeta(3)$…). The best ones are off by 0.0002. Random numbers do just as well. So there is no sign of a hidden link.
- **An exact link with the golden ratio is impossible.** $\ln C$ is transcendental, and $1/\varphi$ is algebraic.

The cube and the tile are another matter: they are exact. But a formula made of $\sqrt2$, $\sqrt3$ and $\sqrt{1/2}$ was likely to speak of squares, cubes and hexagons, where these numbers live. The surprise is that they fit into such simple figures.
