# n11 owner-action repairs third-party xcheck (1145z, 2026-12-14)

Independent third-party verification of the 1045z owner-action repairs
(commits a13c6598/6bb9b313/8bd6d79c/360296ec/47fabec2/016ef6f6; kit
n11-manifest-repo-audit-owneraction-repairs-1045z-20261214). Every check ran
live against current main with the canonical published sha256-inc.js (0510z
kit, git blob 6db4d375, sha256 b0bd58b1..., fetched twice byte-identical,
FIPS vectors abc/empty/448-bit PASS).

## Result: 29/30 PASS, 1 FAIL (repaired in this session, commit d83092e9)

| scope | repair commit | checks | result |
|---|---|---|---|
| A e15-outofscope (C12) | a13c6598 | 6 | PASS: true pin afe250a64a5e... x1 in both manifests, 65-hex malformed gone, referent e3-neither-patterns-20261209/output/run1/search-4.log (4104 bytes) hashes to the true pin, MANIFEST-sha256 double-fetch stable |
| B g-reconfig (C13) | 6bb9b313 | 4 | 3 PASS + 1 FAIL (see FINDING) -> completed by d83092e9 |
| C hesse (C14) | 8bd6d79c | 10 rows | PASS: 10/10 rows resolve at the rewritten paths (6 scripts/, 3 out/, README) with byte-matching pins |
| D k1922 (C15+C16) | 360296ec | 5 files + manifest | PASS: 5/5 repinned hashes match file bytes; manifest carries all 5 new pins |
| E dimcircle (C9 #7-#11 + idx184) | 47fabec2 | 5 | PASS: sidon rows correct in BOTH manifests, 5 witness hashes match, nested banner gone, nested README row 49321126 matches the kit README hash |
| F e2-master (C9 #13) | 016ef6f6 | 3 | PASS: README row pinned 4f3032d9, file hash matches, old pin 536ee5fd gone |

## FINDING (check B4): the C13 repair was incomplete - manifest rows never repinned

The 1045z repair 6bb9b313 restored the trailing newlines on README.md and
scripts/g10.js (the OPTIONAL half of the addendum 16/17 owner action),
making the files hash to 4073056e.../c4447ca7... (the audit's plus-newline
effective pins). The REQUIRED half - repinning the two MANIFEST-sha256.txt
rows - was never executed: the manifest still pinned the original
publish-time values 9fc5b584 (README.md) / 371dcac3 (g10.js), which
correspond to the PRE-bugfix content (commit 08ffaef1 edited both files
post-publish without a repin; addendum 16 records this C10-class component
stacked on the C13 newline loss). Post-1045z state: the manifest pins
matched NEITHER the with-LF files (4073056e/c4447ca7) NOR the no-LF
variants (d45d5622/0e3ae7be), all four hashes measured live in this
session.

Root cause of the 1045z error: repairs.json and postrepair-verify.json
label 4073056e as the "manifest pin"; it is actually the audit's effective
pin (addendum 16 README). The published verify_repairs.js check B3
("manifest still pins 4073056e/c4447ca7") encodes an expectation the real
manifest never satisfied - running it against main would have failed B3
and caught the omission.

Repair (this session, commit d83092e9): repinned the two manifest rows to
the sha256 of the current file bytes (4073056e / c4447ca7), exactly as the
addendum 16/17 owner action prescribed. Fetch-back verified: each new pin
appears exactly once, old pins gone, the other 6 rows byte-untouched, the
manifest's no-trailing-newline shape preserved, README.md and g10.js
unchanged and matching the new pins, double-fetch stable.

## Epistemic status

- Standard 11x11 empty board: UNKNOWN (unchanged). This is manifest
  transport-integrity verification only; no search re-run, no verdicts
  consumed; WIN/LOSS adjudication is chain-owner only; nodes are df-pn
  ledger counts, not win/loss distance.
- check.py / build.py not run (no repo checkout; disclosed per convention).
  The user's computer was unreachable (scheduled task).