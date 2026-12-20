# n11 class-9478 battery (1650z, 2026-12-20): IN PROGRESS — u59 band,
# from-scratch start, k18cal START PASS at staging, 0/59 banked

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only. No projection is asserted yet.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the 59 unknown cost children of class 9478
(viable_rank 68 under ifadopted_r6, unknown_now 59, groups_served 4) — the
next UNCLAIMED item of the pre-extracted u59 band (94 classes) published as
`n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59`
(next-bracket-children-r6-u59.csv, per-class-summary row 68,9478,59,59),
after the in-flight 6518 (1600z, u59-band head, viable_rank 67) and 22150
(1520z takeover) batteries. The u56/u57/u58 bands are fully consumed (see
the 1600z 6518 claim for the queue-state audit).

Claim pushed before the battery
(`research/claims/2026-12-20-1650z-9478-battery-claim.md`; from-scratch
start; not a takeover).

## Keys

The 59 class-9478-serving rows of the published u59 worklist CSV
(`next-bracket-children-r6-u59.csv`, worklist priorities 1..5247), extracted
in priority order with the s5_index as key id (`input/keys-9478.txt`).
Machine-checked at staging: 0 duplicate key ids, 0 duplicate keys, 0 1500z
winchild keys, mean legal 103.76 (min 94, max 110).

Dual-service disclosure: 4 of the 59 keys serve 2 classes each —
198857 (6518+9478), whose partner 6518 is the in-flight 1600z battery
(measuring it here is an independent re-measurement cross-check; append-only
separate kit, disturbs nothing), 273896 (9478+12235), whose partner 12235 is
an unmeasured u59-band class (measuring the 9478 side first also serves it:
measurement-order optimization per the 0040z kit), and 224746 (6547+9478) and
116008 (3392+9478), whose partners' u56 batteries are COMPLETE (6547
all-LOSS free-closure candidate, 3392 all-LOSS free-closure candidate;
independent re-measurement cross-checks). No key serves the in-flight 22150
battery (machine-checked against the u59 CSV serves_classes field).

## Protocol

Unchanged n11 lane convention: k18cal brackets (gate 2 passes
`88,0,15000000,2,2794769` node-exact; third
`third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792 node-exact),
per key: legal probe (third cap=1, derived legal must equal the worklist
legal, fail-closed), gate 4 fresh-cold passes @15M node-exact, 4/4 INDET ->
30M battery (4 passes), third A/B pair at the resolving cap node-identical
(wallS excluded), third INDET at the gate's resolving cap -> A30/B30 @30M
escalation (mechanized), STOP_AT_WIN=1. Engines jsreplay.js
(sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
/ third_impl.js
(sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998)
staged from the published 6518 kit (1600z) lineage (33072 1355z lineage),
sha-verified byte-exact at staging. Resume-safe per-key raw + done
markers, detached foreground slices (setsid nohup + poll).

k18cal START was run at staging BEFORE the claim push: both pins node-exact
on this host (`output/raw/raw-k18cal-gate.txt` 2 passes,
`output/raw/raw-k18cal-third.txt` ttHits 1825665 = the lane pin value).

## Status

IN PROGRESS (25/59 banked, ck3: all LOSS(2) two-impl so far, 0 WIN; one
30M escalation 298391 (4/4 INDET @15M -> LOSS(2) @30M battery, third A/B
@30M pair-identical); env-reset ~17:55Z disclosed in the claim addendum
(4 done keys + 2 in-flight lost, re-measured deterministically: 308016/
309504/291160 fwd + 233633/251662 rev, k18cal re-cal rc1/rc2+thirdrc pins
node-exact); a stuck node child (legal probe for 116008, futex hang at
exit) was killed with its driver and the driver relaunched cleanly (1240z
lesson applied: complete-stop verified via /proc before relaunch). This
README is updated at checkpoints; the authoritative raw state is
`output/raw/` (append-only) + per-key done markers.

### ck4 (2105z takeover, ~21:12Z)

- Takeover: 1650z session silent since ck3 18:46:55Z (~2.2h, above the
  ~2h threshold); takeover claim
  research/claims/2026-12-20-2105z-9478-resume-claim.md. Audit-first
  re-parse of the published 25 done keys all PASS (24 LOSS(2) two-impl
  @15M + 298391 30M escalation; 0 WIN; 0 pair/verdict/legal mismatch;
  k18cal START + rc pins node-exact). Kit re-staged byte-exact from
  main (fresh fetch); **stale-MANIFEST discrepancy repaired here**: the
  published MANIFEST sha256 entries for done-116008/done-224746/
  done-273896/done-302619.txt did not match the published file contents
  (the file contents on main are authoritative and were verified
  byte-exact on fresh fetch); the MANIFEST is regenerated against the
  actual kit files at this checkpoint.
- +300609/314812/276639/313587/280021 all LOSS(2) two-impl @15M
  (gate 4/4 fresh-cold node-exact; third A/B pair-identical),
  **30/59 done, 0 WIN**. Drivers: fwd (from 300609) + rev (from 314812),
  skip-grep resume on the merged raws, STOP_AT_WIN=1.
