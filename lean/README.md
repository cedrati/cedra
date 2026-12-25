# Lean

`Pieces.lean` checks the finite statements of [When is diffraction enough?](../docs/unique-or-not.md), for windows made of equal cells. Lean 4.37.0, Mathlib `b19a33db`, compiled locally. No `sorry`; only the axioms `propext`, `Classical.choice` and `Quot.sound`.

| Statement | Lean |
| --- | --- |
| Two windows with the same covariogram have the same number of pieces | `Pieces.same_pieces` |
| A window in one piece has no twin | `Pieces.interval_unique` |
| A pair of twins with three pieces | `Pieces.three_pieces` |
| Four different windows with one covariogram | `Pieces.four` |

The uniqueness of the twin (Theorem G, for equal cells) and the identity behind Theorem H are checked in [Homometry](https://github.com/cedrati/Homometry/tree/main/triples/lean): `UnJumeau.un_seul_jumeau` and `Prix.passe_tout`.
