# 2026-12-13 n11 20423 FINDING-1 raw-level closure (1700z long-lane session, sixth kit)

Session: 1535z long-lane continuation (standard 11x11 weak-solve
lane). Sixth kit of the session, after the class-20418 remaining-4
pins closure (df9f3698), the block dup-key raws sweep (bc66fca3), the
16513 dup-pins closure (12ee2774), the class-34197 dup-group raw-level
closure (26653bae), and the 20423 done-snapshot cross-check (1650z,
f605e3cc).

**Standard 11x11 empty board: UNKNOWN.** No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn bookkeeping, not win/loss distance.

## What was done

Complete raw-level closure of FINDING-1 from the knowledge-mount lane
output dir `_n11-183rd-class20423-lane/output` (complete lane state:
58/58 .done + .third.done, 254 .err all empty, LANE20423_DONE
09:52:22Z):

- Both files missing from the repo kit exist on the mount and match
  their in-repo MANIFEST-sha256 pins byte-exactly:
  `output/raw-gate-passes.txt` (89,082 B, sha256 bbc6243d...) and
  `input/lane-output-gather-20423.txt` (131,313 B, sha256 ab9c1d9d...).
- The gather was REBUILT from the mount per-row raws per the kit's own
  build_gather.sh convention (`ls -1 | sort`, `==> name size` headers):
  751 sections, 131,313 bytes, sha256 == pin. The 3 consolidate
  artifacts (raw-gate-passes/raw-k18cal/raw-third) are excluded because
  they were written into the lane dir after the gather was built (the
  gather does contain the results CSV and verify-report, which pins
  those too). This pins every per-row raw file through the in-repo
  manifest.
- The 29 gap-rows files (r6910/r6911/r6912) published in the repo kit
  input/ match the mount copies by per-file sha256 pins. Observation:
  r6910 pp1==pp2==pp3 and r6911 pp2==pp4 byte-identical outputs.
- The 4 repo-published outputs match the mount copies by git blob
  SHA-1 (CSV a87beea5..., raw-third f43a03d0..., raw-k18cal 2546a66e...,
  verify-report f5de52b1...).
- From-scratch checker: S0 pins (gather rebuild + 5 output pins + 29
  gap-rows pins + structural), S1 raw-gate-passes byte re-derivation
  (252 passes), S2 raw-third byte re-derivation (122 lines), S3 gate
  4/4 node-exact vs .done vs CSV all 58 rows (5 gate 30M escalations
  r6908/r6912/r6921/r6930/r6946 with 15M INDET prefixes), S4 third
  pair-identical vs .third.done vs CSV all 58 rows (6 third 30M
  escalations; r6900 third-only: gate resolved at 15M), two-impl
  58/58, S5 k18cal standard pin (gate 2 @2,794,769; third 2 @3,206,199
  / 1,825,665), S6 log consistency, S7 verify-report counts (win=1
  r6921, loss=57, two_impl 58/58).

Result: CLOSURE_OK=940 CLOSURE_BAD=0, two runs byte-identical.

This supersedes the 1650z kit's scope limitation: the remaining 26
rows (r6930..r6955) are now raw-grounded directly, not only via the
1615z sweep's per-row raws. The owner-side repair (publish the two
files or regenerate the manifest) remains open; no kit file changes.

## Conventions

check.py / build.py not run (no repo checkout in sandbox; convention
disclosure as in prior kits). User's computer unreachable (scheduled
task run). Lane containers unreachable (no desktop app); no lane
progress collected this session.

## Files

Kit: `research/experiments/n11-20423-rawlevel-find1-closure-1700z-20261213/`
(README, session-log, MANIFEST-sha256,
scripts/rawlevel_20423_full_closure.py,
output/rawclosure-transcript.txt,
output/rawclosure-transcript-run2.txt).
