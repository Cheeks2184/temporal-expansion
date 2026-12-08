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


/-- Pascal triangle extended by zero to every integer column outside its row. -/
def pascal : Nat → Int → Int
  | 0, k => if k = 0 then 1 else 0
  | n + 1, k => pascal n (k - 1) + pascal n k

/-- Alternating sign for an integer column. -/
def paritySign (k : Int) : Int := if k % 2 = 0 then 1 else -1

private theorem adjacentSign (k : Int) : paritySign (k + 1) = -paritySign k := by
  simp only [paritySign]
  split <;> split <;> omega

/-- Every coefficient is a signed entry of the even Pascal row. -/
theorem row_pascal (j : Nat) (site : Int) :
    row j site = paritySign (site + j) * pascal (2*j) (site + j) := by
  induction j generalizing site with
  | zero =>
    by_cases h : site = 0
    · subst site; decide
    · simp [row, pascal, h]
  | succ j ih =>
    let k : Int := site + j
    have hm : site - 1 + (j : Int) = k - 1 := by dsimp [k]; omega
    have hp : site + 1 + (j : Int) = k + 1 := by dsimp [k]; omega
    have hn : site + ((j+1 : Nat) : Int) = k + 1 := by dsimp [k]; omega
    have hs : paritySign (k - 1) = -paritySign k := by
      have h := adjacentSign (k-1)
      rw [show k-1+1 = k by omega] at h
      omega
    rw [row, ih (site-1), ih site, ih (site+1), hm, hp, hn,
        show 2*(j+1) = 2*j+1+1 by omega]
    change paritySign (k-1) * pascal (2*j) (k-1) -
      2*(paritySign k * pascal (2*j) k) + paritySign (k+1)*pascal (2*j) (k+1) = _
    simp only [pascal, show k+1-1 = k by omega, hs, adjacentSign, Int.neg_mul,
      Int.mul_add]
    omega

/-- info: 'HarmonicChain.row_pascal' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in
#print axioms row_pascal

end HarmonicChain
