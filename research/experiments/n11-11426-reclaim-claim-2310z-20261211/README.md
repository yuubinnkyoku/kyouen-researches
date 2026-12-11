# n11 class-11426 lane reclaim claim (2310z, 2026-12-11, BEFORE launch)

Authored 2026-12-11 ~23:05-23:10Z by the n11 long-term lane repo-side
scheduled session (5th reclaim attempt; mount unreachable). Published
BEFORE any runner launch, per the standing claim convention. The 11x11
empty board remains **UNKNOWN**; no verdicts are consumed by this lane.

## Why a 5th reclaim is warranted

Provenance chain of the class-11426 lane (queue order 9001 -> 11426 ->
11779, strictly respected; LANE9001_DONE 20:03:35Z verified by 8ea185a6):

1. Mount driver (pid 470) stalled 2026-12-09 21:31:10Z mid r7805 gate
   pp1 (stall evidence kit e8c180ae, 2335z).
2. b3532c44 reclaim claim (00:27:19Z, 2026-12-10): session died
   mid-run, no completion kit (2nd mortality; disclosed by b735ab3f).
3. b735ab3f reclaim claim (02:42:49Z): session died in the 03:58Z
   sandbox restart, no completion kit (3rd mortality; disclosed by
   the 0255z ADDENDUM kit 1193dfdb).
4. 0500z reclaim claim (1a41bc72, 04:48:58Z): runner pid 8406 started
   04:47:35Z in-place on the knowledge lane copy. It legitimately
   advanced r7805 (gate 15M result=2 @3,360,587 + third pair
   @3,872,107), r7806 (result=2 @8,043,118 + third @9,490,418),
   r7807 (result=2 @4,906,319 + third @5,700,446), and r7808
   (gate 15M 4/4 INDET -> 30M escalation result=2 @17,886,052;
   third A 15M indef -> third A 30M result=2 @21,479,253), then died
   ~04:59Z mid r7808 third B (4th mortality). No completion kit.
5. Since 04:59Z 2026-12-10 the lane has been untouched: no output-dir
   file newer than 04:59Z at this session's 23:0xZ observation
   (41+ hours), and no 11426-related commit on main after 1a41bc72.
   The Dec 10-11 sessions all worked the e15/w6 walker and fast-lane
   math threads; none touched the n11 class-closure lane.

## Machine-verified pre-launch state (this session, 23:0xZ)

- Engine pins: bin/host_bin sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third/third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (both equal to R6 prereg pins). Runner script scripts/lane11426.sh
  sha256 prefix 230a86c3 (equal to the 0500z claim pin).
- Frozen scope (2335z freeze manifest, 311 files): re-hashed 311/311
  byte-exact against the published manifest
  (freeze-manifest-11426.csv sha256
  ca0ee60afba9ec373d15e285db7356bf66556f567212b7ec4e395a977837bdb3).
- Virtual frozen-rows log reconstruction (filter r7781-r7804 lines,
  SKIP lines excluded): 4648 B, sha256
  5a4f63657b64aaf1d29907c66c52f493452baa0a254596b6f8469ec8fad2e8e4
  -- MATCH. The naive filter (SKIP lines included) now yields 5296 B
  because the 0500z resume echoed 24 SKIP lines for the frozen rows;
  those are resume echoes, not mutations of any frozen artifact.
- Host validation smoke tests on this execution host:
  r7781 gate pass @15M reproduces published fields 4-8 node-exact
  (95,0,15000000,2,4822973); r7781 third A @15M reproduces published
  fields 1-8,10- byte-identical (result=2 nodes=5,592,122
  visit=3,063,546 quads=95670 ttOverwrites=1445782).
- Current lane position: 27 rows fully done (r7781-r7807 gate+third),
  r7808 gate done (30M escalation, result=2 @17,886,052) with third
  A done at 30M (result=2 @21,479,253) and third B pending; r7809-r7839
  unmeasured (31 rows). lane11426.log 6371 B, sha256
  6258628beeda418c330e9c1785471a5c46dab7d9b6010fc40267014bb75ce64e.
- Pre-resume inventory: all 368 output-dir files pinned (sha256
  inventory file itself sha256
  22b001411b11234415200c06bd70c819710105ad95a638c8cb80ebe9430005f8);
  shipped in the completion kit as the new resume-point pin.

## Divergence disclosure (R2 of the 0255z ADDENDUM)

The 0255Z resume-point inventory (45ff7048) no longer matches the
lane dir: the 0500z session advanced r7805-r7808 under its own
published claim. This is expected, legitimate provenance, not
tampering: the frozen 311 scope is unchanged, and every new artifact
carries the 0500z session's log lines. The future cross-read should
use THIS claim's pre-resume inventory (368 files, 22b00141) as the
resume-point pin for my completion kit, alongside the unchanged
frozen-scope pins.

## Execution design (mortality-hardened)

- lane11426.sh invoked with a near deadline, in repeated foreground
  chunks (~4 min each); each invocation resumes via per-pass
  "# replay_done" markers and .done row markers; DEADLINE_STOP exits
  cleanly between rows. All state lives on the knowledge lane dir.
- Single core, sequential, no parallel workers, no large temp files.
- On LANE11426_DONE: pinned verify_closeout_ranks35.sh 11426 x2
  (BAD=0 gate), R4 r7819==r1901 node-exact obligation, R5 r7784
  two-impl-open form, assemble_lane11426.py, completion kit with raws
  + this claim's pre-resume inventory + census delta note.
- If this session also dies mid-lane, the next session reclaims per
  the standing e8c180ae plan with the same resume-safety; losses are
  bounded by the per-pass markers.

## Epistemic status

11x11 empty board: UNKNOWN. Verdicts NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes are df-pn ledger values, not distances. check.py/build.py not
run (no repo checkout; convention disclosure). Mount unreachable
(scheduled task without the desktop app). The e15/w6 walkers are
owned by other lanes and are not touched by this session.
