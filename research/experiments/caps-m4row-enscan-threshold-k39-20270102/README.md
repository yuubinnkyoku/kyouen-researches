# caps-m4row-enscan-threshold-k39-20270102

Pre-publication extension of the single-scalar threshold program (K8490/
K8491/K8492/K8495/K8497/K8498) to k = 39, before any T39-EXACT kit exists.
The k = 39 en_scan table is computed here for the first time in any form,
by two independent paths (Newton-form model vs direct evaluation), with
zero mismatches over N = 55..103.

## Contents

- `scripts/threshold_k39_scan.py` — the kit. Gates P0/P1/A1..A6/B1/D1..D4/G8,
  exact rational arithmetic throughout, fail-closed (exit 1 on first failure).
- `output/threshold_k39_report.json` — the ALL PASS report (18881 checks),
  including the full k = 39 model table and jmax census dumps.

## Run

    python3 scripts/threshold_k39_scan.py <repo_root>

where `<repo_root>` is a checkout of kyouen-researches containing the
published T35-EXACT kit (pinned by git blob SHA in P0).

## Headline results

- a0(39) = 142, a0(40) = 146; first pass N = 103 = a0(39) - 39; 792 bad
  entries; two-path agreement 0 mismatches.
- f(55) = 12 for the third consecutive k (shift constant 49-k -> 50-k ->
  51-k); row 11 clean at the canonical base but the break is base-relative
  (row 11 fails at N=55 for bases <= 100, with pinned counts 15/12/9/7/4).
- Head-row LATE COLLAPSE: row 12 holds the full staircase count 29 through
  N=57, collapses to 4 at N=58 (exit 59); dip depth -25, a new program
  record. Two marginal-head modes now catalogued: entry-marginal (k=37)
  and exit-collapse (k=39), both odd k, both row 12.
- Census: violations rows 24..37, jmax = k-i, lo(39) = 24 (+1/k trend
  resumes); the [k-14, k-2] band law breaks at the canonical base for the
  second consecutive k (row 24 near-tie, gap ~ 4.3e-4).
- Identical stalls 18 (new record), including the first run of two
  consecutive window-start stalls (N=55, 56); deviant 3; start gap 4;
  solo type at N=102 {38:3} (parity alternation, 8th consecutive k);
  dips (58,12), (61,13), (71,17) all at N = exit-1.
- Two-reading census: j0-early EMPTY at k=39 (all 3 split rows dip-type);
  transition band [22,23,24] width 3; tie identity base-invariant
  (15/15 bases).
- Base sensitivity (K8498 study extended to k=39): verdict/exit plateau at
  bases 110..150 (narrower than k=38's 90..200); high bases 160/200 lose
  the two head dips; lo-row flips at every k=35..39.
- G6 row-0 truncation soundness lemma for the future T39 kit proved in
  advance (LP > 38*LS, 361/354 bits; 5th consecutive k).

## Provenance

The engine is the published T35-EXACT kit script, pinned by git blob SHA
(see P0 in the report). Re-running the kit reproduces the report
byte-identically. Tampering with any pinned value (a0, first pass, bad
count, census band, f55, stall lists, dip shapes, lo flips, G6
certificate) is detected (exit 1).
