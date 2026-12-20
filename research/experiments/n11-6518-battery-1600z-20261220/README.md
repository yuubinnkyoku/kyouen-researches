# n11 class-6518 battery (1600z, 2026-12-20): IN PROGRESS — u59-band head,
# from-scratch start, k18cal START PASS at staging, 0/59 banked

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only. No projection is asserted yet.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the 59 unknown cost children of class 6518
(viable_rank 67 under ifadopted_r6, unknown_now 59, groups_served 4) — the
HEAD of the pre-extracted u59 band (94 classes) published as
`n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59`
(next-bracket-children-r6-u59.csv, per-class-summary row 67,6518,59,59).
The u56/u57/u58 bands are fully consumed at session start (see the claim for
the queue-state audit, including the 1355z "re-check the u56-band remainder
before consuming u59" instruction: every listed class resolved — 13080 via
the 0315z kit WIN child 449941 at 2026-12-19 05:09Z, superseding the stalled
0345z re-staging snapshot), and the only in-flight battery is 22150
(1520z takeover). 6518 is the next UNCLAIMED r6 fail-closed queue item.

Claim pushed before the battery
(`research/claims/2026-12-20-1600z-6518-battery-claim.md`; from-scratch
start; not a takeover).

## Keys

The 59 class-6518-serving rows of the published u59 worklist CSV
(`next-bracket-children-r6-u59.csv`, worklist priorities 1..5108), extracted
in priority order with the s5_index as key id (`input/keys-6518.txt`).
Machine-checked at staging: 0 duplicate key ids, 0 duplicate keys, 0 1500z
winchild keys, mean legal 102.71 (min 92, max 111).

Dual-service disclosure: 4 of the 59 keys serve 2 classes each —
198857 (6518+9478) and 168159 (6518+12235), whose partners are unmeasured
u59-band classes (measuring the 6518 side first also serves them:
measurement-order optimization), and 221425 (6518+6547) and 116036
(3392+6518), whose partners' u56 batteries are COMPLETE (independent
re-measurement cross-checks; 6547 closed all-LOSS at 1600z 2026-12-19,
3392 all-LOSS free-closure candidate). No key serves the in-flight 22150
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
staged from the published 33072 kit (1355z) lineage, sha-verified
byte-exact at staging. Resume-safe per-key raw + done markers, detached
foreground slices (setsid nohup + poll).

k18cal START was run at staging BEFORE the claim push: both pins node-exact
on this host (`output/raw/raw-k18cal-gate.txt` 2 passes,
`output/raw/raw-k18cal-third.txt` ttHits 1825665 = the lane pin value).

## Status

IN PROGRESS (0/59 banked). This README is updated at checkpoints; the
authoritative raw state is `output/raw/` (append-only) + per-key done
markers.
