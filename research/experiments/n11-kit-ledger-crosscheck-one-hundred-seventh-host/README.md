# n11 107th host (audit-only): second-host re-run of the 106th scripts + full-backlog kit<->ledger cross-verification (172 rows)

Date: 2026-12-04. Host: 107th long-term-lane execution, audit-only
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

1. **Second-host re-run of the 106th's scripts (both unchanged).**
   `backlog-prediction-ledger-one-hundred-sixth-host.py` (blob
   `f729998b`) re-run against freshly fetched, git-blob-sha1-verified
   bytes: the 175-row `prediction-ledger-529-703.csv` is
   **byte-identical**; the stdout report is identical except the one
   expected host-dependent line (the output path); the `--score` demo
   is identical except the score-input path line.
   `ledger-legal-covariate-addendum-one-hundred-sixth-host.py`
   (blob `54a10d0c`): output **byte-identical**, FAILURES: 0. The
   106th's ledger and addendum are now second-host-verified.
2. **New: end-to-end kit verification for the whole backlog.** All
   **172** engine input CSVs across the four kits (99th: 529-544,
   102nd: 545-597 and 598-650, 100th: 651-703) are reconstructed
   from their publication commits and verified against their
   manifest/sha256 lists at HEAD state. For the 102nd kits the
   post-61e47563 newline repair is re-derived (the 599f31fa bytes
   lacked trailing newlines, r545 had an extra blank line; the
   manifest sha256 lines were computed on the repaired bytes and
   were NOT touched by 61e47563) - all 103 match. The 99th (16) and
   100th (53) kits verify directly. r580/r628 kit inputs remain
   byte-identical, blob `bfaa04c5` (the cross-battery determinism
   checkpoint).
3. **New: kit <-> facts <-> ledger identity for all 172 rows.** The
   50 13758-battery kit rows are exactly the ledger's 13758-battery
   rows; the 53 14103 kit rows are exactly ledger rows 598-650;
   every kit input line is byte-equal to the 99th frontier line for
   its row; (lo,hi,legal) - plus s5 where a manifest carries it -
   agrees across kit, facts CSV and ledger row. Kit coverage is
   exactly the 172 not-yet-gate-measured rows (175 minus winrows
   574/582/585). A measurement host can now treat "kit input ->
   facts row -> ledger prediction" as one wired chain for every
   row it will run.
4. **New: independent recomputation of every numeric ledger cell.**
   A structurally different implementation (csv.reader parsing,
   explicit-sum OLS, independent LOO loop) re-derives the 36-pair
   sample, the published fit (1.1229 / -0.01657), the LOO envelope
   (0.0191), and **922 numeric cells** of the published 175-row CSV:
   **0 mismatches**. The dedup-adjusted backlog (606M gate/pass) and
   all escalation flags (robust 30M {608,611,617}, borderline
   {616,644}, 13758 all-15M) replicate.
5. **New: score-path detection power.** The r580 determinism
   checkpoint reproduces (measured 2,208,019 vs predicted 2,206,495,
   dev +0.07%, inside the LOO band), and a +10% tampered measurement
   (2,428,821) scores OUTSIDE the LOO band - the ledger's --score
   path does not just accept numbers, it detects this-size
   corruption. Negative controls on all three layers (kit sha256,
   facts identity, ledger cells) fire as designed.

## Files

- `reaudit/scripts/independent-kit-ledger-verification-one-hundred-seventh-host.py` -
  the verifier (pure python3, reads a repo checkout: the four kits,
  the facts/frontier/premeasure CSVs and the 106th's ledger)
- `reaudit/output/independent-verification.txt` - its output
  (FAILURES: 0)
- `reaudit/output/audit-logs.txt` - fetch-back record (git blob
  sha1 for every artifact and input), second-host re-run record,
  main-movement sweep

## Next candidates (unchanged, measurement-host-bound)

1. rows 529-544 measurement (12643 completion; kit verified this host)
2. 13758 gate battery 50 rows (r580 = determinism checkpoint)
3. 14103 WIN candidates 11 rows (30M reserved for 608/611/617;
   616/644 run at 15M first, escalate only on cap)
4. 14103 LOSS + fresh 648/650
5. 16513 rows 651-703 (kit verified this host)

## Addendum (same session): fourth/third-host re-runs of the 104th/105th scripts

The six gate-raws/calibration/premeasure-raws inputs not already in
this host's Section A were fetched from their own publication
commits and blob-verified against the 106th's audit log (6/6
match; `gate-raws-520-528.txt` lives on page 2 of its commit's
96-file list). The 104th script's current (fixup, `8803d073`)
version was re-derived by applying `c1ba07db` to the `fe02f056`
version. Unchanged re-runs against the blob-verified tree:

- `gate-cost-preview-one-hundred-fourth-host.py`: byte-identical to
  the published `gate-cost-preview.txt` (`666bd29b`) - the 104th's
  preview is now **fourth-host-verified** (104 -> 105 -> 106 -> 107).
- `independent-gate-cost-verification-one-hundred-fifth-host.py`:
  byte-identical to the published output (`df39fe21`), FAILURES: 0 -
  the 105th's verifier is now **third-host-verified**.
- `throughput-magnitude-addendum-one-hundred-fifth-host.py`:
  byte-identical to the published output (`c1ac16d6`), FAILURES: 0 -
  the 105th's addendum is now **third-host-verified**.

Rerun outputs are kept under `reaudit/output/rerun-*.txt`; the
audit-log addendum is Section F of `reaudit/output/audit-logs.txt`.
Nothing about the 11x11 verdict changes: **UNKNOWN**.
