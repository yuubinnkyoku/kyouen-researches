# n11 third-party raw audit (1335z, 2026-12-28)

Independent re-parse of the two most recent terminal closures on
main at session start, with a fresh parser (audit_indep.py, no kit
code reused):

- n11-33779 closure 3246dd0b (STOP_AT_WIN terminal 51/62, WIN
  child 954144)
- n11-32518 terminal closure 4fce75ee (full-LOSS 62/62)

Inputs fetched from main at a15da43a: costchild-verdict CSVs,
raw-gate-passes.txt, raw-third.txt, stop-first-win.txt, kit keys
files, and (for 33779) the six per-key gate files the merged gate
file turned out to be missing.

## Results (audit-results.json, 566 checks, 0 fails)

- 33779: 51/51 verdict rows verified. 45 keys verified from the
  merged raw-gate-passes.txt; 6 keys (954139 954140 954141
  954142 954143 954144) verified from their published per-key
  gate-*.txt files (merged-file fallback, recorded per key).
  WIN child 954144: gate pp1-pp4 node-exact 6,326,681 result=1
  4/4, third A/B pair-identical result=1 nodes=7,493,352, verdict
  CSV concordant, stop-first-win.txt names 954144 - two-impl
  concordance independently re-verified. 954139 third-escalation
  (15M A/B INDET runlimit:cap -> A30/B30 @30M pair-identical
  result=2) accepted per the 218829/660015/185861 precedent.
- 32518: 62/62 verdict rows verified from the merged files, all
  LOSS(2), 0 WIN rows anywhere, all gate rows node-exact 4/4,
  third pairs identical, verdict CSV concordant. Full-LOSS
  terminal independently confirmed.

## Finding: 33779 merged raw-gate-passes.txt truncated

The published raw-gate-passes.txt is 63,984 bytes / 180 replay
rows and ends mid-954143 (dangling pp1 comment header), while the
closure commit 3246dd0b states "merge 204 gate ... rows". The
last 6 done keys in priority order (954143 954142 954141 954139
954144 954140), including the WIN child, are absent from the
merged file; their per-key gate files are published and complete
the evidence (verified here). raw-third.txt is complete (104
rows). Concatenation integrity spot-check: gate-903630.txt is
embedded verbatim in the merged file.

Corrigendum published in the same session: the merged file
rebuilt as the pure concatenation of the published 45-key prefix
and the six published per-key gate files in kit priority order
(72,617 bytes, 204 replay rows), matching the closure commit's
row count. No per-key file was modified; the verdict CSV and all
other closure artifacts are unchanged.

11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.
