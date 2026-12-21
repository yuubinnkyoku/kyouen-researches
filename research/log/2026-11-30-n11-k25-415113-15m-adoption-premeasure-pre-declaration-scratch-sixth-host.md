# n11 k25 415113 15M adoption-premeasure PRE-DECLARATION SCRATCH (2026-11-30)

Sixth-host pre-declaration scratch for the k25 415113 15M canonical
LOSS-row ADOPTION PREMEASURE, prepared while the k21 adoption Part is
still unpublished by its owner (single-owner sequencing holds: the k22
adoption Part belongs to this lane and remains gated on the owner's
k21 adoption Part; NOTHING here adopts a row, consumes a verdict, or
claims a board outcome).  This scratch extends the published k24
premeasure scratch 40fd6451 and the k25 reescalation scratch 9d7b9b1a
with: (a) a TEN-step hand-merge calibration (all byte-exact, including
the k24 SCEN pin), (b) a sixth-host reproduction of the unpublished
fifth-host k24 premeasure (all four pins), (c) the FULL k25
adoption-premeasure measurement (three-region clone of the published
k22 refresh, three byte-identical runs), and (d) the pre-registered
k25 deltas, plus the k26 415114 15M reescalation pre-declaration
scratch published separately in the same session.

## Situation at HEAD

Latest main re-fetched before this scratch and again before the push
(HEAD f3c034ef, no new commits in between; the k21 415109 15M
adoption Part (declaration -> kit -> completion log) is still NOT
published by the k21 premeasure owner).  The k22..k25 adoption Parts
are all pending in sequence.  This scratch therefore only
PRE-MEASURES the next-next worklist head k25 as a pre-validated
candidate.

## Environment reconstruction (all from published bytes, sha-verified)

- Pinned scripts fetched and sha256-verified: k22 refresh f306885e...,
  k20 measurer e4a38925..., k22 kit gate_runner.sh 2f69483d...,
  third_impl.js 08ea958f..., gate sources trio pinned at commit
  154f3b7a (root kyouen_dfpn_root.cpp 9193f5b6..., micro
  kyouen_residual_micro.hpp 5976935d..., quarantine
  n11_s5_quarantine.hpp 2e36d694...; all five exact).
- Pinned refresh inputs fetched and sha-verified: dependency-graph
  54f9c364..., update8 b658290a..., Board independent.py
  954d3a10..., evidence policy 78655e94..., quarantine
  81d23160... (all five exact).
- Published head caches fetched from the adoption kits and
  sha-verified: k16 a0aeb868 (6,924), k17 5d4106a5 (6,925), k18
  0efa02ca (6,926), k19 eb147098 (6,927), k20 a6dfdd15 (6,928);
  published increments k17..k20 sha-verified (73135c8c / 4a09696a /
  322ca729 / 3a29d80e).
- zig 0.13.0 tarball d45312e6... verified; gate built with
  `zig c++ -std=c++20 -O2`; host binary sha256
  ee968589a41f560668163af85ae00bb2054c67b37dd929047ab5a0434db25275
  (fresh host, new binary sha as expected).
- k18 CALIBRATION: the published k18 input csv (40a6aa78..., key
  1152921504606848033:268435456, legal 88) replayed at the 15M
  budget reproduces the published k18 raw BYTE-EXACTLY, sha256
  04975a19ee7eca543a90d9f24e384f44cf2325e9ed48b3d0fbccd39581a98e12
  INCLUDING the wall_s 5 bookkeeping field.

## Hand-merge calibration (ten steps, all byte-exact)

The sorted-insert hand-merge procedure reproduces LIVE on this host,
byte-exactly, ALL TEN consecutive steps: k16+k17row -> 5d4106a5,
k17+k18row -> 0efa02ca, k18+k19row -> eb147098, k19+k20row ->
a6dfdd15 (all four DIFFED against the published head-of-record files,
byte-identical), k20+k21row -> 30db3ff3 (k21 SCEN pin, insert row-pos
0-based 767), k21SCEN+k22row -> f8691176 (k22 SCEN pin, 0-based 795),
k22SCEN+k23row -> 18c12d75 (k23 SCEN pin, 0-based 1134), k23SCEN +
the measured k24 LOSS row `s5verdict,1153062242095203361,0,5,2,5503236`
-> k24 SCEN pin f2db44e2 (0-based 1250; all matching the published
scratch 40fd6451), and the NEW step: k24SCEN + the measured k25 LOSS
row `s5verdict,1153202979583558689,0,5,2,2306195` (pinned by the
published k25 reescalation scratch 9d7b9b1a) gives the **k25 SCEN
candidate
887ba4098092130634a42ef4c715bbfd4f507f4187156b715a1a9463616eb197
(6,933 rows WIN 234 / LOSS 6,699, insert row-pos 0-based 1282)**.

## k24 premeasure reproduction (sixth host)

- k24 premeasure reconstruction: a fresh three-region clone of the
  published k22 refresh f306885e (docstring, CACHE path ->
  n11-k24-415112-15m-adoption-premeasure-20261129/scen/...,
  expected cache sha -> f2db44e2...; computation region
  machine-verified byte-identical by reverting the three regions;
  script sha256 227a6e17930fa1440315b1f7e4f27e5729c4a4103fa22a1b85d452c00433c242
  on this host - NOT byte-identical to the unpublished fifth-host
  clone b55b29d5 because the docstring text is newly written,
  DISCLOSED; the CACHE path string follows the k22 naming template
  and is CONFIRMED by the byte-identical summary pin) run 3x against
  the reconstructed k24 SCEN: all three runs BYTE-IDENTICAL and
  reproduce ALL FOUR published k24 premeasure pins: summary
  7f243a5a..., closure-classes d72365a9..., per-root-coverage
  058be780..., probe-worklist d1e1c6b0... (3,712,801 B).  Sixth
  independent host confirmation of the k24 premeasure.

## k25 premeasure clone (three regions, pre-registered measurements)

- Clone refresh-premeasure-k25-415113.py (sha256
  114336968cab45195eac375bb93c6fc5ff01fe94ff1f86dac6e0e9d02e6d7ee1)
  = machine byte-clone of the published k22 refresh f306885e
  differing in EXACTLY the three regions (docstring, CACHE path ->
  n11-k25-415113-15m-adoption-premeasure-20261129/scen/...,
  expected cache sha -> 887ba409...); the computation region is
  byte-identical (machine-verified by reverting the three regions and
  comparing bytes).  Run 3x against the k25 SCEN candidate: all three
  runs BYTE-IDENTICAL:
  summary 1106aa0902ca9c30f028a4a21c8cf19c5008ff6b5f64354e246e42bd646a2cf5,
  closure-classes ef8187567e75f314ee0bf98a332bf033753e54824b706837a9582ac891303e3b,
  per-root-coverage 4c19f7bd8d229e1ff506cae062c9757131a1673a03de1887f18ace238b8cfd10,
  probe-worklist 802e45f6c58e6924cfede4ba3f47eb92bccf287311e3c6965802c473e6618e60
  (3,712,694 B; size-policy non-public, regenerable).
- MEASURED k25 premeasure deltas (pre-registration for the later k25
  adoption premeasure/reaudit, all measured at the k25 SCEN candidate
  against the sixth-host k24 premeasure baseline):
  - census: ZERO flips (unknown 34,334 / excluded_now 186 / free_now
    39 / excluded 390 identical on both sides; recounted
    independently from graph + update8 + both caches with the k20
    measurer definition).
  - ladder: 796 rows STAY, membership churn ZERO, but TWO cells churn
    (the second two-cell step of the chain after k22): the serving
    class 12264 rank 1 unknown_now 17 -> 16 via its OWN row, AND
    **12301 96 -> 95 with rank 438 -> 427 - the SECOND tie-crossing
    rank churn of the chain (after k22's 12290), 11 intermediate rows
    shift rank+1 (98, 20440, 1158, 12290, 34316, 13392, 2477,
    16881, 14812, 7577, 9317)**.
  - **MEASURED owner union of s5 415113 = [12264, 12301, 12302,
    14801]** - all four are immediate direct-superset owner
    descendants of the adopted row (the k20..k24 pattern); co-owners
    12302 and 14801 are OFF-LADDER, while **12301 is ON-LADDER (the
    adopted row serves TWO ladder classes, the k22 precedent)**.
    Method: graph s4_cost membership of the adopted s5 index,
    calibrated by reproducing the published k20 union [12264, 12284,
    12285, 33304], k21 union [12264, 12288, 12289, 30683], k22 union
    [12264, 12290, 12291, 29734], k23 union [12264, 12293, 12294,
    27518] AND k24 union [12264, 12299, 12300, 17169] exactly,
    together with all their published dual frames (20 cost + 20
    direct frame pairs, every published number reproduced).
  - dual frame (is_direct = mask-contained, cbits+1 stones, the
    published k20 measurer e4a38925 definition): cost frames 12264
    17 -> 16, 12301 96 -> 95, 12302 104 -> 103, 14801 101 -> 100;
    direct frames 12264 17 -> 16, 12301 37 -> 36, 12302 61 -> 60,
    14801 70 -> 69.  ALL FOUR owners are immediate direct-superset
    descendants, so ALL FOUR direct frames drop (the k20 pattern).
  - update8 resolved 318 -> 319 (remaining_now 31,321 unchanged,
    groups_free_now 131 unchanged, win_hit_groups 40 unchanged with
    the identical group list).
  - **joint greedy 43,163 -> 43,217 (+54) - the FIRST non-zero
    joint-greedy change of the chain after NINE consecutive
    zero-change steps (unique_groups 2,115 unchanged)**.  MEASURED
    fact about the greedy mechanism at this SCEN: the greedy choice
    cascade over the shrunken 12301/12264 unknown_now sets is not
    monotone; no causal interpretation beyond the measurement is
    asserted here.  To be confirmed fail-closed at the later reaudit.
  - root 5 single reroute 2,849 -> 2,848 (the ONLY per-root greedy
    churn; free_thirds_now churn ZERO on all 20 roots).
  - group_best_options_nonfree 2,076 unchanged.
  - worklist 64,221 -> 64,219 (**-2: the adopted row 415113 is listed
    TWICE in the baseline probe-worklist, probe_order 1 serving 12264
    (unknown 17) AND probe_order 27511 serving 12301 (unknown 96), so
    BOTH entries are consumed - the second double-serving worklist
    step of the chain after k22**): new head **k26 = s5 415114, key
    1152956688978936865:0, legal 85, serving class 12264
    unknown_now 16**; second s5 415115 key
    1152921504606848033:64 legal 77; third s5 415116 key
    1152921504606848033:8 legal 91.
  - inputs 6,932 -> 6,933; cache_rows_in_universe 1,088 -> 1,089;
    known_universe_indices 1,111 -> 1,112.

## VOID clause

The gate replay rows are self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21 adoption merged head will be byte-identical
to 30db3ff3..., the k22 adoption merged head byte-identical to
f8691176..., the k23 adoption merged head byte-identical to
18c12d75..., the k24 adoption merged head byte-identical to
f2db44e2..., and the worklist head at the k25 selection equal to s5
415113.  If any adoption Part produces a different merged head, or
if the worklist head at the actual k25 selection differs, this
scratch is VOID as a pre-registration and the formal k25
reescalation and premeasure must re-derive and re-run everything
fresh (the gate row result stands as an experiment fact about one s5
position either way; the hand-merge, clone-construction and
measurement procedures remain reusable).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT a
verdict for the serving class 12264, NOT a win-hit, NOT a coverage
event, and NOT an adoption.  Nothing was adopted in this scratch and
no canonical adoption effect is asserted; the deltas above are
MEASUREMENTS of the premeasure mechanism at the SCEN candidate,
pre-registered for the later fail-closed reaudit.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (12264, 12301, 12302, 14801 and all co-owners): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The premeasure clone needs ONLY the five pinned refresh inputs +
  the k25 SCEN (= the published k20 head of record a6dfdd15... + the
  k21/k22/k23/k24/k25 verdict rows, hand-merge calibrated as above;
  the k25 row is pinned by the published k25 reescalation scratch
  9d7b9b1a).
- Dev bug disclosed: the first clone run failed with FileNotFoundError
  because the reaudit/output directory did not exist (the script does
  not mkdir); recreated and rerun, no computational impact.
- Working tree /home/user/lane66/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log plus scratches 40fd6451 and 9d7b9b1a (gate sources 154f3b7a
  trio, zig d45312e6, the k16..k20 head caches and k17..k20
  increments from the adoption kits, the k21..k25 verdict rows, the
  k22 refresh script f306885e, the five pinned refresh inputs, the
  k20 measurer e4a38925 for the dual-frame definition).
- Re-fetch latest main before any further step (hourly parallel
  runs; the fast lane is actively pushing K-items and this lane's
  k22 adoption Part is gated on the owner's k21 adoption Part).
