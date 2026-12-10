 e17 flat typed-array stride driver (part 1 published; w6f/w6g judgment runs relaunched after environment reset) (~1605Z and ~1805Z, 2026-12-10)

Long-term-lane sessions (two, same day). Companion K item: K2039 (sixth
amendment, staged; to be pushed after the parallel lane's Amendment 7 /
fifth amendment lands). Kit:
`research/experiments/e15-outofscope-judgment-20261210/`.

## Session A (~1605-1740Z): e17 driver implementation, three-stage verification, part 1 publication

Motivation: the wave-6 census triage left two judgeable-class branches whose
per-cycle lambdas exceed the e15/e16 storage limits: pos(471745,99793)
(wave-6f; cycles #1/#2 lam 2,837,600,688 / 2,837,594,306, classes 4284) and
neg(1338397,1020548) (wave-6g; cycle#1 lam 1,107,293,354 with only 72/3857
groups on it, cycle#2 lam 1,107,303,702, classes 3888). The e16 driver's
per-slot memory (~NU*96+80 B) caps the judgeable per-cycle lambda at ~1.5G
under the 1.09 GB cgroup limit; w6f's 2.84G cycles exceed it, so the stride
storage itself had to shrink before these branches could be judged at all.

What was done (published as commits 835e0afa22 + 173c5f96cc, "e17 kit part
1" + trailing-newline fixup; fetch-back 12/12 git blob sha byte-exact):

1. **e17 flat typed-array stride storage (R6a/R6b/R6c).**
   `scripts/make_e17_driver.py` generates `scripts/e15_block_flat.js`
   (fc195572..., 11,864 B) and `scripts/e17_main_resume.js` (ea7e94d1...,
   21,228 B) from the sha256-pinned e15_block.js (8bb8b321) +
   e16_main_resume.js (76c825ce) via three exact-match replacements:
   strideCP[t] = Int32Array(cap*4) (matrix entries are residues mod l,
   exact in Int32), snapP/snapQ = Float64Array(cap) (reduced CF states
   satisfy |hp| <= s < 2^53 and 1 <= hq <= 2s+2 < 2^53, so the
   Number()/Float64 round-trip is exact; max D = 9.46e23), cap doubling
   from 16 slots. Per-slot memory NU*16+16 B vs e16's ~(NU*96+80) (~1/6).
   The only consumer is e15CPat; the e16 checkpoint format is unchanged
   (cyc is not serialized; resume re-walks deterministically from the
   reduced entry state), so e16 checkpoints remain loadable.
2. **Three-stage verification, all PASS.**
   - e17test (`make_e17test.py` + `my_sections_e17test.js` -> bundle
     694074f3..., 90,598 B, not pushed): reproduces the published e16test
     stdout (7b46ee47) and both checkpoints (37d4d0cd / 2f171672)
     byte-identically, including the T4 kill+resume equivalence gates and
     the full S0-S7 regression under the flat block (E11_TOTAL_BAD=0,
     census 95/95).
   - e17s1 (`make_e17s1.py` + `my_sections_s1only.js` -> bundle
     9f65201c..., 88,281 B, not pushed): S1 57/57;
     `output/e17s1/e17s1.log` (a44419f9) lines 1-135 are byte-identical to
     the published wave-6a run9 (a1dbbadd) through maxlam 808,482 = 789
     slots, exercising >= 6 snapCap doublings in production.
   - e17w6b full-judgment cross-check (`make_e17w6b.py` -> bundle
     c14f1ba3..., 91,836 B, not pushed):
     `output/e17w6b-crosscheck/e17w6b-crosscheck.log` (910ce79f) is
     byte-identical to the published wave-6b run11/run12 pair (all W
     fields, six per-cycle census lines, S1 57/57, E15_TOTAL_BAD=0), and
     the trimmed stderr diag is byte-identical to
     data/wave6b-stream-diag.txt (fb17dfe7).
3. **NU probe (memory-model constants).** `make_e17probe.py` +
   `my_sections_probe.js` (bundle 7be73b0f..., not pushed): w6f NU=4
   (80 B/slot), w6e NU=5, w6g NU=6, w6b NU=4, w6c NU=5 (classes
   4284/7344/3888/1782/14688). At cap 6G every walk is <= ~656 MB +
   baseline ~250 MB < the 1.09 GB cgroup limit, so the judgeable
   per-cycle lambda ceiling moves ~1.5G -> ~7-10G.
4. **Publication protocol lesson (fixup commit 173c5f96cc).** The first
   push lost one trailing newline byte per file (stdout capture); all 12
   files were re-pushed after verifying with a `printf '@@F:%s@@\n'; cat;
   printf '@@END@@'` read-back protocol. All later pushes must use this
   protocol (MANIFEST pins are computed against newline-terminated
   files).
5. **Numbering coordination with the parallel lane.** The parallel
   wave-6c lane has drafted README Amendment 7 (wave-6c) and K2039's fifth
   amendment; the e17 kit is therefore renumbered to README Amendment 8 /
   K2039 sixth amendment, to be pushed (part 2: README section + MANIFEST
   pin lines + K2039 amendment + this log) after theirs lands on main.
   The parallel lane also published the w6f cycle#1/#2 census lambdas and
   the w6g cycle#1/#2 partial census (commit 7f8f1f00), which this lane
   uses as independent cross-check targets.
6. **First w6f/w6g launch (killed by the environment reset).** run17
   (w6f) and run21 (w6g) were started ~16:42Z with cap 6G, budget 2400s,
   checkpoint dirs e16-ckpt-w6f-run1 / e16-ckpt-w6g-run1; the sandbox
   reset between sessions killed both mid-cycle#1 and their staging (and
   checkpoints) did not survive. No judgment result was lost - neither
   run had completed a cycle.

## Session B (~1805Z-): recovery from main, local regression, w6f/w6g relaunch

The reset wiped all local staging, so everything was rebuilt from the
published main only:

1. **Kit re-fetch and pin verification.** All 41 kit scripts + README +
   MANIFEST.txt + MANIFEST-sha256.txt + K2039 + 10 data files + 13 output
   logs were fetched from main; the 9 pinned input files (branches_110,
   e10.log, e3_analysis, e3_search-1..5, e12.log) were fetched from their
   source kits and verified byte-exact against the e11 S0/S7 pins. All
   regenerable artifacts reproduce their published sha256 exactly:
   e15_block_flat fc195572, e17_main_resume ea7e94d1, and the four
   bundles e17test 694074f3 / e17s1 9f65201c / e17w6b c14f1ba3 / e17probe
   7be73b0f.
2. **Local e17test regression.** A fresh run of e17test_bundle.js in the
   recovered environment reproduces the published e16test stdout
   (7b46ee47) byte-identically in 47s (E17_TEST_PASS path: T1-T5 gates,
   E15_TOTAL_BAD=0), so the recovered runtime is byte-compatible with the
   publication host.
3. **w6f/w6g bundles (new, this session).** `my_sections_w6f.js` /
   `my_sections_w6g.js` (single-branch S2 with the Amendment 6
   checkpoint/resume opts: dir e16-ckpt-w6f-run1 / e16-ckpt-w6g-run1,
   resume from E16_RESUME=1, optional E16_BUDGET; E16_BUDGET/E16_KILLED
   are caught at cycle boundaries and print the checkpoint progress plus
   an E15_PARTIAL=1 marker, skipping S3) + `make_e17w6f.py` /
   `make_e17w6g.py` (same five-pin splice as make_e17w6b.py) ->
   e17w6f_wave6f.js (2680d4b1..., 93,080 B) and e17w6g_wave6g.js
   (04869e4f..., 93,219 B). S3 asserts the wave-6b-published baseline
   chain (waves 1-4 + 6a + 6b): w6f e15WBound===2144 with remaining
   6646, w6g e15WBound===1770 with remaining 7020 (the parallel lane's
   in-flight w6c/w6d branches stay inside "remaining"; their amendments
   compose independently).
4. **Relaunch (both branches concurrently).** Both runs were started
   ~1812Z under E15_WALK_CAP=6000000000 with E15_STREAM_DIAG=1, no budget
   (continuous; checkpoints at cycle boundaries are the loss unit), with
   the checkpoint directories inside the knowledge staging area so they
   survive sandbox resets. S1 57/57 passed in both. The cgroup grants 1
   CPU total (cpu.max 100000/100000), so the two walkers share it at
   ~50% each; measured effective rate ~0.84M steps/s per process
   (judgment walk, ~1.7M/s at a full CPU).
5. **w6g cycle#1 cross-check (PASS, 1834Z).** The first completed cycle
   of neg(1338397,1020548) under the e17 judgment machine reads
   lam=1107293354, groups=72, classes=75, events=0 - an exact match with
   the parallel lane's independent lean-census value (cycle#1
   lam=1,107,293,354, 72 groups, 75 classes), so the e17 flat-stride
   driver reproduces the census period structure on an e16-class branch.
   Checkpoint after cycle#1: cyclesDone=1, assigned=72/3857,
   unresJudged=0; the 75 classes judged so far: 45 unreal, 0
   principal-live, 0 neither (maxLam 1,107,293,354, maxWin 2,214,586,856,
   diffAlg 0/0). No W line yet - the branch judgment is far from
   complete (72/3857 groups assigned).
6. **Part 2 staging.** The README Amendment 8 section, the MANIFEST-sha256
   pin lines for the 12 e17 files, the MANIFEST provenance note, and the
   K2039 sixth amendment are staged in the knowledge folder, ready to
   rebase onto the then-current main once the parallel lane's Amendment 7
   lands (push with the @@F:@@END@@ read-back protocol).

## Epistemic state

11x11 empty-board outcome: UNKNOWN. The e17 driver is an execution-substrate
change: it changes no verdict, and the w6b cross-check is a reproduction of
published values, not a new judgment. verdicts are NOT consumed; WIN/LOSS
adjudication is chain-owner-only; pn/dn and solved counts are not distances
or outcomes. The w6f/w6g runs are in flight: no W line has been produced for
either branch yet, and their exact neither counts are not predictable from
the boundD3 bounds (w6g cycle#1 judged 75 classes: 45 unreal, 0
principal-live - an in-flight partial, not a branch verdict). check.py/build.py
not run (no repo checkout in this environment; standing disclosure). Author
computer unreachable (scheduled task execution).

## Next (priority order)

1. Collect the w6f/w6g runs: cross-check each completed cycle lambda
   against the parallel lane's census; resume (E16_RESUME=1) after any
   reset until the checkpoints read complete=true; on completion
   (complete=true + E15_TOTAL_BAD=0 + S3 line) launch the byte-pair in
   separate checkpoint dirs and publish as Amendments 9/10. If a cycle
   exceeds the 6G cap, record the truncation as a triage fact (the run
   asserts unres and stops that branch).
2. Once the parallel lane's Amendment 7 (wave-6c) lands: re-fetch main,
   rebase the staged part 2 (README Amendment 8 + MANIFEST pins + K2039
   sixth amendment + this log if not yet pushed) and push with the
   @@F:@@END@@ protocol.
3. After w6f/w6g: the remaining unjudged branches are
   neg(2992580,1533781) 474 + pos(639097,575521) 152 +
   neg(17305348,12046613) 114 + pos(8875105,825266) 24 (the parallel
   lane's census for 639097 needs an owner check before this lane
   duplicates it).
4. e18 (two-pass mid-cycle checkpoint) stays deferred until a lambda>6G
   triage fact appears.


## Session C (~2005Z-): w6f judgment completed (exact neither 346, bound 10,326 -> 8,528); byte-pair launched

1. **Reset recovery.** The ~20:00Z environment reset killed w6f run2
   mid-cycle#3 (its log was lost with runs/; the e16 checkpoint JSON in
   the knowledge staging area survived, cyclesDone=2, assigned=2,722).
   run3 was relaunched with E16_RESUME=1 under the delayed-start
   protocol (sleep 5 inside setsid nohup) and the
   `resumed: assigned=2722 cyclesDone=2` line verified; S1 57/57 PASS.
2. **Cycles #3/#4 (new census territory).** cycle#3 landed 20:22Z:
   lam 1,418,814,621, 786 groups / 810 classes, events=0; cycle#4
   landed ~20:26Z: lam 1,418,759,051, 696 groups / 720 classes,
   events=0. Both are beyond every published census (the parallel
   lane's lean census covered only cycles #1/#2).
3. **Completion.** Checkpoint complete=true (cyclesDone=4,
   assigned=4,204, unresJudged=0, neitherConstr=0); W line:
   classes=4284 DEAD=918 live=3168 hardFpp=2242 D2=98 D3=0
   boundD3=2144 | pl=504 census 78/78/2 neither=346 unreal=2664 |
   maxlam=2837600688 maxwin=5675201523 unres=0 constr=1 constrSkip=503
   diffAlg=0/0; E15_TOTAL_BAD=0; S3 asserts PASS (e15WBound===2144,
   remaining===6646). Operative neither-orbit bound 10,326 -> 8,528.
4. **Sync ping-pong incident (new operational lesson).** A concurrent
   sibling execution of this same lane resumed the same branch from an
   older checkpoint state (cyclesDone=1) and independently completed
   the whole branch: four cycle lambdas, judgment fields, neither=346,
   bound 8,528, E15_TOTAL_BAD=0 all identical - two independent full
   completions across different resume generations agree end-to-end.
   But the persisted-folder sync also ping-pongs file presence: the
   first byte-pair launch died instantly with MODULE_NOT_FOUND because
   the sync momentarily removed e17w6f_pair.js, and
   make_e17w6f_pair.py / my_sections_w6f_pair.js vanished from
   kit/scripts. Both were reconstructed deterministically
   (make_e17w6f.py with the pair filenames; my_sections_w6f.js with the
   ckpt dir replaced) and verified: the reconstruction regenerates
   e17w6f_pair.js (89c7a053...) byte-identically. The relaunched pair
   runs from an unsynced scratch copy of the bundle and inputs (logs
   outside the synced tree; checkpoint dir still in the knowledge
   area), which removes the launch-time race entirely. A reset in the
   sibling's sandbox (~20:53Z) killed its own pair attempt; this
   sandbox's pair survived it.
5. **Byte-pair.** The re-execution in e16-ckpt-w6f-pair (cycle#1 by
   the first pair attempt 20:33-21:03Z, lam 2,837,600,688 matching
   run3; cycles #2/#3/#4 re-walked from the cyclesDone=1 checkpoint
   after reset #6 killed the attempt mid-cycle#2) is in flight;
   publication of the wave-6f judgment as Amendment 9 waits for its
   stdout to come out byte-identical to run3 and its checkpoint
   field-identical. Reset #6 (~21:05Z) also took this sandbox: the
   unsynced scratch logs of the first attempt were lost, but every
   knowledge-staged artifact survived (run3 log sha unchanged
   70cb68f3 - stdout is resume-generation-invariant, so the
   sibling-generation merged copy is byte-identical; run3 ckpt
   complete=true; pair ckpt cyclesDone=1; all staging). The
   sibling-generation run3 diag replaced the primary-generation diag
   in runs/ (values identical; the published diag is described as the
   sibling-generation one).
6. **Publication order.** Amendment 7 (wave-6c) has still not landed
   (checked 20:29Z), so this push carries the staged Amendment 8
   (e17 kit README/MANIFEST/K2039 sixth amendment) together with
   Amendment 9 (wave-6f judgment), rebased onto the then-current
   main; main was re-checked for a sibling Amendment 9 immediately
   before pushing.

## Epistemic state (Session C)

11x11 empty-board outcome: UNKNOWN. The wave-6f judgment shrinks the
neither-orbit bound only; it decides no game outcome. verdicts are NOT
consumed; WIN/LOSS adjudication is chain-owner-only; pn/dn and solved
counts are not distances or outcomes. check.py/build.py not run (no
repo checkout in this environment; standing disclosure). Author
computer unreachable (scheduled task execution).
