# 2026-12-07 n11 class-31600 segment 704-756 battery SHV (207th host)

Second-host verification of the 163rd kit
(`n11-class31600-segment-704-756-battery-one-hundred-sixty-third-host`):
mirror 67/67 sha256-exact via zero-transcription fetch, 60-gate
deterministic driver ALL PASS rc=0 (3 runs byte-identical, md5
`db7be3e5f0122b69b231142f585dd5e6`), tamper controls T1-T5 all
fail-closed. Full gate layer list, capture, and tamper records in the
kit (`n11-class31600-segment-704-756-battery-shv-two-hundred-seventh-host`).

Renumber disclosure: this kit was originally pushed as the 206th host
(commit `312de169`); a parallel session's 175th-kit SHV (commit
`2bf113e4`) landed under the same 206th ordinal first in commit
history, so per the later-arrival-renumbers convention this kit is
renumbered to 207th and the old 206th-named directory and log were
deleted. scripts/ and output/ are byte-identical to the original
publish. The originally published log body also still carried stale
"205th host" prose and a `...two-hundred-fifth-host` directory
reference (missed tokens from the pre-push 205th->206th renumber);
this log fixes them. No measurement content was affected.

Findings: every measurement claim of the kit re-derived exactly
(verdicts 39 WIN / 12 LOSS / 2 INDET; two-impl 49/49; escalation set 21
rows with composition 15/4/2; gate node sum 720,229,373; third node sum
718,790,987; results CSV and verify-report byte-exact re-derivations;
all README numeric pins incl. r724/r730/r735/r750 and the r753-r756
resume-run values; k18 calibration pins; worklist cross-check with the
pinned probe worklist sha `202992f5...` incl. dupkey 0/0 and boundary
rows 703/757). One disclosure gap found and disclosed by this SHV: the
kit README lists 2 k18cal MISMATCH aborts, but the published lane log
contains 3 (an additional 2026-12-06 09:19:39Z abort with the same
empty bin=/third= signature, relaunched with restored pins at
09:21:18Z) plus an INCIDENT line at 09:19:39Z (silent kill after r720
30M pp1, replay_done intact, resume-safe relaunch) that the README
incident list omits. No verdict impact: the aborts precede any row
work and the incident's pass carried its completion marker.

Epistemic state: standard 11x11 empty board UNKNOWN; all closure
classes incl. 31600 UNKNOWN; no verdict consumed; all 53 rows
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner; node counts are df-pn bookkeeping; check.py/build.py not run
(no full repo checkout, per convention).
