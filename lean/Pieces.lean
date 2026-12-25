/-
Cedra: when is diffraction enough? The finite statements behind the note, for windows made of equal cells.
A window is a finite set of cells (integers). Its pieces are its runs of consecutive cells.
Lead author: Olivier CEDRATI. AI co-contributor: Claude (Anthropic).
-/
import Mathlib.Data.Finset.Sort
import Mathlib.Data.Int.Interval
import Mathlib.Algebra.Order.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.IntervalCases

namespace Pieces
open Finset

/-- number of pairs of cells at distance `t` (the covariogram at whole steps) -/
def cov (A : Finset ℤ) (t : ℤ) : ℕ := #{x ∈ A | x + t ∈ A}
/-- number of pieces: cells whose right neighbour is missing -/
def pieces (A : Finset ℤ) : ℕ := #{x ∈ A | x + 1 ∉ A}
/-- same covariogram -/
def Same (A B : Finset ℤ) : Prop := ∀ t, cov A t = cov B t
/-- `B` is `A` after a shift, or a flip and a shift -/
def Copy (A B : Finset ℤ) : Prop := ∃ k, (∀ x, x ∈ B ↔ x - k ∈ A) ∨ (∀ x, x ∈ B ↔ k - x ∈ A)

theorem pieces_add (A : Finset ℤ) : cov A 1 + pieces A = cov A 0 := by
  have h := card_filter_add_card_filter_not (s := A) (fun x => x + 1 ∈ A)
  have z : cov A 0 = #A := by unfold cov; congr 1; ext x; simp
  rw [z]; exact h

/-- **The covariogram gives the number of pieces.** -/
theorem same_pieces {A B : Finset ℤ} (h : Same A B) : pieces A = pieces B := by
  have a := pieces_add A; have b := pieces_add B; rw [h 0, h 1] at a; omega

theorem one_piece {A : Finset ℤ} (h : pieces A = 1) : ∃ a b, a ≤ b ∧ A = Icc a b := by
  obtain ⟨b, hb⟩ := card_eq_one.1 h
  have hbA : b ∈ A := (mem_filter.1 (hb ▸ mem_singleton_self b : b ∈ {x ∈ A | x + 1 ∉ A})).1
  have only : ∀ x ∈ A, x + 1 ∉ A → x = b := fun x hx h1 => by
    have : x ∈ ({x ∈ A | x + 1 ∉ A} : Finset ℤ) := mem_filter.2 ⟨hx, h1⟩
    rw [hb] at this; exact mem_singleton.1 this
  have ne : A.Nonempty := ⟨b, hbA⟩
  have mx : A.max' ne = b := only _ (max'_mem _ _) fun h1 => by have := le_max' A _ h1; omega
  refine ⟨A.min' ne, b, min'_le _ _ hbA, ?_⟩
  have up : ∀ n : ℕ, A.min' ne + n ≤ b → A.min' ne + n ∈ A := by
    intro n
    induction n with
    | zero => intro _; simpa using min'_mem A ne
    | succ n ih =>
      intro hn; push_cast at hn ⊢
      by_contra k
      have := only _ (ih (by omega)) (by rwa [add_assoc]); omega
  ext x; rw [mem_Icc]
  constructor
  · intro hx; exact ⟨min'_le _ _ hx, mx ▸ le_max' _ _ hx⟩
  · rintro ⟨h1, h2⟩
    have := up (x - A.min' ne).toNat (by omega)
    rwa [show A.min' ne + ((x - A.min' ne).toNat : ℤ) = x by omega] at this

/-- **A window in one piece has no twin.** -/
theorem interval_unique {a b : ℤ} (hab : a ≤ b) {B : Finset ℤ} (h : Same (Icc a b) B) : Copy (Icc a b) B := by
  have p : pieces (Icc a b) = 1 := by
    unfold pieces; rw [card_eq_one]; refine ⟨b, ?_⟩; ext x; simp only [mem_filter, mem_Icc, mem_singleton]; omega
  obtain ⟨c, d, hcd, rfl⟩ := one_piece (same_pieces h ▸ p)
  have z : ∀ A : Finset ℤ, cov A 0 = #A := fun A => by unfold cov; congr 1; ext x; simp
  have s := h 0; rw [z, z, Int.card_Icc, Int.card_Icc] at s
  exact ⟨c - a, Or.inl fun x => by simp only [mem_Icc]; omega⟩

/-! ### Explicit examples -/
/-- outside the diameter the covariogram is 0, so finitely many values are enough -/
theorem same_of {A B : Finset ℤ} {N : ℕ} (hA : ∀ x ∈ A, 0 ≤ x ∧ x ≤ N) (hB : ∀ x ∈ B, 0 ≤ x ∧ x ≤ N)
    (h : ∀ t ∈ Icc (-(N : ℤ)) N, cov A t = cov B t) : Same A B := by
  intro t
  by_cases ht : t ∈ Icc (-(N : ℤ)) N
  · exact h t ht
  · have o : ∀ X : Finset ℤ, (∀ x ∈ X, 0 ≤ x ∧ x ≤ N) → cov X t = 0 := fun X hX => by
      unfold cov; rw [card_eq_zero, filter_eq_empty_iff]; intro x hx k
      have := hX _ hx; have := hX _ k; apply ht; rw [mem_Icc]; omega
    rw [o A hA, o B hB]

theorem not_copy {A B : Finset ℤ} {N : ℤ} (_a0 : 0 ∈ A) (_aN : N ∈ A) (b0 : 0 ∈ B) (bN : N ∈ B) (hA : ∀ x ∈ A, 0 ≤ x ∧ x ≤ N)
    (_hB : ∀ x ∈ B, 0 ≤ x ∧ x ≤ N) (h1 : ∃ x ∈ A, x ∉ B) (h2 : ∃ x ∈ A, N - x ∉ B) : ¬ Copy A B := by
  rintro ⟨k, h | h⟩
  · have e1 := hA _ ((h 0).1 b0); have e2 := hA _ ((h N).1 bN)
    obtain ⟨x, hx, hn⟩ := h1; exact hn ((h x).2 (by rwa [show x - k = x by omega]))
  · have e1 := hA _ ((h 0).1 b0); have e2 := hA _ ((h N).1 bN)
    obtain ⟨x, hx, hn⟩ := h2; exact hn ((h _).2 (by rwa [show k - (N - x) = x by omega]))

def T1 : Finset ℤ := {0, 1, 2, 3, 4, 6, 7, 8, 11}
def T2 : Finset ℤ := {0, 1, 4, 5, 6, 7, 8, 9, 11}
/-- **Three pieces can have a twin.** -/
theorem three_pieces : pieces T1 = 3 ∧ pieces T2 = 3 ∧ Same T1 T2 ∧ ¬ Copy T1 T2 :=
  ⟨by decide, by decide, same_of (N := 11) (by decide) (by decide) (by decide +kernel),
    not_copy (N := 11) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)⟩

def F : Fin 4 → Finset ℤ
  | 0 => {0, 1, 3, 4, 5, 8, 10, 11, 13, 14, 15, 20, 22, 26}
  | 1 => {0, 1, 3, 4, 7, 9, 10, 11, 12, 14, 16, 21, 22, 26}
  | 2 => {0, 1, 5, 10, 11, 12, 13, 15, 17, 19, 20, 22, 23, 26}
  | 3 => {0, 1, 7, 9, 11, 12, 13, 16, 18, 19, 21, 22, 23, 26}
/-- **Four different windows, one covariogram.** -/
theorem four : ∀ i j, i ≠ j → Same (F i) (F j) ∧ ¬ Copy (F i) (F j) := by
  have b : ∀ i, ∀ x ∈ F i, 0 ≤ x ∧ x ≤ 26 := by decide
  have c : ∀ i j, ∀ t ∈ Icc (-26 : ℤ) 26, cov (F i) t = cov (F j) t := by decide +kernel
  have e : ∀ i, 0 ∈ F i ∧ 26 ∈ F i := by decide
  have n : ∀ i j, i ≠ j → (∃ x ∈ F i, x ∉ F j) ∧ ∃ x ∈ F i, 26 - x ∉ F j := by decide +kernel
  exact fun i j h => ⟨same_of (N := 26) (b i) (b j) (c i j),
    not_copy (N := 26) (e i).1 (e i).2 (e j).1 (e j).2 (b i) (b j) (n i j h).1 (n i j h).2⟩
end Pieces
#print axioms Pieces.same_pieces
#print axioms Pieces.interval_unique
#print axioms Pieces.three_pieces
#print axioms Pieces.four
