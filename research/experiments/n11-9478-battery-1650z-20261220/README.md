# n11 class-9478 battery (1650z, 2026-12-20): COMPLETE — 59/59 keys,
# all LOSS(2) two-impl, 0 WIN — free-closure candidate (ifadopted_r6)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only. The class-level projection
  (0 WIN children -> free-closure candidate under ifadopted_r6) is a
  projection only, not an adjudication.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the 59 unknown cost children of class 9478
(viable_rank 68 under ifadopted_r6, unknown_now 59, groups_served 4) — the
next UNCLAIMED item of the pre-extracted u59 band (94 classes) published as
`n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59`
(next-bracket-children-r6-u59.csv, per-class-summary row 68,9478,59,59).

Chain: 1650z from-scratch claim (chain root) -> 2105z takeover -> 2215z
takeover -> **0215z (2026-12-21) takeover, this closure**.
Claims: `research/claims/2026-12-20-1650z-9478-battery-claim.md` (root),
`2026-12-20-2105z-9478-resume-claim.md`,
`2026-12-20-2215z-9478-resume-claim.md`,
`2026-12-21-0215z-9478-resume-claim.md` (this session; CLOSED).

## Keys

The 59 class-9478-serving rows of the published u59 worklist CSV
(`next-bracket-children-r6-u59.csv`, worklist priorities 1..5247), extracted
in priority order with the s5_index as key id (`input/keys-9478.txt`).
Machine-checked at staging: 0 duplicate key ids, 0 duplicate keys, 0 1500z
winchild keys, mean legal 103.76 (min 94, max 110).

Dual-service disclosure: 4 of the 59 keys serve 2 classes each —
198857 (6518+9478; 6518 COMPLETE 1600z, independent re-measurement
cross-check), 273896 (9478+12235; measured here first, also serves the
12235 battery), 224746 (6547+9478) and 116008 (3392+9478; both partners'
u56 batteries COMPLETE all-LOSS, independent re-measurement cross-checks).
No key serves the in-flight 22150 battery (machine-checked).

## Protocol

Unchanged n11 lane convention: k18cal brackets (gate 2 passes
`88,0,15000000,2,2794769` node-exact; third
`third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792 node-exact),
per key: legal probe (third cap=1, derived legal must equal the worklist
legal, fail-closed), gate 4 fresh-cold passes @15M node-exact, 4/4 INDET ->
30M battery (4 passes), third A/B pair at the resolving cap node-identical
(wallS excluded), third INDET at the gate's resolving cap -> A30/B30 @30M
escalation (mechanized), STOP_AT_WIN=1. Engines jsreplay.js
(sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
/ third_impl.js
(sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998)
staged from the published 6518 kit (1600z) lineage (33072 1355z lineage),
sha-verified byte-exact at every (re)staging, fail-closed in the drivers.

## Result

**59/59 keys measured, all LOSS(2) two-impl, 0 WIN, STOP_AT_WIN never
fired.** 58 keys resolved at 15M (gate 4/4 fresh-cold node-exact result 2,
third A/B pair-identical result 2 at 15M); 1 key (298391) escalated: 4/4
INDET @15M (nodes 15,000,000) -> 30M battery b1..b4 all LOSS(2) node-exact
16,575,212, third A/B @30M pair-identical LOSS(2) 19,326,192. 0 A30/B30
third escalations. 0 legal mismatches. 0 gate==third verdict mismatches.
0 third pair mismatches. Verdict CSV
`output/costchild-verdict-9478.csv` (59 rows; builder
`scripts/build_verdict_9478.py`, 2-run byte-identical md5
04f217cbfc74eb8d27e470bb2fdd0ae5).

Gate node range: 1,775,516 (320655) .. 11,895,691 (322079) at 15M.

**Projection (NOT an adjudication): 0 WIN children of class 9478 under
ifadopted_r6 -> free-closure candidate.** Class-level closure is the chain
owner's only.

## Session history / incidents (all disclosed in the claims)

- 1650z (2026-12-20): from-scratch start, 25/59 banked; env-reset ~17:55Z
  (4 done + 2 in-flight keys lost, deterministically re-measured; disclosed
  in the claim addendum); a stuck node child (116008 legal probe futex
  hang) was killed with its driver and relaunched (1240z lesson).
- 2105z takeover: 30/59 banked (stale-MANIFEST entries repaired at ck4).
- 2215z takeover: 48/59 done markers banked by ck11b 00:16:57Z, then silent
  (env-reset death wave).
- **0215z takeover (2026-12-21, this closure):**
  - Audit-first re-parse of the published state: 43 keys full PASS; 298391
    30M PASS; k18cal pins node-exact; 48/48 legal PASS; **publication gap
    found and repaired**: the published merged raw-gate-passes.txt was
    missing the gate rows of 5 done keys (267607/271462/322467/323953 all
    4 passes; 322796 pp3/pp4) — measured on the 2215z host (commit
    messages record LOSS(2) two-impl) but never pushed in the merged raw.
    Repaired by deterministic fresh-cold re-measurement on this host:
    267607 4/4 node-exact 3,317,747 / 271462 3,675,395 / 323953 5,367,310 /
    322467 8,114,873 / 322796 7,267,929 (matching the published pp1/pp2
    nodes exactly — cross-host determinism), all res=2 matching the
    published third A/B verdicts.
  - k18cal RESUME bracket rr1/rr2+thirdRR pins node-exact (ck12 13122acf).
  - +323963/323971/323979 (fwd) +322079 (rev) LOSS(2) two-impl (ck13
    cf9cb876, 52/59).
  - **env-reset ~03:1xZ** (disclosed in the claim addendum a4cfd268): lost
    4 done-but-unpublished keys (321672/323292/323488/323932, session
    records all res15=2), 2 in-flight (323650/323867), 1 unstarted (323769)
    and 3 repair rows (322467 pp4, 322796 pp3/pp4). Kit re-staged
    byte-exact, k18cal reset-recovery bracket rc3/rc4+thirdRC pins
    node-exact, deterministic re-measurement: 321672 4/4 node-exact
    3,437,792 (matching the published pp1 exactly), 323292 pp3/pp4 6,619,096
    (matching published pp1/pp2), both reproducing the session-recorded
    LOSS(2); 323488/323932 re-measured LOSS(2) (session records reproduced);
    323650/323867/323769 measured fresh, all LOSS(2).
  - **323769 double-driver race (benign, disclosed)**: the fwd and rev
    drivers converged on 323769 simultaneously (LEGAL probes 03:41:57Z /
    03:43:01Z); both ran pp3/pp4 and the third A/B pair. All duplicate rows
    are byte-identical (deterministic engines): gate pp3/pp4 each appear
    twice at nodes 2,502,784 res 2, third A/B each twice at 2,857,161 res 2,
    done marker has 2 KEY_DONE lines. The verdict builder takes the last
    row per (key,cap,tag); duplicates are identical so the verdict is
    unaffected.
  - k18cal END bracket run by both drivers at 59/59 (K18CAL_END
    03:45:51Z/03:45:55Z); all k18cal rows on this host (START pp1/pp2,
    rc1..rc4, rr1/rr2, z1/z2, END pp1/pp2 x2, third x9 incl. thirdRR/thirdRC)
    are pin node-exact.

## Status

**COMPLETE (59/59).** This README is the closure record; the authoritative
raw state is `output/raw/` (append-only) + per-key done markers +
`output/costchild-verdict-9478.csv`. The MANIFEST-sha256 is regenerated at
closure against the actual kit files (the ck4-era stale entries —
append-grown raws and legal-224746 — are repaired here).

## Next (queue)

The u59 band continues with the in-flight batteries (34922 0030z takeover,
3502 0045z + its 4270 second task, 12235 0145z takeover) and the next
unclaimed r6 fail-closed queue items per the published u59 band scan
(per-class-summary-r6-u59.csv, viable_rank order).
