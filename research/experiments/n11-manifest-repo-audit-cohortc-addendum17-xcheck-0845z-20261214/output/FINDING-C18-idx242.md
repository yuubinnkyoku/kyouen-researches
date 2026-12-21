# FINDING C18 (2026-12-14 09xxZ xcheck)
addendum17 audit-rows JSONL (audit-rows-idx220-254.jsonl) idx 242
(e9-soft-forcing-second-host-reexec-0415z-20261210), row output/run2/e9.log:
- JSONL pin:      4c7c672239549de70f60435b20adf98ea4c9246994e37dc15703586bb21a81b7
- actual file sha / manifest pin (run1==run2 identical):
                  4c7c672239549de70f60435b20adf98ea4c9246994e37dc15703582bb21a81b7
- corruption: hex index 56, '2'->'6' (single-digit transcription corrosion)
- audit row status in JSONL is "OK", consistent only with the true pin ...82...;
  the published pin field is internally inconsistent with its own status.
- Kit side fully consistent: manifest sha256 matches audit record, manifest lists
  ...82... for both run1/run2, actual files match, lenMatch OK, kit determinism-check
  (verify/determinism-check.txt) verified CLEAN in the same xcheck pass.
- Classification: wrong-at-audit-record (JSONL publication corruption), same class as
  FINDING C17 (idx 220, e2_branch_table_16m.log, hex idx 26 '1'->'2').
  Kit has NO defect. Third-party verifier trusting the JSONL pin would see a false MISMATCH.
- Owner action candidate: correct the idx 242 run2/e9.log pin in addendum 17 JSONL.
- Relation to the s0 Addendum 21 byte-integrity incident (2026-12-14 0910z):
  that incident was trailing-newline stripping plus a ~55KB stdout cap in
  `bash cat` extraction. C18 is a mid-string single-digit change, NOT
  explained by that transport defect; the addendum17 kit manifest pins the
  JSONL blob as published (94d423c3... per the 0730z addendum2 kit-selfcheck),
  so the corruption predates the push and is inside the audit lane's own
  record assembly. Same class as C17.
