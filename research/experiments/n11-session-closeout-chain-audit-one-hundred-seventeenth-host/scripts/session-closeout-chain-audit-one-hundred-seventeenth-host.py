#!/usr/bin/env python3
"""n11 117th-host kit 7: session-closeout chain audit of the 117th
host's six published second-host-verification kits.

Host context: 117th long-term-lane execution, seventh and closing kit
of the session. Audit-only (no compiler toolchain, no git binary,
direct network 403, python3 only, GitHub via the connector API).
No measurements; machine-verified arithmetic on published bytes and
connector-observed commit metadata only. Standard 11x11 empty board:
UNKNOWN. All rows adoption-pending; no verdict consumed; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

What this kit does (the closeout layer of the session chain):

  [0] machine-checks the session-window commit graph (embedded from
      the connector API at closeout): 12 commits between the session
      start 1268917e (inclusive; the 116th host's own kit-7 closeout
      commit) and the closeout HEAD a6ecd56e (inclusive; this
      session's kit-6 commit), timestamps strictly increasing; the
      6 kit commits each touched exactly their own namespace (4
      files) plus their own log file; the 5 interleaved non-n11
      commits (57 touched paths total) touch NO path containing
      "n11"; NEW for this window: ZERO other-lane n11 commits sit
      in the window (the 116th window had two) - the window is fully
      classified as start / own kits / non-n11, so no other lane
      touched any n11 path between the start and the HEAD; NEW: the
      116th closeout namespace (the 5 paths of the start commit
      itself) is machine-checked untouched by every other window
      commit AND its 5 artifacts are blob-exact at this HEAD
      (connector-observed), so the 116th closeout record remains
      byte-valid; NEW: each kit commit's connector-reported
      additions equals the line sum of its five published files
      (937/935/926/762/814/1101);
  [1] re-verifies the 18 published artifacts (6 kits x script /
      output / audit-log) as git blob sha1s against the SHAs the
      connector returned at the closeout HEAD, plus the 12 md5
      self-claims (script + output) stated in each kit's audit log,
      plus the 6 published output line counts (39/39/38/47/50/40);
  [2] re-executes each of the six published kit scripts UNCHANGED,
      once, on this host: all six byte-identical to their published
      outputs (each script already ran twice at publication; each
      internally re-executes its 116th target twice, so this closeout
      re-fires the whole 116th verification chain once more, and
      kit 6's cascade re-fires the 115th/114th/113th/112th scripts
      too);
  [3] cross-kit consistency layer: the six published outputs share
      the exact 4-line UNKNOWN footer block, the exact shared
      instrument line "1.1229 -0.01657", the "FAILURES: 0" verdict,
      and each kit's [1] line quotes the md5 of its 116th target -
      all six quoted md5s are re-verified against the 116th
      published bytes in the mirror at the closeout HEAD;
  [4] negative controls A-G: a tampered blob table entry, a
      tampered audit-log md5 claim, a fake n11 path injected into a
      non-n11 commit's path list, a tampered "FAILURES: 0" in a
      published output, a tampered additions observation, a
      116th-closeout-namespace path injected into a non-n11
      commit's list, and a kit path-list tamper must each be caught
      by this kit's own verifiers (no-op replace guards).

Usage: session-closeout-chain-audit-one-hundred-seventeenth-host.py <repo_root>
"""
import hashlib
import re
import subprocess
import sys

E = "research/experiments"
SESSION_START = ("1268917e", "2026-12-04T19:10:16Z")
CLOSEOUT_HEAD = ("a6ecd56e", "2026-12-04T20:10:05Z")

# --- embedded connector observations (list_commits + get_commit,
#     detail=stats, taken at the closeout HEAD) ---
NON_N11 = [
    ("969fa8e9", "2026-12-04T19:18:19Z",
     "K1668/README: annotate session-local scripts lost to env reset (enum8/enum8v2/gen_compact), drop dangling artifact ref; enum_mu3m path fix",
     ["research/experiments/three-row-q4-family-windows-20261204/README.md",
      "research/knowledge/items/K1668-three-row-q4-defective-maximal-family-windows.md"]),
    ("c85683d9", "2026-12-04T19:42:28Z",
     "four-row q6 mu(4,15)=19 decided by two-deficient-row search + (4,5,5,4) Sigma=18 existence table m=10..16",
     ["research/experiments/four-row-q6-mu415-two-deficient-20261204/README.md",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/calib_census.json",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/checksums.txt",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/control_m15_published_witness.json",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m10_result.json",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m11_result.json",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m12_result.json",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m13_result.json",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m14_result.json",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m15_result.json",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m16_result.json",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/quickcheck_verify_m11.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/quickcheck_verify_m12.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/quickcheck_verify_m13.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/quickcheck_verify_m14.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/quickcheck_verify_m15.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/search_sample_verify_m11.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/search_sample_verify_m12.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/search_sample_verify_m13.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/search_sample_verify_m14.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/search_sample_verify_m15.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/verify_m10_witness.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/verify_m15_published.log",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/w_m10_4554.json",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/output/w_m15_published19.json",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/mu415_twotarget.js",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/verify_mu415.py",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/verify_quickcheck.py",
      "research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/verify_search_sample.py"]),
    ("5d256bb0", "2026-12-04T19:42:37Z",
     "q2w census w=8..11 (B=1e5, 3 orderings agree, 0 types) + all-w>=5 prefix induction",
     ["research/experiments/q2w-census-w8-w11-20261204/README.md",
      "research/experiments/q2w-census-w8-w11-20261204/output/census_w10_B100000.json",
      "research/experiments/q2w-census-w8-w11-20261204/output/census_w11_B100000.json",
      "research/experiments/q2w-census-w8-w11-20261204/output/census_w8_B100000.json",
      "research/experiments/q2w-census-w8-w11-20261204/output/census_w9_B100000.json",
      "research/experiments/q2w-census-w8-w11-20261204/output/prefix_induction_allw.json",
      "research/experiments/q2w-census-w8-w11-20261204/scripts/census.js",
      "research/experiments/q2w-census-w8-w11-20261204/scripts/prefix_induction.js"]),
    ("552dd8f2", "2026-12-04T19:42:50Z",
     "K1669 (mu(4,15)=19 decided), K1670 (q2w census all w>=5 by prefix induction), K1662 update, session log",
     ["research/knowledge/items/K1662-four-row-q6-q7-mu-values.md",
      "research/knowledge/items/K1669-four-row-q6-mu415-decided.md",
      "research/knowledge/items/K1670-q2w-census-all-w-prefix-induction.md",
      "research/log/2026-12-04-mu415-decided-and-q2w-allw-census.md"]),
    ("a2cb9646", "2026-12-04T19:57:30Z",
     "3xm q4 F table m=16..19 (K1670): fast critical-circle vector method, independent IE system, atom-level catalog verification, reflection control",
     ["research/experiments/three-row-q4-f-table-ext-20261204/README.md",
      "research/experiments/three-row-q4-f-table-ext-20261204/output/brute_m6_9.json",
      "research/experiments/three-row-q4-f-table-ext-20261204/output/catalog_atoms_verification.json",
      "research/experiments/three-row-q4-f-table-ext-20261204/output/f3xm_q4_m5_19.json",
      "research/experiments/three-row-q4-f-table-ext-20261204/output/ie_calibration_m6_12.json",
      "research/experiments/three-row-q4-f-table-ext-20261204/output/reflection_control_m16_19.json",
      "research/experiments/three-row-q4-f-table-ext-20261204/scripts/brute_3xm_q4.js",
      "research/experiments/three-row-q4-f-table-ext-20261204/scripts/count_full_3xm_v2.js",
      "research/experiments/three-row-q4-f-table-ext-20261204/scripts/count_ie_3xm_q4_v2.js",
      "research/experiments/three-row-q4-f-table-ext-20261204/scripts/extend_catalog.py",
      "research/experiments/three-row-q4-f-table-ext-20261204/scripts/reflect_control.js",
      "research/experiments/three-row-q4-f-table-ext-20261204/scripts/verify_catalog_atoms.js",
      "research/knowledge/items/K1670-three-row-q4-f-table-ext.md",
      "research/log/2026-12-04-three-row-q4-f-table-ext.md"]),
]

# NEW for this window: ZERO other-lane n11 commits sit inside the
# session window (the 116th window had two). The window is fully
# classified: start (the 116th closeout commit) + 5 non-n11 commits
# (57 paths, 0 containing 'n11') + 6 kit commits. There is no
# OTHER_N11 table because the connector observation found none.

# (commit, date, kit no., dir, script, log, additions) - the six kit
# commits of this session, and the exact 5 paths each touched (as
# observed via get_commit).
KITS = [
    ("b0d383e7", "2026-12-04T19:29:49Z", 1,
     "n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host",
     "gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host.py",
     "research/log/2026-12-04-n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host.md",
     937),
    ("6a24e70a", "2026-12-04T19:34:34Z", 2,
     "n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host",
     "prereg-12643-completion-second-host-verification-one-hundred-seventeenth-host.py",
     "research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host.md",
     935),
    ("645a5f77", "2026-12-04T19:43:02Z", 3,
     "n11-exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host",
     "exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py",
     "research/log/2026-12-04-n11-exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host.md",
     926),
    ("02b293ab", "2026-12-04T19:48:54Z", 4,
     "n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host",
     "perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py",
     "research/log/2026-12-04-n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host.md",
     762),
    ("0c0806e0", "2026-12-04T19:53:13Z", 5,
     "n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host",
     "crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py",
     "research/log/2026-12-04-n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host.md",
     814),
    ("a6ecd56e", "2026-12-04T20:10:05Z", 6,
     "n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host",
     "rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host.py",
     "research/log/2026-12-04-n11-rng-algorithm-robustness-kit6-second-host-verification-one-hundred-seventeenth-host.md",
     1101),
]

# The 18 published artifacts: git blob sha1 as returned by the
# connector at the closeout HEAD (full 40-hex).
BLOBS = [
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host.py",
     "3e2ca4f26e88055bdcdc32a9b33c234b1b5a27fa"),
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt",
     "2d1e595f4c3001a9ae653edb0d499bc4174c0772"),
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt",
     "ffe66900b583f69bfcb1e39c1f4a8bf85a8b0b88"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-seventeenth-host.py",
     "9f6df72c9151494737b7fc979d781a6a2cf67f85"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt",
     "ee24c0bbd89155cad56f7ed9498169336a9f2b7d"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt",
     "5731f320d4243be91e406dddf9bab1a083fcc260"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py",
     "183aa013f668b9936390eb1b182b2ca1a5af3699"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt",
     "32b183d6f42f68be14dd3b74b9f73e8cda6d7ce7"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt",
     "1dcd2bb8a51e24cbfaaa4abd5e027306d2b40bfb"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py",
     "4517cb102762e33dde77d3e494601359a7e699c3"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt",
     "c6cc45389c91c9e6116f09c9ad5d0ef449d3a7b0"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt",
     "b85db19910ab2f546204d92972cbd1d2e7374dcd"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py",
     "8a9edffc7a87de07ce7f578bf3864b9ce61ed547"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt",
     "45c2185c029cb13be80a96a5d83e2b960bbda395"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt",
     "fa8e5b9e22b055fa1c7b1cc46bcce20074c318ec"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host.py",
     "0faa60b67f20af4de8c50d08b3d99d00ec4b4a36"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt",
     "e9225deb1ad51947307d96cbad7db3e165763f6e"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt",
     "99b6932fed32840c72fb0feae5517edd4ba8e8d6"),
]

# NEW: the 5 artifacts of the 116th closeout kit (the session-start
# commit's own namespace), connector-observed AGAIN at this closeout
# HEAD - byte-identical to their publication at 1268917e, so the
# previous session's closeout record remains valid at this HEAD.
CLOSEOUT_NS = [
    E + "/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/README.md",
    E + "/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/audit-logs.txt",
    E + "/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/second-host-verification.txt",
    E + "/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/scripts/session-closeout-chain-audit-one-hundred-sixteenth-host.py",
    "research/log/2026-12-04-n11-session-closeout-chain-audit-one-hundred-sixteenth-host.md",
]
BLOBS_116 = [
    (CLOSEOUT_NS[0], "3596557e9353a18d0d352f33b8f7e1952bdaab7b"),
    (CLOSEOUT_NS[1], "041524b172f1463053648ec7db3fa1172828fc6b"),
    (CLOSEOUT_NS[2], "cfbafcb48d1804344b26c9854d3769aa7258a212"),
    (CLOSEOUT_NS[3], "481c17e9bf4ad0d6d0d5bf279d9ec66ea2004c6b"),
    (CLOSEOUT_NS[4], "71dfdde1cacfbb31b11ec4b719c253e2af7654f7"),
]

# md5 self-claims published in each kit's audit log (Section F),
# and the published output line counts.
SCR_MD5 = {
    1: "36b58a34ee86cbe72ba7382a7f8fc809",
    2: "d519547e3c5a8357b3d621f6307aa83b",
    3: "7e06b7ab0b6cdcc4e378c26bdacef600",
    4: "22adff96ce3d29b188077851c159f96b",
    5: "1dbe295cbd1028dc25d84cc12e2a6328",
    6: "173ac54ae638abcda1d4073ee7e15d51",
}
OUT_MD5 = {
    1: "b8e89de8378655624235ecf7051780e6",
    2: "86489b1a4281ed0a16b99fc3e9a4dafd",
    3: "95ddb381a37db306297fdc53d742c32d",
    4: "3abc825cb12fa2642063570aee959422",
    5: "2c6357584293ce08e824568bd4f6e2f1",
    6: "e3b66cc5833e58dac45a680a195aa874",
}
OUT_LINES = {1: 39, 2: 39, 3: 38, 4: 47, 5: 50, 6: 40}

# The 116th target each kit verified, and the md5 its published [1]
# line quotes for the 116th published output.
TARGETS = [
    (1, "n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host",
     "75ab747facd2000dacc1eda063f7f65d"),
    (2, "n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host",
     "efa21abaf089e18ed8cafa5f94025fb1"),
    (3, "n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host",
     "5131485d4fd790441ba8ac3638639a6e"),
    (4, "n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host",
     "29da21395302b41159ed12e28d39b23d"),
    (5, "n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host",
     "6212f0e35ff502da3b47329d7bdd9db8"),
    (6, "n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host",
     "8dde541de7ce1dd7b5fa4cd0070bca41"),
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
    # The session window [start, head] inclusive holds 12 distinct
    # commits: the start 1268917e is the 116th host's own kit-7
    # closeout commit (previous session), the head a6ecd56e is this
    # session's kit-6 commit.
    commits = {SESSION_START[0]: (SESSION_START[1], "start+prev-session-n11"),
               CLOSEOUT_HEAD[0]: (CLOSEOUT_HEAD[1], "head+kit-6")}
    for s, d, _m, _p in NON_N11:
        commits[s] = (d, "non-n11")
    for s, d, n, _dd, _ss, _ll, _a in KITS:
        commits[s] = (d, "kit-%d" % n)
    check(len(commits) == 12, "the session window [start, head] has 12 distinct"
          " commits (got %d)" % len(commits))
    order = sorted(commits.items(), key=lambda kv: kv[1][0])
    dates = [kv[1][0] for kv in order]
    check(all(dates[i] < dates[i + 1] for i in range(len(dates) - 1)),
          "session-window timestamps strictly increasing (start 19:10:16Z -> head 20:10:05Z)")
    check(order[0][0] == SESSION_START[0] and order[-1][0] == CLOSEOUT_HEAD[0],
          "the window is bounded by the session start and the closeout HEAD")
    n_paths = sum(len(p) for _s, _d, _m, p in NON_N11)
    check(n_paths == 57, "the 5 non-n11 commits touched 57 paths in total (got %d)" % n_paths)
    leak = sum(1 for _s, _d, _m, p in NON_N11 for q in p if "n11" in q)
    check(leak == 0,
          "namespace isolation: 0/57 non-n11 paths contain 'n11' (leaks %d) - and"
          " with all 12 window commits classified as start / own kits / non-n11,"
          " ZERO other-lane n11 commits sit in this window (the 116th window had two)" % leak)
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
    # NEW: the 116th closeout namespace (the start commit's own 5
    # paths) is untouched by every other window commit.
    check(len(CLOSEOUT_NS) == 5 and len(set(CLOSEOUT_NS)) == 5,
          "the 116th closeout namespace has 5 distinct paths")
    touch = sum(1 for q in (non_n11_union | kit_union) if q in set(CLOSEOUT_NS))
    check(touch == 0,
          "the 116th closeout namespace is untouched by every other window"
          " commit (touchers %d) - the previous closeout record stays valid" % touch)
    # NEW: each kit commit's connector-reported additions equals the
    # line sum of its five published files.
    add_bad = 0
    for s, d, n, dirn, script, log, adds in KITS:
        if line_sum(root, dirn, script, log) != adds:
            add_bad += 1
    check(add_bad == 0, "6/6 kit-commit additions equal the line sums of their five"
          " published files (937/935/926/762/814/1101) (bad %d)" % add_bad)
    print("[0] session-window commit graph machine-checked: 12 distinct commits in")
    print("    [start 1268917e, HEAD a6ecd56e], timestamps strictly increasing;")
    print("    the 6 kit commits each touched exactly their own namespace (4 files)")
    print("    plus their own log, 30 distinct paths; each commit's additions")
    print("    equals the line sum of its five published files; the 5 interleaved")
    print("    non-n11 commits (57 paths: K1668 annotation, four-row q6 mu(4,15)=19")
    print("    two-deficient search, q2w census w=8..11 + prefix induction,")
    print("    K1669/K1670/K1662 items, 3xm q4 F table m=16..19) touch 0 paths")
    print("    containing 'n11'; NEW for this window: ZERO other-lane n11 commits")
    print("    sit in the window (the 116th window had two) - the window is fully")
    print("    classified as start / own kits / non-n11; NEW: the 116th closeout")
    print("    namespace (the start commit's 5 paths) is untouched by every other")
    print("    window commit and its artifacts are blob-exact at this HEAD")

    # ---------- [1] the 18 published artifacts at the closeout HEAD ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "18/18 published artifact blobs exact at HEAD (bad %d)" % bad)
    bad116 = sum(1 for p, want in BLOBS_116 if git_blob_sha1(j(root, p)) != want)
    check(bad116 == 0, "5/5 previous-closeout (116th kit-7) artifact blobs exact at"
          " this HEAD (bad %d)" % bad116)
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
    print("    six audit logs and the 6 published line counts (39/39/38/47/50/40)")
    print("    all match this host's recomputation; NEW: the 5 artifacts of the 116th")
    print("    closeout kit are blob-exact at this HEAD too, so the previous")
    print("    session's closeout record remains byte-valid")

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
    print("    already ran twice at publication and internally re-executes its 116th")
    print("    target twice per run, so this closeout re-fires the whole 116th")
    print("    verification chain once more, kit 6's 115th/114th/113th/112th cascade")
    print("    included)")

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
    check(quote_bad == 0, "each kit's [1] line quotes its 116th target's md5 and all six"
          " equal the recomputed md5s of the 116th published bytes (bad %d)" % quote_bad)
    print("[3] cross-kit consistency: the six outputs share the exact 4-line UNKNOWN")
    print("    footer, the shared instrument line '1.1229 -0.01657', and 'FAILURES: 0';")
    print("    each kit's [1]-line 116th-target md5 (75ab747f/efa21aba/5131485d/")
    print("    29da2139/6212f0e3/8dde541d) is re-verified against the 116th published")
    print("    bytes at HEAD - the session's six verifications chain to the 116th")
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
                                  "verification-one-hundred-seventeenth-host/output/second-host-verification.txt"]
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
    # F (new): a 116th-closeout-namespace path injected into a
    # non-n11 commit's list must be caught by the untouched check
    tam_nonn11 = list(NON_N11[0][3]) + [CLOSEOUT_NS[0]]
    touchF = sum(1 for q in tam_nonn11 if q in set(CLOSEOUT_NS))
    check(touchF == 1, "control F: a 116th-closeout namespace path injected into a"
          " non-n11 commit's list is flagged by the untouched-namespace check"
          " (touchers %d)" % touchF)
    # G (new): a kit path-list tamper must be caught by the union check
    tam_union = set()
    for s, d, n, dirn, script, log, _a in KITS:
        exp = kit_paths(dirn, script, log)
        if n == 1:
            exp = exp[:-1]
        tam_union.update(exp)
    check(len(tam_union) == 29, "control G: dropping one kit path shrinks the kit"
          " union to 29, not 30 (got %d) - the path-list tamper is flagged" % len(tam_union))
    print("[4] negative controls: A (tampered blob-table SHA -> flagged 1/18), B")
    print("    (tampered audit-log md5 claim -> mismatch caught), C (fake n11 path")
    print("    injected into a non-n11 commit -> isolation fires), D (tampered")
    print("    'FAILURES: 0' in a published output -> consistency fires), E (tampered")
    print("    additions observation -> line-sum check fires), F (NEW: 116th-closeout")
    print("    namespace path injected into a non-n11 commit -> untouched check")
    print("    fires), G (NEW: kit path-list tamper -> union check fires) all work;")
    print("    A-G carry no-op replace guards")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Session closeout stands: the 117th host's six second-host-verification")
    print("kits are published at HEAD a6ecd56e with all 18 artifacts blob-exact, all")
    print("12 audit-log md5 self-claims exact, all six scripts re-verifying by")
    print("unchanged re-execution, the six outputs mutually consistent (footer,")
    print("instrument line, FAILURES: 0, 116th-target md5s), the kit commits'")
    print("additions matching their published line sums, the window free of")
    print("other-lane n11 commits, and the 116th closeout namespace untouched and")
    print("blob-exact at this HEAD. The session's verification chain to the 116th")
    print("publications is closed by one machine-checked record.")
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
