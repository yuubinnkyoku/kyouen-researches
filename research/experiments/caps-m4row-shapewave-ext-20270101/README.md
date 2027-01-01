# caps-m4row-shapewave-ext-20270101 (K8456 addendum)

Observation SHAPE-WAVE-EXT: extension of the K8456 SHAPE-WAVE
census (k=17..60, off<=14, v<=40) to k=61..85 with deeper rows
(off<=24) and much deeper v (v<=45), plus verified structure
predictions beyond the census range. Fast lane, 2027-01-01
(1500z session, continuation). All arithmetic is exact (Python
integers); no floating point.

## Relation to K8458 (concurrent 1545z lane)

K8458 (caps-m4row-bandlaws, published 15:46Z) established the
closed forms w(k) = floor(3(k-1)/13) + [k in {9,18}],
depth2(k) = floor((7k-25)/47) (phase transition at k=111),
depth3(k) = floor((2k-29)/33) over a k=2..260 census.  This
kit was assembled concurrently (15:41..16:05Z) from the K8456
census without seeing K8458; its wave-law gates therefore
serve as INDEPENDENT CONFIRMATION of K8458, not new laws.
What is genuinely NEW here:

1. NO 4TH WAVEFRONT (new; K8458 probed only v in {1,2,3}):
   rows 1..3 carry no v=4 negative for k in [61,150] (full
   scan) nor at spot checks k in {175,200,225,250,275,300};
   row 1 v=5..8 positive at k in {150,200,300}; no v>=4
   negative anywhere in the k=61..85 x off<=24 x v<=45
   census.  Wavefronts 1,2,3 exist with closed-form onset
   laws (K8458); the 4th is ABSENT through the probed range.
2. {1,2,3} ONSETS 262 AND 279 (new; K8458 census stops at
   k=260): onset 262 was K8458's own published prediction
   (now confirmed, 15 consecutive mod-33 steps); onset 279
   was predicted here from the mod-33 law before K8458 was
   seen (16th consecutive step).  depth3 onsets now verified
   to k=279.
3. COMPLETE v<=45 SHAPE CENSUS k=61..85, off<=24 (new in the
   v dimension): only four row shapes occur anywhere:
   (), (1,), (1,2), (1,2,3).  All v=0 values exactly 0
   (DK-ZEROS corroboration on 25x24 probed rows).

## Independent confirmation of K8458 (finite, exact)

- BANDWIDTH mod-13 law: expansions 62,66,71,75,79,84 in the
  census, plus predicted 88,92,97,101,105,110,114,118,123,
  127,131,136 (w=20..31) ALL confirmed by direct computation
  (entry pin negative, previous-k positive, rows w+1..w+3
  clean v<=45, rows 1..w-1 carry v=1).  25 consecutive
  expansions at k ≡ {1,6,10} mod 13.  K8458 has verified the
  same law to k=257.
- {1,2}-wave: first flips of rows 9..20 at k = 64, 71, 78,
  85, 91, 98, 105, 112, 118, 125, 132, 138 (extending the
  published j=2..8 flips 17,24,31,38,44,51,58).  All 12 land
  on K8458's mod-47 onset residues.  The in-session
  empirical law flip(j+4) = flip(j) + 27 (two +26
  exceptions: 38->64, 112->138) is consistent with, and
  superseded by, K8458's closed form.
- {1,2,3}-wave mod-33 law: every verified onset j=1..16
  satisfies k mod 33 = 31 (j odd) / 15 (j even);
  flip(j+2) = flip(j) + 33 exactly, 14 consecutive steps.
- CORRECTION of an in-session probe note: the row-9 {1,2}
  flip is at k=64, not 66 (pins d63(72,2)>0, d64(73,2)<0).
  The published K8456 kit is unaffected (its table and pins
  are correct); its README interval list "7,7,6,7,6,7" for
  j=2..8 is a prose typo (actual 7,7,7,6,7,7).

## Census extension (finite computation, NOT universal)

Negative sets of d_k(0)|(k+off,v), v in [1,45], by row offset,
k in [61,85] (complete table embedded in the verifier):

    k=61      w=13
    k=62..65  w=14  (row 14 enters {1} at k=62)
    k=66..70  w=15  (row 15 enters {1} at k=66)
    k=71..74  w=16  (row 16 enters {1} at k=71)
    k=75..78  w=17  (row 17 enters {1} at k=75)
    k=79..83  w=18  (row 18 enters {1} at k=79)
    k=84..85  w=19  (row 19 enters {1} at k=84)

## Testable predictions (next sessions)

- {1,2,3} onset 296 (row 17, ≡ 31 mod 33), then 312 (row 18).
- {1,2} onset 145 (row 21) per K8458's post-transition law
  (floor((7k-26)/47)).
- Row 1 v=4 spot checks at k=350, 400; a full row-1..3 v=4
  scan to k=300 (only spots probed so far) would bound the
  4th-wavefront onset from below.
- Does a 4th wavefront exist at all?  The three known
  wavefronts have closed-form onset laws (K8458); the
  asymptotic sign structure of d_k(0)|(k+1,4) as k -> inf
  is the natural next question (finite probes are negative
  so far).

Scope: finite computation, NOT a universal claim. The mod-13,
mod-47 and mod-33 laws are empirical conjectures (K8458) and
independent confirmations (this kit) over stated finite ranges
only. First-flip claims for rows 15..20 ({1,2}) and rows 15..16
({1,2,3}) are scanned from k=17; rows 5..14 from k=61 (k=17..60,
off<=14 is covered by the published K8456 census); rows 2..12
({1,2}) and 1..4 ({1,2,3}) are covered by the published census,
this table, and live scans.

## Verification

`scripts/verify_shapewave_ext.py` (stdlib only, exact integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~104 s, 5,737 checks, byte-identical re-run, output md5
a4cf1b6b299fb0ea5aedd2dc2907cd70):

- G1-ENGINE: engine sanity (structural zeros) + cross-ties:
  4 published K8456 pins (d49(60,1), d53(65,1), d58(71,1),
  d58(66,2)) and 2 published K8458 pins (d3(4,3)=-3672,
  d5(6,3)=+224640) re-derived identically.
- G2-CENSUS: complete recompute of the full negative-set
  table k in [61,85] x off in [1,24] x v in [1,45] against
  the embedded expected table (600 row entries) + all v=0
  zeros.
- G3-BAND: w(k) exactness + contiguity + expansion steps +
  entry shape {1} + flatness + (4,4,5)/mod-13 structure.
- G4-WAVE12: rows 2..8 continuation + rows 9..12 first-flip
  pre/post within the table.
- G5-WAVE123: rows 1,2 continuation + rows 3..16 first-flip
  (in-table pre/post, live pre-range scans k=86..flip-1,
  flip negativity).
- G6-V4STAB: no v>=4 in census + rows 1..3 v=4 live scan
  k in [61,150] + spots to k=300 + row 1 v=5..8 spots.
- G7-PREDICT: 12 mod-13 expansion predictions (live entry/
  pre pins, 3-row cleanliness, band v=1 continuity) +
  {1,2} rows 13..20 first-flip live scans + arithmetic law
  checks (mod-33, +27 with exactly two +26 exceptions).
- G8-PINS: 104 exact pin values (expansion entries and
  pre-positivities, wave flips and pre-positivities, r5/r9
  anomaly pins, v=4 stability pins, K8456 and K8458
  cross-ties).

Tamper 6/6 fail-closed: engine, census, wtable, wave,
predict, pin (each exits 1 with only the expected gates
failing).

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
