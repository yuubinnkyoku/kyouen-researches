# n11 109th host (audit-only): second-host verification of the 108th kit + independent statistical recheck

Date: 2026-12-04. Host: 109th long-term-lane execution, audit-only
(no compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements; everything
below is machine-verified arithmetic on published bytes only.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What this host did

1. **Second-host byte verification of the 108th kit.** The 108th
   script (blob `291f9f62`) re-run UNCHANGED against freshly fetched,
   git-blob-sha1-verified inputs reproduces the published
   `transfer-holdout-report.txt` (md5 `629f761c...`) and the 71-row
   `prediction-addendum-529-703.csv` (md5 `76f83610...`)
   **byte-for-byte**, twice in a row (determinism check). The 108th
   kit had been single-host; it is now second-host-verified.
2. **Independent reimplementation of every 108th statistic.** All
   numbers recomputed from the same primary CSVs by structurally
   different code: Pearson-form OLS instead of centered-sum slope,
   bisect-ECDF KS instead of full rescan, a `random.Random` 13-of-51
   subset bootstrap (seed 109) instead of the 108th's LCG shuffle,
   regex parsing of the published report. The published report
   checks clean (0 discrepancies) and ALL 71 addendum rows x 15
   numeric cells match the independent recompute exactly: holdout
   coverage 56.8/90.6/78.4%, median-ratio range [0.816, 1.280],
   LOO 46.8/76.6%, lc80 0.849 (coverage 81.1%), transfer residuals
   worst 0.0030 vs envelope 0.0191, battery 323M [264M, 414M],
   escalation 2.8%/5.9%, P(0)=0.218.
3. **Independent bootstrap agrees on the 648/650 conclusion.** With a
   different RNG and a subset scheme (same null distribution), p =
   0.257 vs the published LCG p = 0.271 - the 105th/106th high-legal
   point stays within noise. Two independent implementations, same
   verdict.
4. **New source checks the 108th left implicit.**
   - The r529 watch-flag value 10,897,398 was hardcoded in the 108th
     script; here it is verified against its actual source, the
     recovered premeasure CSV (single-pass row, B pass missing), and
     its p81 position in the 37-row class history is recomputed.
   - The 106th ledger's basis partition is confirmed exactly:
     101 MEASURED_THIRD + 3 ALREADY_GATE_MEASURED (rows 574/582/585)
     + 16 HEURISTIC_12643_TRANSFER + 2 HEURISTIC_14103_HIGHLEGAL +
     53 BOUND_ONLY = 175, and the addendum's 71 rows are EXACTLY the
     16+2+53 non-measured rows; legal agrees across
     facts/ledger/addendum on all 175 rows.
   - Observations (not defects): the 108th script defines a FRONT
     constant it never reads, and it fetched but never opened the
     recovered premeasure CSV (hence the hardcoded watch value).
5. **Negative controls re-fired independently**: a tampered addendum
   cell, a tampered ledger third, and a tampered report number
   (78.4 -> 78.5) are each caught by this host's own verifiers.
   FAILURES: 0. Two consecutive runs of this host's script are
   byte-identical.

## Files

- `scripts/independent-recheck-one-hundred-ninth-host.py` - the
  independent verifier (pure python3; reads the same primary CSVs as
  the 108th plus its published report/addendum/script as verification
  targets)
- `output/independent-recheck-report.txt` - its output (FAILURES: 0)
- `output/audit-logs.txt` - fetch-back record (git blob sha1 for every
  input), second-host re-run record, determinism record

## Next candidates (unchanged, measurement-host-bound)

1. rows 529-544 measurement (12643 completion; score against the
   now twice-verified addendum bands)
2. 13758 gate battery 50 rows (r580 = determinism checkpoint)
3. 14103 WIN candidates 11 rows (30M reserved for 608/611/617;
   616/644 run at 15M first, escalate only on cap)
4. 14103 LOSS + fresh 648/650
5. 16513 rows 651-703 (battery pre-registration [264M, 414M] is now
   second-host-verified; a measured total above 414M falsifies the
   transfer)

## Disclosure

check.py/build.py not run (sandbox has no repo-wide uv environment;
no knowledge items changed - n11-lane experiment/log files only).
