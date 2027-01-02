# 2027-01-02 0845z: n11-12243 cross-lane xcheck batch 11 (0845z long-term lane)

Batch 11 of the cross-lane remeasure xcheck of the measurement-complete
n11-12243 battery (u63 rank 221, 63-key STOP_AT_WIN, measurement
complete 63/63). Kit:
research/experiments/n11-12243-361029-410159-347118-xcheck-0845z-20270102/

## Keys and selection

361029 (7,539,520 pp1 nodes; legal 111), 410159 (7,696,063; legal
114), 347118 (7,723,691; legal 112) - the next three lightest
un-xchecked keys after batch 10, ranks 4-6 of the 0800z lane ranking
note's 36-key census (33fdc570). All three standard @15M archetype
(gate 4/4 resolve at 15M, third at 15M, no escalation, LOSS(2)).

## What was done

Standard @15M archetype kit, same pattern and engine pins as batches
1-10 (jsreplay.js 8458..., third_impl.js 08ea...). Per key: 1 legal
probe + 4 gate passes @15M + 2 third runs @15M = 21 processes total,
fresh-cold, 3 keys driven in parallel by the resume-safe skip-grep
driver in foreground `timeout 290` rounds. Published rows fetched
from main and git-blob-SHA verified byte-exact (12/12, done-361029
blob 52dd2c23..., gate-361029 blob 6ef41f4c...). Input CSVs:
gate-347118 blob-identical to the battery kit CSV (matched against
the GitHub API blob SHA 3cea6281...), gate-361029/gate-410159
constructed from the published gate rows (no kit CSV exists, same as
the batch 8/9/10 constructed-CSV precedents).

## Results

- 21/21 processes node-exact vs published rows. 361029: gate 4/4
  node-exact 7,539,520 result=2 LOSS, third pair-identical
  expansion=9,113,730 ttHits=4,550,839 ttOv=4,919,430 clean.
  410159: gate 4/4 node-exact 7,696,063 result=2, third
  expansion=9,186,045 ttHits=4,536,922 ttOv=4,991,754 clean.
  347118: gate 4/4 node-exact 7,723,691 result=2, third
  expansion=9,277,117 ttHits=4,534,386 ttOv=5,082,822 clean.
- Verify G1-G5 ALL PASS first run (fail-closed stdlib verifier,
  scripts/xcheck_verify_12243_3keys_b11.py; G5 published-vs-xcheck
  field-exact, tag and wall_s excluded).
- Tamper 5/5 fail-closed (T1 gate nodes 347118 G2+G5; T2 third
  expansion 347118 G3+G5; T3 legal derived 347118 G1; T4 published
  pp nodes 347118 G5; T5 third result 2->1 WIN G3+G4+G5, G4 WIN
  detection exercised); restore cmp-verified byte-identical 5/5;
  clean rerun ALL PASS exit 0.
- Coverage after this batch: 33/63. Remaining 30 keep the ranking
  note order; next-lightest trio 412723 (8,073,489), 398966
  (8,124,846), 411366 (8,147,404). 406808 (rank 36) remains the
  30M-battery archetype key needing a nonstandard kit.

## Operational notes

- Environment reset: the sandbox environment was reset once at
  ~09:30Z and the work directory was wiped. The first partial drive
  (legal probes + first gate rows) was lost; nothing had been
  published from it, so no record impact. The kit was rebuilt from
  main (published rows re-fetched and blob-SHA re-verified, input
  CSVs rebuilt / re-copied byte-identical) and the full 21-process
  drive was re-run from scratch. Every row in output/ comes from the
  post-reset re-drive; this is disclosed in the kit README and
  output/run-xcheck.log. Lesson repeated and recorded: keep all
  in-flight state reconstructible from main until published (cf. the
  0545z session's env-reset recovery lesson).
- 21/21 processes completed at 09:55:00Z. Gate files exactly 16
  lines (4 gates x 4 rows), third files exactly 2 rows, all
  newline-terminated.
- Wall: gate runs ~120-160s wall under 3-way contention on the
  2-core sandbox (wall_s excluded from all verification anyway).

## Epistemic state

11x11 empty board UNKNOWN. This is an independent-verification
statement about published measurement evidence, not a verdict.
Verdicts not consumed; WIN/LOSS adjudication is the chain owner's
exclusive right. check.py / build.py not run (PC unreachable,
scheduled task; no knowledge/research structure changed beyond new
experiment + log files).
