# n11 3984-closure cross-host xcheck (2130z, 2026-12-22): fresh-host
reproduction of the 3984 STOP_AT_WIN terminal key

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The closure row stays
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  alone. This xcheck adds a second-host reproduction of the terminal
  key; adoption status is unchanged.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## What this is

Third-party fresh-cold reproduction (this host, 2130z session) of the
terminal key published by the 3984 battery closure (2105z,
STOP_AT_WIN terminal 1/62, commits d124b62afb / d4cdb368c1 /
32e71b866b):

- **145989** — WIN(1) @15M (gate 4,251,242 / third 4,962,344);
  dual-service 3984+6439. Per the 2105z closure README this is the
  first WIN witness for the class 3984 and a second independent
  cross-battery WIN witness for the class 6439 (after its own 223358,
  n11-6439-battery-0600z-20261220). This xcheck resolves the
  "cross-host xcheck pending" item of the 2105z closure README
  (1500z closure convention).

Protocol per the lane convention (same as the 29828 closure xcheck):
gate 4 fresh-cold passes @15M + third A/B pair @15M with the
sha-pinned engines (jsreplay 845856175d3c..., third_impl
08ea958ff59c...), legal probe (third cap=1), and k18cal START/END
brackets on both sides of the measurement. The measurement scripts
are the published kit scripts (measure_one_3984.sh / k18cal_3984.sh,
byte-identical, engine sha-pins fail-closed); the per-key runs were
invoked with the same command lines the scripts use.

## Results (55/55 checks PASS, 2-run byte-exact compare)

The terminal key reproduces **node-exact on both implementations**;
the published-vs-fresh field-level diff is **wall_s-only** (done-file
wall-clock stamps are host metadata and are excluded;
ttOverwrites/ttHits/quads/memoPower and all other fields match
exactly):

- 145989: gate 4/4 node-exact **4,251,242** result=1 (WIN); third A/B
  pair-identical **4,962,344** ttHits=2,659,331
  ttOverwrites=894,027 result=1, clean, quads=95,670, memoPower=22.
- legal probe: byte-exact vs the published legal-145989.txt
  (third,145989,5,-1,90,... runlimit:cap), legalDerived 90 == expected.
- k18cal brackets: START (21:33:34Z) and END (21:37:05Z) both PASS —
  gate pp1/pp2 node-exact 2,794,769 result=2 on each bracket (4 rows
  total), third 3,206,199 ttHits=1,825,665 ttOverwrites=66,792
  clean on each bracket (2 rows total).
- verdict CSV row rebuilt from the fresh raws equals the published
  costchild-verdict-3984.csv row
  (145989,1153484454562367488:128,90,15000000,1,4251242,1,4962344,
  15000000,identical).
- terminal signature: the published stop-first-win.txt names 145989
  (STOP_FIRST_WIN 145989 21:10:07Z).

compare_xcheck_3984.py output: output/compare-out.txt (55 PASS /
0 FAIL, deterministic 2-run byte-exact). No killed-slice events this
run: every gate/third/bracket run completed inside its bash-call
window (this host is roughly 2x faster than the 2105z host; gate
~21 s/pass vs ~47-50 s, third ~15 s/pass vs ~33-35 s), so no
resume, no partial raws, no data loss.

This is the second independent host reproduction of a battery-era
WIN child by a 2020z-lineage closure xcheck in this lane (after
889273 in the 29828 closure xcheck), and the first second-host
reproduction of a 145989 measurement anywhere.

## Kit

research/experiments/n11-3984-closure-xcheck-2130z-20261222/
(MANIFEST-sha256, self-line true-empty-hash convention). The
published closure raws are included under input/published/ (git
blob-SHA-verified against the 2105z kit at assembly time; the
verdict CSV is the CRLF original) so the comparison is
self-contained and independently re-runnable.
