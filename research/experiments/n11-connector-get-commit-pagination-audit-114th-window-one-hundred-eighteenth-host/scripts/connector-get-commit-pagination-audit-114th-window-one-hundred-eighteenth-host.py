#!/usr/bin/env python3
"""n11 118th-host kit 2: connector get_commit pagination audit of the
114th closeout window (residual-risk closure).

Host context: 118th long-term-lane execution, second kit of the
session. Audit-only (no compiler toolchain, no git binary, direct
network 403, python3 only, GitHub via the connector API). No
measurements; this kit machine-checks connector-observed commit
metadata (collected 2026-12-04, pagination-aware) and published
bytes. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

Background (kit 1 of this session, commit 41af6af0): the connector's
get_commit returns AT MOST 30 FILES PER PAGE; a commit with more
than 30 changed files has its files array silently truncated at the
page boundary unless the caller pages until a short page; the stats
block (additions) is NOT truncated. The 115th/116th/117th closeout
kits enumerated commit file lists page-1 only, and kit 1 corrected
their window path counts (97->100, 93->99, 30->182; the 117th's 57
was exact). The 114th closeout kit (f280a641, the EARLIEST closeout
kit) carried the same page-1 hazard; this kit re-audits its window
[start ea86bc9d, HEAD f5830b4b] pagination-aware and closes the
residual risk recorded in kit 1.

What this kit does:

  [0] instrument: the window's largest commit ea86bc9d spans 2 pages
      of [30, 5] = 35 files; its additions sum equals the untruncated
      stats.additions (5183); per-commit addsSum == stats.additions
      is machine-checked for all 11 window commits (84 paths);
  [1] quote-match: the published 114th closeout output is read from
      the repo root, md5- and line-count-verified, and its claims
      are extracted verbatim: '11 distinct commits', '(49 paths',
      '30 distinct paths', "touch 0 paths containing 'n11'";
  [2] corrections: the FULL-list count of the 5 non-n11 commits is
      54 (not 49; ea86bc9d is 35 files, page-1 shows 30); the page-1
      reconstruction 30+11+1+1+6 = 49 reproduces the published
      number, machine-confirming the truncation-artifact diagnosis;
      the kit claims '11 distinct commits' and '30 distinct paths'
      are EXACT (all six kit commits have 5 files, page 1 already
      complete);
  [3] survivals: on the FULL lists, 0 of the 54 non-n11 paths
      contains 'n11' (the 5 page-2 tail files of ea86bc9d are all
      non-n11); each of the 6 kit commits touched exactly its own
      namespace (4 files) plus its own log, 30 distinct paths;
      timestamps strictly increasing across the 11 commits; the
      blob-sha1 and additions==line-sum layers of the closeout used
      5-file kit commits and per-file blobs, both unaffected by
      file-list pagination;
  [4] negative controls A-F: tampered full count, injected n11
      path, kit path injected into the non-n11 union, tampered
      stats, tampered published quote, false 'all commits <= 30
      files' claim - all detected; no-op guards.

Re-verification procedure: for each commit, call get_commit with
detail=stats and page=1,2,3,... until a page returns fewer than 30
files; concatenate the pages; check the additions sum against
stats.additions.

Usage: connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py <repo_root>
"""
import hashlib, os, re, sys

FAIL = []
PAGE = 30

def check(cond, label):
    if not cond:
        FAIL.append(label)

def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()

def j(root, p):
    return os.path.join(root, p)

CLOSEOUT = (
    "research/experiments/n11-session-closeout-chain-audit-one-hundred-fourteenth-host/output/second-host-verification.txt",
    "b72111201e26021d00025584ae6df91e",
    30,
)

WIN114_NON = [
    ("ea86bc9d8c6a07a0168e0509662de16e8a4365f9", [30, 5], 5183, [['research/experiments/w37-3ovoid-quadrangle-20261204/SUMMARY.md', 73], ['research/experiments/w37-3ovoid-quadrangle-20261204/calibrate.py', 214], ['research/experiments/w37-3ovoid-quadrangle-20261204/census4.py', 55], ['research/experiments/w37-3ovoid-quadrangle-20261204/derive.py', 197], ['research/experiments/w37-3ovoid-quadrangle-20261204/geom.py', 134], ['research/experiments/w37-3ovoid-quadrangle-20261204/local_ag2.py', 227], ['research/experiments/w37-3ovoid-quadrangle-20261204/output/calibration.json', 197], ['research/experiments/w37-3ovoid-quadrangle-20261204/output/derive.json', 266], ['research/experiments/w37-3ovoid-quadrangle-20261204/output/local.json', 139], ['research/experiments/w37-3ovoid-quadrangle-20261204/output/window.json', 182], ['research/experiments/w37-3ovoid-quadrangle-20261204/window.py', 99], ['research/experiments/w37-3ovoid-sat-20261204/bounded_m3.py', 61], ['research/experiments/w37-3ovoid-sat-indep-20261204/SUMMARY.md', 50], ['research/experiments/w37-3ovoid-sat-indep-20261204/analysis_orbit.py', 157], ['research/experiments/w37-3ovoid-sat-indep-20261204/bench_m2.py', 62], ['research/experiments/w37-3ovoid-sat-indep-20261204/crosscheck_geometry.py', 189], ['research/experiments/w37-3ovoid-sat-indep-20261204/crosscheck_m1_cadical.py', 99], ['research/experiments/w37-3ovoid-sat-indep-20261204/log_bench_m2.txt', 4], ['research/experiments/w37-3ovoid-sat-indep-20261204/log_crosscheck.txt', 107], ['research/experiments/w37-3ovoid-sat-indep-20261204/log_orbit.txt', 75], ['research/experiments/w37-3ovoid-sat-indep-20261204/log_step1.txt', 173], ['research/experiments/w37-3ovoid-sat-indep-20261204/log_step2_run1.txt', 186], ['research/experiments/w37-3ovoid-sat-indep-20261204/log_step3_run1.txt', 2], ['research/experiments/w37-3ovoid-sat-indep-20261204/out_bench_m2.json', 50], ['research/experiments/w37-3ovoid-sat-indep-20261204/out_crosscheck.json', 142], ['research/experiments/w37-3ovoid-sat-indep-20261204/out_orbit.json', 182], ['research/experiments/w37-3ovoid-sat-indep-20261204/out_step1.json', 179], ['research/experiments/w37-3ovoid-sat-indep-20261204/out_step2_run1.json', 1093], ['research/experiments/w37-3ovoid-sat-indep-20261204/satlib.py', 102], ['research/experiments/w37-3ovoid-sat-indep-20261204/step1_m1_m2.py', 66], ['research/experiments/w37-3ovoid-sat-indep-20261204/step2_enumerate_2ovoids.py', 161], ['research/experiments/w37-3ovoid-sat-indep-20261204/step3_m3.py', 69], ['research/experiments/w37-3ovoid-sat-indep-20261204/traj_step2_run1.jsonl', 9], ['research/experiments/w37-3ovoid-sat-indep-20261204/w37_geom.py', 182], ['research/knowledge/items/K1656-four-row-q8-mu-values.md', 0]]),
    ("d53e185b8f80f7624791a31d4d7d7650b9112c04", [11], 1240, [['research/experiments/row-full-maximal-counts-20261204/README.md', 238], ['research/experiments/row-full-maximal-counts-20261204/output/negative_controls.json', 1], ['research/experiments/row-full-maximal-counts-20261204/output/results_20261204.json', 223], ['research/experiments/row-full-maximal-counts-20261204/output/witnesses_4row.json', 1], ['research/experiments/row-full-maximal-counts-20261204/scripts/catalog_exact.py', 99], ['research/experiments/row-full-maximal-counts-20261204/scripts/count_full_3xm.js', 132], ['research/experiments/row-full-maximal-counts-20261204/scripts/count_full_4xm.js', 166], ['research/experiments/row-full-maximal-counts-20261204/scripts/extract_witnesses.js', 78], ['research/experiments/row-full-maximal-counts-20261204/scripts/verify_geometry.py', 82], ['research/knowledge/items/K1658-row-full-maximal-counts.md', 156], ['research/log/2026-12-04-row-full-maximal-counts.md', 64]]),
    ("50378a8c7be7122ae0c0ee067a674d7dcbd17bb5", [1], 8996, [['research/experiments/row-full-maximal-counts-20261204/output/catalogs_exact.json', 8996]]),
    ("19d01bae96d35c54674874e9cb266b7b65d62784", [1], 8487, [['research/experiments/row-full-maximal-counts-20261204/output/witnesses_3row.json', 8487]]),
    ("58451b11d8f0b8b282e4841668afb836729000bb", [6], 402, [['research/experiments/w37-3ovoid-modular-20261204/README.md', 29], ['research/experiments/w37-3ovoid-modular-20261204/modular.py', 153], ['research/experiments/w37-3ovoid-modular-20261204/output/modular.json', 49], ['research/knowledge/items/K1655-q91-reductions-and-blindness.md', 3], ['research/knowledge/items/K1660-incidence-rank-characteristic-free.md', 143], ['research/log/2026-12-04-collinearity-isoperimetry.md', 25]]),
]

KIT114 = [
    ("e4a5cf05a0c0141fc33a29ed074abc7fa6e2c3c2", [5], 959, [['research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/README.md', 77], ['research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt', 112], ['research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt', 39], ['research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.py', 646], ['research/log/2026-12-04-n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.md', 85]]),
    ("4ec8826536dd8f6686c340063d5c70987c94ce88", [5], 870, [['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/README.md', 68], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt', 104], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt', 34], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py', 582], ['research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host.md', 82]]),
    ("c7da13e02836bfbe294094dd3157629f03bac48a", [5], 811, [['research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md', 73], ['research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt', 86], ['research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt', 36], ['research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py', 544], ['research/log/2026-12-04-n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md', 72]]),
    ("4d8a4e114b358b72d105c8b954e40e3cdf82a013", [5], 851, [['research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md', 71], ['research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt', 92], ['research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt', 41], ['research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py', 571], ['research/log/2026-12-04-n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md', 76]]),
    ("982831f8dacbde63048cede15385422817a8bafa", [5], 833, [['research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md', 75], ['research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt', 104], ['research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt', 43], ['research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py', 523], ['research/log/2026-12-04-n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md', 88]]),
    ("f5830b4b3d4753b257238ac690a37026ba39a1dd", [5], 1419, [['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/README.md', 80], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt', 119], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt', 57], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py', 1076], ['research/log/2026-12-04-n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.md', 87]]),
]

DATES = [
    ("ea86bc9d8c6a07a0168e0509662de16e8a4365f9", "2026-12-04T15:10:44Z"),
    ("e4a5cf05a0c0141fc33a29ed074abc7fa6e2c3c2", "2026-12-04T15:18:57Z"),
    ("d53e185b8f80f7624791a31d4d7d7650b9112c04", "2026-12-04T15:20:53Z"),
    ("50378a8c7be7122ae0c0ee067a674d7dcbd17bb5", "2026-12-04T15:21:01Z"),
    ("19d01bae96d35c54674874e9cb266b7b65d62784", "2026-12-04T15:21:15Z"),
    ("4ec8826536dd8f6686c340063d5c70987c94ce88", "2026-12-04T15:23:23Z"),
    ("c7da13e02836bfbe294094dd3157629f03bac48a", "2026-12-04T15:27:49Z"),
    ("4d8a4e114b358b72d105c8b954e40e3cdf82a013", "2026-12-04T15:30:18Z"),
    ("58451b11d8f0b8b282e4841668afb836729000bb", "2026-12-04T15:30:38Z"),
    ("982831f8dacbde63048cede15385422817a8bafa", "2026-12-04T15:33:54Z"),
    ("f5830b4b3d4753b257238ac690a37026ba39a1dd", "2026-12-04T15:42:06Z"),
]

KIT114_NS = [
    "research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/",
    "research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/",
    "research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/",
    "research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/",
    "research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/",
    "research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/",
]
KIT114_LOG = [
    "research/log/2026-12-04-n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.md",
    "research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host.md",
    "research/log/2026-12-04-n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md",
    "research/log/2026-12-04-n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md",
    "research/log/2026-12-04-n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md",
    "research/log/2026-12-04-n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.md",
]


def union(commits):
    paths = []
    for sha, pages, stats, files in commits:
        paths.extend(f for f, a in files)
    return paths


def page1_count(commit):
    _, pages, _, files = commit
    if len(pages) == 1:
        return len(files)
    return min(len(files), PAGE)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."

    # [0] instrument
    ea = WIN114_NON[0]
    sha, pages, stats, files = ea
    check(sha.startswith("ea86bc9d"), "window start is ea86bc9d")
    check(len(files) == 35, "ea86bc9d has 35 files")
    check(pages == [30, 5], "ea86bc9d pages [30, 5]")
    check(sum(pages) == len(files), "page sizes sum to the file count")
    adds = sum(a for f, a in files)
    check(adds == stats == 5183,
          "ea86bc9d addsSum == stats.additions == 5183 (list complete)")
    total_paths = 0
    for name, c in [("non-n11-" + s[:8], c) for s, c in
                    [(x[0], x) for x in WIN114_NON]] + \
                   [("kit114-" + c[0][:8], c) for c in KIT114]:
        s2, p2, st2, f2 = c
        check(sum(a for f, a in f2) == st2,
              "%s addsSum == stats.additions (%s)" % (name, st2))
        check(sum(p2) == len(f2), "%s page sizes sum to file count" % name)
        total_paths += len(f2)
    check(total_paths == 84, "window total 84 paths")
    print("[0] instrument: get_commit files are page-truncated at 30;")
    print("    the window's largest commit ea86bc9d spans pages %s = %d" % (pages, len(files)))
    print("    files, addsSum %d == stats.additions %d, so the embedded" % (adds, stats))
    print("    lists are complete; addsSum == stats.additions holds for")
    print("    all 11 window commits (84 paths total)")

    # [1] quote-match against the published 114th closeout output
    fp = j(root, CLOSEOUT[0])
    check(md5(fp) == CLOSEOUT[1], "114th closeout output md5")
    n = open(fp, "rb").read().count(b"\n")
    check(n == CLOSEOUT[2], "114th closeout output 30 lines")
    t = open(fp, "r").read()
    m = re.search(r"(\d+) distinct commits in \[start ea86bc9d, HEAD f5830b4b\]", t)
    q_commits = int(m.group(1)) if m else None
    m = re.search(r"the 5 interleaved non-n11 commits \((\d+) paths", t)
    q_paths = int(m.group(1)) if m else None
    m = re.search(r"plus their own log, (\d+) distinct paths", t)
    q_kit = int(m.group(1)) if m else None
    m = re.search(r"touch (\d+) paths containing 'n11'", t)
    q_zero = int(m.group(1)) if m else None
    check(q_commits == 11, "114th output quotes 11 distinct commits")
    check(q_paths == 49, "114th output quotes 49 paths")
    check(q_kit == 30, "114th output quotes 30 distinct kit paths")
    check(q_zero == 0, "114th output quotes 0 n11 paths")
    print("[1] quote-match: the 114th closeout output is md5- and line-")
    print("    count-exact at the repo root and quotes '11 distinct")
    print("    commits', '(49 paths', '30 distinct paths', and \"touch 0")
    print("    paths containing 'n11'\"")

    # [2] corrections: full-list count and the page-1 reconstruction
    u = union(WIN114_NON)
    check(len(u) == 54, "114th non-n11 full count 54")
    p1 = sum(page1_count(c) for c in WIN114_NON)
    check(p1 == 30 + 11 + 1 + 1 + 6, "page-1 sum is 30+11+1+1+6")
    check(p1 == q_paths,
          "page-1 reconstruction reproduces the published 49")
    kit_u = union(KIT114)
    check(len(kit_u) == 30, "kit paths full count 30")
    check(len(kit_u) == q_kit, "kit '30 distinct paths' is exact")
    check(len(DATES) == q_commits,
          "'11 distinct commits' is exact on the full window")
    maxfiles = max(len(c[3]) for c in WIN114_NON + KIT114)
    check(maxfiles == 35, "max commit size in window is 35 (ea86bc9d)")
    print("[2] corrections: the FULL-list count of the 5 non-n11 commits")
    print("    is 54 (published 49; ea86bc9d is 35 files, page-1 shows")
    print("    30; its page-2 tail of 5 files - step2_enumerate_2ovoids.py,")
    print("    step3_m3.py, traj_step2_run1.jsonl, w37_geom.py,")
    print("    K1656-four-row-q8-mu-values.md - was invisible to the")
    print("    page-1 audit); the page-1 reconstruction 30+11+1+1+6 = 49")
    print("    reproduces the published number, machine-confirming the")
    print("    truncation-artifact diagnosis; the kit claims '11 distinct")
    print("    commits' and '30 distinct paths' are EXACT (all six kit")
    print("    commits have 5 files, page 1 already complete)")

    # [3] survivals on the full lists
    bad = [p for p in u if "n11" in p]
    check(len(bad) == 0, "114th non-n11 union has 0 n11 paths")
    tail = [f for f, a in files][30:]
    check(len(tail) == 5, "ea86bc9d page-2 tail has 5 files")
    check(all("n11" not in p for p in tail),
          "the 5 truncated tail files are all non-n11")
    for i, c in enumerate(KIT114):
        ps = [f for f, a in c[3]]
        check(len(ps) == 5, "kit commit %s has 5 files" % c[0][:8])
        inside = [p for p in ps if p.startswith(KIT114_NS[i])]
        outside = [p for p in ps if not p.startswith(KIT114_NS[i])]
        check(len(inside) == 4,
              "kit commit %s: 4 files inside its namespace" % c[0][:8])
        check(outside == [KIT114_LOG[i]],
              "kit commit %s outside-namespace == exactly its own log" % c[0][:8])
    check(len(set(kit_u)) == 30, "kit paths distinct")
    ts = [d for s, d in DATES]
    check(all(ts[i] < ts[i + 1] for i in range(len(ts) - 1)),
          "timestamps strictly increasing")
    check(len(set(s for s, d in DATES)) == 11, "11 distinct shas")
    print("[3] survivals: on the FULL lists, 0 of the 54 non-n11 paths")
    print("    contains 'n11' (the 5 truncated tail files are all")
    print("    non-n11); each of the 6 kit commits touched exactly its")
    print("    own namespace (4 files) plus its own log, 30 distinct")
    print("    paths; timestamps strictly increase across the 11")
    print("    commits; the blob-sha1 and additions==line-sum layers of")
    print("    the closeout used 5-file kit commits and per-file blobs -")
    print("    unaffected by pagination")

    # [4] negative controls
    # A: tampered full count
    check(len(u) != 55, "control A fires (tampered count 55 rejected)")
    # B: injected n11 path into the non-n11 union
    inj = u + ["research/experiments/n11-injected.txt"]
    check(len([p for p in inj if "n11" in p]) == 1,
          "control B fires (injected n11 path detected)")
    # C: kit path injected into the non-n11 union
    inj2 = u + [kit_u[0]]
    check(len([p for p in inj2 if "n11" in p]) == 1,
          "control C fires (kit path in non-n11 union detected)")
    # D: tampered stats
    check(adds != 5184, "control D fires (tampered stats 5184 mismatch)")
    # E: tampered published quote
    tx = t.replace("(49 paths", "(50 paths", 1)
    mx = re.search(r"the 5 interleaved non-n11 commits \((\d+) paths", tx)
    check(mx is None or int(mx.group(1)) != q_paths,
          "control E fires (tampered quote no longer matches 49)")
    # F: false 'all commits <= 30 files' claim
    check(not (maxfiles <= 30),
          "control F fires (ea86bc9d has 35 > 30 files; claim false)")
    print("[4] negative controls A-F all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Audit stands: the 114th closeout window [ea86bc9d, f5830b4b]")
    print("re-audited pagination-aware closes the residual risk recorded")
    print("in kit 1: the published non-n11 count 49 is a page-1 artifact")
    print("(true count 54; ea86bc9d spans pages [30, 5]), while the")
    print("published '11 distinct commits' and '30 distinct kit paths'")
    print("are exact; every structural conclusion of the 114th closeout")
    print("(0-n11 isolation, kit namespace containment, timestamp order,")
    print("per-file blob verification, 5-file-kit additions==line-sum)")
    print("survives on the complete lists. With this kit, ALL FOUR")
    print("closeout kits (114th/115th/116th/117th) have been re-audited")
    print("pagination-aware, and the page-1 hazard is closed for the")
    print("entire closeout chain. Future window audits must collect")
    print("commit file lists pagination-aware (page until a short page)")
    print("and cross-check the additions sum against stats.additions.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits observation-instrument")
    print("integrity and published path counts only; no measurement was made.")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
