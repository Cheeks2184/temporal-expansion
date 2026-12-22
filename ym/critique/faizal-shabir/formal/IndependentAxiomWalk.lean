import FSComment
-- Adapted from Claude Fable 5.2, review 28032ae. Fail closed on unexpected axioms.
/-!
Referee's independent axiom walk. Unlike `Lean.collectAxioms` (which, in Lean 4.32, returns
pre-computed axiom lists stored in an environment extension for imported declarations), this
walks the kernel terms themselves: starting from every constant of every `FSComment*` module it
follows all constants used in types and values, transitively into Mathlib/Std/Init, and reports
every `axiomInfo` reached, plus a census of declaration kinds in the local modules.
-/
open Lean in
run_cmd do
  let env ← getEnv
  let mut visited : Std.HashSet Name := {}
  let mut axioms : Std.HashSet Name := {}
  let mut stack : Array Name := #[]
  let mut locals := 0
  let mut kinds : Std.HashMap String Nat := {}
  for mod in env.header.moduleNames, data in env.header.moduleData do
    if (`FSComment).isPrefixOf mod then
      for ci in data.constants do
        locals := locals + 1
        let k := match ci with
          | .axiomInfo _ => "axiom" | .defnInfo _ => "def" | .thmInfo _ => "theorem"
          | .opaqueInfo _ => "opaque" | .quotInfo _ => "quot" | .inductInfo _ => "inductive"
          | .ctorInfo _ => "ctor" | .recInfo _ => "rec"
        kinds := kinds.insert k (kinds.getD k 0 + 1)
        stack := stack.push ci.name
        -- A generated equation can occur in two modules under one name.
        -- Seed dependencies of each physical entry before name deduplication.
        let some loaded := env.checked.get.find? ci.name | throwError "missing local {ci.name}"
        unless ci.type == loaded.type && ci.value? true == loaded.value? true do
          throwError "different local bodies at {ci.name}"
        for n in ci.type.getUsedConstants do stack := stack.push n
        if let some body := ci.value? (allowOpaque := true) then
          for n in body.getUsedConstants do stack := stack.push n
  while !stack.isEmpty do
    let c := stack.back!
    stack := stack.pop
    if visited.contains c then continue
    visited := visited.insert c
    let some ci := env.checked.get.find? c | throwError "missing constant {c}"
    let mut exprs : Array Expr := #[ci.type]
    match ci with
    | .axiomInfo _  => axioms := axioms.insert c
    | .defnInfo v   => exprs := exprs.push v.value
    | .thmInfo v    => exprs := exprs.push v.value
    | .opaqueInfo v => exprs := exprs.push v.value
    | .inductInfo v => for n in v.ctors do stack := stack.push n
    | _ => pure ()
    for e in exprs do
      for n in e.getUsedConstants do
        unless visited.contains n do stack := stack.push n
  IO.println s!"local constants: {locals}; kinds: {kinds.toList}"
  IO.println s!"constants reached transitively: {visited.size}"
  IO.println s!"axioms reached by term walk: {axioms.toList}"
  if locals == 0 then throwError "no local constants"
  for ax in axioms do
    unless #[`propext, `Classical.choice, `Quot.sound].contains ax do
      throwError "term walk reached forbidden axiom {ax}"
