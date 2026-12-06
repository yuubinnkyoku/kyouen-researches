# n11 148th host kit 10 (audit-only): second-host verification of the 149th host kit 5 (148th kit 5 second-host, merge-bearing closeout window (23801146, fe859c39])

Experiment date: 2026-12-06. Long-term lane, 148th host execution,
tenth kit of the session (kits 1-9 published earlier the same day).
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
its own session; this session's kits 6-9 already re-verified the
149th kits 1-4. This kit verifies the 149th host kit 5
(`n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host`,
commit 22fd58ed), itself the second-host verification of the 148th
host kit 5 (commit fc481cbd), the merge-aware structural closeout
chain audit of the merge-bearing window (23801146, fe859c39]:
15 commits = 10 spine + 5 side-arm, 4 merges, 106 path-instances,
addsSum 14744 / delsSum 15).

## Method

- The 149th kit 5 payload was mirrored from main (5 files; its
  5-entry full-path manifest - 4 kit files + session log - all
  sha256-matching; all 5 git blob sha1 equal to the main listing,
  recomputed locally). The 148th kit 5 payload (README, driver,
  window-audit JSON + MANIFEST + capture) was mirrored the same way
  as the driver's input.
- The unchanged offline 149th kit 5 driver was run twice from the
  mirrors: rc=0 both, byte-identical, and byte-identical with the
  149th host's published capture (sha256
  3393cce8d5647b37527508c6d1a3422f7edeeb1f7d2d3a2f622ba2bbd378a4a6),
  FAILURES: 0. Each run internally re-executes the unchanged 148th
  kit 5 driver twice (its own determinism gate) and re-derives the
  merge characterizations offline (07d6cacf == 80e5564e+674a23c2,
  50493fa5 == 42e62ba0, c2ffea74 == 4055f2a9, 43e45348 ==
  0f4e1c30).
- Tamper propagation control: a single-character additions tamper
  (745 -> 746) in the 148th kit 5 shipped window-audit JSON is
  rejected by the unchanged 149th driver with rc=1 on exactly seven
  FAIL lines (payload sha256 pin, both internal driver runs rc=1,
  capture byte-identity, embedded-DATA agreement, and both
  per-record stats comparisons), FAILURES: 7 - fail-closed through
  every verification layer of the 149th driver.

## Result

The 149th host kit 5 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and the 148th kit 5 published capture (358a6c87...) is now
reproduced byte-exactly by three independent hosts (the 148th kit
5's own run, the 149th kit 5 run, and this re-verification).
FAILURES: 0 (26 checks).

## Negative controls

T1 tamper propagation (above), T2 tampered 149th mirror detected by
the manifest check, T3 fail-closed wrong-pin self-checks: each is
detected by the same check expressions that produce the PASSes.

## Reproduction

```
python3 scripts/verify-149th-kit5-second-host-one-hundred-forty-eighth-host.py \
    <fresh-mirror-of-the-149th-kit-5-payload> \
    <fresh-mirror-of-the-148th-kit-5-payload>
```

Offline; plain python3, no scipy needed; the whole driver including
the T1 tamper control takes seconds. The published capture of this
kit is `output/second-host-verification.txt` (the verifier's own
stdout; deterministic). Two runs byte-identical.
