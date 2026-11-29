# ag2q-oddchar-conic-section-dichotomy-20261129 (K1422, fast lane)

**Result (one line).** For every odd q ≥ 5, a size-q cap of AG(2,q) is complete
if and only if u = 1, in which case it is exactly a parabola-type conic section;
together with closed-form counts
#conics = q²(q−1)(q²+q+1), per section type
[q³(q−1)²/2, (q+1)q²(q−1), (q+1)q³(q−1)/2],
#size-q caps = (q+1)q²(q−1)(q²−q+2)/2 and
#complete size-q caps = q²(q²−1), all proven and machine-confirmed at
q ∈ {3,5,7} (exhaustive at q=5 over all 53,130 five-subsets and at q=7 over
all 51,744 size-7 caps). Full proofs: PROOF.md.

## Theorems (tagged [PROOF] unless noted)

- Lemma 1: no (q+2)-arc for q odd (elementary tangent-count + parity).
- Lemma 2: from X ∉ C, exactly 0 or 2 tangents (q odd).
- Theorem 2: size-q caps have u ≤ 1 (else a (q+2)-arc).
- Theorem 3: u = 1 ⟹ S ∪ {∞d} is a conic (cites Segre's oval theorem), i.e.
  S is a parabola-type section.
- Theorem 4: for S = C ∩ AG with t = |C ∩ ℓ_∞|: |S| = q+1−t, u(S) = t, and
  completeness for q ≥ 2t+2; boundaries q = 2t+1 (t=1,q=3 and t=2,q=5) are
  machine-verified incomplete. Key bound: an adjoinable affine point forces
  q ≤ 2t+1.
- Theorem 5 (main): q odd ≥ 5, size-q cap: complete ⟺ u = 1 (⟹ via Segre's
  q-arc-in-conic theorem [CITED]). Fully closes the odd-q counterpart of
  K1421 (even q), where complete ⟺ u=2 is still open below q = 16.
- Counts (orbit/normal-form + injectivity via 5-point conic uniqueness):
  see PROOF.md "Counting". q=3 exceptional (all 72 size-3 caps u=1 incomplete;
  54 complete size-4 caps = external sections, u=0), matching perT[0]=54.

## Standard board status

The standard 11×11 empty board and all standard positions remain UNKNOWN;
this kit consumes no verdicts and makes no game claims about them. Note
however that 11×11 IS the q=11 odd case, so these theorems apply directly to
its geometry (e.g. size-11 caps have u ≤ 1; #size-11 caps = 813,120; #complete
= 14,520): recorded as a possible pruning-lemma source for the long lane,
unused here.

## Calibration vs. prior kits (non-duplication)

- K1421 (even q, u ∈ {0,2}): complementary parity; no overlap in claims.
- K1418: minimal complete cap size 6 in AG(2,7) = secant section size q−1 ✓.
- K1419: odd-q all-direction complete caps exist at sizes q and q+1 here, so
  the odd-q all-direction bound aligns at ≤ q+1.

## Files

- `scripts/gfodd.js` — main implementation (deterministic; DFS enumeration at
  q=7, conic census by exhaustive quadratic-form scan, section witnesses,
  MCMC sampler). Node, no dependencies.
- `scripts/verify_odd.py` — fully independent verifier (stages
  s1/s2/s3/all): own field arithmetic, conics rebuilt by 5-point linear solve.
  33 checks total, prints ALL: PASS (33 checks) on success.
- `scripts/fresh_run.sh` — wipes out/, reruns everything, verifies; prints
  FRESH-RUN-OK on success.
- `PROOF.md` — all proofs, tags, disclosures.
- `DECLARATION.md` — pre-registered predictions (hash-pinned).
- `out/` — all outputs: exh3.json, exh5.json, dfs7.json, dfs7_caps.txt
  (all 51,744 caps, one per line, space-separated point ids),
  conics_q{3,5,7}.json, sections_q{3,5,7,9,11,13,25}.json, samples ×4,
  DECLARATION.md, MANIFEST-sha256.txt.

## Key numbers (pre-registered in DECLARATION.md)

exh3: 72 size-3 caps, joint {"1,0":72}; size-4: 54 complete, all u=0.
exh5: caps 6,600, joint {"0,0":6000,"1,1":600}; PG(2,5) conics 3,100,
perT [1000,600,1500]; 6-arcs 3,100/3,100 conics; 5-arcs 18,600/18,600 in a conic.
dfs7: 51,744 caps, joint {"0,0":49392,"1,1":2352}, all in a conic,
perT [6174,2352,8232], nConics 16,758.
Sections: tangent (size q, u=1, D=q, complete iff q≥5), external (size q+1,
u=0, D=q+1, complete), secant (size q−1, u=2 [u=3 at q=3], D=q−1, complete iff
q≥7).
Identities (q=3,5,7): sumT = (q+1)·nConics·(q+1)/N, perT[2] =
C(q+1,2)·nConics·C(q+1,2)/C(N,2), both exact.

## Reproduce

```
bash scripts/fresh_run.sh   # expects FRESH-RUN-OK and ALL: PASS (33 checks)
```

## Status / claims discipline

[PROOF] theorems hold for the stated parameter ranges (q odd; completeness
boundary cases machine-only as tagged). [MACHINE] claims only for the listed
q. Development-time bug disclosures and literature-pointer disclosures are in
PROOF.md.
