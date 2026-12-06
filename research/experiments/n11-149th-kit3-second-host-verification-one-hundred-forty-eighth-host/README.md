# n11 148th host kit 8 (audit-only): second-host verification of the 149th host kit 3 (148th kit 3 second-host, merge-aware closeout window (451ff71a, 23801146])

Experiment date: 2026-12-06. Long-term lane, 148th host execution,
eighth kit of the session (kits 1-7 published earlier the same day).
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
its own session; this session's kits 6-7 already re-verified the
149th kits 1-2. This kit verifies the 149th host kit 3
(`n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host`,
commit 0f4e1c30), itself the second-host verification of the 148th
host kit 3 (commit 674a23c2), the merge-aware structural closeout
chain audit of the window (451ff71a, 23801146] - the first
merge-bearing window in the audit series (3 merges of 14 commits),
audited with the merge-aware methodology (walk-order trap on
437caaa6, diff signatures, content probes).

## Method

- The 149th kit 3 payload was mirrored from main (5 files; 3
  manifest entries all sha256-matching; all 5 git blob sha1 equal
  to the main listing, recomputed locally). The 148th kit 3 payload
  was mirrored the same way as the driver's input (5 files; 3
  manifest entries; all 5 git blob sha1 equal to the main listing).
- The unchanged offline 149th kit 3 driver was run twice from the
  mirrors: rc=0 both, byte-identical, and byte-identical with the
  149th host's published capture (sha256
  9808b402e8e9ce63efadc2b703d91f1ba6d4e0597f8420d050ed063c556de929),
  ALL GATES PASS (34 gate lines). Each run internally re-executes
  the unchanged 148th kit 3 verifier twice (its own determinism
  gate), which re-verifies the window facts offline against the
  shipped window-audit JSONs, including the independent
  re-derivation of the merge first-parent characterization
  (32062f52 == b8443670, 2e0c6e0c == union(2ccc042c, 49e8327e),
  437caaa6 == 95886868).
- Tamper propagation control: a single-character additions tamper
  (+1 on the first stats additions, 1247 -> 1248) in the 148th kit 3
  shipped window-audit JSON is rejected by the unchanged 149th
  driver with rc=1 on exactly eight gates (1.2/1.3/1.4/2.1/2.2/2.4/
  2.5/3.2) - fail-closed through the manifest, git-blob-pin,
  sha256-pin, live-execution and commit-record comparison layers.

## Result

The 149th host kit 3 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and the 148th kit 3 published output (868beb2d...) is now
reproduced byte-exactly by three independent hosts (the 148th kit
3's own run, the 149th kit 3 run, and this re-verification).
FAILURES: 0 (24 checks).

## Negative controls

T1 tamper propagation (above), T2 tampered 149th mirror detected by
the manifest check, T3 fail-closed wrong-pin self-checks: each is
detected by the same check expressions that produce the PASSes.

## Reproduction

```
python3 scripts/verify-149th-kit3-second-host-one-hundred-forty-eighth-host.py \
    <fresh-mirror-of-the-149th-kit-3-payload> \
    <fresh-mirror-of-the-148th-kit-3-payload>
```

Offline; plain python3, no scipy needed; one 149th-driver run takes
~10 s, the whole driver well under a minute. The published capture
of this kit is `output/second-host-verification.txt` (the
verifier's own stdout; deterministic). Two runs byte-identical.
