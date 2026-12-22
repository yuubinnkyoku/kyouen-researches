# n11 class-6860 battery (1300z, 2026-12-22): u61-band queue item viable_rank
116 = 6860@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an adjudicated
  verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u61 band scan (0900z kit, n11-next-bracket-r6-u61-bandscan-0900z-20261222)
extends the frozen r6 extraction to unknown_now <= 61: 138 classes, 29 new
at exactly 61. Queue consumption in published viable_rank order: rank 110 =
8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954), rank 111 = 13547
staked by 1050z, rank 112 = 3610 staked by 0900z, rank 113 = 3822 staked by
1150z, rank 114 = 4596 staked by 1200z, rank 115 = 6503 staked by 1230z.
**This kit is the from-scratch class-6860 battery (viable_rank 116,
groups_served 3)**, the next unclaimed class at claim time (verified against
the full claims listing; claim pushed before any measurement).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 50..7831, legal mean
  106.9344 (min 90, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (11th consecutive)**: the same filter
  (serves_classes CONTAINS the class, sorted by priority, `s5_index key
  legal` lines) reproduces the published keys-8825.txt byte-exact from the
  published u61 children CSV.
- **Full-registry cross-check**: exactly 1 of the 61 s5_indices appears in
  the published 1,927-row published-verdict-rows.csv (0900z registry kit) --
  240092, measured in the closed 12549 battery (n11-12549-battery-0100z,
  LOSS(2) @15M two-impl, gate 7440723, third 8890931, pair identical). This
  battery re-measures it fresh-cold as a cross-battery node-exact
  reproduction check; the other 60 keys are first cold-starts under this
  lineage.
- **In-flight cross-check**: 132567 (serves 3717 + 6860, priority 123) was
  measured by the in-flight 3717 battery (2250z kit, 0045z takeover;
  session-recorded, adoption-pending scratch: LOSS(2) @15M two-impl, gate
  6323128, third A/B 7491517/3930408 pair-identical, done 02:07:48Z). This
  battery re-measures it fresh-cold; node-exact agreement would be a
  cross-battery reproduction witness in both directions (neither side is an
  adjudicated verdict).
- **Dual-service 3 keys**: 240092 (serves 6860 + 12549, priority 50),
  240253 (serves 6860 + 9809, priority 56), 132567 (serves 3717 + 6860,
  priority 123). Partner classes: 12549 measured in its own closed battery
  (pre-measured row above); 9809 is an unclaimed u61-band class (rank 123,
  first cold-start here); 3717 in-flight (see above).

## Kit staging (machine sed from the closed 8825 kit)

- Kit staged from the published closed 8825 kit (0900z) by machine sed
  (8825 -> 6860). Engines are byte-identical, sha-pinned in-script and
  verified at staging against the published 8825 MANIFEST pins:
  jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...,
  k18.csv ece228430fce... (all match the published lineage pins).
- Staging note: the closed 8825 kit's build_verdict_8825.py contains a
  literal U+FFFD byte artifact inside the 60M-escalation note string
  ("thirj<U+FFFD>INDET-at-30M-escalated-60M-supp", display-only; sha256
  a65ad49b... pins it). The staged build_verdict_8825.py was fetched
  byte-exact (sha256 a65ad49b... verified locally) and the sed carries the
  artifact into build_verdict_6860.py unchanged (functionally harmless;
  the string is only printed as a NOTE line).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- k18cal START bracket: see output/raw/raw-k18cal-gate.txt /
  raw-k18cal-third.txt (pins: gate `88,0,15000000,2,2794769` node-exact on
  both passes; third `third,k18cal,5,88,88,2,3206199,1825665`
  ttOverwrites=66792).
- audit_6860.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-6860-battery-1300z.md (closure-time updates).
Claim: research/claims/2026-12-22-1300z-6860-battery-claim.md.
