# cohort C manifest-repo audit — addendum 16 third-party xcheck (0730Z, 2026-12-14, long-term lane)

Independent recheck of the parallel audit lane's addendum 16 closures
(idx 197-219, commit 19f4b21d) and the five audit-repair commits, plus a
status re-check of the pending owner actions from the 0510z xcheck.
Verification only: no new scopes closed, no search re-run, no verdicts
consumed. Note: while this xcheck ran, the parallel lane published
addendum 17 (idx 220-268, FINDING C13-C16); the g-reconfiguration
compound defect this xcheck derived independently is recorded there as
FINDING C13 — see the cross-confirmation section below.

**Standard 11x11 empty board: UNKNOWN (unchanged). This audit is
kit-transport integrity verification only; it re-runs no search, consumes
no verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
win/loss distance.**

Every fetched file was cross-checked for byte-exact transport
(computed git blob SHA-1 == GitHub-reported blob SHA on all 90+
fetches; all true). The full check set ran twice (run1/run2, chunked by
section for the 60s program budget): all output files byte-identical
(sha256 pairs in output/run2-verify.txt).

## Repairs verified (all independently confirmed)

| repair | commit | scope | result |
|---|---|---|---|
| C8-class #2 | 38df1227 | idx 205 e2-collision-census-20261209 | 6/6 OK |
| C8-class #3 | cbcf910a | idx 207 e2-master-equation-branches-20261209 | 12/13 OK (see C9 #13) |
| C8-class #4 | 7bbd7174 | idx 211 e2-partner-spectrum-20261209 | 5/5 OK |
| C8-class #5 | 16a972f1 | idx 216 e2-quartet-partner-orbits-second-host-reexec | 6/6 OK |
| C8-class #6 | d78cb9f0 | idx 247 g-reconfiguration-census-20261209 | g9bridge.js OK (see FINDING C13 cross-confirmation) |

- idx 207: the 12 repaired rows are OK; README.md remains MISMATCH by
  design — its manifest pin 536ee5fd... is wrong-at-publish (FINDING
  C9-class #13). The deterministic post-repair sha256 of the README is
  reproduced exactly: 4f3032d970a4cd72a2b236414edf1345e1db7eefaf0e9948a
  377c5157d4760af. Owner repin still pending.
- idx 216: run1/run2 restored to the full 72,618-byte logs, both
  sha256 69acc224abbcba4c... — matching the kit's determinism-check pin
  and identical to the original kit's output log pin (idx 215, verified
  4/4 OK here as the VARIANT-E re-verification).

## FINDING C12 confirmed (e15-outofscope-judgment-20261210, idx 197)

- MANIFEST-sha256.txt (line 86, 1-indexed) and MANIFEST.txt both pin
  e3_search-4.log with the same 65-hex pin.
- The referent research/experiments/e3-neither-patterns-20261209/
  output/run1/search-4.log (4,104 B) hashes exactly to the true 64-hex
  pin afe250a64a5e3104bd3862a373daf381b566dd8a2e51948ab9319ffcdf8a04ae.
- Machine-checked: the malformed pin is exactly "afe250a64" + "e" +
  truePin[9:] (a stray 'e' inserted after position 9).
- Owner action: repin the e3_search-4.log row in both manifests.

## FINDING C13 cross-confirmed (g-reconfiguration-census-20261209 README.md + scripts/g10.js, idx 247)

While this xcheck was in progress, the parallel audit lane published
addendum 17 (commit 51ba5d26, 07:45Z) recording the same defect as
FINDING C13. The two lanes derived it independently and reached
identical conclusions and identical effective pins — cross-validation.
This kit's independent record, established by fetching the original
publish-commit blobs:

1. publish-time trailing-newline transport loss: at the original commit
   fba93b70 (2026-12-09T23:42Z), sha256(fetched+"\n")==pin holds for
   both files (README.md pin 9fc5b584..., g10.js pin 371dcac3...), and
2. post-publish edit without manifest repin: commit 08ffaef1
   (2026-12-09T23:57Z, "g10.js P<32 avail (lomask) bug fix" + README
   update) modified exactly these two kit files (+7 README, +3/-1 g10.js)
   and did not touch MANIFEST-sha256.txt — the FINDING C10 class
   (post-publish-edit stale pin, cf. idx 166 COMPLETION.md).

Current deterministic hashes (no trailing newline):
- README.md d45d5622d89aeefeb13f5564ef5d93120141e58380637aae5f5b837b92ff8d77
- scripts/g10.js 0e3ae7beee046c632f33dce4b8771b4f2506d01defbdd159746ead27b8b8aad8

Plus-newline effective pins (agree with addendum 17 FINDING C13
byte-for-byte): README.md 4073056e875c350843ff11e298374c3279e3657efa41
b622a5cabb1c289226d8, g10.js c4447ca7841a7c41e99bb12e1ee9a25b13015b777
e00de06ac6d34ea6b347b63.

The current (bug-fixed) content is the legitimate version. Owner
action (as in addendum 17): repin the two manifest rows (optionally
restore the trailing newlines first and pin the plus-newline hashes).
Data/verdicts unaffected (the audit is transport-integrity only; the
fix commit itself was a legitimate correction whose published results
it left unchanged per its own message).

## Clean-scope samples (addendum 16 claimed 0 MISMATCH for idx 198-214, 217-219)

- idx 198 (e15-outofscope-judgment-second-host-reexec-0632z-20261210):
  6/6 OK
- idx 219 (e2-samefield-structure-20261209): 6/6 OK
- idx 197 manual-closure sample: all 14 data/* rows OK (the remaining
  245 UNPARSED lines were inspected locally: prose/annotation rows plus
  the one malformed C12 pin row; benign as claimed)

## addendum 16 kit self-verification

8/8 rows OK (README, audit-rows idx197, audit-rows idx198-219, state,
runner6.js, runner7.js, supervisor.js, supervisor2.js).

## Pending owner actions (0510z xcheck) — re-checked, all still open

- sidon d6-d10 witness rotation (C9 #7-#11): intact and unchanged in
  BOTH dimensional-circle-kyouen-20261206 manifests. Each file's sha256
  equals the next row's pin (d6→d10's pin, d7→d6's, d8→d7's, d9→d8's,
  d10→d9's); all five content hashes are present among the five pins
  (pure rotation, witness data intact). Repin still pending.
- nested output/MANIFEST-sha256.txt README row: still carries the
  wrapper banner text baked into the published file at commit 8ed2c429
  (2026-12-06, line 276: "successfully downloaded text file (SHA:
  b6a7babf...)7e9f6572... *./README.md") and the stale pin 7e9f6572...
  (the kit README's current hash is 49321126...). Repin + banner-text
  removal still pending. (The banner-in-file is a published-side
  wrong-at-publish artifact of the RUNNER-EDGE-2 wrapper-concatenation
  class; the transient fetch-side variant did NOT reproduce on
  re-fetch this session.)

## Environment facts (this session)

- The class-4137 residue third-host esc path (r2313..r2331, 19
  unmeasured rows) was surveyed but not executable this session: the
  lane assets are present and pin-verified in the knowledge-folder lane
  dir (facts rows 2313-2331 all present, 19 input CSVs present,
  third_impl.js sha256 08ea958f... OK, probe-worklist.csv sha256
  202992f5... OK), but host_bin (14,559,624 B) is unreadable in the
  lightweight sandbox (open() fails on the 14.5 MB binary) and the
  execution-environment upgrade failed twice ("no such ref"), so no
  native execution was possible. host_bin full-pin verification
  (36542394...) was therefore not performed. Lane relaunch for the
  remaining rows remains the owner's call.
- check.py/build.py not run (no repo checkout, scheduled-task
  convention). Computer unreachable (scheduled task).

## Reproducibility

- scripts/xcheck_0730z.js is the driver (sections: kit:<manifest-path>,
  c12, sample197data, self, owner); scripts/sha256-inc.js and
  scripts/sha1-inc.js are byte-exact copies of the published 0510z
  xcheck kit libs (FIPS self-tested at load; local copies verified
  against the 0510z kit MANIFEST pins b0bd58b1... / 2bc49627...).
- Two full passes run1/run2: all 12 per-section output files
  byte-identical (output/run2-verify.txt). The per-invocation
  xcheck-summary.json files are not published (they reflect only the
  last chunk of each pass); the authoritative record is the per-section
  files.

## Files

- output/xcheck-kit-<slug>.json — per-kit row-by-row results (8 kits:
  the 5 repaired kits + quartet original + idx 198 + idx 219 samples)
- output/xcheck-c12.json — C12 verification record
- output/xcheck-sample197data.json — idx 197 data/* sample
- output/xcheck-self.json — addendum 16 kit self-verification
- output/xcheck-owner.json — owner-action status + g-reconfiguration
  compound-finding record (incl. fba93b70 old-blob plus-newline proofs)
- output/run2-verify.txt — run1 vs run2 sha256 comparison

## Addendum 1 (0800z): addendum 17 FINDING C14/C15/C16 third-party xcheck

The three remaining addendum 17 findings were rechecked independently
after this kit's publication, same method as above (fetch + FIPS
self-tested sha256, git blob SHA-1 cross-checked on every fetch). All
three confirmed:

- FINDING C14 (hesse-embedding-q-mod3-theorem-20261128): all 10
  MANIFEST rows use root-level paths, but the 9 non-README files now
  live under scripts/ (6) and out/ (3). Every one of the 10 files
  hashes exactly to its root-level pin at its current path (10/10 OK;
  README.md itself is at its original path and also matches). Content
  intact, manifest path entries stale — OK-RELOCATED confirmed. Owner
  action: rewrite the 9 path entries (pins unchanged).
- FINDING C15 (k1922-box-2-2-9-20261209): scripts/verify_grundy_mask_py.py
  — manifest pin 6e9410c9...e664fb... vs actual file hash
  6e9410c9...e662fb...: exactly one differing hex position (index 31,
  0-based; pin '4', actual '2'), the other 63 positions equal. 1-char
  typo confirmed. Owner action: repin that row.
- FINDING C16 (k1922-box-2-2-9-20261209): the four log rows
  (output/quad_classify_22m.log, output/sbound_22m.log,
  output/verify_cross3_237_335_2210.log, output/verify_tau_2_2_10.log)
  match their manifest pins under none of the 7 newline transforms
  tried (raw, CRLF-to-LF, LF-to-CRLF, strip/add trailing newline, and
  the CRLF-normalized strip/add combos) — the pushed files differ in
  content from what was pinned (pins generated from unpushed local
  versions). Confirmed; the C16 sweep ran twice with identical hashes.
  Owner action: repin the four rows from the pushed files (or repush
  the intended logs, then repin).

Machine record: output/addendum1-addendum17-findings-xcheck.json
(full per-file hashes, pins, transform tables, fetch banner blob
SHA-1s); driver: scripts/xcheck_addendum1.js (same sha256 lib;
C14/C15 single deterministic pass, C16 double-run identical).

## Addendum 2 (0800z): addendum 17 kit self-verification + idx 221/229 sample xcheck

- addendum 17 kit (n11-manifest-repo-audit-cohortc-restart-
  addendum17-0800z-20261214) self-verification: all 6 pinned files hash
  exactly to their MANIFEST pins (6/6 OK; manifest sha256 d199c67e...).
- idx 221 (e2-span111-branch-orbits-20261209, audit status OK): full
  independent re-verification — manifest sha256 and length match the audit
  record (068d024b..., 820 bytes), all 9 rows hash-match their manifest
  pins with byte counts identical to the audit's gotLen (9/9 OK).
- idx 229 (e3-neither-patterns-20261209, audit status OK): full
  independent re-verification — manifest sha256/length match (3ecffc95...,
  1566), all 15 rows hash-match (15/15 OK). Cross-finding consistency:
  the manifest's search-4.log pin afe250a6... is exactly the true pin
  that the malformed 65-hex row in the e15 kit (FINDING C12) should have
  carried.
- idx 247/253 (the C13/C14 scopes): the addendum 17 audit records agree
  with this kit's own C13 cross-confirmation and addendum 1 C14
  verification, including identical effective pins (4073056e/c4447ca7)
  and identical byte counts — no re-fetch needed.

Machine record: output/addendum2-addendum17-sample-xcheck.json; driver:
scripts/xcheck_addendum2.js (same sha256 lib; single deterministic pass).
