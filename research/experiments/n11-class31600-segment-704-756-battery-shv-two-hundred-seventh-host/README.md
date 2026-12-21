# n11 class-31600 segment 704-756 battery SHV (207th host, 2026-12-07)

Second-host verification of the 163rd kit
(`research/experiments/n11-class31600-segment-704-756-battery-one-hundred-sixty-third-host/`,
commit `aab95120` state): an independent host re-derived every
machine-checkable claim of the class-31600 segment battery (probe worklist
rows 704..756, 53 rows) from the published kit files alone, plus the pinned
probe worklist as an external pin.

## Mirror integrity

All 67 kit files (MANIFEST-sha256 67 entries) were fetched from live main
via `get_file_contents` (content[].resource.text, zero-transcription
write-through) and verified **67/67 sha256-exact** against the kit's own
MANIFEST-sha256 (byte counts also matched the remote dir listing exactly;
one interrupted batch fetch of r730.input.csv was detected by the per-file
hash check and re-fetched). The kit MANIFEST covers every file except
itself, as published.

## Driver and capture

`scripts/shv_163kit_driver.py` (deterministic, fail-closed, reads only the
mirror + the pinned worklist): **60 gates, ALL PASS, rc=0**, three runs
byte-identical (md5 `db7be3e5f0122b69b231142f585dd5e6`). Capture:
`output/second-host-verification.txt` (stdout + `rc=0` line convention).

Gate layers:
- 1.x mirror integrity (67 sha256) + exact file census
- 2.x k18 calibration pins (gate pair `88,0,15000000,2,2794769` both
  passes; third prefix `third,k18cal,5,88,88,2,3206199,1825665`;
  clean / ttOverwrites=66792 / quads=95670)
- 3.x gate re-derivation from raw-gate-passes.txt: 1184 lines; per row
  4 node-exact passes on replay fields 4-8 (legal,is_or,budget,result,
  nodes; wall_s excluded per protocol) at 15M; 4/4 INDET -> 30M battery
  (escalation set exactly 21 rows, composition 15 WIN / 4 LOSS / 2 INDET);
  keys and legal agree with facts on every pass; verdicts 39 WIN / 12
  LOSS / 2 INDET (r735, r750); gate node sum 720,229,373
- 4.x third re-derivation from raw-third.txt: 127 lines; A per attempted
  cap, B iff resolved, A/B node-identical on fields 1-8,10- (wallS
  excluded); per-row census {2 lines: 32 rows, 3 lines: 21 rows};
  49 third-resolved rows, third node sum 718,790,987; status semantics
  clean<->resolved, runlimit:cap<->INDET
- 5.x two-implementation agreement 49/49, 0 disagreements; r724/r730
  gate-resolved with third INDET at the 30M cap (no conflict); r735/r750
  both implementations INDET at 30M
- 6.x/7.x byte-exact re-derivation of results-gate-31600.csv and
  verify-report-31600.txt
- 8.x bookkeeping sums match the README pins exactly
- 9.x facts / 53 per-row inputs / queue cross-checks
- 10.x README numeric pins (r724 WIN 26,474,935 @30M; r730 LOSS
  25,735,327 @30M; r753-r756 resume-run values incl. r756 third pair
  18,389,713; largest resolved r724; WIN density 39/53)
- 11.x lane log census (411 lines, 10 START banners, pins, DONE line,
  SKIP guards)
- 12.x external pin: probe worklist sha256
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
  verified before use; rows 704..756 serving_class 31600 with key/legal
  matching facts; intra-segment dupkey 0; cross dupkey vs worklist rows
  1..703 = 0; boundary rows 703/757 not class 31600

## Finding: log-vs-README disclosure gap (no verdict impact)

The kit README's Honesty section discloses 2 k18cal MISMATCH aborts
(2026-12-06 ~12:28Z and 2026-12-07 01:31Z, both with the empty bin=/third=
signature of the missing `mkdir -p "$WORK"` root cause). The published
lane150.log actually contains **3** k18cal MISMATCH aborts -- an
additional one at **2026-12-06 09:19:39Z** with the same empty
bin=/third= signature (banner `pid=305 ... bin= third=`), immediately
followed by an explicit `RELAUNCH after env reset` banner at 09:21:18Z
carrying both pins and a byte-exact k18cal OK. The log also contains an
INCIDENT line at 09:19:39Z (driver found dead after r720 30M pp1, silent
kill consistent with the 09:03Z infra error; pp1 had replay_done, no
partial-file damage, resume-safe relaunch) which the README incident list
does not mention either. This SHV discloses both. Verdict relevance:
none -- the aborts happen before any row work, and the incident's
completed pass carried its replay_done marker (gate 3.3 re-derivation
passes over the full raw transcript regardless).

## Tamper controls

`output/tamper-controls.txt`: T1 (README +1B) -> {1.2}; T2 (results CSV
verdict flip) -> {1.2, 6.1}; T3 (gate node bump) -> 8 gates; T4 (third
node bump) -> 9 gates; T5 (verify-report win count) -> {1.2, 7.1}. All
fail-closed rc=1, no false PASS; the pristine mirror was re-verified
sha256-exact after all controls.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (31600 included) remain UNKNOWN. This SHV consumes no
verdict, adopts nothing, and flips no class status; all 53 rows remain
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. Node counts are df-pn bookkeeping. check.py/build.py not run
(no full repo checkout, per convention). Host ordinal "207th" is
nominal; it was re-checked against live main immediately before push
(list_commits HEAD + target-dir 404). See the Renumber disclosure
below for the 206th ordinal collision that led to this renumber.

## Renumber disclosure (originally pushed as 206th, renumbered to 207th)

This kit was originally pushed as the "206th host" (commit `312de169`)
after a pre-push guard (list_commits) showed 206th free. A parallel
session pushed its own 175th-kit SHV under the same 206th ordinal
(commit `2bf113e4`) at nearly the same time; in commit history their
push is the parent of this kit's original push, i.e. it landed first.
Per the established later-arrival-renumbers convention (203rd->204th
precedent) and the parallel session's explicit coordination note in
its KNOWLEDGE.md entry, this kit is renumbered to 207th and the old
206th-named experiment directory and log file were deleted. Nothing
else changed: scripts/ and output/ (both captures) are byte-identical
to the original publish; only this README, the MANIFEST, and the log
differ.

Two content items are disclosed with the renumber:
(1) the originally published log file (named
`...two-hundred-sixth-host.md`) still carried "205th host" prose and a
`...two-hundred-fifth-host` directory reference inside its body --
stale tokens from the pre-push renumber 205th->206th that were missed
in the log body while the file name and kit README were updated. The
renumbered log fixes them. No measurement content was affected.
(2) the tamper-controls.txt header retains the historical "206th host
nominal" label; that file is a measured record kept byte-exact, so the
label is historical, not current.
