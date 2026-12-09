# e8: Sharpened hard-neither census (Lemma J cap + Corollary F-double-prime + Corollary I)

Date: 2026-12-09 (UTC). Lane: s11 fast lane. Predecessor: e7 (K1998/K1999).

## What this kit proves / computes

This kit sharpens the K1994 hard-neither criterion in two steps (both proved on
paper, item K2012) and machine-verifies the sharpened statements against the
full 95-branch class census, reusing the e7 pipeline verbatim (same pinned
inputs, same S0-S7 rederivation, byte-checked against `e7.log`).

### Step 1: two-sided blocking (Corollary F-prime)

K1994 Corollary F certified a MIXED class as hard-neither when **every** decided
unit is unconditionally hard. Inspecting the proof shows the hypothesis is
stronger than needed: blocking is per side. A decided unit with class sign
sigma=+1 blocks the main side for every point of the class when the unit is
unconditionally hard; symmetrically sigma=-1 blocks flip. A MIXED class carries
both signs, so **one hard decided unit on each side suffices** (F-prime).

### Step 2: Lemma J (blocked-side cap) - K1994 Corollary E erratum

Combining the Lemma A/B covered depth with `6w = s+ - s-` and `2r = s+ + s-`
shows the K1994 "soft" cases can never occur on a real branch point:

**Lemma J.** Let l^k || C be a unit in Lemma A scope (odd l != 3), decided at
sigma with j = v_l(g) < k. Then for every point of the class the blocked side
has valuation < k. (Proof: if v_l(blocked) >= k, the covered side has
v_l >= 2k-j >= k+1, so l^k | 6w and l^k | 2r, hence l^k | w and l^k | r
(l odd, l != 3), hence j = min(v_l(w), v_l(r)) >= k - contradiction.)

- Every **odd** decided unit (l != 3, and l = 3 by K1996 Lemma A') is
  unconditionally hard - including l = 1 mod 4 with j = 0, which K1994
  Corollary E listed as soft ("w^2 = -1 mod l^k possible"). That escape would
  force l^k | w, contradicting v_l(w^2+1) >= 1. **Erratum to K1994 Cor.E.**
- For the 2-unit the same argument pins softness to **j = t-1 exactly**
  (blocked side reaches 2^t only when j = t-1; observed: t=2 j=1 blocked=2,
  t=3 j=2 blocked=3). t=2, j=0 is hard (K1994 called it point-dependent -
  second erratum). t=1 (j=0=t-1) is genuinely soft.

### Corollary F-double-prime and Proposition G-double-prime (K2012)

With cap-hardness (odd: always hard; 2-unit: hard iff t >= 2 and j <= t-2),
the two-sided criterion becomes **F'': a MIXED class is hard-neither iff each
side has a decided unit that is not a soft 2-unit**. Since a branch has at most
one 2-unit, a side fails only if its sole decided unit is the 2-unit with
j = t-1.

**Proposition G'': if C is odd, every MIXED class of the branch is hard-neither
(all-hard; full reduction: global neither-free <=> all MIXED classes
unrealized).** No "all prime factors 3 mod 4" condition is needed - K1998
Proposition G's hypothesis is subsumed.

### Corollary I (PURE-class validity law, K2012)

- PURE0 (all units neutral): every realized point is **both** (unconditional:
  Lemma A/B(a) gives l^k | s+ and l^k | s- for every unit).
- PURE+1 with at least one hard decided unit: every realized point is
  **exactly flip** (the flip side is covered by every unit - decided sigma=+1
  units cover s- to depth 2k-j >= k+1, neutral units cover both - and the hard
  sigma=+1 unit blocks main). PURE-1 symmetrically **exactly main**.
- PURE+1 cap-open (sole decided unit = soft 2-unit, j = t-1): flip|both
  (main reachable in principle; **observed: all realized points are both**,
  finite). PURE-1 cap-open symmetrically main|both, observed all both.
- **MIXED classes never realize 'both' points** (theorem: a MIXED class has a
  sigma=+1 and a sigma=-1 decided unit, two distinct units, so at least one is
  odd, hence cap-hard, and blocks its side).
- Consequently neither points can only be realized inside MIXED classes.

## Census results (S8/S8b/S9/S10, this kit, item K2013)

Over the 95 T4' branches (117,170 classes, bound match 95/95, dichotomy
failures 0; census 412 points, brute 124, walk 2,236 points / 172 orbits /
35 branches; all inputs sha256-pinned, byte-identical to e7):

- hard-neither classes: F 16,646 / F-prime 26,422 / **F-double-prime 39,390**
  of 44,254 MIXED (89%). Remaining F''-soft: 4,864 classes whose soft side is
  a lone 2-unit with j = t-1.
- all-hard branches (full reduction): F 21 / F-prime 21 / **F-double-prime 40
  (19 NEW beyond F)**: neg(101,52), neg(10996,7877), neg(128644,98093),
  neg(1338397,1020548), neg(142297,72164), neg(17305348,12046613),
  neg(2137,1220), neg(24373,12356), neg(257,148), neg(46804,28013),
  neg(54793,38132), neg(67076,46693), neg(697,356), neg(8465,8356),
  pos(2957,10), pos(46705,24578), pos(554,109), pos(8753,850), pos(9962,6997).
  Proposition G'' machine-checked: 40/40 odd-C branches all-hard, 0 failures.
  This gives the structural explanation of the e4-threshold PASS branches
  neg(2137,1220), neg(46804,28013), pos(8753,850) (K1992) and reduces
  neg(17305348,12046613) to "4788 MIXED classes all unrealized".
- pos(89,17): hardF'' = 24 (12 soft classes remain, the j=2 soft 2-unit side);
  realized hard-neither 2 under all three criteria; the two-sided bound
  2 <= #neither orbits <= 36 is unchanged.
- direct falsification check: every census/brute/walked point falling in an
  F''-hard class is neither (56/56 points, 0 violations; same 56 as F and
  F-prime, i.e. no newly-hard class is realized yet by any known point).
- Corollary I: 2,216 PURE-class points checked, 0 violations; refined
  cross-tab (theorem-backed cells bad-checked, 0 violations over all 2,600
  census+brute+walk points): PURE+1/hard main=0 flip=884 both=0 neither=0;
  PURE+1/capopen both=146; PURE-1/hard main=884; PURE-1/capopen both=146;
  PURE0 both=156; MIXED main=164 flip=164 both=0 neither=56. Cap-open PURE
  classes (sole decided unit = soft 2-unit): 692 PURE+1 / 692 PURE-1 in the
  full enumeration, 9 + 9 realized in-window.
- Proposition G under F-prime: 21/21, 0 failures, 0 accidental (unchanged).
- orbit-walk observation (finite, NOT a theorem): per-unit escape flag and
  per-unit v_l(w^2+1) are constant along each of the 172/172 walked orbits.
  Under Lemma J the odd-unit escape flag is now provably always false.

## Epistemic status

Lemma J, Corollaries F-prime/F-double-prime, Proposition G'' and Corollary I
are proved on paper (K2012, citing K1994 Lemma A/B, K1996 Lemma A', K1994
Corollary E with the erratum above); the census numbers are finite
computations over the pinned 95-branch universe (K2013). The K1994 Corollary E
soft classification (l=1 mod 4 j=0; t=2 j=0) is corrected by erratum in the
K1994 item. No claim about the 11x11 empty board (still UNKNOWN); no verdicts
consumed; WIN/LOSS rulings stay with the chain owner. All-hard branches are
reductions ("global neither-free <=> all MIXED unrealized"), not proofs of
global neither-freedom; realization decisions remain the long-term lane.

## Reproduction

```
node --no-warnings scripts/e8_sharpened_hardneither.js > output/runN/e8.log
```

Requires the pinned e3/e4/e7 kits in sibling directories (paths resolved
relative to the script; sha256 PIN check aborts on mismatch). Runtime ~6 s.
Deterministic: run1 and run2 logs are byte-identical (see MANIFEST-sha256.txt).
Exit code 0 with `TOTAL_BAD=0` on success; any parse/replication mismatch,
dichotomy failure, or criterion violation increments TOTAL_BAD and exits 1.

## Inputs (sha256 pinned in-script)

- e3 kit: `scripts/branches_110.txt`, `output/run1/{analysis.log,search-1..5.log}`
- e4 kit: `output/run1/e4.log`
- e7 kit: `output/run1/e7.log` (S9/S10 rows, all-hard list, Prop G list parsed
  and cross-checked: realizedMixed 95/95, canonicalKnown 95/95, all-hard 21/21)

## Outputs

- `output/run1/e8.log`, `output/run2/e8.log` (byte-identical)
