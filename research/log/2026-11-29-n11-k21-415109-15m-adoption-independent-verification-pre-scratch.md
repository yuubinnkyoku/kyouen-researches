# 2026-11-29 n11 k21 415109 15M adoption INDEPENDENT-VERIFICATION PRE-SCRATCH preparation

Single-owner lane note.  The k21 415109 15M canonical LOSS-row
adoption Part (declaration -> kit -> completion log) belongs to the
k21 premeasure owner (751f6449 lineage).  At the latest main re-fetch
of this session (HEAD 92429542, 2026-11-29T20:22Z) the k21 adoption
Part is NOT yet published, so this lane pushed nothing to the
adoption Part and instead completed the full independent-verification
pre-scratch for it on a fresh host, so that the owner's kit can be
dual-construction cross-checked immediately when it lands.
NOTHING is adopted here; no verdict is consumed; the standing anchor
remains the k21 premeasure SCEN candidate head of record 30db3ff3...
(6,929 rows WIN 234 / LOSS 6,695).  If the owner's published merged
head differs from 30db3ff3... for any reason, this scratch is void
and must be redone.

## Fresh-host environment reconstruction (all from published bytes)

- Gate sources pinned and sha-verified at commit 154f3b7a
  (kyouen_dfpn_root.cpp 9193f5b6..., kyouen_residual_micro.hpp
  5976935d..., n11_s5_quarantine.hpp 2e36d694...), built with
  zig 0.13.0 (tarball d45312e6... verified) via `zig c++ -std=c++20
  -O2`; host binary 7c626fec... (host-dependent bookkeeping).
- Calibration: the published k18 15M raw 04975a19... is reproduced
  BYTE-EXACT including wall_s 5 on both passes (published k18 kit
  input, budget 15M, replay row 88,15000000,2,2794769).
- Pinned inputs sha-verified: evidence policy 78655e94...,
  quarantine 81d23160....  The k21 reescalation kit
  n11-twentysixth-remainder-k21-415109-15m-reescalation-20261129
  fetched at pin ad0ec85e, MANIFEST sha256sum -c ALL OK (17 files).
- k20 head of record a6dfdd15... fetched from the published k20
  adoption kit (290,436 B) and sha-verified.

## Pre-verification kit scratch (UNPUBLISHED, reusable next run)

- Maker make_adoption_k21_415109.py (sha 566baaa3...), a machine
  adaptation of the published k20 maker (kit 6eab67e0, maker sha
  02de81fc...): computation regions structurally byte-identical to
  the k20 template with k21 constants only (BASE a6dfdd15 6,928
  rows WIN 234 / LOSS 6,694, OUT 6,929/234/6,695, ROWS k21
  1152921538966586401:0 res 2 nodes 3,618,190 legal 85, EXPECT_QUAD
  85,15000000,2,3618190, gate/scratch-disclosed raws 6a81cec4,
  third fresh pair 421ecaa9/c5b46a26, third scratch pair
  c5b46a26/fb4c96eb, third 4,189,312/2,321,692/380,667/95,670,
  batch-summary pins s5_index 415109 / head basis a6dfdd15 /
  declaration 02812027, G2c STRICT byte-identity version (the k21
  kit-disclosed pair is byte-identical to the fresh formal pair,
  no wall_s straddling in this Part), and the hand-merge
  calibration lists extended with the k19+k20 -> a6dfdd15 and
  k20+k21 -> 30db3ff3 steps.
- MAKER-PASS x2 on independent fresh trees: increment 5fcd4ccd...
  (exactly 1 data row s5verdict,1152921538966586401,0,5,2,3618190),
  merged 30db3ff3... = the published k21 premeasure SCEN pin
  BYTE-IDENTICAL, merge-audits run1/2/3
  9b5178fd.../6e4f392c.../e1a3bc47..., adoption-manifest
  713a68d3...; kitout byte-identical across both maker runs.
  The maker's live G1 gate re-run (gate_runner.sh, 2 cold passes)
  reproduced GATE-PASS 85,15000000,2,3618190; the live pair raws
  are byte-identical to each other (sha 487e859a..., wall_s 7/7 on
  this host, wall_s excluded by design; node fields exact against
  the published raw 6a81cec4...).
- third_impl.js 08ea958f (republished in the k21 kit scripts/)
  re-run fresh x2 on this host: ALL node-level fields reproduce
  exactly (LOSS(2) nodes 4,189,312 / expansions 2,321,692 /
  ttOverwrites 380,667 / quads 95,670 / clean / legalDerived 85 ==
  legalIn); wall_s 12.51/13.15 bookkeeping only.
- Battery battery_k21_415109.py (sha 2580b266...), machine
  adaptation of the published k20 battery: N1-N3 + T1-T6 ALL
  FAIL-CLOSED (10/10) and the clean control PASS with kitout
  byte-identical to the canonical kitout.  Three adaptation bugs
  were caught by the battery itself and fixed before this record
  (disclosed): (a) T4's synthetic quarantine entry initially kept
  the k20 key [1152921513196782625, 0] so the maker did NOT
  fail-close - replaced with the k21 key
  [1152921538966586401, 0]; (b) T5's batch-summary patch numbers
  initially used the k20 head-basis values (6927/6693) instead of
  the k21 kit's actual head basis (6928/6694 -> synthetic
  6929/6695); (c) HOST LAYOUT: run_maker passes GATE_BIN as
  d/"gate_bin", so the worktree gate binary must be a FILE named
  gate_bin (not a directory gate_bin/gate) or every G1-reaching
  case fails GATE-CRASH "Is a directory".
- Calibration-list wording disclosure: the maker header/audit
  calibration entries for the k10..k18+k19 steps are inherited
  template wording; on THIS host the live re-verifications actually
  performed are the k18 gate calibration (byte-exact raw), the
  pinned k20 head fetch + sha verification, and the k20+k21
  hand-merge -> 30db3ff3 (byte-exact).  Earlier chain steps are
  inherited from the published calibration lineage, not re-run
  here.

## Resume (next run: re-fetch latest main FIRST)

- If the k21 adoption Part is published and its merged head is
  30db3ff3..., this lane does NOT duplicate the owner's Part; it
  immediately runs the owner's published maker fresh x2 and the
  owner's battery fresh (chunked), cross-checks the owner kitout
  against this scratch's kitout (dual construction), and publishes
  the independent-verification log (k16 cbff0ba4 / k17 d8397d1e /
  k18 3df5a9f2 precedent).  If any owner pin differs from the
  premeasure 751f6449 values, treat it as a new fact, not as drift.
- If a parallel session has already published the k21 adoption
  independent verification (declaration-style first-line prefix
  check, not contains), fall back to verifying THAT verification.
- After the k21 adoption Part + its reaudit, the k22 adoption Part
  belongs to this lane (premeasure adb40c36, pre-declaration
  scratch log 41f4ccdc with maker fd69bf51 / battery 3af3fd96 /
  reaudit clone 231ec53d ready).
- The standard 11x11 empty board, all 19 central-reply roots, the
  two-stone root {60,27}, its remaining third moves {100,108}, S2
  and every closure class (12264, 12288, 12289, 30683 included)
  remain UNKNOWN at all times; verdicts are not consumed; nodes/
  wall_s are bookkeeping.
