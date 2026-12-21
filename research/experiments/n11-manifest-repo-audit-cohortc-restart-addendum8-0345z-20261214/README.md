# cohort C manifest-repo audit — restart addendum 8 (0345Z, 2026-12-14, long-term lane)

New session (sandbox reset again, 5th+ time; /home/user/n11audit5 was
gone). Environment rebuilt from published state only: addendum-7 kit
state (done 122, heavy 33, idx 155 partial 2/21), addendum-3 runner4.js
+ variant-verify.js (BASE path constant only, logic unchanged), and
the 2024z restart kit's sha256.js + cohortc-v2-worklist.tsv (FIPS
vectors abc/empty/fox all PASS before use). idx 155's two persisted
rows were lost with the sandbox; the deterministic refetch rebuilt
them (idempotent by design, 0 rows lost net).

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts, not
win/loss distance.**

## Session progress (idx 155 -> 181)

- **27 scopes closed**: runner-level **530 rows = 414 OK + 94 MISSING
  + 6 OK-EMPTY + 2 MISMATCH + 14 UNPARSED**. After variant re-audits
  the content-level truth is: **502 OK + 1 genuine MISSING + 6
  MISMATCH (4 wrong-at-publish content pins + 2 self/stale pins) +
  13 benign header-UNPARSED + 1 SELF row + 6 OK-EMPTY**.
- idx 155 (21 OK), 156 (15 OK), 159 (24 OK), 160 (8 OK), 163 (66 OK),
  164 (27 OK), 165 (25 OK), 167 (20 OK), 169 (5 OK), 172-179, 180, 181
  all clean.
- **VARIANT-D (new manifest format variant)**: idx 157
  (ag2q-methodology-20261129) pins paths with a literal `*./`
  prefix (29 rows: 23 non-empty-pin + 6 empty-pin). The runner's
  kitDir join makes all 23 false-MISSING; the new
  scripts/variant-verify-d.js strips the prefix and re-audits:
  **21 OK + 2 MISMATCH**. Variant family is now A (path-first), B
  (repo-root), C (literal "sha256 <pin> <path>" prefix), D ("*./"
  path prefix).
- **FINDING C9 (new): wrong-at-publish content pins** (not self-pins,
  not transport damage; single commit each, sha256(file+"\n") also
  checked and does not match, so not the C8 newline class):
  - idx 157 ag2q-methodology-20261129: output/board_census_ag2q8.json
    (pin 71364119... vs 432452e7...), output/checks_summary.json
    (pin ed04419b... vs e6204c33...). Single commit 2635cd93
    (2026-11-28T19:39:11Z). Owner action: repin or annotate.
  - idx 168 ag2q17-q19-k8-exhaustion-census-20261129: README.md
    (pin f36a1a8b... vs 78b3d060...), STATUS.md (pin b461a565... vs
    63e86fcd...). Single commit 6be12838 (2026-11-29T08:41:29Z).
    Owner action: repin or annotate.
- **FINDING C10 (new class): stale pin from post-publish edit** —
  idx 166 (ag2q13-childprofile-determinacy-20261128) COMPLETION.md:
  pin 0729b31e... matches the file **exactly as of the manifest's own
  last commit** (a7e1598d, verified by hashing the file at that
  commit), but COMPLETION.md was edited afterwards (eb4bcb36,
  2026-11-28T23:54:21Z, 2619 -> 4105 bytes) without a manifest repin.
  Distinct from wrong-at-publish: the pin was correct when published.
  Owner action: repin the row (content drift, not corruption).
- **FINDING C7-class self-pins #5/#6/#7**: idx 161 (pin 80486ea0 vs
  actual 1bfda124, single commit 4ac73cc0), idx 162 (annotated
  "(self)" row, pin 448f9991 vs 5204ddf2, single commit 82bc62bc),
  idx 168 ("SELF <pin>" unparsed row, pin c19f36d9 vs 94281dd9,
  single commit 6be12838). All wrong-at-publish, self-referentially
  unverifiable in principle. Owner action.
- **idx 170 (baer-partition-q11-q13-20261128): README2.md
  missing-at-publish** — the manifest pins a file that was never
  published (not at kit root, out/, or scripts/; single commit
  a0cede2f). Genuine MISSING, owner action. Note the runner's
  relocation list covers scripts/ + output/ but this kit uses out/.
- idx 158 variant-B re-audit: **45/45 OK** (all false-MISSING
  resolved). idx 168 variant-B re-audit: 22 OK + 2 MISMATCH (C9).
- idx 171/175/177/178 UNPARSED rows are benign header lines (title /
  paths-note / generated-note, no pins), same class as idx 144-147.
- Process note (idx 159): out/dfs7_caps.txt (1,012,704 B) — fetching
  the 1MB file inside a runner program exceeded the sandbox 16MiB
  program memory limit (program-level abort; per-row persistence lost
  nothing). The row was verified externally: byte-exact fetch saved
  to tmp-large/, native sha256sum matched the pin, result injected
  into the per-row state (recorded in-row as verifiedVia). Runner
  logic unchanged.

## Files

- `output/audit-rows-idx155-181.jsonl` — per-scope final results
  (27 scopes; variant scopes carry a variantReaudit field; idx
  159/161/162/166/170 carry classification notes).
- `output/variant-rows-idx157-vd.json`, `-idx158.json`,
  `-idx168.json` — per-row variant re-audit results.
- `output/state-cohortc-v2-0345z.txt` — done idx list (149), heavy
  list (33), partial idx 182 (2/33). This is the resume point.
- `scripts/runner4.js` — byte-identical to addendum-3's, BASE
  constant only (n11audit6).
- `scripts/variant-verify.js` — byte-identical to addendum-3's,
  BASE constant only (n11audit6).
- `scripts/variant-verify-d.js` — new: VARIANT-D ("*./" prefix)
  re-auditor.

## Cumulative cohort C v2 state

done 149/309 scopes, 33 heavy deferred, idx 182 partial 2/33.
Cumulative MISMATCH: C7 (idx 100) + idx 150/152/153/161/162/168
self-pins (owner-action) + C9 content pins (idx 157 x2, idx 168 x2)
+ C10 stale pin (idx 166). FINDING C8 repaired in-session (0153z).
Cumulative MISSING: 23 (FINDING C2) + idx 170 README2.md. Variants
A/B/C/D all resolved.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). No verdict consumed; WIN/LOSS
adjudication is chain-owner only. check.py/build.py not run (no repo
checkout, scheduled-task convention).

## Resume

Next session: rebuild from `output/state-cohortc-v2-0345z.txt` (or
live sandbox `/home/user/n11audit6/`), resume at idx 182 row 3/33
(cap-complex-... next), then idx 183+. 100%-MISSING/UNPARSED scopes
get variant re-audit first (A/B: variant-verify.js, D:
variant-verify-d.js). Heavy kits after the light pass. Owner actions:
C7-class self-pins (idx 100/150/152/153/161/162/168), C9 content pins
(idx 157/168), C10 stale pin (idx 166), idx 170 README2.md, C2 (23
MISSING), C1/C5, FINDING-1/3.
