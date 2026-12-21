# n11 owner-action repairs (1045z, 2026-12-14)

Long-term lane session executing the 8 pending owner actions accumulated by the
cohort C manifest audit (0730z/0930z session logs; findings C9/C12/C13/C14/C15/C16
from addenda 10-17, most confirmed by two independent sessions).

## What was done

Each defect was independently re-verified byte-level in this session BEFORE any
push (double-fetch stability, sha256 against referent file bytes, occurrence
counts), repaired as a minimal single-purpose commit, and fetch-back verified
after push. All 8 repairs passed post-repair verification (output/repairs.json,
output/postrepair-verify.json).

| # | Finding | Kit | Repair | Commit |
|---|---------|-----|--------|--------|
| 1 | C12 | e15-outofscope-judgment-20261210 | 65-hex malformed pin -> true pin (both manifests) | a13c6598 |
| 2 | C13 | g-reconfiguration-census-20261209 | restore trailing newline on README.md + scripts/g10.js (files now match pins) | 6bb9b313 |
| 3 | C14 | hesse-embedding-q-mod3-theorem-20261128 | 9 manifest path rewrites to relocated files (pins unchanged) | 8bd6d79c |
| 4 | C15 | k1922-box-2-2-9-20261209 | verify_grundy_mask_py.py row: 1-hex typo repin | 360296ec |
| 5 | C16 | k1922-box-2-2-9-20261209 | 4 log rows repinned to actual hashes | 360296ec |
| 6 | C9 #7-#11 | dimensional-circle-kyouen-20261206 | 5 sidon witness rotation pins fixed in BOTH manifests | 47fabec2 |
| 7 | idx184 README row | dimensional-circle-kyouen-20261206 | nested manifest: banner stripped + stale pin repinned | 47fabec2 |
| 8 | C9 #13 | e2-master-equation-branches-20261209 | README.md row repinned to 4f3032d9 | 016ef6f6 |

## Verification method

- SHA-256: in-session implementation, FIPS self-tested (abc/empty) and cross-
  checked against bash sha256sum on 3 vectors including multi-byte UTF-8.
  Behavior-identical to the canonical published sha256-inc.js (pin b0bd58b1).
- scripts/verify_repairs.js re-verifies the full post-repair state from main
  (fetches every repaired manifest and referent; 17 checks).

## Read-path anomaly (first-hand, no repair needed)

While fetching the canonical sha256-inc.js (0510z kit; single-commit file
history e0078dd6), two consecutive fetches returned a 5392-char variant with a
WRONG K[24] constant (0x98e5152, 7 digits) plus dev-comment lines that never
existed on main; a third fetch returned the true 4879-char blob (sha256
b0bd58b1..., manifest-pin-matching, byte-identical to the 0730z kit copy).
This is a first-hand reproduction of the C17/C18-class read-path reassembly
defect documented in the 0845z erratum (commit 4dcf8f10). Protocol consequence:
fetch critical content twice and pin-check before use; never build repairs on a
single fetch. The published canonical blob itself is correct and pin-matched;
no repair was needed there.

## Epistemic status

- 11x11 empty board remains UNKNOWN. No verdicts consumed; WIN/LOSS rulings
  stay with the chain owner. This kit is manifest transport-integrity repair,
  not a re-run of any search.
- check.py / build.py not run (no repo checkout; disclosed per convention).
  The user's computer was unreachable (scheduled task).
