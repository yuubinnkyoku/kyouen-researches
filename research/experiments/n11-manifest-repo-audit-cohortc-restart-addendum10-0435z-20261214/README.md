# cohort C manifest-repo audit — restart addendum 10 (0435Z, 2026-12-14, long-term lane)

Same-day continuation of addendum 9 (commits 9ad72722 / 73d51aa7 /
b0a08dbd). This stretch completed the idx 183 variant-D re-audit
(305/305) and closed idx 183 as a manual bulk variant-D closure;
idx 184 (276 rows, nested-manifest form) was opened and parked at
2/276.

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts,
not win/loss distance.**

## idx 183 (dimensional-circle-kyouen-20261206) — closed (manual bulk variant-D)

- All 305 manifest rows carry the literal `*./` path prefix
  (VARIANT-D); the runner's kitDir join deterministically 404s, so
  a runner closure would cost ~1,525 gateway fetches for zero
  verification content. Closed instead by the completed variant-D
  re-audit (output/variant-rows-idx183-vd.json, 305/305):
  **296 OK + 5 MISMATCH + 4 TOOLARGE-UNVERIFIED**.
- **FINDING C9 instances #7-#11 (wrong-at-publish, one-step
  rotation of the sidon pin list)**: the five
  output/sidon/sidon_dN_witness.json rows (N=6..10) each carry a
  pin that is the real sha256 of another member of the same
  family — d6's content hashes to the pin listed for d10, d7's to
  the pin listed for d6, d8's to d7's, d9's to d8's, d10's to
  d9's. The pins already had these values at the first manifest
  commit that included them (a2e0c325, 2026-12-06T19:45:40Z, one
  minute after the files' single commit 7ed1c262 at 19:44:26Z):
  the pin list appears to have been generated from a
  one-step-rotated enumeration of the witness family. Owner
  action: repin the 5 sidon rows.
- **4 TOOLARGE-UNVERIFIED**: output/cat_2_6_9.json (1,186,304 B),
  output/cat_2_7_10.json (2,588,900 B), output/cat_2_7_8.json
  (1,390,631 B), output/cat_2_7_9.json (1,931,957 B).
  get_file_contents refuses >1MB files, open_url truncates
  ~32KB, and no other fetch route exists in this environment;
  provenance (size, git blob sha where available) is recorded
  per-row in the re-audit file. The owner can verify these four
  locally against the pins.
- Runner-level ledger (output/audit-rows-idx183.jsonl): all 305
  rows recorded as MISSING-by-artifact (2 were fetched by the
  runner before parking); the real verification content is the
  variantReaudit block in the same file.

## idx 184 — open, partial (2/276)

Nested-manifest scope: the kit path is
`research/experiments/dimensional-circle-kyouen-20261206/output`
(manifest at .../output/MANIFEST-sha256.txt). Per-row state is
persisted outside this kit (cc-rows/0184.json); resume from
output/state-cohortc-v2-0435z.txt.

## Files

- `output/audit-rows-idx183.jsonl` — idx 183 final (manual bulk
  closure + full variantReaudit).
- `output/variant-rows-idx183-vd.json` — variant-D re-audit rows,
  305/305 complete (supersedes the 48/305 partial published in
  addendum 9).
- `output/state-cohortc-v2-0435z.txt` — done idx list (151),
  heavy list (33), partial idx 184. Resume point.

done 151/309, heavy 33 deferred, idx 184 partial 2/276.
