# n11 class-13170 WIN xcheck (1235z, 2026-12-25): key 321936 cross-host re-measurement

Independent cross-host re-measurement of cost-child key **321936**
(`1152921508906008608:262144`, legal 86, dual-service 9274+13170),
the **first WIN witness for class 13170** published by the 1125z
closure (STOP_AT_WIN terminal 7/62, commit 3706d5b6). The 1235z
long-term-lane session re-ran the full per-key protocol from scratch
on a fresh host (fresh-cold, no reuse of any published raw) and
compared every replay field against the published raws.

## Bridge (all git blob sha1 verified against the fetch notices)

Kit bridged from `research/experiments/n11-13170-battery-1125z-20261225`
(scripts 8 + input 2 + MANIFEST): audit_13170.py 80af929a,
build_verdict_13170.py d0042627, jsreplay.js 12eac695, k18cal_13170.sh
df7ea2f4, measure_one_13170.sh 9a24e05d, merge_raw_13170.sh 90dee7fb,
parallel_slice_13170.sh cb42f7d, third_impl.js 75fe206a, k18.csv
4be52271, keys-13170.txt 6f0b0d98. Engine sha256 pins verified:
jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
keys-13170.txt sha256 45728c7424c3cbaf49321da91f8bb2c5cc25a1e2b6d8734de2fd12e579af6b6b
(claim pin match). Node v22.23.5.

## k18cal START (xcheck host) PASS 12:43:47Z

Gate pp1/pp2 `replay,0,5,88,0,15000000,2,2794769` node-exact on both
passes (wall 15s/15s); third `third,k18cal,5,88,88,2,3206199,1825665`
clean, ttOverwrites=66792 (wall 10.66s). All lane pins reproduced.

## Fresh-cold re-measurement of 321936 (12:43:57Z - 12:48:05Z)

- Legal probe: derived 86 == expected 86, quads 95670.
- Gate pp1-pp4 @15M: **result=1 (WIN), nodes 8,108,252 on all 4
  passes** (4/4 fresh-cold node-exact; walls 44/44/46/47s vs the
  published 112/106/107/104s - different CPU, identical node counts).
- res15=1 -> no 30M battery (same as published).
- Third A/B @15M: **result=1 (WIN), nodes 9,633,110, ttHits
  5,103,978, ttOverwrites 5,438,808, quads 95,670, clean**,
  pair-identical (walls 31.81s/30.75s vs 65.96s/67.00s).
- done marker `capres=15000000 res15=1`; STOP_FIRST_WIN recorded.

## Comparison (scripts/compare_xcheck_321936.py, output/compare-321936.json)

**17/17 checks PASS, 0 FAIL**: gate tags, gate pp1-pp4 field-exact
(id, stones, legal, is_or, budget, result, nodes, key_lo, key_hi -
wall_s excluded), 4/4 node-exact 8108252, result WIN(1); third tags,
A/B pair-identical, A/B field-exact (incl. ttHits/ttOverwrites/quads),
result WIN(1) nodes 9633110; legal derived 86 both hosts; done-marker
capres/res15; STOP_FIRST_WIN present; k18cal gate/third pins.

## Audit re-run on the xcheck raws (output/audit-xcheck.txt)

`FAIL 321936: WIN-gate-row; WIN-third-row` - exactly the two accepted
WIN-flags of the 8910 closure convention, **zero structural problems**
(pp-rows=4, res15 uniform, cap-rows=4, nodes exact, results uniform,
legal match, third-AB pair-identical, third-result-vs-gate equal).
Identical to the published closure audit output for this key.

## Verdict

The first WIN witness for class 13170 is **reproduced node-exact
cross-host on both engines** (gate 4/4 + third A/B pair). Every
numeric field except wall_s matches the published raws byte-for-byte;
the measurement record is deterministic across hosts and CPU speeds.

## Epistemic state

- 11x11 empty board **UNKNOWN** (unchanged); verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  chain-owner-only. This xcheck verifies the measurement, not the
  class adjudication.
- The 13170 battery kit, its closure docs and its raws are untouched
  (this kit is a separate xcheck record; baseline copies of the
  published 321936 raws are included under output/raw-published/
  for self-containedness - git blob sha1s 2bb9a005 (gate),
  e14f0352 (third), ad16ba54 (legal), b0c9131f (done),
  08b12bbb (stop-first-win) match the 13170 kit files on main).

## Reproduce

```sh
bash scripts/k18cal_13170.sh START   # pins: 2,794,769 / 3,206,199 / ttOv 66,792
STOP_AT_WIN=1 bash scripts/measure_one_13170.sh 321936 1152921508906008608:262144 86
python3 scripts/compare_xcheck_321936.py   # 17/17 PASS
cp scripts/audit_13170.py . && python3 audit_13170.py; rm audit_13170.py
# -> FAIL 321936: WIN-gate-row; WIN-third-row  (8910 closure convention,
#    zero structural problems; audit resolves paths from its own copy at
#    the kit root, same invocation as the battery kits)
```
