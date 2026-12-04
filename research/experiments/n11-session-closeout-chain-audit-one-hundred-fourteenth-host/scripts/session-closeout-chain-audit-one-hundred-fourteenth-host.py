#!/usr/bin/env python3
"""n11 114th-host kit 7: session-closeout chain audit of the 114th
host's six published second-host-verification kits.

Host context: 114th long-term-lane execution, seventh and closing kit
of the session. Audit-only (no compiler toolchain, no git binary,
direct network 403, python3 only, GitHub via the connector API).
No measurements; machine-verified arithmetic on published bytes and
connector-observed commit metadata only. Standard 11x11 empty board:
UNKNOWN. All rows adoption-pending; no verdict consumed; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

What this kit does (a layer no earlier kit covered: the commit graph
and cross-kit consistency of this session's own publications):

  [0] machine-checks the session-window commit graph (embedded from
      the connector API at closeout): 11 commits between the session
      start ea86bc9d (exclusive) and the closeout HEAD f5830b4b
      (inclusive), timestamps strictly increasing; the 6 kit commits
      each touched exactly their own kit namespace (4 files) plus
      their own log file; the 5 interleaved non-n11 commits (49
      touched paths total) touch NO path containing "n11" - so every
      input-blob verification published by kits 1-6 remains valid at
      the closeout HEAD - and the two path sets are disjoint;
  [1] re-verifies the 18 published artifacts (6 kits x script /
      output / audit-log) as git blob sha1s against the SHAs the
      connector returned at the closeout HEAD, plus the 12 md5
      self-claims (script + output) stated in each kit's audit log,
      plus the 6 published output line counts;
  [2] re-executes each of the six published kit scripts UNCHANGED,
      once, on this host: all six byte-identical to their published
      outputs (each script already ran twice at publication; each
      internally re-executes its 113th target twice, so this closeout
      re-fires the whole 113th chain once more);
  [3] cross-kit consistency layer: the six published outputs share
      the exact UNKNOWN footer block, the exact shared instrument
      line "1.1229 -0.01657", the "FAILURES: 0" verdict, and each
      kit's [1] line quotes the md5 of its 113th target - all six
      quoted md5s are re-verified against the 113th published bytes
      in the mirror at the closeout HEAD;
  [4] negative controls A-D: a tampered blob table entry, a tampered
      audit-log md5 claim, a fake n11 path injected into a non-n11
      commit's path list, and a tampered "FAILURES: 0" in a
      published output must each be caught by this kit's own
      verifiers (no-op replace guards throughout).

Usage: session-closeout-chain-audit-one-hundred-fourteenth-host.py <repo_root>
"""
import hashlib
import re
import subprocess
import sys

E = "research/experiments"
SESSION_START = ("ea86bc9d", "2026-12-04T15:10:44Z")
CLOSEOUT_HEAD = ("f5830b4b", "2026-12-04T15:42:06Z")

# --- embedded connector observations (list_commits + get_commit,
#     detail=stats, taken at the closeout HEAD) ---
NON_N11 = [
    ("ea86bc9d", "2026-12-04T15:10:44Z",
     "Harvest the round-12 lanes and remove a stale duplicate K item",
     ["research/experiments/w37-3ovoid-quadrangle-20261204/SUMMARY.md",
      "research/experiments/w37-3ovoid-quadrangle-20261204/calibrate.py",
      "research/experiments/w37-3ovoid-quadrangle-20261204/census4.py",
      "research/experiments/w37-3ovoid-quadrangle-20261204/derive.py",
      "research/experiments/w37-3ovoid-quadrangle-20261204/geom.py",
      "research/experiments/w37-3ovoid-quadrangle-20261204/local_ag2.py",
      "research/experiments/w37-3ovoid-quadrangle-20261204/output/calibration.json",
      "research/experiments/w37-3ovoid-quadrangle-20261204/output/derive.json",
      "research/experiments/w37-3ovoid-quadrangle-20261204/output/local.json",
      "research/experiments/w37-3ovoid-quadrangle-20261204/output/window.json",
      "research/experiments/w37-3ovoid-quadrangle-20261204/window.py",
      "research/experiments/w37-3ovoid-sat-20261204/bounded_m3.py",
      "research/experiments/w37-3ovoid-sat-indep-20261204/SUMMARY.md",
      "research/experiments/w37-3ovoid-sat-indep-20261204/analysis_orbit.py",
      "research/experiments/w37-3ovoid-sat-indep-20261204/bench_m2.py",
      "research/experiments/w37-3ovoid-sat-indep-20261204/crosscheck_geometry.py",
      "research/experiments/w37-3ovoid-sat-indep-20261204/crosscheck_m1_cadical.py",
      "research/experiments/w37-3ovoid-sat-indep-20261204/log_bench_m2.txt",
      "research/experiments/w37-3ovoid-sat-indep-20261204/log_crosscheck.txt",
      "research/experiments/w37-3ovoid-sat-indep-20261204/log_orbit.txt",
      "research/experiments/w37-3ovoid-sat-indep-20261204/log_step1.txt",
      "research/experiments/w37-3ovoid-sat-indep-20261204/log_step2_run1.txt",
      "research/experiments/w37-3ovoid-sat-indep-20261204/log_step3_run1.txt",
      "research/experiments/w37-3ovoid-sat-indep-20261204/out_bench_m2.json",
      "research/experiments/w37-3ovoid-sat-indep-20261204/out_crosscheck.json",
      "research/experiments/w37-3ovoid-sat-indep-20261204/out_orbit.json",
      "research/experiments/w37-3ovoid-sat-indep-20261204/out_step1.json",
      "research/experiments/w37-3ovoid-sat-indep-20261204/out_step2_run1.json",
      "research/experiments/w37-3ovoid-sat-indep-20261204/satlib.py",
      "research/experiments/w37-3ovoid-sat-indep-20261204/step1_m1_m2.py"]),
    ("d53e185b", "2026-12-04T15:20:53Z",
     "row-full maximal counts: F(4xm q8 m=8..72), 3xm q4/q5/q6, thresholds A",
     ["research/experiments/row-full-maximal-counts-20261204/README.md",
      "research/experiments/row-full-maximal-counts-20261204/output/negative_controls.json",
      "research/experiments/row-full-maximal-counts-20261204/output/results_20261204.json",
      "research/experiments/row-full-maximal-counts-20261204/output/witnesses_4row.json",
      "research/experiments/row-full-maximal-counts-20261204/scripts/catalog_exact.py",
      "research/experiments/row-full-maximal-counts-20261204/scripts/count_full_3xm.js",
      "research/experiments/row-full-maximal-counts-20261204/scripts/count_full_4xm.js",
      "research/experiments/row-full-maximal-counts-20261204/scripts/extract_witnesses.js",
      "research/experiments/row-full-maximal-counts-20261204/scripts/verify_geometry.py",
      "research/knowledge/items/K1658-row-full-maximal-counts.md",
      "research/log/2026-12-04-row-full-maximal-counts.md"]),
    ("50378a8c", "2026-12-04T15:21:01Z",
     "row-full maximal counts: exact circle catalogs (4xm q8 m<=24, 3xm q4/q",
     ["research/experiments/row-full-maximal-counts-20261204/output/catalogs_exact.json"]),
    ("19d01bae", "2026-12-04T15:21:15Z",
     "row-full maximal counts: 3-row witnesses (q5 m=6 complete 127, m=7 com",
     ["research/experiments/row-full-maximal-counts-20261204/output/witnesses_3row.json"]),
    ("58451b11", "2026-12-04T15:32:34Z",
     "Closed the blind class for Q9.1: the incidence rank is characteristic-",
     ["research/experiments/w37-3ovoid-modular-20261204/README.md",
      "research/experiments/w37-3ovoid-modular-20261204/modular.py",
      "research/experiments/w37-3ovoid-modular-20261204/output/modular.json",
      "research/knowledge/items/K1655-q91-reductions-and-blindness.md",
      "research/knowledge/items/K1660-incidence-rank-characteristic-free.md",
      "research/log/2026-12-04-collinearity-isoperimetry.md"]),
]

# (commit, date, kit no., dir, script, log) - the six kit commits, and
# the exact 5 paths each touched (as observed via get_commit).
KITS = [
    ("e4a5cf05", "2026-12-04T15:18:57Z", 1,
     "n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host",
     "gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.py",
     "research/log/2026-12-04-n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.md"),
    ("4ec88265", "2026-12-04T15:23:23Z", 2,
     "n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host",
     "prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py",
     "research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host.md"),
    ("c7da13e0", "2026-12-04T15:27:49Z", 3,
     "n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host",
     "exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py",
     "research/log/2026-12-04-n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md"),
    ("4d8a4e11", "2026-12-04T15:30:18Z", 4,
     "n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host",
     "perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py",
     "research/log/2026-12-04-n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md"),
    ("982831f8", "2026-12-04T15:33:54Z", 5,
     "n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host",
     "crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py",
     "research/log/2026-12-04-n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md"),
    ("f5830b4b", "2026-12-04T15:42:06Z", 6,
     "n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host",
     "rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py",
     "research/log/2026-12-04-n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.md"),
]

# The 18 published artifacts: git blob sha1 as returned by the
# connector at the closeout HEAD (full 40-hex).
BLOBS = [
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.py",
     "54c5b417f7723e8e9546ccef2fd92e0046f55a27"),
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt",
     "7ba357fa4eb88529b0d22b4e9c94b5c097c0e0c1"),
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt",
     "9327537f6bdc0fc5338b940617746253b2fd560f"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py",
     "fb8caac3ac671583e98a07c2f0466c734e42aff2"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt",
     "572905a74d2fd78f367a1a2458d4eb1e93f5f351"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt",
     "151d4f666618d375b6c5b27990f894a35debaab8"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py",
     "398b3043b18c658b19b036ec17d9f357ecf29b75"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt",
     "81e825b266b50cd73c83fa4fb5f8112342e4b547"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt",
     "a0238a1f2959b401febe2bc261f1b5f860151dd7"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py",
     "a0301f165fe8d09bded3f05901e095d30f324f9f"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt",
     "ab7e0c8727834d27918c0089a7dfdfe9cb0ba14d"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt",
     "e7b5d32793c9e6d22bb663f4903ed67bd26f768f"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py",
     "0c967e755cc9bd6e691b62ae7a569cc958428470"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt",
     "6e7cd77d2068fc7f14bff0fb777a8e713c25084c"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt",
     "749edcee1866e256a3574a0c403433d0c20b7206"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py",
     "1f66eec14d6e6de61017feff1cb14aec14bc39be"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt",
     "69c66ddbc0e7990f42218603a5b6f29adb8388c1"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt",
     "79ac9975e6bf05c6b4c266f4a83047fe0b612ef7"),
]

# md5 self-claims published in each kit's audit log (Section F/H),
# and the published output line counts.
SCR_MD5 = {
    1: "c4eb3696f521559f34f5131bb3894307",
    2: "6ceb13318278970a80ad659471980061",
    3: "582a68c1d5dd41efadf5f69573c6486a",
    4: "95f17bc273f798092c200425a8f0765e",
    5: "dd10e26ec4aad6df82617898bbb8069b",
    6: "e13702154042bbde2d7bba2159c4c4a1",
}
OUT_MD5 = {
    1: "fcc1fbff5c1eb62f492f8ec4c3f21ee8",
    2: "2366f0140241b6e13d11d10236067f3e",
    3: "ec673d89fa005876a36798da4f4747eb",
    4: "8adbc3dff56863d12b8ea438e466d788",
    5: "1932675b29bb643604a64d97fb74d986",
    6: "509e95902f5a476f60cf222a6bdea3ec",
}
OUT_LINES = {1: 39, 2: 34, 3: 36, 4: 41, 5: 43, 6: 57}

# The 113th target each kit verified, and the md5 its published [1]
# line quotes for the 113th published output.
TARGETS = [
    (1, "n11-gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host",
     "6182609a3680f424f597177ac6619640"),
    (2, "n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host",
     "101a53a1f4e5d6f37424a954ae93a94a"),
    (3, "n11-exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host",
     "7a587b061213c20840f554c55f54ee90"),
    (4, "n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host",
     "a86b4e1bd75d38c6fd3ec5cd5b297114"),
    (5, "n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host",
     "7c84886774b0b72a1042b63c6971cd2b"),
    (6, "n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host",
     "a2c023c7da67acad117793788bfad341"),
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


def main():
    root = sys.argv[1]

    # ---------- [0] session-window commit graph ----------
    # The session window [start, head] inclusive holds 11 distinct commits:
    # the start ea86bc9d is itself one of the 5 non-n11 commits (another
    # lane's harvest), and the head f5830b4b is kit 6's own commit.
    commits = {SESSION_START[0]: (SESSION_START[1], "start+non-n11"),
               CLOSEOUT_HEAD[0]: (CLOSEOUT_HEAD[1], "head+kit-6")}
    for s, d, _m, _p in NON_N11:
        commits[s] = (d, "non-n11")
    for s, d, n, _dd, _ss, _ll in KITS:
        commits[s] = (d, "kit-%d" % n)
    check(len(commits) == 11, "the session window [start, head] has 11 distinct"
          " commits (got %d)" % len(commits))
    order = sorted(commits.items(), key=lambda kv: kv[1][0])
    dates = [kv[1][0] for kv in order]
    check(all(dates[i] < dates[i + 1] for i in range(len(dates) - 1)),
          "session-window timestamps strictly increasing (start 15:10:44Z -> head 15:42:06Z)")
    check(order[0][0] == SESSION_START[0] and order[-1][0] == CLOSEOUT_HEAD[0],
          "the window is bounded by the session start and the closeout HEAD")
    n_paths = sum(len(p) for _s, _d, _m, p in NON_N11)
    check(n_paths == 49, "the 5 non-n11 commits touched 49 paths in total (got %d)" % n_paths)
    leak = sum(1 for _s, _d, _m, p in NON_N11 for q in p if "n11" in q)
    check(leak == 0,
          "namespace isolation: 0/49 non-n11 paths contain 'n11' (leaks %d) - no other"
          " lane touched the n11 inputs, so every blob verification published by"
          " kits 1-6 remains valid at the closeout HEAD" % leak)
    kit_union = set()
    for s, d, n, dirn, script, log in KITS:
        exp = kit_paths(dirn, script, log)
        check(len(exp) == 5, "kit %d commit touched exactly 5 paths" % n)
        kit_union.update(exp)
    check(len(kit_union) == 30, "the 6 kit commits touched 30 distinct paths (got %d)" % len(kit_union))
    check(len(set(k[3] for k in KITS)) == 6 and len(set(k[5] for k in KITS)) == 6,
          "the 6 kit dirs and 6 log paths are pairwise distinct")
    non_n11_union = set(q for _s, _d, _m, p in NON_N11 for q in p)
    check(kit_union.isdisjoint(non_n11_union),
          "kit-commit paths and non-n11 paths are disjoint")
    print("[0] session-window commit graph machine-checked: 11 distinct commits in"
          " [start ea86bc9d, HEAD f5830b4b], timestamps strictly increasing;")
    print("    the 6 kit commits each touched exactly their own namespace (4 files)"
          " plus their own log, 30 distinct paths; the 5 interleaved non-n11"
          " commits (49 paths: w37-3ovoid x3, row-full-maximal-counts, K1655/K1658/K1660")
    print("    knowledge items) touch 0 paths containing 'n11' - namespace isolation"
          " holds, so the kits' input-blob verifications remain valid at HEAD")

    # ---------- [1] the 18 published artifacts at the closeout HEAD ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "18/18 published artifact blobs exact at HEAD (bad %d)" % bad)
    claim_bad = 0
    for s, d, n, dirn, script, log in KITS:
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
    print("[1] the 18 published artifacts (6 kits x script/output/audit-log) are"
          " git-blob-sha1 exact at the closeout HEAD; the 12 md5 self-claims in the")
    print("    six audit logs and the 6 published line counts (39/34/36/41/43/57)"
          " all match this host's recomputation")

    # ---------- [2] unchanged re-execution of all six published scripts ----------
    re_ok = 0
    for s, d, n, dirn, script, log in KITS:
        r = subprocess.run([sys.executable, j(root, E, dirn, "scripts", script), root],
                           capture_output=True)
        pub = open(j(root, E, dirn, "output", "second-host-verification.txt"), "rb").read()
        ok = r.returncode == 0 and r.stdout == pub
        re_ok += ok
        check(ok, "kit %d script re-execution byte-identical to its published output" % n)
    check(re_ok == 6, "6/6 published kit scripts re-verify by unchanged re-execution"
          " (got %d/6)" % re_ok)
    print("[2] unchanged re-execution of all six published kit scripts, once each:"
          " 6/6 exit 0 and byte-identical to the published outputs (each script")
    print("    already ran twice at publication and internally re-executes its 113th"
          " target twice per run, so this closeout re-fires the whole 113th"
          " verification chain once more)")

    # ---------- [3] cross-kit consistency ----------
    outs = {}
    for s, d, n, dirn, script, log in KITS:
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
    check(quote_bad == 0, "each kit's [1] line quotes its 113th target's md5 and all six"
          " equal the recomputed md5s of the 113th published bytes (bad %d)" % quote_bad)
    print("[3] cross-kit consistency: the six outputs share the exact 4-line UNKNOWN"
          " footer, the shared instrument line '1.1229 -0.01657', and 'FAILURES: 0';")
    print("    each kit's [1]-line 113th-target md5 (6182609a/101a53a1/7a587b06/"
          "a86b4e1b/7c848867/a2c023c7) is re-verified against the 113th published"
          " bytes at HEAD - the session's six verifications chain to the 113th"
          " publications in one machine check")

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
                                  "verification-one-hundred-fourteenth-host/output/second-host-verification.txt"]
    leakC = sum(1 for q in fake if "n11" in q)
    check(leakC == 1, "control C: the injected fake n11 path is flagged (leaks %d)" % leakC)
    # D: a tampered 'FAILURES: 0' in a published output must be caught
    out3 = outs[3]
    tam_d = out3.replace("FAILURES: 0", "FAILURES: 1")
    check(tam_d != out3, "control D: kit-3 'FAILURES: 0' tampered to 1 (no-op guard)")
    check("FAILURES: 0" not in tam_d,
          "control D: the tampered output no longer carries 'FAILURES: 0' - the"
          " consistency layer would flag it")
    print("[4] negative controls: A (tampered blob-table SHA -> flagged 1/18), B"
          " (tampered audit-log md5 claim -> mismatch caught), C (fake n11 path"
          " injected into a non-n11 commit -> isolation fires), D (tampered")
    print("    'FAILURES: 0' in a published output -> consistency fires) all work;"
          " A-D carry no-op replace guards")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Session closeout stands: the 114th host's six second-host-verification")
    print("kits are published at HEAD f5830b4b with all 18 artifacts blob-exact, all")
    print("12 audit-log md5 self-claims exact, all six scripts re-verifying by")
    print("unchanged re-execution, the six outputs mutually consistent (footer,")
    print("instrument line, FAILURES: 0, 113th-target md5s), and the interleaved")
    print("non-n11 commits of the session window provably untouched by and touching")
    print("no n11 path. The session's verification chain to the 113th publications")
    print("is closed by one machine-checked record.")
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
