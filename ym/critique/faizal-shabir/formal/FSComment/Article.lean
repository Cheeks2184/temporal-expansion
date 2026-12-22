import FSComment.Matched
import FSComment.Scales

/-!
# Direct statements for readers of the comment

These corollaries put both objections and the main conditional repairs in terms of
the data in the article. In particular no summability assumption enters the norm
comparison, and no orbit or reciprocal control is an input to the bare-data tests.
-/

open Filter Topology Set
namespace FSComment

/-- S1. Keep the two signs, the weak-law floor and the failure of ratio matching
in one conclusion. The samples can be anywhere in the fixed momentum interval. -/
theorem scale_direction {b M B c C δ : ℝ} {x : ℕ → ℝ} {f : ℝ → ℝ}
    (hb : 1 < b) (hM : 0 < M) (hd : Decrement c x) (hw : WeakLaw B C δ M f) :
    Tendsto x atTop (𝓝 0) ∧
    (∀ᶠ n in atTop,
      0 < (x (n+1)-x n) / Real.log (down M b (n+1) / down M b n) ∧
      (x (n+1)-x n) / Real.log (up M b (n+1) / up M b n) < 0) ∧
    (∃ d > 0, ∀ t ∈ Ioc 0 M, d ≤ f t) ∧
    ∀ s : ℕ → ℝ, (∀ᶠ n in atTop, s n ∈ Ioc 0 M) →
      ¬ Tendsto (fun n => x n / f (s n)) atTop (𝓝 1) :=
  ⟨hd.zero, hd.secants hM hb, hw.floor hM, fun _ hs => no_ratio hd hM hw hs⟩

/-- H1. Literal (10.63), including the coefficient in (10.57), suffices.
There is no assumption on the other trajectory or on any finite prefix. -/
theorem printed_series {N : ℕ} (hN : 2 ≤ N) {x e : ℕ → ℝ}
    (he : Tendsto e atTop (𝓝 0))
    (hx : ∀ᶠ n in atTop, x n = (1+e n) / Real.sqrt (2*beta N*n)) :
    Tendsto (fun n : ℕ => (n:ℝ) * x n ^ 2) atTop (𝓝 (1/(2*beta N))) ∧
    ¬ Summable (fun n => x n ^ 2) ∧
    ∀ k : ℕ, Tendsto (fun m => ∑ j ∈ Finset.range m, x (j+k) ^ 2) atTop atTop ∧
      ∀ (y : ℕ → ℝ) (A : ℝ), 0 < A →
        Tendsto (fun m => ∑ j ∈ Finset.range m, A*(x (j+k)^2 + y (j+k)^2)) atTop atTop := by
  have hB := beta_pos hN
  have h := (leading_iff hB).mpr ⟨e,he,hx⟩
  exact ⟨h.scaled hB, h.not_summable hB, fun k =>
    ⟨h.all_tails hB k, fun y _ hA => h.majorant hB y hA k⟩⟩

variable {a q C r D ρ F : ℝ}
variable {E G : Type*} [NormedAddCommGroup E] [NormedAddCommGroup G]

/-- R3. Both alternative hypotheses are sufficient for (15). In particular
the scalar difference is proved summable, not included among the inputs. -/
theorem comparison_repair {x y : ℕ → ℝ} {U V : ℕ → E} {S T : ℕ → G} {L : ℝ}
    (hx : Mixed a q C x (fun n => ‖U n‖)) (hy : Mixed a r D y (fun n => ‖V n‖))
    (test : (∃ A ≥ 0, ∀ᶠ n in atTop, |x n-y n| ≤ A*(x n^2+y n^2)) ∨
      ((∃ α > 0, Leading α x) ∧ (∃ β > 0, Leading β y)))
    (hL : 0 ≤ L) (hl : ∀ᶠ n in atTop, ‖S n-T n‖ ≤ L*(|x n-y n| + ‖U n-V n‖)) :
    Summable (fun n => |x n-y n|) ∧ Summable (fun n => ‖S n-T n‖) ∧
      Tendsto (fun k => ∑' j, ‖S (j+k)-T (j+k)‖) atTop (𝓝 0) := by
  have hs : Summable (fun n => |x n-y n|) := by
    rcases test with ⟨_,_,hc⟩ | ⟨⟨_,hα,hx'⟩,⟨_,hβ,hy'⟩⟩
    · exact mixed_repair hx hy hc
    · exact regular_mixed_repair hx hy hα hβ hx' hy'
  exact ⟨hs,kernel_repair hx hy hs hL hl⟩

/-- R5. The same threshold and error constants work for all pairs, all
finite horizons, the full absolute sum, and all Lipschitz comparisons. -/
theorem bare_comparison (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1) (hC : 0 ≤ C)
    (hρ : 0 < ρ) (hD : 0 ≤ D) (hF : 0 ≤ F) :
    ∃ δ B J : ℝ, 0 < δ ∧ 0 ≤ B ∧ 0 ≤ J ∧
    ∀ z w : ℝ, 0 < z → z ≤ δ → 0 < w → w ≤ δ →
    ∀ x y K H : ℕ → ℝ, Bare a q C ρ D F z x K → Bare a q C ρ D F w y H →
      (∀ m, abs (|1/x m-1/y m| + a*(∑ n ∈ Finset.range m, |x n-y n|) -
          |1/z-1/w|) ≤ B*(z+w)) ∧
      Summable (fun n => |x n-y n|) ∧
      abs (a*(∑' n, |x n-y n|) - |1/z-1/w|) ≤ B*(z+w) ∧
      ∀ {E G : Type*} [NormedAddCommGroup E] [NormedAddCommGroup G] (U V : ℕ → E) (S T : ℕ → G) (L : ℝ), K = (fun n => ‖U n‖) →
        H = (fun n => ‖V n‖) → 0 ≤ L →
        (∀ n, ‖S n-T n‖ ≤ L*(|x n-y n| + ‖U n-V n‖)) →
        Summable (fun n => ‖S n-T n‖) ∧
        (∑' n, ‖S n-T n‖) ≤ L*((|1/z-1/w|+B*(z+w))/a+J*(z^2+w^2)) := by
  obtain ⟨δ,B,J,hδ,hB,hJ,h⟩ := uniform_entry ha hq hq' hC hρ hD hF
  refine ⟨δ,B,J,hδ,hB,hJ,?_⟩
  intro z w hz hz' hw hw' x y K H hx hy
  have tx := h z hz hz' x K hx
  have ty := h w hw hw' y H hy
  obtain ⟨hs,hc,_⟩ := tx.comparison ty ha
  refine ⟨tx.prefix ty ha, hs, hc, ?_⟩
  intro E G _ _ U V S T L hK hH hL hl
  subst K H
  exact tx.responses ty ha hL hl

/-- R5 for changing starts, without an assumed uniform radius of validity along
the orbits. Only the initial orders and the local bounds in Bare are inputs. -/
theorem bare_limits {z w : ℕ → ℝ} {x y K H : ℕ → ℕ → ℝ}
    (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1) (hC : 0 ≤ C)
    (hρ : 0 < ρ) (hD : 0 ≤ D) (hF : 0 ≤ F)
    (hz : Tendsto z atTop (𝓝 0)) (hw : Tendsto w atTop (𝓝 0))
    (hx : ∀ᶠ i in atTop, 0 < z i ∧ Bare a q C ρ D F (z i) (x i) (K i))
    (hy : ∀ᶠ i in atTop, 0 < w i ∧ Bare a q C ρ D F (w i) (y i) (H i)) :
    (∀ᶠ i in atTop, Summable (fun n => |x i n-y i n|)) ∧
    (Tendsto (fun i => ∑' n, |x i n-y i n|) atTop (𝓝 0) ↔
      Tendsto (fun i => |1/z i-1/w i|) atTop (𝓝 0)) ∧
    ∀ (U V : ℕ → ℕ → E) (S T : ℕ → ℕ → G) (L : ℝ), K = (fun i n => ‖U i n‖) →
      H = (fun i n => ‖V i n‖) → 0 ≤ L →
      (∀ᶠ i in atTop, ∀ n, ‖S i n-T i n‖ ≤ L*(|x i n-y i n| + ‖U i n-V i n‖)) →
      Tendsto (fun i => |1/z i-1/w i|) atTop (𝓝 0) →
      (∀ᶠ i in atTop, Summable (fun n => ‖S i n-T i n‖)) ∧
        Tendsto (fun i => ∑' n, ‖S i n-T i n‖) atTop (𝓝 0) := by
  obtain ⟨δ,B,J,hδ,_,_,h⟩ := uniform_entry ha hq hq' hC hρ hD hF
  have tx : ∀ᶠ i in atTop, Tracked a B J (z i) (x i) (K i) := by
    filter_upwards [hx,hz.eventually_le_const hδ] with i hi he
    exact h _ hi.1 he _ _ hi.2
  have ty : ∀ᶠ i in atTop, Tracked a B J (w i) (y i) (H i) := by
    filter_upwards [hy,hw.eventually_le_const hδ] with i hi he
    exact h _ hi.1 he _ _ hi.2
  refine ⟨?_, total_criterion ha hz hw x y K H tx ty, ?_⟩
  · filter_upwards [tx,ty] with i h₁ h₂
    exact (h₁.comparison h₂ ha).1
  · intro U V S T L hK hH hL hl hp
    subst K H
    exact response_limit ha hL hz hw hp tx ty hl

end FSComment
