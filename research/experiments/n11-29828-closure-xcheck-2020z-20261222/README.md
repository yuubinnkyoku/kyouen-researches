# n11 29828-closure cross-host xcheck (2020z, 2026-12-22): fresh-host
reproduction of the 29828 STOP_AT_WIN closure keys

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The closure rows stay
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  alone. This xcheck adds a second-host reproduction; adoption status
  is unchanged.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## What this is

Third-party fresh-cold reproduction (this host, 2020z session) of the
three closure keys published by the 29828 battery closure (1830z,
STOP_AT_WIN terminal 3/61, commits 2ff855bc07 / 5244464959):

- **886604** â LOSS(2) @15M (gate 2,916,921 / third 3,330,528)
- **889273** â WIN(1) @15M (gate 5,755,517 / third 6,789,250);
  dual-service 29828+34796, WIN witness for the rank-53 class 34796
  as well â the second independent host reproduction of a WIN child
  in this lane (after the 1830z winchildren xcheck c31e68ae40)
- **889588** â LOSS(2) @15M (gate 3,794,437 / third 4,368,389);
  post-stop in-flight completion, launched 18:39:01Z before the
  18:42:38Z marker per the 16246 convention

Protocol per the lane convention (same as the 1830z winchildren
xcheck): gate 4 fresh-cold passes @15M + third A/B pair @15M with the
sha-pinned engines (jsreplay 845856175d3c..., third_impl
08ea958ff59c...), STOP_AT_WIN disabled (all three keys measured
regardless). The measurement script is the published
measure_one_29828.sh from the 29828 kit (byte-identical, engine
sha-pins fail-closed).

## Results (67/67 checks PASS, 2-run byte-exact compare)

All three closure keys reproduce **node-exact on both
implementations**; the published-vs-fresh field-level diff is
**wall_s-only** (done-file timestamps are host wall-clock metadata
and are excluded; ttOverwrites, quads, memoPower and all other fields
match exactly):

- 886604: gate 4/4 node-exact **2,916,921** result=2; third A/B
  pair-identical **3,330,528** ttOverwrites=83,363 result=2.
- 889273: gate 4/4 node-exact **5,755,517** result=1; third A/B
  pair-identical **6,789,250** ttOverwrites=2,598,278 result=1.
- 889588: gate 4/4 node-exact **3,794,437** result=2; third A/B
  pair-identical **4,368,389** ttOverwrites match result=2.

compare_xcheck_29828.py output: output/compare-out.txt (67 PASS /
0 FAIL, deterministic 2-run byte-exact). One killed-slice resume
event is disclosed: the 889588 measurement was cut by a 300s
bash-call timeout mid-run and resumed with the skip-grep convention
(zero re-runs, zero data loss); slice logs were not retained on
this host, so the gate/third/legal/done raws are the complete
record.

## Kit

research/experiments/n11-29828-closure-xcheck-2020z-20261222/
(MANIFEST-sha256, self-line true-empty-hash convention). The
published closure raws are included under input/published/ so the
comparison is self-contained and independently re-runnable.
