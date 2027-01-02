# 2027-01-02 1115z fast lane: row k-9 exit law + family law j=12 + dominance window j=12

Stake-first session: stake published at e57be23f (11:2xZ) BEFORE
any census computation, claiming the stage-2 exit-law kit for
the ninth-last en_scan row (family row k-9) + the family law
j=12 out-of-sample verification (the K8529 preregistration,
UNVERIFIED at stake time) + the dominance window j=12 first
measurement.  A first stake push attempt failed with a
"Reference cannot be updated" error against a moving main
(concurrent 1100z battery ck21 276f4de and 0945z exitgap-sharp
65fcd3a landed in between); the retry succeeded with scope
unchanged and the collision recorded inside the stake file.

## Deliverable (1 commit, 6 files)

kit `research/experiments/caps-m4row-rowkminus9-exit-20270102/`
(scripts/rowkminus9_exit.py + output/rowkminus9_exit_report.json
+ README.md + MANIFEST.sha256) + K8533 (row k-9 exit law) +
K8534 (family law j=12 + dominance window j=12) + this log.

ALL PASS 208,560 checks, ~46 s, three runs byte-identical
(md5 70e0921af9407885fd98b0153017ec82), tamper 6/6, P0
blob-pinned T35-EXACT engine (3f36104f...), X1 bridge 96
points both directions, H9 anatomy cross-check 3/3.

## What was measured (frozen before the kit, fail-closed)

1. **t9 closed form** (family j=9 member, c_9=11, e_9=2):
   t_{k-9,9} = 11(k-9)(k-1)^{k-1}/(k^{k-8} D9(k)),
   D9 = 11k^8 + 2(k^7+...+1), base-free, k=10..60 at three
   bases per k (first fit at the slot boundary k=10).
2. **B0inc9 chain table** (k=21..60): SINGLE spike 1086 at
   k=21 (near-AP healing: suffix chain grows at 23, 143, 278,
   412, 547, 682, 816, 951, 1086 = +120 then alternating
   +134/+135 - unlike the j=8 TRIPLE spike k=19,20,21);
   296 at k=22 with EXACT arithmetic-progression healing
   (24, 44, 80, 116, 152, 188, 224, 260 - exactly +36 per step
   from 44 on); 3-point minimum plateau 41 at k=37..39; rising
   to 62 at k=60.  k=10..20: no chain base on k+2..1000
   (discovery scan to 3000), t_9 < t_8 at every base k+2..200
   (j=9 reversal window).
3. **no-tie D4'''''' hand proof**: k^{N+k-9} D9(k) =
   11(k-9)(k-1)^{N+k-1} has no solutions k>=10, N>=1
   (valuation route; k^2 - 11k + 99 > 0, disc 121-396 < 0;
   the K8521 general-lemma instance is (k-20)^2 >= 0).
   Machine echo 0 ties on k=10..60 x N=1..300.
4. **Exit law + canonical census**: exit == N9* for 46 of
   k=10..60; exceptions are the SCATTERED set {12, 14, 15, 16}
   (exit = N9*+1, band-crossing, frozen failing-slot sets
   [0..4]/[0,1]/[0..3]/[0..7]).  NEW PATTERN: j=7 scattered
   {10,11,15}, j=8 CONTIGUOUS {11..15}, j=9 scattered WITH A
   HOLE (k=13 is a clean exit==N9* inside the block region).
   Structure modes: k=10,11,13,17..23 full-band-jump (row max
   t_0); k=24..26 t_9-max sub-chain; k=27..60 theorem
   instances (canonical >= B0inc9; onset +2 per j: 25 -> 27).
5. **count-11 census**: single canonical dip k=38 (count 9 at
   N9*-1=89, failing slots {1..9}, j0-late type) - depth 9 is
   the DEEPEST canonical dip recorded in the program
   (previous record 8 at j=8 k=36); +1 dips at N9* itself:
   {12: 6, 14: 3, 15: 5, 16: 9}.
6. **Segments + 9-row staircase**: [N9*,N8*) =
   {k-1:3,...,k-8:10} at k=12..60 with exceptions EXACTLY the
   published K8528 row k-8 dip points (k=36, 48); no new
   exceptions.  Staircase N9*<=...<=NEXP at k=10..60.
   NEW: N9*(10) = N8*(10) = 1 (an equality BELOW the K8531
   census band, which started at k=12); the segment lengths
   N8*-N9* = 3 at k=12, 16 are EXACTLY the K8531 j=9
   double-gap set {12, 16} - independent concordance of the
   closed-form route and the engine census.
7. **Family law j=12 CONFIRMED** (the K8529 preregistration):
   c_12=7, e_12=1, t_{k-12,12} = 7(k-12)(k-1)^{k-1}/
   (k^{k-11} D12(k)), D12 = 7k^11+(k^10+...+1), full slot
   domain k=13..60 at three bases per k, first fit k=13.
   Delta_12 = 13(k-11)D12 - 7k(k-12)D11 EQUALS the
   staircase-gap family form 90k^11+24(k^10+...+k^2)+38k-143
   (exact identity; positive k=13..300; hand-positive k>=2).
   Delta_13 identity preregistration-consistent (c_13=15,
   e_13=2 echo; t13 fit NOT verified).  j=13 preregistered
   (UNVERIFIED).
8. **Dominance window j=12 FIRST MEASUREMENT**: onset 28
   (reversal {13..27}, 15 elements; two recorded bases per k,
   plus a 7-base spot check at k=26..29 in the discovery
   phase).  Shift table 6,9,12,14,17,19,21,23,25,28 (steps
   +3,+3,+2,+3,+2,+2,+2,+2,+3): the four-step +2 run BREAKS
   at j=12; the naive +2 extrapolation predicted 27, the
   answer is 28.  Window length also breaks the +1-per-j
   growth (11/12/13 -> 15).
9. **H9**: published k58/59/60 prelim anatomy row k-9 exits
   equal N9* (167, 171, 175), 3/3.

## K-number situation

K8532 was minted by the 0945z lane (exitgap sharp, 65fcd3a
11:24:53Z) while this lane was staking; K8533/K8534 verified
free at push time (all commits since 11:00Z checked: the 1000z
stake-4/collision pair 278019ad/ba87669 touched no items).
The 1000z lane's stake-4 collision with K8532 (their own
record ba87669) has no overlap with this lane's scope.

## Next candidates

1. Row k-10 exit law + family law j=13 verification (the
   K8534 preregistration) + dominance window j=13 first
   measurement.  j=13 onset prediction is now GENUINELY
   OPEN: +2 gives 30, +3 gives 31 (the step pattern
   +3,+3,+2,+3,+2,+2,+2,+2,+3 has no simple period; record
   as the observation point).  B0inc10 spike profile at the
   chain onset (j=10 reversal window k=11..22 per K8525, so
   chain onset k=23): single or multiple spike?
2. The +1 exception shape across j: scattered {10,11,15} /
   contiguous {11..15} / scattered-with-hole {12,14,15,16} -
   j=10's shape (from the row k-10 kit) is the next data
   point; a classification rule is open.
3. B9(k) - the count-11 domain threshold (4th-order
   single-crossing analysis, K8506 B3 / K8508-open B4
   analogue for the h9 polynomial).
4. The k=21 near-AP healing (+120, then alternating
   +134/+135) vs the exact-AP cases (j=7 k=17 +47, j=8 k=19
   +77, j=9 k=22 +36): why do some chain-onset spikes heal
   in exact arithmetic progressions and others do not?

11x11 empty board UNKNOWN.  Verdicts NOT consumed.  WIN/LOSS
adjudication is the chain owner's exclusive right.
check.py / build.py not run (PC unreachable this session).
