# n11 154th host kit 1 (audit-only): second-host verification of the 149th host kit 14 (148th kit 10 second-host, 149th kit 5 second-host, 148th kit 5 merge-bearing closeout window (23801146, fe859c39])

Experiment date: 2026-12-06. Long-term lane, 154th host execution,
first kit of the session. Audit-only profile (network 403, no
compiler, GitHub via the connector API only). No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN at
all times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s
are df-pn bookkeeping.**

## Scope

The 149th host kit 14 (commit f9c02888) is the second-host
verification of the 148th host kit 10 (commit cb763d00), itself the
second-host verification of the 149th host kit 5 (commit 22fd58ed),
itself the second-host verification of the 148th host kit 5 (commit
fc481cbd), the merge-aware structural closeout chain audit of the
merge-bearing window (23801146, fe859c39]: 15 commits = 10 spine + 5
side-arm, 4 merges, 106 path-instances, addsSum 14744 / delsSum 15.
The 150th host kits 8-10 closed the second-host gap for the 149th
kits 11-13; this kit closes the last one, the 149th kit 14, so the
149th kits 11-14 are now all second-host verified.

## What was verified

1. **Mirror + pins**: the 149th kit 14 payload (4 files) was mirrored
   from main; its 3-entry MANIFEST-sha256 matched (README 62035271...,
   driver ee5cc98a..., capture cdd1f0c7...), and all 4 git blob sha1s
   equal the live main tree pins (MANIFEST dfda605b..., README
   9e6282ac..., driver d4e640fc..., capture c9aad8ec...). The input
   mirrors were re-verified against their own manifests, embedded
   sha256 pins and live git blob pins: the 148th kit 10 payload (4
   files, 3-entry manifest), the 149th kit 5 payload (5 files,
   5-entry full-path manifest, 4 kit files + session log) and the
   148th kit 5 payload (5 files, 3-entry kit-relative manifest; the
   published capture is a disclosed non-entry).
2. **Live unchanged re-execution** of the 149th kit 14 driver: rc=0
   twice, byte-identical, and byte-identical with the 149th host's
   published capture (sha256
   cdd1f0c797a8a8a7a97852553d53790502bbbad53450f2407193fa72b0b11261),
   ALL GATES PASS (23 gate lines). Each run internally re-executes the
   unchanged 148th kit 10 driver twice, which re-executes the
   unchanged 149th kit 5 driver twice, which re-executes the
   unchanged 148th kit 5 driver twice, so the cross-run determinism
   of the whole chain is exercised inside each run (~3.2 s per run on
   this host class).
3. **Host counting**: the 149th kit 14 capture (cdd1f0c7...) is now
   reproduced byte-exactly by two independent hosts (the 149th host's
   own run and this re-verification); the 148th kit 10 capture
   (b335b090...) by three (148th, 149th kit 14, this kit); the 149th
   kit 5 capture (3393cce8...) by four; the 148th kit 5 capture
   (358a6c87...) by five. This host is thereby an independent
   reproduction of the whole (23801146, fe859c39] window audit chain.

## Negative controls (measured on this host before being pinned)

T1: a single-character deletions tamper (0 -> 1) in the 148th kit 5
mirror's shipped window-audit JSON - deliberately a different field
from the kit 14 driver's internal additions tamper, so the internal
T1 precondition (first additions == 745) is preserved - is rejected
by the unchanged 149th kit 14 driver with rc=1 on exactly eight gates
(3.2/3.3/3.4/4.1/4.2/4.4/4.5/5.T2): the tamper breaks the mirror's
manifest check, embedded sha256 pin and git blob pin, both internal
148th kit 10 driver runs then fail rc, so the byte-identity, the
gate-count and the ALL-GATES-PASS report all fail closed, and the
driver's own internal T2 also loses its expected exactly-one-gate
fail set. T1b: a tampered 149th kit 5 mirror (README byte appended)
is rejected with rc=1 on exactly nine gates
(2.2/2.3/2.4/4.1/4.2/4.4/4.5/5.T1/5.T2). Both contaminations are the
same honest structural observation: the kit 14 driver's internal
negative controls are not isolated from input-mirror tampering,
because they run the verified driver against the mirrors passed on
the command line. T2: a tampered 149th kit 14 mirror (README byte
appended) is detected by its own manifest check (gate 0.2, rc=1,
exactly that one gate). T3: fail-closed wrong-pin self-checks - each
wrong-pin variant fails the same check expression that produces the
PASS results. The T1/T1b fail sets were measured twice and are
deterministic.

## Result

The 149th host kit 14 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and its published capture is now reproduced by two independent
hosts. FAILURES: 0 (30 checks). With this kit the 149th host kits
11-14 are all second-host verified.

## Reproduction

```
python3 scripts/verify-149th-kit14-second-host-one-hundred-fifty-fourth-host.py \
    <fresh-mirror-of-the-149th-kit-14-payload> \
    <fresh-mirror-of-the-148th-kit-10-payload> \
    <fresh-mirror-of-the-149th-kit-5-payload> \
    <fresh-mirror-of-the-148th-kit-5-payload>
```

Offline; plain python3, no scipy needed; one 149th-kit-14-driver run
takes ~3 s on this host class. The published capture of this kit is
output/second-host-verification.txt (the verifier's own stdout;
deterministic). Three runs byte-identical, rc=0 each; the capture
sha256 is pinned in the MANIFEST-sha256.

## Epistemic statement

This kit audits reproducibility of a merge-aware repository
closeout-chain structural audit, its second-host verifications, and a
fresh re-collection. It performs no game-theoretic measurement and
makes no claim about any verdict. The standard 11x11 empty board
remains UNKNOWN.
