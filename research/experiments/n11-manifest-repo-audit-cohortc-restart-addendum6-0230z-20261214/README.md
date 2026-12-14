# cohort C manifest-repo audit — restart addendum 6 (0230Z, 2026-12-14, long-term lane)

Same-session continuation of the 0153z addendum-5 kit (commit
18be5a0f). After the first publication the runner continued from idx
137 to idx 151. Runner unchanged (addendum-3 runner4.js, BASE path
constant only). **One new finding (FINDING C8) was detected,
repaired in-session, and re-audited clean; one FINDING C7-class
instance (idx 150) and one new manifest format variant (VARIANT-C,
idx 149) were recorded.**

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts, not
win/loss distance.**

## Session progress (idx 137 -> 151)

- **15 scopes closed**: **225 rows = 216 OK + 13 UNPARSED (all
  unpinned informational header lines) + 1 MISMATCH (manifest
  self-pin) + 0 MISSING**.
- idx 137-141, 143, 148, 151: all rows OK (20/12/5/20/13/28/3/35).
- idx 142 (24m-forbidden-quad-classification-20261209): first audit
  closed 13/13 MISMATCH -> **FINDING C8** (below) -> repaired ->
  re-audited 13/13 OK. The published rows file records the
  post-repair audit.
- idx 144-147: UNPARSED rows are unpinned manifest header lines
  (title / "All paths relative to..." / "Generated:..."), no pins
  to verify; all pin rows OK.
- idx 149 (ag23-hesse-independent-verification-20261128): manifest
  uses a new format variant — **VARIANT-C: literal algorithm prefix
  `sha256  <pin>  <path>`** — 3/3 rows UNPARSED by the standard
  parser, **re-verified by variant parse: 3/3 OK** (rows in
  output/variant-rows-idx149.json). Extends the FINDING C6 variant
  family (A: path-first, B: repo-rooted, C: literal-prefix).
- idx 150 (ag2q-complete-cap-minima-20261129): **FINDING C7-class
  instance #2** — the manifest contains a row pinning itself (pin
  adfc60a5... vs actual 1ef440b7...; commits c998ea33 + ed0a4ee5,
  both 2026-11-29T03:19Z, so wrong-at-publish). A manifest cannot
  contain its own correct sha256 (self-referential impossibility,
  same structural note as FINDING C7 / idx 100). Other 27 rows OK.
  Owner action: remove or annotate the self-row.

## FINDING C8 (new, detected + repaired + re-audited this session)

`research/experiments/24m-forbidden-quad-classification-20261209/`
(K1943, published in single commit 871c402f, 2026-12-09): **all 13
files** in the kit hashed differently from their MANIFEST pins.
Root cause identified exactly: **every file was pushed with its
final trailing newline stripped** (the bash stdout round-trip
transport defect class already documented at the 2212z capfilter
repair, commit 68c0f739). Verification pre-repair: sha256(fetched +
"\n") == manifest pin for **13/13 rows**; sha256(fetched) != pin for
13/13; no other difference. The MANIFEST pins were correct on the
originals; the published files were the damaged side.

Repair: commit 96359ac1 (this session) re-pushed all 13 files with
the trailing newline restored; pre-push check confirmed
sha256(fixed) == pin for all 13. Post-repair re-audit of idx 142:
**13/13 OK, 0 MISMATCH**. FINDING C8 is CLOSED. No data, verdict,
or measurement content was affected (the newline is not part of any
parsed content).

## Files

- `output/audit-rows-idx137-151.jsonl` — per-scope final results
  (15 scopes; idx 142 rows are the post-repair re-audit).
- `output/variant-rows-idx149.json` — VARIANT-C re-verification
  rows for idx 149 (3/3 OK).
- `output/state-cohortc-v2-0230z.txt` — done idx list (119),
  heavy list (33), partial idx 152 (2/22). This is the resume point.
- Runner: byte-identical to addendum-3's `scripts/runner4.js`
  (BASE path constant only). No logic changes this stretch.

## Cumulative cohort C v2 state

done 119/309 scopes, 33 heavy deferred, idx 152 partial 2/22.
Cumulative MISMATCH: FINDING C7 (idx 100) + idx 150 self-pin (both
owner-action) + 0 others (FINDING C8 repaired). Cumulative MISSING:
23 (FINDING C2) + 0 this stretch. FINDING C6 variants: A/B resolved
(addendum 3), C resolved here (idx 149).

## Epistemic state

11x11 empty board UNKNOWN (unchanged). No verdict consumed; WIN/LOSS
adjudication is chain-owner only. check.py/build.py not run (no repo
checkout, scheduled-task convention).

## Resume

Next session: rebuild from `output/state-cohortc-v2-0230z.txt` (or
live sandbox `/home/user/n11audit5/`), resume at idx 152 row 3/22,
then idx 153+. Variant-re-verify any scope closing at 100%
UNPARSED/MISSING (variants A/B: variant-verify.js addendum 3;
variant C: literal-prefix parse as in idx 149). Heavy kits after the
light pass.
