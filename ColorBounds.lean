import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
noncomputable section
namespace ColorBounds

theorem weighted_sq {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i * x i)^2 ≤ (∑ i ∈ s, w i)*(∑ i ∈ s, w i * (x i)^2) := by
  exact sum_sq_le_sum_mul_sum_of_sq_le_mul s
    (f := w) (g := fun i => w i * (x i)^2) (r := fun i => w i * x i)
    hw (fun i hi => mul_nonneg (hw i hi) (sq_nonneg _))
    (fun i _ => le_of_eq (by ring))

theorem cover_bound {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (k : ℝ)
    (hk : ∑ i ∈ s, w i = k) (hx : k * (∑ i ∈ s, w i * (x i)^2) ≤ 1) :
    ∑ i ∈ s, w i * x i ≤ 1 := by
  have h := weighted_sq s w x hw
  rw [hk] at h
  nlinarith [sq_nonneg ((∑ i ∈ s, w i * x i) - 1)]

theorem phase_identity (a b : ℝ) :
    1 - (a^2 + b^2) = 2*(1-a) - ((a-1)^2 + b^2) := by ring

theorem resonance_budget {ι : Type*} (s : Finset ι) (v : ι → ℝ)
    (hv : ∀ i ∈ s, 0 ≤ v i) (h : ∑ i ∈ s, v i = 1)
    (b : ℝ) (hb : ∀ i ∈ s, v i ≤ b) :
    ∑ i ∈ s, (v i)^2 ≤ b := by
  calc
    _ ≤ ∑ i ∈ s, b * v i := by
      refine sum_le_sum ?_
      intro i hi
      rw [sq]
      exact mul_le_mul_of_nonneg_right (hb i hi) (hv i hi)
    _ = b := by rw [← mul_sum, h, mul_one]

theorem cubic_budget (z B D : ℝ) (hz : z ≤ 1) (h : D ≤ B) :
    z * B + (1-z)*D ≤ B := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hz) (sub_nonneg.mpr h)]

theorem centered_pair (a b : ℝ) : b*a + a*(-b) = 0 := by ring

theorem bern_variance (d t : ℝ) :
    t*(d*(1-t))^2 + (1-t)*(d*(-t))^2 = d^2*t*(1-t) := by ring

theorem bern_skew (d t : ℝ) :
    t*(d*(1-t))^3 + (1-t)*(d*(-t))^3 = d^2*t*(1-t)*d*(1-2*t) := by ring

theorem truncated_uniform (y : ℝ) (hy : 1/2 ≤ y) :
    1/4 + y^2 - (max (|y|-1/2) 0)^2 = y := by
  rw [abs_of_nonneg (by linarith : 0 ≤ y), max_eq_left (by linarith : 0 ≤ y-1/2)]
  ring

end ColorBounds

#print axioms ColorBounds.weighted_sq
#print axioms ColorBounds.cover_bound
#print axioms ColorBounds.phase_identity
#print axioms ColorBounds.resonance_budget
#print axioms ColorBounds.cubic_budget
#print axioms ColorBounds.centered_pair
#print axioms ColorBounds.bern_variance
#print axioms ColorBounds.bern_skew
#print axioms ColorBounds.truncated_uniform
