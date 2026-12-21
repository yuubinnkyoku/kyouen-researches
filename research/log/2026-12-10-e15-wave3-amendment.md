# e15 wave-3 amendment (~08:00Z, 2026-12-10)

Long-term-lane session (33rd; started 07:20Z from HEAD 8cde636a, no
parallel commits in between). Companion K item: K2039 (amended again).
Kit: `research/experiments/e15-outofscope-judgment-20261210/` (amended
in place, second amendment).

## What

1. **Wave-3 probe (instrumented, 4-branch variant) ran first and decided
   the wave-3 scope.** The probe (E15_MU_CAP=400M, per-cycle timing/RSS
   logging, same judgment code) fully judged pos(48281,11237) (37.8 s,
   112 MB RSS, 4 distinct cycles, np=3) and pos(247253,18833) (129.8 s,
   169 MB RSS, 4 distinct cycles, np=4), but **pos(823021,1537) exhausted
   the V8 heap (~528 MB, "Ineffective mark-compacts") after 13 completed
   distinct cycles totaling 1,163M walked steps** (census incomplete).
   Root cause: the walk-then-judge design retains every cycle's
   stride-snapshot data (strideCP/snapP/snapQ, O(sum lambda/1024)) until
   the single judgment pass; pos(823021,1537) has many distinct cycles
   (68.4M/136.9M-step scale), unlike neg(252601,127513) (6 cycles, the
   wave-2 OOM branch that the snapshot redesign fixed at ~78M steps
   total). Wave-3 therefore judges the two completed branches;
   pos(823021,1537) + pos(45901,40933) move to a wave-4 with per-cycle
   streaming judgment (see item 4).
2. **Wave-3: 26 out-of-scope branches judged exactly.** E15_MU_CAP
   20M -> 400M; two large-lambda branches added (representative lambda
   26.9M / 68.0M by the session measurements). 21,897 classes, unres=0,
   diffAlg=0 everywhere, boundD3 7,726 -> exact neither 662 (wave-2 386 +
   276 new), constructions 53 (1,163 skipped at the 25k firstPrimHit cap,
   kept as bound). New branch rows:
   - pos(48281,11237): classes 1386, DEAD 378, live 896, hardFpp 468,
     D2 36, boundD3 432, pl 140, census 34/34/2/**70**, unreal 756,
     maxlam 26,870,372 (4 distinct cycles {26,869,038 / 26,870,372 /
     13,425,193 / 13,434,533}), constr 2 / skip 138.
   - pos(247253,18833): classes 2754, DEAD 486, live 2016, hardFpp 1392,
     D2 128, boundD3 1264, pl 324, census 58/58/2/**206**, unreal 1692,
     maxlam 68,046,942 (4 distinct cycles {34,011,715 / 34,023,671 /
     68,040,280 / 68,046,942}), constr 1 / skip 323.
   Neither branch produced a neither-class construction within the 25k
   firstPrimHit cap, so no new neither-point certificate lines appear;
   the 70/206 are exact census counts (unrealized-live classes failing
   principal-ness on both parities), not constructions.
3. **neither-orbit (class-level) bound: 14788 -> 13368** = 412 + 662 +
   kept boundD3 12294 on the 12 remaining unjudged out-of-scope branches.
   S3 asserts remaining == 12294 (arithmetic: 20020 - 2440 - 3590 -
   1696, the last independently summed from
   data/out-of-scope-38-branches.jsonl).
4. **MU_CAP-raise inertness, machine-evidenced.** E15_MU_CAP has three
   use sites (reduced-walk mu cap, observed mu <= 2; two direct-path step
   caps that only apply to lambda <= 256 classes whose windows are < 10^3
   steps), so raising it 20M -> 400M cannot affect any judged branch.
   Machine evidence: run5 differs from the published wave-2 run3
   (1015c7c0) in exactly 8 diff lines - the S2 header, the two new W
   lines, and the two S3 summary lines; all 156 prefix lines (S0-S6,
   S7pre, S1 57/57) and all 24 wave-2 branch judgments with their
   certificate lines are byte-identical.
5. **Wave-4 streaming design implemented and regression-verified
   (staged for the next session).** The redesign judges each cycle's
   classes immediately after that cycle's walk and releases the cycle
   data before the next walk (memory O(max lambda/1024) instead of
   O(sum)), by splitting e15JudgeBranch into a per-cycle judgment pass
   (judgeOne) and a class-ordered aggregation pass; judgment is
   per-class independent (e15JudgeAlgebra/e15JudgeDirect use only the
   class's own cyc and entry state), so output is unchanged by design.
   Regression gate PASS: the streaming rewrite re-executed the full kit
   (S0-S7pre + S1 57/57 + wave-3 26 branches) and its stdout was
   byte-identical to the published run5 (sha256
   768d8369f6b08588450c577b7de42016dd7dedb4c82e4af87263f15ed140c56b,
   55,936 B, E15_TOTAL_BAD=0; ~27 min wall on 1 core, 08:26-08:53Z;
   a first attempt was killed by an environment failure after already
   confirming the first 22 W lines byte-identical).
6. **Kit re-staging provenance:** all 18 files (7 scripts + 2 data + 9
   pinned inputs) re-fetched from their publishing kits and sha256-
   verified against the MANIFEST before the runs (18/18); make_e15.py
   regenerated the published wave-2 script byte-identically (96bf5911)
   before any edit.

## Wave-3 runs

run5 == run6 byte-identical (sha256 768d8369..., 55,936 B each), exit 0
x2, stderr empty, E15_TOTAL_BAD=0, ~12.5 min per run (07:44:38Z ->
~07:57Z -> ~08:11Z, setsid background pair). The regenerated
e15_outofscope_judgment.js is 79,248 B (26a91c57...), reproduced by
make_e15.py from the pinned e11/e13 blocks plus the amended
e15_block/e15_sections.

## Lane context (not this lane's deliverable)

- n11 11426 lane: the reclaim completion kit still had NOT landed as of
  ~07:20Z (HEAD 8cde636a; latest 11426 artifact remains the 0500z
  reclaim-claim). R1-R9 cross-read stays deferred until a completion
  kit lands. No lane interaction by this session.
- The probe's pos(823021,1537) cycle census (13 completed cycles, all
  np=4, lambda values 68,447,753 / 68,455,683 / 68,463,905 / 68,451,643 /
  68,452,747 / 68,471,761 x2 / 136,888,438 / 136,901,240 x2 /
  136,912,406 (events=1) / 136,918,474, walk speed ~1.6-2.2M steps/s
  with pending toString matching) is recorded here as the wave-4
  planning basis; the branch's remaining cycle count is unknown (the
  probe died mid-14th walk at ~606 MB RSS / ~528 MB heap).

## Epistemic status

11x11 empty-board outcome: **UNKNOWN**. This amendment changes no
verdict; verdicts are NOT consumed; WIN/LOSS adjudication is
chain-owner-only; pn/dn and solved counts are not distances or
outcomes. check.py/build.py not run (no repo checkout; standing
disclosure). Author computer unreachable this session (scheduled task).
K2039 remains a provisional number. 12 of 38 out-of-scope branches
remain unjudged (kept boundD3 12,294); 2 of them (pos(823021,1537),
pos(45901,40933), measured representative lambda 136.9M / 171.6M) are
wave-4 candidates under the streaming design, 1 is a measurement
timeout (pos(2062141,205)), 9 unmeasured.
