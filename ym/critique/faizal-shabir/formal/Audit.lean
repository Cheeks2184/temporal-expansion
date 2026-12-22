import FSComment
import Lean.Util.CollectAxioms

/-!
Replay is performed separately with leanchecker.  This guard also checks every
local declaration's transitive axiom dependencies, including auxiliary lemmas
and definitions. It emits stable names for the manuscript cross-reference.
-/

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := #[`propext, `Classical.choice, `Quot.sound]
  let mut count := 0
  let mut statements := 0
  for mod in env.header.moduleNames, data in env.header.moduleData do
    if (`FSComment).isPrefixOf mod then
      IO.println s!"MODULE {mod}"
      for ci in data.constants do
        count := count + 1
        if ci matches .axiomInfo _ then
          throwError "unexpected local axiom {ci.name}"
        if ci.isUnsafe || ci.isPartial then
          IO.println s!"SKIPPED {ci.name}"
        let axs ← collectAxioms ci.name
        for ax in axs do
          unless allowed.contains ax do
            throwError "{ci.name} depends on {ax}"
        if ci matches .thmInfo _ then
          if (`FSComment).isPrefixOf ci.name && !ci.name.isInternal then
            statements := statements + 1
            IO.println s!"THEOREM {ci.name} {axs}"
  if statements == 0 then throwError "empty theorem audit"
  IO.println s!"Checked {count} declarations, including {statements} named theorems."
