# n11 154th host kit 6 (audit-only): second-host verification of the 151st host kit 2 (150th kit 3 second-host, 149th kit 10 window (24726982, 3db2b139] audit chain)

Experiment date: 2026-12-06. Long-term lane, 154th host execution,
sixth kit of the session (kit 1: second-host verification of the
149th host kit 14, commit 08d3b42f; kit 2: the 150th host kit 8,
commit 2fcbc352; kit 3: the 150th host kit 9, commit f7f6fd2a;
kit 4: the 150th host kit 10, commit a3a44e19; kit 5: the 151st
host kit 1, commit 98fa6837). Audit-only profile (network 403, no
compiler, GitHub via the connector API only). No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN at
all times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s
are df-pn bookkeeping.**

## Scope

The 151st host kit 2 (push d935c29c) is the second-host verification
of the 150th host kit 3 (push eecc03d3), itself the second-host
verification of the 149th host kit 10, the structural closeout chain
audit of the window (24726982, 3db2b139] (5 commits, 1 merge, the
third bound-bypass window; chain exit b923c724, deep continuation
386610a2). The 154th host kit 5 verified the 151st host kit 1 (the
root of the 151st chain); this kit continues with its kit 2.

## What was verified

1. **Mirror + pins**: the 151st kit 2 payload (4 files) was mirrored
   from main; its 3-entry MANIFEST-sha256 matched (README e997a336...,
   driver bffc33be..., capture ecc3d6a5...), and all 4 git blob sha1s
   equal the live main tree pins (MANIFEST 49d3b4ce..., README
   a2178a61..., driver b550a3ee..., capture e625b8e5...). The two
   input mirrors of the kit 2 driver were re-verified against the
   pins embedded in the published kit 2 driver itself: the 150th
   kit 3 payload (4 files, 3-entry manifest) and the 149th kit 10
   window-audit payload (5 files). All 13 files were fetched fresh
   from main with every git blob sha1 verified against the live
   download banner (13/13) and every sha256 pin recomputed locally
   (0 mismatches).
2. **Live unchanged re-execution** of the 151st kit 2 driver: rc=0
   twice, byte-identical, and byte-identical with the 151st host's
   published capture (sha256
   ecc3d6a58e81d9de86b7514cdb4eff556e30462da93da256f520d7a5b0f9bc8b),
   ALL GATES PASS (24 gate lines, ~1.5 s per run). Each run
   internally re-executes the unchanged 150th kit 3 driver twice,
   which re-runs the unchanged 149th kit 10 window-audit facts, so
   the cross-run determinism of the three-generation chain is
   exercised inside each run.
3. **Host counting**: the 151st kit 2 capture (ecc3d6a5...) is now
   reproduced byte-exactly by two independent hosts (the 151st host's
   own run and this re-verification); the 150th kit 3 capture
   (41497b60...) by three; the 149th kit 10 window-audit capture
   (e43c3ae8...) by four.

## Negative controls (measured on this host before being pinned)

T1: a tampered 150th kit 3 mirror (README byte appended), an input
of the kit 2 driver, is rejected by the unchanged kit 2 driver with
rc=1 on exactly eight gates (1.2/1.3/1.7/4.1/4.2/4.3/4.4/6.T2): the
tamper breaks the mirror's manifest recompute, README pin and git
blob pin, both internal kit 3 driver runs fail rc (the kit 3
driver's own manifest gate fails on the tampered mirror), and the
driver's internal T2 control, which runs the kit 3 driver against
the command-line mirrors, is contaminated (the same non-isolation
the 154th host kits 1-4 disclosed); the internal T1 still passes
(its tampered copy of the already-tampered mirror fails exactly the
kit 3 driver's own manifest gate). T2: a tampered 149th kit 10
dataset (head record first per-file addition bumped) is rejected
with rc=1 on exactly ten gates (2.2/2.3/3.1/3.2/4.1/4.2/4.3/4.4/
5.2/6.T1): the mirror sha256 and git blob pins, both continuity
gates, all four live-run gates, the kit 10 gate-count re-pin and
the internal T1 control all fail closed. T3: a tampered 151st kit
2 mirror (README byte appended) is detected by its own manifest
check (gate 0.2, rc=1, exactly that one gate). T4: fail-closed
wrong-pin self-checks - each wrong-pin variant fails the same check
expression that produces the PASS results. The T1/T2 fail sets were
measured before being pinned and re-measured inside every published
run of this kit's driver; they are deterministic.

## Structural observations (honest disclosure)

1. The kit 2 driver's mirror-pin gates read the live file hashes
   directly (unlike the older x.3 manifest-text gates), so a
   file-only tamper fails the sha256 pin, manifest recompute and
   git blob pin gates together.
2. The kit 2 driver's internal negative controls are not isolated
   from input-mirror tampering because they run against the mirrors
   passed on the command line (the same non-isolation the 154th
   host kits 1-5 disclosed): T1 contaminates 6.T2, T2 contaminates
   6.T1. These are not defects of the kit 2 driver's published
   results - with correct mirrors all internal controls PASS - but
   the contamination fail sets are pinned here as measured facts.

## Result

The 151st host kit 2 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and its published capture is now reproduced by two independent
hosts. FAILURES: 0 (25 checks).

## Reproduction

```
python3 scripts/verify-151st-kit2-second-host-one-hundred-fifty-fourth-host.py \
    <fresh-mirror-of-the-151st-kit-2-payload> \
    <fresh-mirror-of-the-150th-kit-3-payload> \
    <fresh-mirror-of-the-149th-kit-10-payload>
```

Offline; plain python3, no scipy needed; one kit-2-driver run takes
~1.5 s on this host class (it nests two driver generations), the
whole driver runs in seconds. The published capture of this kit is
output/second-host-verification.txt (the verifier's own stdout;
deterministic). Three runs byte-identical, rc=0 each; the capture
sha256 is pinned in the MANIFEST-sha256.

## Epistemic statement

This kit audits reproducibility of a repository closeout-chain
structural audit and its layers of second-host verification. It
performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board remains UNKNOWN.
