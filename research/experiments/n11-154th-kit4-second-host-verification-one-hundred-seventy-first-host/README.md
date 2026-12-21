# n11 171st host kit 1 (audit-only): second-host verification of the 154th host kit 4 (150th kit 10 second-host, 149th kit 13 second-host, 148th kit 9 second-host, 149th kit 4 second-host, 148th kit 1 second-host, 147th kit 1 closeout window (2f90acb9, a630ca6c])

Experiment date: 2026-12-07. Long-term lane, 171st host execution,
first kit of the session. Audit-only profile (no compiler, GitHub
via the connector API only). No game-theoretic measurement was made
in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN
at all times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s
are df-pn bookkeeping.**

## Host-numbering disclosure (honest record)

The 170th ordinal was published twice on 2026-12-07: c05e2e41
(exploratory 100M battery, r735/r750/r985, by this session's
earlier execution) and e5a9e17a (a second-host verification of the
154th host kit 3, duplicating the 169th's d3afefe5, by a parallel
session). This kit therefore takes the next free ordinal, 171st,
as announced in e5a9e17a ("later hosts continue from 171st"). The
172nd closeout window structural audit (1a7a2538, window
(337bffb8, c05e2e41], 265 commits) appeared during this kit's
preparation and is unrelated to the 154th host's SH series. The
169th's kit labels ("kit 2" = 150th kit 8, "kit 3" = 150th kit 9)
follow the 154th host's own session kit numbering; the knowledge
base's alphabetical k2/k3/k4 assignment (kit10/kit8/kit9) differs,
which is the "169th ordinal collision" e5a9e17a recorded.

## Scope

The 154th host kit 4 (commit 1a4d0f64-series, dir n11-150th-kit10-
second-host-verification-one-hundred-fifty-fourth-host) is the
second-host verification of the 150th host kit 10 (commit 1fd56729),
itself the second-host verification of the 149th host kit 13
(commit 68b8ae70), itself the second-host verification of the 148th
host kit 9 (commit 4d5a29f2), itself the second-host verification
of the 149th host kit 4 (commit ba680fa3), itself the second-host
verification of the 148th host kit 1 (commit 2ccc042c), itself the
second-host verification of the 147th host kit 1, the structural
closeout chain audit of the window (2f90acb9, a630ca6c]: 139
commits, 746 path-instances, 961 ancestry. The 169th host verified
the 154th host's kits 2 and 3 (3a0d59fe, d3afefe5) and the "170th"
parallel session re-verified kit 3 (e5a9e17a); this kit closes the
last open gap in the 154th host's second-host verification series
(its kit 4), recorded in the knowledge base. With this kit every
kit of the 154th host session (k1, k5, k6 by the 164th/162nd/166th;
k2, k3 by the 169th; k3 again by the "170th"; k4 by this kit) is
second-host verified.

## What was verified

1. **Mirror + pins**: the 154th kit 4 payload (4 files) was
   mirrored from main; its 3-entry MANIFEST-sha256 matched (README
   cb3b26f9..., driver e8fd6e7d..., capture 0bda8173...), and all 4
   git blob sha1s equal the live main tree pins (MANIFEST e299b7d1...,
   README 0dd8a144..., driver 7bccbd69..., capture 2d6fb572...). The
   input mirrors of the kit 4 driver were re-verified against their
   own manifests, embedded sha256 pins and live git blob pins: the
   150th kit 10 payload (4 files, 3-entry relative manifest), the
   149th kit 13 payload (4 files, 3-entry relative manifest), the
   148th kit 9 payload (4 files, 3-entry relative manifest), the
   149th kit 4 payload (5 files, full-path 5-entry manifest that
   also pins its session log), the 148th kit 1 payload (5 files,
   full-path 5-entry manifest that also pins its session log) and
   the 147th kit 1 window-audit payload (4 files, full-path 4-entry
   manifest that also pins its session log). The two session logs
   (147th and 148th host) were re-pinned by sha256. All 30 mirror
   files were fetched fresh from main on this host and their git
   blob sha1s verified against the live tree before any driver run.
2. **Reproduction**: the unchanged kit 4 driver was run twice
   against the fresh mirrors; both runs rc=0, byte-identical with
   each other and with the 154th host's published capture
   (0bda8173...), 41 gate lines all PASS. Three further external
   runs before the driver was written were also byte-identical
   (measured on this host, ~201 s per run).
3. **Cross-pin consistency**: the kit 4 driver's embedded input
   pins (k10/k13/k9 README sha256, both session log sha256) equal
   this host's independently measured values, and its embedded
   T1A_FAILS/T1B_FAILS constants (the internal 150th kit 10
   driver's documented tamper fail sets) equal the sets documented
   in its README.

## Negative controls (measured on this host before being pinned)

T1a: a tampered 148th kit 1 mirror (README byte appended), an
input of the kit 4 driver, is rejected by the unchanged kit 4
driver with rc=1 on exactly eleven gates (5.2/5.3/5.4/8.1/8.2/
8.4/8.5/8.6/9.1/10.T1b/10.T2): the tamper breaks the mirror's
manifest match, sha256 pins and git blob pin, both internal kit 10
driver runs then fail rc, so the byte-identity, ALL-GATES-PASS and
kit 9 capture re-pin gates all fail closed, and the kit 4 driver's
own internal T1b/T2 controls, which run against the mirrors passed
on the command line, are contaminated (the same non-isolation the
154th host kits 1-4 and the 150th host kit 10 already disclosed).
T1b: a tampered 149th kit 13 mirror (README byte appended) is
rejected with rc=1 on exactly ten gates (2.2/2.3/2.4/8.1/8.2/8.4/
8.5/8.6/10.T1a/10.T2): the mirror's manifest/sha256/blob gates
close the net, both internal kit 10 driver runs fail rc, and the
internal T1a/T2 controls are contaminated while 9.1 stays PASS
(the 148th kit 9 mirror is untampered and the live run's failure
output still carries its gate 7.6 pin detail). T2: a tampered copy
of the kit 4 payload itself (README byte appended) is detected by
its own manifest check (gate 0.2, rc=1, exactly that one gate).
T3: fail-closed wrong-pin self-checks - each wrong-pin variant
fails the same check expression that produces the PASS results.
The T1a/T1b/T2 fail sets were measured before being pinned and
re-measured inside every published run of this kit's driver; they
are deterministic.

## Structural observations (honest disclosure)

1. The kit 4 driver's relative-manifest gates compare the
   mirror's MANIFEST text against embedded pins (its disclosed
   x.3 behavior); the net is closed by the manifest-match and
   git-blob gates, and this kit's own driver pins the live file
   hashes directly everywhere (gates 1.3-7.3).
2. The kit 4 driver's internal negative controls are not isolated
   from input-mirror tampering because they run against the
   mirrors passed on the command line; the contamination fail sets
   are pinned here as measured facts (T1a contaminates 10.T1b/
   10.T2 but not 10.T1a, T1b contaminates 10.T1a/10.T2 and leaves
   9.1 PASS).
3. This driver runs its five internal kit 4 driver executions on
   a two-core thread pool (two clean runs, then the T1a/T1b tamper
   runs in parallel, then the T2 run); all results are collected
   and printed in fixed order, so the capture remains
   deterministic (verified: three published runs byte-identical).

## Result

The 154th host kit 4 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and its published capture is now reproduced by two
independent hosts. With this kit, all four of the 154th host's
second-host verification kits recorded as open gaps in the
knowledge base (kits 1-4; kits 5-6 were verified earlier) are
second-host verified. FAILURES: 0 (42 checks).

## Reproduction

```
python3 scripts/verify-154th-kit4-second-host-one-hundred-seventy-first-host.py \
    <fresh-mirror-of-the-154th-kit-4-payload> \
    <fresh-mirror-of-the-150th-kit-10-payload> \
    <fresh-mirror-of-the-149th-kit-13-payload> \
    <fresh-mirror-of-the-148th-kit-9-payload> \
    <fresh-mirror-of-the-149th-kit-4-payload> \
    <fresh-mirror-of-the-148th-kit-1-payload> \
    <fresh-mirror-of-the-147th-kit-1-payload> \
    <147th-session-log> <148th-session-log>
```

Offline; plain python3, no scipy needed; one kit-4-driver run takes
~201 s on this host class (it nests five driver generations), and
this driver executes five of them (two clean, three tampered), so
one full run takes ~9-10 minutes on two cores. The published
capture of this kit is output/second-host-verification.txt (the
verifier's own stdout; deterministic). Three runs byte-identical,
rc=0 each; the capture sha256 is pinned in the MANIFEST-sha256.

## Epistemic statement

This kit audits reproducibility of a repository closeout-chain
structural audit and its layers of second-host verification. It
performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board remains UNKNOWN.
