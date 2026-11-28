# COMPLETION — AG(2,q) s=2 shallow-invariant determinacy (q=5,7,9,11)

- Declared: commit `c7bc4e5af0dbdea960f0a1b91fed0a2be8197072` (HEAD pin
  `4f89671ca3b86fdc965397a1a86a4b8258462259`), publish-then-execute,
  single owner, scratch-before-declaration disclosed in the declaration.
- Fresh post-declaration run (out/fresh_run.log, UTC):
  python q5/q7/q9/q11 wall 1/0/1/48 s, node q5/q7/q9/q11 wall 0/0/1/81 s,
  obstacle drill-down 11 s. All pre-registered values reproduced exactly.
- Cross-engine and calibration verification: verify_cross.py V1..V7
  VERIFY-PASS with zero fails (out/calibration.log):
  - V1 python vs node identical at all four boards (all keys, mixed details,
    mechanism multisets).
  - V2 scalars (cone_size / maximal_counts / submask_work / max_g / lines)
    identical across engines and equal to the published K1388/K1404 kit
    (pinned copies: out/published_level2_q11.json `75b7e012`,
    out/published_refined_q11.json `64fa24ac`).
  - V3 key H == published K1404 key A partition (387 classes, 7 mixed,
    1,680 positions, identical per-class g-counts and (k,M,profile) triples).
  - V4 key G == published K1404 key B partition (318 classes; the single
    mixed class {1:30, 2:60}, 90 positions).
  - V5 sechist_fn_of_kM = true at all boards; E classes == kM classes and
    E mixed == kM mixed.
  - V6 key I mixed_classes == 0 at all boards (q=11: 424 classes).
  - V7 obstacle drill-down values match the pre-registered numbers.

## Disclosures

1. Scratch before declaration: the full computation (python engine and node
   engine) was run before the declaration commit; the declaration registers
   those scratch results as pre-run expected values. The published out/ files
   come from the post-declaration fresh run; python outputs are byte-identical
   to the pre-declaration scratch outputs.
2. Post-declaration script change: the node engine initially lacked the
   F_k_sechist key (a diagnostic-only key). It was added after the declaration
   and both out/ and the local comparison copy were regenerated with it;
   all F values match the pre-registered table (4/2/46, 6/3/940, 8/5/21259,
   10/7/476573). No other key, value, or claim changed.
3. During development, the first G-key canonicalization used child-mask order
   (label-dependent, the artificial-key type rejected by K1404); it was
   replaced by sorted-multiset canonicalization before the declaration, and
   the corrected G key was then shown to reproduce the published K1404 B
   partition exactly (V4).

## Results summary

See README.md. Head lines:

- Lemma (finite, q=5,7,9,11): secant_hist(S) is a function of (k(S), M(S))
  for every cone position; depth-0 line invariants add no Grundy determinacy.
- New determinacy: (k, M(S), multiset of children's profiles) determines G
  with zero mixed classes at all four boards, resolving the q=11 90-position
  B-obstacle without the position's own profile.
- Mechanism census for all (k,M)-mixed classes (childG multisets per g-group)
  and the 5|8.9.10.12 drill-down (G=1 ⟺ no child with G=1).

## Addendum completion (same day)

- Declared: `DECLARATION-addendum.md` commit `c8e16022488f20786e4f94db1759bb3bf5ccfbc5`
  (HEAD pin `c0fc95d8e942334aac02a360b396bcd592c49de6`, our own K1405
  publication, no parallel commits in between), scratch disclosed.
- Fresh run (appended to out/fresh_run.log): minimality_keys.py q5..q11
  (walls 0/0/2/32 s) and the node engine extended with keys K1..K5
  (q11 81 s). All pre-registered values reproduced exactly; py == node
  identical on all five keys at all four boards (ACCEPT 1-3 PASS).
- verify_cross.py rerun after the addendum: VERIFY-PASS, zero fails.
- Headline: the children's profile multiset ALONE (K3, 419 classes at q=11)
  and even the children's profile SET (K4, 382 classes) determine G with
  zero mixed classes at all four boards.
- Disclosure: the node engine was extended post-main-publication with the
  K1..K5 keys; its previously published values (kM/E/F/G/H/I/J) are unchanged
  (the addendum fresh run regenerated out/node_q*.json and every old value
  matched).

## Non-claims

- Finite computation for q=5,7,9,11 only; no general-q extrapolation.
- 11x11 standard board verdict NOT consumed (all-time UNKNOWN).
