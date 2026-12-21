# n11 session log: 148th host kit 4 - second-host verification of the 147th host kit 2 (2026-12-06)

Long-term lane, 148th host execution, fourth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

The 147th host published three kits; kit 2 was the second-host
verification of the 139th host kit 1 (w3q-both-sides-spectrum-20261206,
K1716/K1717) together with its in-place payload repair (commit
105e91b0: the objects file restored byte-exact, the permanently
unverifiable pyc manifest line dropped, 32 -> 31 entries). Kits 1-3 of
this session had already second-host-verified the 147th kits 1 and 3
and closed the merge-bearing window (451ff71a, 23801146]. This kit
closes the last 147th-host kit: the second-host verification of kit 2.

## What was done

1. Mirrored the 147th kit 2 payload from main (8 files) and the
   repaired 139th kit from main (33 files). The 147th kit's own
   6-entry MANIFEST-sha256 matched all entries; the 139th kit's
   repaired 31-entry MANIFEST-sha256 (af37ee00... / 9241f77c...)
   matched all entries; every mirrored file's locally recomputed
   git blob sha1 equals the API-reported sha of the live tree
   listing (collected at main HEAD c2ffea74...).
2. Ran the 147th kit 2 offline driver twice unchanged against the
   139th mirror: rc=0 both, byte-identical, and byte-identical with
   the 147th host's published capture (7ccf3372...), all 26 gates
   PASS. The live run internally re-executed the unchanged 139th
   driver twice and re-derived its post-repair capture sha256
   (18b25a79...) byte-exactly - this host is the third host to
   reproduce that capture - and re-verified the 139th-vs-repaired
   one-line cross-host diff (gate 0.1: "32 entries" vs "31 entries").
3. Tamper propagation control: a witness_size 20->21 tamper in the
   139th payload is rejected by the unchanged 147th driver with rc=1
   on exactly six gates (1.3/4.1/4.2/4.4/4.5/5.2) - fail-closed
   through both verification layers.
4. Built and published this verification kit (driver with embedded
   sha256/git-blob-sha1 pins, shipped live-trees JSON, negative
   controls T1-T3). Driver bug found by its own gate during
   bring-up: the T1 failure-list parser matched lines ending in
   "FAIL" and missed gates whose FAIL lines carry a detail suffix;
   fixed to substring matching with the exact six-gate set pinned.
   Both runs of the fixed driver byte-identical, ALL GATES PASS.

## Session hazard (experimental fact)

The execution environment was reset mid-session (remote runner
failure); the mirrors, the in-progress kit and the first completed
verification runs were lost. Everything was rebuilt from main and the
full verification re-executed from scratch on the reset environment;
pre-reset and post-reset results agree (the 147th driver output is
byte-identical to the published capture in both).

## Result

The 147th host kit 2 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and the 139th driver's post-repair capture is now reproduced
byte-exactly by a third host. FAILURES: 0.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point. All rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s are
df-pn bookkeeping. This kit audits reproducibility of a W(3,q)
incidence-counting and ILP-feasibility experiment, its publishing-kit
payload repair, and the second-host verification of that repair; it
performs no game-theoretic measurement and makes no claim about any
verdict.
