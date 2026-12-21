# n11 k439..k442 class-8811 scratches incl. FIRST lane WIN row k441 (probe_order 125..128, gate 4/4 + third pairs, two-impl agree) + hypothetical k439..k442-end pins - SIXTIETH HOST SEVENTH LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811 included) remain UNKNOWN. Nothing
in this log adopts a verdict, flips a class status, or claims a board
outcome. All new rows are adoption-pending pre-adoption scratch; node
counts are df-pn bookkeeping only and never encode a distance.

Same host, same calibrated gate environment, same battery protocol as
the first 60th-host log: gate 4 fresh-cold passes at budget
15,000,000 + third_impl pair (r0/r1, cap 15M), input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third
re-derives legal and fail-closes on mismatch.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|-----------------------------|---------|
| k439 | 125 | 1445655755263836160:262144 (s5 307036) | 89 | 8811 | **LOSS(2)** | 1,899,600 | 2,137,271 / 2,137,271 | 7e289860 |
| k440 | 126 | 6052838174063853568:131072 (s5 308659) | 100 | 8811 | **LOSS(2)** | 5,986,613 | 6,897,053 / 6,897,053 | 54d04421 |
| k441 | 127 | 6053119649040564224:0 (s5 309949) | 85 | 8811 | **WIN(1)** | 13,165,476 | 15,000,001 / 15,000,001 at 15M cap (INDET) -> 15,461,656 / 15,461,656 at 30M cap, result 1, clean | 6ca927a8 |
| k442 | 128 | 6052838174063853568:64 (s5 310130) | 89 | 8811 | **LOSS(2)** | 5,188,230 | 5,974,476 / 5,974,476 | 9cbaf883 |

- k441 is the **first WIN row measured in the class-8811 lane**
  (k392..k442). Gate: 4/4 fresh-cold node-exact WIN(1) at 13,165,476
  nodes, fully within the 15M budget (no truncation; wall_s 26).
  Third_impl at the 15M cap correctly fail-closed to INDET
  (runlimit:cap, result 0, expansion 15,000,001, pair
  node-identical); the k369/k300 precedent 30M rerun gives
  **WIN(1) at expansion 15,461,656, r0/r1 node-identical, tt clean**
  (ttOverwrites 11,267,352 at 30M; 10,805,687 at 15M). Two-impl agree
  on WIN. Row remains adoption-pending scratch; WIN-row adjudication
  is the chain owner's, exactly as for k320/k321/k323/k338/k369.
- Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k439
  b886053f x4; k440 60b2046b x3 + c4f3ec64 (wall_s straddle); k441
  de6e9032 x3 + e99db6cb (wall_s straddle, result/nodes identical);
  k442 7884f26c x4. Third tt clean on all resolved rows
  (ttOverwrites 1799, 2705961, 1801451 respectively).
- **Observation (owner-review flag)**: k439 (s5 307036,
  `1445655755263836160:262144`, legal 89) reproduces the exact counter
  set of k427 (s5 288425, `6052838174130962432:0`, legal 84) from the
  fourth log: gate nodes 1,899,600 (4/4 node-exact), third expansion
  2,137,271, ttHits 1,298,948, ttOverwrites 1,799, wall 7 s.
  Both rows are machine-reproducible with their own (lo,hi) keys
  (replay lines carry the correct distinct keys; legal re-derivation
  is 89 vs 84 respectively, both matching the worklist advisories).
  Identical proof-tree counters across two distinct legal counts
  suggests a structural coincidence worth a symmetry/orbit review by
  the chain owner; no interpretation is asserted here (C5).

The class-8811 lane measured scratch tally is now **50 LOSS vs 1 WIN
(k441)** (k392..k442, adoption-pending). Class 23964 stands at 49 LOSS
vs 1 WIN (k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. All classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the sixth-log k438-end 70bdabde... (7,346 rows):

- k439-end a760c475caba4ad00c8fecdc73d4be0ab05b17a36dfcfcd52d4581bec67552dd (7,347 rows)
- k440-end 256fbd32e1383c068d37414173e7dbd7ba945ee1099366f3a17b1b0680acb41b (7,348)
- k441-end d6da80148f0ece00c36c024a3225346b983b9ea4af3d899a113d6eee9417aae8 (7,349; includes the WIN row k441)
- **k442-end c88a8da14a68e6b2641212d841aedca55fb476d8bfea84ad4f4e0136689466cf (7,350 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts;
k441 stored as res 1 with its gate node count):

```
s5verdict,1445655755263836160,262144,5,2,1899600  (k439)
s5verdict,6052838174063853568,131072,5,2,5986613  (k440)
s5verdict,6053119649040564224,0,5,1,13165476      (k441, WIN row)
s5verdict,6052838174063853568,64,5,2,5188230      (k442)
```

## Next worklist entries (probe_order 129.., class 8811)

From the regenerated worklist 202992f5... (probe-worklist.csv):

129 = s5 5299 `4035225266258182145:0` legal 91, 130 = s5 11390
`4035225266258182146:0` legal 86, 131 = s5 17131
`4035225266258182148:0` legal 94, 132 = s5 22726
`4035225266258182152:0` legal 89 — **probe_order 129 onward leaves
class 8811 and enters class 2634** (the regenerated worklist's
class-8811 segment is fully consumed by k392..k442).