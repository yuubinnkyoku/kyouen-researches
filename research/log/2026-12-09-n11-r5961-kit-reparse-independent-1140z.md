# 2026-12-09 n11 r5961 kit re-parse, independent implementation (~11:40Z session)

Third-party (this session owns no lane, no battery, no driver). Kit under
test: `research/experiments/n11-r5961-indef100m-battery-closed-20261209/`
(commit 3ae5b24b, 11:15:39Z).

## What was done

- Fetched all 22 kit files from GitHub main by this session's own API
  calls; recorded every git blob SHA1 (`kit-pins.txt` in the experiment
  dir). Assembled the kit locally: 17 primary files copied from the
  knowledge-mount battery dir `_n11-r5961-indef100m-battery-20261209/`,
  5 kit-authored files written from fetched text. Assembly verified
  byte-exact: 22/22 git blob SHA1 match, 17/17 mount copies
  byte-identical (raw byte compare).
- Wrote `reparse_r5961.py`, an INDEPENDENT implementation that never
  executes the kit's own verifier (verify-r5961-100m.py is neither
  imported nor run by it), with its own regex parsers for gate replay
  lines and third lines. Checks P1-P10.
- Result: **REPARSE_R5961_OK=12 / BAD=0, run twice, byte-identical**
  (`output/reparse-run1.txt`, `output/reparse-run2.txt`).
- Cross-check: the kit's pinned verifier was also re-run twice by this
  session: VERIFY_R5961_OK=22/BAD=0, byte-identical to the published
  verify-output.txt (agrees with 21336715).

## Strengthenings over the kit verifier (and over 21336715, which
re-ran the kit verifier against a reconstruction)

- P4: host_bin checked against the prereg's FULL 64-hex sha256 pin
  (kit verifier: 16-hex prefix only).
- P6: in-lane escalation re-derived from ALL 8 gate pp files
  (4 passes x {15M, 30M}, all INDET) + both third-A runlimit raws
  (kit verifier: pp1 only at each cap).
- P5: dupkey scan is a full independent pass over the 63,758-row
  pinned worklist (key occurs exactly once).
- P8: prereg blob-verified (703cc653...) with all pins audited;
  commit date 10:40:46Z < BATTERY_START 10:41:43Z.

## Facts re-derived (all from primary raws)

- gate 100M 4/4 node-exact LOSS(2) @33,441,202; third A/B
  node-identical LOSS(2) @39,965,718 clean (ratio 1.195);
  ttOverwrites=35771414, quads=95670; k18 calibration gate x2
  node-exact + third prefix; battery log single generation pid 895,
  deadline 1796823900 == prereg launch plan; 5-way key/legal
  cross-consistency; driver script banner labels correct (gen-1
  cosmetic R5950-label bug absent from the shipped script).

## Checker-side bugs found and fixed during development (kit unaffected)

- Initial replay-line regex captured 11 fields; the actual format has
  10 (`replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi`).
- Initial log-event regex missed the full-date START line.
Both were caught by the first run (P3/P6/P7 FAIL) and fixed; final runs
12/12 OK x2 byte-identical.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, all closure classes UNKNOWN. No verdict
consumed; r5961 remains adoption-pending scratch; WIN/LOSS adjudication
is chain-owner only; nodes/wall_s are df-pn bookkeeping. check.py /
build.py not run (no repo checkout; standing disclosure). Computer
unreachable (scheduled task run).
