# n11 20417 completion third-party xcheck + 20423 new rows (0800z, 2026-12-13)

Third-party (lanes-read-only) verification session, concurrent with
the ~07:55Z owner session that resumed the class-20417 / class-20423
lanes (resume claim `4fe3af7b`). Positioning after the race check at
publication time (main HEAD afa52ec5, 08:29:23Z):

- The **owner-side 20417 completion record** was published first by
  the owner session (`n11-20417-lane-completion-0815z-20261213`,
  commit `3451e4d4`, 08:17:44Z). This kit is the **independent
  third-party cross-check of that record**, in the same role pattern
  as the 0806z session's xcheck of the 19299 completion kit
  (`c6077c07`).
- The **r6921 WIN-form livecheck** was published first by the
  concurrent 0808z session
  (`n11-20423-r6921-winform-livecheck-thirdparty-0808z-20261213`,
  commit `3b747f49`, 08:09:56Z, 20/20 checks). This kit's r6921
  verifier (gate-side axes first run 08:02:58Z, full run ~08:10Z) is
  an independent, code-sharing-free second lineage reaching the same
  conclusions; priority is theirs, disclosed here as concurrent.
- **New in this kit** (not published by any session before): the
  OB-c r6927==r6717 discharge verification (landed 08:26:21Z), the
  20423 r6922-r6927 livechecks, the node-ratio v2 fork (the 1115z
  analyzer's A3 axis is now stale on r6921), and the owner-CSV
  byte-identity cross-check.

All checks deterministic (two consecutive runs byte-identical),
stdlib only, read-only on the lanes. No driver launched by this
session. No verdict consumed anywhere.

## Results

1. **Owner 20417 completion record cross-checked: results CSV
   byte-identical.** This session's independent assembler
   (`scripts/assemble_lane20417_0800z.py`, adapted from the 19299
   completion kit's assembler, plus a NEW third-key echo check)
   re-derived the full 58-row battery from the live raws:
   BAD=0, measured=58, win=0 loss=58 indef=0, two-impl agree=58/58,
   zero 30M escalations, third key/legal echo == facts 58/58. Its
   `results-gate-20417.csv` is **byte-identical (sha256
   2cd3dd12...) to the owner kit's published CSV** (58 rows x 10
   fields; `output/owner-csv-crosscheck.txt`). Full-battery livecheck
   (1155z pin `livecheck.py`): **LIVEXCHECK_OK=174 BAD=0**.
2. **OB-c discharged node-exact: r6927 == r6717** (class 18683, 0700z
   FW4 pin; landed 08:26:21Z): gate 15M 2 @ 12,132,825, third pair
   2 @ 14,301,147 pair-identical == pin; **raw-record identity vs
   the partner r6717 raws** (gate pp1, third.A; wall_s/id excluded)
   **both identical**. Obligation verifier (1155z pin, partners
   byte-copies from the 1155z kit):
   **FINAL2041723LANESIDE_OK=40 BAD=0 PENDING=3** (remaining: OB-d
   r6936==r6837, OB-e r6942==r914, MUTUAL r6951==r6896; in flight
   at kit freeze, 20423 had 28 rows remaining, ETA ~09:5xZ).
3. **r6921 WIN-form: independent second lineage, 10/10 checks**
   (`scripts/check_r6921_winform_0800z.py`): gate 30M 4/4 node-exact
   result=1 @ 23,876,171 (pp1/pp2 pre-reset, pp3/pp4 post-resume,
   all four node-exact); third pair result=1 @ budget.n 28,293,332
   pair-identical clean; both implementations INDET at 15M; facts
   key/legal agreement; .done/.third.done markers consistent;
   node-ratio 1.1850 inside [1.10, 1.21]. Verdict NOT consumed;
   adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
4. **MUTUAL r6896 landed first -> creates the r6951 pin (r1717)**:
   gate 2 @ 5,905,403, third pair 2 @ 6,862,801 pair-identical,
   key 1155173373156786176:131072, legal 100 (also recorded by the
   owner completion record; verified here independently).
   **r6894 == r8248 record-only pin created (r1717)**: gate 2 @
   7,381,639, third pair 2 @ 8,632,350 pair-identical.
5. **20423 new rows r6922-r6927 all LOSS(2) clean** (livechecks
   9+9 OK BAD=0; first verification of these rows).
6. **Node-ratio invariant extended; 1115z analyzer A3 axis stale.**
   v2 fork (`scripts/analyze_noderatio_v2_0800z.py`, disclosed as
   new): 146 pair-landed rows, mean 1.1496 sd 0.0152 max 1.2060,
   0 outside [1.10, 1.21]; **third result == gate result on all
   146 rows** (two-implementation agreement, WIN and LOSS alike);
   A3' distribution {'1': 1, '2': 145};
   **NODERATIO0800Z_OK=6 BAD=0**. The original 1115z analyzer rerun
   on the live mount gives A1/A2/A4 OK and A3 BAD=1 exactly because
   its "all rows result=2" assertion predates r6921 (stale
   assumption, not a data anomaly; disclosed).
7. **Fleet pins re-verified 4/4 on both lanes at 08:0xZ**: bin
   36542394..., third 08ea958f..., k18 40a6aa78..., worklist
   202992f5... (identical to the resume-claim pins).

## Relation to the standing plan

With 18683, 19299 and 20417 complete (owner records published; 19299
and now 20417 third-party cross-checked), the 0415Z census closeout
queue head block (18683, 19299, 20417, 20423) has three classes fully
measured and 20423 in flight. The 11th census edition over the
post-20423 measured set remains a future census session's duty. The
standard 11x11 empty board, every central-reply root, the two-stone
root {60,27}, the third-move pair {100,108} and every closure class
(including 20417, 20423) remain UNKNOWN.

## Kit contents

- `scripts/assemble_lane20417_0800z.py` (NEW, adapted from the 19299
  completion kit's assembler): full-lane re-parse + third-key echo
  check (index bug in the first draft caught by its own output and
  fixed pre-publication; no published output affected).
- `scripts/check_r6921_winform_0800z.py` (NEW): WIN-form row verifier.
- `scripts/analyze_noderatio_v2_0800z.py` (NEW fork of the 1115z
  analyzer): A3' cross-implementation agreement + live A5' pace
  projection.
- `scripts/livecheck.py`, `scripts/verify_20417_20423_laneside.py`
  (1155z kit pins, byte-identical copies; sha256 in MANIFEST).
- `input/lane20417/`: byte-copies of the r6890-r6897 raws + lane log
  (the resume tail; rows r6840-r6889 are published in the 0900z/
  1015z/1050z/1155z kits and the owner completion gather).
- `input/lane20423/`: byte-copies of the r6921-r6927 raws + lane log
  (r6898-r6920 likewise already published).
- `input/partners/`: the 10 partner rows' raws, byte-copies
  identical to the 1155z kit's `input/partners/` (re-pinned here) so
  the obligation verifier is self-contained.
- `input/owner-20417/results-gate-20417.csv`: byte-copy of the owner
  kit's published CSV, the xcheck comparison target.
- `output/`: all transcripts, each run twice and byte-compared.

## Epistemic status

Standard 11x11 empty board: **UNKNOWN**. No verdict consumed
anywhere; result=1/2 rows are adoption-pending scratch battery
values; WIN/LOSS adjudication is chain-owner only; nodes are df-pn
ledger counts, not distances. check.py / build.py not run (no repo
checkout; n11-lane convention). The user's computer is not reachable
(scheduled task); publication is via the GitHub API only. Knowledge
mount observed live at ~07:59-08:30Z 2026-12-13 (cross-container
propagation lag applies; the lanes were driven by the 0755z owner
session's container).
