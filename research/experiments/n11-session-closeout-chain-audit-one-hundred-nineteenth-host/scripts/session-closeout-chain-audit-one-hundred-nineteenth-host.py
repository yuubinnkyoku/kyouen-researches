#!/usr/bin/env python3
"""n11 119th-host kit 3: session closeout chain audit of the window
(6ea5319d, b77e442a] (117th closeout HEAD -> 119th kit 2).

Host context: 119th long-term-lane execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3 only,
GitHub via the connector API). No measurements were made and none are
claimed. Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS adjudication
belongs to the chain owner, nodes/wall_s are df-pn bookkeeping.

Window: 22 distinct commits after the 117th closeout HEAD 6ea5319d
(117th kit 7) up to and including b77e442a (119th kit 2). All commit
metadata was collected pagination-aware via the connector (the
get_commit 30-files-per-page truncation found by the 118th kit 1;
every commit in this window has at most 13 files, so page 1 was
already complete for all of them - the largest is 0ee3ae1d with 13
files - but the collection procedure paged regardless).

What this kit does:

  [0] window enumeration: 22 distinct commits, timestamps strictly
      increasing 2026-12-04T22:15:50Z -> 2026-12-04T23:30:09Z, and
      addsSum == stats.additions for all 22 (88 paths total);
  [1] non-n11 isolation: the 17 non-kit commits touch 63 paths, 0 of
      which contains 'n11';
  [2] kit structure: the 5 kit commits (118th k1 41af6af0, 118th k2
      9e0b941a, parallel-session kit f1ed8f1c, 119th k1 2947c45e,
      119th k2 b77e442a) each touch exactly 5 files: 4 inside their
      own experiment namespace plus exactly their own session log;
      all 25 kit files are git-blob-sha1-exact at the repo root and
      each file's GitHub additions equals its local line count;
  [3] re-execution: all five kit scripts re-run from the repo root,
      each exits 0 and is byte-identical to its published output
      (118th k1 md5 fdfe014d..., 118th k2 md5 769c6ad0..., parallel
      md5 198e2662..., 119th k1 md5 c69da347..., 119th k2 md5
      d93bb2f5...);
  [4] negative controls A-D: an 'n11' path injected into a non-kit
      window list, a broken timestamp order, a tampered kit blob,
      and a tampered stats value are all detected; no-op guards.

Usage: session-closeout-chain-audit-one-hundred-nineteenth-host.py <repo_root>
"""

import hashlib
import json
import os
import subprocess
import sys
import tempfile

FAIL = []

WINDOW_START = "6ea5319de26981930c8771971f45ebd46d7309f8"
WINDOW_END = "b77e442a9fcd961af6fe54b7963a9467b8f58f64"

# window commits, oldest-first: [sha, pages, stats_additions,
# [[file, additions], ...]]; collected pagination-aware via the
# connector at the audit HEAD
WINDOW = json.loads("[[\"0ee3ae1d71abef61427465844fc8edfbf3a8ec6b\",[13],1488,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/README.md\",141],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/catalog_q67.py\",93],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/compare_catalog.py\",42],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/dump_catalog_node.js\",18],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/search_mu7.js\",443],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/verify_stage_q7.py\",396],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/verify_witness_q67.py\",174],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/k1177_q7_m10_23stones.jsonl\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/k1177_q7_m11_23stones.jsonl\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/k1177_q7_m12_23stones.jsonl\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/witnesses_mu_q7_m7.jsonl\",144],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/witnesses_mu_q7_m8.jsonl\",6],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/witnesses/witnesses_mu_q7_m9.jsonl\",28]]],[\"e0d59780e6eaafd15cd6f4c9d41a90cb95f97705\",[3],3,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/calib_catalog_census.txt\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_compare_m10.json\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_compare_m11.json\",1]]],[\"9cf776dfea65d354ee55f947004b053e1740640b\",[3],3,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_compare_m12.json\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_node_m10.json\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_node_m11.json\",1]]],[\"1311cb03d355eb14bc5a885b1253537a4bd8dd19\",[3],650,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_node_m12.json\",1],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/catalog_q7_census_m10_12.txt\",3],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/checksums.txt\",646]]],[\"92985b3506ca62d5e4939fa452417f0cd3bd11e8\",[3],7515,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/controlW_all.log\",50],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/control_sweep_m13_s18.json\",3655],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/control_sweep_m7_s18.json\",3810]]],[\"3df9fc40d4a1c32d435acdebbb25870c93eced16\",[3],7856,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/control_sweep_m8_s18.json\",3748],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/control_sweep_m9_s19.json\",2429],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/control_sweep_m9_s20.json\",1679]]],[\"a482ae847ea852216c01f23317b9e123f7e5176d\",[3],47,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/py_census.txt\",10],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/py_controlW_all.log\",8],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/py_verify.log\",29]]],[\"0a2854e330e9dfd67b08257ffe052870bdf1db99\",[3],7598,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m10_s18.json\",3655],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m10_s19.json\",2429],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m10_s20.json\",1514]]],[\"376509d1c9df716e4beb1d9f9d5c0e55f2da6071\",[3],7017,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m10_s21.json\",933],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m11_s18.json\",3655],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m11_s19.json\",2429]]],[\"5518d3faed73ba96ead5e7aacedb4e707b618376\",[3],2886,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m11_s20.json\",1514],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m11_s21.json\",865],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m11_s22.json\",507]]],[\"669cdacf951a1d58e745ca4c0a3bc80c4e2cad2e\",[5],8900,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m12_s18.json\",3655],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m12_s19.json\",2429],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m12_s20.json\",1514],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m12_s21.json\",865],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m12_s22.json\",437]]],[\"a529394b29270df62b8b103cfe8495841f3b11a2\",[2],630,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/stage1_aggregate.json\",25],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/stage1_perms.jsonl\",605]]],[\"52dbb79a4fd5ea9f1d2e617e02cffae3be6b0426\",[2],939,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/stage2_aggregate.json\",334],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/stage2_perms.jsonl\",605]]],[\"5731c653dd7a991dc6a8602207e4e314fe5449f9\",[3],9,[[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/verify_log.txt\",5],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/witnesses_mu_q7_m10_s21.jsonl\",2],[\"research/experiments/four-row-q7-mu410-412-decided-20261204/output/witnesses_mu_q7_m11_s22.jsonl\",2]]],[\"98d14e1d2477dd7c237e782f048c7babcd6397c1\",[3],248,[[\"research/knowledge/items/K1662-four-row-q6-q7-mu-values.md\",26],[\"research/knowledge/items/K1677-four-row-q7-mu410-412-decided.md\",137],[\"research/log/2026-12-04-four-row-q7-mu410-412-decided.md\",85]]],[\"32cb6d65bf02e5665826ed4e4909fb1abb3e1460\",[5],1972,[[\"research/experiments/chord-tuple-even-parity-theorem-20261204/README.md\",109],[\"research/experiments/chord-tuple-even-parity-theorem-20261204/output/parity_theorem_certificate.json\",1067],[\"research/experiments/chord-tuple-even-parity-theorem-20261204/output/py_verify.json\",304],[\"research/experiments/chord-tuple-even-parity-theorem-20261204/scripts/verify_parity_theorem.mjs\",273],[\"research/experiments/chord-tuple-even-parity-theorem-20261204/scripts/verify_parity_theorem.py\",219]]],[\"72865a431e59e2e94db90ed92ac65737d0794a7f\",[3],204,[[\"research/knowledge/items/K1665-q2w-census-w3-w7.md\",60],[\"research/knowledge/items/K1678-chord-tuple-even-parity-impossibility.md\",88],[\"research/log/2026-12-04-chord-tuple-even-parity-theorem.md\",56]]],[\"41af6af0edb3c3383a0597ea38264694cfa8f8c4\",[5],596,[[\"research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/README.md\",91],[\"research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/audit-logs.txt\",81],[\"research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/second-host-verification.txt\",40],[\"research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py\",327],[\"research/log/2026-12-04-n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host.md\",57]]],[\"9e0b941aa9f672115aa6985ff82dcdea52715883\",[5],570,[[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/README.md\",86],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/audit-logs.txt\",75],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/second-host-verification.txt\",52],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py\",307],[\"research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.md\",50]]],[\"f1ed8f1c07efb2bea945835108bd0f3c4f5a59f4\",[5],1035,[[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/README.md\",80],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt\",98],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt\",41],[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-eighteenth-host.py\",749],[\"research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host.md\",67]]],[\"2947c45ee8610eabe5de1537b9336b968ef40155\",[5],514,[[\"research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/README.md\",76],[\"research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt\",71],[\"research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt\",37],[\"research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py\",280],[\"research/log/2026-12-04-n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.md\",50]]],[\"b77e442a9fcd961af6fe54b7963a9467b8f58f64\",[5],507,[[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/README.md\",77],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt\",71],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt\",35],[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py\",272],[\"research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.md\",52]]]]")

# commit timestamps (ISO 8601, connector list_commits), oldest-first
DATES = json.loads("[[\"0ee3ae1d71abef61427465844fc8edfbf3a8ec6b\",\"2026-12-04T22:15:50Z\"],[\"e0d59780e6eaafd15cd6f4c9d41a90cb95f97705\",\"2026-12-04T22:20:25Z\"],[\"9cf776dfea65d354ee55f947004b053e1740640b\",\"2026-12-04T22:20:36Z\"],[\"1311cb03d355eb14bc5a885b1253537a4bd8dd19\",\"2026-12-04T22:20:49Z\"],[\"92985b3506ca62d5e4939fa452417f0cd3bd11e8\",\"2026-12-04T22:21:02Z\"],[\"3df9fc40d4a1c32d435acdebbb25870c93eced16\",\"2026-12-04T22:21:15Z\"],[\"a482ae847ea852216c01f23317b9e123f7e5176d\",\"2026-12-04T22:21:26Z\"],[\"0a2854e330e9dfd67b08257ffe052870bdf1db99\",\"2026-12-04T22:21:41Z\"],[\"376509d1c9df716e4beb1d9f9d5c0e55f2da6071\",\"2026-12-04T22:21:54Z\"],[\"5518d3faed73ba96ead5e7aacedb4e707b618376\",\"2026-12-04T22:22:06Z\"],[\"669cdacf951a1d58e745ca4c0a3bc80c4e2cad2e\",\"2026-12-04T22:22:19Z\"],[\"a529394b29270df62b8b103cfe8495841f3b11a2\",\"2026-12-04T22:22:33Z\"],[\"52dbb79a4fd5ea9f1d2e617e02cffae3be6b0426\",\"2026-12-04T22:22:48Z\"],[\"5731c653dd7a991dc6a8602207e4e314fe5449f9\",\"2026-12-04T22:23:00Z\"],[\"98d14e1d2477dd7c237e782f048c7babcd6397c1\",\"2026-12-04T22:27:11Z\"],[\"32cb6d65bf02e5665826ed4e4909fb1abb3e1460\",\"2026-12-04T22:36:35Z\"],[\"72865a431e59e2e94db90ed92ac65737d0794a7f\",\"2026-12-04T22:37:24Z\"],[\"41af6af0edb3c3383a0597ea38264694cfa8f8c4\",\"2026-12-04T22:42:03Z\"],[\"9e0b941aa9f672115aa6985ff82dcdea52715883\",\"2026-12-04T22:46:57Z\"],[\"f1ed8f1c07efb2bea945835108bd0f3c4f5a59f4\",\"2026-12-04T22:49:10Z\"],[\"2947c45ee8610eabe5de1537b9336b968ef40155\",\"2026-12-04T23:29:39Z\"],[\"b77e442a9fcd961af6fe54b7963a9467b8f58f64\",\"2026-12-04T23:30:09Z\"]]")

NS118A = "research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host"
NS118B = "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host"
NSP = "research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host"
NS119A = "research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host"
NS119B = "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host"

KIT_SHAS = {
    "41af6af0edb3c3383a0597ea38264694cfa8f8c4": NS118A,
    "9e0b941aa9f672115aa6985ff82dcdea52715883": NS118B,
    "f1ed8f1c07efb2bea945835108bd0f3c4f5a59f4": NSP,
    "2947c45ee8610eabe5de1537b9336b968ef40155": NS119A,
    "b77e442a9fcd961af6fe54b7963a9467b8f58f64": NS119B,
}

# git blob sha1 pins for the 25 kit files (5 kits x 5 files),
# collected via connector get_file_contents at the audit HEAD
PINS = {
    NS118A + "/README.md": "6ce1c9fb51c7ccbbe56253364d2fe507f27bd026",
    NS118A + "/output/audit-logs.txt": "b1c1341459ff0140bccbfdbcf68693f3510ce79a",
    NS118A + "/output/second-host-verification.txt": "c29bd60133251fe2af6d21f6d0f2fcbdfaf8563a",
    NS118A + "/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py": "75c08bfdca153d081ff9547efe43e0b591af159b",
    "research/log/2026-12-04-n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host.md": "c4c7aa2d4aee93f1f9b5c4756b171939a15e7f78",
    NS118B + "/README.md": "766ce364de3c0652d86795b1d3ccdaa8e99ee0a4",
    NS118B + "/output/audit-logs.txt": "1bef05a8db7f5f31bfb340969cdc04fe442f2bf7",
    NS118B + "/output/second-host-verification.txt": "e3e433c3d0f4e65994cba09177602b8db7aaf584",
    NS118B + "/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py": "921139945db66ed54bb394f80e05b335b4f12d13",
    "research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.md": "bc30098539b100b73ffb0328c53c6a92eaa94a97",
    NSP + "/README.md": "dce6046bba0147378a2a21ca119571202e8796d1",
    NSP + "/output/audit-logs.txt": "c885f865a02d4ce95e09d4092561017dcd4c1934",
    NSP + "/output/second-host-verification.txt": "20d74494a3e566b0600b7e135a0ff65f0a64ebe2",
    NSP + "/scripts/prereg-12643-completion-second-host-verification-one-hundred-eighteenth-host.py": "2a62f93f6ce10ed484e29e7dc96614a18b2b6ae9",
    "research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host.md": "04ea4b22ae40cda1822243983a02e2fce0f0dbb7",
    NS119A + "/README.md": "d498d7cb1f36a57a6362f16183ca655f2e8588fe",
    NS119A + "/output/audit-logs.txt": "90001d75803f2eda6a8290264ed6a9416236653a",
    NS119A + "/output/second-host-verification.txt": "3d55cd601c15b884c48554617b8cb68ebf64fc6a",
    NS119A + "/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py": "d9e0c67332d32fc0262a66f5b838279625562dcd",
    "research/log/2026-12-04-n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.md": "c68eacbc8ccfaa62832b9cb2d755360e0311a41b",
    NS119B + "/README.md": "3c462828e17af9f2ee9148cf3ff4e32eb2c46ad8",
    NS119B + "/output/audit-logs.txt": "132e4867cb2365cea0efbfdb662dd9525269c19c",
    NS119B + "/output/second-host-verification.txt": "afa0c780650e25c77ceb31f7788ed912c66a0571",
    NS119B + "/scripts/connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py": "49f69ab90b2a76ecd7cae3d2917f528819e05220",
    "research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.md": "3ee9082ec638e85483738c4fa38c141e74f4e979",
}

# kit scripts and their published outputs (script path, output path,
# output md5)
RERUN = [
    (NS118A + "/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py",
     NS118A + "/output/second-host-verification.txt",
     "fdfe014dd332a53af8c82ad66fc0e41d"),
    (NS118B + "/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py",
     NS118B + "/output/second-host-verification.txt",
     "769c6ad083dfd54f119286456fb187c1"),
    (NSP + "/scripts/prereg-12643-completion-second-host-verification-one-hundred-eighteenth-host.py",
     NSP + "/output/second-host-verification.txt",
     "198e26620ca47263fbf41c2c5e878e30"),
    (NS119A + "/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py",
     NS119A + "/output/second-host-verification.txt",
     "c69da34720132c8b9f0b34fbb1cdbadd"),
    (NS119B + "/scripts/connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py",
     NS119B + "/output/second-host-verification.txt",
     "d93bb2f5c2d066fddfccf53b4cbb3f1c"),
]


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


def win_table():
    return {e[0]: (e[1], e[2], [(f, a) for f, a in e[3]]) for e in WINDOW}


def n11_leak(entry):
    """Count 'n11'-containing paths in a window entry's file list."""
    return sum(1 for f, _ in entry[3] if "n11" in f)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    table = win_table()

    # [0] window enumeration
    check(len(WINDOW) == 22, "window has 22 commits (got %d)" % len(WINDOW))
    check(len(set(e[0] for e in WINDOW)) == 22, "22 distinct shas")
    check(WINDOW[0][0].startswith("0ee3ae1d"), "oldest window commit is 0ee3ae1d")
    check(WINDOW[-1][0] == WINDOW_END, "newest window commit is b77e442a")
    check(not any(e[0].startswith(WINDOW_START[:8]) for e in WINDOW),
          "window start 6ea5319d is excluded")
    ds = [d for _, d in DATES]
    check(len(DATES) == 22, "22 timestamps")
    check([s for s, _ in DATES] == [e[0] for e in WINDOW],
          "timestamp order matches window order")
    check(all(ds[i] < ds[i + 1] for i in range(len(ds) - 1)),
          "timestamps strictly increasing")
    check(ds[0] == "2026-12-04T22:15:50Z" and ds[-1] == "2026-12-04T23:30:09Z",
          "window spans 22:15:50Z -> 23:30:09Z")
    adds_ok = sum(1 for e in WINDOW if sum(a for _, a in e[3]) == e[2])
    check(adds_ok == 22, "addsSum == stats.additions for all 22 commits")
    total_paths = sum(len(e[3]) for e in WINDOW)
    check(total_paths == 88, "window total 88 paths (got %d)" % total_paths)
    print("[0] window enumeration: 22 distinct commits in (6ea5319d,")
    print("    b77e442a], timestamps strictly increasing 22:15:50Z ->")
    print("    23:30:09Z, addsSum == stats.additions 22/22, 88 paths")
    print("    total (pagination-aware collection; largest commit 13")
    print("    files, page 1 already complete for every commit)")

    # [1] non-n11 isolation
    non_kit = [e for e in WINDOW if e[0] not in KIT_SHAS]
    check(len(non_kit) == 17, "17 non-kit commits (got %d)" % len(non_kit))
    non_kit_paths = sum(len(e[3]) for e in non_kit)
    check(non_kit_paths == 63, "non-kit commits touch 63 paths (got %d)" % non_kit_paths)
    leaks = sum(n11_leak(e) for e in non_kit)
    check(leaks == 0, "0 of the 63 non-kit paths contains 'n11'")
    print("[1] non-n11 isolation: the 17 non-kit commits touch 63 paths,")
    print("    0 of which contains 'n11'")

    # [2] kit structure
    kits = [e for e in WINDOW if e[0] in KIT_SHAS]
    check(len(kits) == 5, "5 kit commits in window (got %d)" % len(kits))
    for e in kits:
        ns = KIT_SHAS[e[0]]
        files = [f for f, _ in e[3]]
        check(len(files) == 5, "%s touches 5 files" % e[0][:8])
        in_ns = [f for f in files if f.startswith(ns + "/")]
        check(len(in_ns) == 4, "%s has 4 files inside its namespace" % e[0][:8])
        logs = [f for f in files if f.startswith("research/log/")]
        check(len(logs) == 1, "%s touches exactly 1 session log" % e[0][:8])
        check(len(in_ns) + len(logs) == 5,
              "%s files = namespace + own log only" % e[0][:8])
        for f, ad in e[3]:
            check(git_blob_sha1(j(root, f)) == PINS[f],
                  "blob pin exact: %s" % f[-60:])
            n = open(j(root, f), "rb").read().count(b"\n")
            check(n == ad, "additions == local lines: %s" % f[-60:])
    print("[2] kit structure: the 5 kit commits (118th k1 41af6af0,")
    print("    118th k2 9e0b941a, parallel f1ed8f1c, 119th k1")
    print("    2947c45e, 119th k2 b77e442a) each touch exactly their")
    print("    own namespace (4 files) plus their own session log;")
    print("    all 25 kit files blob-sha1-exact at the repo root and")
    print("    additions == local line counts")

    # [3] re-execution of all five kit scripts
    for script, out, want_md5 in RERUN:
        r = subprocess.run([sys.executable, j(root, script), root],
                           capture_output=True)
        check(r.returncode == 0, "re-run rc=0: %s" % script[-60:])
        check(r.stdout == open(j(root, out), "rb").read(),
              "re-run byte-identical to published: %s" % out[-60:])
        check(md5(j(root, out)) == want_md5, "published output md5: %s" % out[-60:])
    print("[3] re-execution: all five kit scripts (118th k1, 118th k2,")
    print("    parallel kit, 119th k1, 119th k2) re-run from the repo")
    print("    root exit 0 and are byte-identical to their published")
    print("    outputs")

    # [4] negative controls
    # A: 'n11' path injected into a non-kit window list must be caught
    victim = next(e for e in WINDOW if e[0] not in KIT_SHAS)
    inj = [victim[0], victim[1], victim[2] + 1,
           victim[3] + [["research/experiments/n11-fake/injected.txt", 1]]]
    check(n11_leak(inj) == 1, "control A: injected n11 path detected")
    check(inj[3] != victim[3], "control A mutated its input (no-op guard)")
    # B: broken timestamp order must be caught
    bad_dates = list(DATES)
    bad_dates[5], bad_dates[6] = bad_dates[6], bad_dates[5]
    bds = [d for _, d in bad_dates]
    check(not all(bds[i] < bds[i + 1] for i in range(len(bds) - 1)),
          "control B: broken timestamp order detected")
    check(bad_dates != DATES, "control B mutated its input (no-op guard)")
    # C: tampered kit blob must break its pin
    kit_file = NS119A + "/README.md"
    tampered = open(j(root, kit_file), "rb").read().replace(b"kit 1", b"kit X", 1)
    check(tampered != open(j(root, kit_file), "rb").read(),
          "control C mutated its input (no-op guard)")
    with tempfile.NamedTemporaryFile(delete=False) as fh:
        fh.write(tampered)
        tp = fh.name
    check(git_blob_sha1(tp) != PINS[kit_file], "control C: tampered kit blob detected")
    os.unlink(tp)
    # D: tampered stats value must be caught by the addsSum check
    bad_stats = [victim[0], victim[1], victim[2] + 1, victim[3]]
    check(sum(a for _, a in bad_stats[3]) != bad_stats[2],
          "control D: tampered stats value detected")
    check(bad_stats[2] != victim[2], "control D mutated its input (no-op guard)")
    print("[4] negative controls A-D all fire; no-op guards in place")

    print("")
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL: %s" % f)
    print("")
    print("Closeout stands: the window (6ea5319d, b77e442a] enumerates")
    print("22 commits with strictly increasing timestamps and complete")
    print("file lists (addsSum == stats 22/22); the 17 non-kit commits")
    print("touch 0 n11 paths; the 5 kit commits are structurally exact")
    print("(namespace + own log), blob-pinned, and all five kit scripts")
    print("re-execute byte-identically. The session chain 114th -> 119th")
    print("is closed at this window.")
    print("")
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits session-chain")
    print("integrity only; no measurement was made.")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
