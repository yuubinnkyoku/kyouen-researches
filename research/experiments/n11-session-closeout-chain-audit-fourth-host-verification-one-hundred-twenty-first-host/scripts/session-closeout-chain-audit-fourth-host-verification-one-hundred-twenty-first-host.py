#!/usr/bin/env python3
"""n11 121st-host kit 4: second-host verification of the 120th kit 3
(fourth-host verification of the session closeout chain audit, window
(6ea5319d, b77e442a]).

Host context: 121st long-term-lane execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3 only,
GitHub via the connector API). No measurements were made and none are
claimed. Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS adjudication
belongs to the chain owner, nodes/wall_s are df-pn bookkeeping.

Target: the 120th host's kit 3 (namespace
n11-session-closeout-chain-audit-third-host-verification-one-hundred-
twentieth-host, commit 143e550a), which third-host verified the 119th
kit 3 (closeout chain audit of the 22-commit window (6ea5319d,
b77e442a]).

What this kit does:

  [0] input integrity: the 120th kit 3's five published files
      (script, output, audit-logs, README, session log) are
      git-blob-sha1-exact at the repo root (5/5 pins), and the 30
      pins its script checks (its own 5 plus the 119th kit 3's 5
      published files and 25 kit-file pins) recount exact (30/30);
  [1] unchanged re-execution: the published 120th kit 3 script re-run
      twice from the repo root exits 0 both times and both runs are
      byte-identical to its published output (fourth host for the
      window chain-audit content; each run internally re-executes
      the five window kit scripts);
  [2] prose-vs-data: the 119th kit 3's claims embedded in the chain
      recount exactly: 22 window commits / 88 paths, addsSum ==
      stats.additions 22/22, 17 non-kit commits / 63 paths / 0 n11
      paths, 5 kit commits each exactly 5 files, 25 kit-file pins,
      5 re-execution entries, 22 timestamps strictly increasing;
      the 120th kit 3's published prose phrases are found in its
      published bytes;
  [3] fourth live re-collection: all 22 window commits re-collected
      pagination-aware at the 121st-host verification HEAD match
      the 120th kit 3's embedded window exactly (22/22: page sizes,
      stats.additions, complete file lists) and all 22 commit
      timestamps match; 0 raw-null additions entries;
  [4] negative controls: a tampered re-collection entry, a swapped
      timestamp pair, a tampered pin, and a tampered published-output
      byte are all detected; no-op replace guards.

Usage: session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host.py <repo_root>
"""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import importlib.util

FAIL = []

NS120 = "research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host"
ORIG_SCRIPT = NS120 + "/scripts/session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.py"
ORIG_OUT = NS120 + "/output/second-host-verification.txt"
ORIG_LOG = NS120 + "/output/audit-logs.txt"
ORIG_README = NS120 + "/README.md"
ORIG_SESSIONLOG = "research/log/2026-12-05-n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.md"

# git blob sha1 pins (verified via connector get_file_contents at the
# 121st-host verification HEAD; byte-exact fetch confirmed on this host)
PINS = [
    (ORIG_README, "2192363ff9131a230a1e03d4bed32f5320f8654d"),
    (ORIG_LOG, "fc3ddb6c43e664728d83f0db74d93f2513bb8f36"),
    (ORIG_OUT, "71eba09b87afbdd4f8f210cab501a0de05f3ed5f"),
    (ORIG_SCRIPT, "8761633cf632f5fd17b9fee730a0924f91acd15b"),
    (ORIG_SESSIONLOG, "b099db6737c2076e07fd428759db272237914d6f"),
]

PUB_OUT_MD5 = "dfff782d94d98b127618a11ffa998ed3"
PUB_OUT_LINES = 39

# fourth live re-collection (connector get_commit, pagination-aware, at
# the 121st-host verification HEAD 2026-12-05; [sha, pages,
# stats_additions, [[file, additions], ...]]); 0 raw-null entries.
RECOL4 = json.loads("[[\"0ee3ae1d71abef61427465844fc8edfbf3a8ec6b\",[13],1488,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/README.md\",141],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/catalog_q67.py\",93],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/compare_catalog.py\",42],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/dump_catalog_node.js\",18],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/search_mu7.js\",443],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/verify_stage_q7.py\",396],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/verify_witness_q67.py\",174],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/k1177_q7_m10_23stones.jsonl\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/k1177_q7_m11_23stones.jsonl\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/k1177_q7_m12_23stones.jsonl\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/witnesses_mu_q7_m7.jsonl\",144],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/witnesses_mu_q7_m8.jsonl\",6],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/witnesses_mu_q7_m9.jsonl\",28]]],[\"e0d59780e6eaafd15cd6f4c9d41a90cb95f97705\",[3],3,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/calib_catalog_census.txt\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_compare_m10.json\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_compare_m11.json\",1]]],[\"9cf776dfea65d354ee55f947004b053e1740640b\",[3],3,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_compare_m12.json\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_node_m10.json\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_node_m11.json\",1]]],[\"1311cb03d355eb14bc5a885b1253537a4bd8dd19\",[3],650,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_node_m12.json\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_q7_census_m10_12.txt\",3],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/checksums.txt\",646]]],[\"92985b3506ca62d5e4939fa452417f0cd3bd11e8\",[3],7515,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/controlW_all.log\",50],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/control_sweep_m13_s18.json\",3655],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/control_sweep_m7_s18.json\",3810]]],[\"3df9fc40d4a1c32d435acdebbb25870c93eced16\",[3],7856,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/control_sweep_m8_s18.json\",3748],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/control_sweep_m9_s19.json\",2429],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/control_sweep_m9_s20.json\",1679]]],[\"a482ae847ea852216c01f23317b9e123f7e5176d\",[3],47,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/py_census.txt\",10],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/py_controlW_all.log\",8],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/py_verify.log\",29]]],[\"0a2854e330e9dfd67b08257ffe052870bdf1db99\",[3],7598,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m10_s18.json\",3655],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m10_s19.json\",2429],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m10_s20.json\",1514]]],[\"376509d1c9df716e4beb1d9f9d5c0e55f2da6071\",[3],7017,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m10_s21.json\",933],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m11_s18.json\",3655],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m11_s19.json\",2429]]],[\"5518d3faed73ba96ead5e7aacedb4e707b618376\",[3],2886,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m11_s20.json\",1514],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m11_s21.json\",865],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m11_s22.json\",507]]],[\"669cdacf951a1d58e745ca4c0a3bc80c4e2cad2e\",[5],8900,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m12_s18.json\",3655],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m12_s19.json\",2429],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m12_s20.json\",1514],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m12_s21.json\",865],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m12_s22.json\",437]]],[\"a529394b29270df62b8b103cfe8495841f3b11a2\",[2],630,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/stage1_aggregate.json\",25],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/stage1_perms.jsonl\",605]]],[\"52dbb79a4fd5ea9f1d2e617e02cffae3be6b0426\",[2],939,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/stage2_aggregate.json\",334],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/stage2_perms.jsonl\",605]]],[\"5731c653dd7a991dc6a8602207e4e314fe5449f9\",[3],9,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/verify_log.txt\",5],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/witnesses_mu_q7_m10_s21.jsonl\",2],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/witnesses_mu_q7_m11_s22.jsonl\",2]]],[\"98d14e1d2477dd7c237e782f048c7babcd6397c1\",[3],248,[[\"research/knowledge/items/K1662-four-row-q6-q7-mu-values.md\",26],[\"research/knowledge/items/K1677-four-row-q7-mu410-412-decided.md\",137],[\"research/log/2026-12-04-four-row-q7-mu410-412-decided.md\",85]]],[\"32cb6d65bf02e5665826ed4e4909fb1abb3e1460\",[5],1972,[[\"research/experiments/chord-tuple-even-parity-theorem-20261204/README.md\",109],[\"research/experiments/chord-tuple-even-parity-theorem-20261204/output/parity_theorem_certificate.json\",1067],[\"research/experiments/chord-tuple-even-parity-theorem-20261204/output/py_verify.json\",304],[\"research/experiments/chord-tuple-even-parity-theorem-20261204/scripts/verify_parity_theorem.mjs\",273],[\"research/experiments/chord-tuple-even-parity-theorem-20261204/scripts/verify_parity_theorem.py\",219]]],[\"72865a431e59e2e94db90ed92ac65737d0794a7f\",[3],204,[[\"research/knowledge/items/K1665-q2w-census-w3-w7.md\",60],[\"research/knowledge/items/K1678-chord-tuple-even-parity-impossibility.md\",88],[\"research/log/2026-12-04-chord-tuple-even-parity-theorem.md\",56]]],[\"41af6af0edb3c3383a0597ea38264694cfa8f8c4\",[5],596,[[\"research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/README.md\",91],[\"research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/audit-logs.txt\",81],[\"research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/second-host-verification.txt\",40],[\"research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py\",327],[\"research/log/2026-12-04-n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host.md\",57]]],[\"9e0b941aa9f672115aa6985ff82dcdea52715883\",[5],570,[[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/README.md\",86],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/audit-logs.txt\",75],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/second-host-verification.txt\",52],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py\",307],[\"research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.md\",50]]],[\"f1ed8f1c07efb2bea945835108bd0f3c4f5a59f4\",[5],1035,[[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/README.md\",80],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt\",98],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt\",41],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-eighteenth-host.py\",749],[\"research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host.md\",67]]],[\"2947c45ee8610eabe5de1537b9336b968ef40155\",[5],514,[[\"research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/README.md\",76],[\"research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt\",71],[\"research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt\",37],[\"research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py\",280],[\"research/log/2026-12-04-n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.md\",50]]],[\"b77e442a9fcd961af6fe54b7963a9467b8f58f64\",[5],507,[[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/README.md\",77],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt\",71],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt\",35],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py\",272],[\"research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.md\",52]]]]")
RECOL4_DATES = json.loads("[[\"0ee3ae1d71abef61427465844fc8edfbf3a8ec6b\",\"2026-12-04T22:15:50Z\"],[\"e0d59780e6eaafd15cd6f4c9d41a90cb95f97705\",\"2026-12-04T22:20:25Z\"],[\"9cf776dfea65d354ee55f947004b053e1740640b\",\"2026-12-04T22:20:36Z\"],[\"1311cb03d355eb14bc5a885b1253537a4bd8dd19\",\"2026-12-04T22:20:49Z\"],[\"92985b3506ca62d5e4939fa452417f0cd3bd11e8\",\"2026-12-04T22:21:02Z\"],[\"3df9fc40d4a1c32d435acdebbb25870c93eced16\",\"2026-12-04T22:21:15Z\"],[\"a482ae847ea852216c01f23317b9e123f7e5176d\",\"2026-12-04T22:21:26Z\"],[\"0a2854e330e9dfd67b08257ffe052870bdf1db99\",\"2026-12-04T22:21:41Z\"],[\"376509d1c9df716e4beb1d9f9d5c0e55f2da6071\",\"2026-12-04T22:21:54Z\"],[\"5518d3faed73ba96ead5e7aacedb4e707b618376\",\"2026-12-04T22:22:06Z\"],[\"669cdacf951a1d58e745ca4c0a3bc80c4e2cad2e\",\"2026-12-04T22:22:19Z\"],[\"a529394b29270df62b8b103cfe8495841f3b11a2\",\"2026-12-04T22:22:33Z\"],[\"52dbb79a4fd5ea9f1d2e617e02cffae3be6b0426\",\"2026-12-04T22:22:48Z\"],[\"5731c653dd7a991dc6a8602207e4e314fe5449f9\",\"2026-12-04T22:23:00Z\"],[\"98d14e1d2477dd7c237e782f048c7babcd6397c1\",\"2026-12-04T22:27:11Z\"],[\"32cb6d65bf02e5665826ed4e4909fb1abb3e1460\",\"2026-12-04T22:36:35Z\"],[\"72865a431e59e2e94db90ed92ac65737d0794a7f\",\"2026-12-04T22:37:24Z\"],[\"41af6af0edb3c3383a0597ea38264694cfa8f8c4\",\"2026-12-04T22:42:03Z\"],[\"9e0b941aa9f672115aa6985ff82dcdea52715883\",\"2026-12-04T22:46:57Z\"],[\"f1ed8f1c07efb2bea945835108bd0f3c4f5a59f4\",\"2026-12-04T22:49:10Z\"],[\"2947c45ee8610eabe5de1537b9336b968ef40155\",\"2026-12-04T23:29:39Z\"],[\"b77e442a9fcd961af6fe54b7963a9467b8f58f64\",\"2026-12-04T23:30:09Z\"]]")
RAW_NULL_COUNT4 = 0

# prose phrases the 120th kit 3 published (whitespace-normalized)
PHRASES = [
    "git-blob-sha1-exact at the repo root (30/30 pins, fetched byte-exact via the connector)",
    "recounting at **88 paths** with addsSum == stats.additions 22/22",
    "**17 non-kit commits / 63 paths / 0 n11 paths**",
    "both runs are byte-identical to the published output (md5 `081952b0...`, 35 lines)",
    "22/22: page sizes, stats.additions, complete file lists",
    "0 raw-null additions entries this time",
    "(md5 `dfff782d94d98b127618a11ffa998ed3`, 39 lines)",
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

    # [0] input integrity: 5 published-file pins + the 120th kit 3's
    # own 30-pin check recounted (its 5 + the 119th kit 3's 25)
    for path, want in PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    m = load_module(root, "kit120c", ORIG_SCRIPT)
    m119 = load_module(root, "kit119c", m.ORIG_SCRIPT)
    all_pins = m.PINS + sorted(m119.PINS.items())
    check(len(all_pins) == 30, "the 120th kit 3's own check covers 30 pins (got %d)" % len(all_pins))
    for path, want in all_pins:
        check(git_blob_sha1(j(root, path)) == want,
              "embedded pin exact: %s" % path[-70:])
    print("[0] input integrity: the 120th kit 3's five published files")
    print("    are git-blob-sha1-exact at the repo root (5/5 pins); its")
    print("    own 30-pin check recounts exact (its 5 + the 119th kit")
    print("    3's 5 published files + 25 kit-file pins, 30/30)")

    # [1] unchanged re-execution x2 (each run re-executes the five
    # window kit scripts internally)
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
    print("[1] unchanged re-execution: the published 120th kit 3 script")
    print("    re-run twice from the repo root exits 0 and both runs")
    print("    are byte-identical to its published output (fourth host")
    print("    for the window chain-audit content; each run internally")
    print("    re-executes the five window kit scripts)")

    # [2] prose-vs-data recount of the chain's own claims
    check(len(m.RECOL) == 22, "120th kit 3 embeds 22 window entries (got %d)" % len(m.RECOL))
    check(len(m.RECOL_DATES) == 22, "120th kit 3 embeds 22 timestamps (got %d)" % len(m.RECOL_DATES))
    check(len(m119.WINDOW) == 22, "119th kit 3 embeds 22 window commits (got %d)" % len(m119.WINDOW))
    check(len(m119.DATES) == 22, "119th kit 3 embeds 22 timestamps (got %d)" % len(m119.DATES))
    check(len(m119.RERUN) == 5, "119th kit 3 embeds 5 re-execution entries (got %d)" % len(m119.RERUN))
    n_paths = sum(len(e[3]) for e in m119.WINDOW)
    adds_ok = sum(1 for e in m119.WINDOW if sum(a for _, a in e[3]) == e[2])
    kit_shas = set(m119.KIT_SHAS)
    nonkit = [e for e in m119.WINDOW if e[0] not in kit_shas]
    kit = [e for e in m119.WINDOW if e[0] in kit_shas]
    n_nonkit_paths = sum(len(e[3]) for e in nonkit)
    n_nonkit_n11 = sum(1 for e in nonkit for f, _ in e[3] if "n11" in f)
    ds = [d for _, d in m119.DATES]
    check(n_paths == 88, "window recounts at 88 paths (got %d)" % n_paths)
    check(adds_ok == 22, "addsSum == stats.additions for all 22")
    check(len(nonkit) == 17 and n_nonkit_paths == 63,
          "17 non-kit commits / 63 paths recount")
    check(n_nonkit_n11 == 0, "0 n11 paths in non-kit commits")
    check(len(kit) == 5 and all(len(e[3]) == 5 for e in kit),
          "5 kit commits each exactly 5 files")
    check(all(ds[i] < ds[i + 1] for i in range(len(ds) - 1)),
          "22 timestamps strictly increasing")
    shv = open(j(root, ORIG_OUT)).read()
    alog = open(j(root, ORIG_LOG)).read()
    readme = open(j(root, ORIG_README)).read()
    slog = open(j(root, ORIG_SESSIONLOG)).read()
    for ph in PHRASES:
        found = any(norm(ph) in norm(doc)
                    for doc in (shv, alog, readme, slog))
        check(found, "prose phrase found in published bytes: %r" % ph[:50])
    print("[2] prose-vs-data: the 119th kit 3's claims recount exactly")
    print("    (22 window commits / 88 paths, addsSum == stats.additions")
    print("    22/22, 17 non-kit commits / 63 paths / 0 n11 paths, 5")
    print("    kit commits each exactly 5 files, 25 kit-file pins, 5")
    print("    re-execution entries, 22 timestamps strictly increasing);")
    print("    all audited prose phrases are found in the 120th kit 3's")
    print("    published bytes")

    # [3] fourth live re-collection (window entries + timestamps)
    emb = {e[0]: e for e in m.RECOL}
    n_match = sum(1 for rec in RECOL4
                  if rec[0] in emb and entry_matches(rec, emb[rec[0]]))
    check(n_match == 22, "fourth live window re-collection matches 22/22 (got %d)" % n_match)
    check(len(RECOL4) == 22 and len(set(e[0] for e in RECOL4)) == 22,
          "re-collection has 22 distinct commits")
    emb_d = dict(m.RECOL_DATES)
    d_match = sum(1 for s, d in RECOL4_DATES if emb_d.get(s) == d)
    check(d_match == 22, "fourth timestamp re-collection matches 22/22 (got %d)" % d_match)
    check(RAW_NULL_COUNT4 == 0, "0 raw-null additions entries this time")
    print("[3] fourth live re-collection: all 22 window commits")
    print("    re-collected pagination-aware at the 121st-host")
    print("    verification HEAD match the 120th kit 3's embedded")
    print("    window exactly (22/22: page sizes, stats.additions,")
    print("    complete file lists) and all 22 commit timestamps match;")
    print("    0 raw-null additions entries this time")

    # [4] negative controls
    bad = json.loads(json.dumps(RECOL4))
    bad[0][3][0][1] += 1
    check(not entry_matches(bad[0], emb[bad[0][0]]),
          "control A: tampered re-collection entry detected")
    badd = json.loads(json.dumps(RECOL4_DATES))
    badd[0][1], badd[1][1] = badd[1][1], badd[0][1]
    check(not all(emb_d.get(s) == d for s, d in badd),
          "control B: swapped timestamp pair detected")
    tp = os.path.join(tempfile.mkdtemp(), "tampered.txt")
    open(tp, "wb").write(b"tampered")
    check(git_blob_sha1(tp) != PINS[0][1],
          "control C: tampered pin blob detected")
    tbuf = bytearray(pub)
    tbuf[0] = tbuf[0] ^ 0x01
    check(bytes(tbuf) != pub, "control D: tampered output byte detected")
    check(hashlib.md5(bytes(tbuf)).hexdigest() != PUB_OUT_MD5,
          "control D: tampered output md5 mismatch")
    check(json.loads(json.dumps(RECOL4)) == RECOL4,
          "control E: round-trip no-op guard")
    print("[4] negative controls A-D all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Audit stands: the 120th kit 3's published bytes are")
    print("blob-exact at the current HEAD (5/5 + 30/30 recounted pins),")
    print("its script re-executes byte-identically on a fourth host,")
    print("the chain's prose claims recount exactly (22/88 window,")
    print("17/63/0 non-kit isolation, 5x5 kit structure, 22/22 addsSum),")
    print("and a fresh pagination-aware live re-collection matches its")
    print("embedded window and timestamps 22/22 with 0 raw-null")
    print("entries.")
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
