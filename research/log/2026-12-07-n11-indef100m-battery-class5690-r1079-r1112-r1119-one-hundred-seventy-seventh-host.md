# Session log: 177th host (exploratory 100M battery), 2026-12-07 09:52-10:4xZ

Same session as the 176th host (closeout window structural audit
15); the host ordinals were re-checked against main at each publish.
Audit-and-measurement profile (network 403 outside the connector,
no compiler, GitHub via the connector API only; the pinned gate
binary and third implementation are prebuilt lane assets,
re-calibrated on this host before use).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this session; every row
remains adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.**

## Timeline

- 09:52:37Z: battery launched (3 workers in parallel, 170th-host
  protocol). k18 calibration passed before any row.
- ~10:0xZ: environment reset killed the first driver (kwork lost).
  Per-pass outputs on the lane mount survived (r1079 pp1-2, r1112
  pp1-2, r1119 pp1-3 done at that point).
- 10:12:52Z: resume-safe relaunch; SKIP lines confirm the guards
  picked up the surviving passes.
- 10:17-10:21Z: gate 4/4 node-exact on all three rows.
- 10:33-10:34Z: third A/B pairs node-identical on all three rows;
  BATTERY100M5690_ALL_COMPLETE at 10:34:05Z.

## Results (measurement records; verdicts NOT consumed)

- r1079: gate 4/4 result=2 @ 38,396,204 nodes; third pair result=2
  @ 45,704,905 nodes (A/B node-identical).
- r1112: gate 4/4 result=2 @ 31,866,257 nodes; third pair result=2
  @ 38,062,933 nodes (A/B node-identical).
- r1119: gate 4/4 result=2 @ 34,012,801 nodes; third pair result=2
  @ 40,873,188 nodes (A/B node-identical).

The published gate-indef-30m records of the 175th battery are
unchanged; these rows remain adoption-pending scratch either way.

## Resume notes

- The 34948 lane (rows 1181-1233) runs under a parallel session's
  driver; its publish belongs to that session.
- Next closeout window: (19129fa5, new HEAD].
- Next staged segment after 34948: class 12857 (rows 1234-1287,
  164th lane, PREPARED, not started).

## Reproduction

```
bash scripts/battery100m5690.sh
```

Pinned assets: gate binary sha256
36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
third_impl.js sha256
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
(the standing lane pins). One 100M gate pass ~4-5 min on this host
class.
