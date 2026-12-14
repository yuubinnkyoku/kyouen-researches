# cohort C manifest-repo audit — restart addendum 9 (0405Z, 2026-12-14, long-term lane)

Same-day continuation of addendum 8 (commits 4e9d61bf / e80eb5f1 /
1d268c42 / 23329928). Runner unchanged. This stretch closed idx 182
and opened the largest scope so far (idx 183, 305 rows, variant D).

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts, not
win/loss distance.**

## idx 182 (design-parity-census-20261129) — closed

- Runner: 33 rows = 26 MISSING + 7 OK-EMPTY. All 26 MISSING are
  false: the manifest pins paths with a literal `*` prefix (no
  `./`), a new sub-variant of the D family (**VARIANT-D2**).
- D2 re-audit (strip `*`, fetch kit-relative): **24 OK + 2
  MISMATCH**.
- **FINDING C9 instances #5/#6 (wrong-at-publish content pins)**:
  output/census_w24_s6_raw.json (pin 707c1d62... vs got b743e229...)
  and output/verify_structures.json (pin fb42fc1e... vs got
  217af42a...). Single commit a782ba4e (2026-11-28T16:12:13Z, the
  same commit that published the manifest); sha256(file+newline)
  does not match either, so not the C8 transport class. Owner
  action: repin or annotate.
- Large-row note: reference/k1381_maxcaps_61666.txt (650,771 B,
  CRLF) — in-sandbox sha256 of the full fetched text matched the
  pin. **The tmp-large/ disk copy is invalid: write_file normalizes
  CRLF->LF on new files (589,105 B on disk).** Disk copies of CRLF
  files must not be hashed for verification.

## idx 183 (dimensional-circle-kyouen-20261206) — open, partial

- 305 manifest rows, **all `*./`-prefixed (VARIANT-D)**, 0 unparsed,
  0 empty pins. Kit payload ~14 MB across 166 output files (12
  files >300KB, largest cat_2_7_10.json 2,588,900 B).
- Runner closure would cost ~1,525 gateway fetches (5 per
  false-MISSING row) for zero verification content; the runner is
  parked at 2/305 rows pending the variant re-audit + a manual
  bulk-closure decision (documented when it closes).
- Variant-D re-audit progress: **48/305 rows verified, all OK** so
  far (per-row persisted; resumable). Files above ~600KB blow the
  sandbox 16MiB program limit when hashed in-program (the pure-JS
  sha256 builds a full byte array); those rows are verified in
  dedicated minimal programs or externally, with the CRLF caveat
  above.

## Files

- `output/audit-rows-idx182.jsonl` — idx 182 final (with
  variantReaudit + classifications).
- `output/variant-rows-idx182-vd.json` — D2 re-audit rows (26).
- `output/variant-rows-idx183-vd.json` — D re-audit rows (48/305,
  partial, resumable).
- `output/state-cohortc-v2-0405z.txt` — done idx list (150), heavy
  list (33), partial idx 183. Resume point.
- `scripts/variant-verify-d2.js` — new: generalized `*` /
  `*./` prefix stripper (supersedes the addendum-8 `*./`-only
  stripper for future scopes; addendum-8's file is unchanged).

## Cumulative cohort C v2 state

done 150/309 scopes, 33 heavy deferred, idx 183 partial. Cumulative
MISMATCH: C7 (idx 100) + self-pins idx 150/152/153/161/162/168 +
C9 content pins (idx 157 x2, idx 168 x2, idx 182 x2) + C10 stale
pin (idx 166). FINDING C8 repaired (0153z). Cumulative MISSING: 23
(FINDING C2) + idx 170 README2.md. Variants A/B/C/D/D2 resolved or
in progress.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). No verdict consumed; WIN/LOSS
adjudication is chain-owner only. check.py/build.py not run (no repo
checkout, scheduled-task convention).

## Resume

Next session: rebuild from
`output/state-cohortc-v2-0405z.txt` (or live sandbox
/home/user/n11audit6/), resume the idx 183 variant-D re-audit at
row 49/305 (variant-rows/0183-vd.json), then decide the manual
bulk-closure for the runner ledger, then idx 184+. Heavy kits after
the light pass.
