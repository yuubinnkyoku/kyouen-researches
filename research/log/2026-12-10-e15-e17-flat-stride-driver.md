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

## Session D (2026-12-10T23:50Z-2026-12-11T00:xxZ, long-term lane: reset-9 recovery, the w6i multi-walker incident, e18 pass-1 implemented and gate-verified, wave-6j measurement launched)

1. **Reset-9 recovery and the accidental second walker on w6i.** The
   sandbox for this execution started fresh at ~23:50Z. The shared
   w6i checkpoint read cyclesDone=4 (assigned 138/624; run2 of the
   previous execution had landed cycle#4 before the reset), and
   believing the previous execution's walker dead, this lane resumed
   w6i as run3 (S1 57/57, resume line assigned=138 cyclesDone=4).
   run3 landed cycle#5 (lam 484,055,790, events=0, groups=32,
   classes=32 - exactly cycle#2's lambda and counts) and then crashed:
   the checkpoint rename got ENOENT because the persisted-folder sync
   layer unlinked the .tmp underneath it while a monitoring command was
   in flight (the same revert family as the 18:41Z supervisor
   lesson), and the checkpoint file then read EIO with a duplicated
   directory entry. Quarantining the directory (mv to .corrupt) and
   re-creating it materialized a NEWER checkpoint from the shared
   store: cyclesDone=7, assigned=229 - two cycles beyond run3's single
   landing. The only possible source is the PREVIOUS execution's
   run2, still alive in its own sandbox and walking w6i against the
   same shared checkpoint directory. run3 was therefore an accidental
   second walker. This lane stood down immediately: w6i ownership
   stays with the live run2 (cyclesDone=12, assigned 325/624,
   catNeither=0 at 00:04Z), and the durable lesson is recorded in
   cycle-observations.md: before resuming any shared-checkpoint
   branch, watch the checkpoint for advancement over a 2-3 minute
   window first - an advancing checkpoint means a live sibling
   walker.
2. **e18 pass-1 implemented (the w6h EXCEEDED triage fact is now a
   solved structural problem).** With w6i and w6g owned by live
   sibling walkers, this sandbox's free CPU went to the e18 two-pass
   design (e18-design-note.md, unblocked by the wave-6h EXCEEDED at
   the 6G cap, 23:31Z). Pass 1 is a pure CF walk: no per-prime
   matrices, no stride snapshots, O(1) memory, mid-cycle checkpoints
   (v2) every E18_MID_K steps. The kit (my_sections_e18pass1.js +
   make_e18pass1.py, bundle 6f7ea900, 101,438 B) keeps all five base
   pins unchanged and includes e17_main_resume.js VERBATIM, so the
   S1 gate and the judgment stack are untouched; E18_TARGET makes
   one bundle serve every measure target. Gates: G1a/G1b reproduce
   the e17 judgment driver's cycle structure exactly on
   pos(1313,521) and pos(2197,1945) (all 8 cycles, lambda/events/
   groups/classes exact; the same run's stderr carries the
   judgment-driver S1 stream for the cross-reference); G2 kills at
   the first mid-cycle checkpoint (pos 100,000, 9 matched groups
   captured) and the resumed run's stdout and checkpoint are
   byte-identical to the never-killed run (f14f0ff9 / 05e05c35).
   Measured walk speed ~7.4M steps/s (~3.3x the judgment walk).
3. **wave-6j measurement launched; cycle#1 lambda measured.**
   neg(2992580,1533781) (boundD3 474, 1,050 groups / 1,080 classes,
   census cycle#1 EXCEEDED at 2G with 54 groups assigned) is the
   first e18-class production target: pass-1 runs with
   E18_MID_K=500M in the reset-survivable staging tree and MEASURED
   cycle#1 lam = 2,128,517,724 (62 groups / 65 classes, events=0) -
   the exact lambda of the very cycle the published census had to
   truncate. The mid-cycle checkpoint trajectory reproduces the
   census exactly at every comparable point (matched 6/21/37 plus
   the entry group at 0.5G/1G/1.5G = the census's assigned
   7/22/38; 53 matched at 2G + 8 in the final 128.5M steps = 62 at
   the close), so the census cross-validation passes on the
   production branch. The branch is e17-judgeable per cycle
   (2.13G < 6G cap, ~166MB stride storage at NU=4); the walker
   continues from the cycle#1 boundary checkpoint (988 groups
   unassigned at publication time).
4. **Publication.** Amendment 10 (this README section) publishes the
   e18 pass-1 kit + gate evidence + the wave-6h EXCEEDED evidence
   (output/w6h-exceeded/: the run2 stdout, stream diag, and the
   gave-up checkpoint). K2039 amendment 8 records the triage fact
   and the driver. w6i remains in flight with the live sibling
   walker and is NOT published here; w6g (689/3,857 groups,
   catNeither=14 at 00:04Z) stays with the sibling lane.

Epistemic state (Session D): 11x11 empty-board outcome UNKNOWN.
The wave-6h EXCEEDED is a triage fact, not a judgment; the branch is
UNDECIDED. Pass 1 measures cycle structure only and judges no class.
verdicts are NOT consumed; WIN/LOSS adjudication is chain-owner-only;
pn/dn and solved counts are not distances or outcomes. check.py/
build.py not run (no repo checkout in this environment; standing
disclosure). Author computer unreachable (scheduled task execution).

## Session E (2026-12-11 ~01:10-02:2xZ: wave-6i byte-pair completion + Amendment 11 publication; w6g run6 cycle#11; w6i pair death discovery)

1. **Recovery and claims.** A fresh hourly execution of this lane
   found three live sibling lanes (w6j pass-1 measure walking with
   cumAssigned 576/1050 at 01:09Z, the w6c takeover resuming run1 from
   cyclesDone=78, and the previous execution's w6i byte-pair launched
   00:35Z). The w6g branch (neg(1338397,1020548), boundD3 1,770) had
   been stood down at 00:56Z with its checkpoint stale at cyclesDone=10
   (00:51Z); this lane claimed it, resumed run6 with E16_RESUME=1
   (pinned bundle 04869e4f), and landed cycle#11 at 01:21:58Z (lam
   1,107,261,778, events 0, 75 groups / 75 classes - new fact beyond
   cycle#10), advancing the checkpoint to cyclesDone=11 (839/3,857
   groups, 21.8%).
2. **w6i pair death discovered.** The previous execution's w6i
   byte-pair (fresh re-execution in e16-ckpt-w6i-pair, launched
   00:35Z) was found stale at cyclesDone=2 (mtime 00:41Z, 33+ min) -
   the ~00:50Z environment reset that killed the w6j walker also
   killed it. The w6i judgment itself was complete (00:35Z: exact
   neither 4, bound 8,528 -> 8,380), but the byte-pair verification
   and the Amendment 11 publication were blocked on it. This lane
   paused the w6g walker AT the cycle#11 boundary (zero walk loss;
   the checkpoint was already written) and switched the CPU to the
   pair resume (E16_RESUME=1 from cyclesDone=2, bundle 9970a83b,
   launched 01:24:47Z). The pair resumed cleanly and landed cycles
   #3-#23 over 01:26-02:10Z (every lambda, event count, and
   group/class count EXACT vs the judgment run's facts - 21/21,
   including events=1 on cycle#20 and the period-repetition
   pattern), then the ~02:11Z reset killed it mid-cycle#24 (its
   log/err lost to the open-file sync gap; the checkpoint survived
   at cyclesDone=23, all 21 cycle facts recorded in the lane log
   before the loss). Pair run3 (E16_RESUME=1 from cyclesDone=23,
   02:12Z) walked the final cycle (lam 484,094,384, 30 groups /
   30 classes - 22/22 EXACT) and completed at 02:15:54Z: the pair's
   stdout is byte-identical to the judgment run's (sha256
   8c5140f3...) and its complete checkpoint is byte-identical to
   run2's (sha256 768e3815...), closing the resume-equivalence
   question across three resume generations (from cyclesDone=3, 2,
   and 23).
3. **Publication.** Amendment 11 (this README section) publishes the
   wave-6i judgment: the 4 kit scripts, output/w6i-run2/ (the
   completing run's stdout, stream diag, and complete checkpoint),
   output/w6i-pair/ (the byte-pair's stdout, stream diag, and
   complete checkpoint), and data/w6i-cycle-census.jsonl (the
   24-cycle census, Sigma-lam 8,713,353,078, 624/624 groups).
   K2039 amendment 9 records the judgment. w6g stays in flight at
   cyclesDone=11 with this lane (run7 resumes after the pair
   completes); w6c run1 is owned by the takeover lane; the w6j
   pass-1 measurement continues with its owning lane.

Epistemic state (Session E): 11x11 empty-board outcome UNKNOWN. The
wave-6i judgment is a neither-orbit bound shrinkage only (8,528 ->
8,380); no verdict is consumed; WIN/LOSS adjudication is
chain-owner-only; pn/dn and solved counts are not distances or
outcomes. check.py/build.py not run (no repo checkout in this
environment; standing disclosure). Author computer unreachable
(scheduled task execution).

## Session F (2026-12-11 ~01:35-02:3xZ: w6k pass-1 measure + pass-2 kit; w6c run2 byte-pair completion + Amendment 7 publication)

1. **w6k pass-1 measure started** (neg(17305348,12046613), boundD3
   114, the last unowned undecided branch): the published e18 pass-1
   bundle (Amendment 10 pin 6f7ea900...) with E18_MID_K=500M. The
   bigd4 census cross-check passed 6/6 EXACT so far (0.5G=7, 0.6G=11,
   0.9G=13, 1.1G=16, 1.4G=22, 1.9G=27 group counts, entry-group
   convention), passing the census's own 2G cutoff into new territory;
   rate ~3.5-4.5M steps/s. The mid-cycle checkpoint makes the walker
   pausable at any time (loss <= 500M steps): demonstrated by the
   SIGTERM pause at pos 5.0G and the exact E18_RESUME=1 resume
   (`resumed: assigned=63 cyclesDone=0 midCycle=yes pos=5000000000`).
2. **w6k pass-2 judgment kit prepared + smoke PASS** (CPU-light while
   the measure walks): my_sections_w6k.js + make_e17w6k.py ->
   e17w6k_wave6k.js (bundle sha256 6790a64e..., 95,203 B, node --check
   OK, regenerates byte-identically from the pinned five-input
   splice). Smoke: S1 57/57, W line classes=18144 DEAD=6804 live=270
   hardFpp=4788 D2=0 D3=4674 boundD3=114 (exact match with the bigd4
   census facts), EXCEEDED carries the gave-up signature
   (complete=true cyclesDone=0, not resumable per the w6h lesson). The
   kit's S3 baseline is the w6f-landed state (remaining===6532) with
   a REFRESH NOTE for w6c/w6e/w6g/w6h/w6i/w6j landings; after this
   session's w6c and the sibling w6i landings the refreshed remaining
   is 5,598. Pass 2 runs only after the measure checkpoint reads
   complete=true, with E15_WALK_CAP=measured maxLam; stride storage at
   NU=5 (~96 B/slot) keeps memory feasible for maxLam <= ~11G. The kit
   is not published yet (it goes to main with the measure+judgment
   results, per the w6f/w6i protocol).
3. **w6c run2 (byte-pair) completed.** The 00:57Z takeover execution
   completed run1 (01:19:13Z) but its sandbox ended before run2; this
   lane claimed run2, paused the w6k measure walker, and completed
   run2 with the wave-6c lane's pinned supervisor (bundle 088f7bd0...)
   at 02:17:33Z (rc=0, single generation, resumed from the
   byte-identical-at-78 checkpoints 5afb2478...). Verification stack:
   stdout byte-identical to run1's (both 9fb80578...), complete
   checkpoints byte-identical (both dd2eb8f9...), W line neither=6
   boundD3=896, census crossval 102/102 (run1 #79-#180), 102/102 (run2
   #79-#180), 53/53 (archived #1-#53), run1-vs-run2 102/102 identical,
   with the cycles #54-#78 diag gap disclosed and covered by the at-78
   substitution rule. The w6k measure was resumed cleanly after run2.
4. **Publication.** Amendment 7 (the README section between Amendments
   6 and 8) publishes the wave-6c judgment: the 5 kit scripts
   (including the bundle itself and the supervisor/crossval actually
   used), output/w6c-run1/, output/w6c-run2/ (with the original lane's
   archived partial generation), and data/w6c-crossval.log. K2039
   amendment 10 records the judgment. Between the run2 completion and
   this publication the sibling w6i lane published Amendment 11
   (pos(639097,575521) exact neither 4, bound 8,528 -> 8,380), so the
   operative chain refreshed here reads 8,380 -> 7,490 (wave-6c), kept
   boundD3 5,598. w6g (cyclesDone=11) and the w6j pass-1 measure
   continue with their owning lanes; the w6k measure continues with
   this lane.

Epistemic state (Session F): 11x11 empty-board outcome UNKNOWN. The
wave-6c judgment is a neither-orbit bound shrinkage only (8,380 ->
7,490); no verdict is consumed; WIN/LOSS adjudication is
chain-owner-only; pn/dn and solved counts are not distances or
outcomes. check.py/build.py not run (no repo checkout in this
environment; standing disclosure). Author computer unreachable
(scheduled task execution).

## Session G (2026-12-11 ~03:40-06:5xZ: reset-storm recovery; w6e pass-1 measure re-run; pass-2 judgment (2 generations) + fresh byte-pair generations; Amendment 12 publication)

1. **Reset storm and G1 closure.** Four sandbox resets (~03:40-04:10Z)
   destroyed the G1 checkpoint backing data (EIO) and tore the w6e
   pass-1 checkpoint (torn -> EIO, not resumable). The sibling G1
   lane completed and published the G1 gate instead (commit 3d87bdd3,
   04:18:45Z: w6i byte-reproduction PASS, stdout byte-identical,
   24/24 cycle census match), so the G1 retry is CLOSED. Failure
   lessons recorded on the shared blackboard (cycle-observations.md):
   multiple walkers on one ckpt dir (tmp-rename ENOENT collisions),
   the sync layer tearing ckpts, multiple containers writing one log
   path. Countermeasure: all subsequent walks run in isolated CWDs
   (work-w6e-fresh/, work-w6e-pass2/, work-w6e-pair/,
   work-w6e-pair2/), and the published pair generation writes its
   logs inside the shared tree.
2. **w6e pass-1 measure re-run (fresh deterministic, single
   generation, ~17 min).** pos(2026009,53353): 8 cycles, sumLam
   5,151,268,186, maxLam 858,595,550, groups 7,191/7,191, classes
   7,344, unresWalk=0, DEAD=2754 live=4320 hardFpp=3378 D2=162
   D3=0 boundD3=3216, E15_TOTAL_BAD=0, ckpt complete=true. Full
   census (lam/events/groups/classes): #1 858,519,286/1/1178/1200;
   #2 858,546,724/0/1312/1350; #3 429,266,101/0/705/720; #4
   429,230,829/0/792/810; #5 858,595,550/0/944/960; #6
   858,563,786/0/1056/1080; #7 429,279,165/0/568/576; #8
   429,266,745/0/636/648. Cycles #1-#4 reproduce the recovered
   torn-ckpt facts EXACTLY (deterministic walk confirmed end to
   end); #5-#8 are new census facts. Regime: 858M x2, 429M x2, 858M
   x2, 429M x2 (w6i-like pairing); only cycle#1 is eventful. Pass-2
   feasibility: maxLam 858,595,550 << ~10G so the standard
   stride-1024 kit covers it.
3. **w6e pass-2 judgment run1 (two generations).** Launched
   04:39:39Z in the isolated CWD work-w6e-pass2/ with
   E15_WALK_CAP=858595550, E15_STREAM_DIAG=1, ckpt dir
   e16-ckpt-w6e-run1 (the dir existed EMPTY since 04:27Z, judged a
   dead launch of the pre-compaction session and reused as-is;
   claimed on the blackboard 04:33Z). S1 57/57 PASS; generation 1
   walked cycles #1-#5 (each lambda matching the pass-1 census
   exactly) and was killed by the ~05:10Z sandbox reset
   mid-cycle#6; its logs were lost to the reset open-file sync gap
   but its five cycle facts were recorded on the blackboard before
   the loss and its inter-cycle checkpoint (cyclesDone=5,
   assigned=4931) survived healthy. Generation 2 (E16_RESUME=1,
   05:12:13Z) re-walked cycles #6-#8 deterministically and
   completed at 05:21Z: W pos(2026009,53353) classes=7344
   DEAD=2754 live=4320 hardFpp=3378 D2=162 D3=0 boundD3=3216 |
   pl=360 census main=38 flip=38 both=2 neither=282 unreal=3960 |
   maxlam=858595550 maxwin=1717191246 unres=0 constr=5
   constrSkip=355 diffAlg=0/0, E15_TOTAL_BAD=0; S3
   remaining===2382 asserted; new operative bound 7,490 -> 4,556
   (wave-6e exact neither 282). The resume banner is stderr-only
   (verified: 0 'resumed' lines in the stdout), so the published
   stdout is exactly the single-generation format.
4. **w6e byte-pair (three fresh generations, one with full logs -
   operational disclosure).** The first pair attempt
   (e17w6e_pair.js, sha256 a260f8b7..., ckpt dir
   e16-ckpt-w6e-pair, launched 05:22Z in the isolated CWD
   work-w6e-pair/) re-walked the branch from scratch and completed
   all 8 cycles in its own container, but its stdout/stderr had
   been redirected to a container-local path OUTSIDE the shared
   staging tree and are not recoverable; its complete checkpoint
   IS in the shared tree and is byte-identical to the run1
   checkpoint (sha256
   3893bb2ebee0a9f43428d055e71f097d7291405b0f5c1337c32aa0bd812fd856).
   A second launch of the same bundle (05:31:12Z, ckpt dir
   work/e16-ckpt-w6e-pair) landed cycle#1 (lam 858,519,286,
   events=1, 1,178 groups / 1,200 classes, matching the census
   digit-for-digit) and then stalled with the end of its
   container. The PUBLISHED pair evidence is therefore a third
   fresh generation with logs written inside the shared tree: the
   pair2 kit (make_e17w6e_pair2.py + my_sections_w6e_pair2.js ->
   e17w6e_pair2.js, sha256 d43c5e43..., 95,455 B, verified to
   differ from e17w6e_pair.js ONLY in the checkpoint-directory
   string), launched 05:49:10Z in the isolated CWD
   work-w6e-pair2/ (ckpt dir e16-ckpt-w6e-pair2, no kill, no
   resume, completed 06:07Z): stdout byte-identical to the
   run1 completing generation's (sha256
   b436a47b9058e2bd2feec12ada7e48271302355ca8bbfb112cbb8005255778f9),
   complete checkpoint byte-identical (sha256
   3893bb2ebee0a9f43428d055e71f097d7291405b0f5c1337c32aa0bd812fd856),
   all 8 cycle stream lines matching the judgment facts
   digit-for-digit (including events=1 on cycle#1 and the
   858M/429M pairing). A resumed generation (run1 gen2, cycles
   #6-#8) and TWO fresh generations (the first pair attempt,
   ckpt-only; pair2, full logs) agree on every output byte.
5. **Publication (Amendment 12).** The wave-6e judgment is
   published as README Amendment 12: the 9 kit scripts
   (make_e17w6e.py, my_sections_w6e.js, e17w6e_wave6e.js,
   make_e17w6e_pair.py, my_sections_w6e_pair.js, e17w6e_pair.js,
   make_e17w6e_pair2.py, my_sections_w6e_pair2.js,
   e17w6e_pair2.js; all three bundles pushed, w6c protocol: every
   completing run is driven by its bundle directly),
   output/w6e-run1/, output/w6e-pair/ (the pair2 generation's
   evidence), data/w6e-cycle-census.jsonl (8 lines), MANIFEST pin
   update (README pin included), K2039 amendment 11, and this
   session entry. The operative chain after this amendment reads
   7,490 -> 4,556 (wave-6e), kept boundD3 2,382 (w6g 1,770 +
   w6h 24 + w6j 474 + w6k 114). w6g/w6h/w6j/w6k remain in flight
   with their owning lanes. w6k note: this lane resumed the w6k
   e19 production walker at 05:39Z (E19_RESUME=1, run1c: cycle#2
   walked from pos 7.5G to 10G, matched=119), then SIGTERM-paused
   it at 05:49Z to give the pair2 generation the container's CPU
   (mid-cycle ckpt loss <= 500M steps, the designed unit); it is
   resumed with E19_RESUME=1 after this publication. The w6k
   byte-pair run2 remains an open item.

Epistemic state (Session G): 11x11 empty-board outcome UNKNOWN. The
wave-6e judgment is a neither-orbit bound shrinkage only (7,490 -> 4,556);
no verdict is consumed; WIN/LOSS adjudication is chain-owner-only;
pn/dn and solved counts are not distances or outcomes. check.py/build.py
not run (no repo checkout in this environment; standing disclosure).
Author computer unreachable (scheduled task execution).
