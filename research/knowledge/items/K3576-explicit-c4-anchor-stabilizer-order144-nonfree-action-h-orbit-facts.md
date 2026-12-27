---
id: K3576
title: "Fixed induced C4 anchor [0,7,329,16]のexplicit PSp setwise stabilizer **H order144** を5 generatorsから構成：sorted anchor tuple BFS960,400 states、Schreier elements 2個のclosure exactly144・全elementがanchor/demand保存。Hの400-line orbits {4,24,72,72,12,36,72,36,72}、372 residual candidatesは7 orbits sizes72,72,12,36,72,36,72、root branches3 orbits。118 baseline solutionsのexact H-stabilizersはorders1:113,2:4,4:1→**H action nonfree**、87 distinct orbits union12,132 raw completions。37296/144=259のorbit数仮定は不成立（actual>259）。Symmetry/lex prototypesはboundedでexact count未達"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- explicit stabilizer H order144 anchored C4
- C4 anchor stabilizer action nonfree87 orbits118 solutions
- Schreier generators full H permutation table144
relations:
- type: extends
  target: K3571
  note: "K3571 anchored C4 stabilizer order144 from orbit-stabilizer.本項はexplicit full H permutation tables/action/orbits and nonfree stabilizers of baseline solutions. Exact anchored enumeration still open"
- type: related
  target: K3578
  note: "C4 anchor is now sole completeness route because C4-free covers impossible. Full-H canonical augmentation/symmetry breaking on this H is a natural accelerator but bounded prototypes not decisive"
- type: related
  target: K3566
  note: "H is stabilizer of induced cycle of lines, not full cover stabilizer. Baseline cover stabilizer intersections yield H-stabilizer orders1,2,4; known cover stabilizers order16/4 so nonfree plausible"
- type: related
  target: K3581
  note: "Round40 K3581 orbit blocking using explicit H enumerates91 distinct H-orbits raw12708 known (baseline87+3 O6+1 O1), nonfree smaller orbits accounted. Exact exhaustive count still open"
- type: related
  target: K3582
  note: "Round41 K3582 uses explicit H to census known-six anchored completions:286 orbits weights144×238,72×36,36×12,raw37296; stabilizers1×238,2×36,4×12"
artifacts:
- path: research/experiments/w37-c4-sym-round39-20261227/REPORT.md
  role: source
  note: "Final accurate bounded report: explicit H construction/check, orbit structures, baseline nonfree analysis, solver prototypes rates/pruning, honest no exact count/outside, reusable next steps"
- path: research/experiments/w37-c4-sym-round39-20261227/derive_H.cpp
  role: verifier
  note: "BFS960400 sorted anchor tuples under5 generators; parent words/Schreier h=w_{T*s}^-1 s w_T; two random elements closure144"
- path: research/experiments/w37-c4-sym-round39-20261227/H_144x400.u16
  role: data
  note: "Explicit full H action144x400 on lines; all144 stabilize anchor setwise,d preserve"
- path: research/experiments/w37-c4-sym-round39-20261227/Hpoint_144x400.u16
  role: data
  note: "H action on points derived incidence; SHA prefix52297FFA… per REPORT"
- path: research/experiments/w37-c4-sym-round39-20261227/Hcand_144x372.u16
  role: data
  note: "H action on372 residual candidates; SHA prefix7007E12D…, incidence/demand compatible"
- path: research/experiments/w37-c4-sym-round39-20261227/analyze_base_H.py
  role: verifier
  note: "Exact H-stabilizers/orbit decomposition of118 valid baseline masks"
- path: research/experiments/w37-c4-sym-round39-20261227/base_H_orbits.txt
  role: certificate
  note: "Per-emitted orbit sizes144:113,72:4,36:1; stabilizer orders1:113,2:4,4:1;87 distinct H-orbits (63 once17 twice7 thrice); distinct orbit sizes144:82,72:4,36:1; union12132 raw completions"
- path: research/experiments/w37-c4-sym-round39-20261227/solver.cpp
  role: solver
  note: "Incremental exact propagation prototypes raw subset/binary include-exclude/orbit-stabilizer weighting/lex variants; bounded only"
- path: research/experiments/w37-c4-sym-round39-20261227/lex.log
  role: log
  note: "Full lex-leader bounded nodes341099/5.2s, pruned2375=0.70%,0solutions; fixed-order lex1206207nodes/10.1s pruned26347=2.18%,0solutions"
scope: "Exact finite permutation-group computation for fixed induced C4 anchor in tracked line numbering, verified H closure full order144 and exact H-orbit stabilizers of118 baseline solutions. Solver prototypes bounded, no exact anchored count/no outside candidate/no six-orbit completeness. H action nonfree result robust; actual number of H-orbits on all37296 conditional completions >259 but not computed. Trusted Schreier derivation on tracked5 generators; not Lean."
evidence: |
  **(1) Explicit H construction**
  Tracked fixed anchor [0,7,329,16]（K3571 C4 one orbit,anchor_stats372 candidates,
  demands{0:4,1:24,2:372}）。Five tracked PSp generators act on sorted anchor tuple.
  BFS visits exactly **960,400** distinct tuples = tracked anchor-orbit size ⇒
  setwise stabilizer index960400、|H|=138,297,600/960,400=**144**。
  Parent pointers reconstruct word w_T sending root anchor to T。Schreier element
  `h=w_{T*s}^{−1}∘s∘w_T` fixes root；random trials first gen closure4、second
  gen closure**144**。All144 permutations checked to stabilize anchor setwise
  and preserve residual demands d。Closure order equals full stabilizer order,
  so tables are full H（not proper subgroup）。
  Exports H_144x400,Hpoint_144x400,Hcand_144x372 u16/npy,derive_H.cpp/log/out。
  
  **(2) H orbit structure**
  - On400 lines: orbits sizes **4（anchor lines themselves）,24,72,72,12,36,72,36,72**。
  - On372 residual candidate lines: **7 orbits**, representatives→sizes
    `8→72,9→72,11→12,58→36,59→72,60→36,66→72`。
  - 24 load-1 points form one H-orbit size24, Stab_H(point1) order6.
  - Seven root residual branches (first selected line through point1 =lines8..14)
    split into **3 H-orbits** `{8,12,13}` size3、`{9,10,14}` size3、`{11}` size1。
  
  **(3) H action on118 emitted baseline solutions is NOT free**
  Cleanroom exact H-stabilizers of118 valid masks (base_out.tsv) via
  analyze_base_H.py：
  - per-emitted-solution H-orbit sizes **144:113,72:4,36:1**、
    stabilizer orders **1:113,2:4,4:1**。
  - Those118 lie in **87 distinct H-orbits**：63 appear once,17 twice,7 three times。
  - Sum distinct orbit sizes：82 orbits×144＋4×72＋1×36 =11,808+288+36=**12,132**
    raw completions in their union。
  Thus some anchored completions have nontrivial H stabilizers; H action is
  nonfree。`37296/144=259` is only what a free action would give; Burnside
  `#orbits=(1/144)(37296+Σ_{h≠1}fix(h))>259` because at least observed h fix
  solutions。A ~259-orbit search target is invalid。Actual orbit count not computed。
  
  **(4) Symmetry/lex solver prototypes bounded**
  Incremental exact propagation per-point load/available count, selection and
  forbid updates for8 points；0remaining forbids available lines；available==remaining
  forces。Prototypes:
  - raw subset DFS ~75–81k nodes/s single-thread under shared CPU load；
    ~0.4M-node windows0solutions（new prototype lacks Y0 hint ordering）。
  - binary include-exclude and orbit-stabilizer pivot weighting tested。Orbit
    weights exact locally but loses |H|/|H_b| each pivot (root144→stab point6→pair2),
    generic leaf weight≤6 cannot recover missing factor。
  - full lex-leader mode：341,099 nodes/5.2s, only2,375 pruned(0.70%),0solutions。
  - fixed-order lex mode：1,206,207 nodes/10.1s, only26,347 pruned(2.18%),0solutions。
  - pure residual exact-cover CNF372vars20,712clauses (no960,400 C4 clauses)；
    CaDiCaL195 no model in12s bounded killed,not decision。
  ⇒ Symmetry prototypes not decisive; exact count/outside witness still absent
  (118/37296 baseline unchanged)。Needed: full H canonical augmentation unique
  lex-min/canonical parent per orbit with incremental comparison + faster
  exact-cover/#DPLL/CDCL symmetry breaking or exact model counter。H tables reusable。
  Tracked `w37-c4-sym-round39-20261227`~570KB tables/report/scripts/logs。
---

## 要約

Fixed induced C4 anchorのexplicit full PSp stabilizer **H order144**を構成しました。
五generatorsでsorted anchor tupleをBFSし960,400 states（tracked orbit size一致）、
2個のSchreier elementsがclosure exactly144で全elementがanchor/demandを保存。
Hのline orbitsは{4,24,72,72,12,36,72,36,72}、residual372 candidatesは7 orbits、
root branchesは3 orbits。118 baseline solutionsのexact stabilizersは
order1:113,2:4,4:1、87 distinct H-orbits・union12,132 raw completions。
**H作用はnonfree**なので`37296/144=259` orbits仮定は誤り（実際は>259、未計算）。
Lex/canonical prototypesはboundedでpruned0.70–2.18%、exact count・outside witness
なし。H tablesと非fre性は再利用可能な厳密成果です。
