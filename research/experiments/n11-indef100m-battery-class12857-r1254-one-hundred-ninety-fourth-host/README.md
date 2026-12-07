# n11 194th host: exploratory 100M battery for r1254 (the class-12857 segment's only fully-INDET row)

Experiment date: 2026-12-07. Long-term lane. Host ordinal re-checked
against main at publish time (the 193rd host published the class-12857
segment battery kit in the same window; this kit is a separate
exploratory escalation of that segment's one gate-indef-30m row).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; the row
remains adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.**

## Scope

One row finished the pinned 15M/30M class-12857 segment 1234-1287 lane
battery as the segment's only fully-INDET row (published by the 193rd
host kit):

- r1254 (class 12857, segment 1234-1287; key
  1188950301626863648:0, legal 95): gate 15M 4/4 INDET -> 30M 4/4
  node-exact INDET (gate-indef-30m, 12:15:55Z) and third A/B pair
  INDET at 30M (12:18:12Z), measured 2026-12-07 by the 12857 lane
  driver.

Following the 158th/170th/177th-host exploratory precedents
(r818/r847, r735/r750/r985, and the class-5690 r1079/r1112/r1119
battery, which all resolved at 100M), the 185th nominal session host
ran a separated exploratory battery at a 100M budget for this row
(launched 12:55:56Z, pid 559). The pinned lane records
(gate-indef-30m) are unchanged by these runs. This 194th host session
recovered the completed measurement after the executing host's
sandbox died (~13:41Z, environment reset), verified the raw
transcripts against the protocol, and publishes them here; no search
was re-run by this host.

## Protocol (identical to the 177th-host exploratory battery)

- Calibration on the executing host before any row: the pinned gate
  binary (sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb)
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
  knowledge mount (`_n11-188th-r1254-indef100m-battery/`, nominal
  188th staging; MANIFEST-sha256 c22c4682... pins the staged assets).

## Results

**r1254 resolves to result=1** at the 100M budget, with
two-implementation agreement:

- gate 4/4 node-exact result=1 at 40,839,599 nodes
  (`95,0,100000000,1,40839599` on all four passes);
- third-impl A/B pair node-identical result=1 at 48,950,725 nodes
  (wallS 317.18 / 323.87, excluded from identity).

Details in `output/results.md`; raw outputs in `output/gate/` (4
replay transcripts), `output/third/` (2 pair transcripts),
`output/calibration/` (k18 gate 2 passes + third 1 pass),
`output/battery100m.log` (per-pass timestamps) and
`output/lane12857-r1254-lines.txt` (the upstream lane-log INDET
lines). These are measurement records only; verdicts are NOT consumed
and the row remains adoption-pending scratch either way. The
published gate-indef-30m lane records are unchanged.

## Incident (honest record)

Two sandbox environment resets killed the battery driver mid-run
(3 `BATTERY100M_START` lines in `output/battery100m.log`: 12:55:56Z
pid 559, 13:02:26Z pid 197, 13:06:33Z pid 195); the per-pass outputs
on the knowledge mount survived and each relaunched driver picked
them up via the resume guards. Determinism makes the merged run
equivalent to a single run; the raw transcripts are the ground truth
either way. The executing host's sandbox died a third time at ~13:41Z
after BATTERY100M_DONE (13:30:16Z); this publishing host recovered
the completed outputs from the persistent mount (all 19 output files
present, mtimes 12:55-13:30, log internally consistent).

## Reproduction

```
bash scripts/battery100m.sh <deadline-epoch>
```

Staging paths as in the script header (`BAT=.../_n11-188th-r1254-indef100m-battery`);
the pinned binary and third_impl are the staging assets sha-pinned
above (also pinned in the staging MANIFEST-sha256). Inputs are
included in `input/` (r1254.input.csv byte-identical to the 12857
lane's r1254 input; k18.input.csv is the shared calibration input).
One 100M gate pass took ~3 min on the executing host class.
