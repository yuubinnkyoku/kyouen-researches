# Ungated C++ incremental legal mask vs strong array

**Result.** For these 27 fixed late11 residuals, a memo-lazy incremental legal mask took less median CPU-hosted elapsed time than the K8117 strong array in all nine suite/query cells in two independent processes. The result concerns the cost of each visited state, not tree pruning or an asymptotic speedup. No production change, large unknown-board run, or 11×11 verdict.

## Controls and algorithm

K8117's pinned, unmodified Solve::win with use=0 is the primary baseline. All four routes construct the very same Solve base (including its vector of all edges, pair adjacency, higher-edge lists, byte memo fill), start a fresh per-case memo, use ascending point order, short-circuit on the first losing child and use occupancy alone as key. A fourth route, direct, explicitly specializes away the baseline's unused gate branch. No route uses a parity/SG lookup gate. Modes 0 and 1 are root only and all singletons WITHOUT a root query as in K8117; mode 2 queries root first then all singletons sharing the same memo as in K8120. Each suite is nine boards. The expanded state sets (including Boolean values), digests and miss counts are identical on all comparisons. Python separately compares every requested mask in exact order on all three distinct algorithms.

Given the parent's legal candidates A and a legal b, set t=s|b. Monotonicity implies no new candidates. An x newly forbidden after b must complete an edge containing x,b. Remove b, neighbors in pair[b], and any singleton remainder e minus t from higher edges e incident to b. This yields exactly A(t); it is a function of t even if the path differs. The eager version computes A(t) before every recursive call including memo hits; lazy computes it in the child only after memo miss. Both use O(1) extra machine words per active stack frame for these compact boards (n≤20) and no additional memo key or per-state mask table in the timed search. General multiword or unbounded-board complexity is not measured. No effective-branching-factor change.

An exhaustive reverse-subset mex with raw full forbidden edges independently generates legal masks/SG. Incremental mex checks every legal successor mask even at memo hits. All 6367 legal states and 20285 incoming arcs passed; all full SG entries (including invalid sentinels) agreed. C++ Boolean memo tables, root/child query outputs vs nonzero independent SG, and all four miss counts agreed in all modes. Both builds passed all asserts; no sanitizer finding.

## Measurement

g++ 14.2.0 on x86_64 AMD EPYC 9V74, shared Linux cloud environment. One process/thread; no CPU affinity, frequency lock, cache flush or claimed thermal/cooldown control. Cold means *fresh solver/memo per board*, not cold hardware caches. Prior exhaustive audit warms code/input pages. Timing is steady-clock elapsed; measured window includes constructors, allocations, memo fill, query and destruction, but excludes file I/O, compiler, oracle and table generation. Four batches per observation, 96 observations per cell, all 24 permutations of route order four times. Full suite time per observation is elapsed divided by four; ratios are medians of paired ratios rather than ratios of medians. Two independent compile/run processes, fixed cases and machine. UBSan is a correctness check, not the performance comparison. Shared cloud timings vary; no significance claim.

Largest suite O2 paired speedup (K8117/lazy) in audit / repeat: root 1.669×/1.617×; all singleton children 2.234×/2.236×; root then children 2.336×/2.292×. Median µs per suite for root then children: 173.160→71.175, repeat 163.520→71.728. Against branch-free direct the latter paired ratio is 2.351×/2.311×. Across all nine modes/suites, both runs, the observed paired K8117/lazy range is 1.207×–2.336×. This is NOT the speed of arbitrary capacity gates, whose net timing requires a separate benchmark.

Largest suite, root then children: 5347 requests/2969 misses in every route. Looped candidate bits 25327→5198 and scanned high-edge entries 28497→13039 (K8117-style direct→lazy). Eager computes 5338 mask updates, lazy 2960 (root has no previous move). Counting is an independent untimed Python run, not CPU hardware counters. Avoiding computations on hits reduces work even though the expanded state set does not change.

## Reproduce

From this directory with an upstream repository containing unchanged pinned blobs:
```sh
sh verify.sh /path/to/repo
python3 work.py /path/to/repo/research/experiments/packed-dispatch-20261230/output/cases.txt
sha256sum -c MANIFEST.sha256
```

verify.sh verifies five upstream Git blobs, extracts K8117's benchmark definitions unchanged, and compiles with -O2 and with -O1 -fsanitize=undefined -fno-sanitize-recover=all. The pinned included benchmark's unused renamed original main may emit a -Wreturn-type warning; that function is never called. Output is in audit.txt, repeat.txt, work.txt. Do not compare absolute microseconds to earlier K8117 runs as though they were paired; only within this experiment's measurements.

Independent integration replay used a fresh main snapshot 5df48ef1ae82b3e4ea1958bdef1487432d7c29ee; all five input blob pins matched. Both O2 and nonrecovering UBSan passed the complete audit, and the separate operation-count output matched work.txt byte-for-byte. See replay.txt (ephemeral warning paths normalized). O2 replay maximum suite root→children paired speedup 2.200× (median 159.463→72.582 µs); all nine cells again faster, minimum paired ratio 1.206×. This confirms the result on the same cloud hardware but not on another platform, and leaves production adoption untested.
