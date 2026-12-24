# oddq-q83-stack4-1630z-20261224: GF4Lite4 (26-bit pack + singleton) stack and the q=83 full re-extraction

1630z fastlane (continued session). The 1630z first half extracted
q=83 with a stack4 that was lost to the ~17:18Z sandbox reset before
publication; this kit is the **rebuild and re-verification of that
stack** (minimal-patch route recommended in the 1630z lessons:
fast3 unchanged + GF4 singleton + log/alog 26-bit pack) and the
**q=83 full re-extraction** that re-determines the geometry-dependent
values (dim ker B, det E / det C, SNF(C) / SNF(M'), E3K kernel
structure) recorded in knowledge/kyouen-research.

## 1. Stack (gf4_lite4 + extract_q83)

The 0400z pipeline constructs GF4(q) **twice** (cprime_data.extract's
F0 and oddq_norm_model.build's F). At q=83 (n = 47,458,321) the two
GF4Lite3 log/alog table sets cost 2 x 380 MB, which OOMs the
~1040 MB memcg together with the fast3 geometry. GF4Lite4 applies:

  - **26-bit packed log/alog** (3.25 B/entry, valid for q <= 89 since
    n-1 < 2^26): tables are built by the unchanged GF4Lite2/3 walk as
    array('i'), then packed in place and the arrays freed. Transient
    peak 380+309 = 690 MB during conversion only (before geometry).
    Steady state 309 MB instead of 380 MB per table set.
  - **per-q singleton** (`GF4Lite4._instances`): F0 IS F, saving a
    full second copy (~309 MB packed). GF4Lite4 remains a class, so
    the oddq_census_q19.apply_patch class-level `_pow` patch works
    unchanged.
  - log[0] = -1 is stored as the 26-bit all-ones pattern and is never
    read (all access paths guard a == 0; audited in the 1630z session
    and re-audited by V1 which compares index 0 explicitly).

fast3 geometry and the lowmem structure are UNCHANGED from the
published 1550z / 0830z kits (see MANIFEST-dependencies.txt).

## 2. Verification (verify_stack4.py, ALL PASS)

  - **V1_field_lite4** (q = 7, 11, 13, 19): packed log/alog
    element-wise identical to GF4Lite3 over the FULL range (index 0
    of log: lite3 -1 vs lite4 2^26-1, the audited sentinel); gen/f
    identical; lazy frob1/frob2 element-wise identical over the full
    range; mul/inv/_pow identical on a 200-sample random test;
    singleton identity GF4Lite4(q) is GF4Lite4(q).
  - **V2_geometry_lite4** (q = 7, 11, 13): build_geometry_fast3 over
    the lite4 singleton field deep-equals the lite3 build
    (point_list, point_reps, point_orbit, sig_point, line_list in the
    same order, point_lines, line_orbit, sig_line), and the singleton
    really engages (G['M']['F'] is the cached instance).
  - **V3_pipeline_extract** (q = 11, 13, 19): full extract
    (cprime_data.extract + cprime_core.analyze) in subprocesses with
    the PUBLISHED lite3/fast3 stack (extract_q71.py, itself verified
    against the 0830z stack by verify_stack3.py) vs the new
    lite4/fast3 stack (extract_q83.py): cprime_data_q{q}.json
    deep-equal except the 'time' key, cprime_core_q{q}.json except
    extract_time_s / peak_rss_mb. All 6 output JSONs are saved as
    outputs/v3_{old,new}_cprime_{data,core}_q{11,13,19}.json.

Result: outputs/verify_stack4.json = {"V1_singleton_identity": true,
"V1_field_lite4": true, "V2_geometry_lite4": true,
"V3_pipeline_extract": true} - ALL PASS.

## 3. q=83 extraction (extract_q83.py 83)

Reproduction (from a working root with scripts/ and outputs/):

    setsid nohup python3 scripts/extract_q83.py 83 \
        > outputs/q83_extract.log 2>&1 &

Outputs: outputs/cprime_data_q83.json, outputs/cprime_core_q83.json
(0400z format), outputs/q83_extract.log (RSS monitor log).

## 4. Post-analysis (analyze_q83_post.py)

  1. tP/d cross-check vs the published K3204 follow-up light path
     (cprime_data_q83_light.json, geometry-free GF(q^4) arithmetic):
     d and every pair's (i2, tP, epsP) must agree.
  2. det E / det C exact + factorization; corank of C mod every prime
     factor (incl. 2) -> SNF(C) by the suffix (corank-profile)
     argument: "p | d_i" is a suffix property of the invariant factor
     chain, so corank mod p = 2 for every p | det C forces the last
     two factors to carry every prime factor, and |det C| = rad^2
     pins them both to rad.
  3. M' = [m_1; (m_i - m_1)/2]: det, corank mod 2/251/4283 ->
     SNF(M') by the same argument; e2 = [v2 of the last two].
  4. kernel/atom structure (dim 2 -> k = 1): minimal supports, atoms,
     zero-sums, sector typing (E3K-S (1)(2)), s action, and the
     ATOM-ORBIT cross-check of the atoms against the M=6 blocks
     computed from (d, ncls).
  5. SECTOR-IND (K3201): SI0 (1_M in ker2 B), SI1b (mod-4 M-row sums).
  6. TAU-SPLIT (K3202) / GF(2) functionals P1-P3: g(S), g(M), Delta,
     f(S), f(M).

Output: outputs/q83_post.json.

## 5. Expected values (1630z records, re-determined here)

dim ker B(E_83) = 2 (5th shadow exception, shadow set
{11,17,41,59,83}; 83 = 11 mod 24 = first positive mod-24 forward
prediction), h = 42, d = 59, det E = 2^43 * 1075033^2,
det C = 2150066^2 = (2*251*4283)^2 (perfect square, CR3 nontrivial
return 2 = 2), SNF(C) = [1^39, 2150066, 2150066],
SNF(M') = [1^40, 2150066, 2150066], e2 = [1,1], E3K k=1 (atoms =
M=6 blocks [M,S,M], s identity), SECTOR-IND 9/9, TAU-SPLIT 9/9.
The pipeline is deterministic: any deviation is a stack bug.

## 6. Dependencies

Not included; byte-identical copies exist in the published kits
(sha256 in MANIFEST-dependencies.txt): 0400z core kit
(oddq_norm_model, oddq_norm_model_fast, oddq_census_q19, cprime_data,
cprime_core, cprime_gram, cprime_shadow_kernel, cprime_full,
cprime_snf_core), 0830z neginv kit (gf4_lite2, oddq_census_lowmem),
1550z sectors kit (gf4_lite3, build_geometry_fast3, extract_q71).
