# n11 245th kit second-host re-parse (r2746 third-60M battery): ALL PASS

Read-only independent re-parse of the 245th host kit
(`research/experiments/n11-r2746-third60m-battery-two-hundred-forty-fifth-host`,
main commit `923a8882`, published 2026-12-08 22:46:13Z by the
long-term-lane session that ran the battery; this session is a
DIFFERENT host and is NOT the publisher and NOT the 14171 lane
owner). No exploration was re-run; every verdict was re-derived from
primary transcripts by a from-scratch parser with no code shared with
the kit's assembler or the kit's own verifier (never executed here;
its published verify-output.txt is cross-checked as data).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (including
14171) are UNKNOWN at all times. No verdict is consumed by this
re-parse; r2746 remains adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Result: REPARSE_BAD=0 (17/17 checks PASS)

- **Pins**: all 12 kit MANIFEST pins verified. The 4 kit-only
  editorial files (README.md, verify-output.txt,
  output/third-60m-summary.txt, scripts/verify-third60m-245th.py)
  were fetched from main via the GitHub API, saved locally and
  sha256-verified directly (4/4). The 8 evidence files were verified
  through the knowledge-mount battery dir `_r2746-third60m-battery/`
  (second transport path): each mount copy's sha256 equals its kit
  MANIFEST pin (8/8), and each published kit file was separately
  fetched from main and compared byte-for-byte (full-content string
  equality) against its mount counterpart (8/8 MATCH) - so the
  published kit files equal their pins and equal the mount primaries.
  third_impl.js re-verified as the fleet pin `08ea958ff59c3234...`.
- **Verdict re-derived independently: r2746 third = LOSS(2)
  @33,906,560 (second 17,717,861, ttOverwrites 29,712,256, clean)
  @60M, A/B pair node-identical** (fields 1-8,10-; wall 96.92 vs
  95.85 excluded). quads=95670 and memoPower=22 re-derived.
- **Lane side re-derived from the 14171 lane raws** (mount,
  `_n11-218th-class14171-lane/output/`): gate 15M 4/4 INDET
  (result=0, nodes=15,000,000 budget) -> 30M escalation -> 30M 4/4
  LOSS(2) @28,655,829 node-exact (wall excluded); r2746.done =
  `2 28655829 30000000`; third A-side runlimit:cap at both caps
  (15,000,001 @15M; 30,000,001 @30M); r2746.third.done =
  `0 30000001 30000000 indef`. All 8 lane gate .err files 0 bytes.
- **Two-impl agreement**: gate LOSS(2) @28,655,829 @30M == third
  LOSS(2) @33,906,560 @60M; cap-asymmetry pair, verdict-only
  cross-cap comparison per the ledger-v2 pair rule. r2746 =
  LOSS(2) two-impl confirmed by a second host from primaries.
- **Worklist cross-check**: pinned fleet probe-worklist row 2746 =
  key 1152921504607109152:70368744177666, legal 93,
  serving_class 14171; the key occurs exactly once in the worklist
  (no dupkey partner; the kit/prereg "no partner" claim
  machine-confirmed).
- **Battery log**: 5 lines, THIRD60M_R2746_START 22:40:50Z (engine
  pin echoed) -> A done 22:42:27Z -> B done 22:44:03Z -> pair
  node-identical line -> THIRD60M_R2746_DONE 22:44:04Z.
- **Prereg consistency**: prereg `49ce0d8a` (pushed 22:40:38Z,
  before battery START 22:40:50Z) documents the exact gate verdict,
  both third runlimits, the pinned engine and the 60M A/B plan.
- **Kit's own verify-output.txt** agrees with every value
  re-derived here (checked as data).

## Files

- `reparse_245th.py` - from-scratch verifier (py_compile clean, exit
  0, 2 runs byte-identical). Local input paths documented inside:
  kit editorial copies under `kit/` (fetched from main), battery
  primaries at `_r2746-third60m-battery/`, lane raws at
  `_n11-218th-class14171-lane/output/`, pinned worklist at the
  2345Z census staging input.
- `output/reparse-output.txt` - full 17-check output, REPARSE_BAD=0.
- `MANIFEST-pins-verified` - 12-pin verification record.

No erratum: every claim in the kit README and third-60m-summary.txt
checked against the primaries; no discrepancy found (the summary's
"16:42:05Z / 16:47:01Z" lane-log timestamps are quoted lane-log
facts, not re-timed here).

check.py / build.py were not run (repo not fully fetched; convention
disclosure as in prior kits). No knowledge item was created or
changed. User's computer unreachable (scheduled task run).
