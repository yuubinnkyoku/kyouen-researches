# 2027-01-02 0745z fast lane (second deliverable): caps m4 k=49..51 en-scan prelim — head row drops to 8 at k=50 with dip depth record 39, NEW terminal segment shape {k−2:2, k−1:3} at k=51, a0 series extended to k=64 (first +6 increment), row k−5 exit = N4*−1 now 6 consecutive

Second deliverable of the 0745z session (the first, commit 891f124a,
verified all K8500..K8508 predictions at k=46..48 and published the
a0(49..51) prelim literals).  The k = 49, 50, 51 en_scan tables are
computed here for the first time in any form, published as kit
`caps-m4row-enscan-prelim-k49-51-20270102` + provisional K8511.
Unlike the first deliverable there were NO published exit
prediction literals for these k: every exit and fail range below is
a MEASUREMENT (the universal row k−1..k−4 closed-form theorems
predict them, but their k=49..51 values had never been written
down; the theorem owners can xcheck against these tables).

## 1. Measurements (8693 / 9022 / 9357 checks, all PASS, rerun byte-identical)

- a0(49)=189, a0(50)=194, a0(51)=199 — the published prelim literals
  (K8510 log) are CONFIRMED against full tables: single first pass
  at NEXP = a0−k = 140/144/148, 7-wide persistence window clean.
  The a0−k first-pass law is now **17 consecutive k** (k=35..51).
- Row exits (staircase counts held to the exit, then clean):
  k=49 rows 44/45/46/47/48 exit 136/137/138/139/140 — with row 43
  at 135 the tail is SIX consecutive rows with consecutive exits;
  k=50 rows 45..49 exit 140..144 consecutive; k=51 rows 46..50 exit
  144/145/146/147/148 with row 45 at 142 (hole at 143).
- Row k−5 exit = N4*−1 now **6 consecutive instances** (k=46..51:
  124/128/132/136/140/144 vs N4* 125/129/133/137/141/145) — the
  row k−5 closed-form candidate anchor keeps strengthening.
- NEXP−N2* gap: 1 at all three k (series 2,2,1,1,1,1 for k=46..51).
- Band break width: 6/7/7 — the ⌊(k−36)/2⌋ law is now **14
  consecutive** (k=38..51); width 7 appears first at k=50.
- lo row: 29/29/30 — the lo pair law 23+⌊(k−37)/2⌋ is now **15
  consecutive** (k=37..51); (29,29) is a pair, 30 opens a new one.
- G6 LP > (k−1)·LS: **17 consecutive** (bits 484/477, 497/490,
  510/503).
- Identical stalls: 39 (k=49, record), 38, 41 (k=51, record).
- Count-anomaly location law (every anomaly at N = exit−1): holds
  at all three k, machine-checked.

## 2. Structural news

- **Head row drops to 8 at k=50** — first time below 9 (f(55) was
  10 for k=42..45, 9 for k=46..49).  The drop is violent: at N=55
  itself row 8 sits at count 5 against staircase 44 (**dip depth
  39, new program record**, previous 35 at k=47), exits at 56
  (startgap 1).  k=51 keeps f(55)=8 with a shallow dip (43 vs 45).
  The N=55 staircase law (clean through k=49) is broken by the
  head row at k=50 and k=51 (it was also broken at k=46 by the
  row-9 dip; recorded, not a gate).
- **New terminal segment shape at k=51**: NEXP−2 carries
  {k−2: 2, k−1: 3} — row k−2 crashes from staircase 4 to count 2
  at its FINAL table appearance; row k−5 crashes 7→3 at its final
  appearance (N=143).  At k ≤ 50 tail rows (≥ k−5) always exited at
  their staircase counts; k=50 already shows a k−6 crash (row 44:
  8→4 at exit−1).  The exit−1 dip phenomenon has reached the deep
  tail rows.
- **a0 series extended to k=64** (THRESH-FLIP characterization,
  2683 checks): a0 = 189,194,199,204,209,214,219,224,229,234,239,
  244,249,254,259,265 — increments +5 for k=48..63, then the FIRST
  +6 at k=64 (a0(64)=265; the only other non-+5 step is +4 at
  k=47→48).  The characterization is table-confirmed through k=51;
  k=52..64 are characterization values whose NEXP predictions
  (a0−k) rest on the unproven 17-consecutive first-pass law.

## 3. Method

Same provenance chain as the first deliverable: published T35-EXACT
engine pinned by blob SHA 3f36104f…, helper layer copied VERBATIM
from the published k46-48 kit script (891f124a).  Gates are
fail-closed on engine-internal invariants (model vs direct table
0-mismatch, construction gate, persistence, sign identity) and on
the published a0 literals; every structural quantity is recorded
with law-comparison flags instead of being required — a law break
is a discovery, not a failure.  Re-runs byte-identical (prelim49,
a0series).

## 4. Watch items for the next prelim (k=52..54)

- a0(52)=204, a0(53)=209, a0(54)=214 (characterization); NEXP
  predictions by the first-pass law: 152 / 156 / 160.
- f(55): 8 continues or drops to 7?  Head-row dip at N=55 deepens?
- Terminal shape: does {k−2:2, k−1:3} persist or spread to k−3?
  Does the exit-hole pattern (k=51: hole at 143) recur?
- lo: 30 pairs (k=51,52) then 31?  Band width 7 pairs then 8 at
  k=52?  (⌊(k−36)/2⌋ gives 8 at k=52.)
- Row k−5 exit = N4*−1: 7th consecutive instance?
- a0 increments: +5 resumes after the k=64 +6, or +6 persists?

## Limits

Finite exact computations (two table routes, 0 mismatch); series
readings are observations, not universal claims; exit values are
measurements, not closed-form evaluations; 11×11 empty board remains
UNKNOWN, no verdicts consumed, no WIN/LOSS adjudication; check.py /
build.py not run (no PC access, scheduled task).  K8511 is a
provisional number.
