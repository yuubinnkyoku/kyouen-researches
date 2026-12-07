# n11 177th host: exploratory 100M battery for the three gate-indef-30m rows (r1079, r1112, r1119)

Experiment date: 2026-12-07. Long-term lane, 177th host execution
(host ordinal re-checked against main at publish time; the 176th
host published closeout window structural audit 15 in the same
session).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; every row
remains adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.**

## Scope

Three rows finished the pinned 15M/30M class-5690 segment 1075-1127
battery as gate-indef-30m (4/4 node-exact INDET at the 30M runlimit,
both implementations; published by the 175th host kit 2):

- r1079 (class 5690, segment 1075-1127; key
  1189513251579232260:2, legal 95)
- r1112 (class 5690, segment 1075-1127; key
  1189513251579232256:18, legal 89)
- r1119 (class 5690, segment 1075-1127; key
  1188950301625810952:130, legal 95)

Following the 158th-host and 170th-host exploratory precedents
(r818/r847 and r735/r750/r985, which resolved at 100M), this session
ran a separated exploratory battery at a 100M budget for these three
rows. The pinned battery records (gate-indef-30m) are unchanged by
these runs.

## Protocol (identical to the 158th/170th-host exploratory protocol)

- Calibration on this host before any row: the pinned gate binary
  (sha256 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb)
  reproduces the k18 calibration exactly (replay fields 4-8 =
  `88,0,15000000,2,2794769`, 2 passes) and the pinned third
  implementation (sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998)
  reproduces `third,k18cal,5,88,88,2,3206199,1825665` (1 pass).
- Gate: 4 independent fresh-cold passes @100M budget
  (`--n=11 --memo=22 --only=5 --exact-order=count
  --exact-replay=<row input> --exact-replay-budget=100000000`),
  node-exact on replay fields 4-8 (legal,is_or,budget,result,nodes).
- Third: pinned third_impl.js A/B pair @100M cap, node-identical on
  fields 1-8,10- (wallS excluded).
- Resume-safe per pass / per side; raw outputs on the persistent
  lane mount.

## Results

All three gate-indef-30m rows resolve to **result=2** at the 100M
budget, with two-implementation agreement:

- **r1079 resolves to result=2**: gate 4/4 node-exact result=2 at
  38,396,204 nodes; third-impl A/B pair node-identical result=2 at
  45,704,905 nodes.
- **r1112 resolves to result=2**: gate 4/4 node-exact result=2 at
  31,866,257 nodes; third-impl A/B pair node-identical result=2 at
  38,062,933 nodes.
- **r1119 resolves to result=2**: gate 4/4 node-exact result=2 at
  34,012,801 nodes; third-impl A/B pair node-identical result=2 at
  40,873,188 nodes.

Details in `output/results.md`; raw outputs in `output/gate/` (12
replay transcripts), `output/third/` (6 pair transcripts),
`output/calibration/` (k18 gate 2 passes + third 1 pass),
`output/battery100m.log` (per-pass timestamps) and
`output/lane5690-exploratory-lines.txt` (the EXPLORATORY lines
appended to the lane log). These are measurement records only;
verdicts are NOT consumed and the rows remain adoption-pending
scratch either way. The published gate-indef-30m battery records
are unchanged.

## Incident (honest record)

An environment reset at ~10:0xZ killed the first driver after the
first 1-3 gate passes per row; the per-pass outputs on the lane
mount survived and the relaunched driver (10:12:52Z) picked them up
via the resume guards (SKIP lines in `output/battery100m.log`).
Determinism makes the merged run equivalent to a single run; the
raw transcripts are the ground truth either way.

## Reproduction

```
bash scripts/battery100m5690.sh
```

Lane paths as in the script header; the pinned binary and
third_impl are the lane assets sha-pinned above. One 100M gate pass
takes ~4-5 min on this host class (3 workers in parallel, as in the
170th-host battery).
