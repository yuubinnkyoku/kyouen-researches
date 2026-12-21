# AG(2,q) s=2 shallow-invariant determinacy (q=5,7,9,11)

Fast-lane experiment, 2026-11-28. Follows the K1388/K1404 cone-DP framework
(triangle F = {0,1,q}) and answers the K1404 next-question "does a finer or
simpler game-independent key restore determinacy at q=11?" in two directions:

1. **Depth-0 is useless (positive lemma).** The secant histogram of S
   (line-secant counts of S itself) is a *function of (k(S), M(S))* for every
   cone position at q=5,7,9,11: key E = (k, M, sechist) has exactly as many
   classes as (k, M) itself (6/12/29/45) and identical mixed positions
   (0/0/75/38,092). So no depth-0 line invariant of S can refine Grundy
   determinacy; in particular the q=9 (75) and q=11 (38,092 / 1,680 / 90)
   mixed classes are secant-homogeneous.
2. **Pure depth-2 child-profile key works (new determinacy).** Key
   I = (k, M(S), multiset{profile(S+p) : p addable}) has ZERO G-mixed classes
   at all four boards (q=11: 424 classes). This resolves the unique q=11
   B-key obstacle (the 90-position class 5|8.9.10.12, G in {1,2}) **without
   the position's own profile**, while the own profile (key H = K1404 key A)
   still leaves 7 classes / 1,680 positions mixed. Children's profiles are
   strictly more informative than the position's own profile here.

Mechanism drill-down (q=11, class 5|8.9.10.12, 360 cone positions):
- G=1 positions (90): children G values only in {0, 3} (hist {0:1470, 3:2100})
  -> mex = 1.
- G=2 positions (270): children include G=1 (hist {0:3600, 1:1140, 3:5940})
  -> mex = 2.
- 147 distinct child profiles occur; 124 appear exclusively in one g-group
  (separating). Example: profile `8:11.9:12.12:1` only in the G=1 group;
  `8:12.9:16.10:1` only in the G=2 group.

## Keys

| key | definition | note |
|---|---|---|
| kM | (k, M(S)) | K1404 baseline |
| E_kM_sechist | + secant_hist(S) | depth-0; == kM as a partition (lemma) |
| F_k_sechist | (k, secant_hist(S)) | without M; mixed (M matters) |
| G_kM_sechist_childM | E + multiset{M(S+p)} | == K1404 key B (318 classes / 90 mixed at q=11) |
| H_kM_sechist_profile | E + profile(S) | == K1404 key A (387 / 7 / 1,680 at q=11) |
| I_kM_childProfile | (k, M(S), multiset{profile(S+p)}) | NEW: 0 mixed at all boards |
| J_kM_childM_childProfile | + both child statistics | == I as a partition at all boards |

All multisets are canonicalized by sorting (no point-label order; AGL(2,q)
invariant, unlike the artificial ordered keys rejected in K1404).

## Verification

- Two independent engines: python (`shallow_determinacy.py`, memo recursion,
  int masks) and node (`shallow_node_verify.js`, BigInt masks, explicit
  worklist BFS DP instead of recursion, independent GF arithmetic).
  All output fields identical at all four boards (verify_cross.py V1).
- Calibration against the published K1404 kit (V2-V4): cone_size 476,720,
  maximal_counts, submask_work 34,688,256, max_g 3 byte-identical scalars;
  H == A and G == B partitions exactly.
- verify_cross.py is fail-closed (exit 1 on any mismatch) and passed with
  zero fails on the published fresh run (out/calibration.log).

## Addendum (same day): minimality of the child-profile key

The new depth-2 key is far from minimal. Fresh declaration
(`DECLARATION-addendum.md`), engines extended with keys K1..K5:

| q | K1=(k,childProf-ms) | K2=(M,childProf-ms) | K3=childProf-ms alone | K4=(k,M,childProf-SET) | K5=J control |
|---:|---|---|---|---|---|
| 5 | 7/0/0 | 7/0/0 | **6/0/0** | **6/0/0** | 7/0/0 |
| 7 | 15/0/0 | 15/0/0 | **13/0/0** | **13/0/0** | 15/0/0 |
| 9 | 46/0/0 | 46/0/0 | **42/0/0** | **40/0/0** | 46/0/0 |
| 11 | 424/0/0 | 424/0/0 | **419/0/0** | **382/0/0** | 424/0/0 |

**The multiset of the children's profiles ALONE (no k, no M(S)) determines G
with zero mixed classes at all four boards** (q=11: 419 classes over 476,720
positions), and even the SET of children's profiles (multiplicities dropped)
suffices (382 classes). The python and node engines agree identically
(out/min_q*.json, out/node_q*.json).

## Reproduce

```sh
for a in "5 0,1,5" "7 0,1,7" "9 0,1,9" "11 0,1,11"; do
  set -- $a
  python3 scripts/shallow_determinacy.py $1 $2 out/shallow_q$1.json
  node    scripts/shallow_node_verify.js  $1 $2 out/node_q$1.json
done
python3 scripts/obstacle_mech.py out/obstacle_q11.json
python3 scripts/verify_cross.py out <scratch-dir> out/published_level2_q11.json out/published_refined_q11.json
```

Total wall: python q11 ~48 s, node q11 ~81 s, obstacle ~11 s (single thread).

## Non-claims

- Finite computation for q=5,7,9,11 only; no general-q extrapolation.
- The 11x11 standard board verdict is NOT consumed (all-time UNKNOWN);
  this experiment touches only AG(2,q) cap-game cones.
