# n11 k17 415105 15M canonical LOSS-row adoption COMPLETE (2026-11-29)

Completion log for the k17 415105 15M canonical LOSS-row adoption
Part (long-term lane, single owner).  Declaration `9e338e18`
(canonical copy research/log/2026-11-29-n11-k17-415105-15m-adoption-declaration.md,
HEAD pin `52da97d2` = the published k17 premeasure commit); adoption
kit `3107e06d` (12 files, research/experiments/n11-k17-415105-15m-adoption-20261129/).
Adoption bookkeeping only; NO root verdict consumed; the standard
11x11 empty board and every closure class remain UNKNOWN.

## Result

The canonical head of record advances from
`a0aeb868bc69809095ea4c66843fe9c6b1b4b42c906b72a015bda4b9e5fecca4`
(merged-exact-s5-chain-plus-k16-415104-15m-20261129.cache, 6,924 rows
WIN 234 / LOSS 6,690, k16 adoption kit `4373d013`) by consuming
exactly the 1 published k17 415105 15M LOSS row
(`s5verdict,1152921504606848033,8192,5,2,3052694`, key
`1152921504606848033:8192`, s5 index 415105, legal 88, serving class
12264, LOSS(2) nodes 3,052,694 = 20.4% of the 15M budget, the NINTH
consecutive worklist-head LOSS of the k01-k17 chain; WIN-stop did NOT
fire):

- NEW head of record
  `merged-exact-s5-chain-plus-k17-415105-15m-20261129.cache`
  sha256 `5d4106a5bce33894eb74399d7706a041271765690f240b83c184838606bfe509`,
  6,925 rows WIN 234 / LOSS 6,691 - byte-identical to the published
  premeasure SCEN cache (commit `52da97d2`), enforced by the maker
  G6 expected-merged-sha gate under the hand-merge AMENDMENT
  (pinned merger s5_union_merge.py `90711961` not republished in
  main; merge rule calibrated byte-exact FIVE times against
  published bytes: k10->k11 `dd36b1df`, k12->k13 `a53b5863`,
  k13->k14 `2aa66d04`, k14->k15 `54aaa796`, and k15->k16
  `a0aeb868`, all re-verified live on this host before the
  declaration).
- increment `73135c8ce120fd318db35acfc04a3f87594fb952f36a5284911f5ee01a2495cf`;
  adoption-manifest `da7abe0c6da4f3fc194cbb58af510df76295bce83e68873a9c9e1db1632f1c41`;
  hand-merge audits x3 `9dfeba808314154666bad3e29d8824034dfdb1f46a675a3102d03bc0492a993a`
  / `497ff4ea476e11da584f070b6d3bfcc2a466ba2c9afa41dcb308f76979bf43f3`
  / `0f6492e13e8d8ef4e16b586e07727b103c1810d29a8b4952e459ffab13fef7fd`.

## Evidence (all re-verified fresh from PUBLISHED bytes after the kit push)

- k17 15M reescalation kit `a86f6c64` (declaration `98663118`,
  completion log `8d3cea4a`): C++ scrutiny gate fresh pair LOSS(2)
  nodes 3,052,694, GATE-PASS `88,15000000,2,3052694`; the kit's
  raws-at15m pair AND the scratch-disclosed pair are ALL
  byte-identical to the gate fresh pair (all four cold passes
  `f9fbc1cc`, like k15 and unlike k16's wall_s-straddling pair),
  so the G2c scratch check is the STRICT byte-identity version
  (DISCLOSED maker adaptation vs the k16 maker; no verdict gate
  weakened); batch-summary cross-check G2b; third_impl.js
  `08ea958f` fresh pair LOSS(2) nodes 3,513,901 / expansions
  1,980,524 / ttOverwrites 127,587 / quads 95,670, legalDerived
  88 == legalIn, G2d result-level corroboration (jsreplay runner
  `84585617` not republished, amendment inherited).
- G1 live gate re-run from gate sources pinned at commit
  `154f3b7a` (root `9193f5b6`, residual micro `5976935d`,
  quarantine `2e36d694`) rebuilt with zig 0.13.0 tarball
  `d45312e6` via `zig c++ -std=c++20 -O2`: GATE-PASS
  `88,15000000,2,3052694`, live raw node-exact vs the published
  raw `f9fbc1cc` (wall_s host-dependent bookkeeping excluded,
  5 vs 6).
- Fetch-back: ALL 11 kit files (incl. the 290,296B merged head of
  record at full length, no truncation) sha256-verified
  byte-exact against MANIFEST-sha256.txt from main.
- FRESH-RUN-OK: the PUBLISHED kit's maker
  `make_adoption_k17_415105.py` (`3075c705`) executed fresh x2 in a
  pristine rebuilt tree (gate sources, policy `78655e94`,
  quarantine `81d23160`, BASE `a0aeb868`, reescalation kit fetched
  from main): MAKER-PASS both times, kitout byte-identical x2,
  fresh output/ and adoption-manifest byte-identical to the
  published kit contents.  Scratch maker runs x2 pre-declaration
  (disclosed in the declaration) were also MAKER-PASS with the
  same shas.
- Battery `battery_k17_415105.py` (`34783431`): 10 cases
  (N1/N2/N3 manifest tamper no-repin, T1 kit-raws-vs-gate pair,
  T2 scratch-disclosed G2c strict, T3 live-gate, T4 quarantine,
  T5 freshness with coherent BASE + batch-summary repin, T6
  third-impl corroboration G2d) ALL fail-closed + clean control
  re-PASS with kitout byte-identical, fresh post-publication run
  included; the fresh battery stdout is byte-identical to the
  published scratch log
  `abd874c8c8056e6357423876f4460bef6311cd81b63d40a3473d655c925a5ee6`.
- NOTE (environment fact, recorded): one execution-environment
  reset occurred between the kit push and the fresh runs; the
  local scratch tree was rebuilt ENTIRELY from published bytes
  (published kit + pinned gate sources + main policy/quarantine +
  published k16 head of record), and every fresh verification
  above ran against that published-bytes reconstruction.  No
  evidence depends on unreproducible local state.

## Census-side expectations (pre-registered in the declaration from
premeasure `52da97d2`; to be CONFIRMED by the follow-up flip-census
reaudit Part, NOT claimed here)

ZERO class-status flips (census 34,334/186/39/390); serving class
12264 rank-1 unknown_now 25 -> 24 via its OWN row; graph-level
owner union of s5 415105 [12264, 12304, 12337, 33514] (only 12264
inside the current 796-row closure ladder; co-owners 12304/12337/
33514 each drop exactly one unknown child: 106->105 / 112->111 /
109->108, cost-frame AND direct-superset counts coincide); ZERO
ladder membership churn with exactly ONE cell churn (second
consecutive completely-quiet ladder after k16); worklist 64,230 ->
64,229 (new head s5 415106, key `1152921504606848033:268435456`,
legal 88; second s5 415107, key `1152921504606848033:4`, legal 87;
third s5 415108, key `1152921513196782625:0`, legal 87); update8
resolved 310 -> 311 inside baseline; joint greedy 43,163 -> 43,163
UNCHANGED (the SECOND zero-change joint-greedy step of the chain);
exactly 1 per-root reroute (root 5, 2,857 -> 2,856).

## Resume (next Part)

Next = k17 adoption reaudit (flip-census; template = the published
k16 reaudit kit parts `af9a15d7`..`5d4a3254`, refresh-adoption
script 2-region clone of the published premeasure refresh
`52da97d2`, measurer machine-adapted, external battery; all ten
pre-registered deltas from the declaration/premeasure above).
Then the next escalation probe = k18 s5 415106, key
`1152921504606848033:268435456`, legal 88 (worklist new head,
serving class 12264 ladder rank 1 unknown_now 24 after adoption).
Fetch the latest main before starting (hourly parallel runs;
single-owner rules).  The standard 11x11 empty board, all 19
central-reply roots, the two-stone root {60,27}, the third-move
pair {100,108} and every closure class (12264 included) remain
UNKNOWN; nodes and wall_s are bookkeeping.
