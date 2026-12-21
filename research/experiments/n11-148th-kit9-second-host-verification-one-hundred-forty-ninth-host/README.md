# n11 149th host kit 13 (audit-only): second-host verification of the 148th host kit 9 (149th kit 4 second-host, 148th kit 1 second-host, 147th kit 1 closeout window (2f90acb9, a630ca6c])

Experiment date: 2026-12-06. Long-term lane, 149th host execution,
thirteenth kit of the session (kits 1-5: second-host verifications of
the 147th/148th kits, commits 42e62ba0/4055f2a9/0f4e1c30/ba680fa3/
22fd58ed; kits 6-10: structural closeout window audits, commits
e8a6f2de/1ed17999/24726982/3db2b139/37154dc8; kits 11-12: second-host
verifications of the 148th kits 7-8, commits 509a8d22/1cfcc3d5).
Audit-only profile. No game-theoretic measurement was made in this
kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The 148th host kits 6-10 re-verified the 149th host kits 1-5; the
remaining second-host gap recorded in the knowledge base is the 148th
host's own kits 6-10. Kits 11-12 closed the first two of those gaps
(the 148th kits 7-8); this kit closes the third: it re-verifies the
148th host kit 9 (commit 4d5a29f2, namespace
n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host),
itself the second-host verification of the 149th host kit 4 (commit
ba680fa3), itself the second-host verification of the 148th host kit 1
(commit 2ccc042c), itself the second-host verification of the 147th
host kit 1, the structural closeout chain audit of the fixed window
(2f90acb9, a630ca6c]: 139 commits, 746 path-instances, 961-entry
ancestry agreement, 21 kit README blob pins.

## What was verified

1. **Mirror + pins**: the 148th kit 9 payload (4 files) was mirrored
   from main; its 3-entry MANIFEST-sha256 matched (README 570b4cd4...,
   driver 572fd37f..., capture 8939baa6...), and all 4 git blob sha1s
   equal the live main tree pins (MANIFEST 63491e12..., README
   39f797b1..., driver 01501699..., capture 552344f6...). The input
   mirrors were re-verified against their own full-path manifests,
   embedded sha256 pins and live git blob pins: the 149th kit 4
   payload (5 files, 5-entry manifest, 4 kit files + session log),
   the 148th kit 1 payload (5 files, 5-entry manifest, 4 kit files +
   session log), the 147th kit 1 payload (4 files, 4-entry manifest,
   3 kit files + session log), and the 147th/148th session logs
   themselves.
2. **Live unchanged re-execution** of the 148th kit 9 driver: rc=0
   twice, byte-identical, and byte-identical with the 148th host's
   published capture (sha256
   8939baa63907c244f3a99a633cc18f5cb1e33a9b1349450aa49143c2b661064e),
   ALL GATES PASS (30 gate lines). Each run internally re-executes
   the unchanged 149th kit 4 driver twice (its determinism gates
   4.1/4.2), which in turn re-executes the unchanged 148th kit 1
   driver twice and re-derives the triple agreement (147th embedded
   DATA / 148th shipped / 149th fresh) offline: 139/139 window shas
   in exact order at fresh positions [35,174), 746/746
   path-instances, 961/961 ancestry, 21/21 blob pins.
3. **Host counting**: the 148th kit 9 capture (8939baa6...) is now
   reproduced byte-exactly by two independent hosts (the 148th host's
   own run and this re-verification); the 149th kit 4 capture
   (7d2ef5d0...) by three (149th, 148th kit 9, this kit); the 148th
   kit 1 capture (301c17bd...) by four (148th, 149th kit 4, 148th
   kit 9, this kit); this host is thereby an independent reproduction
   of the whole (2f90acb9, a630ca6c] window audit chain.

## Negative controls

T1 tamper propagation (this kit's own experiment, distinct from the
148th kit 9 driver's internal T1): a single-digit sa tamper
(98 -> 99) in the 148th kit 1 mirror's shipped live-recol JSON is
rejected by the unchanged 148th kit 9 driver with rc=1 on exactly
seven gates (2.1/2.4/4.1/4.2/4.4/4.5/5.1) - the tamper breaks the
mirror's embedded-pin check and git blob pin, the internal unchanged
149th kit 4 driver runs then fail, and the byte-identity, the
internal FAILURES: 0 report and the transitive re-pin gates all fail
closed; the two failing internal runs stay deterministic, the
DATA-count and window-position re-reports (5.2/5.3) still pass
because the failing internal run re-reports them, and the driver's
own internal tamper/self-check experiments (fresh temporary copies)
are unaffected. T2: a tampered 148th kit 9 mirror (README byte
appended) is detected by its own manifest check (gate 0.2, rc=1,
exactly that one gate). T3: fail-closed wrong-pin self-checks -
each wrong-pin variant fails the same check expression that produces
the PASS results.

## Result

The 148th host kit 9 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and its published capture is now reproduced by two independent
hosts. FAILURES: 0 (29 checks).

## Reproduction

```
python3 scripts/verify-148th-kit9-second-host-one-hundred-forty-ninth-host.py \
    <fresh-mirror-of-the-148th-kit-9-payload> \
    <fresh-mirror-of-the-149th-kit-4-payload> \
    <fresh-mirror-of-the-148th-kit-1-payload> \
    <fresh-mirror-of-the-147th-kit-1-payload> \
    <147th-session-log> <148th-session-log>
```

Offline; plain python3, no scipy needed; one 148th-kit-9-driver run
takes ~2 s on this host class, the whole driver well under a minute.
The published capture of this kit is output/second-host-verification.txt
(the verifier's own stdout; deterministic). Three runs byte-identical,
rc=0 each; the capture sha256 is pinned in the MANIFEST-sha256.

## Epistemic statement

This kit audits reproducibility of a repository closeout-chain
structural audit, its second-host verification, and a
triple-agreement fresh re-collection. It performs no game-theoretic
measurement and makes no claim about any verdict. The standard 11x11
empty board remains UNKNOWN.
