# 2026-12-13 n11 lane mount gather rebuild verification (1730z long-lane session, eighth kit)

Session: 1535z long-lane continuation (standard 11x11 weak-solve
lane). Eighth kit of the session, after the class-20418 remaining-4
pins closure (df9f3698), the block dup-key raws sweep (bc66fca3), the
16513 dup-pins closure (12ee2774), the class-34197 dup-group raw-level
closure (26653bae), the 20423 done-snapshot cross-check (f605e3cc),
the 20423 FINDING-1 raw-level closure (dd35e2d3), and the
completion-kit manifest audit (a914c763).

**Standard 11x11 empty board: UNKNOWN.** No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn bookkeeping, not win/loss distance.

## What was done

Rebuilt the lane-output gather of every completed n11 class from its
knowledge-mount output dir (build_gather.sh convention: ls -1 | sort,
==> name size headers) and verified each against the sha256 pin in the
corresponding in-repo lane-completion kit MANIFEST: 16513 (794 files,
9bcad35c), 20418 (728, 584e1628), 7791 (684, d205ff40), 19299 (708,
563951b9), 20417 (708, c0f6f9b1), 11779 (721, ce769fc6), and 20423
(751, ab9c1d9d, 3 post-gather artifacts excluded). All seven MATCH.

GATHER_OK=15 GATHER_BAD=0, two runs byte-identical.

Consequence: every completed lane's full per-row raw set is
byte-pinned through an in-repo manifest in two independent stores
(repo gather + mount lane dir). Mount raws are usable as repo-pinned
evidence for future dup-key / cross-lane closures (the pattern the
1640z and 1700z kits used, now validated fleet-wide).

## Conventions

check.py / build.py not run (no repo checkout in sandbox; convention
disclosure as in prior kits). User's computer unreachable (scheduled
task run). Lane containers unreachable (no desktop app); 4137/4725
mounts still stale (14:27Z / 14:16Z).

## Files

- `scripts/lane_gather_rebuild_verify.py` — from-scratch checker.
- `output/gather-transcript.txt` — run 1 (GATHER_OK=15 BAD=0).
- `output/gather-transcript-run2.txt` — run 2, byte-identical.


Kit: `research/experiments/n11-lane-gather-rebuild-verify-1730z-20261213/`
(README, session-log, MANIFEST-sha256, scripts/lane_gather_rebuild_verify.py,
output/gather-transcript.txt, output/gather-transcript-run2.txt).
