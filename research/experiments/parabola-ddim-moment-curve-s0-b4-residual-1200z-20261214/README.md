# B4 residual kit (1200z, fast lane): four-block census leftover -
# third independent verification, window extension [111,130],
# stabilization onset m=100, and 107/m reconciliation

Sibling of the 1145z kit (`parabola-ddim-moment-curve-s0-b4-residual-1145z-20261214`,
K2331 steps 1+2).  Both sessions targeted the 4-block census leftover
simultaneously (the 1330z fast-lane resume named it the top candidate).
This kit is an **independent codebase** (different scripts, different
check design) written without reference to the 1145z implementation.
It **cross-validates K2331 steps 1+2 in full** - including the step-2
death law and dichotomy - and adds three facts that the 1145z window
([111,115], 5 values) did not establish.

## What this kit claims (all COMPUTED, no universal claims)

### V1 - third independent verification of K2331 steps 1+2 (all MATCH)

Rebuilt from the pinned dependency blobs (0930z kit), with a different
code path than the 1145z verifier:

- C1 census [1,110] total = **26,954** (K2330) - MATCH
- C2 4-block dump = **12,978** (K2310/K2312) - MATCH
- C3 >=5-block residual = **8,863 / 784 / 1** - MATCH
- C4 six-family (K2314) dump coverage = **2,559** - MATCH
- C5 K2313 4-block ladder union with six families = **3,095**
  (P7 convention; K2314 T6 records 3,097 - the 2-point gap between the
  two ladder enumerations is disclosed in the K2314 README; both values
  recorded, no claim affected)
- C6 leftover = **10,419 states in 255 canonical groups** (K2314 T6) - MATCH
- DZ q=0 (K2328, proved) visible members in the dump = **2**
  ((w,p)=(1,1)@m=2, (2,1)@m=5) - MATCH with K2331's position finding
- Ray decomposition: 255 groups = **226 clean affine m-rays + 3 quasi
  rays (3 anomalous-prefix members) + 0 non-affine multi-member groups
  + 26 singletons**; ray members 10,390; sporadics 29 (m in [1,36]) -
  **identical to K2331 step 1**
- Death law (K2331 step 2 / K2330 R5): all **146 mortal rays** have even
  inc slope in {22,...,34} (22:30, 24:26, 26:28, 28:28, 30:19, 32:12,
  34:3) and observed last-member m == floor(-b/(a-20)) **146/146
  exact**; all **83 immortal rays** have even slope <= 20
  (8:1, 10:4, 12:5, 14:12, 16:15, 18:22, 20:24) - **dichotomy
  confirmed from a third independent implementation**.  All 229 slopes
  even in [8,34]; slope <= 20 iff alive through m=130.

Three independent codebases (1145z b4_build.py, 1145z b4_families.py,
this kit) now agree on the decomposition, the death law, and the
dichotomy.

### F1 - window extension [111,130] (20 values; C8 covered [111,115])

- E1 new canon grammars in the window: **0**
- E2 window members on the [1,110]-fitted affine schemas:
  **1,600/1,600 exact, 0 failures** (the 80 clean immortal rays x 20 m;
  the 3 quasi rays are verified present by grammar and per-m
  accounting, but their window members are not point-wise
  schema-checked - their anomalous prefixes block a single-affine fit)
- E2b schema degenerations (block count / gap violations): **0**
- E3 per-m leftover: **83 for all 20 window values** (sums to 1,660)

### F2 - per-m stabilization onset at m=100 (new)

Per-m leftover count is **exactly 83 for every m in [100,130]** - 31
consecutive values (84 at m=95..99; the last mortal ray dies after
m=99, max observed died_after = 99, min = 10).  This is the 4-block
counterpart of K2330's >=5-block stabilization (m >= 111); the 4-block
onset (m=100) is earlier than the >=5-block onset (m=111).

### F3 - window dump reconciliation with K2330's 107 schemas (new)

Window dump = **107 states/m** (2,140 over 20 m) = **83 leftover +
24 six-family members** (X_1, X_2, A_0-4, B_0-5, C_0-2, D_1-8, E_2;
C_0 = X_1 deduplicated).  This matches K2330's 107 4-block stable
census schemas exactly: the stable census is the 83 immortal rays plus
the 24 proven six-family states.

### F4 - immortal census details and the at-cap frontier (new)

- All 83 immortal rays carry exactly **4-piece affine schemas**.
  Attribution: 80 new + 3 k2313_only (members entirely K2313 4-block
  ladder points).
- 24 immortal rays sit at slope exactly 20 (inc = 20m + b, b < 0);
  the unique **true at-cap ray** has inc = 20m exactly:
  canon [(0,0),(0,1),(1,2),(1,3)], n = 106.
- Largest ray: canon [(0,1),(1,2)], inc = 16m, **108 members**
  (mlo=3), one of the 3 k2313_only rays - every member is a K2313
  4-block ladder point.

## Epistemic status

- Everything above is **COMPUTED** over m in [1,130] with the census
  cap 20m.  No universal theorem is claimed.
- **Immortality conjecture (target, not claimed)**: a 4-block affine
  ray with inc slope <= 20 survives for all m.  The cap half
  (slope > 20 => death at floor(-b/(a-20))+1) is structural; the open
  half is that no slope-<=20 ray ever dies - verified here only
  through m=130.  L3 family-ization of the 83 immortal rays (cf.
  K2332's universal push-chain family) is the proof route.
- 11x11 census: UNKNOWN.  verdicts not consumed; repo check.py/build.py
  not run (no repo checkout in this environment; all cross-checks are
  against published counts and pinned blobs).

## Dependencies (pinned published blobs)

From the 0930z kit `parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214`
(imported by relative path `../../<kit>/scripts`):

- `q20_extract.py` - sha256 de8329e27bb7becc823d7fd6c0371df656feb7468cf808069fee5fb20104e191 (bfs / sym_apply / canon_of)
- `family_visibility.py` - sha256 7dd6ffac4f3652a7b904537efdb371e2fd794d7523e8132371101da697704055 (ten template solvers)
- `anchor_ladders.py` - sha256 1ade95ab65e626726428efc9b4a42f2c0374099dcc416a8e6cbc1d5577b3c152 (ladder generator functions st_S/st_TL/st_TR/st_BJ/st_BJp/st_BL, inc_*, dom_* copied verbatim into scripts/b4_build.py)

Disclosure: the local development copies of q20_extract.py /
family_visibility.py differ at the byte level from the published
blobs (connector fetch strips banner lines / trailing whitespace).
Semantic equivalence is established by the C1-C6 MATCH against all
published counts.  On main, the published kit imports the pinned
blobs via the relative path above.

## Reproduction

```
cd scripts
python3 b4_build.py     # C1-C6 + digest  -> ../output/b4-digest.json, b4-build-log.json, b4-leftover.json
python3 b4_rays.py      # ray fit         -> ../output/b4-rays.json
python3 b4_extend.py    # E1-E4b window   -> ../output/b4-extend.json
```

Total runtime ~3 s.  All three scripts were run twice locally;
outputs byte-identical across runs.  `b4-leftover.json` (960 KB,
regenerable by b4_build.py) is intentionally not published; the
published outputs are b4-digest.json (4.5 KB), b4-rays.json (61 KB),
b4-extend.json (69 KB), b4-build-log.json (4.6 KB).

## Files

- scripts/b4_build.py - census/dump/coverage rebuild + C1-C6 checks
- scripts/b4_rays.py - 255-group affine ray fit, attribution, quasi/singleton split
- scripts/b4_extend.py - [111,130] window verification E1-E4b, death list
- output/b4-digest.json, b4-rays.json, b4-extend.json, b4-build-log.json
- MANIFEST-sha256
