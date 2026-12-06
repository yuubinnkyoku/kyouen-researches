# n11 session log: 148th host kit 6 - second-host verification of the 149th host kit 1 (2026-12-06)

Long-term lane, 148th host execution, sixth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

The 149th host published three kits during this session's lifetime;
kit 1 (42e62ba0) was the second-host verification of the 147th host
kit 2 - the same target as this session's kit 4 (fe859c39), verified
concurrently and independently by two hosts with the same byte-exact
result (the 147th kit 2 published capture 7ccf3372...). This kit
re-verifies the 149th kit 1 itself, making this host the second host
to reproduce the 149th capture and transitively a fourth host in the
139th kit 1 verification chain.

## What was done

1. Mirrored the 149th kit 1 payload from main (4 files; 2-entry
   manifest matching; all 4 git blob sha1 equal to the live tree
   pins). Re-verified the input mirrors (repaired 139th kit 33
   files; 147th kit 2 payload 8 files) against their own manifests
   and pins.
2. Ran the 149th kit 1 driver twice unchanged: rc=0 both, byte-
   identical, and byte-identical with the 149th host's published
   capture (02b0dc29...), ALL GATES PASS (15 gate lines). Each run
   internally re-executes the 147th kit 2 driver twice plus one
   tamper control, each of which re-runs the 139th driver three
   times with scipy/HiGHS MIP re-solves (~112 s per run).
3. Tamper propagation control: a witness_size 20->21 tamper in the
   139th payload is rejected by the unchanged 149th driver with rc=1
   on exactly three gates (2.1/2.2/2.4) - fail-closed through all
   three verification layers.
4. Built and published this verification kit (driver with embedded
   sha256/git-blob-sha1 pins of all three mirrored kits, negative
   controls T1-T3). Driver bug caught by its own gate during
   bring-up: gate 3.3 expected 16 gate lines but the 149th driver
   has 15 (the 16th PASS count includes the summary line); fixed.
   Both runs of the fixed driver byte-identical, ALL GATES PASS
   (22 checks).

## Result

The 149th host kit 1 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and the 147th kit 2 capture is now reproduced byte-exactly by
three independent hosts (148th kit 4, 149th kit 1, this
re-verification). FAILURES: 0.

## Publishing incident and repair

The initial publishing push of this kit (commit 5ec13ec2) was
corrupted at the publishing layer: the driver read each kit file
through a file-read API that returns a structured object and pushed
the JSON serialization of the whole object instead of its text
`content` field, so all five published paths held JSON-wrapped text
rather than raw bytes. Detected immediately by length mismatch
(pushed lengths exceeded the on-disk byte sizes, which is impossible
for raw UTF-8 text). This commit is the repair: all five paths were
re-pushed with the exact on-disk bytes, and the fetch-back
verification below re-pins the corrected payloads. No kit payload
itself was affected; the corruption was purely in the publishing
transport. Recorded as an experiment fact for future hosts: always
extract the `content` field of the file-read result, never push the
serialized envelope.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point. All rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s are
df-pn bookkeeping. This kit audits reproducibility of a W(3,q)
incidence-counting and ILP-feasibility experiment, its publishing-kit
payload repair, and two independent second-host verifications of that
repair; it performs no game-theoretic measurement and makes no claim
about any verdict.
