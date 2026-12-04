# n11 97th-publication audit + coverage map 520-703 (98th host, 2026-12-04)

Audit-only host (direct network 403, no compiler toolchain, node +
python3 only, GitHub via the connector API). No new measurements;
every claim below is machine-verified from published bytes only.

## What this kit is

Three independent verifications of the 97th host's publications and
one consolidated coverage map of the remaining probe-worklist
segment (rows 520..703) at the r519-end chain state:

1. **Unchanged replay of the 97th kit**
   (`reaudit/scripts/replay-r519-end-ninetyseventh.py`, published by
   the 97th host, fetched and executed without modification):
   k20 head -> k314-end -> r434-end -> r438-end -> r445-end ->
   r452-end -> r464-end -> r491-end -> r519-end, all state pins
   byte-exact, both facts CSVs (89th 441-703 vs r434-end, 95th
   492-703 vs r491-end, 97th 492-703 vs r519-end) fully consistent,
   frontier row 520 (class 12643, key `1188967895959339008:4`,
   legal 91), remaining census 12643:25 / 13758:53 / 14103:53 /
   16513:53. First cross-host replay of the 97th kit.

2. **Consolidated coverage audit of rows 520..703**
   (`reaudit/scripts/verify-coverage-520-703-ninetyeighth.py`):
   merges the five published evidence streams for the segment
   (97th-kit facts CSV, recovered 95th gate segment, recovered
   dead-session 12643 premeasure, 96th 13758 premeasure, 97th
   13758 WIN-row gate battery, recovered 96th 14103 premeasure),
   machine-checks every key/legal/verdict/node cross-reference, and
   emits the coverage map + summary:

   - 184 rows: 110 premeasure_pair, 1 premeasure_single_pass (529),
     3 gate_confirmed_win_unpinned (574, 582, 585), 70 none
     (12643 rows 530..544, 14103 rows 648/650, 16513 rows 651..703).
   - premeasure-only verdict tally: 100 LOSS + 11 WIN
     (the 11 WIN are all class 14103: 598, 599, 601, 608, 617, 618,
     622, 635, 636, 638, 649).
   - cross-class duplicate 580 == 628 re-verified at evidence level
     (95th gate LOSS 2,208,019 + third 2,511,005; 96th premeasure
     row 628 third 2,511,005 LOSS; node-identical).

3. **Raw-level audit of the recovered 95th gate segment**
   (`reaudit/scripts/verify-gate-segment-raws-ninetyeighth.py`):
   29 rows x 4 gate passes node-exact and equal to the summary CSV
   and the r519-end chain values; 29 third pairs node-identical
   (24 clean @15M, 5 runlimit:cap); the five 30M third re-runs
   clean node-identical with verdicts matching the gate; the 14
   rows overlapping the dead-session 12643 premeasure
   (492..504, 519) node-identical across the two sessions.

4. **Raw-vs-CSV consistency of the three premeasure evidence sets**
   (`reaudit/scripts/verify-premeasure-raws-ninetyeighth.py`,
   second log): 96th 13758 premeasure (k18 calibration pair
   node-identical 3,206,199 / 1,825,665 / ttOv 66,792; 53 rows with
   A/B final passes node-identical; escalations exactly rows 574 and
   597 to 30M); recovered 12643 premeasure (22 clean pairs + row 504
   cap-INDET quad + row 529 single-pass; batch log 22/22 PAIR_MATCH
   agree); recovered 14103 premeasure (44 pairs @15M + 7 escalations
   with 15M INDET + 30M clean A/B node-identical). Every raw line
   matches its published CSV row on key, legal, verdict, nodes and
   both tt counters.

5. **Raw-level audit of the 13758 WIN-row gate battery**
   (`reaudit/scripts/verify-winrows-raws-ninetyeighth.py`):
   k18 calibration 4/4 (2,794,769, result 2); r574/r582/r585 gate
   4/4 node-exact WIN(1) (15,412,011 @30M / 6,807,508 @15M /
   3,172,022 @15M); third pairs clean node-identical
   (18,493,080 / 7,907,274 / 3,628,170; ttOv 14,298,776 /
   3,713,297 / 160,768) and node-identical to the 96th premeasure
   (two-host, two-implementation agreement at raw level); keys and
   legals match the facts CSV.

## Files

- `reaudit/scripts/verify-coverage-520-703-ninetyeighth.py` (sha256
  `ee14111fea240276ae6649a8537667938f65ce4a8a06b780ae44bfd2d128c9c3`)
- `reaudit/scripts/verify-gate-segment-raws-ninetyeighth.py` (sha256
  `2be7a35375ea18dce171ce35f0c8cf2869f499adff8dc7ecb488aefc22cd4306`)
- `reaudit/scripts/verify-winrows-raws-ninetyeighth.py` (sha256
  `4eed5f5a188e7d7f0912c7a132301ad13dc41256f71c6dad326a547bd4b19d2f`)
- `output/coverage-map-520-703-r519end.csv` (184 rows, sha256
  `a3935befdad7f0e5f1f5deabed5a5e4d999dae7c519de5d80455b5e859553d3f`)
- `output/coverage-summary-r519end.json` (sha256
  `b013500a5ef36fee5d1c6eb92e573e6c2671b57e612cfee8ff70f421ad9f3960`)
- `reaudit/scripts/verify-premeasure-raws-ninetyeighth.py` (sha256
  `b4b0eff2fa3f98eb378a8b94e57603e37dbbc55529ec52cc28c260a7819ce899`,
  added by the second log: raw-vs-CSV consistency of the three
  premeasure evidence sets)
- `output/audit-logs.txt` (stdout of the five runs on this host,
  sha256 `bfefd2112aeebe0317f434fa6e3bd5834b5ec5785413e3e7d51683d810369d64`)

## Reproduction

All scripts take the repo root as their only argument and read only
published bytes:

```sh
python3 reaudit/scripts/verify-coverage-520-703-ninetyeighth.py <repo_root>
python3 reaudit/scripts/verify-gate-segment-raws-ninetyeighth.py <repo_root>
python3 reaudit/scripts/verify-winrows-raws-ninetyeighth.py <repo_root>
python3 ../n11-r519-end-chain-extension-kit-ninety-seventh-host/reaudit/scripts/replay-r519-end-ninetyseventh.py <repo_root>
```

The coverage script rewrites `output/coverage-map-520-703-r519end.csv`
and `output/coverage-summary-r519end.json`; both are byte-identical to
the published copies when run on an unmodified checkout.

## Status disclosure

Standard 11x11 empty board UNKNOWN; no verdict consumed; all rows
adoption-pending scratch; WIN-row adjudication belongs to the chain
owner; nodes/wall_s are bookkeeping. check.py/build.py not run (no
full repo checkout in this sandbox, per convention; audit-only host
without network or compiler).
