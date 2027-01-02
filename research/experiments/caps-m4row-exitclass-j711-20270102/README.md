# caps-m4row-exitclass-j711 (2027-01-02, 1000z fast lane, deliverable 3)

Application of the published ADJACENT-EXIT CLASS LAW (K8527, 0945z
lane) to the family rows j = 7..11, completing the deferral
recorded in K8527's own limitation note and extending it to the
rows whose closed forms the 1000z lane verified (j=9 K8521,
j=10 K8523, j=11 K8529).

Status: ALL PASS, 166,045 machine checks (report in
`output/exitclass_j711_report.json`; stdout byte-identical across
three runs including one fresh-cold, ~52 s).  Provenance:
blob-SHA-pinned published T35-EXACT engine (P0, blob
`3f36104fef5db16957c966242804072d8c0546fe`, published output ALL
PASS); published K8522/K8528 kit reports for the independent
exit cross-checks.  Stake-first: claimed at ~10:58Z in
`research/log/2027-01-02-1000z-fast-lane-caps-m4-exitclass-j711-stake.md`
(main checked at 4690d915).  Env-reset recovery: the sandbox was
reset at 10:59Z mid-session; all engine/report files were
re-fetched from main (blob-SHA re-verified) and every number in
this kit was recomputed fresh-cold from zero.

## What is proved here vs cited

CITED hand proofs (published, not re-proved here): the class law
itself (K8527: N_{j-1}* - N_j* = floor(delta_j) + 1 -
[{A_{j-1}} > {delta_j}], given the closed forms + no-tie, proof
general in j); the general Q_j closed form F1, the universal
threshold C(j) = (3j^3-7j+10)/2, and the Q2 reduction F3 (0945z
general exit-gap kit); the general Delta identity (K8524); the
no-tie lemmas (K8521 general + D4''''/D4''''' sharpenings in
K8522/K8528, covering j = 7..11).

MACHINE-VERIFIED here (exact integer/rational arithmetic, every
decision a big-int comparison; float logs only steer searches
and every bracket is re-verified exactly):

**P1 (closed-form anchor).** t_{k-j,j} = c_j(k-j)(k-1)^{k-1} /
(k^{k-j+1} D_j(k)) for j = 7..11 re-anchored to the engine at
base k+12 for every k = 12..60 (245 row-anchors; support {0..j},
ncP[0..j] > 0).  First engine anchor of the j=11 closed form
inside an exit-law kit (j=9/j=10 were anchored in K8520/K8522
G7 gates, j=7/j=8 in K8522/K8528 G1 gates).

**G1 (identity echo).** R_{j-1}/R_j = 1 + Delta_j/(k c_j (k-j)
D_{j-1}) exactly for j = 7..11, k = 12..200; Delta_j > 0 on the
same domain.

**G2 (class-law census — the main computation).** For j = 7..11
and every k = 12..C(j)-1 (census sizes 483, 733, 1055, 1458,
1951; the largest exact census run in this program), the
dictionary prediction equals the integer exit difference at
EVERY in-domain point: ZERO mismatches over 5,677 in-domain
points.  All decisions (exit N*, floor(delta_j), {A_{j-1}} >
{delta_j}, saturation) are exact big-int comparisons.  Frozen
tables byte-exact: complete GAP tables, EQUAL tables, the
MULTI-GAP table, and the SATURATION points.

**G3 (gap finiteness echo).** Q_j == the F1 general closed form
(j = 7..11, k = 12..200); C(j) = 495/745/1067/1470/1963;
negativity on [C(j), C(j)+100] and on the whole open gap
(last-gap-possible, C(j)); last-gap-possible k =
222/322/448/603/790 on a 12..5000 scan (independent echo of the
published 0945z scan); every actual gap k has Q_j(k) >= 0.

**G4 (Q2 echo).** Q2_j == (k-1) Q_j - k^2 c_j (k-j) D_{j-1}
exactly; candidate sets {k: Q2_j >= 0} frozen (scans 12..5000);
last candidates 12/14/16/18/20.

**G5 (cross-connections).** Census N7*/N8* (k = 12..60) equal the
published K8522/K8528 per-k exits (49 + 49; independent path:
exact integer definitions here vs engine-path canonical exits
there).  The published segment-dip exception ks sit on nonempty
segments: the three K8528 exceptions {43, 49, 60} are ALL j=8
gaps; the K8522 exceptions {37, 40, 50, 59} are j=7 gaps while
k=60 is a ONE-STEP (its dip lands on the first segment point
N7* itself — the segment [N7*,N6*) has length 1 there).

**G6 (structure findings, frozen).**
(a) TRICHOTOMY BREAKS AT j >= 8.  Double gaps (diff 3): j=8
{12, 13, 14}, j=9 {12, 16}, j=10 {14, 17}, j=11 {16, 18}.
QUADRUPLE gaps (diff 4): j=10 {13}, j=11 {14, 15}.  The
K8526/K8527 "exactly three-valued" theorem (hand-complete for
j = 3..6) does NOT extend to j >= 8; every multi-gap k lies in
12..18 (the same small-k anomaly zone that carries the
canonical +1 exception blocks).  Every multi-gap k is a Q2
candidate and every Q2 candidate in the census has diff >= 2
(delta_j >= 2 forced by Q2_j >= 0, machine echo of the
published F3 corollary).
(b) All EQUAL ks are > 60 (first equal ks: j=7 323/358/428,
j=8 467/613/627/705, j=9 eight ks from 679, j=10 1315/1365,
j=11 eleven ks from 1331).  Within the engine-verified domain
k <= 60 adjacent exits are NEVER equal for j = 7..11: the exit
staircase is STRICT on the verified domain, strengthening the
published <= staircases.
(c) The class law's A > 0 premise fails only at (j=10, k=12),
(j=11, k=12), (j=11, k=13): there the exit saturates at
min{N >= 1} = 1 (N10*(12) = 1 with N9*(12) = 2; N11*(12) =
N11*(13) = 1).  Recorded exactly; the law is not asserted at
saturated points.

**G7 (tamper).** 6/6 fail-closed (gap table, C(7), candidate
set, multigap tuple, equal table, equal->60 bound).

## Complete tables (data; k > 60 rows are closed-form model
## extension, engine-verified only to k = 60)

Gaps (diff 2), last gap-possible k in parentheses:
j=7 (222): 12 13 15 16 17 18 19 20 21 22 26 29 37 40 50 59 71
102 111 158;
j=8 (322): 15 23 24 27 30 32 34 39 43 49 60 61 67 83 97;
j=9 (448): 13 14 15 17 18 19 20 21 22 25 28 36 42 47 48 62 75
78 123 139 169 186 226 323;
j=10 (603): 15 16 18 19 20 21 23 24 26 27 29 31 33 35 38 41 46
63 68 72 81 99 114 118 129 138 159 176 216 233 257 358 467;
j=11 (790): 17 19 20 22 23 25 26 28 30 32 34 37 40 44 45 64 69
86 88 90 92 104 107 137 160 198 380 428.
Multi-gaps (diff >= 3), as (k: N_{j-1}*, N_j*, floor(delta_j)):
j=8: 12:(8,5,2) 13:(11,8,2) 14:(14,11,2); j=9: 12:(5,2,3)
16:(18,15,2); j=10: 13:(6,2,3) 14:(9,6,2) 17:(19,16,2);
j=11: 14:(6,2,3) 15:(10,6,3) 16:(13,10,2) 18:(20,17,2).
Class counts (diff -> count, k = 12..C(j)-1):
j=7 {1:460, 2:20, 0:3}; j=8 {1:711, 2:15, 0:4, 3:3};
j=9 {1:1021, 2:24, 0:8, 3:2}; j=10 {1:1419, 2:33, 0:2, 3:2,
4:1, sat:1}; j=11 {1:1906, 2:28, 0:11, 3:2, 4:2, sat:2}.

## NOT claimed

- The census is complete up to k = C(j)-1 by the PUBLISHED hand
  threshold C(j) (their F2); beyond k = 60 the closed forms are
  model extensions (engine-verified domain ends at 60).
- The family law beyond j = 11 (j=12 preregistered UNVERIFIED);
  any j >= 12 gap/equal/multi-gap table.
- A structural law PREDICTING the multi-gap ks or the equal ks
  (data only; the delta_j -> 0 decay explains equal ks being
  large-k phenomena, consistent with K8527's component 4).
- The K8528 K-number duplicate on main (0945z lane's general
  exit-gap item landed 10:56:21Z, two minutes after this lane's
  row k-8 item at 10:54:22Z) is recorded in the session log and
  left for resolution per AGENTS.md at the next integration.
- 11x11 empty board UNKNOWN; verdicts NOT consumed.  check.py /
  build.py not run (PC unreachable, scheduled task).

## Files

- `scripts/exitclass_j711.py` - the verifier (P0 + P1 + G1..G7).
- `output/exitclass_j711_report.json` - PASS report, 166,045
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
