# n11 session log: 149th host kit 12 - second-host verification of the 148th host kit 8 (2026-12-06)

Long-term lane, 149th host execution, twelfth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

The 148th host kits 6-10 re-verified the 149th host kits 1-5; the
remaining second-host gap recorded in the knowledge base is the 148th
host's own kits 6-10. Kit 11 closed the first of those gaps (the 148th
kit 7); this kit closes the second: it re-verifies the 148th host kit
8 (commit ad7dc6f8), itself the second-host verification of the 149th
host kit 3 (commit 0f4e1c30), itself the second-host verification of
the 148th host kit 3 (commit 674a23c2), itself the merge-aware
structural closeout chain audit of the window (451ff71a, 23801146],
the first merge-bearing window in the audit series (14 commits, 68
path-instances, addsSum 27235 / delsSum 34).

## What was done

1. Mirrored the 148th kit 8 payload (4 files) from main at the head
   37154dc8; its 3-entry MANIFEST-sha256 matched (README 4a48db81...,
   driver 4a236064..., capture b6b4226f...), and all 4 git blob sha1s
   equal the live main tree pins (MANIFEST cb0e8468..., README
   b6489ccf..., driver a854e58c..., capture 25433c7c...). The input
   mirrors were re-verified against their own manifests and live git
   blob pins: the 149th kit 3 payload (5 files) and the 148th kit 3
   payload (5 files).
2. Live unchanged re-execution of the 148th kit 8 driver: rc=0 twice,
   byte-identical, and byte-identical with the 148th host's published
   capture (sha256 b6b4226fc346511888e9a25321a5cfa443757417135686c472
   3b1d9c88ad5dc6), ALL GATES PASS (24 gate lines). Each run
   internally re-executes the unchanged 149th kit 3 driver twice
   (its determinism gates 3.1/3.2), which in turn re-runs the
   unchanged 148th kit 3 verifier twice, which re-derives the
   merge-aware window facts from the shipped window-audit data.
3. Built the offline verification driver (23 checks) with three
   negative controls: T1 tamper propagation (this kit's own
   experiment, distinct from the 148th kit 8 driver's internal T1) -
   a single-character additions tamper (+1, 1247 -> 1248) in the
   148th kit 3 mirror's shipped window-audit JSON is rejected by the
   unchanged 148th kit 8 driver with rc=1 on exactly seven gates
   (2.1/2.4/3.1/3.2/3.4/3.5/4.1: manifest, git-blob-pin, internal
   live runs, byte-identity, gate count, re-pin; the two failing
   internal runs stay deterministic, the window-aggregate re-report
   gate 4.2 still passes because the failing internal run re-reports
   the aggregates, and the driver's own internal tamper/self-check
   experiments, which use fresh temporary copies, are unaffected);
   T2 tampered 148th kit 8 mirror (README byte appended) detected by
   its own manifest check (gate 0.2, rc=1, exactly that one gate); T3
   fail-closed wrong-pin self-checks. All 23 checks PASS, 3 runs
   byte-identical (rc=0 each), capture sha256 pinned in the manifest
   (c7600971a1746cd47d7925850a1b443f8d996105c43038072101dde32750258e).
   The T1/T2 fail sets were observed empirically before being pinned
   as expectations, per the kit 11 lesson.

## Host counting

The 148th kit 8 capture (b6b4226f...) is now reproduced byte-exactly
by two independent hosts (the 148th host's own run and this
re-verification); the 149th kit 3 capture (9808b402...) by three
(149th, 148th kit 8, this kit); the 148th kit 3 capture (868beb2d...)
by four (148th, 149th kit 3, 148th kit 8, this kit); this host is a
fourth host in the (451ff71a, 23801146] window-audit verification
chain (148th kit 3, 149th kit 3, 148th kit 8, and now this
re-verification).

## Result

Published as research/experiments/n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host/
(README, MANIFEST-sha256, driver, capture output/second-host-
verification.txt) plus this log. The 148th host kit 8 is second-host
verified: its payload is sha256-exact, its verifier reproduces
byte-identically on a second host, and its published capture is now
reproduced by two independent hosts.

## Epistemic statement

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes remain UNKNOWN at every
point of this kit. This kit audits reproducibility of a merge-aware
repository closeout-chain structural audit and its layers of
second-host verification; it performs no game-theoretic measurement
and makes no claim about any verdict.
