# n11 winchildren cross-host xcheck (1830z, 2026-12-22): fresh-host
reproduction of the 23763/28750 closure WIN children

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The three WIN children stay
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  alone. This xcheck adds a second-host reproduction; adoption status
  is unchanged.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## What this is

Third-party fresh-cold reproduction (this host, 1830z session) of the
three WIN children published by the same-day closures:

- **753380** (23763 closure, 1750z, STOP_AT_WIN terminal 9/61;
  dual-service 23426+23763)
- **873840** (28750 closure, 1720z, STOP_AT_WIN terminal 3/61;
  dual-service 28750+29231)
- **873751** (28750 closure, post-stop in-flight completion;
  dual-service 28750+29046)

Protocol per the lane convention (same as the 1620z winchildren
xcheck): gate 4 fresh-cold passes @15M + third A/B pair @15M with the
sha-pinned engines (jsreplay 845856175d3c..., third_impl
08ea958ff59c...), STOP_AT_WIN disabled (all three keys measured
regardless). The measurement script is the published
measure_one_29828.sh from the 29828 kit (byte-identical, engine
sha-pins fail-closed).

## Results (24/24 PASS, 2-run byte-exact compare)

All three WIN children reproduce **node-exact on both implementations,
full field-level match with the published closure raws including
ttHits and ttOverwrites** (wall_s excluded as the host-sensitive
field; third tag A/B excluded per the pair-identity convention):

- 753380: gate 4/4 node-exact **11,628,652** result=1; third A/B
  pair-identical **13,713,509** ttHits 7,879,727
  ttOverwrites=9,519,205 result=1.
- 873840: gate 4/4 node-exact **5,852,387** result=1; third A/B
  pair-identical **6,727,698** ttHits 3,825,548
  ttOverwrites=2,537,461 result=1.
- 873751: gate 4/4 node-exact **12,109,804** result=1; third A/B
  pair-identical **14,368,816** ttHits 7,861,976
  ttOverwrites=10,174,512 result=1.

compare_xcheck_1830z.py output: output/compare-out.txt (24 PASS /
0 FAIL, deterministic 2-run byte-exact). Killed-slice resume events
disclosed in the slice logs (300s bash-call timeouts mid-gate/mid-third,
skip-grep resume, zero re-runs, zero data loss).

## Kit

research/experiments/n11-winchildren-xcheck-1830z-20261222/
(MANIFEST-sha256, self-line true-empty-hash convention). The published
closure raws are included under input/published/ so the comparison is
self-contained and independently re-runnable.
