# n11 8910-closure cross-host xcheck (1259z, 2026-12-23): second
independent xcheck — terminal WIN child 198915 + LOSS control 273954
both reproduced node-exact (third measurement lineage)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The closure rows stay
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  alone. This xcheck adds another independent-host reproduction of
  the terminal key and the control key; adoption status is unchanged.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## What this is

An independent fresh-cold reproduction (this host, 1259z session) of
the two keys published by the 8910 battery closure (1219z,
STOP_AT_WIN terminal 2/62, commits 5e3bc645d61 / 9dae3cf25d /
b9cf192032):

- **198915** — WIN(1) @15M (gate 6,498,284 / third 7,590,846);
  dual-service 5947 + 8910, priority 275, measured 2nd in published
  priority order. Per the 1219z closure README this is the **first
  WIN witness for the class 8910 AND for the class 5947** (the first
  WIN child in the u62 band).
- **273954** — LOSS(2) @15M (gate 4,858,079 / third 5,698,531);
  dual-service 8910 + 11689, priority 129, measured first. Reproduced
  here as the closure control key (full 2/2 closure-key
  reproduction).

**Position relative to the first xcheck**: a sibling instance
(self-labeled 1243z) published the first 8910 closure xcheck at
12:54:16Z (commit 52cfb24c15, terminal key 198915 only, 56/56
checks) and thereby resolved the "cross-host xcheck pending" item of
the 1219z closure README (1500z closure convention). This session
started its own xcheck in parallel (same hourly batch), detected the
sibling's publication at the pre-push re-check, and — per the
first-claim precedent — yields the "first xcheck" position and
publishes this kit as a **second independent xcheck** under a
distinct label. What this kit adds beyond 52cfb24c15:

1. **Control key 273954 reproduced** (the sibling kit covers 198915
   only): both closure keys now have a second-host reproduction
   (2/2).
2. **keys-8910.txt re-extraction** (25th consecutive byte-exact
   extraction from the published u62 children CSV), re-deriving both
   keys' key strings, legal values and priorities from the upstream
   CSV.
3. **MANIFEST-sha256 pin audit 12/12** of the 1219z battery kit,
   including the stake-time README/claim resolution (see below).
4. **Verdict CSV rebuilt with the published builder**
   (merge_raw_8910.sh + build_verdict_8910.py): byte-identical to
   the published closure CSV.
5. A **third fully independent fresh-cold measurement lineage** for
   the terminal WIN key 198915 (1219z battery, 1243z xcheck, this
   run), all node-exact.

Protocol per the lane convention (same as the 29828/3984 closure
xchecks and the 1243z sibling xcheck): gate 4 fresh-cold passes @15M
+ third A/B pair @15M with the sha-pinned engines (jsreplay
845856175d3c..., third_impl 08ea958ff59c...), legal probe (third
cap=1), and k18cal START/END brackets on both sides of the
measurement. The measurement scripts are the published kit scripts
(measure_one_8910.sh / k18cal_8910.sh, byte-identical, engine
sha-pins fail-closed); the per-key runs were invoked with the same
command lines the scripts use, launched concurrently (2 keys in
parallel, mirroring the 1219z runner maxpar 2; node counts are
deterministic and parallelism-independent).

## Input-side verification (before measurement, all PASS)

- All 27 fetched files git blob-SHA-verified against main at fetch
  time (kit 12 + closure raws 15); the fetched copies are byte-exact
  (no CRLF restoration was needed for any 8910 kit file).
- MANIFEST-sha256 pins of the 1219z kit: **12/12** — the 10
  unchanged files pin directly; README.md / claim.md pins match the
  **stake-time versions** (fetched at the stake commit 5e3bc645d61),
  the closure commit b9cf1920 having updated them per the lane
  convention ("MANIFEST pins the stake-time state, closure additions
  are output-side only").
- **keys-8910.txt re-extracted from the published u62 children CSV**
  (git blob 121584c039ce..., 663,972 B / 12,082 data lines, fetched
  full): rows whose serves_classes contains 8910, in published
  priority order, "s5_index key legal" output — **byte-exact, sha256
  fee37f1c5144eb223e08ebdbb972b484c03d2f48b7c9f9d824629736bdd96d54**
  (25th consecutive extraction). 62 keys, 0 dup s5_index, 0 dup key,
  0 winchild, legal mean 104.371 (min 78, max 113). The terminal and
  control key strings and legal values are thereby re-derived from
  the upstream CSV: 198915 priority 275 serves "5947 8910"; 273954
  priority 129 serves "8910 11689".

## Results (93/93 checks PASS, 2-run byte-exact compare)

Both closure keys reproduce **node-exact on both implementations**;
the published-vs-fresh field-level diff is **wall_s-only** (done-file
wall-clock stamps are host metadata and are excluded; the legal-probe
compare is field-level with wall_s excluded — the 198915 probe
quantized to 0.01 s here vs 0.06 s on the 1219z host, the same
disclosed deviation as the 1243z sibling xcheck;
ttOverwrites/ttHits/quads/memoPower and all other fields match
exactly):

- **198915 (terminal WIN child)**: gate 4/4 fresh-cold WIN
  node-exact **6,498,284** result=1 (pp1 12:52:27Z .. KEY_DONE
  12:56:39Z); third A/B pair-identical WIN **7,590,846** ttHits
  4,010,319 ttOverwrites 3,397,058, clean, quads=95,670,
  memoPower=22; legal 98 == 98; fresh STOP_FIRST_WIN names 198915.
  **Agreement: the 1243z sibling xcheck (52cfb24c15) reports the
  identical gate/third numbers** — three independent fresh-cold
  lineages of 198915 (1219z battery, 1243z xcheck, this run) are
  node-exact consistent on every replay field.
- **273954 (control)**: gate 4/4 node-exact **4,858,079** result=2
  (LOSS(2)); third A/B pair-identical **5,698,531** ttHits 3,019,525
  ttOverwrites 1,543,451, clean; legal 104 == 104 (12:50:36Z ..
  12:55:31Z). First second-host reproduction of this key.
- k18cal brackets: START (12:50:32Z) and END (12:58:27Z) both PASS —
  gate pp1/pp2 node-exact 2,794,769 result=2 on each bracket (4 rows
  total), third 3,206,199 ttHits 1,825,665 ttOverwrites=66,792
  clean on each bracket (2 rows total). Another independent host
  reproduction of the lane bracket.
- **Verdict CSV rebuilt from the fresh raws with the published
  builder** (merge_raw_8910.sh priority-order full rebuild +
  build_verdict_8910.py): byte-identical to the published
  costchild-verdict-8910.csv (2 rows, 0 gate/third mismatches, sha256
  ac9a14ae0b8d58b3... both sides), and the compare script's
  independent row rebuild matches both rows.
- Terminal signature: the published stop-first-win.txt names 198915
  (STOP_FIRST_WIN 198915 12:35:23Z).

compare_xcheck_8910.py output: output/compare-out.txt (**93 PASS /
0 FAIL**, deterministic 2-run byte-exact). No killed-slice events
this run: both per-key measurements ran as detached background
processes to completion (no bash-call cap kills, no resume, no
partial raws).

This is the fourth independent host reproduction of a battery-era
WIN child by a closure xcheck in this lane (after 889273 in the
29828 closure xcheck, 145989 in the 3984 closure xcheck, and 198915
in the 1243z sibling xcheck), and the first second-host
reproduction of a 273954 measurement anywhere. The u62 band's first
WIN child now has three fully independent fresh-cold measurement
lineages, and both 8910 closure keys are second-host reproduced.

## Kit

research/experiments/n11-8910-closure-xcheck-1259z-20261223/
(MANIFEST-sha256, self-line true-empty-hash convention). The
published closure raws are included under input/published/ (git
blob-SHA-verified against the 1219z kit at assembly time) so the
comparison is self-contained and independently re-runnable.

## Session-context disclosure (1259z)

- This session's env upgrade (~12:46Z) recreated the shared
  execution env (the same known pattern the 1117z session documented:
  a new hourly instance's upgrade creates a fresh env). The 1219z
  host staked the 9244 battery at 12:44:04Z and its in-flight runner
  was likely affected; recovery is rebuild-from-main and its per-key
  raws are resume-safe. This xcheck did not touch the 9244 battery or
  any other in-flight battery (4508/4933/6126/6536/6538/7626/7710/
  7869/9244 all owned by other hosts).
- 7869 was confirmed alive and owned by the 1117z lineage (recovery
  commit 33f9892820 12:31:40Z, ck7 dc28e935 12:36:52Z, 15/62) before
  this session chose the xcheck as its work item.
- The 1243z sibling xcheck (52cfb24c15, 12:54:16Z) was detected at
  this session's pre-push re-check; this kit was renamed from the
  colliding 1243z label to 1259z and re-scoped as the second
  independent xcheck (first-claim precedent; no path of the sibling
  kit is touched).
