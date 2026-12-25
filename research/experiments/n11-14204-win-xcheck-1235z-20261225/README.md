# n11 class-14204 WIN xcheck (1235z, 2026-12-25): key 199727 cross-host re-measurement

Independent cross-host re-measurement of cost-child key **199727**
(`1152921504606847008:4228`, legal 88), the **first WIN witness for
class 14204** published by the 1125z host at ck1 (12:47:59Z, keys
2/62; the battery was still active measuring further keys when this
xcheck ran - the per-key raws of 199727 are frozen on main and are
the comparison baseline). The 1235z long-term-lane session re-ran the
full per-key protocol from scratch on a fresh host (fresh-cold, no
reuse of any published raw) and compared every replay field against
the published raws. This is the same xcheck pattern as the 1235z
13170 WIN xcheck (key 321936), published immediately before this kit.

## Bridge (sha256 pins verified against the 14204 kit MANIFEST)

measure_one_14204.sh 8480eede..., k18cal_14204.sh e42a8250...,
audit_14204.py e82948f0..., keys-14204.txt d60ac793..., k18.csv
ece22843...; engines copied from the verified 1235z bridge with the
lane pins: jsreplay.js
845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
third_impl.js
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
(identical pins in the 14204 kit MANIFEST). The 14204 measure/k18cal
scripts are byte-identical to the 13170 ones modulo the class rename
(verified by diff after class normalization). Node v22.23.5.

## k18cal START (xcheck host) PASS 12:53:41Z

Gate pp1/pp2 `replay,0,5,88,0,15000000,2,2794769` node-exact on both
passes (wall 16s/15s); third `third,k18cal,5,88,88,2,3206199,1825665`
clean, ttOverwrites=66792 (wall 10.37s). All lane pins reproduced.

## Fresh-cold re-measurement of 199727 (12:53:55Z - 12:56:42Z)

- Legal probe: derived 88 == expected 88, quads 95670.
- Gate pp1-pp4 @15M: **result=1 (WIN), nodes 5,800,791 on all 4
  passes** (4/4 fresh-cold node-exact; walls 30/30/30/31s vs the
  published 144/141/143/142s - different CPU, identical node counts).
- res15=1 -> no 30M battery (same as published).
- Third A/B @15M: **result=1 (WIN), nodes 6,797,666, ttHits
  3,614,670, ttOverwrites 2,607,881, quads 95,670, clean**,
  pair-identical (walls 20.65s/21.03s vs 96.49s/98.20s).
- done marker `capres=15000000 res15=1`; STOP_FIRST_WIN recorded.

## Comparison (scripts/compare_xcheck_199727.py, output/compare-199727.json)

**17/17 checks PASS, 0 FAIL**: gate tags, gate pp1-pp4 field-exact
(wall_s excluded), 4/4 node-exact 5800791, result WIN(1); third tags,
A/B pair-identical, A/B field-exact (incl. ttHits/ttOverwrites/quads),
result WIN(1) nodes 6797666; legal derived 88 both hosts; done-marker
capres/res15; STOP_FIRST_WIN present; k18cal gate/third pins.

## Audit re-run on the xcheck raws (output/audit-xcheck.txt)

`FAIL 199727: WIN-gate-row; WIN-third-row` - exactly the two accepted
WIN-flags of the 8910 closure convention, **zero structural problems**.

## Verdict

The first WIN witness for class 14204 is **reproduced node-exact
cross-host on both engines** (gate 4/4 + third A/B pair). Together
with the 13170 xcheck (key 321936) this makes **both fresh u62-band
WIN witnesses of 2026-12-25 independently reproduced** on a second
host. Every numeric field except wall_s matches the published raws
byte-for-byte.

## Epistemic state

- 11x11 empty board **UNKNOWN** (unchanged); verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  chain-owner-only. This xcheck verifies the measurement, not the
  class adjudication.
- The 14204 battery kit and its raws are untouched (the battery is
  owned by the 1125z host and was active at xcheck time); this kit is
  a separate xcheck record. Baseline copies of the published 199727
  raws are included under output/raw-published/ (git blob sha1s
  149375ae (gate), 41afee3c (third), 2c8f53b4 (legal), e1d0f66c
  (done), 43ba892e (stop-first-win) match the 14204 kit files on
  main).

## Reproduce

```sh
bash scripts/k18cal_14204.sh START   # pins: 2,794,769 / 3,206,199 / ttOv 66,792
STOP_AT_WIN=1 bash scripts/measure_one_14204.sh 199727 1152921504606847008:4228 88
python3 scripts/compare_xcheck_199727.py   # 17/17 PASS
cp scripts/audit_14204.py . && python3 audit_14204.py; rm audit_14204.py
# -> FAIL 199727: WIN-gate-row; WIN-third-row  (8910 closure convention,
#    zero structural problems)
```
