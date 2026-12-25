# Lean

`Pieces.lean` checks the finite statements of [When is diffraction enough?](../docs/unique-or-not.md), for windows made of equal cells. Lean 4.37.0, Mathlib `b19a33db`, compiled locally. No `sorry`; only the axioms `propext`, `Classical.choice` and `Quot.sound`.

| Statement | Lean |
| --- | --- |
| Two windows with the same covariogram have the same number of pieces | `Pieces.same_pieces` |
| A window in one piece has no twin | `Pieces.interval_unique` |
| A pair of twins with three pieces | `Pieces.three_pieces` |
| Four different windows with one covariogram | `Pieces.four` |

`Detectors.lean` checks finite steps of [What sees the twins?](../docs/what-sees-the-twins.md) and [Inside the constant](../docs/inside-the-constant.md), under the same conditions.

| Statement | Lean |
| --- | --- |
| The pattern n, n+16, n+48 never occurs in B (the bounds 4.09 < δ < 4.1 are an assumption) | `Detectors.never_in_B` |
| The counts 128 and 136 behind the shares 1/32 and 17/512 | `Detectors.progressions` |
| C = √(3/2) (√2 + √3) − 2 | `Detectors.constant` |
| The hexagonal belt of the cube: six equal sides, one plane, centred on the diagonal | `Detectors.belt_spec` |
| The trip of section 3: Lorentz factor √3, duration 3/√2, total C + 2 | `Detectors.trip` |
| The golden speed: the earliest arrival is at 1/φ, and only there | `Detectors.golden_speed` |
| The change of speed that keeps the grid of integer points | `Detectors.grid` |
| The tile of section 4: √3, √2, √(1/2), 2, and the product √2 · √(3/2) = √3 | `Detectors.key` |

The uniqueness of the twin (Theorem G, for equal cells) and the identity behind Theorem H are checked in [Homometry](https://github.com/cedrati/Homometry/tree/main/triples/lean): `UnJumeau.un_seul_jumeau` and `Prix.passe_tout`.
