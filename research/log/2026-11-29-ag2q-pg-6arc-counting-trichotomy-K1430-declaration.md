# Declaration: K1430 - PG(2,q) 6-arc counting theorem, q=8 orbit classification, AG(2,9) exhaustive 6-cap census

- single-owner lane (high-speed lane, this session), publish-then-execute
- HEAD pin at declaration time: `2cb6f9e03126febc819cf409dc0af8518d6cb270`
- experiment dir: `research/experiments/ag2q-pg-6arc-counting-trichotomy-20261129/`
- provisional K number: K1430 (main has K1429 as of HEAD pin)
- 11x11 standard empty board, 19 central-reply roots, two-stone root, third move,
  S2, and all closure classes remain UNKNOWN at all times; no verdict consumed.

## Pre-registered predictions

All values below are fixed before running the kit. Any deviation will be disclosed
in the completion log.

### Lemma A (per-5-arc extension structure, all q)

For every 5-arc A of PG(2,q) (q >= 4), with C its unique conic (5 points in
general position determine exactly one conic; nonsingular because a degenerate
member would force 3 collinear points):

1. union of the 10 secants of A has exactly `10q - 20` points;
2. valid 6th points (forming a 6-arc) number exactly `q^2 - 9q + 21`;
3. of these, `q - 4` lie on C and `(q - 5)^2` lie off C (the nucleus of C is
   among the off-conic ones when q is even);
4. on the 10 secants: the 5 arc points lie on exactly 4 secants each, exactly
   15 further points lie on exactly 2 secants each, no other point lies on
   >= 2 secants.

### Lemma B (lines met/avoided by a 6-arc)

Every 6-arc meets exactly `6q - 9` lines and avoids exactly `q^2 - 5q + 10`.

### Theorem 1 (closed form, all prime powers q >= 4; vacuous q <= 3)

    #6-arcs(PG(2,q)) = q^2 (q^3 - 1) * C(q+1,5) * (q^2 - 9q + 21) / 6
    #5-arcs(PG(2,q)) = q^2 (q^3 - 1) * C(q+1,5)
    #conics(PG(2,q)) = q^2 (q^3 - 1)

Pre-registered values:
- q=4: 168 (= number of hyperovals of PG(2,4), classical)
- q=5: 3,100 (= K1422 published exhaustive PG(2,5) 6-arc count)
- q=7: 1,094,856 (NEW; cross-check: 57 * 460,992 / 24 = 1,094,856, using the
  K1427 published exhaustive AG(2,7) 6-cap census 460,992 and Lemma B)
- q=8: 8,928,192 (NEW; cross-check: 73 * 4,158,336 / 34 = 8,928,192, using the
  K1429 published exhaustive AG(2,8) 6-cap census 4,158,336)
- q=9: 52,009,776 (NEW prediction; AG(2,9) 6-cap prediction 12,002,256 below)
- q=11: 913,438,680; q=16: 143,795,258,880 (bookkeeping only)

### Theorem 2 (q=8, PG-level class counts derived from published exhaustive AG census + Lemmas)

With classes: conic-type (6 points on a conic), hyperoval-type (contained in a
hyperoval, not conic-type), complete (PG-complete 6-arc):

- conic-type PG 6-arcs: 32,704 * C(9,6) = 2,747,136 = |PGL(3,8)|/6
  (single orbit; stabilizer = S3 on the complement triple, order 6);
- hyperoval-type: 73 * 1,919,232 / 34 = 4,115,904;
- complete: 73 * 959,616 / 34 = 2,060,352 = |PGL(3,8)|/8
  (|PGL(3,8)| = 16,482,816; predicted single orbit with stabilizer order 8,
  to be confirmed by stabilizer computation on the 5 published K1429 witnesses);
- sum: 8,928,192 (middle layer exactly 0 at PG level, inheriting K1429);
- machine check: 6-subsets of the 32,704 regular hyperovals (conic + nucleus):
  incidences 32,704 * C(10,6) = 6,867,840; deduplicated sets predicted
  6,863,040 (excess 4,800 = sum over sets of multiplicity - 1);
- conic 6-subsets: 2,747,136 incidences, predicted all distinct.

### Theorem 3 (AG(2,9) exhaustive 6-cap census, NEW exhaustive datum)

By Lemma C (PG <-> AG identity: #AG 6-caps = #PG 6-arcs * (q^2-5q+10)/(q^2+q+1)):

- #6-caps AG(2,9) = 12,002,256 (to be confirmed by exhaustive DFS);
- conic-type 6-caps = 58,968 * C(10,6) * 46/91 = 6,249,600;
- non-conic 6-caps = 5,752,656;
- prediction: every conic-type 6-cap is incomplete (the conic has 10 - u >= 8
  affine points, at least 2 outside S), and every non-conic 6-cap is complete;
  equivalently #incomplete 6-caps = 6,249,600 exactly (all conic-type) and
  #complete = 5,752,656 (all non-conic). This would verify the odd-q conjecture
  "incomplete 6-arc <=> contained in a conic" exhaustively for q=9, alongside
  the published q=7 (K1427: E6/P6 incomplete conic cuts; NC all complete) and
  the degenerate q=5 (all 6-arcs are conics, all complete).

### Calibration DFS (published exhaustive censuses, must reproduce)

- AG(2,5) 6-caps: 1,000 (complete 1,000) [K1423]
- AG(2,7) 6-caps: 460,992 (complete 271,656) [K1427]
- AG(2,8) 6-caps: 4,158,336 (complete 959,616) [K1429]

### Conic census (quadratic forms, machine)

- #conics = q^2(q^3-1) verified by exhaustive nonsingular quadratic form
  classification over all q^6 coefficient tuples for q in {4,5,8,9}.

### Structure sampling q=16, q=32 [HEURISTIC, disclosed]

Lemma A per-5-arc counts (q=16: 133 = 12 + 121; q=32: 757 = 28 + 729) verified
on samples; classification of off-conic extension points (nucleus / regular
hyperoval / complete / other) recorded as observation only, no universal claim.

## Plan

1. kit: exp_pg6arc.py (Python, deterministic seeds) + census_dfs.js (Node DFS)
   + verify_independent.py (independent second implementation) + fresh_run.sh
2. outputs to out/ as JSON; all checks pass/fail against the pre-registered
   values above; byte-reproducible.
3. completion log + K1430 knowledge item after fetch-back verification.
