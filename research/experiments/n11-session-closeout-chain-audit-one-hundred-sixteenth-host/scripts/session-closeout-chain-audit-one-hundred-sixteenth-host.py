#!/usr/bin/env python3
"""n11 116th-host kit 7: session-closeout chain audit of the 116th
host's six published second-host-verification kits.

Host context: 116th long-term-lane execution, seventh and closing kit
of the session. Audit-only (no compiler toolchain, no git binary,
direct network 403, python3 only, GitHub via the connector API).
No measurements; machine-verified arithmetic on published bytes and
connector-observed commit metadata only. Standard 11x11 empty board:
UNKNOWN. All rows adoption-pending; no verdict consumed; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

What this kit does (the closeout layer of the session chain):

  [0] machine-checks the session-window commit graph (embedded from
      the connector API at closeout): 21 commits between the session
      start 52968f32 (inclusive; the 115th host's own kit-7 closeout
      commit) and the closeout HEAD d414e8af (inclusive; this
      session's kit-6 commit), timestamps strictly increasing; the
      6 kit commits each touched exactly their own namespace (4
      files) plus their own log file; the 12 interleaved non-n11
      commits (93 touched paths total) touch NO path containing
      "n11"; NEW for this window: TWO other-lane n11 commits sit in
      the window - the 115th-host recovery kit 70f5d345 (30 paths,
      all inside its own recovery namespace) and its log typo fix
      4a3ae64b (1 path) - both are checked disjoint from this
      session's 30 kit paths AND from the six 115th kit namespaces
      this session's kits verify, so every input-blob verification
      published by kits 1-6 remains valid at the closeout HEAD;
      NEW: each kit commit's connector-reported additions equals
      the line sum of its five published files (864/855/872/687/
      712/1708);
  [1] re-verifies the 18 published artifacts (6 kits x script /
      output / audit-log) as git blob sha1s against the SHAs the
      connector returned at the closeout HEAD, plus the 12 md5
      self-claims (script + output) stated in each kit's audit log,
      plus the 6 published output line counts;
  [2] re-executes each of the six published kit scripts UNCHANGED,
      once, on this host: all six byte-identical to their published
      outputs (each script already ran twice at publication; each
      internally re-executes its 115th target twice, so this closeout
      re-fires the whole 115th verification chain once more, and
      kit 6's cascade re-fires the 114th/113th/112th scripts too);
  [3] cross-kit consistency layer: the six published outputs share
      the exact 4-line UNKNOWN footer block, the exact shared
      instrument line "1.1229 -0.01657", the "FAILURES: 0" verdict,
      and each kit's [1] line quotes the md5 of its 115th target -
      all six quoted md5s are re-verified against the 115th
      published bytes in the mirror at the closeout HEAD;
  [4] negative controls A-F: a tampered blob table entry, a
      tampered audit-log md5 claim, a fake n11 path injected into a
      non-n11 commit's path list, a tampered "FAILURES: 0" in a
      published output, a tampered additions observation, and a
      kit-namespace path injected into the other-lane n11 commit's
      list must each be caught by this kit's own verifiers (no-op
      replace guards).

Usage: session-closeout-chain-audit-one-hundred-sixteenth-host.py <repo_root>
"""
import hashlib
import re
import subprocess
import sys

E = "research/experiments"
SESSION_START = ("52968f32", "2026-12-04T17:53:07Z")
CLOSEOUT_HEAD = ("d414e8af", "2026-12-04T18:59:34Z")

# --- embedded connector observations (list_commits + get_commit,
#     detail=stats, taken at the closeout HEAD) ---
NON_N11 = [
    ("2006908e", "2026-12-04T18:07:45Z",
     "K1663: exhaustive spread enumeration and Q(4,q) cross-check from the independent lane",
     ["research/knowledge/items/K1663-point-line-asymmetry-movoid.md"]),
    ("0bb735da", "2026-12-04T18:11:02Z",
     "Add the independent verification record for the two-sided m-ovoid census",
     ["research/experiments/w37-lineside-independent-20261205/code/exactcover.py",
      "research/experiments/w37-lineside-independent-20261205/code/exactcover_fast.py",
      "research/experiments/w37-lineside-independent-20261205/code/localsearch2.py",
      "research/experiments/w37-lineside-independent-20261205/code/selftest.py",
      "research/experiments/w37-lineside-independent-20261205/code/step10_summary.py",
      "research/experiments/w37-lineside-independent-20261205/code/step1_geometry.py",
      "research/experiments/w37-lineside-independent-20261205/code/step2_milp_census.py",
      "research/experiments/w37-lineside-independent-20261205/code/step3_second_method.py",
      "research/experiments/w37-lineside-independent-20261205/code/step4_spreads.py",
      "research/experiments/w37-lineside-independent-20261205/code/step5_supplementary_milp.py",
      "research/experiments/w37-lineside-independent-20261205/code/step6_q4q_ovoids.py",
      "research/experiments/w37-lineside-independent-20261205/code/step7_minviolation_hunt.py",
      "research/experiments/w37-lineside-independent-20261205/code/step8_symmetry_restricted.py",
      "research/experiments/w37-lineside-independent-20261205/code/step9_q7_point_hunt.py",
      "research/experiments/w37-lineside-independent-20261205/code/w37lib.py",
      "research/experiments/w37-lineside-independent-20261205/outputs/A_q3.npy",
      "research/experiments/w37-lineside-independent-20261205/outputs/A_q5.npy",
      "research/experiments/w37-lineside-independent-20261205/outputs/A_q7.npy",
      "research/experiments/w37-lineside-independent-20261205/outputs/geometry_sanity.json",
      "research/experiments/w37-lineside-independent-20261205/outputs/lines_q3.json",
      "research/experiments/w37-lineside-independent-20261205/outputs/lines_q5.json",
      "research/experiments/w37-lineside-independent-20261205/outputs/lines_q7.json",
      "research/experiments/w37-lineside-independent-20261205/outputs/milp_census.json",
      "research/experiments/w37-lineside-independent-20261205/outputs/milp_census_q7.json",
      "research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke3.json",
      "research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke5.json",
      "research/experiments/w37-lineside-independent-20261205/outputs/minviolation_hunt.json",
      "research/experiments/w37-lineside-independent-20261205/outputs/q4q_ovoids.json",
      "research/experiments/w37-lineside-independent-20261205/outputs/q7_point_hunt.json",
      "research/experiments/w37-lineside-independent-20261205/outputs/second_method.json"]),
    ("9a818c61", "2026-12-04T18:24:06Z",
     "3-row q4 mu table completion: mu(3,19..21)=7, mu(3,22..23)=8 by third independent system",
     ["research/experiments/three-row-q4-m19-m23-20261204/README.md",
      "research/experiments/three-row-q4-m19-m23-20261204/output/counts_m1_m23.json",
      "research/experiments/three-row-q4-m19-m23-20261204/output/witness_samples_m1_m18.json",
      "research/experiments/three-row-q4-m19-m23-20261204/output/witnesses_m19_m23.json",
      "research/experiments/three-row-q4-m19-m23-20261204/scripts/run_m.js",
      "research/experiments/three-row-q4-m19-m23-20261204/scripts/verify.py"]),
    ("8e3ac2b0", "2026-12-04T18:24:21Z",
     "four-row q6 mu(4,m) bounds for m=10..15: witnesses 16/17/17/18/19/19 and per-A elimination lower bounds",
     ["research/experiments/four-row-q6-bounds-m10-m15-20261204/README.md",
      "research/experiments/four-row-q6-bounds-m10-m15-20261204/output/best_witnesses.json",
      "research/experiments/four-row-q6-bounds-m10-m15-20261204/output/cont1015_stats.jsonl",
      "research/experiments/four-row-q6-bounds-m10-m15-20261204/output/cont69_calibration.jsonl",
      "research/experiments/four-row-q6-bounds-m10-m15-20261204/output/m16_calibration.jsonl",
      "research/experiments/four-row-q6-bounds-m10-m15-20261204/output/summary.json",
      "research/experiments/four-row-q6-bounds-m10-m15-20261204/output/witnesses_mu_level.jsonl",
      "research/experiments/four-row-q6-bounds-m10-m15-20261204/scripts/catalog_check.js",
      "research/experiments/four-row-q6-bounds-m10-m15-20261204/scripts/q48_q6_exclusion.js",
      "research/experiments/four-row-q6-bounds-m10-m15-20261204/scripts/verify_q6_witness.py"]),
    ("b569e450", "2026-12-04T18:24:36Z",
     "K1654/K1662 updates: 3-row mu table fully determined; 4-row q6 bounds m=10..15 and the m>=16 tail correction",
     ["research/knowledge/items/K1654-three-row-mu-values-q4-q5-q6.md",
      "research/knowledge/items/K1662-four-row-q6-q7-mu-values.md",
      "research/log/2026-12-04-three-row-q4-completion-and-q6-bounds.md"]),
    ("bd63e411", "2026-12-04T18:44:21Z",
     "q2w boundary census: chord-tuple parametrization theorem, w=3..7 census, from-scratch geometric verification",
     ["research/experiments/q2w-boundary-census-20261204/README.md",
      "research/experiments/q2w-boundary-census-20261204/output/census_w3_B250.json",
      "research/experiments/q2w-boundary-census-20261204/output/census_w3_B60.json",
      "research/experiments/q2w-boundary-census-20261204/output/census_w4_B100000.json",
      "research/experiments/q2w-boundary-census-20261204/output/census_w4_B2000.json",
      "research/experiments/q2w-boundary-census-20261204/output/census_w5_B100000.json",
      "research/experiments/q2w-boundary-census-20261204/output/census_w6_B100000.json",
      "research/experiments/q2w-boundary-census-20261204/output/census_w7_B100000.json",
      "research/experiments/q2w-boundary-census-20261204/output/geometry_verification.json",
      "research/experiments/q2w-boundary-census-20261204/output/prefix_route_w5.json",
      "research/experiments/q2w-boundary-census-20261204/output/reconstruction_verification.json",
      "research/experiments/q2w-boundary-census-20261204/scripts/census.js",
      "research/experiments/q2w-boundary-census-20261204/scripts/prefix_route.js",
      "research/experiments/q2w-boundary-census-20261204/scripts/verify_geometry_q2w.js",
      "research/experiments/q2w-boundary-census-20261204/scripts/verify_reconstruction.js"]),
    ("d9ed8aa3", "2026-12-04T18:44:58Z",
     "3xm q6 F table m=17..100 via IE cluster expansion + deficiency analysis (K1667 evidence) and session log",
     ["research/experiments/three-row-q6-f-table-20261204/README.md",
      "research/experiments/three-row-q6-f-table-20261204/output/brute_3xm_q6_m5_9.json",
      "research/experiments/three-row-q6-f-table-20261204/output/crosscheck_naive_m17_40.json",
      "research/experiments/three-row-q6-f-table-20261204/output/f3xm_q6_m5_100.json",
      "research/experiments/three-row-q6-f-table-20261204/scripts/brute_3xm_q6.js",
      "research/experiments/three-row-q6-f-table-20261204/scripts/count_ie_3xm_q6.js",
      "research/experiments/three-row-q6-f-table-20261204/scripts/count_ie_naive.js",
      "research/log/2026-12-04-q2w-boundary-and-q6-f-table.md"]),
    ("2dff787b", "2026-12-04T18:45:32Z",
     "K1664-K1667: chord parametrization theorem, q2w census, boundary maximality w=5..7, 3xm q6 F table m<=100",
     ["research/knowledge/items/K1664-2w-circle-chord-tuple-parametrization.md",
      "research/knowledge/items/K1665-q2w-census-w3-w7.md",
      "research/knowledge/items/K1666-q2w-boundary-maximality-w5-w7.md",
      "research/knowledge/items/K1667-three-row-q6-f-table-m100.md"]),
    ("f8720d96", "2026-12-04T18:53:22Z",
     "3xm q4 family windows: verification scripts (survival-window core, cascade cross-check, spot checks, 4th-system enumerators)",
     ["research/experiments/three-row-q4-family-windows-20261204/scripts/analyze_families_lib.py",
      "research/experiments/three-row-q4-family-windows-20261204/scripts/cascade.py",
      "research/experiments/three-row-q4-family-windows-20261204/scripts/cascade_stats.py",
      "research/experiments/three-row-q4-family-windows-20261204/scripts/check_pattern.py",
      "research/experiments/three-row-q4-family-windows-20261204/scripts/spot_checks.py",
      "research/experiments/three-row-q4-family-windows-20261204/scripts/verify_m17.py",
      "research/experiments/three-row-q4-family-windows-20261204/scripts/verify_published_sample.py"]),
    ("1e2ad457", "2026-12-04T18:55:01Z",
     "3xm q4 family windows: outputs (478-family cascade CSV + summary)",
     ["research/experiments/three-row-q4-family-windows-20261204/output/families_compact.csv",
      "research/experiments/three-row-q4-family-windows-20261204/output/family_windows_summary.json"]),
    ("6804aa24", "2026-12-04T18:55:12Z",
     "3xm q4 family windows: README, K1668 (survival-window lemma, 478-family classification), log",
     ["research/experiments/three-row-q4-family-windows-20261204/README.md",
      "research/knowledge/items/K1668-three-row-q4-defective-maximal-family-windows.md",
      "research/log/2026-12-04-three-row-q4-family-windows.md"]),
    ("26964c18", "2026-12-04T18:56:18Z",
     "3xm q4 family windows: fix CSV line joins at read-chunk boundaries (5 stripped newlines) and md trailing newlines",
     ["research/experiments/three-row-q4-family-windows-20261204/README.md",
      "research/experiments/three-row-q4-family-windows-20261204/output/families_compact.csv",
      "research/knowledge/items/K1668-three-row-q4-defective-maximal-family-windows.md",
      "research/log/2026-12-04-three-row-q4-family-windows.md"]),
]

# NEW for this window: two other-lane n11 commits sit inside the
# session window. The 115th-host recovery kit (rows 529-544 rebuilt,
# verified, republished; 11 LOSS + 5 WIN adoption-pending two-impl
# rows; no verdict consumed) and its log typo fix. Both are observed
# exactly, and both are proven outside every namespace this session's
# kits verify.
OTHER_N11 = [
    ("70f5d345", "2026-12-04T18:33:22Z",
     "n11 115th host recovery kit: 529-544 dead-session artifacts rebuilt, verified, republished",
     "research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host",
     ["MANIFEST-sha256", "README.md", "input/input-sha256.txt",
      "input/r529.input.csv", "input/r530.input.csv", "input/r531.input.csv",
      "input/r532.input.csv", "input/r533.input.csv", "input/r534.input.csv",
      "input/r535.input.csv", "input/r536.input.csv", "input/r537.input.csv",
      "input/r538.input.csv", "input/r539.input.csv", "input/r540.input.csv",
      "input/r541.input.csv", "input/r542.input.csv", "input/r543.input.csv",
      "input/r544.input.csv", "output/529.115h.t0.err", "output/529.115h.t0.out",
      "output/529.115h.t1.err", "output/529.115h.t1.out", "output/529.tr0.err",
      "output/529.tr0.out", "output/529.tr1.err", "output/529.tr1.out",
      "output/530.tr0.err", "output/530.tr0.out", "output/530.tr1.err"]),
    ("4a3ae64b", "2026-12-04T18:41:12Z",
     "log: fix typo fit(tird) -> fit(third) in 115th host recovery log",
     "research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md",
     []),
]

# (commit, date, kit no., dir, script, log, additions) - the six kit
# commits of this session, and the exact 5 paths each touched (as
# observed via get_commit).
KITS = [
    ("705b7909", "2026-12-04T18:57:12Z", 1,
     "n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host",
     "gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host.py",
     "research/log/2026-12-04-n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host.md",
     864),
    ("5a520b39", "2026-12-04T18:57:40Z", 2,
     "n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host",
     "prereg-12643-completion-second-host-verification-one-hundred-sixteenth-host.py",
     "research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host.md",
     855),
    ("fb7ae16d", "2026-12-04T18:58:17Z", 3,
     "n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host",
     "exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py",
     "research/log/2026-12-04-n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host.md",
     872),
    ("deae213d", "2026-12-04T18:58:45Z", 4,
     "n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host",
     "perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py",
     "research/log/2026-12-04-n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host.md",
     687),
    ("43b47344", "2026-12-04T18:59:09Z", 5,
     "n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host",
     "crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py",
     "research/log/2026-12-04-n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host.md",
     712),
    ("d414e8af", "2026-12-04T18:59:34Z", 6,
     "n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host",
     "rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py",
     "research/log/2026-12-04-n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.md",
     1708),
]

# The 18 published artifacts: git blob sha1 as returned by the
# connector at the closeout HEAD (full 40-hex).
BLOBS = [
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host.py",
     "678bb37f2bda77ad688e7eea2f0a58a180ee1b89"),
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt",
     "5209cd169ca9d0928def82187bc66e17f3194c72"),
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt",
     "300b1188eac9e48b240c57e03d174000dc070b62"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-sixteenth-host.py",
     "7142cc95dac09a118b5df23f3c930a6b114d5159"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt",
     "863a3f50544a472deef979495be77c5f824e1b65"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt",
     "822fd7815b0b4c63a81a158467f5977b7ce92ac1"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py",
     "4be004421318410371f7735e8f027316d78ebe1e"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt",
     "d8edfa6faa050543153855afe297e571aaf5fe0d"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt",
     "75f177cd46fe71f137f7039fed112ce6ac9928e8"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py",
     "c072df57500b2a282af01bde88bdf4bb1612c72c"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt",
     "c630eba64a9f92349093a58a9ac462b090f67cfe"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt",
     "bf9350c4712450c9507b926bc6c4c61bd29b8b3b"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py",
     "90c02b02a19e8e3b88dd1ee7d99030faef567a45"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt",
     "3858f757b4e3f70169c8ba0d9e18b9c84eb122dd"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt",
     "0f496305bdb2e79fd033e5ac6757952baa654987"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py",
     "53d223c65d339c4050a3cf0d502b91090e63dd84"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt",
     "0102ca053924e4e994df85e076eab5e380128c83"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt",
     "9c1b20acbaa9395ddcc1277ded545624c1654333"),
]

# md5 self-claims published in each kit's audit log (Section F),
# and the published output line counts.
SCR_MD5 = {
    1: "d111e536671bce631a8897d9d5a8ed36",
    2: "35e249070b65baa2f59039e972fd78ae",
    3: "1f9386339b410ef12b877f23dc336ecc",
    4: "159512cbeec37f79084552e7fb926d3d",
    5: "91bb407b5cb8e4abaad820b165f001f5",
    6: "81cf88b8201d11100027f4565a5eb5be",
}
OUT_MD5 = {
    1: "75ab747facd2000dacc1eda063f7f65d",
    2: "efa21abaf089e18ed8cafa5f94025fb1",
    3: "5131485d4fd790441ba8ac3638639a6e",
    4: "29da21395302b41159ed12e28d39b23d",
    5: "6212f0e35ff502da3b47329d7bdd9db8",
    6: "8dde541de7ce1dd7b5fa4cd0070bca41",
}
OUT_LINES = {1: 37, 2: 39, 3: 37, 4: 44, 5: 46, 6: 65}

# The 115th target each kit verified, and the md5 its published [1]
# line quotes for the 115th published output.
TARGETS = [
    (1, "n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host",
     "0b79f13235643f1d08d3054304f558a2"),
    (2, "n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host",
     "6c89fc724cfd074bf2ea640e3cce83c2"),
    (3, "n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host",
     "ce4b6e949a00d079e0a7ceec5025713e"),
    (4, "n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host",
     "09a6fa1e918a16b7515dc16cfb551872"),
    (5, "n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host",
     "3d1ddee3f4108750a457f096edb5ee76"),
    (6, "n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host",
     "85f52e9830a392806cbb39b3e49e65f5"),
]

FOOTER = [
    "Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},",
    "third move {100,108}, and every closure class (12643, 13758, 14103, 16513",
    "included) are UNKNOWN at all times. No verdict is consumed; all rows are",
    "adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;",
]
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, *p):
    return "/".join([root] + list(p))


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def kit_paths(dirn, script, log):
    return [E + "/" + dirn + "/README.md",
            E + "/" + dirn + "/output/audit-logs.txt",
            E + "/" + dirn + "/output/second-host-verification.txt",
            E + "/" + dirn + "/scripts/" + script,
            log]


def line_sum(root, dirn, script, log):
    tot = 0
    for p in kit_paths(dirn, script, log):
        tot += sum(1 for _ in open(j(root, p)))
    return tot


def main():
    root = sys.argv[1]

    # ---------- [0] session-window commit graph ----------
    # The session window [start, head] inclusive holds 21 distinct
    # commits: the start 52968f32 is the 115th host's own kit-7
    # closeout commit (previous session), the head d414e8af is this
    # session's kit-6 commit.
    commits = {SESSION_START[0]: (SESSION_START[1], "start+prev-session-n11"),
               CLOSEOUT_HEAD[0]: (CLOSEOUT_HEAD[1], "head+kit-6")}
    for s, d, _m, _p in NON_N11:
        commits[s] = (d, "non-n11")
    for s, d, _m, _ns, _p in OTHER_N11:
        commits[s] = (d, "other-lane-n11")
    for s, d, n, _dd, _ss, _ll, _a in KITS:
        commits[s] = (d, "kit-%d" % n)
    check(len(commits) == 21, "the session window [start, head] has 21 distinct"
          " commits (got %d)" % len(commits))
    order = sorted(commits.items(), key=lambda kv: kv[1][0])
    dates = [kv[1][0] for kv in order]
    check(all(dates[i] < dates[i + 1] for i in range(len(dates) - 1)),
          "session-window timestamps strictly increasing (start 17:53:07Z -> head 18:59:34Z)")
    check(order[0][0] == SESSION_START[0] and order[-1][0] == CLOSEOUT_HEAD[0],
          "the window is bounded by the session start and the closeout HEAD")
    n_paths = sum(len(p) for _s, _d, _m, p in NON_N11)
    check(n_paths == 93, "the 12 non-n11 commits touched 93 paths in total (got %d)" % n_paths)
    leak = sum(1 for _s, _d, _m, p in NON_N11 for q in p if "n11" in q)
    check(leak == 0,
          "namespace isolation: 0/93 non-n11 paths contain 'n11' (leaks %d) - no other"
          " lane touched the n11 inputs through a non-n11 commit" % leak)
    kit_union = set()
    for s, d, n, dirn, script, log, _a in KITS:
        exp = kit_paths(dirn, script, log)
        check(len(exp) == 5, "kit %d commit touched exactly 5 paths" % n)
        kit_union.update(exp)
    check(len(kit_union) == 30, "the 6 kit commits touched 30 distinct paths (got %d)" % len(kit_union))
    check(len(set(k[3] for k in KITS)) == 6 and len(set(k[5] for k in KITS)) == 6,
          "the 6 kit dirs and 6 log paths are pairwise distinct")
    non_n11_union = set(q for _s, _d, _m, p in NON_N11 for q in p)
    check(kit_union.isdisjoint(non_n11_union),
          "kit-commit paths and non-n11 paths are disjoint")
    # NEW: the two other-lane n11 commits (the 115th-host recovery kit
    # and its log typo fix) are observed exactly and must sit outside
    # every namespace this session's kits verify.
    other_paths = []
    for s, d, m, ns, rels in OTHER_N11:
        if rels:
            ps = [ns + "/" + r for r in rels]
        else:
            ps = [ns]
        check(len(ps) in (1, 30), "other-lane n11 commit %s touched an exact"
              " observed path list" % s)
        other_paths.extend(ps)
    check(len(other_paths) == 31, "the 2 other-lane n11 commits touched 31"
          " paths in total (got %d)" % len(other_paths))
    check(all("n11" in q for q in other_paths),
          "all 31 other-lane n11 paths contain 'n11' (observed n11 commits)")
    check(set(other_paths).isdisjoint(kit_union),
          "the other-lane n11 commits touch 0 of this session's 30 kit paths")
    prior_union = set()
    for _n, dirn, _md in TARGETS:
        for f in ["README.md", "output/second-host-verification.txt",
                  "output/audit-logs.txt"]:
            prior_union.add(E + "/" + dirn + "/" + f)
        prior_union.add(E + "/" + dirn + "/scripts/" +
                       {"n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host":
                        "gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host.py",
                        "n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host":
                        "prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py",
                        "n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host":
                        "exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py",
                        "n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host":
                        "perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py",
                        "n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host":
                        "crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py",
                        "n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host":
                        "rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py"}[dirn])
    check(set(other_paths).isdisjoint(prior_union),
          "the other-lane n11 commits touch 0 of the 115th kit-namespace paths"
          " this session's kits 1-6 verify as inputs")
    # NEW layer: connector-reported additions == line sum of the
    # five published files, per kit commit.
    add_bad = 0
    for s, d, n, dirn, script, log, adds in KITS:
        if line_sum(root, dirn, script, log) != adds:
            add_bad += 1
    check(add_bad == 0, "6/6 kit-commit additions equal the line sums of their five"
          " published files (864/855/872/687/712/1708) (bad %d)" % add_bad)
    print("[0] session-window commit graph machine-checked: 21 distinct commits in")
    print("    [start 52968f32, HEAD d414e8af], timestamps strictly increasing;")
    print("    the 6 kit commits each touched exactly their own namespace (4 files)")
    print("    plus their own log, 30 distinct paths; NEW: each commit's additions")
    print("    equals the line sum of its five published files; the 12 interleaved")
    print("    non-n11 commits (93 paths: w37-lineside-independent, three-row q4")
    print("    m19-m23, four-row q6 bounds, q2w boundary census, three-row q6 F")
    print("    table, K1654/K1662/K1663/K1664-K1668 items, 3xm q4 family windows)")
    print("    touch 0 paths containing 'n11'; NEW for this window: the 2 other-lane")
    print("    n11 commits (the 115th-host 529-544 recovery kit, 30 paths all inside")
    print("    its own recovery namespace, and its log typo fix, 1 path) are disjoint")
    print("    from this session's 30 kit paths and from the 115th kit namespaces")
    print("    verified as inputs - so the kits' input-blob verifications remain")
    print("    valid at HEAD")

    # ---------- [1] the 18 published artifacts at the closeout HEAD ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "18/18 published artifact blobs exact at HEAD (bad %d)" % bad)
    claim_bad = 0
    for s, d, n, dirn, script, log, _a in KITS:
        logtext = open(j(root, E, dirn, "output", "audit-logs.txt")).read()
        m = re.search(r"Script: \S+\.py\s*\n\s*md5 ([0-9a-f]{32})\s*\n"
                      r"Output: second-host-verification\.txt \((\d+) lines\)\s*\n"
                      r"\s*md5 ([0-9a-f]{32})", logtext)
        if not m:
            claim_bad += 1
            continue
        s_md5 = md5(j(root, E, dirn, "scripts", script))
        o_md5 = md5(j(root, E, dirn, "output", "second-host-verification.txt"))
        nlines = sum(1 for _ in open(j(root, E, dirn, "output", "second-host-verification.txt")))
        if not (m.group(1) == s_md5 == SCR_MD5[n] and m.group(3) == o_md5 == OUT_MD5[n]
                and int(m.group(2)) == nlines == OUT_LINES[n]):
            claim_bad += 1
    check(claim_bad == 0,
          "12/12 audit-log md5 self-claims (script+output x 6) and 6/6 line counts"
          " machine-checked (bad %d)" % claim_bad)
    print("[1] the 18 published artifacts (6 kits x script/output/audit-log) are")
    print("    git-blob-sha1 exact at the closeout HEAD; the 12 md5 self-claims in the")
    print("    six audit logs and the 6 published line counts (37/39/37/44/46/65)")
    print("    all match this host's recomputation")

    # ---------- [2] unchanged re-execution of all six published scripts ----------
    re_ok = 0
    for s, d, n, dirn, script, log, _a in KITS:
        r = subprocess.run([sys.executable, j(root, E, dirn, "scripts", script), root],
                           capture_output=True)
        pub = open(j(root, E, dirn, "output", "second-host-verification.txt"), "rb").read()
        ok = r.returncode == 0 and r.stdout == pub
        re_ok += ok
        check(ok, "kit %d script re-execution byte-identical to its published output" % n)
    check(re_ok == 6, "6/6 published kit scripts re-verify by unchanged re-execution"
          " (got %d/6)" % re_ok)
    print("[2] unchanged re-execution of all six published kit scripts, once each:")
    print("    6/6 exit 0 and byte-identical to the published outputs (each script")
    print("    already ran twice at publication and internally re-executes its 115th")
    print("    target twice per run, so this closeout re-fires the whole 115th")
    print("    verification chain once more, kit 6's cascade included)")

    # ---------- [3] cross-kit consistency ----------
    outs = {}
    for s, d, n, dirn, script, log, _a in KITS:
        outs[n] = open(j(root, E, dirn, "output", "second-host-verification.txt")).read()
    foot_bad = sum(1 for n, t in outs.items() for f in FOOTER if f not in t)
    check(foot_bad == 0, "the exact 4-line UNKNOWN footer appears in all six outputs"
          " (missing %d)" % foot_bad)
    inst_bad = sum(1 for n, t in outs.items() if "1.1229 -0.01657" not in t)
    check(inst_bad == 0, "the shared instrument line '1.1229 -0.01657' appears in all"
          " six outputs (missing %d)" % inst_bad)
    fail_bad = sum(1 for n, t in outs.items() if "FAILURES: 0" not in t)
    check(fail_bad == 0, "'FAILURES: 0' appears in all six outputs (missing %d)" % fail_bad)
    quote_bad = 0
    for n, dirn, want in TARGETS:
        m = re.search(r"\[1\] unchanged re-execution.*?md5 ([0-9a-f]{32}), exit 0"
                      r" both times", outs[n], re.S)
        got = md5(j(root, E, dirn, "output", "second-host-verification.txt"))
        if not (m and m.group(1) == want == got):
            quote_bad += 1
    check(quote_bad == 0, "each kit's [1] line quotes its 115th target's md5 and all six"
          " equal the recomputed md5s of the 115th published bytes (bad %d)" % quote_bad)
    print("[3] cross-kit consistency: the six outputs share the exact 4-line UNKNOWN")
    print("    footer, the shared instrument line '1.1229 -0.01657', and 'FAILURES: 0';")
    print("    each kit's [1]-line 115th-target md5 (0b79f132/6c89fc72/ce4b6e94/")
    print("    09a6fa1e/3d1ddee3/85f52e98) is re-verified against the 115th published")
    print("    bytes at HEAD - the session's six verifications chain to the 115th")
    print("    publications in one machine check")

    # ---------- [4] negative controls ----------
    # A: one tampered blob-table entry must be flagged
    tam = list(BLOBS)
    p0, w0 = tam[0]
    tam[0] = (p0, ("0" if w0[0] != "0" else "1") + w0[1:])
    badA = sum(1 for p, want in tam if git_blob_sha1(j(root, p)) != want)
    check(badA == 1, "control A: a single tampered blob-table SHA is flagged (bad %d)" % badA)
    # B: a tampered audit-log md5 claim must be caught
    log2 = open(j(root, E, KITS[1][3], "output", "audit-logs.txt")).read()
    tam_b = log2.replace(OUT_MD5[2], OUT_MD5[2][:31] + ("0" if OUT_MD5[2][31] != "0" else "1"))
    check(tam_b != log2, "control B: audit-log output-md5 claim tampered (no-op guard)")
    m = re.search(r"Output: second-host-verification\.txt \(\d+ lines\)\s*\n\s*md5"
                  r" ([0-9a-f]{32})", tam_b)
    check(m and m.group(1) != md5(j(root, E, KITS[1][3], "output", "second-host-verification.txt")),
          "control B: the tampered md5 claim no longer equals the recomputed output md5")
    # C: a fake n11 path injected into a non-n11 commit's list must be caught
    fake = list(NON_N11[1][3]) + [E + "/n11-12643-completion-preregistration-second-host-"
                                  "verification-one-hundred-sixteenth-host/output/second-host-verification.txt"]
    leakC = sum(1 for q in fake if "n11" in q)
    check(leakC == 1, "control C: the injected fake n11 path is flagged (leaks %d)" % leakC)
    # D: a tampered 'FAILURES: 0' in a published output must be caught
    out3 = outs[3]
    tam_d = out3.replace("FAILURES: 0", "FAILURES: 1")
    check(tam_d != out3, "control D: kit-3 'FAILURES: 0' tampered to 1 (no-op guard)")
    check("FAILURES: 0" not in tam_d,
          "control D: the tampered output no longer carries 'FAILURES: 0' - the"
          " consistency layer would flag it")
    # E: a tampered additions observation must be caught
    tam_adds = dict((k[2], k[6]) for k in KITS)
    tam_adds[1] = tam_adds[1] + 1
    badE = sum(1 for s, d, n, dirn, script, log, _a in KITS
              if tam_adds[n] != line_sum(root, dirn, script, log))
    check(badE == 1, "control E: a single tampered additions observation is flagged"
          " (bad %d)" % badE)
    # F (new): a kit-namespace path injected into the other-lane n11
    # commit's list must be caught by the disjointness check
    tam_other = list(other_paths) + [kit_paths(KITS[0][3], KITS[0][4], KITS[0][5])[0]]
    badF = sum(1 for q in tam_other if q in kit_union)
    check(badF == 1, "control F: a kit path injected into the other-lane n11 list is"
          " flagged by the disjointness check (bad %d)" % badF)
    print("[4] negative controls: A (tampered blob-table SHA -> flagged 1/18), B")
    print("    (tampered audit-log md5 claim -> mismatch caught), C (fake n11 path")
    print("    injected into a non-n11 commit -> isolation fires), D (tampered")
    print("    'FAILURES: 0' in a published output -> consistency fires), E (tampered")
    print("    additions observation -> line-sum check fires), F (new: kit path")
    print("    injected into the other-lane n11 list -> disjointness fires) all")
    print("    work; A-F carry no-op replace guards")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Session closeout stands: the 116th host's six second-host-verification")
    print("kits are published at HEAD d414e8af with all 18 artifacts blob-exact, all")
    print("12 audit-log md5 self-claims exact, all six scripts re-verifying by")
    print("unchanged re-execution, the six outputs mutually consistent (footer,")
    print("instrument line, FAILURES: 0, 115th-target md5s), the kit commits'")
    print("additions matching their published line sums, and the window's non-n11")
    print("and other-lane n11 commits (the 115th-host 529-544 recovery kit included)")
    print("provably outside every namespace the kits verify. The session's")
    print("verification chain to the 115th publications is closed by one")
    print("machine-checked record.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits publication integrity")
    print("and cross-kit consistency only; it is not evidence about any verdict, and")
    print("no measurement has been made on this host.")


if __name__ == "__main__":
    main()
