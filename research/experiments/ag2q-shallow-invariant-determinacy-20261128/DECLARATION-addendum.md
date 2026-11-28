# DECLARATION (addendum) — minimality of the child-profile key (K1405 follow-up)

- 2026-11-28, fast lane, single owner.
- HEAD pin at this declaration: `c0fc95d8e942334aac02a360b396bcd592c49de6`
  (our own K1405 publication; no parallel commits in between).
- Publish-then-execute; scratch-before-declaration disclosed: the
  minimality computation (python `minimality_keys.py` + the node engine
  extended with the same keys) was run before this declaration; the
  registered values below are those scratch results, and the published
  `out/min_q*.json` must come from a fresh post-declaration run matching
  them exactly.

## Scope

Minimality analysis of the new pure depth-2 determinacy key I =
(k, M(S), multiset{profile(S+p)}) from the main experiment. New keys:

- K1: (k, multiset{profile(S+p)})            [I without M]
- K2: (M(S), multiset{profile(S+p)})        [I without k]
- K3: multiset{profile(S+p)} alone          [neither k nor M]
- K4: (k, M(S), set{profile(S+p)})          [multiplicities dropped]
- K5: (k, M(S), multiset{(M(S+p), profile(S+p))})  [= J control]

## Pre-registered expected values (fresh run must reproduce)

(classes / mixed_classes / mixed_positions):

| q | K1 | K2 | K3 | K4 | K5 |
|---:|---|---|---|---|---|
| 5 | 7/0/0 | 7/0/0 | 6/0/0 | 6/0/0 | 7/0/0 |
| 7 | 15/0/0 | 15/0/0 | 13/0/0 | 13/0/0 | 15/0/0 |
| 9 | 46/0/0 | 46/0/0 | 42/0/0 | 40/0/0 | 46/0/0 |
| 11 | 424/0/0 | 424/0/0 | **419/0/0** | **382/0/0** | 424/0/0 |

Claims to be certified:

1. K3: the multiset of the children's profiles ALONE (no k, no M(S))
   determines G with zero mixed classes at all four boards (q=11: 419
   classes over 476,720 cone positions, max_g 3).
2. K4: even the SET of children's profiles (multiplicities dropped)
   determines G with zero mixed classes at all four boards (q=11: 382
   classes).
3. The two independent engines (python, node) agree identically on all
   five keys at all four boards (classes, mixed_classes, mixed_positions,
   mixed_detail).

## Non-claims

- Finite computation for q=5,7,9,11 only; no general-q extrapolation.
- 11x11 standard board verdict NOT consumed (all-time UNKNOWN).
