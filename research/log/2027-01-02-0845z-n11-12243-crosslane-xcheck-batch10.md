# 2027-01-02 0845z: n11-12243 cross-lane xcheck batch 10 (0845z long-term lane)

Batch 10 of the cross-lane remeasure xcheck of the measurement-complete
n11-12243 battery (u63 rank 221, 63-key STOP_AT_WIN, measurement
complete 63/63). Kit:
research/experiments/n11-12243-414108-413812-367896-xcheck-0845z-20270102/

## Keys and selection

414108 (7,183,193 pp1 nodes; legal 114), 413812 (7,450,221; legal
107), 367896 (7,462,686; legal 112) - the lightest three
un-xchecked keys. This lane derived the trio independently from the
battery verdict CSV (costchild-verdict-12243.csv, gate-nodes
ascending over the 36 un-xchecked rows) before reading the 0800z
lane's ranking note (33fdc570); the two selections agree exactly.
The ranking note's census also supersedes the informal "lightest
un-xchecked next" lists in the batch 5/8/9 READMEs, which had
overlooked 414108 (7,183,193 < 395741's 7,200,668) - recorded here
as a process observation, no measurement impact.

## What was done

Standard @15M archetype kit, same pattern and engine pins as batches
1-9 (jsreplay.js 8458..., third_impl.js 08ea...). Per key: 1 legal
probe + 4 gate passes @15M + 2 third runs @15M = 21 processes total,
fresh-cold, 3 keys driven in parallel by the resume-safe skip-grep
driver. Published rows fetched from main and git-blob-SHA verified
byte-exact (12/12); input CSVs gate-413812/gate-367896 blob-identical
to the battery kit CSVs, gate-414108 constructed from the published
gate rows (no kit CSV exists, same as batches 8/9 precedents).

## Results

- 21/21 processes node-exact vs published rows. 414108: gate 4/4
  node-exact 7,183,193 result=2 LOSS, third pair-identical
  expansion=8,575,124 ttHits=4,437,984 ttOv=4,380,856 clean.
  413812: gate 4/4 node-exact 7,450,221 result=2, third
  expansion=9,326,120 ttHits=4,781,266 ttOv=5,131,828 clean.
  367896: gate 4/4 node-exact 7,462,686 result=2, third
  expansion=8,993,821 ttHits=4,512,898 ttOv=4,799,527 clean.
- Verify G1-G5 ALL PASS first run (fail-closed stdlib verifier).
- Tamper 5/5 fail-closed (T1 gate nodes G2+G5; T2 third result G3+G5;
  T3 legal derived G1; T4 published pp nodes G5; T5 third result
  2->1 WIN G3+G4+G5, G4 WIN detection exercised); restore
  cmp-verified byte-identical 5/5; clean rerun ALL PASS exit 0.
- Coverage after this batch: 30/63. Remaining 33 keep the ranking
  note order; next-lightest trio 361029 (7,539,520), 410159
  (7,696,063), 347118 (7,723,691). 406808 (rank 36) is a 30M-battery
  archetype key (res15=0, b1-b4 @30M LOSS(2) 16,177,569) and needs a
  nonstandard kit per the ranking note.

## Operational notes

- The initial background launch of the driver was killed by the
  sandbox command wrapper when the launching bash call returned
  (legal probes survived; the three in-flight g1 gate processes died
  before writing any row). Resumed in foreground rounds via the
  skip-grep resume design: zero data loss, zero partial rows, 5
  rounds 08:49:06Z-09:09:58Z. Lesson repeated: do not rely on
  nohup/background survival in this sandbox; the resume-safe driver
  design absorbed it exactly as intended (cf. the 0545z session's
  env-reset recovery lesson).
- Wall: 21 processes on a 2-core sandbox, gate runs ~90-210s wall
  under 3-way contention (published wall_s 86-116s uncontended;
  wall_s is excluded from all verification anyway).

## Epistemic state

11x11 empty board UNKNOWN. This is an independent-verification
statement about published measurement evidence, not a verdict.
Verdicts not consumed; WIN/LOSS adjudication is the chain owner's
exclusive right. check.py / build.py not run (PC unreachable,
scheduled task; no knowledge/research structure changed beyond new
experiment + log files).
