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
end Detectors
#print axioms Detectors.never_in_B
#print axioms Detectors.progressions
#print axioms Detectors.constant
#print axioms Detectors.belt_spec
