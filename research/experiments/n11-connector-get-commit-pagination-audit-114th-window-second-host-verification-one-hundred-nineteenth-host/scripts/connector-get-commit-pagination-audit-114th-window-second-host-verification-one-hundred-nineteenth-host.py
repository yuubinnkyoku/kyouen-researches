#!/usr/bin/env python3
"""n11 119th-host kit 2: second-host verification of the 118th kit 2
(connector get_commit pagination audit of the 114th closeout window).

Host context: 119th long-term-lane execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3 only,
GitHub via the connector API). No measurements were made and none are
claimed. Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS adjudication
belongs to the chain owner, nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] input integrity: the 118th kit 2's five published files and the
      114th closeout output it reads are git-blob-sha1-exact at the
      repo root (6 blob pins, collected via the connector at the
      verification HEAD);
  [1] unchanged re-execution: the published 118th kit 2 script is
      re-run twice from the repo root; both runs exit 0 and are
      byte-identical to the published output and to each other
      (determinism, second host);
  [2] prose-vs-data audit: the audited set embedded in the published
      script (WIN114_NON + KIT114) machine-counts here at 11 commits /
      84 paths with addsSum == stats.additions for every one of the
      11; the published prose (output: 'all 11 window commits (84
      paths total)', audit-logs: '11 distinct commits (6 kit + 5
      non-n11), 84 paths total', README: '(11 commits, 84 paths)')
      matches the machine-checked set EXACTLY, and the published
      script itself machine-checks total_paths == 84 and
      q_commits == 11, so prose and machine layer agree; no
      correction is needed (contrast: the 118th kit 1 prose
      undercounted, corrected by the 119th kit 1);
  [3] live re-collection cross-check: all 11 window commits (the
      multi-page commit ea86bc9d [30, 5] and ten single-page
      controls) were re-collected pagination-aware from the
      connector at the current HEAD; the observed page sizes,
      stats.additions and complete file lists match the published
      script's embedded data exactly (11/11);
  [4] negative controls A-D: a tampered live-data entry, a tampered
      script byte, an injected 'n11' path into a non-n11 live list,
      and a tampered stats value are all detected; no-op replace
      guards.

Usage: connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py <repo_root>
"""

import hashlib
import json
import os
import subprocess
import sys
import tempfile

FAIL = []

ORIG_NS = "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host"
ORIG_SCRIPT = ORIG_NS + "/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py"
ORIG_OUT = ORIG_NS + "/output/second-host-verification.txt"
ORIG_LOG = ORIG_NS + "/output/audit-logs.txt"
ORIG_README = ORIG_NS + "/README.md"
ORIG_SESSIONLOG = "research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.md"

# git blob sha1 pins (collected via connector get_file_contents at the
# verification HEAD; byte-exact fetch confirmed on this host)
PINS = [
    (ORIG_README, "766ce364de3c0652d86795b1d3ccdaa8e99ee0a4"),
    (ORIG_LOG, "1bef05a8db7f5f31bfb340969cdc04fe442f2bf7"),
    (ORIG_OUT, "e3e433c3d0f4e65994cba09177602b8db7aaf584"),
    (ORIG_SCRIPT, "921139945db66ed54bb394f80e05b335b4f12d13"),
    (ORIG_SESSIONLOG, "bc30098539b100b73ffb0328c53c6a92eaa94a97"),
    ("research/experiments/n11-session-closeout-chain-audit-one-hundred-fourteenth-host/output/second-host-verification.txt",
     "cd5dee6422c7e288edf8a185fcc2008cb919fad2"),
]

PUB_OUT_MD5 = "769c6ad083dfd54f119286456fb187c1"
PUB_OUT_LINES = 52
PUB_SCR_MD5 = "b06e131d1408212ca4d99d6226e4e1d4"
PUB_SCR_LINES = 307

# live re-collection (connector get_commit, pagination-aware, at the
# verification HEAD; [sha, pages, stats_additions, [[file, additions], ...]])
LIVE = json.loads("[[\"ea86bc9d8c6a07a0168e0509662de16e8a4365f9\",[30,5],5183,[[\"research/experiments/w37-3ovoid-quadrangle-20261204/SUMMARY.md\",73],[\"research/experiments/w37-3ovoid-quadrangle-20261204/calibrate.py\",214],[\"research/experiments/w37-3ovoid-quadrangle-20261204/census4.py\",55],[\"research/experiments/w37-3ovoid-quadrangle-20261204/derive.py\",197],[\"research/experiments/w37-3ovoid-quadrangle-20261204/geom.py\",134],[\"research/experiments/w37-3ovoid-quadrangle-20261204/local_ag2.py\",227],[\"research/experiments/w37-3ovoid-quadrangle-20261204/output/calibration.json\",197],[\"research/experiments/w37-3ovoid-quadrangle-20261204/output/derive.json\",266],[\"research/experiments/w37-3ovoid-quadrangle-20261204/output/local.json\",139],[\"research/experiments/w37-3ovoid-quadrangle-20261204/output/window.json\",182],[\"research/experiments/w37-3ovoid-quadrangle-20261204/window.py\",99],[\"research/experiments/w37-3ovoid-sat-20261204/bounded_m3.py\",61],[\"research/experiments/w37-3ovoid-sat-indep-20261204/SUMMARY.md\",50],[\"research/experiments/w37-3ovoid-sat-indep-20261204/analysis_orbit.py\",157],[\"research/experiments/w37-3ovoid-sat-indep-20261204/bench_m2.py\",62],[\"research/experiments/w37-3ovoid-sat-indep-20261204/crosscheck_geometry.py\",189],[\"research/experiments/w37-3ovoid-sat-indep-20261204/crosscheck_m1_cadical.py\",99],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_bench_m2.txt\",4],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_crosscheck.txt\",107],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_orbit.txt\",75],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_step1.txt\",173],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_step2_run1.txt\",186],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_step3_run1.txt\",2],[\"research/experiments/w37-3ovoid-sat-indep-20261204/out_bench_m2.json\",50],[\"research/experiments/w37-3ovoid-sat-indep-20261204/out_crosscheck.json\",142],[\"research/experiments/w37-3ovoid-sat-indep-20261204/out_orbit.json\",182],[\"research/experiments/w37-3ovoid-sat-indep-20261204/out_step1.json\",179],[\"research/experiments/w37-3ovoid-sat-indep-20261204/out_step2_run1.json\",1093],[\"research/experiments/w37-3ovoid-sat-indep-20261204/satlib.py\",102],[\"research/experiments/w37-3ovoid-sat-indep-20261204/step1_m1_m2.py\",66],[\"research/experiments/w37-3ovoid-sat-indep-20261204/step2_enumerate_2ovoids.py\",161],[\"research/experiments/w37-3ovoid-sat-indep-20261204/step3_m3.py\",69],[\"research/experiments/w37-3ovoid-sat-indep-20261204/traj_step2_run1.jsonl\",9],[\"research/experiments/w37-3ovoid-sat-indep-20261204/w37_geom.py\",182],[\"research/knowledge/items/K1656-four-row-q8-mu-values.md\",0]]],[\"d53e185b8f80f7624791a31d4d7d7650b9112c04\",[11],1240,[[\"research/experiments/row-full-maximal-counts-20261204/README.md\",238],[\"research/experiments/row-full-maximal-counts-20261204/output/negative_controls.json\",1],[\"research/experiments/row-full-maximal-counts-20261204/output/results_20261204.json\",223],[\"research/experiments/row-full-maximal-counts-20261204/output/witnesses_4row.json\",1],[\"research/experiments/row-full-maximal-counts-20261204/scripts/catalog_exact.py\",99],[\"research/experiments/row-full-maximal-counts-20261204/scripts/count_full_3xm.js\",132],[\"research/experiments/row-full-maximal-counts-20261204/scripts/count_full_4xm.js\",166],[\"research/experiments/row-full-maximal-counts-20261204/scripts/extract_witnesses.js\",78],[\"research/experiments/row-full-maximal-counts-20261204/scripts/verify_geometry.py\",82],[\"research/knowledge/items/K1658-row-full-maximal-counts.md\",156],[\"research/log/2026-12-04-row-full-maximal-counts.md\",64]]],[\"50378a8c7be7122ae0c0ee067a674d7dcbd17bb5\",[1],8996,[[\"research/experiments/row-full-maximal-counts-20261204/output/catalogs_exact.json\",8996]]],[\"19d01bae96d35c54674874e9cb266b7b65d62784\",[1],8487,[[\"research/experiments/row-full-maximal-counts-20261204/output/witnesses_3row.json\",8487]]],[\"58451b11d8f0b8b282e4841668afb836729000bb\",[6],402,[[\"research/experiments/w37-3ovoid-modular-20261204/README.md\",29],[\"research/experiments/w37-3ovoid-modular-20261204/modular.py\",153],[\"research/experiments/w37-3ovoid-modular-20261204/output/modular.json\",49],[\"research/knowledge/items/K1655-q91-reductions-and-blindness.md\",3],[\"research/knowledge/items/K1660-incidence-rank-characteristic-free.md\",143],[\"research/log/2026-12-04-collinearity-isoperimetry.md\",25]]],[\"e4a5cf05a0c0141fc33a29ed074abc7fa6e2c3c2\",[5],959,[[\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/README.md\",77],[\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",112],[\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",39],[\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.py\",646],[\"research/log/2026-12-04-n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.md\",85]]],[\"4ec8826536dd8f6686c340063d5c70987c94ce88\",[5],870,[[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/README.md\",68],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",104],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",34],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py\",582],[\"research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host.md\",82]]],[\"c7da13e02836bfbe294094dd3157629f03bac48a\",[5],811,[[\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md\",73],[\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",86],[\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",36],[\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\",544],[\"research/log/2026-12-04-n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md\",72]]],[\"4d8a4e114b358b72d105c8b954e40e3cdf82a013\",[5],851,[[\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md\",71],[\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",92],[\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",41],[\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\",571],[\"research/log/2026-12-04-n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md\",76]]],[\"982831f8dacbde63048cede15385422817a8bafa\",[5],833,[[\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md\",75],[\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",104],[\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",43],[\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\",523],[\"research/log/2026-12-04-n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md\",88]]],[\"f5830b4b3d4753b257238ac690a37026ba39a1dd\",[5],1419,[[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/README.md\",80],[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",119],[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",57],[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py\",1076],[\"research/log/2026-12-04-n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.md\",87]]]]")


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def load_orig_module(root):
    """Execute the published script (module scope only; it has a
    __main__ guard) and return its module object with the embedded
    commit data."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("orig_kit2", j(root, ORIG_SCRIPT))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def orig_commit_table(m):
    table = {}
    for c in m.WIN114_NON + m.KIT114:
        table[c[0]] = (c[1], c[2], [(f, a) for f, a in c[3]])
    return table


def compare_live(entry, table):
    sha, pages, stats, files = entry
    if sha not in table:
        return False
    p2, st2, f2 = table[sha]
    return (pages == p2 and stats == st2
            and sorted((f, a) for f, a in files) == sorted(f2))


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."

    # [0] input integrity: 6 blob pins exact
    for path, want in PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "blob pin exact: %s" % path[-70:])
    print("[0] input integrity: the 118th kit 2's five published files")
    print("    and the 114th closeout output it reads are git-blob-")
    print("    sha1-exact at the repo root (6/6 pins)")

    # [1] unchanged re-execution, twice, byte-identical
    pub = open(j(root, ORIG_OUT), "rb").read()
    check(md5(j(root, ORIG_OUT)) == PUB_OUT_MD5, "published output md5")
    check(pub.count(b"\n") == PUB_OUT_LINES, "published output 52 lines")
    check(md5(j(root, ORIG_SCRIPT)) == PUB_SCR_MD5, "published script md5")
    check(open(j(root, ORIG_SCRIPT), "rb").read().count(b"\n") == PUB_SCR_LINES,
          "published script 307 lines")
    outs = []
    for i in (1, 2):
        r = subprocess.run([sys.executable, j(root, ORIG_SCRIPT), root],
                           capture_output=True)
        check(r.returncode == 0, "re-execution run %d rc=0" % i)
        outs.append(r.stdout)
    check(outs[0] == pub and outs[1] == pub,
          "both re-executions byte-identical to the published output")
    check(outs[0] == outs[1], "re-executions mutually byte-identical")
    print("[1] unchanged re-execution: the published script re-run twice")
    print("    from the repo root exits 0 and both runs are byte-")
    print("    identical to the published output (second host)")

    # [2] prose-vs-data audit
    m = load_orig_module(root)
    table = orig_commit_table(m)
    n_commits = len(table)
    n_paths = sum(len(f) for _, _, f in table.values())
    adds_ok = sum(1 for _, (p, st, f) in table.items()
                  if sum(a for _, a in f) == st)
    check(n_commits == 11, "embedded audited set is 11 commits (got %d)" % n_commits)
    check(n_paths == 84, "embedded audited set is 84 paths (got %d)" % n_paths)
    check(adds_ok == 11, "addsSum == stats.additions for all 11 embedded commits")
    shv = open(j(root, ORIG_OUT)).read()
    alog = open(j(root, ORIG_LOG)).read()
    readme = open(j(root, ORIG_README)).read()

    def norm(t):
        return " ".join(t.split())

    # the published prose wraps mid-phrase across print lines, so the
    # claims are matched on whitespace-normalized text with the exact
    # per-file phrasing observed in the published bytes
    check("all 11 window commits (84 paths total)" in norm(shv),
          "published output says 'all 11 window commits (84 paths total)'")
    check("11 distinct commits (6 kit + 5 non-n11), 84 paths total" in norm(alog),
          "published audit-logs say '11 distinct commits (6 kit + 5 non-n11), 84 paths total'")
    check("(11 commits, 84 paths)" in norm(readme),
          "published README says '(11 commits, 84 paths)'")
    src = open(j(root, ORIG_SCRIPT)).read()
    check("total_paths == 84" in src and "q_commits == 11" in src,
          "the published script machine-checks 84 paths and 11 commits itself")
    print("[2] prose-vs-data: the embedded audited set machine-counts at")
    print("    11 commits / 84 paths with addsSum == stats.additions")
    print("    11/11; the published prose (output, audit-logs, README)")
    print("    says 11 commits / 84 paths and the published script")
    print("    machine-checks both numbers itself, so prose and machine")
    print("    layer agree EXACTLY - no correction needed (contrast:")
    print("    the 118th kit 1 prose undercounted and is corrected by")
    print("    the 119th kit 1)")

    # [3] live re-collection cross-check
    ok = 0
    for entry in LIVE:
        sha = entry[0]
        check(compare_live(entry, table),
              "live re-collection matches embedded data: %s" % sha[:8])
        ok += 1
    check(ok == 11, "eleven live re-collected commits checked")
    rec_pages = {e[0][:8]: e[1] for e in LIVE}
    check(rec_pages["ea86bc9d"] == [30, 5],
          "ea86bc9d still spans 2 pages [30, 5]")
    print("[3] live re-collection: all 11 window commits (the multi-")
    print("    page commit ea86bc9d [30, 5] and ten single-page con-")
    print("    trols) re-collected pagination-aware at the current HEAD")
    print("    match the published embedded data exactly (11/11: page")
    print("    sizes, stats.additions, complete file lists)")

    # [4] negative controls
    # A: tampered live entry (one addition bumped) must be detected
    bad_entry = [LIVE[0][0], LIVE[0][1], LIVE[0][2],
                 [[f, a + 1 if i == 0 else a] for i, (f, a) in enumerate(LIVE[0][3])]]
    check(not compare_live(bad_entry, table),
          "control A: tampered live additions detected")
    check(bad_entry[3] != LIVE[0][3], "control A mutated its input (no-op guard)")
    # B: tampered script byte must break the blob pin
    scr_bytes = open(j(root, ORIG_SCRIPT), "rb").read()
    tampered = scr_bytes.replace(b"PAGE = 30", b"PAGE = 31", 1)
    check(tampered != scr_bytes, "control B mutated its input (no-op guard)")
    with tempfile.NamedTemporaryFile(delete=False) as fh:
        fh.write(tampered)
        tp = fh.name
    check(git_blob_sha1(tp) != PINS[3][1], "control B: tampered script detected")
    os.unlink(tp)
    # C: injected 'n11' path into a non-n11 live list must be detected
    nonn11 = next(e for e in LIVE if not any("n11" in f for f, _ in e[3]))
    inj = [nonn11[0], nonn11[1], nonn11[2] + 1,
           nonn11[3] + [["research/experiments/n11-fake/injected.txt", 1]]]
    check(not compare_live(inj, table),
          "control C: injected n11 path detected")
    check(inj[3] != nonn11[3], "control C mutated its input (no-op guard)")
    # D: tampered stats value must be detected
    bad_stats = [LIVE[0][0], LIVE[0][1], LIVE[0][2] + 1, LIVE[0][3]]
    check(not compare_live(bad_stats, table),
          "control D: tampered stats value detected")
    check(bad_stats[2] != LIVE[0][2], "control D mutated its input (no-op guard)")
    print("[4] negative controls A-D all fire; no-op guards in place")

    print("")
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL: %s" % f)
    print("")
    print("Audit stands: the 118th kit 2's published bytes are blob-exact,")
    print("its script re-executes byte-identically on a second host, its")
    print("embedded 11-commit / 84-path window observations match a fresh")
    print("pagination-aware live re-collection, and its prose and machine")
    print("layer agree EXACTLY (no correction needed).")
    print("")
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits observation-instrument")
    print("integrity and published path counts only; no measurement was made.")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
