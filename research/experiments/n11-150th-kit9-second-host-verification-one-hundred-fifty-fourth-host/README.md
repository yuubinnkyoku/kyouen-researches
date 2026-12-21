# n11 154th host kit 3 (audit-only): second-host verification of the 150th host kit 9 (149th kit 12 second-host, 148th kit 8 second-host, 149th kit 3 second-host, 148th kit 3 merge-aware closeout window (451ff71a, 23801146])

Experiment date: 2026-12-06. Long-term lane, 154th host execution,
third kit of the session (kit 1: second-host verification of the
149th host kit 14, commit 08d3b42f; kit 2: the 150th host kit 8,
commit 2fcbc352). Audit-only profile (network 403, no compiler,
GitHub via the connector API only). No game-theoretic measurement
was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN at
all times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s
are df-pn bookkeeping.**

## Scope

The 150th host kit 9 (commit 0cdbb9a8) is the second-host
verification of the 149th host kit 12 (commit 1cfcc3d5), itself the
second-host verification of the 148th host kit 8 (commit ad7dc6f8),
itself the second-host verification of the 149th host kit 3 (commit
0f4e1c30), itself the second-host verification of the 148th host kit
3 (commit 674a23c2), the merge-aware structural closeout chain audit
of the window (451ff71a, 23801146]: 14 commits, 68 path-instances,
the first merge-bearing window in the audit series. The 154th host
kit 2 started on the 150th host's own kits (its kit 8); this kit
continues with its kit 9 (the 150th kit 10 remains an open gap
recorded in the knowledge base).

## What was verified

1. **Mirror + pins**: the 150th kit 9 payload (4 files) was mirrored
   from main; its 3-entry MANIFEST-sha256 matched (README 07c196ac...,
   driver 4875c2dd..., capture 0137d0b4...), and all 4 git blob sha1s
   equal the live main tree pins (MANIFEST 6c816b53..., README
   17aab6aa..., driver 0191e197..., capture a39686ae...). The input
   mirrors of the kit 9 driver were re-verified against their own
   manifests, embedded sha256 pins and live git blob pins: the 149th
   kit 12 payload (4 files, 3-entry manifest), the 148th kit 8 payload
   (4 files, 3-entry manifest), the 149th kit 3 payload (5 files,
   3-entry manifest; the published capture and the MANIFEST itself
   are disclosed non-entries) and the 148th kit 3 window-audit payload
   (5 files, 3-entry manifest; the structural-audit capture and the
   MANIFEST itself are disclosed non-entries). All 22 mirror files
   were fetched fresh from main with every git blob sha1 verified
   against the live download banner (22/22) and every sha256 pin
   recomputed locally (15/15 manifest-listed files, 0 mismatches).
2. **Live unchanged re-execution** of the 150th kit 9 driver: rc=0
   twice, byte-identical, and byte-identical with the 150th host's
   published capture (sha256
   0137d0b4b8659536a4be63ee15af1d6d11eb04a1ce9ea14303c74971bf21d3fb),
   ALL GATES PASS (28 gate lines). Each run internally re-executes the
   unchanged 149th kit 12 driver twice, which re-executes the
   unchanged 148th kit 8 driver twice, which re-runs the unchanged
   149th kit 3 driver twice, which re-verifies the unchanged 148th
   kit 3 window-audit facts, so the cross-run determinism of the
   whole chain is exercised inside each run (~14 s per run on this
   host class).
3. **Host counting**: the 150th kit 9 capture (0137d0b4...) is now
   reproduced byte-exactly by two independent hosts (the 150th host's
   own run and this re-verification); the 149th kit 12 capture
   (c7600971...) by three; the 148th kit 8 capture (b6b4226f...) by
   four; the 149th kit 3 capture (8835e39b...) by five; the 148th kit 3
   window-audit capture (fd9c8166...) by six. This host is thereby a
   seventh host in the 148th kit 3 window-audit verification chain.

## Negative controls (measured on this host before being pinned)

T1a: a tampered 148th kit 8 mirror (README byte appended), an input
of the kit 9 driver's internal kit 12 driver, is rejected by the
unchanged kit 9 driver with rc=1 on exactly ten gates
(2.2/2.4/5.1/5.2/5.4/5.5/5.6/6.T1/6.T1b/6.T2): the tamper breaks the
mirror's manifest match and git blob pin, both internal kit 11 driver
runs then fail rc, so the byte-identity, gate-count and
ALL-GATES-PASS gates all fail closed, the 148th kit 8 capture re-pin
detail is never printed, and the driver's own internal T1/T1b/T2
controls, which run against the mirrors passed on the command line,
are contaminated (the same non-isolation the 154th host kits 1-2
already disclosed). T1b: a tampered 149th kit 12 mirror (README byte
appended) is rejected with rc=1 on exactly nine gates
(1.2/1.4/5.1/5.2/5.4/5.5/6.T1/6.T1b/6.T3): here the driver's
internal T2 still passes (its tampered copy of the already-tampered
mirror fails exactly its own manifest gate) but its internal T3
wrong-pin self-check reads the tampered mirror and fails. T2: a
tampered 150th kit 9 mirror (README byte appended) is detected by its
own manifest check (gate 0.2, rc=1, exactly that one gate). T3:
fail-closed wrong-pin self-checks - each wrong-pin variant fails the
same check expression that produces the PASS results. The T1a/T1b
fail sets were measured before being pinned and re-measured inside
every published run of this kit's driver; they are deterministic.

## Structural observations (honest disclosure)

1. The kit 9 driver's gates x.3 ("sha256 pins") compare the mirror's
   MANIFEST text against the embedded pins rather than the live file
   hashes, so a file-only tamper passes x.3 (measured: T1a keeps 2.3,
   T1b keeps 1.3). The net is still closed: a file-only tamper fails
   the manifest-match gate x.2 and the git-blob gate x.4, and a
   consistent file+manifest tamper fails x.3 and x.4. This kit's own
   driver pins the live file hashes directly (gates 1.3-5.3).
2. The kit 9 driver's internal negative controls are not isolated
   from input-mirror tampering because they run against the mirrors
   passed on the command line; the contamination fail sets are pinned
   here as measured facts (T1a contaminates 6.T1/6.T1b/6.T2, T1b
   contaminates 6.T1/6.T1b and flips 6.T3).

## Result

The 150th host kit 9 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and its published capture is now reproduced by two independent
hosts. FAILURES: 0 (34 checks).

## Reproduction

```
python3 scripts/verify-150th-kit9-second-host-one-hundred-fifty-fourth-host.py \
    <fresh-mirror-of-the-150th-kit-9-payload> \
    <fresh-mirror-of-the-149th-kit-12-payload> \
    <fresh-mirror-of-the-148th-kit-8-payload> \
    <fresh-mirror-of-the-149th-kit-3-payload> \
    <fresh-mirror-of-the-148th-kit-3-payload>
```

Offline; plain python3, no scipy needed; one kit-9-driver run takes
~14 s on this host class (it nests three driver generations), the
whole driver a few minutes. The published capture of this kit is
output/second-host-verification.txt (the verifier's own stdout;
deterministic). Three runs byte-identical, rc=0 each; the capture
sha256 is pinned in the MANIFEST-sha256.

## Epistemic statement

This kit audits reproducibility of a repository closeout-chain
structural audit and its layers of second-host verification. It
performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board remains UNKNOWN.
