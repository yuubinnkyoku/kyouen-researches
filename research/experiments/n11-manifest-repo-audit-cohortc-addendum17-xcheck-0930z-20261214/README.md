# n11 cohort C addendum 17 xcheck (third-party, 0930z, 2026-12-14)

Third-party cross-check of the parallel audit lane's addendum 17 closures
(`research/experiments/n11-manifest-repo-audit-cohortc-restart-addendum17-0800z-20261214/`,
commits 51ba5d26..a4cd182b, idx 220-268, 48 scopes). This session (n11
long-term lane, 0930z slot) independently re-fetched every manifest and
pinned file for the 43 scopes not already verified by the 0730z session,
recomputed sha256 in-memory (published sha256-inc.js, FIPS self-test),
and compared against both the manifest pins and the addendum 17 record.

## Result: full agreement (43/43 scopes, 0 defects)

- 43 scopes verified: 37 full (every manifest row) + 6 sampled
  (first 3 + last 3 rows of the >15-row kits: idx 243/244/250/256/264/268).
- 314 file rows sha256-verified OK, 0 MISMATCH, 0 unexpected MISSING.
- 3 FETCH_ERROR rows (idx 263) are the manifest's own documented
  non-published external binaries (masks25s4.bin 6,351,900 B, zig cc
  enum binary, zig toolchain tar.xz): the addendum 17 MISSING
  classification is confirmed benign.
- Every manifest sha256 and byte length matches the addendum 17 record
  (manifestOk 43/43); every parsed (path, pin) set matches the record
  (setMatch 43/43); every verified row agrees with the record row status.
- UNPARSED rows re-examined directly: idx 225/226/227/257/261 header or
  comment lines (no pins); idx 263 one header annotation; idx 264 two
  lines documenting regenerable non-published mask files. All benign.
- Combined with the 0730z session (kit self-verify 6/6, idx 221 9/9,
  idx 229 15/15, FINDING C13 cross-confirmation, C14/C15/C16 verified),
  all 48 addendum 17 scopes are now third-party cross-checked with zero
  unexplained findings. Owner actions (repins) remain pending as recorded
  by the 0730z session log.

## New manifest format variant: VARIANT-F (idx 257 and 258)

`k1928-kcirc-witness-curve-audit-20261209/MANIFEST-sha256.txt` and
`k1927-box-2210-237-335-20261209/MANIFEST-sha256.txt` use
`<sha256>  <byte-size>  <path>` (three columns; byte size between pin and
path). The standard two-column parser mis-captures the size token into the
path. The addendum 17 runner parsed both correctly (record paths/pins are
right); this kit's parser strips a leading all-digit token after the pin.
All 3 rows of each scope verify OK (correction to the first push of this
README, which credited only idx 258; the parallel 0845z session correctly
noted idx 257). Not a defect; recorded as VARIANT-F to extend the
A/B/C/D/D2/E variant family (path-first, repo-root, literal-prefix,
`*./` prefix, annotation-first, size-column).

## Refuted: parallel-session findings C17/C18 (false positives)

The 0845z parallel session published FINDING C17 (idx 220,
`scripts/e2_branch_table_16m.log` JSONL pin "one digit corrupt":
`df2a8a` vs `df1a8a`) and C18 (idx 242, `output/run2/e9.log` JSONL pin
`5703586bb` vs `5703582bb`), with a proposed owner action to "correct"
the addendum 17 JSONL pins. Byte-level re-verification refutes both:

1. The published JSONL blob
   (`.../addendum17-0800z-20261214/output/audit-rows-idx220-254.jsonl`,
   65,590 B) hashes to
   `94d423c371950c5d4e31bbbee9db416081a200f00f0943e098484d4a021cbca0`,
   matching the addendum 17 kit MANIFEST pin. Verified twice
   independently: saved-copy `bash sha256sum` and a fresh in-memory
   fetch from latest main (JS sha256). The idx 255-268 blob
   (50,880 B) likewise matches its MANIFEST pin
   (`9511778dd93e41c7c4d7b9b76c8277eb48f52ac023b72bd8836a4598ee08d7f6`).
2. The idx 220 row pin is the full 64-hex
   `72d005a18912fd21f09c62ca6df1a8a628f2be2871b08b8e04969416a2bc5c4a`;
   `df1a8a` is a mid-pin substring (chars 25-30), not a standalone pin.
   The string `df2a8a` occurs **nowhere** in either JSONL blob (grep
   count 0).
3. The idx 242 row pin is
   `4c7c672239549de70f60435b20adf98ea4c9246994e37dc15703582bb21a81b7`;
   `5703582bb` is a substring (chars 51-59). `5703586bb` occurs
   **nowhere** in either blob (grep count 0).
4. Row-level: record pin == manifest pin == recomputed sha256 of the
   actual file on main for both disputed rows (status OK, gotHash ==
   pin). idx 227/228 carry the same content hash (`72d005a1...`) at
   other paths, all OK — cross-consistent.
5. The parallel session's own C17 cites blob sha256 `94d423c3...` as
   the published JSONL — the very bytes that contain the correct full
   pins. The claim is internally inconsistent.
6. Historical check (rules out a later fix): the JSONL is
   byte-identical (`94d423c3...`, 65,590 B, corrupt strings absent)
   at commits a4cd182b (addendum 17 publication, 07:47Z), 6f004368
   (08:08Z, parallel session pre-compaction window where C17 was
   "found"), a20f7538 (08:55Z) and 9084df4b (09:22Z, the parallel
   xcheck kit's own publication commit). The corrupt strings never
   existed on main at any point in the parallel session's window.

Conclusion: C17/C18 are false positives produced inside the parallel
session's own read path (mis-transcription of full-pin substrings),
not defects in the published JSONL. The proposed owner action
("correct the JSONL pins") must **not** be executed: it would corrupt
a clean published artifact. All other overlapping conclusions of the
two sessions agree (42 scopes clean, idx 255 confirmed, idx 263
benign, VARIANT-F at idx 257/258).

## Session facts (same session, non-kit)

- Lane asset pin verification (never done before, closed here):
  host_bin sha256 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  (14,559,624 B), third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
  probe-worklist.csv 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
  rows2276-2331-facts.txt 51f7804aa331a130aad59a0c662f71ff6b9cd1c64530ff0baebee9952c569d4f,
  queue.txt 7b4179a1d69fb98c0f969ccce68817e569b831c9bac7d929b0ddc7f9641f9572.
  All match the recorded pins exactly.
- The 4137 esc lane was observed already running (started 08:48:40Z by a
  parallel instance, pid 969, 3h deadline, log on the knowledge mount).
  This session did not duplicate it; see the session log for progress
  observations. Harvest is deferred to the lane owner / next session.
- All fetches in this xcheck were made at main commits a20f7538 or later
  (after the s0 0846z byte-integrity repairs), so the verified bytes are
  the post-repair canonical bytes.

## Method

Driver `scripts/xcheck_addendum17.js` (run in the run_typescript sandbox,
bootstrapped via file_system.read_file + new Function): per scope, fetch
manifest via github_app.get_file_contents, sha256 against the addendum 17
record (manifestSha256, manifestLen), parse rows (standard + variant
forms incl. VARIANT-F), cross-check the (path, pin) set against the
record, fetch each file in batches of 8, sha256 in-memory (sha256-inc.js,
FIPS "abc" self-test on every run), compare with the manifest pin and the
record row (status/pin/gotLen). Per-row progress persisted to disk after
every batch (budget-abort-safe; every run is resumable and idempotent).
Rate-limit errors are transient and retried on the next run. Sampled
scopes verify rows [0,1,2,n-3,n-2,n-1].

## Files

- `scripts/xcheck_addendum17.js` - driver (final, with VARIANT-F parser fix)
- `scripts/sha256-inc.js` - identical to the 0730z kit's published script
- `output/addendum17-xcheck-results.json` - full machine record: per-scope
  summary + per-row (pin, gotHash, gotLen, status, record cross-check)
- `output/xcheck-run-log.txt` - one line per scope
- `MANIFEST-sha256.txt` - pins for every file in this kit

## Epistemic status

- 11x11 empty board remains **UNKNOWN**. No verdicts consumed; WIN/LOSS
  rulings stay with the chain owner.
- This kit verifies kit transport integrity only; it is not a re-run of
  any search. Node counts in lane logs are df-pn ledger counts, not
  distances. All 4137 rows remain adoption-pending scratch.
- check.py / build.py not run (no repo checkout; disclosed per convention).
  The user's computer was unreachable (scheduled task).
