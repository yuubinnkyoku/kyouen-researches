# n11-14672 closure third-party xcheck (0630z long-term lane, 2026-12-31)

Independent re-verification of the published n11-14672 battery closure
(63/63 = 63 LOSS(2), WIN 0; closed by the 0105z lane, commit 57cf4953),
from published main raws only. Precedent: the 6526 closure xcheck
(n11-6526-closure-xcheck-0147z-20261231), which found publish-path
DEFECT D1 (a ~64KB-truncated merged raw-gate-passes.txt).

## Scope and result

- Inputs: the three published battery-kit files
  (`output/costchild-verdict-14672.csv`, `output/raw/raw-gate-passes.txt`,
  `output/raw/raw-third.txt` of
  `research/experiments/n11-14672-battery-1717z-20261230`), fetched
  byte-exact from main. No local/unpublished state used.
- `xcheck_14672_closure.py` re-derives every verdict row from the merged
  raws: gate resolving-cap / node-exactness / result, third resolving-cap /
  pair-identity (excluding tag and wall_s) / result / nodes, verdict and
  third_verdict both 2 on all 63 rows, third_pair identical on all rows.
- Result: 126/126 cross-checks PASS, 0 issues
  (`output/xcheck.stdout.txt`, exit 0).
- Publish-truncation guards (6526 DEFECT D1 class) PASS: the merged gate
  file is 94,012 bytes / 1,050 lines, ends with a newline, and carries the
  final key's (30654) rows. The merged third file is 18,613 bytes /
  130 data rows, all pair-identical: 59 keys A/B @15M, 2 keys third
  escalation (A/B @15M INDET + A30/B30 @30M), 2 keys 30M battery
  (492458 / 492554: gate 15M 4/4 INDET budget-exact -> 30M battery
  result=2 node-exact 17,855,650 / 16,909,039).
- Gate merged structure: 260 data rows, 63 kids, 61 keys 4 rows @15M
  standard + 2 keys 8 rows (15M INDET + 30M battery), 0 WIN rows.

## Reproduce

```sh
python3 xcheck_14672_closure.py \
  <battery-kit>/output/costchild-verdict-14672.csv \
  <battery-kit>/output/raw/raw-gate-passes.txt \
  <battery-kit>/output/raw/raw-third.txt
```

Exit 0 iff 0 issues.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck does NOT consume verdicts; all rows
stay adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.
