# n11 k130..k134: class-13342 frontier scratches, hypothetical chain k130..k134, and k134-end refresh (thirty-third host)

## Situation at HEAD

Started from HEAD c4bc9950 (thirty-second host publication of the k128/k129
chain and k129-end refresh). At publication time the latest main was
3c4cfadc; all intermediate commits belong to the fast lane (w3q pencil
K1490 series), no path collisions with this log.

## Environment reconstruction (full pin set, disclosed)

The execution environment was reset twice mid-session (bash timeout cap).
All pins were reconstructed identically after each reset and all numbers
below were re-derived and matched, giving a cross-reset determinism check:

- zig 0.13.0 tarball sha256 d45312e6...
- kyouen_dfpn_root.cpp 9193f5b6, kyouen_residual_micro.hpp 5976935d,
  n11_s5_quarantine.hpp 2e36d694 (raw fetch at commit 154f3b7a)
- gate_runner.sh 9e483210, third_impl.js 08ea958f
- host_bin built with `zig/zig c++ -std=c++20 -O2 kit/kyouen_dfpn_root.cpp -o kit/host_bin`
- k18 calibration byte-exact: stdout 04975a19, csv 40a6aa78,
  nodes 2,794,769, wall_s 5.

Chain reconstruction: build_chain.py rebuilt the full published chain from
the k16 head a0aeb868 plus the published merged caches k17..k20
(5d4106a5 / 0efa02ca / eb147098 / a6dfdd15) plus the k21..k129 rows, and
reproduced all 60 published chain-end pins exactly, with the k129 chain-end
pin b77f554470acaee9... byte-exact (7,037 rows). Serialization convention
unchanged: 29th-host `:2` rows (k103, k104, k105, k107, k108, k110, k111)
enter the chain with hi=0; k122..k129 enter with actual hi. Noted during
reconstruction: published chain k75 node count is 5,800,791 (an older
knowledge note said 5,807,791, a typo), and k77 chain pin is a22c2b47
(an older knowledge note said a22b2b47, a typo).

## Measurements k130..k134 (class-13342 frontier, scratch rows)

All rows are closure class 13342, s5, lo=1152921505680588832, one row per
measurement (`target,0,5,lo,hi,legal,0,0,0,0,0`), budget 15,000,000,
4 passes, all node-exact 4/4, gate and third-party tool agree on verdict.

Invocation (gate): `./host_bin --n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=meas/input/kNNN.input.csv --exact-replay-budget=15000000`
Invocation (third): `node third_impl.js --row=kNNN --stones=5 --legal=N
--lo=1152921505680588832 --hi=<hi> --cap=400000000 --wallcap=260
--memo-power=22`

| row | target | hi suffix | legal | verdict | gate nodes | third pair nodes | third expanded | ttOverwrites |
|-----|--------|-----------|-------|---------|-----------|------------------|----------------|--------------|
| k130 | s5 460207 | :16386 | 100 | LOSS(2) | 6,660,868 | 7,844,555 | 4,158,712 | 3,650,630 |
| k131 | s5 460208 | :8194 | 100 | LOSS(2) | 10,543,382 | 12,405,007 | 6,516,158 | 8,210,703 |
| k132 | s5 460209 | :18 | 88 | LOSS(2) | 9,008,106 | 10,449,748 | 5,738,765 | 6,255,445 |
| k133 | s5 460210 | :67108866 | 92 | WIN(1) | 6,337,187 | 7,454,927 | 4,162,499 | 3,261,483 |
| k134 | s5 460211 | :33554434 | 89 | LOSS(2) | 8,570,057 | 9,974,256 | 5,388,047 | 5,779,952 |

Raw and input provenance (sha256 prefixes): inputs c51e7312, 422d97fe,
03184a94, 09b1b5f6, d514cd15; gate raw outputs p1..p4: k130 88632fab /
78b3337b / 78b3337b / 88632fab, k131 46e3fcc3 / 46e3fcc3 / 172e1581 /
172e1581, k132 82b759a4 / 883657b0 / bb33f44f / 883657b0, k133 2bf8413b
(x4 identical), k134 32dc3332 (x4 identical). Node counts are 4/4
node-exact in every case; where raw outputs differ across passes only the
output ordering differs (k133/k134 replay is fully order-deterministic).

One third-party-tool call returned a sandbox-side "result kept outside
summary" wrapper on first use; the call was re-run locally to recover raw
output shas, so the sha table above is complete.

## Hypothetical chain-end pins k130..k134

Adopting the same append+sort convention as build_chain.py (actual-hi
serialization, (lo,hi) sort over all rows after each append):

- k130-end: edc1c23b (7,038 rows)
- k131-end: 42e71d66 (7,039 rows)
- k132-end: 029513f2 (7,040 rows)
- k133-end: fc9bac4b (7,041 rows)
- k134-end: faaf2a81de61e16c98a610913ba01267cf5804e455a50f91b3588b6f36dd9569
  (7,042 rows)

These are hypothetical pins over the scratch cache only; no closure-class
row was adopted into any published cache or verdict in this session, and
the 3p-pass / five-planning-input adoption procedure was not run for
k130..k134.

## k134-end refresh (hypothetical, cross-checked against 32nd host)

Refresh script: 3-region clone of the published k22 premeasure refresh
script (clone sha e55d867a; script layout identical, ROOT pointed at the
session workspace). All five planning inputs matched published pins:
graph 54f9c364, update8 b658290a, board independent.py 954d3a10, policy
78655e94, quarantine 81d23160.

Cross-check: running the same refresh over the k129-end chain cache
reproduced the 32nd host published outputs byte-exact: closure 2706987c,
per-root 67459e7b, worklist 68b3ae92 (64,089 data rows). Only the summary
differs in host-relative paths, as with prior hosts.

k134-end refresh (two runs, byte-identical outputs): closure ee5b7f50,
per-root 90bccbe6, worklist e2759c71 (64,083 data rows), summary b153134c.

Census (k129-end -> k134-end):

- unknown 34,184 -> 34,182; excluded_now 336 -> 338
  (the k133 WIN flips the ownership of 2 closure classes; the row itself
  is a scratch and no class was adopted)
- free 39 and excluded 390 unchanged
- class 13342 rank-1 unknown_now: 8 -> 3
- joint greedy 41,057 -> 41,049
- update8: resolved 383, remaining_now 31,179, groups_free_now 131 (unchanged)
- worklist 64,089 -> 64,083
- gbo_nonfree 2,066

Next candidates (head of the k134-end worklist, all class 13342,
unknown_now 3 after this session):

- k135 = s5 460212 `1152921505680588832:16777218` legal 100
- k136 = s5 460213 `:68719476738` legal 94
- k137 = s5 460214 `:34359738370` legal 100

(the row after those belongs to class 30118.)

## Claim status

- 11x11 from the empty board remains UNKNOWN. No result in this session
  changes the win/loss status of any closure class.
- 19 roots; two-stone root {60,27}; third move {100,108}; all closure
  classes remain UNKNOWN.
- No verdict was consumed. All five rows k130..k134 are scratch rows held
  outside any published cache; the k133 WIN(1) in particular is a scratch
  measurement and its owner-class adoption is a separate decision for a
  future session.
- Nodes and wall-clock are bookkeeping attributes of the scratch rows; no
  solved count, pn/dn value, or distance should be read off them.

## Reproducibility

Everything above is reproducible from the published repo plus raw gate
inputs: rebuild host_bin from the pinned sources, run the k18 calibration,
rebuild the chain with build_chain.py from the k16 head plus published
merged caches k17..k20 plus k21..k129 rows, replay each row's input csv
with the exact-replay invocation, and run the refresh with the pinned
planning inputs. All pins listed above are the exact values used.
