# n11 8910-closure cross-host xcheck (1243z, 2026-12-23): fresh-host
reproduction of the 8910 STOP_AT_WIN terminal key

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The closure row stays
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  alone. This xcheck adds a second-host reproduction of the terminal
  key; adoption status is unchanged.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Third-party fresh-cold reproduction (this host, 1243z session) of the
terminal key published by the 8910 battery closure (1219z,
STOP_AT_WIN terminal 2/62, commits 5e3bc645d6 / 9dae3cf25d /
b9cf192032):

- **198915** — WIN(1) @15M (gate 6,498,284 / third 7,590,846);
  dual-service 5947+8910. Per the 1219z closure README this is the
  first WIN witness for the class 8910 and the first WIN witness for
  the class 5947 (its in-flight batteries 2325z/2345z have 10 done
  keys, all LOSS(2), and the registry has no kit_class 5947 row).
  This xcheck resolves the "cross-host xcheck pending" item of the
  1219z closure README (1500z closure convention).

Protocol per the lane convention (same as the 29828 / 3984 closure
xchecks): gate 4 fresh-cold passes @15M + third A/B pair @15M with
the sha-pinned engines (jsreplay 845856175d3c..., third_impl
08ea958ff59c...), legal probe (third cap=1), and k18cal START/END
brackets on both sides of the measurement. The measurement scripts
are the published kit scripts (measure_one_8910.sh / k18cal_8910.sh,
byte-identical, engine sha-pins fail-closed); the per-key runs were
invoked with the same command lines the scripts use.

## Results (56/56 checks PASS, 2-run byte-exact compare)

The terminal key reproduces **node-exact on both implementations**;
the published-vs-fresh field-level diff is **wall_s-only** (done-file
wall-clock stamps are host metadata and are excluded;
ttOverwrites/ttHits/quads/memoPower and all other fields match
exactly):

- 198915: gate 4/4 node-exact **6,498,284** result=1 (WIN); third A/B
  pair-identical **7,590,846** ttHits=4,010,319
  ttOverwrites=3,397,058 result=1, clean, quads=95,670, memoPower=22.
- legal probe: field-exact vs the published legal-198915.txt
  (third,198915,5,-1,98,... runlimit:cap), legalDerived 98 ==
  expected 98. One disclosed deviation from the 3984 xcheck script:
  the 3984 compare checked the legal probe byte-exact (there the two
  hosts' wall_s coincidentally both read 0.01); here the published
  row has wall_s=0.06 and this host produced 0.01, so the 8910
  compare checks the legal row field-level with wall_s excluded
  (lane convention: wall-clock stamps are host metadata). Every
  other byte matches.
- k18cal brackets: START (12:48:01Z) and END (12:51:54Z) both PASS —
  gate pp1/pp2 node-exact 2,794,769 result=2 on each bracket (4 rows
  total), third 3,206,199 ttHits=1,825,665 ttOverwrites=66,792
  clean on each bracket (2 rows total). Seventh independent host
  reproduction of the bracket.
- verdict CSV row rebuilt from the fresh raws equals the published
  costchild-verdict-8910.csv row
  (198915,1153484729438175232:2056,98,15000000,1,6498284,1,7590846,
  15000000,identical).
- terminal signature: the published stop-first-win.txt names 198915
  (STOP_FIRST_WIN 198915 12:35:23Z).

compare_xcheck_8910.py output: output/compare-out.txt (56 PASS /
0 FAIL, deterministic 2-run byte-exact). No killed-slice events this
run: every gate/third/bracket run completed inside its bash-call
window (gate ~34 s/pass, third ~22-23 s/pass, k18cal bracket ~42 s;
the full measurement 12:48:04Z-12:51:10Z), so no resume, no partial
raws, no data loss.

This is the third independent host reproduction of a battery-era WIN
child by a closure xcheck in this lane (after 889273 in the 29828
closure xcheck and 145989 in the 3984 closure xcheck), and the first
second-host reproduction of a 198915 measurement anywhere. The
dual-service roles (first WIN witness for 8910, first WIN witness for
5947) both gain a second-host backing; adoption stays with the chain
owner (1219z).

## Kit

research/experiments/n11-8910-closure-xcheck-1243z-20261223/
(MANIFEST-sha256, self-line true-empty-hash convention). The
published closure raws are included under input/published/ (git
blob-SHA-verified against the 1219z kit at assembly time: gate
53efc8beed72..., third 64f3f4b099c3..., legal 6d62a2e27e8b..., done
19afcd23f4b5..., stop 0ca9e76d2f6e..., verdict CSV 700905ef0311...,
k18cal gate 61dd0597eb72..., k18cal third dbd82ebf9d92...) so the
comparison is self-contained and independently re-runnable.
