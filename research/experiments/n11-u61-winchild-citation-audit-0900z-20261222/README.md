# n11 u61 cross-band winchild-citation audit (0900z, 2026-12-22): 4 published
WIN children serve 3 new@61 classes -- 26782 / 7486 / 9435 are closable by
citation (STOP_AT_WIN terminal by citation), and 23 LOSS verdicts are banked
as pre-measured coverage

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All cited verdict rows are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. This kit
  proposes citation-closures under the same ifadopted_r6 projection
  semantics that the published bandscan already uses for 8816
  (status_r6w_projected=excluded_now via its 1500z winchild key).
- check.py / build.py not run (no repo checkout; n11-lane convention).

## What this is

The published u61 band scan (0900z kit) lists 29 new@61 classes as viable
battery targets. Its `contains_1500z_winchild_key` column tracks only
1500z-era WIN children (1 key, serving 8816). Battery-era WIN children
(published in closed battery kits since 2026-12-18) are NOT tracked by that
column. This audit cross-references all 76 cross-band dual keys (keys
serving one new@61 class + at least one earlier-band class) against
published measurement evidence on main.

## Method (machine-reproducible from this kit)

- The 76 cross-band keys are machine-extracted from the published u61
  children CSV (contains-semantics; the same filter that reproduces
  keys-31157.txt byte-exact).
- Per key: GitHub code search over the repo for the s5_index; hits filtered
  to measurement evidence (per-key raw files, kit concatenated raw files,
  costchild-verdict CSVs, session-record CSVs). Raw search path lists are
  published verbatim in input/search-results/ (7 batches, 76 keys, fetched
  2026-12-22 ~10:20-10:30Z at HEAD 374bfeeb).
- Verdict-CSV content hits are confirmed against exact fetched rows
  (input/verdict-rows-fetched.csv): this rules out substring false
  positives (287045 has a content hit in costchild-verdict-26060.csv but
  NO exact row -> UNMEASURED).
- scripts/aggregate_crossband.py rebuilds
  output/crossband-classification.csv deterministically from the inputs.

## Results

- 76 cross-band keys: **27 RAW_PUBLISHED** (published measurement with
  raws: 24 exact verdict rows from closed kits + 3 raws-read entries from
  in-flight kits 6475/3717 whose verdict CSVs are pending), **1
  SESSION_RECORD_ONLY** (313367: 1500z 8816 session-record, raws lost; the
  8825 battery ck1 provides the pending re-measurement -- fresh cold-start
  gate pp1 node-exact 2,870,440 = the session-recorded count, LOSS(2)
  two-impl), **48 UNMEASURED**.
- **4 WIN(1) keys** (all two-impl, fresh-cold, node-exact passes,
  pair-identical thirds, @15M, published in closed kits):
  - **826480** (serves 26516 + **26782**): gate 4/4 WIN 10,217,969; third
    A/B WIN 12,108,319/6,309,465. Source: n11-26516-battery-0750z-20261222
    (its closure claim records it as the battery's second WIN, "double WIN
    terminal"; described single-service there because the u60 extraction
    did not include 26782).
  - **831029** (serves 26776 + **26782**): gate WIN 6,363,805; third A/B
    WIN 7,487,661/3,973,418. Source:
    n11-25487-26776-battery-2010z-20261218.
  - **162791** (serves 4364 + **7486**): gate 4/4 WIN 6,706,708; third A/B
    WIN 7,857,520/4,138,042. Source: n11-4364-battery-0345z-20261221.
  - **323727** (serves 9435 + 12914): gate WIN 11,773,183; third A/B WIN
    13,974,726/7,735,886. Source: n11-12914-battery-0300z-20261219.
- **Proposal (adoption-pending, chain owner adjudicates):** under the
  lane's STOP_AT_WIN closure convention, a published WIN child closes every
  class it serves. Therefore:
  - **26782** is closable by citation with TWO independent WIN children
    (826480 from the 26516 kit + 831029 from the 25487/26776 kit,
    cross-battery, different hosts/sessions) -- the same double-WIN
    terminal pattern as the 26516 and 11172 closures.
  - **7486** is closable by citation (162791).
  - **9435** is closable by citation (323727).
  - Under the bandscan's own r6w projection semantics (8816 precedent:
    contains_1500z_winchild_key=1 -> status_r6w_projected=excluded_now),
    these 3 classes would move from "unknown" to "excluded_now": the u61
    band's projected open class count drops by 3 (29 -> 26), with **zero
    new computation**.
- **23 LOSS(2) verdicts banked** as pre-measured coverage: any future
  battery over the affected new@61 classes can cite these published
  measurements instead of re-measuring (per-key cost 12-50 min each):
  26782: 816236/800296 (+2 WIN); 9435: 199145; 28750: 855096; 29004:
  840450/858742; 9809: 339125/132559; 6860: 132567/240092; 17044:
  562301/562273; 6961: 245113; 3822: 137746; 7486: 250245; 9176: 295056;
  4596: 143407; 23763: 716705/739699; 9710: 334586; 3610: 127134; 34337:
  955911/958493.
- **Structural gap recorded:** the bandscan's winchild column is
  1500z-era only. Recommendation: the extraction should consume a
  published-winchild registry built from ALL costchild-verdict CSV rows
  with verdict=1 on main (a ~40-kit sweep), so that citation-closable
  classes are excluded from viable ranking before batteries are staged.
  The 8825 battery (in flight) is unaffected: none of its 61 keys is a
  published WIN child (verified: 0 winchild key).

## Files

- input/crossband76.json -- 76 cross-band dual keys (kid, priority, new61
  classes, partner classes, legal, key).
- input/search-results/audit-batch-{1..7}.json -- raw code-search path
  lists (verbatim, including non-measurement hits, truncated to 12 paths
  per key by the collector).
- input/verdict-rows-fetched.csv -- exact verdict rows fetched from partner
  kits + 3 raws-read entries (in-flight kits).
- scripts/aggregate_crossband.py -- deterministic aggregation.
- output/crossband-classification.csv -- 76 rows: kid, new61, partners,
  legal, classification, verdict, evidence paths.
- output/raw-rows-win.txt -- verbatim gate/third raw rows backing the 4
  WIN keys, with source paths.

## Session log

research/log/2026-12-22-u61-winchild-citation-audit-0900z.md (closure-time
updates).
Claim: research/claims/2026-12-22-0900z-u61-winchild-citation-audit-claim.md.
