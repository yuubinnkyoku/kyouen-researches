# n11 class-11735 battery (0955z, 2026-12-20): direct df-pn
measurement of the 58 unknown cost children of class 11735 -
viable_rank 58 under ifadopted_r6, the next unclaimed r6
fail-closed queue item (takeover of the 0600z sixth task's
claim-only stall, from-scratch start)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- Any "11735 excluded_now" reading is a PROJECTION conditional on
  measurement adoption, not a class-level closure. This battery
  found **no WIN child** (58/58 LOSS(2) two-impl), so no
  WIN-excluded projection arises from it at all; whether class
  11735 itself is closed (e.g. cost=0 fail-closed) is the chain
  owner's adjudication, NOT a conclusion of this kit.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 11735: viable_rank 58, unknown_now 58, u58 band,
groups_served 3 (per-class-summary row 58,11735,58,58). The 0600z
continuation sixth task staked this battery at 07:58Z
(`research/claims/2026-12-20-0600z-11735-battery-claim.md`) but
never started it: no experiment dir, no raw, no checkpoint (~2h
claim-only silence). The 0955z session took it over from scratch
under `research/claims/2026-12-20-0955z-11735-battery-claim.md`;
the 0600z claim stays OPEN as the chain root.

Keys: the 58 class-11735-serving rows of the published u58 worklist
(`n11-next-bracket-r6-u58-worklist-0040z-20261220`,
`output/next-bracket-children-r6-u58.csv`; worklist priorities
1..3384), extracted in priority order with the s5_index as key id.
Extraction validated by reproducing the published keys-8316.txt
byte-exact from the same CSV with the same logic. Machine-checked
at staging: 0 duplicate keys, 0 1500z winchild keys. Mean legal
100.5 (min 74, max 109).

**Dual-service disclosure**: 2 of the 58 keys serve 2 classes each
- 203505 (5473+11735, priority 1, legal 74) and 407265
(11735+13995, priority 28, legal 98). Both other classes are
already WIN-excluded projections (5473 per the WIN-excluded list;
13995 battery halted at first WIN, verdict CSV has verdict=1 rows),
so measuring them for 11735 disturbs no in-flight battery.

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  END bracket run manually at a stop-at-first-WIN halt (known
  2315z/2330z stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M
  battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET
  (runlimit:cap) at the gate's resolving cap -> A30/B30 escalation
  @30M (mechanical in the driver).
- STOP_AT_WIN=1: halt at the first fully-resolved WIN (gate 4/4
  node-exact result 1 at the resolving cap AND third A/B
  pair-identical), then run the k18cal END bracket manually.
- Primary engine: jsreplay.js (sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df),
  the published node-exact replica of the cpp exact-replay path.
  Third engine: third_impl.js (sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
  Both sha-pinned fail-closed in the driver; staged from the
  published 33576 kit lineage and sha-verified at staging.
- Resume-safe: per-key done markers + append-only raw transcripts,
  skip-grep per pass, maxpar=1. Background slices via
  setsid+nohup with a wall budget; state survives across slices.

## Result (COMPLETE, 1240z closure)

**58/58 keys LOSS(2), two-impl, no WIN.** Every key: gate 4/4
passes node-exact @15M (all result 2, no 30M battery needed), third
A/B pair-identical (wallS excluded), 0 gate==third verdict
mismatches, 0 legal probe mismatches. One escalation: key 405797
third INDET at 15M (runlimit:cap) -> A30/B30 @30M clean LOSS(2)
pair-identical (nodes 15,992,561). STOP_AT_WIN never triggered.
k18cal END bracket (14:18:30Z) reproduces the START pin exactly:
gate pp1/pp2 node-exact 2,794,769 result 2, third
`third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.

Verdict CSV: `output/costchild-verdict-11735.csv` (58 rows,
deterministic; md5 7918e78ba018e0aa8f2cbf678295d879 identical
across rebuilds). Gate node total 185,354,181 (min 1,373,063,
median 2,580,847, max 13,563,953 = 405797).

Two cross-key node collisions (203505==407191 and 406893==382550,
gate and third) are benign and fully explained by first-child
convergence: see
`research/experiments/n11-firstchild-convergence-1240z-20261220`.

## Resume history and incident (1240z session)

- 0955z session: from-scratch start, 45/58 keys banked by ck6
  (1c7987ab, 11:13Z), then ~2.8h mid-flight stall.
- 1240z session: audit-first re-parse of all 45 published done
  keys (PASS, see
  `research/claims/2026-12-20-1240z-11735-resume-claim.md`),
  staged the published kit byte-exact, measured the remaining 13
  keys.
- **Dual-driver incident (13:48-13:57Z)**: two driver slices
  overlapped (pids 9827/10268). driver-1 additionally ran with a
  0-byte `legal-407216.txt` (LEGAL_MISMATCH logged, NaN legalIn
  third rows). Both drivers and their node children were killed
  (verified via /proc scan), then the raw transcripts were
  cleaned with .bak backups: raw-gate-passes.txt reduced to the
  first complete block per (key,cap,pp); raw-third.txt NaN
  407216 A/B pair removed; done-407216.txt deleted for
  re-measurement. Evidence: `output/raw/legal-mismatch.log`,
  `output/raw/slice3-console.txt` (driver-2 console, incident),
  `output/raw/slice4-console.txt` (driver-3 console, clean resume,
  58/58 + k18cal END).
- driver-3 (13:57:58Z) completed the battery cleanly; 407216's
  third was re-measured with a clean legal probe (derived=109
  expected=109); its gate rows are the published checkpoint-1
  rows (skip-verified, unchanged).
- **Local-only artifact, disclosed**: 44 of the 58 local done
  markers were found 0-byte at closure (kit restore wrote them
  empty; the published checkpoint-1 done markers all have
  content). No measurement depends on them: the verdict builder
  now derives the resolving cap from the audited gate rows when a
  done marker lacks `capres=` (see scripts/
  build_verdict_11735.py, "done-marker-0byte" note path). All 58
  verdicts come from the raw transcripts, which are superset-
  verified against the published checkpoint (every published raw
  line present locally, byte-identical).

## Layout

- `scripts/measure_11735.sh` - driver (gate/battery/third/k18cal,
  resume-safe, STOP_AT_WIN=1)
- `scripts/build_verdict_11735.py` - verdict CSV builder from raw
  transcripts (deterministic; md5-checked across rebuilds;
  resolving-cap derivation from gate rows for 0-byte done
  markers, 1240z patch)
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `input/keys-11735.txt` - 58 keys (s5_index key legal), priority
  order
- `input/k18.csv` - k18cal probe rows
- `input/gate-<kid>.csv` - per-key gate probe rows
- `output/raw/` - append-only transcripts (raw-gate-passes.txt,
  raw-third.txt, raw-k18cal-gate.txt, raw-k18cal-third.txt),
  per-key done markers, legal probes, slice consoles
- `output/costchild-verdict-11735.csv` - verdict CSV (58 rows;
  columns row,key,legal,cap,verdict,nodes,
  third_verdict,third_nodes,third_cap,third_pair)

## Status

**COMPLETE (1240z closure, 2026-12-20).** See
`research/log/2026-12-20-n11-11735-battery-1240z.md` for the
session log (0955z start + checkpoint 1, 1240z takeover, incident,
completion) and the MANIFEST-sha256 for content digests. The
README's earlier reference to a 0955z-named session log was
written before the 0955z session stalled; that file was never
published and the 1240z log above covers the whole battery.
