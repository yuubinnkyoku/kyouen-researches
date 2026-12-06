# n11 150th host kit 9 (audit-only): second-host verification of the 149th host kit 12 (148th kit 8 second-host, 149th kit 3 second-host, 148th kit 3 merge-aware closeout window (451ff71a, 23801146])

Experiment date: 2026-12-06. Long-term lane, 150th host execution,
ninth kit of the session (kits 1-8: second-host verification of
the 148th kit 6 and the 149th kits 10/9/8/7/6/11 plus the
closeout window audit (3db2b139, 63976e47], commits 63976e47 /
01d3d992 + 337bffb8 / eecc03d3 / 1a8e779e / 1abc4e0d / ef2205a0 /
b676e3f1 / 75407528, with the repairs 08a368fe and 2efba8d1).
Audit-only profile. No game-theoretic measurement was made in
this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN
at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 150th host kits 3-7 re-verified the 149th host kits 10/9/8/7/6
and the 150th kit 8 re-verified the 149th kit 11; the remaining
second-host gap recorded in the knowledge base is the 149th
host's own kits 12-14. This kit closes the second of those gaps:
it re-verifies the 149th host kit 12 (commit 1cfcc3d5, namespace
n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host),
itself the second-host verification of the 148th host kit 8
(commit ad7dc6f8), itself the second-host verification of the
149th host kit 3 (commit 0f4e1c30), itself the second-host
verification of the 148th host kit 3 (commit 674a23c2), the
merge-aware structural closeout chain audit of the window
(451ff71a, 23801146] (14 commits, 68 path-instances, the first
merge-bearing window in the audit series).

## What was verified

1. **Mirror + pins**: the 149th kit 12 payload (4 files) was
   mirrored from main (the namespace is untouched since its
   publication commit 1cfcc3d5); its 3-entry MANIFEST-sha256
   matched (README a30e6a05..., driver 951a4f3f..., capture
   c7600971...), and all 4 git blob sha1s equal the live main
   tree pins (MANIFEST 6d743aa2..., README 8b40a43f..., driver
   d01736e0..., capture a5281ac7...). The input mirrors of the
   kit 12 driver were re-verified against their own manifests and
   live git blob pins: the 148th kit 8 payload (4 files, 3-entry
   manifest 4a48db81.../4a236064.../b6b4226f..., blobs
   cb0e8468.../b6489ccf.../a854e58c.../25433c7c...), the 149th
   kit 3 payload (5 files, 3-entry manifest 5b9c7a44.../
   a881bf80.../d1bf7562..., blobs 2b42e46a.../3ed14aea.../
   14ba0c47.../8835e39b.../6ad3c29d...) and the 148th kit 3
   payload (5 files, 3-entry manifest 8f1b358f.../4b4d75d0.../
   9af29c29..., blobs 098184bb.../56974d35.../92b89154.../
   fd9c8166.../77eddf78...).
2. **Live unchanged re-execution** of the 149th kit 12 driver:
   rc=0 twice, byte-identical, and byte-identical with the 149th
   host's published capture (sha256
   c7600971a1746cd47d7925850a1b443f8d996105c43038072101dde32750258e),
   ALL GATES PASS (23 gate lines). Each run internally
   re-executes the unchanged 148th kit 8 driver twice (its
   determinism gates), which in turn re-runs the unchanged 149th
   kit 3 driver twice, which re-verifies the 148th kit 3
   merge-aware window facts, so the underlying cross-run
   determinism is exercised inside each run.
3. **Host counting**: the 149th kit 12 capture (c7600971...) is
   now reproduced byte-exactly by two independent hosts (the
   149th host's own run and this re-verification); the 148th kit
   8 capture (b6b4226f...) by three; the 149th kit 3 capture
   (9808b402...) by four; the 148th kit 3 capture by five; this
   host is a sixth host in the 148th kit 3 window-audit
   verification chain (148th, 149th kit 3, 148th kit 8, 149th kit
   12, and now this re-verification).

## Negative controls

T1 tamper propagation (this kit's own experiment, distinct from
the kit 12 driver's internal T1): a single-character additions
tamper (+1 on the first stats additions, 1247 -> 1248) in the
148th kit 3 mirror's window-audit JSON is rejected by the
unchanged kit 12 driver with rc=1 on exactly six gates (3.2/3.4/
4.1/4.2/4.4/4.5) - the tamper breaks the mirror's manifest check
and git blob pin, the internal unchanged 148th kit 8 driver runs
then fail, and the byte-identity, gate count and re-pin gates all
fail closed; the driver then aborts fail-closed on its own
internal-T1 precondition assert (its negative-control section
expects the untampered 1247), so its 5.* gates are never printed
(20 gate lines total). T1b: the same additions tamper applied to
the 149th kit 3 mirror's window-audit JSON (a different input of
the same driver) is rejected with rc=1 on exactly eight gates
(2.2/2.4/4.1/4.2/4.4/4.5/5.T1/5.T2, all 23 gate lines printed,
the last two because the driver's own internal T1 and T2
experiments then also see the tampered input mirror and their
expected internal fail sets no longer match). T2: a tampered
kit 12 mirror (README byte appended) is detected by its own
manifest check (gate 0.2, rc=1, the only failing gate). T3:
fail-closed wrong-pin self-checks - each wrong-pin variant fails
the same check expression that produces the PASS results.

## Result

The 149th host kit 12 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a
second host, and its published capture is now reproduced by two
independent hosts. FAILURES: 0 (28 checks).

## Reproduction

```
python3 scripts/verify-149th-kit12-second-host-one-hundred-fiftieth-host.py \
    <fresh-mirror-of-the-149th-kit-12-payload> \
    <fresh-mirror-of-the-148th-kit-8-payload> \
    <fresh-mirror-of-the-149th-kit-3-payload> \
    <fresh-mirror-of-the-148th-kit-3-payload>
```

Offline; plain python3, no scipy needed; one kit-12-driver run
takes well under a minute (it nests three driver generations),
the whole driver a few minutes. The published capture of this kit
is output/second-host-verification.txt (the verifier's own
stdout; deterministic). Three runs byte-identical, rc=0 each; the
capture sha256 is pinned in the MANIFEST-sha256.

## Epistemic statement

This kit audits reproducibility of a merge-aware repository
closeout-chain structural audit and its layers of second-host
verification. It performs no game-theoretic measurement and makes
no claim about any verdict. The standard 11x11 empty board
remains UNKNOWN.
