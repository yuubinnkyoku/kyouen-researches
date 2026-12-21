# n11 105th host (audit-only): second-host verification of the 104th's gate-cost preview + magnitude-conditioned ratio model (refined 30M set: r608/r611/r617)

Date: 2026-12-04. Host: 105th long-term-lane execution, audit-only
(no compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements; everything
below is machine-verified arithmetic on published bytes only.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What this host did

1. **Second-host re-run of the 104th's gate-cost preview.** The
   104th's `gate-cost-preview-one-hundred-fourth-host.py` was
   re-run unchanged against freshly fetched, git-blob-sha1-verified
   bytes: output **byte-identical** (diff) to the published
   `gate-cost-preview.txt`. The 104th's preview is now
   second-host-verified.
2. **Independent implementation** (new script, deliberately
   different structure: one generic raw parser with per-line layout
   auto-detection, integrated per-row CSV cross-checks): reproduces
   every published number - 42 gate rows / 168 passes 4/4
   node-exact, throughput 98,770 nodes/s, ratio min 0.8446 /
   median 0.8677 / max 0.8842 over 36 clean pairs, all three
   budget estimates, the five-row 30M set, the 13758 "none"
   result. FAILURES: 0. Two negative controls (tampered raw node
   count, tampered CSV value) are both caught.
3. **New: the gate/third ratio is not magnitude-free.**
   Pearson(ratio, ln third) = **-0.84** over the 36 clean pairs
   (-0.83 within class 12643 alone): the ratio drifts DOWN as rows
   get bigger. Fitted line ratio(t) = 1.1229 - 0.01657 ln(t)
   (ratio 0.8558 @10M, 0.8443 @20M, 0.8386 @28.3M).
   **Held-out validation** on the six rows the 104th had to exclude
   (504/508/509/517/518 capped->30M reruns, 574 clean @30M): all
   six observed ratios (0.8334-0.8591) lie below the clean-sample
   median and within +-0.013 of the fitted line.
4. **New: refined falsifiable 30M-escalation predictions.** The
   104th's median-based set {r608, r611, r616, r617, r644} splits
   into: **30M needed for r608 / r611 / r617** (conditioned
   estimates 23.75M / 17.00M / 15.74M; also robust across the whole
   observed ratio band) and **r616 / r644 predicted to fit under
   15M** (conditioned 14.83M / 14.78M, ~1.5% margin - genuinely
   borderline). 13758 battery: no 30M row at any observed ratio
   (max conditioned 12.83M at r597). Budget impact is small: the
   conditioned battery estimates are only 0.6-2.0% below the
   median-based ones (2.81h / 1.30h / 2.72h).
5. **New: free determinism checkpoint.** 13758 gate-battery row 580
   (key_lo 1189231845321998368, legal 82) already has published
   two-impl numbers - gate 2,208,019 4/4 node-exact @15M (95th-host
   raws, recovered in the 97th kit) and third pair 2,511,005 clean
   @15M. The 102nd-kit input r580.input.csv carries the same key_lo,
   so the battery run must reproduce both node-exactly or something
   is wrong. This is the only row inside the ready-to-run backlog
   with an existing published 4/4 gate measurement.
6. **New: fresh-row planning heuristics** (labeled heuristic, not
   measurement): rows 530-544 legal distribution (med 87) is close
   to the class-12643 history (med 89); typical-of-class third
   ~74M (~0.14h) + gate ~0.68h. Rows 648/650 both have legal 100,
   the top of the class-14103 range; high-legal class rows (n=13)
   have third median 6.78M (vs class 6.32M) - typical-of-high-legal
   ~13.6M for the pair. 16513 rows 651-703 (x53): no class history;
   only the 104th per-row bound applies (15.41M nodes/pass gate,
   ~624 s/row). Caveat: coordinator-selected rows may be atypically
   hard; legal is only a weak cost predictor (Pearson(ln third,
   legal) = 0.50 in 12643).

## Contents

- `reaudit/scripts/independent-gate-cost-verification-one-hundred-fifth-host.py`
  - the independent verifier + new analyses (published bytes only,
    no verdict logic). FAILURES: 0 on main bytes.
- `reaudit/output/independent-verification.txt` - its final output.
- `reaudit/output/rerun-gate-cost-preview-104th-script.txt` - the
  unchanged 104th-script re-run (byte-identical to the published
  output).
- `reaudit/output/audit-logs.txt` - fetch-back record (16 files,
  git blob sha1 verified), negative controls, parsing notes.

## Next-host guidance (run order unchanged, budgets refined)

1. 12643 rows 529-544 (kit: 99th host), then 13758 gate battery 50
   rows, then 14103 WIN candidates (run first), then 14103 LOSS +
   fresh 648/650, then 16513 rows 651-703.
2. Gate budgets: start at 15M everywhere; pre-budget 30M only for
   r608/r611/r617; run r616/r644 at 15M and escalate only if
   capped (conditioned prediction: they fit, ~1.5% margin).
3. Row 580 inside the 13758 battery is a free determinism
   checkpoint: gate 2,208,019 4/4 + third pair 2,511,005 must
   reproduce node-exactly.
4. The conditioned model is a prediction, not a measurement; the
   first measured 14103 gate row falsifies or confirms the
   magnitude-conditioned ratio (the 104th's 0.8677 median checkpoint
   stands, now with the drift hypothesis testable per row size).
## Addendum (same session): throughput-magnitude check

`throughput-magnitude-addendum-one-hundred-fifth-host.py` tests
whether either implementation's nodes/s depends on row size
(the 103rd/104th budgets both divide by a single observed rate):

- gate impl (168 raw passes): Pearson(nodes/s, ln nodes) =
  **-0.56**; fitted rate(n) = 169,101 - 4,431.61 ln(n) - rate
  falls ~10% from 2M-node rows (104.8k) to 24M-node rows (93.8k).
  Segment-corrected gate hours: 13758 battery -1.4%, 14103 WIN
  +2.0%, 14103 LOSS -0.3% - the 104th's single-rate budgets stand
  within +-2%.
- third impl (155 clean premeasure passes - the exact set behind
  the 103rd's 146,204 nodes/s, reproduced exactly): Pearson =
  **+0.03** - magnitude-FLAT; the largest rows (r608 28.3M,
  r611 20.1M) run at 131-139k nodes/s, same as small rows. The
  103rd's flat third budgets stand.
- host-effect caveat: the 97th-kit 30M rerun passes ran at
  51-61k nodes/s while the 96th premeasure ran 131-139k at LARGER
  magnitudes (same implementation, same memoPower=22) - a >2x
  host/load effect on wall time. Node counts, not wall seconds,
  are the only robust cost currency (corroborating the lane's
  node-exactness convention).
