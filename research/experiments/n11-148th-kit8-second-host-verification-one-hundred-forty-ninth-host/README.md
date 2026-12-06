# n11 149th host kit 12 (audit-only): second-host verification of the 148th host kit 8 (149th kit 3 second-host, 148th kit 3 merge-aware closeout window (451ff71a, 23801146])

Experiment date: 2026-12-06. Long-term lane, 149th host execution,
twelfth kit of the session (kits 1-5: second-host verifications of the
147th/148th kits, commits 42e62ba0/4055f2a9/0f4e1c30/ba680fa3/22fd58ed;
kits 6-10: structural closeout window audits, commits e8a6f2de/
1ed17999/24726982/3db2b139/37154dc8; kit 11: second-host verification
of the 148th kit 7, commit 509a8d22). Audit-only profile. No
game-theoretic measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The 148th host kits 6-10 re-verified the 149th host kits 1-5; the
remaining second-host gap recorded in the knowledge base is the 148th
host's own kits 6-10. Kit 11 closed the first of those gaps (the 148th
kit 7); this kit closes the second: it re-verifies the 148th host kit
8 (commit ad7dc6f8, namespace
n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host),
itself the second-host verification of the 149th host kit 3 (commit
0f4e1c30), itself the second-host verification of the 148th host kit 3
(commit 674a23c2), itself the merge-aware structural closeout chain
audit of the window (451ff71a, 23801146], the first merge-bearing
window in the audit series (14 commits, 68 path-instances, addsSum
27235 / delsSum 34).

## What was verified

1. **Mirror + pins**: the 148th kit 8 payload (4 files) was mirrored
   from main at the head 37154dc8; its 3-entry MANIFEST-sha256 matched
   (README 4a48db81..., driver 4a236064..., capture b6b4226f...), and
   all 4 git blob sha1s equal the live main tree pins (MANIFEST
   cb0e8468..., README b6489ccf..., driver a854e58c..., capture
   25433c7c...). The input mirrors were re-verified against their own
   manifests and live git blob pins: the 149th kit 3 payload (5 files,
   3-entry manifest 5b9c7a44.../a881bf80.../d1bf7562...) and the 148th
   kit 3 payload (5 files, 3-entry manifest 8f1b358f.../4b4d75d0.../
   9af29c29...).
2. **Live unchanged re-execution** of the 148th kit 8 driver: rc=0
   twice, byte-identical, and byte-identical with the 148th host's
   published capture (sha256
   b6b4226fc346511888e9a25321a5cfa443757417135686c4723b1d9c88ad5dc6),
   ALL GATES PASS (24 gate lines). Each run internally re-executes the
   unchanged 149th kit 3 driver twice (its determinism gates 3.1/3.2),
   which in turn re-runs the unchanged 148th kit 3 verifier twice,
   which re-derives the merge-aware window facts from the shipped
   window-audit data, so the underlying cross-run determinism is
   exercised inside each run.
3. **Host counting**: the 148th kit 8 capture (b6b4226f...) is now
   reproduced byte-exactly by two independent hosts (the 148th host's
   own run and this re-verification); the 149th kit 3 capture
   (9808b402...) by three (149th, 148th kit 8, this kit); the 148th
   kit 3 capture (868beb2d...) by four (148th, 149th kit 3, 148th kit
   8, this kit); this host is a fourth host in the (451ff71a,
   23801146] window-audit verification chain (148th kit 3, 149th kit
   3, 148th kit 8, and now this re-verification).

## Negative controls

T1 tamper propagation (this kit's own experiment, distinct from the
148th kit 8 driver's internal T1): a single-character additions
tamper (+1 on the first stats additions, 1247 -> 1248) in the 148th
kit 3 mirror's shipped window-audit JSON is rejected by the unchanged
148th kit 8 driver with rc=1 on exactly seven gates (2.1/2.4/3.1/
3.2/3.4/3.5/4.1) - the tamper breaks the mirror's manifest check and
git blob pin, the internal unchanged 149th kit 3 driver runs then
fail, and the byte-identity, internal gate count and transitive
re-pin gates all fail closed; the two failing internal runs stay
deterministic, the window-aggregate re-report gate (4.2) still passes
because the failing internal run re-reports the aggregates, and the
driver's own internal tamper/self-check experiments (fresh temporary
copies) are unaffected. T2: a tampered 148th kit 8 mirror (README
byte appended) is detected by its own manifest check (gate 0.2, rc=1,
exactly that one gate). T3: fail-closed wrong-pin self-checks - each
wrong-pin variant fails the same check expression that produces the
PASS results.

## Result

The 148th host kit 8 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and its published capture is now reproduced by two independent
hosts. FAILURES: 0 (23 checks).

## Reproduction

```
python3 scripts/verify-148th-kit8-second-host-one-hundred-forty-ninth-host.py \
    <fresh-mirror-of-the-148th-kit-8-payload> \
    <fresh-mirror-of-the-149th-kit-3-payload> \
    <fresh-mirror-of-the-148th-kit-3-payload>
```

Offline; plain python3, no scipy needed; one 148th-kit-8-driver run
takes well under a minute on this host class. The published capture
of this kit is output/second-host-verification.txt (the verifier's
own stdout; deterministic). Three runs byte-identical, rc=0 each;
the capture sha256 is pinned in the MANIFEST-sha256.

## Epistemic statement

This kit audits reproducibility of a merge-aware repository
closeout-chain structural audit and its layers of second-host
verification. It performs no game-theoretic measurement and makes no
claim about any verdict. The standard 11x11 empty board remains
UNKNOWN.
