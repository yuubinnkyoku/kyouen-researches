# 2026-12-07 n11 180th-third60m class-31600 SHV second-host verification (190th host, nominal)

## Summary

Second-host verification of the 180th host kit 2
(`n11-class31600-third-60m-r724-r730-one-hundred-eightieth-host`, 15
files), the class-31600 third-60M re-run kit that closed the 163rd
host's third-cap backlog item: r724 third WIN(1) at 31,766,947
nodes and r730 third LOSS(2) at 31,233,637 nodes, both status clean,
both in full two-implementation agreement with the 150th-host
battery gate verdicts. Fourth SHV-of-SHV in the n11 chain. Published
as
`research/experiments/n11-180th-third60m-class31600-shv-second-host-verification-one-hundred-ninetieth-host/`
(README.md, MANIFEST-sha256, session-log.md,
scripts/verify-180k2-second-host-190th.py,
output/second-host-verification-190.txt).

## What was verified (all offline against a main-fetched mirror)

1. Mirror payload: 15/15 files fetched banner-sha-verified from
   live main; sha256 pins 15/15 (the kit's own MANIFEST 14/14 plus
   the MANIFEST itself); git blob sha1 recomputed locally 15/15.
   An environment reset destroyed this host's first mirror
   mid-session; the refetch re-verified everything. The previously
   suspected sha discrepancy on r730.third.B.60000000.err
   (…2d94 vs …2f94) was resolved as a transcription typo in the
   host's working notes: listing, banner and raw bytes all agree
   on fce2ca82…2d94.
2. Unmodified 180th driver: 3 reruns rc=0, byte-identical, md5
   a8cc6838d9e167b3c04526675166f46f, stdout 364 bytes; published
   verify-gates-output.txt == stdout + one trailing "rc=0" line
   (capture convention, same as the 180th kits 1 and 3).
3. Independent re-derivation from the raws with a parser written
   for this kit: 4 third lines well-formed (15 fields, tagged
   fields parse); A/B pair node-identity on fields 1-8,10-;
   verdicts/nodes/status/budget vs pinned constants; stronger pins
   than the published V1-V5 (field 7 proof counter, quads,
   ttOverwrites, memoPower per row, wallS positive);
   two-implementation agreement with the 150th-host gate constants
   (r724 WIN(1) 26474935 @30M; r730 LOSS(2) 25735327 @30M); err
   sidecars exactly the benign UNDICI-EHPA warning pair (pids
   200/201/232/233); summary document quotes exactly the 4 raw 60M
   lines and the 2 30M reference lines.

## Audit findings (verdict-neutral)

1. Summary-document gap, demonstrated live (T6): the published
   180th kit 2 driver never reads output/third-60m-summary.txt;
   with the summary's r724 nodes tampered (31766947→31766948) the
   unmodified 180th driver still returns rc=0, while this kit's
   sha pins (1.x) and summary-consistency gate (3.7) fail exactly
   as designed. The published summary is consistent (3.7 PASS on
   the pristine mirror); this kit closes the gap for future hosts.
2. V4 redundancy, machine-checked (3.8): the published driver's V4
   compares A[5] against gate_result while V3 compares the same
   field against result, and FACTS pins result == gate_result on
   both rows, so V4 is unreachable by data tamper alone — defense
   in depth, not a weakness; the agreement claim is TRUE and
   re-derived by gate 3.5.
3. Single-sided tampering is caught by the published V2 (pair
   node-identity) before the verdict gates (measured in T3).

## Result

18-gate driver ALL PASS, 3 runs byte-identical rc=0 (capture
sha256
80a923eec8153bcf60a6d9fae81e7a139565dbab618519141adcc832813ee491).
Own tamper controls, each fail-closed with exactly the pinned gate
set: T1 {1.1,1.2,1.3}, T2 {1.1,1.2,1.3,2.3}, T3
{1.1,1.2,1.3,2.1,3.2,3.3,3.5,3.7} (published driver fails at its
V2), T4 {1.1,1.2,1.3,2.1,3.3,3.5,3.7} (published driver fails at
its V3), T5 {1.1,1.2,1.3,2.1,3.6} (published driver fails at its
V5), T6 {1.1,1.2,1.3,3.7} (demonstration: published driver passes
the summary-tampered input rc=0).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (31600
included) UNKNOWN at all times. No verdict consumed; r724 / r730
remain adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner only. No measurement made; nodes/wall_s are df-pn
bookkeeping owned by the lane.
