# DECLARATION — AG(2,q) s=2 shallow-invariant determinacy (q=5,7,9,11)

- 2026-11-28, fast lane, single owner.
- HEAD pin at declaration: `4f89671ca3b86fdc965397a1a86a4b8258462259`
- Publish-then-execute: this declaration registers the pre-run expected
  values below; the kit is published only after a fresh run reproduces them.
- Scratch disclosure: the full computation (python engine `shallow_determinacy.py`
  + independent node engine `shallow_node_verify.js`) was executed BEFORE this
  declaration on the local worktree; the registered values below are those
  scratch results. The published `out/` files come from a fresh post-declaration
  run and must be byte-identical to the registered values (modulo run log lines).

## Scope

Cone DP of the AG(2,q) s=2 cap game (triangle F = {0,1,q}, q = 5,7,9,11),
same framework as K1388/K1404. New keys tested (all game-independent,
AGL(2,q)-invariant; multisets canonicalized by sorting, no point-label order):

- `kM`            : (k, M(S))                      [K1404 baseline]
- `E_kM_sechist`  : (k, M(S), secant_hist(S))      [depth-0 line invariant]
  where secant_hist(S)[j] = # affine lines meeting S in exactly j points
- `F_k_sechist`   : (k, secant_hist(S))            [no M]
- `G_kM_sechist_childM` : E + multiset{M(S+p)}     [canonical form of K1404 key B]
- `H_kM_sechist_profile` : E + profile(S)          [K1404 key A]
- `I_kM_childProfile`    : (k, M(S), multiset{profile(S+p)})   [NEW, pure depth-2]
- `J_kM_childM_childProfile` : (k, M(S), multiset{(M(S+p), profile(S+p))}) [NEW]

Plus a mechanism drill-down on the q=11 signature class 5|8.9.10.12
(children G histograms, child-profile support/separation table).

## Pre-registered expected values (fresh run must reproduce)

cone_size / maximal_counts / submask_work / max_g (calibration vs published
K1388/K1404 kit outputs):

| q | cone_size | submask_work | max_g | maximal_counts |
|---:|---:|---:|---:|---|
| 5 | 57 | 736 | 1 | 5:3, 6:10 |
| 7 | 993 | 27,136 | 2 | 6:330, 7:5, 8:21 |
| 9 | 21,353 | 605,440 | 3 | 6:92, 7:1050, 8:1659, 9:7, 10:36 |
| 11 | 476,720 | 34,688,256 | 3 | 7:700, 8:69279, 9:30996, 10:732, 11:9, 12:55 |

Key results (classes / mixed_classes / mixed_positions):

| q | kM | E | F | G | H | I | J | sechist_fn_of_kM |
|---:|---|---|---|---|---|---|---|---|
| 5 | 6/0/0 | 6/0/0 | 4/2/46 | 7/0/0 | 7/0/0 | 7/0/0 | 7/0/0 | true |
| 7 | 12/0/0 | 12/0/0 | 6/3/940 | 15/0/0 | 15/0/0 | 15/0/0 | 15/0/0 | true |
| 9 | 29/1/75 | 29/1/75 | 8/5/21259 | 46/0/0 | 46/0/0 | 46/0/0 | 46/0/0 | true |
| 11 | 45/7/38092 | 45/7/38092 | 10/7/476573 | 318/1/90 | 387/7/1680 | 424/0/0 | 424/0/0 | true |

Claims to be certified by the fresh run:

1. (Lemma, finite enumeration) secant_hist is a function of (k, M(S)) for every
   cone position at all four boards: `sechist_fn_of_kM = true` and E classes ==
   kM classes (6/12/29/45), E mixed == kM mixed (0/0/75/38092 positions).
2. H mixed == published K1404 A mixed (7 classes / 1,680 positions, identical
   per-class g-counts and (k,M,profile) triples); G mixed == published K1404 B
   mixed (1 class / 90 positions, {1:30, 2:60}).
3. NEW: key I (k, M(S), multiset of children's profiles) has ZERO mixed classes
   at all four boards (q=11: 424 classes). The q=11 B-key obstacle (90 positions)
   is therefore resolved by children's profiles alone, without the position's
   own profile — while the own profile (H) still leaves 1,680 mixed.
4. Mechanism drill-down (q=11, class 5|8.9.10.12, 360 cone positions):
   counts {G=1: 90, G=2: 270}; child profiles 147 distinct, 124 group-separating;
   children G histogram G=1 group {0:1470, 3:2100} (no G=1 child -> mex 1),
   G=2 group {0:3600, 1:1140, 3:5940} (has G=1 children -> mex 2).
5. Independent node BigInt engine reproduces every python output field
   (classes, mixed_classes, mixed_positions, mixed_detail, mechanism multisets)
   identically at all four boards.

## Non-claims

- Finite-computation result for q=5,7,9,11 only; no extrapolation to general q
  (q=13 needs a wider-than-u128 cone DP and is out of scope here).
- The 11x11 standard board verdict is NOT consumed (all-time UNKNOWN).
- No branch/PR; direct push to main per AGENTS.md.
