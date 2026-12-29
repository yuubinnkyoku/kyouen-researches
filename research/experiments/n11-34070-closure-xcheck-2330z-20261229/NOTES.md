# n11-34070 closure xcheck (2330z lane, 2026-12-29)

Independent third-party xcheck of the published n11-34070 STOP_AT_WIN
TERMINAL closure (32/62 = 30 LOSS(2) + 2 WIN(1) dual-service concordance
885619/562666; closure commit 9c25e412, 2100z lane 2026-12-29 22:52Z; battery
kit `research/experiments/n11-34070-battery-1345z-20261227`).

## Method

Scratch parser `xcheck_34070_closure.py` (stdlib only: csv/os/re/sys). NO kit
scripts (merge_raw_34070.sh / build_verdict_34070.py / audit_34070.py /
measure_one_34070.sh) are imported or executed. All inputs are the published
raw artifacts re-fetched from main (HEAD at fetch time 33b0ea68,
2026-12-29T23:20:15Z, which contains the closure commit 9c25e412):

- `input/keys-34070.txt` (62 keys), `output/costchild-verdict-34070.csv`
  (32 rows)
- per-key `done/gate/third/legal-{kid}.txt` for all 32 done kids (128 files)
- `raw-gate-passes.txt`, `raw-third.txt`, `raw-k18cal-gate.txt`,
  `raw-k18cal-third.txt`, `stop-first-win.txt`, `audit-end-2100z.log`,
  `k18cal-end-2100z.log`, `supp60-885619-2100z-r2.log`,
  `supp60-562666-2100z-r2.log`

To reproduce: stage `keys-34070.txt` and `costchild-verdict-34070.csv` next to
the script and the raw files under `raw/` (paths relative to the script), then
run `python3 xcheck_34070_closure.py`. Exit 0 = ALL CHECKS PASSED.

## Result

**ALL CHECKS PASSED -- PASS=2009 FAIL=0** (double run byte-identical,
`output/xcheck-34070-closure.log`). Checks X1..X13, all fail-closed:

- **X1** 62 keys unique; 32 CSV rows subset of keyset; legal/key strings agree.
- **X2** 32 done markers, format-consistent.
- **X3** gate structure: 4 pp @15M node-exact per key; res15=0 -> b1-b4 @30M
  node-exact; INDET/WIN at 30M -> c1-c4 @60M node-exact (947460, 956122,
  885619, 562666). 160 replay rows total; row fields verified.
- **X4** third structure: A/B pair-identical; INDET runlimit:cap -> A30/B30 ->
  A60/B60 @60M pair-identical clean; 956067 resolves at A30/B30 @30M.
  82 third rows total.
- **X5** dual-service (two-impl) concordance HOLDS for the WIN pair:
  885619 gate 25,239,085 x4 @30M AND x4 @60M result=1; third A60/B60 @60M
  result=1 clean 32,269,379 pair-identical. 562666 gate 25,183,684 x4 @30M
  AND x4 @60M result=1; third 30,566,870 @60M result=1 clean. The @30M third
  rows (A/B, A30/B30) are pair-identical INDET runlimit:cap on both keys and
  are correctly NOT read as verdicts. Gate nodes @30M == @60M on both keys
  (cap-independence of the resolved search).
- **X6** verdict composition: exactly 30 LOSS(2) + 2 WIN(1); WIN rows are
  exactly {885619, 562666}; the only result=1 gate rows in the whole battery
  are their 16 battery rows (b1-b4, c1-c4 x2 keys) and the only result=1
  third rows are their 4 A60/B60 rows.
- **X7** CSV-raw consistency on all 32 rows (cap == done capres; verdict/nodes
  == resolving gate pass; third fields == resolving third rows; pair
  identical everywhere).
- **X8** k18cal pins: 56/56 gate rows node-exact 2,794,769 result=2; 28/28
  third rows 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 / clean;
  K18CAL_END marker + forbidden quadruples 95670 present.
- **X9** 32 legal probes consistent with the keyset.
- **X10** STOP_AT_WIN semantics: stop-first-win.txt lists exactly the 2 WIN
  keys; audit REMAINING 30 == keyset minus done; no done markers for
  remaining keys.
- **X11** audit-end: PASS=30 FAIL=2; FAIL lines are exactly the 2 WIN keys
  with the 3 designed flags (WIN-gate-row, WIN-third-row,
  A30-result-vs-gate(0 vs 1)); all 30 PASS lines' capres/res15/result/nodes
  match the last gate pass at capres.
- **X12** merge reconstruction: published raw-gate-passes.txt (160 rows) and
  raw-third.txt (82 rows) are byte-identical to the per-key concatenation in
  keys order (content AND order).
- **X13** supp60 r2 logs: GATE60 c1-c4 done + THIRD60 A60/B60 done + end
  markers for both WIN keys.

## Epistemic status

These are measurement records with node-exact cross-implementation
reproduction, NOT adopted verdicts. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right. 11x11 empty board remains UNKNOWN; no win/loss claim is
made from these rows.
