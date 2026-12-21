# e15 wave-2 amendment (07:05z, 2026-12-10)

Long-term-lane session (continuation after second env reset; wave-2 design
was lost to that reset and was re-implemented from the published kit + K2039
design notes in ~15 min, as planned). Companion K item: K2039 (amended).
Kit: `research/experiments/e15-outofscope-judgment-20261210/` (amended
in place).

## What

1. **Snapshot memory redesign (OOM fix), implemented and regression-proven.**
   The wave-1 machine's aMod (Int32Array(lambda) x np) + aTmp full-sequence
   retention reaches ~1.5 GB on neg(252601,127513) (6 cycles, np=5) and was
   cgroup-killed (exit 137, observed in the design session). The amendment
   removes aMod/aTmp (and dead e15WalkCycle): the cycle walk records
   snapP/snapQ[k] = CF state at position k*1024, aligned with
   strideCP[t][k] = CP_{k*1024}, index 0 = entry state pushed before the
   loop (without it, lambda < 1024 branches crash in e15CPat). e15CPat
   reconstructs the final <=1023 steps by exact BigInt re-walk. Memory
   O(lambda/1024). Regression: the redesigned machine reproduces the
   published wave-1 run1 byte-identically (9a014fd6..., verified this
   session before the wave-2 parameter change; the wave-2 runs' first 156
   lines differ from the wave-1 log only in the S2 header).
2. **Wave-2: 24 out-of-scope branches judged exactly.** E15_MU_CAP
   2M -> 20M; 11 mid-lambda branches added (lambda 808k..15.6M by the
   session measurements); new in-loop check unres=0 per branch; S3 asserts
   remaining == 13990. 17,757 classes, unres=0, diffAlg=0 everywhere,
   boundD3 6030 -> exact neither 386 (wave-1 68 + 318 new), constructions
   50 (702 skipped at the 25k firstPrimHit cap, kept as bound), 12 explicit
   neither-point certificate lines. The former OOM branch
   neg(252601,127513) judges fully (810 classes, 6 cycles, maxlam
   15,643,248, neither=8). run3 == run4 byte-identical (1015c7c0...,
   55,456 B each), exit 0 x2, stderr empty, E15_TOTAL_BAD=0, ~10.3 min/run
   (06:43:54Z -> 06:54:15Z -> 07:04:36Z, setsid background pair).
3. **neither-orbit (class-level) bound: 20432 -> 18060 (wave-1) ->
   14788 (wave-2)** = 412 + 386 + kept boundD3 13990 on 14 unjudged
   out-of-scope branches.
4. **Arithmetic erratum fixed (design-stage memo):** the wave-2 design note
   said the 11 added branches' boundD3 sum to 3,990 (remaining 13,590);
   the correct values are **3,590 / 13,990**, confirmed twice independently
   (sum from data/out-of-scope-38-branches.jsonl, and the in-run S3 check).
   The S3 assert uses 13,990 and passes.
5. **MANIFEST input-pin erratum fixed:** the wave-1 MANIFEST note line for
   e3_search-3.log carried a corrupted tail (last 27 hex chars identical to
   the e10.log pin; transcription slip). Correct pin (enforced at runtime by
   the spliced e11 S0 in every run):
   e92bbba886726a1242a1fa193663844205c2b719ca81e31d623645d24f2362ec.
6. **Kit re-staging provenance:** all 8 pinned inputs re-fetched from their
   publishing kits (e2/e3/e10/e12 outputs) and sha256-verified before the
   runs; make_e15.py regenerated the wave-1 script byte-identically
   (7275e961...) before any edit, validating the toolchain end to end.

## Lane context (not this lane's deliverable)

- **Cross-validation vs the parallel direct-walk kit (K2040, published
  0655-0705Z by the parallel long-term session):** its judged 18 branches
  are a strict subset of this kit's 24, and all 18 overlap exactly on
  neither counts (110/22/18/14/6/4/4/2/2 non-zero, 0 elsewhere) - a fully
  independent two-machine agreement. The operative neither-orbit bound is
  this kit's 14788. K2040's listed next-step candidates (5 branches) are
  all already judged by this wave-2.
- n11 11426 lane: the reclaim completion kit still had NOT landed as of
  ~07:20Z (HEAD 69481666; the 0500z session started the pinned runner at
  04:47:43Z expecting LANE11426_DONE ~05:47Z). The R1-R9 cross-read
  instruments remain pre-validated (0455z kit); cross-read stays deferred
  until a completion kit lands. No lane interaction by this session
  (double-start prohibition).
- The parallel session's second-host re-exec of the wave-1 kit (746b7551,
  0632z, 8/8 byte-exact) is acknowledged; it strengthens the wave-1
  publication this amendment builds on.

## Epistemic status

11x11 empty-board outcome: **UNKNOWN**. This amendment changes no verdict;
verdicts are NOT consumed; WIN/LOSS adjudication is chain-owner-only;
pn/dn and solved counts are not distances or outcomes. check.py/build.py
not run (no repo checkout; standing disclosure). Author computer
unreachable this session (scheduled task). K2039 remains a provisional
number. 14 of 38 out-of-scope branches remain unjudged (kept boundD3
13,990); 4 of them have measured representative lambda 26.9M..171.6M and
are wave-3 candidates under the snapshot design.
