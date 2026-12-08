import Std.Tactic

/-! Integer coefficients in the time expansion of the infinite harmonic chain.
Sites range over the entire line. No finite boundary or periodic wrap is assumed. -/
namespace HarmonicChain

/-- Apply the nearest-neighbor Laplacian repeatedly to a unit displacement. -/
def row : Nat → Int → Int
  | 0, site => if site = 0 then 1 else 0
  | j + 1, site => row j (site - 1) - 2 * row j site + row j (site + 1)

/-- No path of j nearest-neighbor steps can reach a site beyond either edge. -/
theorem outside (j : Nat) (site : Int) (h : site > (j : Int) ∨ site < -(j : Int)) :
    row j site = 0 := by
  induction j generalizing site with
  | zero =>
    simp [row, show site ≠ 0 by omega]
  | succ j ih =>
    rw [row, ih (site - 1) (by omega), ih site (by omega), ih (site + 1) (by omega)]
    decide

/-- At the first possible order there is exactly one path to either edge. -/
theorem edges (j : Nat) : row j (j : Int) = 1 ∧ row j (-(j : Int)) = 1 := by
  induction j with
  | zero => decide
  | succ j ih =>
    constructor
    · rw [row, show (↑(j+1) : Int) - 1 = j by omega, ih.1,
          outside j _ (Or.inl (by omega)), outside j _ (Or.inl (by omega))]
      decide
    · rw [row, outside j _ (Or.inr (by omega)), outside j _ (Or.inr (by omega)),
          show -(↑(j+1) : Int) + 1 = -(j : Int) by omega, ih.2]
      decide

/-- info: 'HarmonicChain.outside' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in
#print axioms outside
/-- info: 'HarmonicChain.edges' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in
#print axioms edges

end HarmonicChain
