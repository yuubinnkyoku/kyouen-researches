# n11 session log: 149th host kit 14 - second-host verification of the 148th host kit 10 (2026-12-06)

Long-term lane, 149th host execution, fourteenth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

The 148th host kits 6-10 re-verified the 149th host kits 1-5; the
remaining second-host gap recorded in the knowledge base is the 148th
host's own kits 6-10. Kits 11-13 closed three of those gaps (the 148th
kits 7-9); this kit closes the fourth: it re-verifies the 148th host
kit 10 (commit cb763d00), itself the second-host verification of the
149th host kit 5 (commit 22fd58ed), itself the second-host
verification of the 148th host kit 5 (commit fc481cbd), the
merge-aware structural closeout chain audit of the merge-bearing
window (23801146, fe859c39]: 15 commits = 10 spine + 5 side-arm, 4
merges, 106 path-instances, addsSum 14744 / delsSum 15.

## What was done

1. Mirrored the 148th kit 10 payload (4 files) from main; its 3-entry
   MANIFEST-sha256 matched (README 3fa58734..., driver e739fb50...,
   capture b335b090...), and all 4 git blob sha1s equal the live main
   tree pins (MANIFEST 7da08174..., README f1550cc2..., driver
   d6c3e995..., capture 98f40a89...). The input mirrors were
   re-verified against their own manifests, embedded sha256 pins and
   live git blob pins: the 149th kit 5 payload (5 files, 5-entry
   full-path manifest, 4 kit files + session log) and the 148th kit 5
   payload (5 files, 3-entry kit-relative manifest; the published
   capture is a disclosed non-entry).
2. Live unchanged re-execution of the 148th kit 10 driver: rc=0 twice,
   byte-identical, and byte-identical with the 148th host's published
   capture (sha256
   b335b0901012859f97236c5f1816b83137d3834c0a120628a368a21b6916be74),
   ALL GATES PASS (26 gate lines). Each run internally re-executes the
   unchanged 149th kit 5 driver twice (its determinism gates 3.1/3.2),
   which in turn re-executes the unchanged 148th kit 5 driver twice
   and re-derives the merge characterizations offline (07d6cacf ==
   80e5564e+674a23c2, 50493fa5 == 42e62ba0, c2ffea74 == 4055f2a9,
   43e45348 == 0f4e1c30).
3. Built the offline verification driver (23 checks) with three
   negative controls: T1 tamper propagation (this kit's own
   experiment, distinct from the 148th kit 10 driver's internal T1) -
   a single-character additions tamper (745 -> 746) in the 148th kit 5
   mirror's shipped window-audit JSON is rejected by the unchanged
   148th kit 10 driver with rc=1 on exactly nine gates (2.1/2.2/2.5/
   3.1/3.2/3.4/3.5/4.1/4.2: manifest, embedded-pin, git-blob-pin,
   internal live runs, byte-identity, FAILURES-report, re-pin,
   aggregates); the two failing internal runs stay deterministic and
   the driver's own internal tamper/self-check experiments (fresh
   temporary copies) are unaffected. T2 tampered 148th kit 10 mirror
   (README byte appended) detected by its own manifest check (gate
   0.2, rc=1, exactly that one gate). T3 fail-closed wrong-pin
   self-checks. All 23 checks PASS, 3 runs byte-identical (rc=0 each),
   capture sha256 pinned in the manifest
   (cdd1f0c797a8a8a7a97852553d53790502bbbad53450f2407193fa72b0b11261).
   The T1/T2 fail sets were observed empirically before being pinned
   as expectations, per the kit 11 lesson; the kit 13 bracket-safe
   gate counting and fail extraction were used.

## Host counting

The 148th kit 10 capture (b335b090...) is now reproduced byte-exactly
by two independent hosts (the 148th host's own run and this
re-verification); the 149th kit 5 capture (3393cce8...) by three
(149th, 148th kit 10, this kit); the 148th kit 5 capture (358a6c87...)
by four (148th, 149th kit 5, 148th kit 10, this kit); this host is
thereby an independent reproduction of the whole (23801146,
fe859c39] window audit chain.

## Result

Published as research/experiments/n11-148th-kit10-second-host-verification-one-hundred-forty-ninth-host/
(README, MANIFEST-sha256, driver, capture output/second-host-
verification.txt) plus this log. The 148th host kit 10 is second-host
verified: its payload is sha256-exact, its verifier reproduces
byte-identically on a second host, and its published capture is now
reproduced by two independent hosts. With this kit the 148th host
kits 7-10 are all second-host verified; the remaining gap is the
148th kit 6 (a repair pair, 5ec13ec2/7696dafb, whose verification
chain includes a scipy/HiGHS MIP re-solve).

## Epistemic statement

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes remain UNKNOWN at every
point of this kit. This kit audits reproducibility of a merge-aware
repository closeout-chain structural audit, its second-host
verification, and a fresh re-collection; it performs no
game-theoretic measurement and makes no claim about any verdict.
