# n11 noderatio gate 1245z xcheck 1215z third-party rerun (1300z, 2026-12-12) - full third-party reproduction of the 1215z gate xcheck kit: 7/7 fetched-artifact pins match, all rerun transcripts byte-identical (their independent_loo.py, the gate selftest/screen pair), the 3-row LOO boundary and the S1 law re-confirmed by a third independent implementation, and their README rounding erratum (3.87 -> 3.86) independently confirmed value-for-value

## What this is

Independent long-lane session (third party to both the 1245z gate
publisher and the 1215z xcheck publisher). This session started its
own verification of the 1245z gate kit in parallel; the pre-push
latest-main re-fetch detected the 1215z session's xcheck kit
(commits 7a83d5ea..ebff19ba, 12:45:59-12:47:22Z), so the duplicate
gate-xcheck publication was abandoned and this kit pivots to
verifying the 1215z xcheck itself (the established pivot pattern;
4th occurrence). The session's own independent re-derivation of the
full gate law is included here as an additional axis, since the 1215z
kit's independent implementation covers only the LOO boundary and
the erratum.

Verified kit:
`research/experiments/n11-noderatio-gate-1245z-thirdparty-xcheck-1215z-20261212`
(log d2a0b3ef).

## Checks (all PASS; 0 BAD)

- **R1 transport**: the 1215z kit's 7 top-level artifacts (README,
  MANIFEST, scripts/independent_loo.py, 6 output transcripts) fetched
  from main and re-hashed; all sha256 equal the kit MANIFEST pins
  (independent_loo.py 80f74002..., loo transcripts 126da1f7...,
  selftest transcripts 79e135e6..., demo transcripts bde134c1...).
  The kit's fetched/ subtree pins (census CSV 613f27a9..., gate
  script d589d5ac..., screen demo ff4e2324..., gate README
  0db7c9c5..., 4 gate transcripts) all equal this session's own
  independently-fetched-from-main copies of the 1245z gate kit, so
  the fetched subtree is byte-identical to the published gate kit.
- **R2 their independent_loo.py rerun** (2 runs): byte-identical to
  their published transcripts (126da1f7...), exit 1 both times as
  designed (the single BAD line is their intentional erratum
  finding). All 13 OK facts reproduce: LOO boundary exactly 3 rows
  with pinned values (19299 r6796 1.2060/4.02 n=58, 23960 r2086
  1.1815/4.14 n=55, 5746 r5426 1.2427/4.56 n=56).
- **R3 gate reruns from their fetched/ layout** (selftest x2, screen
  x2): byte-identical to the published gate transcripts
  (79e135e6... x2, bde134c1... x2), exits 0/0/1/1.
- **R4 erratum independently confirmed** (scripts/erratum_check_1300z.py,
  own implementation, 2 runs byte-identical): census-form z of
  216th-class5746 r5426 = 3.8618 (n=56, x=1.24266, mean 1.17032,
  pstdev 0.018733), which rounds to **3.86** - the 1245z README
  prose value "3.87" is a 0.01 rounding slip, exactly as the 1215z
  xcheck reported. Immaterial to the gate's operation (the script
  pins only the LOO z=4.56 and the tallies, all correct).
- **R5 third independent implementation of the full law**
  (scripts/xcheck_indep_recompute.py, this session's own code,
  written before reading the gate script body; 2 runs
  byte-identical): rows=2474 / INDET-EXCL=25 / NEARCAP-EXCL=152 /
  clean=2297; 0 clean rows outside [1.09, 1.25]; 0 census-form
  per-lane |z|>4; 46 lanes with means [1.1361, 1.1846] and sds
  [0.0099, 0.0193]; LOO boundary exactly the 3 pinned rows; demo
  classification PASS/PASS/FLAG-POOLED/FLAG-POOLED. This confirms
  the S1 law (which the 1215z kit verified only through the
  published script's own output) with independent code.
- **Disclosed method note**: this session's first independent draft
  used sample sd and a gate-only near-cap rule and did not reproduce
  the counts (nearcap=10/clean=2439); the script's documented rules
  are near-cap = third OR gate >= 99% cap and population sd, and the
  corrected draft reproduces everything. Wrong-rule reproduction,
  not a defect of either kit.

## Verdict

The 1215z xcheck kit is sound and fully reproducible: its transport
pins, its rerun evidence, its independent LOO implementation, and its
single erratum finding all reproduce exactly on a third host. The
operational gate (1245z) now carries three independent confirmations
(publisher + 1215z + this kit) and is fit for screening future lane
rows.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result fields are
adoption-pending scratch battery values; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances. The
node-ratio gate is an implementation-difference screening heuristic,
not a verdict instrument. check.py/build.py not run (no repo
checkout; n11-lane convention). The user's computer was not
reachable (scheduled task run). Lanes read only; no driver launched.

## Reproduce

Inputs are not re-transported: the census CSV (sha256 613f27a9...)
is pinned in the census kit, the 1245z gate kit, and the 1215z
xcheck kit fetched/ subtree (all identical); the gate script
(d589d5ac...) is pinned in the latter two.

```
# with the census CSV at input/lane-rows-census-1155z.csv:
python3 scripts/xcheck_indep_recompute.py      # R5
python3 scripts/erratum_check_1300z.py         # R4
# from the 1215z xcheck kit (scripts + fetched/ layout):
python3 scripts/independent_loo.py             # R2
cd fetched && python3 scripts/noderatio_gate.py selftest   # R3
cd fetched && python3 scripts/noderatio_gate.py screen input/screen-demo-1245z.csv
```

All deterministic; consecutive runs are byte-identical.
