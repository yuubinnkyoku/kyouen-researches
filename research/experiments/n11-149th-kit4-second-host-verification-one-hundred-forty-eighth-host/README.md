# n11 148th host kit 9 (audit-only): second-host verification of the 149th host kit 4 (148th kit 1 second-host, closeout chain audit of (2f90acb9, a630ca6c])

Experiment date: 2026-12-06. Long-term lane, 148th host execution,
ninth kit of the session (kits 1-8 published earlier the same day).
Audit-only profile identical to hosts 104-149. No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The 149th host closed the 148th-host second-host gap for kits 1-5 in
its own session; this session's kits 6-8 already re-verified the
149th kits 1-3. This kit verifies the 149th host kit 4
(`n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host`,
commit ba680fa3), itself the second-host verification of the 148th
host kit 1 (commit 2ccc042c), itself the second-host verification of
the 147th host kit 1, the structural closeout chain audit of the
fixed window (2f90acb9, a630ca6c]: 139 commits, 746 path-instances,
961-entry ancestry agreement, 21 kit README blob pins.

## Method

- The 149th kit 4 payload was mirrored from main (5 files; its
  5-entry full-path manifest - 4 kit files + session log - all
  sha256-matching; all 5 git blob sha1 equal to the main listing,
  recomputed locally). The 148th kit 1 payload (4 kit files +
  MANIFEST + session log) and the 147th kit 1 payload (3 kit files +
  MANIFEST + session log) were mirrored the same way as the driver's
  inputs.
- The unchanged offline 149th kit 4 driver was run twice from the
  mirrors (with both session logs provided): rc=0 both,
  byte-identical, and byte-identical with the 149th host's published
  capture (sha256
  7d2ef5d0df40beaecf617238416ad30b8cd5a24c0cea499476d0c06e796060a5),
  FAILURES: 0. Each run internally re-executes the unchanged 148th
  kit 1 driver twice (its own determinism gate) and re-derives the
  triple agreement (147th embedded DATA / 148th shipped / 149th
  fresh) offline: 139/139 window shas in exact order at fresh
  positions [35,174), 746/746 path-instances, 961/961 ancestry, 21/21
  blob pins.
- Tamper propagation control: a single-digit sa tamper (98 -> 99) in
  the 148th kit 1 shipped live-recol JSON is rejected by the
  unchanged 149th driver with rc=1 on exactly eight FAIL lines
  (payload sha256 pin, both internal 148th driver runs rc=1,
  capture byte-identity, capture sha256, recol sha256 pin, and both
  commit-record field comparisons), FAILURES: 8 - fail-closed
  through every verification layer of the 149th driver.

## Result

The 149th host kit 4 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and the 148th kit 1 published capture (301c17bd...) is now
reproduced byte-exactly by three independent hosts (the 148th kit
1's own run, the 149th kit 4 run, and this re-verification).
FAILURES: 0 (30 checks).

Driver bug caught during bring-up by its own fail-closed gate 1.4:
the embedded driver sha256 pin was transcribed with 65 characters
(one duplicated trailing character); the gate rejected it against
the 64-character recomputed hash. Fixed programmatically from the
recomputed hash; data unchanged.

## Negative controls

T1 tamper propagation (above), T2 tampered 149th mirror detected by
the manifest check, T3 fail-closed wrong-pin self-checks: each is
detected by the same check expressions that produce the PASSes.

## Reproduction

```
python3 scripts/verify-149th-kit4-second-host-one-hundred-forty-eighth-host.py \
    <fresh-mirror-of-the-149th-kit-4-payload> \
    <fresh-mirror-of-the-148th-kit-1-payload> \
    <fresh-mirror-of-the-147th-kit-1-payload> \
    <147th-session-log> <148th-session-log>
```

Offline; plain python3, no scipy needed; the whole driver including
the T1 tamper control takes seconds. The published capture of this
kit is `output/second-host-verification.txt` (the verifier's own
stdout; deterministic). Two runs byte-identical.
