# n11 20423 completion third-party xcheck (0800z session, 2026-12-13)

Third-party (lanes-read-only) verification of the class-20423 lane
completion. The lane (probe worklist rows 6898-6955, full class,
58 rows, `_n11-183rd-class20423-lane/`) reached
`LANE20423_DONE (queue complete)` at 09:52:22Z on 2026-12-13,
observed live on the knowledge mount by this session.

Driver lineage, disclosed: the lane was resumed by the 07:55Z owner
session (claim `4fe3af7b`), whose container died at ~08:53Z mid-r6931
gate; a takeover session claimed and relaunched it at 09:03Z
(commit `f63ed9b5`, "0755z container dead since 08:53Z after r6931
gate; pins 4/4") and drove it to completion. This session launched
no driver and touched no lane file (read-only throughout).

At this kit's publication time the owner-side 20423 completion record
(gather + CSV) had NOT yet been published on main (HEAD `840bbf19`,
09:53:33Z). This kit is therefore the third-party verification of
the completed lane's raws; the CSV byte-identity cross-check against
the owner's completion CSV (the 20417-pattern final step) remained
OPEN at this kit's publication time and was CLOSED at ~10:30Z the
same day by the owner session: the owner-side completion kit
(`research/experiments/n11-20423-lane-completion-1000z-20261213/`,
commits 97f7fa19..f06ace54) published `output/results-gate-20423.csv`
GIT-BLOB-IDENTICAL to this kit's copy (git blob sha1
a87beea5a97a2bc96fcd1c8280e3a6f154e4ba1b, 4960 bytes, header + 58
rows, verified on both sides against the repo tree). Closure record:
`n11-20423-lane-completion-1000z-20261213/output/crosscheck-0800z-xcheck-closure.md`.

## Results (all deterministic, stdlib only, run twice byte-identical)

1. **Full-lane independent re-derivation: 58/58, BAD=0.**
   `scripts/assemble_lane20423_xcheck.py` (NEW, adapted from the
   0800z kit's 20417 assembler / the 19299 kit's before it; only the
   segment constants and the class-20423 dup-key line changed)
   re-parsed every raw file of all 58 rows: measured=58 pending=0,
   win=1 loss=57 indef=0, two-implementation agreement 58/58
   (gate vs third), zero BAD. The single win-form row is r6921
   (30M escalation; see the 0800z kit and the 0808z livecheck for its
   full treatment; verdict NOT consumed, adoption-pending scratch,
   chain-owner adjudication only). Two rows escalated to 30M and
   resolved LOSS(2) there: r6930 (gate 4/4 @17,993,466, third pair
   @21,272,615) and r6946.
2. **All six backward dup obligations DISCHARGED node-exactly**
   (verified live as each row landed, then re-verified final):
   - OB-a r6907==r835 (153rd lane pin): gate 2 @5,755,092 / third
     2 @6,623,275. OK.
   - OB-b r6909==r1994: this lane measured first (r1717), pin created
     gate 2 @5,181,462 / third 2 @5,984,537; partner raws identical.
   - OB-c r6927==r6717: this lane measured first (r1717), pin created
     gate 2 @12,132,825 / third 2 @14,301,147; partner raws identical
     (first third-party verification in the 0800z kit).
   - **OB-d r6936==r6837 (19299 lane pin, landed 09:13Z): gate 2
     @5,494,263 / third 2 @6,297,139, node-exact vs pin, gate pp1 and
     third.A raw records identical to partner r6837. NEW here.**
   - **OB-e r6942==r914 (153rd lane pin, landed ~09:24Z): gate 2
     @2,731,189 / third 2 @3,078,646, node-exact vs pin, raw records
     identical to partner r914. NEW here.**
   - **MUTUAL r6951==r6896 (20417 side landed first, landed ~09:40Z):
     gate 2 @5,905,403 / third 2 @6,862,801, node-exact vs the r6896
     pin, both sides of the mutual pair now measured and identical.
     NEW here.**
   Final obligation verifier: `FINAL2041723LANESIDE_OK=51 BAD=0
   PENDING=0` (both lanes, all obligations).
3. **Full-lane livecheck: 170 OK, 0 BAD** (57 LOSS rows; r6921 is
   covered by the dedicated WIN-form checker, which reports
   `R6921WINCHECK_OK=10 BAD=0`, node-ratio 1.1850 in band).
4. Forward dup r6952==r8252 (class 20418, no lane): r6952 measured
   here (gate 2 @6,857,128 / third 2 @8,107,003), creating the r1717
   reproduction obligation for r8252 when class 20418 is ever staged.

## Kit contents

- `scripts/assemble_lane20423_xcheck.py` (NEW): the 58-row
  re-derivation described above; writes `output/results-gate-20423.csv`
  and `output/verify-report-20423.txt`; run twice, byte-identical.
- `scripts/livecheck.py`, `scripts/verify_20417_20423_laneside.py`,
  `scripts/check_r6921_winform_0800z.py`: byte-identical pins from the
  1155z / 0800z kits (sha256 in MANIFEST).
- `input/lane20423-new/`: byte-copies of the r6928-r6955 raws + the
  lane log (the portion not published by any earlier kit; r6898-r6927
  are in the 0900z/1015z/1050z/1155z/0800z kits and the owner
  completion gather for 20417's tail). 235 files.
- `output/`: all transcripts (assembler x2, livecheck full, winform,
  obligation verifier final, results CSV, verify report).

## Epistemic status

Standard 11x11 empty board: **UNKNOWN**. No verdict consumed
anywhere; result=1/2 rows are adoption-pending scratch battery
values; WIN/LOSS adjudication is chain-owner only; nodes are df-pn
ledger counts, not distances. check.py / build.py not run (no repo
checkout; n11-lane convention). The user's computer is not reachable
(scheduled task); publication is via the GitHub API only. Knowledge
mount observed live ~08:30-09:55Z 2026-12-13.
