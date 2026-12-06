# n11 154th host kit 4 (audit-only): second-host verification of the 150th host kit 10 (149th kit 13 second-host, 148th kit 9 second-host, 149th kit 4 second-host, 148th kit 1 second-host, 147th kit 1 closeout window (2f90acb9, a630ca6c])

Experiment date: 2026-12-06. Long-term lane, 154th host execution,
fourth kit of the session (kit 1: second-host verification of the
149th host kit 14, commit 08d3b42f; kit 2: the 150th host kit 8,
commit 2fcbc352; kit 3: the 150th host kit 9, commit f7f6fd2a).
Audit-only profile (network 403, no compiler, GitHub via the
connector API only). No game-theoretic measurement was made in this
kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN at
all times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s
are df-pn bookkeeping.**

## Scope

The 150th host kit 10 (commit 1fd56729) is the second-host
verification of the 149th host kit 13 (commit 68b8ae70), itself the
second-host verification of the 148th host kit 9 (commit 4d5a29f2),
itself the second-host verification of the 149th host kit 4 (commit
ba680fa3), itself the second-host verification of the 148th host kit
1 (commit 2ccc042c), itself the second-host verification of the 147th
host kit 1, the structural closeout chain audit of the window
(2f90acb9, a630ca6c]: 139 commits, 746 path-instances, 961 ancestry.
The 154th host kits 2-3 verified the 150th host's kits 8 and 9; this
kit closes the last open gap in the 150th host's second-host
verification series (its kit 10), recorded in the knowledge base.

## What was verified

1. **Mirror + pins**: the 150th kit 10 payload (4 files) was mirrored
   from main; its 3-entry MANIFEST-sha256 matched (README 8be0d091...,
   driver f1ce64b3..., capture b5a6b149...), and all 4 git blob sha1s
   equal the live main tree pins (MANIFEST 57320e14..., README
   1c0f6bc6..., driver bea2c9e6..., capture 629dc322...). The input
   mirrors of the kit 10 driver were re-verified against their own
   manifests, embedded sha256 pins and live git blob pins: the 149th
   kit 13 payload (4 files, 3-entry relative manifest), the 148th kit
   9 payload (4 files, 3-entry relative manifest), the 149th kit 4
   payload (5 files, full-path 5-entry manifest that also pins its
   session log), the 148th kit 1 payload (5 files, full-path 5-entry
   manifest that also pins its session log) and the 147th kit 1
   window-audit payload (4 files, full-path 4-entry manifest that also
   pins its session log). The two session logs (147th and 148th host)
   were re-pinned by sha256. All 26 mirror files (the kit 10 payload
   plus its five input payloads and the two session logs) were
   fetched fresh from main with every git blob sha1 verified against
   the live download banner (24/24 kit files) and every sha256 pin
   recomputed locally (0 mismatches).
2. **Live unchanged re-execution** of the 150th kit 10 driver: rc=0
   twice, byte-identical, and byte-identical with the 150th host's
   published capture (sha256
   b5a6b149eefa21d3e0667dca216628d34a7e07753074e91827ceabdfd3b36e1a),
   ALL GATES PASS (34 gate lines). Each run internally re-executes the
   unchanged 149th kit 13 driver twice, which re-executes the
   unchanged 148th kit 9 driver twice, which re-runs the unchanged
   149th kit 4 driver twice, which re-runs the unchanged 148th kit 1
   driver twice, which re-verifies the unchanged 147th kit 1
   window-audit facts, so the cross-run determinism of the whole
   five-generation chain is exercised inside each run (~35 s per run
   on this host class).
3. **Host counting**: the 150th kit 10 capture (b5a6b149...) is now
   reproduced byte-exactly by two independent hosts (the 150th host's
   own run and this re-verification); the 149th kit 13 capture
   (e1fabc13...) by three; the 148th kit 9 capture (8939baa6...) by
   four; the 149th kit 4 capture (7d2ef5d0...) by five; the 148th kit
   1 capture (301c17bd...) by six; the 147th kit 1 window-audit
   capture by seven. This host is thereby an eighth host in the 147th
   kit 1 window-audit verification chain.

## Negative controls (measured on this host before being pinned)

T1a: a tampered 148th kit 1 mirror (README byte appended), an input
of the kit 10 driver's internal kit 13 driver, is rejected by the
unchanged kit 10 driver with rc=1 on exactly ten gates
(4.2/4.3/4.4/7.1/7.2/7.4/7.5/7.6/8.T1b/8.T2): the tamper breaks the
mirror's manifest match, sha256 pins and git blob pin, both internal
kit 13 driver runs then fail rc, so the byte-identity, gate-count,
ALL-GATES-PASS and kit 9 capture re-pin gates all fail closed. The
driver's internal T1 still passes (its sa-tamper copy of the
README-tampered mirror hits the same expected kit 13 driver failure
set, because the README tamper does not touch the live-recol JSON
the sa precondition reads), but its internal T1b and T2 controls,
which run against the mirrors passed on the command line, are
contaminated (the same non-isolation the 154th host kits 1-3 and the
150th host kit 10 itself already disclosed). T1b: a tampered 149th
kit 13 mirror (README byte appended) is rejected with rc=1 on
exactly nine gates (1.2/1.4/7.1/7.2/7.4/7.5/8.T1/8.T1b/8.T3): the
kit 10 driver's gate 1.3 still passes because it compares the
(untampered) manifest text against the embedded pins rather than the
live file hashes; the manifest-match and blob-pin gates close the
net. Both internal kit 13 driver runs fail rc (the kit 13 driver's
own manifest gate 0.2 fails on the tampered mirror), the internal
T1/T1b controls are contaminated, the internal T2 still passes (its
tampered copy of the already-tampered mirror fails exactly its own
manifest gate) and the internal T3 wrong-pin self-check reads the
tampered mirror and fails. T2: a tampered 150th kit 10 mirror (README
byte appended) is detected by its own manifest check (gate 0.2,
rc=1, exactly that one gate). T3: fail-closed wrong-pin self-checks -
each wrong-pin variant fails the same check expression that produces
the PASS results. The T1a/T1b fail sets were measured before being
pinned and re-measured inside every published run of this kit's
driver; they are deterministic.

## Structural observations (honest disclosure)

1. The kit 10 driver's gate 1.3 (and the corresponding x.3 gates of
   its relative-manifest inputs) compare the mirror's MANIFEST text
   against the embedded pins rather than the live file hashes, so a
   file-only tamper passes them (measured: T1b keeps 1.3). The net is
   still closed: a file-only tamper fails the manifest-match gate
   1.2 and the git-blob gate 1.4, and a consistent file+manifest
   tamper fails 1.3 and 1.4. The full-path-manifest inputs (149th kit
   4, 148th kit 1, 147th kit 1) pin the live file hashes directly in
   the kit 10 driver's x.3 gates, and this kit's own driver pins the
   live file hashes directly everywhere (gates 1.3-6.3).
2. The kit 10 driver's internal negative controls are not isolated
   from input-mirror tampering because they run against the mirrors
   passed on the command line; the contamination fail sets are
   pinned here as measured facts (T1a contaminates 8.T1b/8.T2 but not
   8.T1, T1b contaminates 8.T1/8.T1b and flips 8.T3).

## Result

The 150th host kit 10 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and its published capture is now reproduced by two independent
hosts. With this kit, all three of the 150th host's second-host
verification kits recorded as open gaps (kits 8, 9 and 10) are
second-host verified. FAILURES: 0 (41 checks).

## Reproduction

```
python3 scripts/verify-150th-kit10-second-host-one-hundred-fifty-fourth-host.py \
    <fresh-mirror-of-the-150th-kit-10-payload> \
    <fresh-mirror-of-the-149th-kit-13-payload> \
    <fresh-mirror-of-the-148th-kit-9-payload> \
    <fresh-mirror-of-the-149th-kit-4-payload> \
    <fresh-mirror-of-the-148th-kit-1-payload> \
    <fresh-mirror-of-the-147th-kit-1-payload> \
    <147th-session-log> <148th-session-log>
```

Offline; plain python3, no scipy needed; one kit-10-driver run takes
~35 s on this host class (it nests four driver generations), the
whole driver a few minutes. The published capture of this kit is
output/second-host-verification.txt (the verifier's own stdout;
deterministic). Three runs byte-identical, rc=0 each; the capture
sha256 is pinned in the MANIFEST-sha256.

## Epistemic statement

This kit audits reproducibility of a repository closeout-chain
structural audit and its layers of second-host verification. It
performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board remains UNKNOWN.
