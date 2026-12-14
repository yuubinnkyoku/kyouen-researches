# FINDING C17 (2026-12-14 0845z xcheck)

addendum17 audit-rows JSONL (audit-rows-idx220-254.jsonl) idx 220
(e2-samefield-structure-second-host-reexec-0515z-20261210), row
scripts/e2_branch_table_16m.log:

- JSONL pin:      72d005a18912fd21f09c62ca6df2a8a628f2be2871b08b8e04969416a2bc5c4a
- actual file sha256 / kit manifest pin (both):
                  72d005a18912fd21f09c62ca6df1a8a628f2be2871b08b8e04969416a2bc5c4a
- corruption: single hex digit, index 26, '1' -> '2'.
- The audit row status in the JSONL is "OK", which is consistent only with
  the true pin (...df1a8a...); the published pin field is internally
  inconsistent with its own status.
- Kit side fully consistent: kit manifest sha256 matches the audit record,
  the manifest lists ...df1a8a... and the fetched file hashes to ...df1a8a...
  (lenMatch OK, 8113 chars). All other 11 rows of the scope verified exact.
- Cross-check: idx 227 (e2-wcensus-span16m-20261209) carries the same file
  (output/e2_branch_table_16m.log) with the correct pin ...df1a8a... in its
  JSONL row, and that pin matches the actual file -- confirming the idx 220
  JSONL pin field is the corrupted copy.
- Classification: wrong-at-audit-record (JSONL publication corruption).
  The KIT has NO defect. A third-party verifier trusting the JSONL pin
  would see a false MISMATCH.
- Owner action candidate: correct the idx 220 scripts/e2_branch_table_16m.log
  pin in the addendum 17 JSONL (or publish an erratum note).
- Relation to the s0 Addendum 21 byte-integrity incident (2026-12-14 0910z):
  that incident was trailing-newline stripping plus a ~55KB stdout cap in
  `bash cat` extraction. C17 is a mid-string single-digit change, NOT
  explained by that transport defect; the addendum17 kit manifest pins the
  JSONL blob itself as published (94d423c3... per the 0730z addendum2
  kit-selfcheck), so the corruption predates the push and is inside the
  audit lane's own record assembly.
