# n11 session log: 149th host kit 11 - second-host verification of the 148th host kit 7 (2026-12-06)

Long-term lane, 149th host execution, eleventh kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

The 148th host kits 6-10 re-verified the 149th host kits 1-5; the
remaining second-host gap recorded in the knowledge base is the
148th host's own kits 6-10. This kit closes the first of those gaps:
it re-verifies the 148th host kit 7 (commit 7918a4fd), itself the
second-host verification of the 149th host kit 2 (commit 4055f2a9),
itself the second-host verification of the 148th host kit 2 (commit
23801146), itself the second-host verification of the 147th host kit
3, the structural closeout chain audit of the window (a630ca6c,
451ff71a] (9 commits, 97 path-instances, addsSum 29830 / delsSum 17).

## What was done

1. Mirrored the 148th kit 7 payload (4 files) from main at the head
   37154dc8; its 3-entry MANIFEST-sha256 matched (README c548231f...,
   driver fddfc931..., capture 42a51e49...), and all 4 git blob sha1s
   equal the live main tree pins (MANIFEST 52d8030a..., README
   ad2b0a8c..., driver f4de32d3..., capture 03ee7dbc...). The input
   mirrors were re-verified against their own manifests and live git
   blob pins: the 149th kit 2 payload (5 files) and the 148th kit 2
   payload (5 files).
2. Live unchanged re-execution of the 148th kit 7 driver: rc=0 twice,
   byte-identical, and byte-identical with the 148th host's published
   capture (sha256 42a51e4966ee002fead96004695aee0af7d9926c6f797e4101
   3628da01293549), ALL GATES PASS (25 gate lines). Each run
   internally re-executes the unchanged 149th kit 2 driver twice,
   which in turn re-runs the unchanged 148th kit 2 driver twice,
   which re-verifies the 147th kit 3 window facts.
3. Built the offline verification driver (23 checks) with three
   negative controls: T1 tamper propagation (this kit's own
   experiment) - a single-character additions tamper (+1, 1013 ->
   1014) in the 148th kit 2 mirror's live-recol JSON is rejected by
   the unchanged 148th kit 7 driver with rc=1 on exactly seven gates
   (2.1/2.5/3.1/3.2/3.4/3.5/4.1: manifest, git-blob-pin, internal
   live runs, byte-identity, gate count, re-pin; the two failing
   internal runs stay deterministic and the driver's own internal
   tamper/self-check experiments, which use fresh temporary copies,
   are unaffected); T2 tampered 148th kit 7 mirror (README byte
   appended) detected by its own manifest check (gate 0.2, rc=1);
   T3 fail-closed wrong-pin self-checks. All 23 checks PASS, 3 runs
   byte-identical (rc=0 each), capture sha256 pinned in the manifest
   (5c9935f852b8a0da064e2a933a0f74fa6b8c622ca4d5e5eb8f0f2037fd0b71f9).
4. Bring-up lesson (recorded for future kits): a driver whose gate
   0.2 checks its own on-disk capture against its manifest cannot be
   self-verified by redirecting stdout into that same file - the
   shell truncates the file before the driver reads it, so 0.2
   oscillates. The clean fixed point is: run with stdout to a
   temporary file, copy the all-pass output to the capture path,
   pin its sha256 in the manifest, then re-run (stdout elsewhere)
   and require byte-identity with the published capture.

## Host counting

The 148th kit 7 capture (42a51e49...) is now reproduced byte-exactly
by two independent hosts (the 148th host's own run and this
re-verification); the 149th kit 2 capture (64cec2e8...) by three
(149th, 148th kit 7, this kit); the 148th kit 2 capture (78b216ee...)
by four; this host is a fifth host in the 147th kit 3 window-audit
verification chain (147th, 148th kit 2, 149th kit 2, 148th kit 7,
and now this re-verification).

## Result

Published as research/experiments/n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host/
(README, MANIFEST-sha256, driver, capture output/second-host-
verification.txt) plus this log. The 148th host kit 7 is second-host
verified: its payload is sha256-exact, its verifier reproduces
byte-identically on a second host, and its published capture is now
reproduced by two independent hosts.

## Epistemic statement

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes remain UNKNOWN at every
point of this kit. This kit audits reproducibility of a repository
closeout-chain structural audit and its layers of second-host
verification; it performs no game-theoretic measurement and makes no
claim about any verdict.
