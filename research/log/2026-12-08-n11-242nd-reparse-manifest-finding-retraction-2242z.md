# 2026-12-08 n11: 242nd re-parse "MANIFEST typo" finding retracted (false positive) - 22:42Z

A later session of the second-host lane re-verified the 242nd kit
"MANIFEST typo" finding published in 3c22125e and retracts it: the
finding was a re-parse-side false positive, not a publisher error.

Machine evidence (all fetched and hashed this session):

- Path-filtered commit history of the 242nd kit MANIFEST-sha256:
  exactly one commit, 4fdaf7cf (21:38:32Z, the publisher). Never
  amended.
- MANIFEST-sha256 at 4fdaf7cf (sha-pinned fetch) prints
  5adcbadc... for output/k18cal.pp2.out; identical at HEAD.
- output/k18cal.pp2.out fetched from main, independently sha256-hashed
  in-session: 5adcbadc... - byte-exact match with the pin.
- Code search "7adcbadc": 4 hits, all in the re-parse's own 4 files;
  the string exists in no publisher file at any point in history.
- Root cause: the re-parse script's V1b "typo audit" line was hardcoded
  prose; the script never read the kit's MANIFEST (V1 used a hardcoded
  PINS table, 16/16 PASS against the correct 5adcbadc).

Consequences: 242nd kit is 16/16 byte-exact, zero discrepancies, no
amendment needed; r1572 WIN(1) two-impl @100M re-parse verdict-level
results unaffected; the 244th re-parse's "incl amended k18cal.pp2"
(7df64377) is explained - no amendment ever occurred.

Details: research/experiments/n11-242nd-kit-reparse-20261208/CORRECTION-manifest-typo-retracted.md

Standard 11x11 empty board: UNKNOWN. No verdict consumed. Rows
adoption-pending scratch. check.py/build.py not run (no repo checkout,
customary disclosure).
