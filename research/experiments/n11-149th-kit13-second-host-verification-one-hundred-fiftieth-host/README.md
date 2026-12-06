# n11 150th host kit 10 (audit-only): second-host verification of the 149th host kit 13 (148th kit 9 second-host, 149th kit 4 second-host, 148th kit 1 second-host, 147th kit 1 closeout window (2f90acb9, a630ca6c])

Experiment date: 2026-12-06. Long-term lane, 150th host execution,
tenth kit of the session (kits 1-9: second-host verification of
the 148th kit 6 and the 149th kits 10/9/8/7/6/11/12 plus the
closeout window audit (3db2b139, 63976e47], commits 63976e47 /
01d3d992 + 337bffb8 / eecc03d3 / 1a8e779e / 1abc4e0d / ef2205a0 /
b676e3f1 / 75407528 / 0cdbb9a8, with the repairs 08a368fe and
2efba8d1). Audit-only profile. No game-theoretic measurement was
made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN
at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 150th host kits 3-9 re-verified the 149th host kits
10/9/8/7/6/11/12; the remaining second-host gap recorded in the
knowledge base is the 149th host's own kits 13-14. This kit closes
the third of those gaps: it re-verifies the 149th host kit 13
(commit 68b8ae70, namespace
n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host),
itself the second-host verification of the 148th host kit 9
(commit 4d5a29f2), itself the second-host verification of the
149th host kit 4 (commit ba680fa3), itself the second-host
verification of the 148th host kit 1 (commit 2ccc042c), itself
the second-host verification of the 147th host kit 1, the
structural closeout chain audit of the window (2f90acb9,
a630ca6c] (139 commits, 746 path-instances, 961 ancestry).

## What was verified

1. **Mirror + pins**: the 149th kit 13 payload (4 files) was
   mirrored from main (the namespace is untouched since its
   publication commit 68b8ae70); its 3-entry MANIFEST-sha256
   matched (README dcdaa6ed..., driver ceeefd17..., capture
   e1fabc13...), and all 4 git blob sha1s equal the live main
   tree pins (MANIFEST e812aedb..., README ec3e32bd..., driver
   90d175e6..., capture 3ee8da66...). The input mirrors of the
   kit 13 driver were re-verified against their own manifests and
   live git blob pins: the 148th kit 9 payload (4 files, relative
   3-entry manifest), the 149th kit 4 payload (5 files, full-path
   5-entry manifest that also pins its session log), the 148th
   kit 1 payload (5 files, full-path 5-entry manifest that also
   pins its session log) and the 147th kit 1 payload (4 files,
   full-path 4-entry manifest that also pins its session log);
   the 147th and 148th session logs were additionally re-pinned
   by sha256 as driver arguments.
2. **Live unchanged re-execution** of the 149th kit 13 driver:
   rc=0 twice, byte-identical, and byte-identical with the 149th
   host's published capture (sha256
   e1fabc13def0cddd0da74cf6c809cc133f069ff381340bdae1aabab2376614eb),
   ALL GATES PASS (29 gate lines). Each run internally
   re-executes the unchanged 148th kit 9 driver twice (its
   determinism gates), which in turn re-runs the unchanged 149th
   kit 4 driver twice, which re-runs the unchanged 148th kit 1
   driver twice, which re-verifies the 147th kit 1 window facts,
   so the underlying cross-run determinism is exercised inside
   each run.
3. **Host counting**: the 149th kit 13 capture (e1fabc13...) is
   now reproduced byte-exactly by two independent hosts (the
   149th host's own run and this re-verification); the 148th kit
   9 capture (8939baa6...) by three; the 149th kit 4 capture
   (7d2ef5d0...) by four; the 148th kit 1 capture (301c17bd...)
   by five; the 147th kit 1 structural audit by six; this host is
   a seventh host in the 147th kit 1 window-audit verification
   chain.

## Negative controls

T1 tamper propagation (this kit's own experiment, distinct from
the kit 13 driver's internal T1): a single-character tamper (+1
on the first "sa" stats additions, 98 -> 99) in the 148th kit 1
mirror's live-recol JSON is rejected by the unchanged kit 13
driver with rc=1 on exactly seven gates (3.2/3.3/3.4/6.1/6.2/
6.4/6.5) - the tamper breaks the mirror's full-path manifest
check, its sha256 pin table (which pins the recol directly) and
its git blob pin, the internal unchanged 148th kit 9 driver runs
then fail, and the byte-identity and gate-count gates fail
closed; the driver then aborts fail-closed on its own
internal-T1 precondition assert (its negative-control section
expects the untampered 98), so its 7.* gates are never printed
(26 gate lines of 29). T1b: the same tamper applied to the 149th
kit 4 mirror's live-recol JSON (a different input of the same
driver) is rejected with rc=1 on exactly nine gates (2.2/2.3/
2.4/6.1/6.2/6.4/6.5/7.T1/7.T2, all 29 gate lines printed, the
last two because the driver's own internal T1 and T2 experiments
then also see the tampered input mirror and their expected
internal fail sets no longer match). T2: a tampered kit 13
mirror (README byte appended) is detected by its own manifest
check (gate 0.2, rc=1, the only failing gate). T3: fail-closed
wrong-pin self-checks - each wrong-pin variant fails the same
check expression that produces the PASS results.

## Result

The 149th host kit 13 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a
second host, and its published capture is now reproduced by two
independent hosts. FAILURES: 0 (34 checks).

## Reproduction

```
python3 scripts/verify-149th-kit13-second-host-one-hundred-fiftieth-host.py \
    <fresh-mirror-of-the-149th-kit-13-payload> \
    <fresh-mirror-of-the-148th-kit-9-payload> \
    <fresh-mirror-of-the-149th-kit-4-payload> \
    <fresh-mirror-of-the-148th-kit-1-payload> \
    <fresh-mirror-of-the-147th-kit-1-payload> \
    <147th-session-log> <148th-session-log>
```

Offline; plain python3, no scipy needed; one kit-13-driver run
takes a few seconds (it nests four driver generations), the
whole driver well under two minutes. The published capture of
this kit is output/second-host-verification.txt (the verifier's
own stdout; deterministic). Three runs byte-identical, rc=0
each; the capture sha256 is pinned in the MANIFEST-sha256.

## Epistemic statement

This kit audits reproducibility of a repository closeout-chain
structural audit, its second-host verification, and a
triple-agreement fresh re-collection. It performs no
game-theoretic measurement and makes no claim about any verdict.
The standard 11x11 empty board remains UNKNOWN.
