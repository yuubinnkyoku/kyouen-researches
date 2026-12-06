# n11 148th host kit 7 (audit-only): second-host verification of the 149th host kit 2 (148th kit 2 second-host, 147th kit 3 closeout window (a630ca6c, 451ff71a])

Experiment date: 2026-12-06. Long-term lane, 148th host execution,
seventh kit of the session (kits 1-6 published earlier the same
day). Audit-only profile identical to hosts 104-149. No
game-theoretic measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The 149th host closed the 148th-host second-host gap for kits 1-5
in its own session; this session's kit 6 already re-verified the
149th kit 1. This kit verifies the 149th host kit 2
(`n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host`,
commit 4055f2a9), itself the second-host verification of the 148th
host kit 2 (commit 23801146), itself the second-host verification of
the 147th host kit 3, the structural closeout chain audit of the
window (a630ca6c, 451ff71a] (9 commits, 97 path-instances, addsSum
29830 / delsSum 17).

## Method

- The 149th kit 2 payload was mirrored from main (5 files; 3
  manifest entries all sha256-matching; all 5 git blob sha1 equal
  to the main listing). The 148th kit 2 payload was mirrored the
  same way as the driver's input (5 files; 3 manifest entries; all
  5 git blob sha1 equal to the main listing).
- The unchanged offline 149th kit 2 driver was run twice from the
  mirrors: rc=0 both, byte-identical, and byte-identical with the
  149th host's published capture (sha256
  64cec2e88c6afc4d2be116e450dc0d807f11e6955cf3cd94484f7072b9a1b15f),
  ALL GATES PASS (25 gate lines). Each run internally re-executes
  the unchanged 148th kit 2 driver twice (its own determinism
  gate), which in turn re-verifies the 147th kit 3 window facts,
  so the underlying cross-run determinism is exercised inside each
  run.
- Tamper propagation control: a single-character additions tamper
  (+1 on the first stats additions, 1013 -> 1014) in the 148th kit
  2 shipped live-recol JSON is rejected by the unchanged 149th
  driver with rc=1 on exactly eight gates (1.2/1.3/1.4/2.1/2.2/
  2.4/2.5/3.2) - fail-closed through the manifest, git-blob-pin,
  sha256-pin, live-execution and triple-agreement layers.

## Result

The 149th host kit 2 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and the 148th kit 2 capture (78b216ee...) is now reproduced
byte-exactly by three independent hosts (148th kit 2's own run, the
149th kit 2 run, and this re-verification), making this host a
fourth host in the 147th kit 3 window-audit verification chain.
FAILURES: 0 (25 checks).

## Negative controls

T1 tamper propagation (above), T2 tampered 149th mirror detected by
the manifest check, T3 fail-closed wrong-pin self-checks: each is
detected by the same check expressions that produce the PASSes.

## Reproduction

```
python3 scripts/verify-149th-kit2-second-host-one-hundred-forty-eighth-host.py \
    <fresh-mirror-of-the-149th-kit-2-payload> \
    <fresh-mirror-of-the-148th-kit-2-payload>
```

Offline; plain python3, no scipy needed; one 149th-driver run takes
~10 s, the whole driver well under a minute. The published capture
of this kit is `output/second-host-verification.txt` (the
verifier's own stdout; deterministic). Two runs byte-identical.
