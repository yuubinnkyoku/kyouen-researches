# n11-9399 closure third-party xcheck (1110z long-term lane, 2026-12-31)

Independent re-verification of the published n11-9399 battery closure
(63/63 = 63 LOSS(2), WIN 0; closed by the 0839z lane, commit 2a1f1adb),
from published main raws only. Precedents: the 6526 closure xcheck
(which found publish-path DEFECT D1, a ~64KB-truncated merged
raw-gate-passes.txt), and the 14672 / 12124 closure xchecks (0630z lane).
This xcheck applies the same guards and adds three stronger checks
(legal consistency, merge recompute from per-key raws, k18cal END
bracket verification).

## Scope and result

- Inputs: published battery-kit files of
  `research/experiments/n11-9399-battery-1620z-20261228`, fetched
  byte-exact from main: `output/costchild-verdict-9399.csv`,
  `output/raw/raw-gate-passes.txt`, `output/raw/raw-third.txt`,
  `output/raw/raw-k18cal-gate.txt`, `output/raw/raw-k18cal-third.txt`,
  plus all 126 per-key raws (`gate-<kid>.txt`, `third-<kid>.txt`).
  All 131 files verified against the main tree by git blob SHA-1
  (0 mismatches). The published raw-dir listing was also census-checked:
  63 gate / 63 third / 63 done / 63 legal / 63 slice per-key files
  present. No local/unpublished state used.
- `xcheck_9399_closure.py` re-derives every verdict row from the merged
  raws (126 cross-checks): gate resolving-cap / node-exactness / result
  / nodes, third resolving-cap / pair-identity (excluding tag and
  wall_s) / result / nodes, verdict and third_verdict both 2 on all 63
  rows, third_pair identical on all rows.
- Stronger checks, all PASS:
  - legal consistency: CSV legal == gate replay legal at the resolving
    cap == third legalA/legalB at the resolving third cap (63 rows);
  - merge recompute: the multiset of merged data rows equals the union
    of the per-key published raws' data rows (268 gate / 150 third
    rows, exact) -- this verifies the closure's merge_raw step itself;
  - k18cal END bracket: 66 gate rows (33x pp1 + 33x pp2) all result=2
    and node-exact 2,794,769, row-wise identical excluding tag/wall_s;
    33 third rows all result=2 and node-exact 3,206,199, row-wise
    identical excluding wall_s;
  - WIN scan: 0 result==1 data rows anywhere in the merged raws; the
    INDET (result==0) rows are lower-cap escalation rungs only
    (16 gate / 24 third).
- Result: 126/126 cross-checks PASS, 0 issues, exit 0
  (`output/xcheck.stdout.txt`).
- Negative tests (`output/negtest-summary.txt`): a CSV verdict 2->1
  (WIN injection), a CSV nodes off-by-one, and a 90,000-byte truncation
  of the merged gate file (6526-D1 class) are each caught; 3/3 FAIL as
  designed.
- Structure verified (matches the closure commit message "merge_raw
  268/150 rows"): 60 keys standard 4 gate rows @15M + A/B third @15M;
  gate cap-escalation keys 243809 and 320623 (15M 4/4 INDET budget
  -exact -> 30M battery result=2 node-exact 15,166,955 / 16,000,024);
  deep-trap key 323428 (gate 15M + 30M INDET -> 60M c1-c4 result=2
  node-exact 36,360,615; third 30M A/B/A30/B30 INDET runlimit:cap ->
  60M A60/B60 result=2 node-exact 44,228,329); 10 third-only
  escalation keys (A/B @15M INDET -> A30/B30 @30M result=2):
  233597 238725 259487 280001 282898 307967 321644 322771 323308
  323437.
- No 6526-D1-class publish truncation: merged gate 96,778 bytes /
  1,072 lines and merged third 22,280 bytes / 150 data rows both end
  with a newline and carry the final CSV key's rows; every per-key
  file ends with a newline.

## Reproduce

```sh
python3 xcheck_9399_closure.py \
  <battery-kit>/output/costchild-verdict-9399.csv \
  <battery-kit>/output/raw/raw-gate-passes.txt \
  <battery-kit>/output/raw/raw-third.txt \
  <battery-kit>/output/raw/raw-k18cal-gate.txt \
  <battery-kit>/output/raw/raw-k18cal-third.txt \
  <perkey-dir with 63 gate-<kid>.txt + 63 third-<kid>.txt>
```

Exit 0 iff 0 issues.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck does NOT consume verdicts; all
rows stay adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.
