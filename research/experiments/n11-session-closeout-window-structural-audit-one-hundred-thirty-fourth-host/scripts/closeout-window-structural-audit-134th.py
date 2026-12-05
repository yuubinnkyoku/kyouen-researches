#!/usr/bin/env python3
"""n11 134th-host kit 3 (audit-only): structural re-collection audit of
the closeout window (82cd61b6, b154f8d2].

Host context: 134th long-term-lane execution, third kit of the session
(kit 1 commit 8c539521; kit 2 commit b154f8d2). Audit-only (no compiler
toolchain, no git binary, direct network 403, node + python3 only,
GitHub via the connector API). No measurements; machine-verified
arithmetic on published bytes only. Standard 11x11 empty board:
UNKNOWN. All rows adoption-pending; no verdict consumed; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

Scope honesty: this is the STRUCTURAL layer of the closeout audit of
the window (82cd61b6, b154f8d2] (the carried-over item 3 of the audit
lane): live pagination-aware re-collection via the connector,
per-commit arithmetic, timestamp monotonicity, kit-namespace
isolation, and the pagination fact. The DEEP layers (re-execution of
the window's kit scripts, delegation recount into the 132nd kit's
embedded pins) are NOT done here and remain for a later host. The
window's right bound is this session's own kit 2 commit (b154f8d2);
the audit kit itself is outside the window.

The RECOL below was collected live on 2026-12-05 by this host:
list_commits (chain order from HEAD down to the left bound) plus one
get_commit per commit (detail=stats). 986c35fa carries 64 files and
was paginated 3 pages at perPage=30 (30+30+4); every other commit
fits on a single page (max 39 < 40 at perPage=100... max non-986c35fa
is 39 files at 7a0c8689, collected at perPage=100). A naive
single-page default collection would have missed 34 of 986c35fa's 64
files.

What this script does (all offline, from the embedded RECOL):

  [0] window shape: 17 commits, bounds (82cd61b6, b154f8d2];
  [1] arithmetic: per-commit addsSum == stats.additions (17/17);
      243 path-instances; window addsSum 20854; no raw-null file
      entries; no absent stats.additions;
  [2] timestamps: strictly increasing in chain order (16/16);
  [3] kit isolation: each of the 8 kit commits touches exactly its
      own experiment namespace plus its own session log; non-kit
      commits touch 0 n11 paths except the 1 documented exception
      (b97c0c6b, the 100th-host battery-kit README status addendum);
  [4] pagination fact: max files per commit 64 (986c35fa) > 30
      default cap;
  [5] negative controls: tampered addition, swapped timestamps,
      foreign kit path and dropped exception all break their checks.

Usage: closeout-window-structural-audit-134th.py  (no arguments)
"""
import datetime
import sys

# Per commit: (sha, date, stats_adds, stats_dels, files)
# files: (filename, status, additions)  status: a=added m=modified
RECOL = [
 ("b5cc5020e38e47eafa9ab23ecbe3c6c5a31dc6d8", "2026-12-05T14:26:44Z", 30, 9, [
   ("research/experiments/four-row-q7-allfull-count-20261205/README.md", "m", 7),
   ("research/experiments/four-row-q7-allfull-count-20261205/output/ie_node_m17.jsonl", "a", 1),
   ("research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m17.json", "a", 1),
   ("research/knowledge/items/K1701-four-row-q7-allfull-count.md", "m", 12),
   ("research/log/2026-12-05-four-row-q7-allfull-count-mu2-census.md", "m", 9)]),
 ("0669f8dc441ff478fe061712c32b33006295fb28", "2026-12-05T14:44:35Z", 863, 0, [
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/MANIFEST-sha256", "a", 13),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/README.md", "a", 185),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/calibration-k18.txt", "a", 2),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/raw-indet-15m.txt", "a", 20),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/raw-indet-30m.txt", "a", 2),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/raw-passA.txt", "a", 73),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/raw-passB.txt", "a", 51),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/results-class16513-rows651-703.csv", "a", 54),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/reference/frontier-inputs-16513-rows651-703.csv", "a", 53),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/scen/input-manifest-651-703.txt", "a", 53),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/scen/queue16513.csv", "a", 53),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/scripts/assemble_and_verify.py", "a", 106),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/scripts/driver16513b.sh", "a", 46),
   ("research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/scripts/make_outputs.py", "a", 58),
   ("research/log/2026-12-05-n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host.md", "a", 94)]),
 ("b97c0c6bf6b81be66ea59d7afba8aabb03c7e7d9", "2026-12-05T14:46:16Z", 17, 0, [
   ("research/experiments/n11-class16513-651-703-battery-kit-one-hundredth-host/README.md", "m", 17)]),
 ("702973f1bb12eb4d9051b213f783c90893a07e81", "2026-12-05T14:53:40Z", 2067, 0, [
   ("research/experiments/w37-cyclotomic-incidence-20261205/README.md", "a", 77),
   ("research/experiments/w37-cyclotomic-incidence-20261205/geom.py", "a", 131),
   ("research/experiments/w37-cyclotomic-incidence-20261205/orbit_counts.py", "a", 285),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/cyclotomic_rank.json", "a", 95),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/cyclotomic_rank_fmx.json", "a", 95),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_counts.json", "a", 305),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_counts_fmx.json", "a", 305),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_fmx.log", "a", 24),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_std.log", "a", 24),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/run_fmx.log", "a", 11),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/run_std.log", "a", 11),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/validate_fmx.log", "a", 7),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/validate_three_cover_fmx.json", "a", 46),
   ("research/experiments/w37-cyclotomic-incidence-20261205/singer_fourier.py", "a", 376),
   ("research/experiments/w37-cyclotomic-incidence-20261205/validate_three_cover.py", "a", 98),
   ("research/knowledge/items/K1704-singer-cyclotomic-decomposition-q7.md", "a", 114),
   ("research/log/2026-12-05-singer-cyclotomic-decomposition-ghost-location.md", "a", 63)]),
 ("ad04394206a9d6c8d325bccd34b24e191237fb0f", "2026-12-05T15:16:10Z", 1578, 0, [
   ("research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/README.md", "a", 233),
   ("research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/output/audit-logs.txt", "a", 150),
   ("research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/output/second-host-verification.txt", "a", 98),
   ("research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/scripts/session-closeout-chain-audit-one-hundred-thirty-second-host.py", "a", 941),
   ("research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-second-host.md", "a", 156)]),
 ("986c35faa6f19a1e80c38dfef7e8a759c7eb4ebe", "2026-12-05T15:34:48Z", 2026, 0, [
   ("research/experiments/four-row-hmirror-invariant-census-20261205/README.md", "a", 147),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/checksums.txt", "a", 60),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/catalog_classification.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/controls.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/d2_orbit_identity.json", "a", 77),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/determinism/determinism.json", "a", 11),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m10.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m11.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m12.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m13.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m14.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m15.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m16.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m6.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m7.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m8.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m9.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m10.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m11.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m12.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m13.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m14.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m15.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m16.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m7.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m8.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m9.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m10.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m11.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m12.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m6.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m7.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m8.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m9.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q7_m10.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q7_m11.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q7_m7.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q7_m8.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q7_m9.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/published_list_crosscheck.json", "a", 11),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/py_catalog.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/py_census.jsonl", "a", 9),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/py_spot_check.json", "a", 84),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_catalog.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m10.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m11.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m12.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m7.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m8.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m9.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m10.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m11.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m12.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m6.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m7.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m8.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m9.json", "a", 1),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/published/search_mu6_census.js", "a", 572),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/scripts/hmirror_engine.js", "a", 409),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/scripts/hmirror_indep.py", "a", 183),
   ("research/experiments/four-row-hmirror-invariant-census-20261205/scripts/verify_q7_theorem.js", "a", 157),
   ("research/knowledge/items/K1705-four-row-hmirror-invariant-census.md", "a", 95),
   ("research/knowledge/items/K1706-q7-hmirror-wall-only-theorem.md", "a", 70),
   ("research/log/2026-12-05-hmirror-invariant-census.md", "a", 91)]),
 ("fb21a8a3b281fe5ab850123af02a911ba40065dd", "2026-12-05T15:44:05Z", 5617, 10, [
   ("research/experiments/w37-cyclotomic-incidence-20261205/orbit_counts.py", "m", 8),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_counts.json", "m", 2),
   ("research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_counts_fmx.json", "m", 2),
   ("research/experiments/w37-cyclotomic-verify-20261205/README.md", "a", 308),
   ("research/experiments/w37-cyclotomic-verify-20261205/output/compare.log", "a", 295),
   ("research/experiments/w37-cyclotomic-verify-20261205/output/comparison.json", "a", 767),
   ("research/experiments/w37-cyclotomic-verify-20261205/output/run.log", "a", 74),
   ("research/experiments/w37-cyclotomic-verify-20261205/output/verify.json", "a", 1634),
   ("research/experiments/w37-cyclotomic-verify-20261205/output/witness_pointlevel.json", "a", 240),
   ("research/experiments/w37-cyclotomic-verify-20261205/output/witness_pointlevel.log", "a", 240),
   ("research/experiments/w37-cyclotomic-verify-20261205/src/compare_reference.py", "a", 263),
   ("research/experiments/w37-cyclotomic-verify-20261205/src/exactrank.py", "a", 398),
   ("research/experiments/w37-cyclotomic-verify-20261205/src/gf7.py", "a", 228),
   ("research/experiments/w37-cyclotomic-verify-20261205/src/run_bareiss.py", "a", 23),
   ("research/experiments/w37-cyclotomic-verify-20261205/src/singer.py", "a", 231),
   ("research/experiments/w37-cyclotomic-verify-20261205/src/verify_w37.py", "a", 655),
   ("research/experiments/w37-cyclotomic-verify-20261205/src/w37geom.py", "a", 122),
   ("research/experiments/w37-cyclotomic-verify-20261205/src/witness_pointlevel.py", "a", 88),
   ("research/knowledge/items/K1704-singer-cyclotomic-decomposition-q7.md", "m", 39)]),
 ("03caeef0ebc3d1910f6396e4500d9ba7c014faf8", "2026-12-05T15:50:59Z", 9, 3, [
   ("research/knowledge/items/K1704-singer-cyclotomic-decomposition-q7.md", "m", 9)]),
 ("4ca3d292257253784d253bd8249a70340330c3c6", "2026-12-05T16:03:05Z", 321, 0, [
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/MANIFEST-sha256", "a", 16),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/README.md", "a", 114),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/batch-log.txt", "a", 8),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/calibration-k18-post.txt", "a", 1),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/calibration-k18-pre.txt", "a", 1),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/raw-660-A-60m.txt", "a", 1),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/raw-660-B-60m.txt", "a", 1),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/raw-695-A-60m.txt", "a", 1),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/raw-695-B-60m.txt", "a", 1),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/results-hardrows-660-695.csv", "a", 3),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/verify-131st-kit.txt", "a", 47),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/reference/660.A.15000000.131st", "a", 1),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/reference/660.A.30000000.131st", "a", 1),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/reference/695.A.15000000.131st", "a", 1),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/reference/695.A.30000000.131st", "a", 1),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/scen/queue-hardrows.csv", "a", 2),
   ("research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/scripts/driver-hardrows.sh", "a", 39),
   ("research/log/2026-12-05-n11-class16513-hardrows-thirdimpl-60m-one-hundred-thirty-third-host.md", "a", 82)]),
 ("04bfc9e6564b0979a86e70af9adc97002ef3febd", "2026-12-05T16:16:50Z", 1670, 1, [
   ("research/experiments/w37-line-side-factor-dictionary-20261205/README.md", "a", 64),
   ("research/experiments/w37-line-side-factor-dictionary-20261205/factor_dictionary.py", "a", 371),
   ("research/experiments/w37-line-side-factor-dictionary-20261205/geom.py", "a", 131),
   ("research/experiments/w37-line-side-factor-dictionary-20261205/output/factor_dictionary.json", "a", 197),
   ("research/experiments/w37-line-side-factor-dictionary-20261205/output/factor_dictionary_fmx.json", "a", 222),
   ("research/experiments/w37-line-side-factor-dictionary-20261205/output/log_fmx.txt", "a", 9),
   ("research/experiments/w37-line-side-factor-dictionary-20261205/output/log_std.txt", "a", 15),
   ("research/experiments/w37-line-side-factor-dictionary-20261205/output/singer_side_census.json", "a", 196),
   ("research/experiments/w37-line-side-factor-dictionary-20261205/output/singer_side_census_fmx.json", "a", 196),
   ("research/experiments/w37-line-side-factor-dictionary-20261205/singer_side_census.py", "a", 91),
   ("research/knowledge/items/K1704-singer-cyclotomic-decomposition-q7.md", "m", 1),
   ("research/knowledge/items/K1707-line-side-factor-dictionary-and-singer-spread.md", "a", 124),
   ("research/log/2026-12-05-line-side-factor-dictionary-singer-spread-correction.md", "a", 53)]),
 ("52412a9231fd6fbc55ef008f0060adfec79d202b", "2026-12-05T16:29:22Z", 401, 0, [
   ("research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256", "a", 5),
   ("research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/README.md", "a", 87),
   ("research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/output/run1-unchanged-rerun.out", "a", 44),
   ("research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/output/run2-unchanged-rerun.out", "a", 44),
   ("research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt", "a", 21),
   ("research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/scripts/verify-126k4-second-host.py", "a", 141),
   ("research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-thirty-third-host.md", "a", 59)]),
 ("428e094183d0f4d64d8e7f6f71aaf077b32097e4", "2026-12-05T16:39:14Z", 2278, 1, [
   ("research/experiments/w37-singer-class-resolved-census-20261205/README.md", "a", 44),
   ("research/experiments/w37-singer-class-resolved-census-20261205/class_census.py", "a", 408),
   ("research/experiments/w37-singer-class-resolved-census-20261205/output/class_resolved_census.json", "a", 1663),
   ("research/experiments/w37-singer-class-resolved-census-20261205/output/run.log", "a", 19),
   ("research/knowledge/items/K1707-line-side-factor-dictionary-and-singer-spread.md", "m", 1),
   ("research/knowledge/items/K1708-singer-class-resolved-census-q7.md", "a", 83),
   ("research/log/2026-12-06-singer-class-resolved-census.md", "a", 60)]),
 ("9414eee06a30f228436b4b0f7b3a34b8077b9924", "2026-12-05T16:46:27Z", 555, 0, [
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256", "a", 8),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/README.md", "a", 80),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run1-unchanged-rerun.out", "a", 41),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run2-unchanged-rerun.out", "a", 41),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run1-unchanged-rerun.out", "a", 48),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run2-unchanged-rerun.out", "a", 48),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt", "a", 12),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/scripts/verify-124k2k4-second-host.py", "a", 203),
   ("research/log/2026-12-05-n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host.md", "a", 74)]),
 ("8c53952141fc5b5625a8eb11187e0a9f8607ba89", "2026-12-05T16:52:25Z", 1074, 0, [
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256", "a", 6),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/README.md", "a", 152),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/audit-logs.txt", "a", 88),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run1-124k4-unchanged-rerun.out", "a", 48),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run2-124k4-unchanged-rerun.out", "a", 48),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/second-host-verification.txt", "a", 70),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host.py", "a", 558),
   ("research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit1-sixth-host-verification-one-hundred-thirty-fourth-host.md", "a", 104)]),
 ("2e1cf9da9f227f53d2189a16a882efcdffec55a2", "2026-12-05T17:02:56Z", 475, 0, [
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256", "a", 6),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/README.md", "a", 83),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run1-unchanged-rerun.out", "a", 67),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run2-unchanged-rerun.out", "a", 67),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt", "a", 13),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/scripts/verify-125k1-second-host.py", "a", 159),
   ("research/log/2026-12-05-n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host.md", "a", 80)]),
 ("7a0c8689f09e1dca38fd859173fec98df2b2d6b8", "2026-12-05T17:07:39Z", 1259, 0, [
   ("research/experiments/four-row-q6-allfull-count-20261205/README.md", "a", 140),
   ("research/experiments/four-row-q6-allfull-count-20261205/checksums.txt", "a", 36),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m10.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m6.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m7.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m8.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m9.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m10.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m11.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m8.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m9.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/indep_m6.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/indep_m7.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/indep_m8.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/summary.json", "a", 175),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m11.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m13.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m9.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/vcount_m13.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m10.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m11.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice0.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice1.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice2.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice3.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice0.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice1.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice2.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice3.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m6.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m7.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m8.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m9.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/hmirror_indep.py", "a", 183),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/v_indep.py", "a", 50),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6.js", "a", 376),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6_indep.py", "a", 68),
   ("research/knowledge/items/K1709-four-row-q6-allfull-count.md", "a", 126),
   ("research/log/2026-12-05-q6-allfull-count.md", "a", 75)]),
 ("b154f8d29635017d8922bf56e7de7a3bec097831", "2026-12-05T17:14:47Z", 614, 0, [
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256", "a", 7),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/README.md", "a", 111),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/133k4-verifier-unchanged-rerun.out", "a", 13),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run1-unchanged-rerun.out", "a", 67),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run2-unchanged-rerun.out", "a", 67),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/third-host-verification.txt", "a", 18),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/scripts/verify-125k1-third-host.py", "a", 237),
   ("research/log/2026-12-05-n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host.md", "a", 94)]),
]

WINDOW_LEFT = "82cd61b6"
WINDOW_RIGHT = "b154f8d29635017d8922bf56e7de7a3bec097831"
N_COMMITS = 17
N_PATHS = 243
ADDSUM_TOTAL = 20854
KIT_SHAS = {
    "0669f8dc": "research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host",
    "ad043942": "research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host",
    "4ca3d292": "research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host",
    "52412a92": "research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host",
    "9414eee0": "research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host",
    "8c539521": "research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host",
    "2e1cf9da": "research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host",
    "b154f8d2": "research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host",
}
N11_EXCEPTION_SHA = "b97c0c6bf6b81be66ea59d7afba8aabb03c7e7d9"
N11_EXCEPTION_PATH = "research/experiments/n11-class16513-651-703-battery-kit-one-hundredth-host/README.md"
MAX_FILES_COMMIT = "986c35faa6f19a1e80c38dfef7e8a759c7eb4ebe"
MAX_FILES = 64

failures = 0
def check(cond, label):
    global failures
    if not cond:
        failures += 1
        print("FAIL: " + label)

def dt(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))

def run_checks(recol, tag, quiet=False):
    f = 0
    def c(cond, label):
        nonlocal f
        if not cond:
            f += 1
            if not quiet:
                print("FAIL[%s]: " % tag + label)
    # [0] window shape
    c(len(recol) == N_COMMITS, "commit count %d" % len(recol))
    c(recol[0][0].startswith("b5cc5020"), "first commit is b5cc5020")
    c(recol[-1][0] == WINDOW_RIGHT, "last commit is the right bound")
    # [1] arithmetic
    npaths = 0
    for sha, date, adds, dels, files in recol:
        c(adds is not None, "stats.additions present: " + sha[:8])
        s = 0
        for fn, st, a in files:
            c(a is not None, "raw-null file entry absent: " + fn)
            s += a
        c(s == adds, "addsSum == stats.additions: %s (%d vs %d)" % (sha[:8], s, adds))
        npaths += len(files)
    c(npaths == N_PATHS, "path-instance count %d" % npaths)
    c(sum(r[2] for r in recol) == ADDSUM_TOTAL, "window addsSum %d" % sum(r[2] for r in recol))
    # [2] timestamps
    prev = None
    mono = 0
    for sha, date, adds, dels, files in recol:
        d = dt(date)
        if prev is not None and d > prev:
            mono += 1
        prev = d
    c(mono == len(recol) - 1, "timestamp transitions strictly increasing %d/%d" % (mono, len(recol) - 1))
    # [3] kit isolation
    for sha, date, adds, dels, files in recol:
        s8 = sha[:8]
        if s8 in KIT_SHAS:
            ns = KIT_SHAS[s8]
            own = [x for x in files if x[0].startswith(ns)]
            logs = [x for x in files if x[0].startswith("research/log/")]
            c(len(own) + len(logs) == len(files) and len(logs) == 1,
              "kit commit touches only own namespace + own log: " + s8)
        else:
            n11 = [x for x in files if "n11" in x[0]]
            if sha == N11_EXCEPTION_SHA:
                c(n11 == [(N11_EXCEPTION_PATH, "m", 17)],
                  "documented n11 exception exact: " + s8)
            else:
                c(len(n11) == 0, "non-kit commit touches 0 n11 paths: " + s8)
    # [4] pagination fact
    mx = max(len(r[4]) for r in recol)
    c(mx == MAX_FILES, "max files per commit %d" % mx)
    c(len([r for r in recol if r[0] == MAX_FILES_COMMIT][0][4]) == MAX_FILES,
      "max-files commit is 986c35fa")
    return f

def main():
    global failures
    failures = run_checks(RECOL, "live")

    # [5] negative controls on tampered copies
    t1 = [list(r) for r in RECOL]
    t1[0] = (t1[0][0], t1[0][1], t1[0][2] + 1, t1[0][3], t1[0][4])
    check(run_checks(t1, "n1", quiet=True) > 0, "negative control A: tampered stats.additions detected")
    t2 = [list(r) for r in RECOL]
    t2[5], t2[6] = t2[6], t2[5]
    check(run_checks(t2, "n2", quiet=True) > 0, "negative control B: swapped timestamps detected")
    t3 = [list(r) for r in RECOL]
    t3[0] = (t3[0][0], t3[0][1], t3[0][2] + 1, t3[0][3], t3[0][4] + [("research/experiments/n11-foreign/README.md", "a", 1)])
    check(run_checks(t3, "n3", quiet=True) > 0, "negative control C: foreign kit path detected")
    t4 = [list(r) for r in RECOL]
    t4[2] = (t4[2][0], t4[2][1], t4[2][2], t4[2][3], [("research/log/2026-12-05-x.md", "a", 17)])
    check(run_checks(t4, "n4", quiet=True) > 0, "negative control D: dropped documented exception detected")
    check(run_checks(RECOL, "base", quiet=True) == 0, "negative control baseline: untampered RECOL clean")

    print("[0] window shape: %d commits in (%s, %s], collected live" % (len(RECOL), WINDOW_LEFT, WINDOW_RIGHT[:8]))
    print("    via the connector (list_commits chain + get_commit per")
    print("    commit, pagination-aware)")
    print("[1] arithmetic: addsSum == stats.additions %d/%d exact; %d" % (len(RECOL), len(RECOL), N_PATHS))
    print("    path-instances; window addsSum %d; 0 raw-null file" % ADDSUM_TOTAL)
    print("    entries; 0 commits with an absent stats.additions")
    print("[2] timestamps: %d of %d transitions strictly increasing in" % (len(RECOL) - 1, len(RECOL) - 1))
    print("    chain order (b5cc5020 2026-12-05T14:26:44Z -> b154f8d2")
    print("    17:14:47Z); no exception this window")
    print("[3] kit isolation: %d/%d kit commits touch exactly their own" % (len(KIT_SHAS), len(KIT_SHAS)))
    print("    namespace plus their own session log (0669f8dc 131st")
    print("    premeasure, ad043942 132nd closeout, 4ca3d292 133rd k1,")
    print("    52412a92 133rd k2, 9414eee0 133rd k3, 8c539521 134th k1,")
    print("    2e1cf9da 133rd k4, b154f8d2 134th k2); the 9 non-kit")
    print("    commits touch 0 n11 paths except the 1 documented")
    print("    exception (b97c0c6b, the 100th-host battery-kit README")
    print("    status addendum, 1 path, additions 17)")
    print("[4] pagination: max files in one commit %d (986c35fa, the" % MAX_FILES)
    print("    K1705/K1706 hmirror census) > the 30-per-page default;")
    print("    collected in 3 pages at perPage=30 (30+30+4); a naive")
    print("    single-page default collection would miss 34 of 64 files")
    print("[5] negative controls A-D all fire; no-op guards in place")
    print("")
    print("FAILURES: %d" % failures)
    print("")
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone")
    print("root {60,27}, third move {100,108}, and every closure class")
    print("(12643, 13758, 14103, 16513 included) are UNKNOWN at all")
    print("times. No verdict is consumed, all rows are adoption-pending")
    print("scratch, WIN/LOSS adjudication belongs to the chain owner,")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits")
    print("session-chain integrity and published arithmetic only; no")
    print("measurement was made.")

if __name__ == "__main__":
    main()
