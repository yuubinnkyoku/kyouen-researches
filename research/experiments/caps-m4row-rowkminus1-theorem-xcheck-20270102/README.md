# caps-m4row-rowkminus1-theorem-xcheck (2027-01-02, 0610z long-term lane)

Independent third-party xcheck of K8500
(`caps-m4row-rowkminus1-theorem-20270102`, commit f27c59a4b6, 0545z
fast lane): the universal closed-form theorem for the last en_scan
row (family row k-1) of the caps m4 threshold program.

The independent engine is **evaluation-based**: every polynomial
object (NumL, W, Q_t, R_k, R'_{k-1}) is reconstructed by exact
pointwise evaluation + Newton divided differences.  No
coefficient-list polynomial algebra, no import of the published kit
code — a different algorithm from the published kit and from the
t35 module's `Q_of`.  Fail-closed; report json to stdout; STATUS to
stderr; exit 1 on any mismatch; deterministic byte-identical rerun.

## Recorded run

**PASS, 475,425 checks, ~1m36s**, rerun byte-identical
(md5 `3353d95fc91412912108a2d5bfc660b3`).

```
python3 scripts/xcheck_rowkminus1_indep.py <repo_root> \
    research/experiments/caps-m4row-enscan-threshold-k39-20270102/output/threshold_k39_report.json
```

`<repo_root>` needs the published kit, the blob-SHA-pinned t35
script and entrans json (as in the K8500 kit), and the published
k39 threshold report (X9 input) at their repo paths.

## Layers (all PASS)

- **X1 provenance**: kit MANIFEST sha256 3/3; dependency git blob
  SHAs 2/2 (t35 script `3f36104f…`, entrans json `707dcae7…`).
- **X2 published verifier re-run**: PASS 478,353 checks ~1m44s,
  stdout byte-identical to the published
  `output/rowkminus1_report.json`, md5
  `1977dc5650dfb988edd8c6de4172825c`, rerun identical.  Recorded
  here as a pinned literal (the rerun itself was executed by this
  lane in this session).
- **X3 NumL formula vs published module**: 210 pointwise
  evaluations of the K8406 numerator (transcribed from the
  published formula, evaluated pointwise) match the blob-SHA-pinned
  t35 module `NumL_poly` exactly (a=7..55, t=1..a-1, x=0..14).
- **X4 Lemma A (lead law)**: x^a-coefficient 0 and x^{a-1}
  coefficient `3*t^a*(a-5)` read off by divided differences, 534
  points: grid t=1..45 with a-offset from the published grid, PLUS
  extension points a=64..200 (outside the kit's a<=57 grid).
- **X5 division + lead(Q)**: `deg(Q)=t-1`, `lead(Q)=3*t^t*(a-5)`
  by interpolation, and the identity `NumL = Q*W` re-verified at
  a+1 points per (a,t) (proves the polynomial identity), 27 points
  including (90,45).
- **X6 Theorem ROW-KMINUS1 closed forms**: `P_{k-1}=3*k^k*(a-5)`,
  `S_{k-1}=3*(k-1)^k*(a-5)` by s-interpolation of `R_k` /
  `R'_{k-1}` — an extraction path independent of the kit's
  subst_lin identities — 229 points, k=3..45 plus extension
  k=46,48,50,52 (a up to a0(52)+4 ≈ 262).
- **X7 C1/C2 tie identity**: Newton rows (forward differences via
  divided differences) equal
  `[3k^k(B-5), 3k^k, 0…]` / `[3(k-1)^k(B-5), 3(k-1)^k, 0…]` and
  `t_{k-1,0}=t_{k-1,1}=((k-1)/k)^k` exactly, k in
  {28,33,38,41,44,45} x 4 bases each (bases offset from the
  published sweep).
- **X8 C3/C4 failure-set law**: nbad(row k-1) = 3 iff
  `k^(N+k-1) < (k-1)^(N+k)`, two paths (closed-form model +
  direct from independently evaluated P/S), k=28..45 at 6 N
  points each including the boundary pins NEXP-2, NEXP-1, NEXP
  and the **NEXP+1 extension** (passes there too).
- **X9 C4 vs published data**: k=39 en_scan row 38 counts
  recomputed from scratch (independent P/S values at base
  B=a0-2=140) match the published `model_table_39` row 38 for
  **every N in the window 55..103** (49 values: count 3 through
  N=102, first pass at N=103 = a0(39)-39); N=102/103 literals and
  the published first_pass flag re-confirmed.
- **X10 C5 + no-tie**: `a0(k)` two-condition == one-condition and
  `k^(M-1) != (k-1)^M`, k=3..80 (**extension** beyond the kit's
  k<=45).
- **X11 published prelim literals**: a0(38..46) =
  137,142,146,151,156,160,165,170,175 (the k45 prelim's a0(46)=175
  included), k=41 terminal run [105,109] ends at NEXP-1, k=44 run
  [117,120], k=45 first pass 125 = a0(45)-45 (commit df7ac23e).
- **X12 tamper**: 7/7 internal literals detected (lead off-by-one,
  P wrong root, tie exponent, failure off-by-one, C5+1, k39 table
  count, no-tie fake) + 2 external blob tampers (t35 script,
  entrans json) both flip the published verifier to exit 1 at P0.

## Independent observations (finite, recorded)

- **Domain boundary of Lemma A is exactly right**: at a=3 the
  quotient degree EXCEEDS t-1 (e.g. Q_of(3,2) has degree 3) and at
  a=5 the lead degenerates (3t(a-5)=0, degree collapses), while
  a=4 satisfies both the degree and the lead law for all t (all
  machine-checked against the published module).  The kit's a>=6
  domain is safe; a=4 works but is outside the hand proof.
- DIV-UNIV exact division held at every a=2..7 probed (the degree
  anomalies above do not affect exactness), consistent with K8423.
- The published G2 grid includes points outside Lemma A's domain
  (e.g. (k=3,a=4)); the closed forms still held there per the
  published kit's own run.  This xcheck verifies the in-domain
  (a>=6) grid plus extensions.

## Limits

- Universal claims remain hand proofs; this xcheck machine-verifies
  them by a different algorithm on the recorded grids plus
  extensions (Lemma A to a=200, closed forms to k=52, C5/no-tie to
  k=80, NEXP+1).
- X9 covers one published en_scan table (k=39); other k tables were
  not re-derived here (the k38/k36-37 kits' tables remain
  kit-verified only).
- check.py/build.py not run (PC unreachable, scheduled task); the
  generated-area rebuild is deferred to integration as usual.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; WIN/LOSS
  adjudication is the chain owner's prerogative.
