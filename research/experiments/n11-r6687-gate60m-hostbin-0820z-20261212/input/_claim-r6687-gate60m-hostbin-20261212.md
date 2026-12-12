# Claim: r6687 gate 60M fleet-binary (host_bin) cross-check (2026-12-12, ~08:20Z)

Session: 2026-12-12 ~08:10Z repo-side long-term-lane session (scheduled
task; user's computer unreachable; knowledge mount available in this
container). Laneside xcheck kit for the 19299 lane already published
this session (commit bc091a00).

Claimed: the r6687 GATE-side 60M measurement with the actual fleet
binary host_bin (sha256
36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb, the
binary that produced the 18683 lane records), in this directory
`_n11-r6687-gate60m-hostbin-20261212/`.

- This is COMPLEMENTARY to the 0810z session's two-impl 60M battery
  (claim `_claim-r6687-twoimpl60m-20261212.md`, dir
  `_n11-r6687-twoimpl60m-battery-20261212/`): their gate side uses the
  published node-exact JS replica jsreplay.js because host_bin was not
  available in their container (disclosed in their prereg). This
  container HAS the fleet binary on the knowledge mount
  (`_n11-180th-class18683-lane/bin/host_bin`), so the substitution-free
  fleet-binary gate measurement is run HERE as a third-implementation
  cross-check. No overlap: their battery (jsreplay gate + third_impl
  third) is untouched; this claim covers only the host_bin gate passes.
- Target: r6687 (class-18683, 180th lane, row 22 of 58; key
  1152922054363713536:32, legal 103, s5_index 603857) -- the only
  two-impl-open row of LANE18683_DONE: gate 30M INDET
  (`0 30000000 30000000 indef`), third 30M INDET
  (`0 30000001 30000000 indef`).
- Mandatory calibrations (ABORT on any mismatch):
  1. k18 gate @15M via host_bin == `88,0,15000000,2,2794769` (fleet
     expectation; k18.input.csv sha256
     40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629);
  2. r6687 gate 1 pass @30M reproduces the lane-recorded INDET form
     exactly: replay fields 4-8 == `103,0,30000000,0,30000000`.
- Battery: 4 fresh-cold host_bin passes @60M on
  `_n11-180th-class18683-lane/input/r6687.input.csv`
  (--exact-replay-budget=60000000), node-exact on replay fields 4-8
  (wall_s excluded). Decisive form: `103,0,60000000,{1|2},<nodes>`.
  INDET form: `103,0,60000000,0,60000000` -> recorded gate-indef-60m
  (host_bin side), no further escalation here.
- Modest load: sequential passes, nice -n 19, single core. Outputs on
  the knowledge mount (reset-safe). Resume-safe per pass.
- The 18683 lane markers (`r6687.done` / `r6687.third.done`) are NOT
  touched; adoption of any 60M result into lane-level bookkeeping is
  the chain owner's call (r3005 / r7784 precedents).
- Verdicts NOT consumed; r6687 remains adoption-pending scratch;
  WIN/LOSS adjudication chain-owner only; nodes are df-pn ledger
  counts, not distances. 11x11 empty board UNKNOWN.
