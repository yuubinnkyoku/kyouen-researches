# 2027-01-01 0830z fast lane: caps/m4 T-FACTOR domain determination (K8423)

Session: 0830z high-speed lane, 2027-01-01. Start ~08:26Z, publish ~08:5xZ.
Access: scheduled task (PC unreachable), GitHub via MCP tools, sandbox native
python for the kit.

## Starting state

- Latest main at start: c8ee2a0f (0820z lane, K8419 bracketdecomp) with the
  0745z lane's K8419 v4low-j12 21 seconds earlier (b0cabcdc) and their log
  addendum recording the race (801223d3). Two K8419 items now exist on main
  (bracketdecomp / v4low-j12). Per AGENTS.md the renumber belongs to
  integration; both lanes are still active, so this session does NOT touch
  their numbers and records the state here.
- Active parallel lanes observed: 0745z (v4low j-slices, next j=13),
  0820z (Tk-EXACT, next k=7), long lanes (n11 batteries), plus an unrelated
  "Phase 66" commit. Task selection therefore avoided j=13, T7, and
  everything else visibly in flight.
- K-number race during this session: provisional K8420 was taken by the
  0820z lane (T7-EXACT, 124e4c6a 08:32:46), K8421 by the 0745z lane
  (v4low j=13, 4c2b64f2 08:36:58), K8422 by the 0820z lane (NUML-LEAD
  THRESH-FLIP, 55309a7b 08:45:56). This session renumbered to K8423
  before pushing (AGENTS.md provisional-number rule). T7-EXACT (K8420) and
  NUML-LEAD (K8422) were checked for overlap: none (d7 zero set / v-lead
  threshold laws vs identity domain).
- Chosen task: K8417's queued open item (b): the T-FACTOR identity domain.
  K8406 claims "all integers a >= 2, 1 <= t <= a-1" but its gate G1 only
  machine-checked a >= 6; K8417 observed failure witnesses
  (1,2,1), (1,3,2), (2,3,2) and left the domain claim unconfirmed.

## What was done

1. **Exploration** (exact polynomial division, Fraction arithmetic, engine
   identical to the K8406 kit): all 1225 pairs (t,a), 1 <= t <= a-1,
   a in [2,50]. Result: W | NumL everywhere (no divisibility failures);
   quotient == published Q exactly off F = {(1,2),(1,3),(2,3)}. The three
   witness pairs of K8417 are exactly the failure set.

2. **Hand proof** (per-term multiset bookkeeping): rewrote each of the six
   NumL terms as products of the linear forms (tv-m) via N-j = tv-(j-t)
   and took multiset differences against W's exponent interval [0, a-1-t].
   Findings:
   - t3, t4, t5, t6 quotients match the claimed contributions for ALL a >= 2.
   - t1, t2 quotients equal [max(0,min(4-t,a-t)),3] / [max(0,min(4-t,a-t)),2]
     (times the negative part [4-t,-1] = L_t for t >= 5). This equals the
     published A_t/B_t iff a >= 4; for a <= 3 the leftover starts at a-t
     instead of 4-t. This is the sole source of the domain defect.
   - Hence: corrected-universal formula Q* with A*/B* lower limit
     max(0, min(4-t, a-t)) is valid for ALL a >= 2 (T-FACTOR-UNIV), and the
     published formula is exact iff a >= 4 (T-FACTOR-DOMAIN). K8404's
     t=1 boundary (a >= 4) is the t=1 instance of this structural
     condition, not a t=1-specific accident.

3. **Failure characterization**: true quotients
   (1,2): 4v^3-24v^2+40v-21; (1,3): 4v^2-24v+30; (2,3): 8(v-2)(2v-1)^2.
   Difference polynomials factor exactly:
   (1,2): 4v(v-3)(v^2-3v+1); (1,3): 4v(v-1)(v-3)^2; (2,3): 64v(v-1)^3.
   Witness values: (1,2,1): -1 vs -9; (1,3,2): -4 vs -12; (2,3,2): 0 vs -128.
   Accidental integer coincidences of NumL and W*Q_pub on F pairs exactly at
   the integer roots of the differences: (1,2): {0,3}; (1,3): {0,1,3};
   (2,3): {0,1}.

4. **Corollary survival**: BOARD-ZEROS and DK-ZEROS verified directly on the
   engine for all a in [2,30] (including a in {2,3} where the published
   formula fails). K8406's corollaries are unaffected.

5. **Kit**: research/experiments/caps-m4row-tfactordomain-20270101/
   (README + self-contained verify_tfactordomain.py + output json +
   MANIFEST.sha256). 7 gates ALL PASS (~94 s, 51,150 checks), deterministic
   byte-identical output (md5 28564df2b66cf693e3008c6ec7f0c7da), stdlib only,
   exact Fractions, fail-closed. Tamper 7/7 detected.

## Incidents / lessons

- First verifier run had two count assertion errors (G5 total 39780 not
  19939; G7 needed max(a,4)+2 interpolation points because
  deg_v NumL_2(2,1,v) = 4 > a). The degree observation is itself a small
  finding (deg_v NumL <= max(a,4)) and is recorded in the K item.
- The G5 "published formula mismatches everywhere on F" idea was wrong:
  the two sides coincide at the integer roots of the difference polynomials
  (e.g. (1,2) at v=3: both -27). Replaced by pinned coincidence sets; the
  polynomial-level failure is unaffected. Lesson (again): point-level
  checks and identity-level claims must be kept separate.
- First witness pin for (2,3,2) used W*Q_pub = 32 (mental arithmetic with
  the wrong sign convention on Q = 16-24v); the exact computation gives
  -128. The fail-closed gate caught it. Lesson: pin values only from
  machine output, never from mental arithmetic.

## K8406 correction

K8406's scope line "全整数 a ≥ 2" is corrected in-place (a >= 4 for the
published formula) with a pointer to K8423; relation "refined-by K8423"
added. The published machine evidence (G1 a >= 6) was always inside the
valid domain, so no published gate result is invalidated. T2/T3-THRESHOLD
(a >= 6 claims) and the corollaries are unaffected.

## Next candidates (for later sessions)

- TT-POSITIVITY t >= 4 (Q_{a,t} sign analysis; t=4 is cubic, t=5 quartet
  regimes in K8414; general t via Q-LEAD structure).
- K-EXACT-FIXED k=7 (0820z lane in flight, avoid).
- v4low j=13 (0745z lane in flight, avoid).
- R_j a-root law explanation (structural, independent of both lanes).
- The K8419 duplicate renumber at integration time.

11x11 empty board remains UNKNOWN; verdicts not consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
prerogative; check.py/build.py not run (PC unreachable, scheduled task).
