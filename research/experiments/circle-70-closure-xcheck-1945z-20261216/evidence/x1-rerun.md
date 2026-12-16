# X1 — published verifier rerun (3 runs, 19:42Z)

python3 scripts/circle70_closure.py output/log.json  (scratch copy of the kit)

run1 rc=0, run2 rc=0, run3 rc=0. stderr 0B x3.
stdout: all three runs byte-identical to published output/stdout.txt
( PASS CHK-CONSTS / CHK-ENUM70-CYCLIC-ALLZERO / CHK-K4-STRUCTURE /
  CHK-CONTROL-POS-N4M8 / CHK-CONTROL-NEG / CHK-MUT,
  allPass=True checks=6, CONCLUSION: maxCircle(70) < 70 )
-> output/x1-rerun-stdout.txt

log.json: each run content-identical to published output/log.json modulo
meta.generated (published kit documents the same: "3 回実行で byte-identical・
差分は generated のみ"). allPass=true checks=6 in all runs.
