# 2027-01-02 0745z fast lane (third deliverable): caps m4 k=52..54 en-scan prelim + K8508 E2 exit-law crosscheck k=46..54 (9/9) — k=52 tail-crash cluster (row k−4 dip 6→2 at N4*−1 extending the E3 dip census to {24,28,52}, row k−3 dip 5→1 at N3−1, first double exit at N=150, row k−5 exit shifts to N4*−2), k=53/54 clean, dip depth record 40, stalls record 50

Third deliverable of the 0745z session (first: 891f124a k=46..48
prediction verification; second: 19d9664a k=49..51 prelim + a0
series to k=64).  The k = 52, 53, 54 en_scan tables are computed
for the first time, published as kit
`caps-m4row-enscan-prelim-k52-54-20270102` + provisional K8512,
together with a 9-point crosscheck of the K8508 E2 exit law.

## 1. Measurements (9698 / 10045 / 10398 checks, all PASS, rerun byte-identical)

- a0(52)=204, a0(53)=209, a0(54)=214 — the K8511 a0series
  characterization values are now TABLE-CONFIRMED (single first
  pass at NEXP = a0−k = 152/156/160, persistence clean).  The
  a0−k first-pass law is now **20 consecutive k** (k=35..54);
  the THRESH-FLIP characterization is table-confirmed through
  k=54.
- **K8508 E2 exit law crosschecked at k=46..54, 9/9** (n4star
  mode, 39 checks): the row k−4 TABLE exit equals the base-free
  closed form N4*(k) = min{N: k^(N+k−4)(3k³+k²+k+1) ≥
  3(k−4)(k−1)^(N+k−1)} at every k (125,129,133,137,141,145,149,
  152,156).  This extends the published canonical census (k=9..45,
  37/37) and the K8510 grid (k=46..48) to **k=54**.
- k=53, 54 are clean: all tail rows exit at staircase counts, no
  dips in rows k−1..k−5, row k−5 exit = N4*−1 (151, 155).  The
  k=50..52 crash period does not persist.
- Series laws continue: lo = 30/31/31 (pair law 23+⌊(k−37)/2⌋ now
  **18 consecutive**, k=37..54), band break width 8/8/9
  (⌊(k−36)/2⌋ now **17 consecutive**, k=38..54; width 8 first at
  k=52, 9 at k=54), G6 LP > (k−1)·LS **20 consecutive** (bits
  523/515, 535/528, 548/541), f(55)=8 at all three k (no drop
  to 7), NEXP−N2* gap back to 2 (k=46..54 series 2,2,1,1,1,1,2,2,2).
- Records: identical stalls 43 (k=52) then **50 (k=54)**; dip
  depth **40** (k=54, (71,10): 46→6).

## 2. The k=52 tail-crash cluster (structural news)

- Row k−4: count-6 range ends at 147, single final-step dip to
  count 2 at N=148 = N4*−1, table exit 149 = N4* exactly.  This is
  the KNOWN K8508 E3 dip phenomenon (census {24,28} for k=9..45)
  appearing at k=52 — the census extends to **{24,28,52}** (k=52
  is outside the published verified range, so this is a new
  instance, not a contradiction; E2 itself is confirmed, see
  above).
- Row k−3: single final-step dip 5→1 at N=149 = N3−1 — the
  K8505/K8506 row k−3 dip census {10,17,28} extends to
  **{10,17,28,52}**, with a new count-1 depth (prior dips were
  counts 2,3,3).
- **First double exit observed in the k=46..54 tables**: rows k−3
  and k−2 both leave the table at N=150 (row k−3 via its dip at
  149, row k−2 after a clean count-4 range ending at 149).  All
  exits are distinct at k=46..51, 53, 54 (machine-checked).
- Row k−5 exit: **N4*−2 at k=52** (147 vs N4*=149) — the 6-instance
  streak "row k−5 exit = N4*−1" (k=46..51) breaks, then the
  relation returns at k=53, 54.  Recorded as intermittent (7 of 9
  in k=46..54); no closed form claimed.

## 3. Method

Same provenance chain (published T35-EXACT engine by blob SHA
3f36104f…, helper layer from the published kits).  Gates
fail-closed on engine invariants + a0 literals; structural
quantities recorded, not required.  The n4star mode REQUIRES the
9/9 closed-form equality (crosscheck of a published theorem; a
mismatch would be a reportable discovery).  Its nine inputs are
the published outputs of the k46-48 kit (891f124a), the k49-51
kit (19d9664a), and this kit, all byte-verified against main.
Re-runs byte-identical (prelim52, n4star).

## 4. Watch items for the next prelim (k=55..57)

- a0(55)=219, a0(56)=224, a0(57)=229 (characterization); NEXP
  predictions by the first-pass law: 164 / 168 / 172.
- Crash clustering: does the k=50..52 pattern (head-row crash at
  50, tail crashes at 51, 52) recur at larger k, or spread to
  rows k−1/k−6?  Another double exit?
- f(55): 8 continues (4 consecutive so far) or drops to 7?
- lo: 31 pairs (k=53,54) then 32 at k=55?  Band width 9 pairs then
  10 at k=56?  (⌊(k−36)/2⌋: k=55 → 9, k=56 → 10.)
- Row k−5 exit: N4*−1 (8th of 10) or another shift?
- a0 increments: +5 through k=63, then does +6 persist at k=65?

## Limits

Finite exact computations; series readings are observations, not
universal claims; the k=52 dips extend published censuses beyond
their verified ranges without contradicting any theorem wording;
a0(55)..a0(64) remain characterization-only; 11×11 empty board
remains UNKNOWN, no verdicts consumed, no WIN/LOSS adjudication;
check.py / build.py not run (no PC access, scheduled task).
K8512 is a provisional number.
