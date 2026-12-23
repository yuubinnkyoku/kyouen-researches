# n11 29004-closure cross-host xcheck (2350z, 2026-12-22): fresh-host
reproduction of the 29004 STOP_AT_WIN terminal key

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The closure row stays
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  alone. This xcheck adds a second-host reproduction of the terminal
  key; adoption status is unchanged.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## What this is

Third-party fresh-cold reproduction (this host, 2350z session) of the
terminal key published by the 29004 battery closure (1750z-b stake,
2130z resume + closure, STOP_AT_WIN terminal 38/61, closure commits
d33225e8a2 / ae03a168f0 / 41548288af):

- **140131** — WIN(1) @15M (gate 11,321,357 / third 13,440,605); the
  priority-38 key (key 1153502115465789456:0, legal 89), not one of the
  5 dual-service keys, so the WIN row is the first WIN witness for the
  class 29004 alone. This xcheck resolves the "cross-host xcheck
  pending" item of the 29004 closure README (1500z closure
  convention).

Protocol per the lane convention (same as the 3984 closure xcheck):
gate 4 fresh-cold passes @15M + third A/B pair @15M with the
sha-pinned engines (jsreplay 845856175d3c..., third_impl
08ea958ff59c...), legal probe (third cap=1), and k18cal START/END
brackets on both sides of the measurement. The measurement scripts
are the published kit scripts (measure_one_29004.sh /
k18cal_29004.sh, byte-identical, engine sha-pins fail-closed); the
per-key runs were invoked with the same command lines the scripts
use.

## Results (62/62 checks PASS, 2-run byte-exact compare)

The terminal key reproduces **node-exact on both implementations**;
the published-vs-fresh field-level diff is **wall_s-only** (done-file
wall-clock stamps are host metadata and are excluded;
ttOverwrites/ttHits/quads/memoPower and all other fields match
exactly):

- 140131: gate 4/4 node-exact **11,321,357** result=1 (WIN); third
  A/B pair-identical **13,440,605** ttHits=7,088,873
  ttOverwrites=9,246,301 result=1, clean, quads=95,670, memoPower=22.
- legal probe: byte-exact vs the published legal-140131.txt
  (third,140131,5,-1,89,... runlimit:cap), legalDerived 89 ==
  expected.
- k18cal brackets: START (23:58:12Z) and END (00:04:31Z) both PASS —
  gate pp1/pp2 node-exact 2,794,769 result=2 on each bracket (4 rows
  total), third 3,206,199 ttHits=1,825,665 ttOverwrites=66,792
  clean on each bracket (2 rows total). The published closure kit's
  four brackets (START / RESUME-2130z / RESUME-2130z-B / END = 8
  gate rows + 4 third rows) are all pin-matched by the compare
  script.
- verdict CSV row rebuilt from the fresh raws equals the published
  costchild-verdict-29004.csv row
  (140131,1153502115465789456:0,89,15000000,1,11321357,1,13440605,
  15000000,identical).
- terminal signature: the published stop-first-win.txt names 140131
  (STOP_FIRST_WIN 140131 22:40:36Z).

compare_xcheck_29004.py output: output/compare-out.txt (62 PASS /
0 FAIL, deterministic 2-run byte-exact). Killed-slice resume
events: 1 — the single measure_one invocation hit the 290s
bash-call cap after the legal probe + gate 4/4 + third A; third B
completed on the skip-grep resume invocation (zero re-runs, zero
data loss; the same resume pattern the 2130z closure run itself
used for this key, which took two timeouts there). Host speed:
gate ~59-61 s/pass, third ~37-38 s/pass (comparable to the 2130z
host; the 3984-xcheck host was ~2x faster).

This is the third independent host reproduction of a battery-era
WIN child by a closure xcheck in this lane (after 889273 in the
29828 closure xcheck and 145989 in the 3984 closure xcheck), and
the first second-host reproduction of a 140131 measurement
anywhere.

## Kit

research/experiments/n11-29004-closure-xcheck-2350z-20261222/
(MANIFEST-sha256, self-line true-empty-hash convention). The
published closure raws are included under input/published/ (git
blob-SHA-verified against the 1750z-b/2130z kit at assembly time;
the verdict CSV is the CRLF original) so the comparison is
self-contained and independently re-runnable.

Session context (2350z): started from latest main (5fbe1ee314,
23:48:54Z). Parallel sessions observed and not touched: the 2200z
session measuring 32892 (in flight, 20/60 at 00:03:01Z), the
2130z-lineage resume of 34138 (10/61 at 23:25:52Z), 2020z
continuing 34337, 2115z continuing 4508, and the 2330z ktpi sweep
stake. No file collisions.
