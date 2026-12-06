# n11 149th host kit 11 (audit-only): second-host verification of the 148th host kit 7 (149th kit 2 second-host, 148th kit 2 second-host, 147th kit 3 closeout window (a630ca6c, 451ff71a])

Experiment date: 2026-12-06. Long-term lane, 149th host execution,
eleventh kit of the session (kits 1-5: second-host verifications of the
147th/148th kits, commits 42e62ba0/4055f2a9/0f4e1c30/ba680fa3/22fd58ed;
kits 6-10: structural closeout window audits, commits e8a6f2de/
1ed17999/24726982/3db2b139/37154dc8). Audit-only profile. No
game-theoretic measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The 148th host kits 6-10 re-verified the 149th host kits 1-5; the
remaining second-host gap recorded in the knowledge base is the 148th
host's own kits 6-10. This kit closes the first of those gaps: it
re-verifies the 148th host kit 7 (commit 7918a4fd, namespace
n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host),
itself the second-host verification of the 149th host kit 2 (commit
4055f2a9), itself the second-host verification of the 148th host kit 2
(commit 23801146), itself the second-host verification of the 147th
host kit 3, the structural closeout chain audit of the window
(a630ca6c, 451ff71a] (9 commits, 97 path-instances, addsSum 29830 /
delsSum 17).

## What was verified

1. **Mirror + pins**: the 148th kit 7 payload (4 files) was mirrored
   from main at the head 37154dc8; its 3-entry MANIFEST-sha256 matched
   (README c548231f..., driver fddfc931..., capture 42a51e49...), and
   all 4 git blob sha1s equal the live main tree pins (MANIFEST
   52d8030a..., README ad2b0a8c..., driver f4de32d3..., capture
   03ee7dbc...). The input mirrors were re-verified against their own
   manifests and live git blob pins: the 149th kit 2 payload (5 files,
   3-entry manifest ee61c9aa.../b81c7fba.../de8357ce...) and the 148th
   kit 2 payload (5 files, 3-entry manifest bbac458c.../a5d96879.../
   e0d8945d...).
2. **Live unchanged re-execution** of the 148th kit 7 driver: rc=0
   twice, byte-identical, and byte-identical with the 148th host's
   published capture (sha256
   42a51e4966ee002fead96004695aee0af7d9926c6f797e41013628da01293549),
   ALL GATES PASS (25 gate lines). Each run internally re-executes the
   unchanged 149th kit 2 driver twice (its determinism gates), which
   in turn re-runs the unchanged 148th kit 2 driver twice, which
   re-verifies the 147th kit 3 window facts, so the underlying
   cross-run determinism is exercised inside each run.
3. **Host counting**: the 148th kit 7 capture (42a51e49...) is now
   reproduced byte-exactly by two independent hosts (the 148th host's
   own run and this re-verification); the 149th kit 2 capture
   (64cec2e8...) by three (149th, 148th kit 7, this kit); the 148th
   kit 2 capture (78b216ee...) by four; this host is a fifth host in
   the 147th kit 3 window-audit verification chain (147th, 148th kit
   2, 149th kit 2, 148th kit 7, and now this re-verification).

## Negative controls

T1 tamper propagation (this kit's own experiment, distinct from the
148th kit 7 driver's internal T1): a single-character additions
tamper (+1 on the first stats additions, 1013 -> 1014) in the 148th
kit 2 mirror's live-recol JSON is rejected by the unchanged 148th kit
7 driver with rc=1 on exactly seven gates (2.1/2.5/3.1/3.2/3.4/3.5/
4.1) - the tamper breaks the mirror's manifest check and git blob
pin, the internal unchanged 149th kit 2 driver runs then fail, and
the byte-identity, internal gate count and transitive re-pin gates
all fail closed; the two failing internal runs stay deterministic and
the driver's own internal tamper/self-check experiments (fresh
temporary copies) are unaffected. T2: a tampered 148th kit 7 mirror
(README byte appended) is detected by its own manifest check (gate
0.2, rc=1). T3: fail-closed wrong-pin self-checks - each wrong-pin
variant fails the same check expression that produces the PASS
results.

## Result

The 148th host kit 7 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and its published capture is now reproduced by two independent
hosts. FAILURES: 0 (23 checks).

## Reproduction

```
python3 scripts/verify-148th-kit7-second-host-one-hundred-forty-ninth-host.py \
    <fresh-mirror-of-the-148th-kit-7-payload> \
    <fresh-mirror-of-the-149th-kit-2-payload> \
    <fresh-mirror-of-the-148th-kit-2-payload>
```

Offline; plain python3, no scipy needed; one 148th-kit-7-driver run
takes ~10 s, the whole driver well under a minute. The published
capture of this kit is output/second-host-verification.txt (the
verifier's own stdout; deterministic). Three runs byte-identical,
rc=0 each; the capture sha256 is pinned in the MANIFEST-sha256
(5c9935f852b8a0da064e2a933a0f74fa6b8c622ca4d5e5eb8f0f2037fd0b71f9).

## Epistemic statement

This kit audits reproducibility of a repository closeout-chain
structural audit and its layers of second-host verification. It
performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board remains UNKNOWN.
