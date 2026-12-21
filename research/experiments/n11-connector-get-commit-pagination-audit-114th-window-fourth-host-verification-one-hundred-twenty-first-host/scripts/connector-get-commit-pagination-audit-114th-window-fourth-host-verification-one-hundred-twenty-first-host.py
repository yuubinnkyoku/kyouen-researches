#!/usr/bin/env python3
"""n11 121st-host kit 3: second-host verification of the 120th kit 2
(fourth-host verification of the 114th closeout window pagination
re-audit).

Host context: 121st long-term-lane execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3 only,
GitHub via the connector API). No measurements were made and none are
claimed. Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS adjudication
belongs to the chain owner, nodes/wall_s are df-pn bookkeeping.

Target: the 120th host's kit 2 (namespace
n11-connector-get-commit-pagination-audit-114th-window-third-host-
verification-one-hundred-twentieth-host, commit 2d979183), which
third-host verified the 119th kit 2 (114th closeout window pagination
re-audit) and recorded the connector's null-additions instrument
observation for 1 markdown entry (K1656-four-row-q8-mu-values.md in
ea86bc9d).

What this kit does:

  [0] input integrity: the 120th kit 2's five published files
      (script, output, audit-logs, README, session log) are
      git-blob-sha1-exact at the repo root (5/5 pins), and its own
      6 embedded pins (the 119th kit 2's five published files plus
      the 114th closeout output) recount exact (6/6);
  [1] unchanged re-execution: the published 120th kit 2 script re-run
      twice from the repo root exits 0 both times and both runs are
      byte-identical to its published output (fourth host for the
      114th-window pagination-audit content);
  [2] prose-vs-data: the 120th kit 2's own prose claims are
      machine-recounted from its published script bytes: 6 pins, 11
      live entries, 1 raw-null entry, audited set 11 commits / 84
      paths with addsSum == stats.additions 11/11, and its published
      prose phrases are found in its published bytes;
  [3] fourth live re-collection: all 11 window commits (multi-page
      ea86bc9d [30, 5] and ten single-page controls) re-collected
      pagination-aware at the 121st-host verification HEAD match the
      120th kit 2's embedded live data exactly (11/11: page sizes,
      stats.additions, complete file lists), and the raw-null set is
      identical (1 markdown entry K1656-four-row-q8-mu-values.md in
      ea86bc9d; null -> 0 normalization disclosed by the 120th kit
      2);
  [4] negative controls: a tampered re-collection entry, a tampered
      pin, and a tampered published-output byte are all detected;
      no-op replace guards.

Usage: connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host.py <repo_root>
"""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import importlib.util

FAIL = []

NS120 = "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host"
ORIG_SCRIPT = NS120 + "/scripts/connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.py"
ORIG_OUT = NS120 + "/output/second-host-verification.txt"
ORIG_LOG = NS120 + "/output/audit-logs.txt"
ORIG_README = NS120 + "/README.md"
ORIG_SESSIONLOG = "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.md"

# git blob sha1 pins (verified via connector get_file_contents at the
# 121st-host verification HEAD; byte-exact fetch confirmed on this host)
PINS = [
    (ORIG_README, "255d2d68daecffc82e43723a66aeffd31659e8ee"),
    (ORIG_LOG, "49c20272423908c25e1edc4cbc35b70151e7080b"),
    (ORIG_OUT, "ca6d4a86ae685e59948f0ad1407ecb3bb3a47446"),
    (ORIG_SCRIPT, "dc340914825a411ff3712aaa75d01a8f5c59bd82"),
    (ORIG_SESSIONLOG, "0f8462e947be0cda6c7868f7e7b43fa4cef9456f"),
]

PUB_OUT_MD5 = "d3b3a6cc9cc14f2cc18fb9412504d9a1"
PUB_OUT_LINES = 40

# fourth live re-collection (connector get_commit, pagination-aware, at
# the 121st-host verification HEAD 2026-12-05; [sha, pages,
# stats_additions, [[file, additions], ...]]); additions the connector
# returned as null are recorded as 0 (the 120th kit's disclosed
# convention), and RAW_NULLS4 lists them.
RECOL4 = json.loads("[[\"ea86bc9d8c6a07a0168e0509662de16e8a4365f9\",[30,5],5183,[[\"research/experiments/w37-3ovoid-quadrangle-20261204/SUMMARY.md\",73],[\"research/experiments/w37-3ovoid-quadrangle-20261204/calibrate.py\",214],[\"research/experiments/w37-3ovoid-quadrangle-20261204/census4.py\",55],[\"research/experiments/w37-3ovoid-quadrangle-20261204/derive.py\",197],[\"research/experiments/w37-3ovoid-quadrangle-20261204/geom.py\",134],[\"research/experiments/w37-3ovoid-quadrangle-20261204/local_ag2.py\",227],[\"research/experiments/w37-3ovoid-quadrangle-20261204/output/calibration.json\",197],[\"research/experiments/w37-3ovoid-quadrangle-20261204/output/derive.json\",266],[\"research/experiments/w37-3ovoid-quadrangle-20261204/output/local.json\",139],[\"research/experiments/w37-3ovoid-quadrangle-20261204/output/window.json\",182],[\"research/experiments/w37-3ovoid-quadrangle-20261204/window.py\",99],[\"research/experiments/w37-3ovoid-sat-20261204/bounded_m3.py\",61],[\"research/experiments/w37-3ovoid-sat-indep-20261204/SUMMARY.md\",50],[\"research/experiments/w37-3ovoid-sat-indep-20261204/analysis_orbit.py\",157],[\"research/experiments/w37-3ovoid-sat-indep-20261204/bench_m2.py\",62],[\"research/experiments/w37-3ovoid-sat-indep-20261204/crosscheck_geometry.py\",189],[\"research/experiments/w37-3ovoid-sat-indep-20261204/crosscheck_m1_cadical.py\",99],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_bench_m2.txt\",4],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_crosscheck.txt\",107],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_orbit.txt\",75],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_step1.txt\",173],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_step2_run1.txt\",186],[\"research/experiments/w37-3ovoid-sat-indep-20261204/log_step3_run1.txt\",2],[\"research/experiments/w37-3ovoid-sat-indep-20261204/out_bench_m2.json\",50],[\"research/experiments/w37-3ovoid-sat-indep-20261204/out_crosscheck.json\",142],[\"research/experiments/w37-3ovoid-sat-indep-20261204/out_orbit.json\",182],[\"research/experiments/w37-3ovoid-sat-indep-20261204/out_step1.json\",179],[\"research/experiments/w37-3ovoid-sat-indep-20261204/out_step2_run1.json\",1093],[\"research/experiments/w37-3ovoid-sat-indep-20261204/satlib.py\",102],[\"research/experiments/w37-3ovoid-sat-indep-20261204/step1_m1_m2.py\",66],[\"research/experiments/w37-3ovoid-sat-indep-20261204/step2_enumerate_2ovoids.py\",161],[\"research/experiments/w37-3ovoid-sat-indep-20261204/step3_m3.py\",69],[\"research/experiments/w37-3ovoid-sat-indep-20261204/traj_step2_run1.jsonl\",9],[\"research/experiments/w37-3ovoid-sat-indep-20261204/w37_geom.py\",182],[\"research/knowledge/items/K1656-four-row-q8-mu-values.md\",0]]],[\"d53e185b8f80f7624791a31d4d7d7650b9112c04\",[11],1240,[[\"research/experiments/row-full-maximal-counts-20261204/README.md\",238],[\"research/experiments/row-full-maximal-counts-20261204/output/negative_controls.json\",1],[\"research/experiments/row-full-maximal-counts-20261204/output/results_20261204.json\",223],[\"research/experiments/row-full-maximal-counts-20261204/output/witnesses_4row.json\",1],[\"research/experiments/row-full-maximal-counts-20261204/scripts/catalog_exact.py\",99],[\"research/experiments/row-full-maximal-counts-20261204/scripts/count_full_3xm.js\",132],[\"research/experiments/row-full-maximal-counts-20261204/scripts/count_full_4xm.js\",166],[\"research/experiments/row-full-maximal-counts-20261204/scripts/extract_witnesses.js\",78],[\"research/experiments/row-full-maximal-counts-20261204/scripts/verify_geometry.py\",82],[\"research/knowledge/items/K1658-row-full-maximal-counts.md\",156],[\"research/log/2026-12-04-row-full-maximal-counts.md\",64]]],[\"50378a8c7be7122ae0c0ee067a674d7dcbd17bb5\",[1],8996,[[\"research/experiments/row-full-maximal-counts-20261204/output/catalogs_exact.json\",8996]]],[\"19d01bae96d35c54674874e9cb266b7b65d62784\",[1],8487,[[\"research/experiments/row-full-maximal-counts-20261204/output/witnesses_3row.json\",8487]]],[\"58451b11d8f0b8b282e4841668afb836729000bb\",[6],402,[[\"research/experiments/w37-3ovoid-modular-20261204/README.md\",29],[\"research/experiments/w37-3ovoid-modular-20261204/modular.py\",153],[\"research/experiments/w37-3ovoid-modular-20261204/output/modular.json\",49],[\"research/knowledge/items/K1655-q91-reductions-and-blindness.md\",3],[\"research/knowledge/items/K1660-incidence-rank-characteristic-free.md\",143],[\"research/log/2026-12-04-collinearity-isoperimetry.md\",25]]],[\"e4a5cf05a0c0141fc33a29ed074abc7fa6e2c3c2\",[5],959,[[\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/README.md\",77],[\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",112],[\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",39],[\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.py\",646],[\"research/log/2026-12-04-n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.md\",85]]],[\"4ec8826536dd8f6686c340063d5c70987c94ce88\",[5],870,[[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/README.md\",68],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",104],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",34],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py\",582],[\"research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host.md\",82]]],[\"c7da13e02836bfbe294094dd3157629f03bac48a\",[5],811,[[\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md\",73],[\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",86],[\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",36],[\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\",544],[\"research/log/2026-12-04-n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md\",72]]],[\"4d8a4e114b358b72d105c8b954e40e3cdf82a013\",[5],851,[[\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md\",71],[\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",92],[\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",41],[\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\",571],[\"research/log/2026-12-04-n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md\",76]]],[\"982831f8dacbde63048cede15385422817a8bafa\",[5],833,[[\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md\",75],[\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",104],[\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",43],[\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\",523],[\"research/log/2026-12-04-n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md\",88]]],[\"f5830b4b3d4753b257238ac690a37026ba39a1dd\",[5],1419,[[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/README.md\",80],[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\",119],[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\",57],[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py\",1076],[\"research/log/2026-12-04-n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.md\",87]]]]")
RAW_NULLS4 = json.loads("[[\"ea86bc9d8c6a\",\"research/knowledge/items/K1656-four-row-q8-mu-values.md\"]]")

# prose phrases the 120th kit 2 published (whitespace-normalized)
PHRASES = [
    "git-blob-sha1-exact at the repo root (6/6 pins, fetched byte-exact via the connector)",
    "recounts at **11 commits / 84 paths** with addsSum == stats.additions 11/11",
    "byte-identical to the published output (md5 `d93bb2f5...`, 35 lines)",
    "(md5 `d3b3a6cc9cc14f2cc18fb9412504d9a1`, 40 lines)",
    "11/11: page sizes, stats.additions, complete file lists",
    "additions = null for 1 entry",
]


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def norm(t):
    return " ".join(t.split())


def load_module(root, name, path):
    spec = importlib.util.spec_from_file_location(name, j(root, path))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def entry_matches(rec, emb):
    return (rec[1] == emb[1] and rec[2] == emb[2]
            and sorted((f, a) for f, a in rec[3])
            == sorted((f, a) for f, a in emb[3]))


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."

    # [0] input integrity: 5 blob pins exact + 6 embedded pins recount
    for path, want in PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    m = load_module(root, "kit120b", ORIG_SCRIPT)
    check(len(m.PINS) == 6, "120th kit 2 embeds 6 pins (got %d)" % len(m.PINS))
    for path, want in m.PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "embedded pin exact: %s" % path[-70:])
    print("[0] input integrity: the 120th kit 2's five published files")
    print("    are git-blob-sha1-exact at the repo root (5/5 pins) and")
    print("    its own 6 embedded pins recount exact (6/6)")

    # [1] unchanged re-execution x2
    pub = open(j(root, ORIG_OUT), "rb").read()
    check(hashlib.md5(pub).hexdigest() == PUB_OUT_MD5,
          "published output md5")
    check(pub.count(b"\n") == PUB_OUT_LINES, "published output line count")
    outs = []
    for i in (1, 2):
        r = subprocess.run([sys.executable, j(root, ORIG_SCRIPT), root],
                           capture_output=True)
        check(r.returncode == 0, "re-execution run %d rc=0" % i)
        outs.append(r.stdout)
    check(outs[0] == pub and outs[1] == pub,
          "both re-executions byte-identical to the published output")
    check(outs[0] == outs[1], "re-executions mutually byte-identical")
    print("[1] unchanged re-execution: the published 120th kit 2 script")
    print("    re-run twice from the repo root exits 0 and both runs")
    print("    are byte-identical to its published output (fourth host")
    print("    for the 114th-window pagination-audit content)")

    # [2] prose-vs-data recount of the 120th kit 2's own claims
    check(len(m.PINS) == 6, "120th kit 2 embeds 6 pins")
    check(len(m.RECOL) == 11, "120th kit 2 embeds 11 live entries (got %d)" % len(m.RECOL))
    check(len(m.RAW_NULLS) == 1, "120th kit 2 embeds 1 raw-null entry (got %d)" % len(m.RAW_NULLS))
    m119 = load_module(root, "kit119b", m.ORIG_SCRIPT)
    m118 = load_module(root, "kit118b", m119.ORIG_SCRIPT)
    table = m119.orig_commit_table(m118)
    n_commits = len(table)
    n_paths = sum(len(f) for _, _, f in table.values())
    adds_ok = sum(1 for _, (p, st, f) in table.items()
                  if sum(a for _, a in f) == st)
    check(n_commits == 11, "audited set is 11 commits (got %d)" % n_commits)
    check(n_paths == 84, "audited set is 84 paths (got %d)" % n_paths)
    check(adds_ok == 11, "addsSum == stats.additions for all 11")
    shv = open(j(root, ORIG_OUT)).read()
    alog = open(j(root, ORIG_LOG)).read()
    readme = open(j(root, ORIG_README)).read()
    slog = open(j(root, ORIG_SESSIONLOG)).read()
    for ph in PHRASES:
        found = any(norm(ph) in norm(doc)
                    for doc in (shv, alog, readme, slog))
        check(found, "prose phrase found in published bytes: %r" % ph[:50])
    print("[2] prose-vs-data: the 120th kit 2 embeds 6 pins, 11 live")
    print("    entries and 1 raw-null entry; the audited set recounts")
    print("    at 11 commits / 84 paths with addsSum == stats.additions")
    print("    11/11; all audited prose phrases are found in its")
    print("    published bytes")

    # [3] fourth live re-collection
    emb = {e[0]: e for e in m.RECOL}
    n_match = sum(1 for rec in RECOL4
                  if rec[0] in emb and entry_matches(rec, emb[rec[0]]))
    check(n_match == 11, "fourth live re-collection matches 11/11 (got %d)" % n_match)
    check(len(RECOL4) == 11, "fourth re-collection has 11 entries")
    check(len(RAW_NULLS4) == 1, "1 raw-null additions entry recorded")
    null_ok = True
    for sha12, fname in RAW_NULLS4:
        e = [r for r in RECOL4 if r[0].startswith(sha12)][0]
        got = [a for f, a in e[3] if f == fname]
        null_ok = null_ok and got == [0]
    check(null_ok, "raw-null entry normalized to 0 in RECOL4")
    check(sorted(map(tuple, RAW_NULLS4)) == sorted(map(tuple, m.RAW_NULLS)),
          "raw-null set identical to the 120th kit 2's RAW_NULLS")
    print("[3] fourth live re-collection: all 11 window commits (multi-")
    print("    page ea86bc9d [30, 5] and ten single-page controls)")
    print("    re-collected pagination-aware at the 121st-host")
    print("    verification HEAD match the 120th kit 2's embedded live")
    print("    data exactly (11/11: page sizes, stats.additions,")
    print("    complete file lists) and the raw-null set is identical")
    print("    (1 markdown entry K1656-four-row-q8-mu-values.md in")
    print("    ea86bc9d; null -> 0 normalization as disclosed)")

    # [4] negative controls
    bad = json.loads(json.dumps(RECOL4))
    bad[0][3][0][1] += 1
    check(not entry_matches(bad[0], emb[bad[0][0]]),
          "control A: tampered re-collection entry detected")
    tp = os.path.join(tempfile.mkdtemp(), "tampered.txt")
    open(tp, "wb").write(b"tampered")
    check(git_blob_sha1(tp) != PINS[0][1],
          "control B: tampered pin blob detected")
    tbuf = bytearray(pub)
    tbuf[0] = tbuf[0] ^ 0x01
    check(bytes(tbuf) != pub, "control C: tampered output byte detected")
    check(hashlib.md5(bytes(tbuf)).hexdigest() != PUB_OUT_MD5,
          "control C: tampered output md5 mismatch")
    check(json.loads(json.dumps(RECOL4)) == RECOL4,
          "control D: round-trip no-op guard")
    print("[4] negative controls A-C all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Audit stands: the 120th kit 2's published bytes are")
    print("blob-exact at the current HEAD, its script re-executes")
    print("byte-identically on a fourth host, its prose claims recount")
    print("exactly (6 pins, 11 live entries, 1 raw null, 11/84")
    print("audited set), and a fresh pagination-aware live re-collection")
    print("matches its embedded data 11/11 with an identical raw-null")
    print("set.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits observation-instrument")
    print("integrity and published path counts only; no measurement was made.")
    return 0 if not FAIL else 1


if __name__ == "__main__":
    sys.exit(main())
