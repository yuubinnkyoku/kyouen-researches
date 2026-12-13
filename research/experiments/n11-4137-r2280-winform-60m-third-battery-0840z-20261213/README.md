# n11 4137 lane r2280 WIN-form 60M third battery (2026-12-13 0840z): CORROBORATED

Side battery closing the third-implementation corroboration gap for
the class-4137 lane's first WIN-form row, r2280
(probe worklist row 2280, key `1729945206863696384:0`, legal 94,
stones 5).

## Situation

The lane driver (relaunched by the 0822z takeover session after the
double-driver incident, see
`research/log/2026-12-13-n11-4137-lane-takeover-0822z.md` and the
0845z session log) measured r2280 as:

- gate 15M 4/4 INDET -> 30M escalation;
- **gate 30M 4/4 node-exact result=1 @ 25,791,918 nodes**
  (host_bin, pinned sha 36542394eb3f...);
- third A 15M INDET (runlimit:cap, 15,000,001);
- third A 30M INDET (runlimit:cap, 30,000,001) -> lane
  `.third.done` = `0 30000001 30000000 indef`.

So the lane protocol's own 30M third cap was insufficient for this
row: the third implementation needs 30,786,090 nodes here, 2.6%
above the cap. Without a side battery the row would assemble as a
WIN-form gate value with no two-implementation corroboration.

## Side battery (this session, 08:35-08:44Z)

Pinned `third_impl.js` (sha256
`08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`,
byte-identical to the lane pin), cap 60,000,000, two independent
passes:

- **third A 60M: result=1 @ 30,786,090 nodes, clean** (wall 204.53s)
- **third B 60M: result=1 @ 30,786,090 nodes, clean** (wall 202.08s)
- pair node-identical on fields 1-8,10- (wallS excluded): PASS
- two-implementation agreement gate(1) vs third(1): AGREE

Raw lines in `output/third.A.60000000`, `output/third.B.60000000`;
summary in `output/battery-check.txt`.

## Notes

- Node ratio third/gate = 30,786,090 / 25,791,918 = 1.1937, inside
  the published noderatio band [1.1176, 1.2060] (131-pair analysis,
  `n11-lane-noderatio-analysis-1115z-20261212`). Not anomalous.
- The lane's own r2280 files are NOT modified by this side battery;
  the lane-protocol record (gate 30M result=1, third indef@30M)
  stands as written, and the pinned assembler (15M/30M caps only)
  is unaffected. The assembly session for class 4137 should read
  this kit as the corroboration record for r2280.
- Verdicts NOT consumed; adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only; nodes are df-pn ledger counts, not
  distances. Standard 11x11 empty board remains UNKNOWN.

## Reproduction

```
node third_impl.js --lo=1729945206863696384 --hi=0 --stones=5 \
  --legal=94 --row=2280 --cap=60000000   # x2 (A and B)
```

Deterministic engine: A and B differ only in wallS.
