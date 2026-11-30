# n11 k33 415121 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Tenth-host pre-declaration scratch for the k33 415121 15M
reescalation (the worklist head that the k32 415120 15M adoption
premeasure scratch selects as its successor), prepared while the
k21 adoption Part is still unpublished by its owner (single-owner
sequencing holds; NOTHING here adopts a row, consumes a verdict,
or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the
push (HEAD ee608cad = the ninth-host k32 premeasure scratch
commit; no lane commits in between; the k21 415109 15M adoption
Part is still NOT published - the research/log tree listing at
HEAD shows no k21 adoption declaration/completion entries).  The
k22 adoption Part of this lane stays gated.  This scratch extends
the pre-declaration chain (the k23..k32 reescalations and the
k24..k32 premeasure scratches of the session series).

## Environment reconstruction (all from published bytes, sha-verified)

Tenth-host environment rebuilt from published bytes: pinned inputs
sha-verified (dependency-graph 54f9c3643eeba139ea5e8d3babb1db9744d19f00f3cf024bbf192ec0d408c00b,
Board independent.py 954d3a104c1723ebb15b8c9bae63a4494f07f9eb73446a6d067c4fd6a4ba189f,
policy 78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2,
quarantine 81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9,
update8 b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719);
the k16 head cache a0aeb868... and the k17..k20 head caches
(5d4106a5... / 0efa02ca... / eb147098... / a6dfdd15...) plus the
k17..k20 increment files fetched from the published adoption kits
with the adopted LOSS rows taken verbatim from the increment
files; gate sources trio pinned at commit 154f3b7a sha-verified
(root kyouen_dfpn_root.cpp
9193f5b6065e0fbcad2ef7c65f386187701cafa1f5b718cc35a5cbb0d138f92e,
residual micro kyouen_residual_micro.hpp
5976935dcfccb9b5a26fa68f8de20868ce45363dd8c372dcd67d9b841167e7f5,
quarantine kyouen n11_s5_quarantine.hpp
2e36d69481fafcde7aede8ae4fedf3d5477f91ee9846bcd4ae2975f32a4ba1a5);
zig 0.13.0 tarball d45312e6... verified; gate built with
`zig c++ -std=c++20 -O2` (tenth-host binary 50d612e2...); the k18
CALIBRATION replayed byte-exactly in this session (raw sha256
04975a19... including wall_s 5, both passes, byte-identical to
the published k18 reescalation kit raw).

## Hand-merge calibration (sixteen steps, all byte-exact)

The hand-merge chain was rebuilt from the published k16 head
a0aeb868... plus the published k17..k20 increment rows, then the
published k21..k32 rows typed from the published logs: k17
5d4106a5 (pos 106), k18 0efa02ca (pos 109), k19 eb147098
(pos 105), k20 a6dfdd15 (pos 646), k21 30db3ff380ad095f1b15272ad3eee460b6dd9defcff809e2415eecbe14c05001
(pos 767; reproduced DIRECTLY on this host, not only
transitively), k22 f8691176 (pos 795), k23 18c12d75 (pos 1134),
k24 f2db44e2 (pos 1250), k25 887ba409 (pos 1282), k26 b5ed6863
(pos 1159), k27 7a457795 (pos 106), k28 cc2e24be (pos 106), k29
ddb09867 (pos 111), k30 2b6031d6 (pos 112), k31 6c68bb53
(pos 110), k32 27064e3a88441beaa08b5878a61486264a018236f55ab8ce121c8870c9be96b2
(pos 111) - SIXTEEN steps, every published pin reproduced
byte-exactly (the k21 step's full sha was already pinned by the
ninth-host k30 scratch; this host reproduces it independently).

## k32 premeasure baseline (same host, published-pin byte-identity)

Before generating the k33 input row, the k32 premeasurement was
re-run from a tenth-host three-region byte-clone
refresh-premeasure-k32-415120.py sha256
bc30727b48562d58275872ab7e5cc42b2c13d73ff8a1d69d8d74c0193229617b
(a three-region byte-clone of the published k22 refresh
f306885e...: docstring, CACHE path, expected cache sha; the
computation region machine-verified byte-identical by reverting
the three regions; the clone docstring is NEWLY WRITTEN for this
host, disclosed) against the reconstructed k32 SCEN 27064e3a...
3x from cold: all outputs BYTE-IDENTICAL across the three runs
AND byte-identical to the published ninth-host pins - refresh-
summary c677640a..., closure-classes adc198fa..., per-root-
coverage 2b1a0971..., probe-worklist 66062458... 3,712,291 B
(the pins.merged_cache.path field matches because this host uses
the same kit-relative CACHE path convention; full four-pin byte
identity, an improvement over the cache-path-field-differs
disclosures of earlier hosts).

## k33 input row (machine-typed, mechanically verified)

The scratch input csv
`target,0,5,1152921504606848033,65536,77,0,0,0,0,0` (sha256
9daddd8526fecb6eec40f465559df5b90de125399f1657958deef3a7a06f7b40)
was generated MECHANICALLY from the probe-worklist head row of the
k32 premeasure measurement (s5_index 415121, lo
1152921504606848033, hi 65536, legal 77, serving class 12264,
class_unknown_now 9) and verified against it with zero deviation.

## k33 15M gate + third_impl (tenth-host measurement)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four **WIN(1), nodes
  12,306,050 = 82.0% of the 15M budget**, wall_s 23/23/23/23 with
  ALL node-level fields identical across the four passes (NO
  straddling); raws c1 = c2 = c3 = c4 sha256
  299844cdd8cbe2535633a5adf7817664ae04126626f4e8388e0f13b51fde9a81
  byte-identical.
- **k33 415121 is the FIRST worklist-head WIN of the k09..k32
  chain: the twenty-four consecutive worklist-head LOSS record
  (k09..k32, with k09..k31 published and k32 pinned by the
  published k32 reescalation scratch) BREAKS at k33, and the
  WIN-specific stop condition of the chain FIRES.**  The formal
  k33 Part treatment (WIN-row semantics differ from the LOSS-row
  adoption template) belongs to the chain owner; this scratch
  claims nothing and adopts nothing.
- The published k22 reescalation kit gate_runner.sh 2f69483d...
  (sha-verified against the published kit this session) applied
  LIVE in its kit layout (scripts/ + input/ + output/raw/): both
  passes byte-identical 299844cd... (wall_s 23/23), pair fields
  `77,15000000,1,12306050` on both passes - **GATE-PASS
  `k33 GATE-PASS 77,15000000,1,12306050`** (2-pass determinism;
  the runner's published-raw pin step is not applicable to a
  not-yet-adopted row and the expected tuple was pinned to this
  session's own cold-pass SSOT, disclosed).
- third_impl.js (published canonical second implementation,
  08ea958f... sha-verified) fresh pair: **WIN(1)**, nodes
  14,705,664, expansions 8,084,650, ttOverwrites 10,511,360,
  quads 95,670, legalDerived 77 == legalIn, reason clean, wall
  41.66 / 42.05 s - pair identical on all node-level fields,
  RESULT-LEVEL AGREEMENT with the C++ gate (both implementations
  independently return WIN).  This is the first worklist-head
  row of the k09..k32 chain where the two implementations agree
  on WIN.

## VOID clause

The gate replay row is self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21..k29 adoption merged heads will be
byte-identical to the published SCEN pins and the k30/k31/k32
adoption merged heads byte-identical to the k30/k31/k32 SCEN
candidates 2b6031d6... / 6c68bb53... / 27064e3a..., and the
worklist head at the k33 selection equal to s5 415121.  If any
adoption Part produces a different merged head, or if the
worklist head at the actual k33 selection differs, this scratch
is VOID as a pre-registration and the formal k33 reescalation
must re-derive and re-run everything fresh (the gate row result
stands as an experiment fact about one s5 position either way;
the k33 input csv, the runner procedure and the raws remain
reusable).

## Semantics (no verdict consumed)

A WIN row is an experiment fact about ONE s5 position.  It is NOT
a root verdict, NOT an 11x11 outcome, and NOT an adoption.  A WIN
label IS a win-hit for its owner S4 classes in the refresh
machinery (unlike a LOSS row), so the adoption premeasure of this
row published in the same push measures the census flips it would
cause.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and all co-owners): UNKNOWN.  Nodes and wall_s
are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The gate run needs ONLY the pinned sources + zig 0.13.0 + the
  input csv; it does NOT read the merged cache.  The k33 input
  csv is regenerable mechanically from the k32 premeasure
  worklist head (reproducible byte-exactly from the published
  pins as demonstrated above).
- The same-push k33 adoption-premeasure scratch pre-measures the
  WIN-row adoption effect (SCEN 18ae9db2..., census flips
  pre-registered), and the same-push k34 reescalation scratch
  pre-measures the k33-SCEN successor head (s5 415122) at the 15M
  budget.
- Working tree /home/user/lane70/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using
  this log (hand-merge chain, clone recipe, gate sources 154f3b7a
  trio, zig d45312e6, the k22 kit gate_runner.sh 2f69483d and
  third_impl.js 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part).
