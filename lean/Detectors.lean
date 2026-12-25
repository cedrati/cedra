/-
Cedra: the finite statements behind "What sees the twins?" and "Inside the constant".
Lead author: Olivier CEDRATI. AI co-contributor: Claude (Anthropic).
-/
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Fin.VecNotation
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Detectors
open Finset

def A : Finset ℤ := {0, 1, 3, 4, 5, 6, 9, 10, 11, 15}
def B : Finset ℤ := {0, 3, 4, 5, 6, 8, 9, 10, 14, 15}

/-- **The pattern n, n+16, n+48 never occurs in B.** The circle has 32 cells, `x` is the position of `n`, and a step
of 16 moves back by `δ` cells. For `α = ln C`, `δ = 320 - 512 α = 4.0928...`. -/
theorem never_in_B {x δ : ℝ} (h1 : 4.09 < δ) (h2 : δ < 4.1) {p q r a b : ℤ} (hp : p ∈ B) (hq : q ∈ B) (hr : r ∈ B)
    (p1 : (p : ℝ) ≤ x) (p2 : x < p + 1) (q1 : (q : ℝ) ≤ x - δ + 32 * a) (q2 : x - δ + 32 * a < q + 1)
    (r1 : (r : ℝ) ≤ x - 3 * δ + 32 * b) (r2 : x - 3 * δ + 32 * b < r + 1) : False := by
  have rg : ∀ z ∈ B, 0 ≤ z ∧ z ≤ 15 := by decide
  have gp := rg p hp; have gq := rg q hq; have gr := rg r hr
  have e1 : p - q + 32 * a < 6 := by exact_mod_cast (by linarith : (p : ℝ) - q + 32 * a < 6)
  have e2 : 3 < p - q + 32 * a := by exact_mod_cast (by linarith : (3 : ℝ) < p - q + 32 * a)
  have e3 : p - r + 32 * b < 14 := by exact_mod_cast (by linarith : (p : ℝ) - r + 32 * b < 14)
  have e4 : 11 < p - r + 32 * b := by exact_mod_cast (by linarith : (11 : ℝ) < p - r + 32 * b)
  have a0 : a = 0 := by omega
  have b0 : b = 0 := by omega
  subst a0 b0
  have k : ∀ p ∈ B, ∀ q ∈ B, ∀ r ∈ B, (p - q < 6 ∧ 3 < p - q ∧ p - r < 14 ∧ 11 < p - r) → p = 15 ∧ q = 10 ∧ r = 3 := by decide
  obtain ⟨rfl, rfl, rfl⟩ := k p hp q hq r hr (by omega)
  push_cast at *; linarith

/-- number of triples of cells with `p + r - 2q = k` -/
def N (S : Finset ℤ) (k : ℤ) : ℕ := #{t ∈ S ×ˢ S ×ˢ S | t.1 + t.2.2 - 2 * t.2.1 = k}
/-- **Progressions of three terms**: the share is `(2 N 0 + N 1 + N (-1)) / 4096`, that is 1/32 for A and 17/512 for B. -/
theorem progressions : 2 * N A 0 + N A 1 + N A (-1) = 128 ∧ 2 * N B 0 + N B 1 + N B (-1) = 136 := by decide +kernel

/-- **The constant is `√(3/2) (√2 + √3) - 2`.** -/
theorem constant : √3 + √2 + √(1 / 2) - 2 = √(3 / 2) * (√2 + √3) - 2 := by
  have h2 : √2 * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  have h3 : √3 * √3 = 3 := Real.mul_self_sqrt (by norm_num)
  have a : √(1 / 2) = √2 / 2 := by
    rw [Real.sqrt_eq_iff_mul_self_eq (by norm_num) (by positivity)]; nlinarith
  have b : √(3 / 2) = √2 * √3 / 2 := by
    rw [Real.sqrt_eq_iff_mul_self_eq (by norm_num) (by positivity)]
    linear_combination (-(√3 * √3) / 4) * h2 - (1 / 2) * h3
  rw [a, b]; linear_combination (-(√3 / 2)) * h2 - (√2 / 2) * h3

/-- squared distance in space -/
def d2 (u v : Fin 3 → ℚ) : ℚ := (u 0 - v 0) ^ 2 + (u 1 - v 1) ^ 2 + (u 2 - v 2) ^ 2
/-- the six middles of edges that form the belt of the unit cube -/
def belt : Fin 6 → Fin 3 → ℚ := ![![1, 1/2, 0], ![1/2, 1, 0], ![0, 1, 1/2], ![0, 1/2, 1], ![1/2, 0, 1], ![1, 0, 1/2]]
/-- **The belt**: six sides of squared length 1/2, in the plane that cuts the diagonal at its middle at a right angle. -/
theorem belt_spec : (∀ i, d2 (belt i) (belt (i + 1)) = 1 / 2) ∧ (∀ i, belt i 0 + belt i 1 + belt i 2 = 3 / 2) ∧
    (∀ i, d2 (belt i) (fun _ => 1 / 2) = 1 / 2) ∧ d2 (fun _ => 0) (fun _ => 1) = 3 := by
  refine ⟨fun i => ?_, fun i => ?_, fun i => ?_, ?_⟩ <;> (try fin_cases i) <;> norm_num [d2, belt]
/-! ### The constant as a trip through spacetime (speed of light = 1) -/
/-- **The trip.** At the speed `√(2/3)` the Lorentz factor is `√3`. A distance that measures 1 on board measures `√3` on
Earth, the trip lasts `√3 / √(2/3) = √2 + √(1/2)`, and the light of the arrival needs `√3` more. The total is `C + 2`. -/
theorem trip : 1 / √(1 - √(2 / 3) ^ 2) = √3 ∧ √3 / √(2 / 3) = √2 + √(1 / 2) ∧
    √3 / √(2 / 3) + √3 = (√3 + √2 + √(1 / 2) - 2) + 2 := by
  have h2 : √2 * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  have h3 : √3 * √3 = 3 := Real.mul_self_sqrt (by norm_num)
  have p2 : 0 < √2 := Real.sqrt_pos.2 (by norm_num)
  have p3 : 0 < √3 := Real.sqrt_pos.2 (by norm_num)
  have a : √(1 / 2) = √2 / 2 := by
    rw [Real.sqrt_eq_iff_mul_self_eq (by norm_num) (by positivity)]; linear_combination -h2 / 4
  have b : √(2 / 3) = √2 / √3 := Real.sqrt_div (by norm_num) 3
  have e : √3 / √(2 / 3) = √2 + √(1 / 2) := by
    rw [a, b, div_div_eq_mul_div, h3, div_eq_iff p2.ne']; linear_combination (-3 / 2) * h2
  refine ⟨?_, e, by rw [e]; ring⟩
  rw [Real.sq_sqrt (by norm_num), show (1 : ℝ) - 2 / 3 = 1 / 3 by norm_num, Real.sqrt_div (by norm_num), Real.sqrt_one]
  exact one_div_one_div _

/-- **The golden speed.** `g` is `1/φ`, given by `g ^ 2 + g = 1`. For a distance that measures 1 on board, Earth sees
the arrival after a time `T` with `T ^ 2 = (1 + v) / (v ^ 2 (1 - v))`. Its smallest value is reached at `v = g` only. -/
theorem golden_speed {g v : ℝ} (hg : g ^ 2 + g = 1) (g0 : 0 < g) (v0 : 0 < v) (v1 : v < 1) :
    1 / g ^ 5 ≤ (1 + v) / (v ^ 2 * (1 - v)) ∧ (1 / g ^ 5 = (1 + v) / (v ^ 2 * (1 - v)) ↔ v = g) := by
  have key : (1 + v) * g ^ 5 - v ^ 2 * (1 - v) = (v - g) ^ 2 * (v + g ^ 3) := by
    linear_combination (g^3*v + g^2*v - g*v^2 + v^2) * hg
  have pos : 0 < v ^ 2 * (1 - v) := by have := sub_pos.2 v1; positivity
  have gp : 0 < g ^ 5 := by positivity
  have q : 0 < v + g ^ 3 := by positivity
  constructor
  · rw [div_le_div_iff₀ gp pos]; nlinarith [mul_nonneg (sq_nonneg (v - g)) q.le]
  · rw [div_eq_div_iff gp.ne' pos.ne']
    constructor
    · intro h
      have : (v - g) ^ 2 * (v + g ^ 3) = 0 := by linarith
      rcases mul_eq_zero.1 this with k | k
      · exact sub_eq_zero.1 (pow_eq_zero_iff (two_ne_zero)|>.1 k)
      · exact absurd k q.ne'
    · rintro rfl; nlinarith [key]

/-- **The boost that keeps a grid**: `x ^ 2 - 6 t ^ 2` is unchanged, and so are the integer points. -/
theorem grid (x t : ℤ) : (5 * x + 12 * t) ^ 2 - 6 * (2 * x + 5 * t) ^ 2 = x ^ 2 - 6 * t ^ 2 ∧
    (5 * (5 * x + 12 * t) - 12 * (2 * x + 5 * t) = x ∧ 5 * (2 * x + 5 * t) - 2 * (5 * x + 12 * t) = t) := by
  refine ⟨by ring, by ring, by ring⟩
/-- **The key.** Velocities are unit vectors `(energy; momentum)` of spacetime; the slowing of clocks between two of them is
`energy * energy - momentum · momentum`. The six corners have energy `√3` and momentum `√2`, 60 degrees apart. Between
neighbouring corners it is `2`; between the centre and the middle of a side (the normalised sum) it is `√2`, which is the
speed `√(1/2)`; and the right triangle centre, middle, corner obeys Pythagoras: `√2 * √(3/2) = √3`. -/
theorem key : √3 * √3 - (√2 * √2 * (1 / 2) + 0 * (√2 * (√3 / 2))) = 2 ∧ (√3 + √3) / √(2 + 2 * 2) = √2 ∧
    √(1 - 1 / √2 ^ 2) = √(1 / 2) ∧ √2 * √(3 / 2) = √3 := by
  have h2 : √2 * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  have h3 : √3 * √3 = 3 := Real.mul_self_sqrt (by norm_num)
  have p3 : 0 < √3 := Real.sqrt_pos.2 (by norm_num)
  have p2 : 0 < √2 := Real.sqrt_pos.2 (by norm_num)
  have six : √(2 + 2 * 2) = √2 * √3 := by rw [← Real.sqrt_mul (by norm_num)]; norm_num
  refine ⟨by linear_combination h3 - h2 / 2, ?_, ?_, ?_⟩
  · rw [six, div_eq_iff (by positivity)]; linear_combination (-√3) * h2
  · rw [Real.sq_sqrt (by norm_num)]; norm_num
  · rw [← Real.sqrt_mul (by norm_num)]; norm_num
end Detectors
#print axioms Detectors.never_in_B
#print axioms Detectors.progressions
#print axioms Detectors.constant
#print axioms Detectors.belt_spec
#print axioms Detectors.trip
#print axioms Detectors.golden_speed
#print axioms Detectors.grid
#print axioms Detectors.key
