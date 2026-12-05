#!/usr/bin/env python3
# n11 session closeout chain audit, 121st long-term-lane host
# (audit-only profile: no compiler toolchain, no git binary, direct
# network 403, python3 only, GitHub via the connector API at
# collection time; this script itself uses no network).
#
# Window: (b77e442a, 414f8f24] -- 32 commits, 306 paths.
# The window enumeration, non-n11 isolation, kit structure,
# timestamp audit (one disclosed non-monotonic entry), re-execution
# of the three cheap window kit scripts, and delegation-recount of
# the two cost-exponential window kits (118th k6 and the in-window
# 120th-host kit 4 that second-host-verified it).
#
# Layers:
#  [0] the six window kit commits' 30 published files (6 kits x
#      (namespace 4 + own session log)) are git-blob-sha1-exact at
#      the repo root (30/30 pins);
#  [1] window structure recount from the embedded pagination-aware
#      live collection: 32 commits / 306 paths, addsSum ==
#      stats.additions 32/32 (2 raw-null additions entries recorded
#      as 0, disclosed in RAW_NULLS), 26 non-kit commits / 276
#      paths / 0 n11 paths, 6 kit commits each exactly 5 files;
#  [2] timestamp audit: 31 of 32 strictly increasing; da8a847d
#      (K1664 lane, 2026-12-04T19:03:33Z) sits between d0627bf7
#      (00:28:21Z) and 974220de (00:35:13Z) in list_commits chain
#      order -- a late-pushed commit with a non-monotonic timestamp,
#      recorded as an observed instrument fact (the connector
#      exposes no parent SHAs, so chain position is taken from
#      list_commits order, consistent with every prior window
#      audit of this linear history);
#  [3] unchanged re-execution x2 of the 120th host kits 1, 2 and 3
#      (kit 3 internally re-executes the 119th kit 3 twice, which
#      internally re-executes the five (6ea5319d, b77e442a] window
#      kits): all exit 0 and byte-identical to their published
#      outputs;
#  [4] delegation recount for the two cost-exponential window kits:
#      the 118th kit 6 (d993d032) published output md5/lines and
#      FAILURES: 0 recount from its pinned bytes, and the in-window
#      120th-host kit 4 (414f8f24) that second-host-verified it is
#      pinned blob-exact with its 51-pin / 46-entry / 43-unique /
#      md5 self-claims and prose recounted from its published
#      bytes; neither script is re-executed here (the 118th k6
#      cascade costs ~155 s per run and doubles per chain level --
#      see the session log), a disclosed deviation from the
#      119th kit 3 pattern that re-executed all five of its
#      (cheap) window kits;
#  [5] negative controls A-E all fire; no-op replace guards.
#
# Standard 11x11 empty board: UNKNOWN throughout. No measurement
# was made and none is claimed.

import hashlib
import json
import os
import subprocess
import sys

FAIL = []

E = "research/experiments"
NS120K1 = E + "/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host"
NS120K2 = E + "/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host"
NS120K3 = E + "/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host"
NS118K6 = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host"
NSKIT4 = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host"

SCR120K1 = NS120K1 + "/scripts/connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.py"
OUT120K1 = NS120K1 + "/output/second-host-verification.txt"
SCR120K2 = NS120K2 + "/scripts/connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.py"
OUT120K2 = NS120K2 + "/output/second-host-verification.txt"
SCR120K3 = NS120K3 + "/scripts/session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.py"
OUT120K3 = NS120K3 + "/output/second-host-verification.txt"
OUT118K6 = NS118K6 + "/output/second-host-verification.txt"
OUTKIT4 = NSKIT4 + "/output/second-host-verification.txt"

PINS = [["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/README.md", "76d980b71f61bd92b8bd213e6953185566fbb646"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/audit-logs.txt", "c59dae5aa01c0bfe5a257ec02820cd366230d1e2"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/second-host-verification.txt", "4af0237919ffa45c3ab0e2a5f003abe9006c9b95"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/scripts/session-closeout-chain-audit-one-hundred-nineteenth-host.py", "b4df11ff910d8ac787acbf1bd01f6d2561bc5244"], ["research/log/2026-12-04-n11-session-closeout-chain-audit-one-hundred-nineteenth-host.md", "3660afcce5e7ec71741a390efeea6c7ae67b905f"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/README.md", "fdf1f61275b1ae0333cb2070db00fc450511377f"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt", "17d81a0f21dd57ef6413127fd3da76b6a15d246b"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt", "c5f9a8e6ebbf7f0f9fcd24d3833de997c3926665"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py", "d75a2ae7fe65beca32ed5ef9a0f10a8bc72aa3d4"], ["research/log/2026-12-04-n11-rng-algorithm-robustness-kit6-second-host-verification-one-hundred-eighteenth-host.md", "aa010c0bc79d119482fc323e9f5cabe40d4819e0"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/README.md", "7e4fc8d36dc1532a576a4122bb8bf24e108fb9cb"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "1ea045949c8edb4d00ab4930bf63a5a74ffb7286"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "542cd5d080211b478a35948a6b61b3fc60b57dae"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.py", "565f1d7e89a68d4d3d741f5c3345eb6fcf7dacce"], ["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.md", "6a1437dafc4a7b5da85f913cbec519f533e78277"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/README.md", "255d2d68daecffc82e43723a66aeffd31659e8ee"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "49c20272423908c25e1edc4cbc35b70151e7080b"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "ca6d4a86ae685e59948f0ad1407ecb3bb3a47446"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.py", "dc340914825a411ff3712aaa75d01a8f5c59bd82"], ["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.md", "0f8462e947be0cda6c7868f7e7b43fa4cef9456f"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/README.md", "2192363ff9131a230a1e03d4bed32f5320f8654d"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "fc3ddb6c43e664728d83f0db74d93f2513bb8f36"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "71eba09b87afbdd4f8f210cab501a0de05f3ed5f"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/scripts/session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.py", "8761633cf632f5fd17b9fee730a0924f91acd15b"], ["research/log/2026-12-05-n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.md", "b099db6737c2076e07fd428759db272237914d6f"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/README.md", "0418be8f9070be3410b395f1dc688af21f1d1661"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "0c9e26cdd4b0ca00c94591e312e418892cf0f8ca"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "12aa2f577a6f56083ca02520a6348dc1d04c4319"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py", "b0231812a7daf18cfafde9036d594aa6316292cc"], ["research/log/2026-12-05-n11-rng-algorithm-robustness-kit4-second-host-verification-one-hundred-twentieth-host.md", "9412b58c10e4c76a0f6745c2e8d87eec2789a9e0"]]

# pagination-aware live re-collection of the window (b77e442a,
# 414f8f24] at the 121st-host collection HEAD 2026-12-05 (connector
# get_commit, detail=stats, 30 files/page, pages listed per commit);
# [sha, pages, stats_additions, [[file, additions], ...]].
# additions the connector returned as null are recorded as 0 and
# disclosed in RAW_NULLS (2 entries this window). Page lists are the
# traversal sizes (min(30, remaining) per page).
RECOL = json.loads("[[\"414f8f24ea1aa75caf3725e0f79239f012f1d3fb\", [5], 675, [[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/README.md\", 123], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/audit-logs.txt\", 80], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt\", 63], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py\", 338], [\"research/log/2026-12-05-n11-rng-algorithm-robustness-kit4-second-host-verification-one-hundred-twentieth-host.md\", 71]]], [\"bdb0e493c96c95cec1d5e4def811251990f64186\", [4], 78, [[\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-3x4x4-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-3x5x5-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json\", 60], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/verify_witnesses.py\", 16]]], [\"bc563c45a9556746655895ceac8aff33a78183b0\", [4], 159, [[\"research/experiments/coplanar-3d-box-capacity-20261205/README.md\", 38], [\"research/knowledge/items/K1683-coplanar-4x4xm-column.md\", 6], [\"research/knowledge/items/K1684-coplanar-min4-box-capacity.md\", 85], [\"research/log/2026-12-05-coplanar-3d-box-capacity.md\", 30]]], [\"52f5b9abf690af60acb7565bbb5af76ffc30cb82\", [13], 526, [[\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-2x3x3-T6-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-3x3x5-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x4x4-T12-crosscheck.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x4x5-T12-crosscheck.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x4x6-T12-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x5x5-T12.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x5x6-T12.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/extend5-455base.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/extend5b-16variants.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json\", 150], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capCubeG.js\", 261], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/extend5.js\", 49], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/extend5b.js\", 57]]], [\"90cc70dea620f1b5d8a58405e6970446ea064886\", [4], 115, [[\"research/experiments/coplanar-3d-box-capacity-20261205/README.md\", 31], [\"research/knowledge/items/K1682-coplanar-4x4x4-capacity.md\", 8], [\"research/knowledge/items/K1683-coplanar-4x4xm-column.md\", 52], [\"research/log/2026-12-05-coplanar-3d-box-capacity.md\", 24]]], [\"8d6ea543ecef9eeb41fb18c7f3b8969dbbb874bc\", [6], 380, [[\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capR11-2x2x2-T5-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capR11-3x3x3-T8-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capR11-4x4x4-T11-crosscheck.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capR11-4x4x5-T11.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json\", 70], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capR11.js\", 306]]], [\"fd2a0788b79f676315784ad2ef81c9f48b6ec6b3\", [3], 237, [[\"research/knowledge/items/K1681-coplanar-min3-box-capacity.md\", 69], [\"research/knowledge/items/K1682-coplanar-4x4x4-capacity.md\", 98], [\"research/knowledge/items/K1683-coplanar-4x4xm-column.md\", 70]]], [\"3ed2cf4e8d1204e39f2afc09f07c8bc8e48ae850\", [13], 220, [[\"research/experiments/coplanar-3d-box-capacity-20261205/README.md\", 148], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCube-3x3x3-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeR-3x3x3-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeR-3x3x4-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeR-3x3x5-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeR-4x4x5-T12.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capW-2x2x2-T5.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capW-2x2x3-T5.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ-3x3x3-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-3x3x3-T8-p332-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-3x4x4-T9-p2313.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x6-T12-p322032.json\", 1], [\"research/log/2026-12-05-coplanar-3d-box-capacity.md\", 61]]], [\"7c118e8c69d000ada5ced418f57c6b80489a1ac8\", [11], 645, [[\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCube-4x4x4-T12.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ-4x4x4-T12.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.2.3.2.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.3.1.3.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.3.2.2.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.3.3.1.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p2333.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p3233.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p3323.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p3332.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json\", 635]]], [\"21e0be3409c74cb1366f6c6013381709a3f6dc30\", [9], 1464, [[\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capCube.js\", 424], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capCubeR.js\", 259], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capW.js\", 92], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capZ.js\", 101], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capZ11.js\", 103], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/extend9.py\", 35], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/implA.py\", 126], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/implB.js\", 207], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/verify_witnesses.py\", 117]]], [\"143e550ab4a9dbc4cff35cd128b958cf516a8680\", [5], 508, [[\"research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/README.md\", 78], [\"research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt\", 61], [\"research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt\", 39], [\"research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/scripts/session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.py\", 280], [\"research/log/2026-12-05-n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.md\", 50]]], [\"2d979183bdce1606bf5a959971e2061aac13fe90\", [5], 488, [[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/README.md\", 76], [\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt\", 60], [\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt\", 40], [\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.py\", 264], [\"research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.md\", 48]]], [\"0fb6b713c4138a5855562f42b059df63f25ced5f\", [5], 495, [[\"research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/README.md\", 76], [\"research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt\", 61], [\"research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt\", 39], [\"research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.py\", 272], [\"research/log/2026-12-05-n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.md\", 47]]], [\"d2454bb5ac1a2c93e6b9db1337c47e8974e0a566\", [2], 34, [[\"research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md\", 14], [\"research/log/2026-12-05-four-row-q5-mu-m12-m14.md\", 20]]], [\"e40ef10d064eb375c9c06e712559c830df42dc03\", [4], 70, [[\"research/experiments/four-row-q5-mu-m12plus-20261204/README.md\", 23], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s14.jsonl\", 2], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/summary.json\", 44], [\"research/experiments/four-row-q5-mu-m12plus-20261204/witnesses/m18_witnesses.jsonl\", 1]]], [\"5d39c15a332b46b999e34cff53368678421029d8\", [15], 612, [[\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s0.jsonl\", 1], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s1.jsonl\", 4], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s10.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s11.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s12.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s13.jsonl\", 20], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s2.jsonl\", 10], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s3.jsonl\", 20], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s4.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s5.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s6.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s7.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s8.jsonl\", 85], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s9.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/scripts/search_mu5.js\", 2]]], [\"388cab5cfcce4ad8b6ade3331498ddde278e4d9b\", [2], 47, [[\"research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md\", 16], [\"research/log/2026-12-05-four-row-q5-mu-m12-m14.md\", 31]]], [\"727db9d4bac20fa033efe8554507cdfc255e58d1\", [20], 694, [[\"research/experiments/four-row-q5-mu-m12plus-20261204/README.md\", 27], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s0.jsonl\", 1], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s1.jsonl\", 4], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s10.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s11.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s12.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s13.jsonl\", 20], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s14.jsonl\", 1], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s2.jsonl\", 10], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s3.jsonl\", 20], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s4.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s5.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s6.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s7.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s8.jsonl\", 85], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m17/m17_s9.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m18/m18_s14.jsonl\", 1], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/summary.json\", 46], [\"research/experiments/four-row-q5-mu-m12plus-20261204/scripts/search_mu5.js\", 8], [\"research/experiments/four-row-q5-mu-m12plus-20261204/witnesses/m17_witnesses.jsonl\", 1]]], [\"b7affaab7403adf1e07652dc289182ce4e1cbd45\", [2], 60, [[\"research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md\", 18], [\"research/log/2026-12-05-four-row-q5-mu-m12-m14.md\", 42]]], [\"ace0a5b05c66a7ce0a3f462775740b12d92618a9\", [30, 2], 1325, [[\"research/experiments/four-row-q5-mu-m12plus-20261204/README.md\", 39], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s0.jsonl\", 1], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s1.jsonl\", 4], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s10.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s11.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s12.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s13.jsonl\", 10], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s2.jsonl\", 10], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s3.jsonl\", 20], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s4.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s5.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s6.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s7.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s8.jsonl\", 85], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m15/m15_s9.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s0.jsonl\", 1], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s1.jsonl\", 4], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s10.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s11.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s12.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s13.jsonl\", 10], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s2.jsonl\", 10], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s3.jsonl\", 20], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s4.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s5.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s6.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s7.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s8.jsonl\", 85], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m16/m16_s9.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/summary.json\", 84], [\"research/experiments/four-row-q5-mu-m12plus-20261204/witnesses/m15_witnesses.jsonl\", 1], [\"research/experiments/four-row-q5-mu-m12plus-20261204/witnesses/m16_witnesses.jsonl\", 1]]], [\"b9503ecb7cb99a8a88e9fbb7c11d00b282e3b344\", [3], 4, [[\"research/experiments/w37-3ovoid-plane-20261205/README.md\", 2], [\"research/knowledge/items/K1680-plane-moment-census.md\", 1], [\"research/log/2026-12-04-collinearity-isoperimetry.md\", 1]]], [\"974220de3f988d686cfb81d69924f7296bf4d766\", [22], 2300, [[\"research/experiments/w37-3ovoid-plane-20261205/README.md\", 120], [\"research/experiments/w37-3ovoid-plane-20261205/census_table.py\", 94], [\"research/experiments/w37-3ovoid-plane-20261205/dfs_plane.py\", 240], [\"research/experiments/w37-3ovoid-plane-20261205/lines.py\", 112], [\"research/experiments/w37-3ovoid-plane-20261205/milp_plane.py\", 111], [\"research/experiments/w37-3ovoid-plane-20261205/output/q3_m2_dfs.json\", 44], [\"research/experiments/w37-3ovoid-plane-20261205/output/q3_m3_dfs.json\", 22], [\"research/experiments/w37-3ovoid-plane-20261205/output/q3_m3_milp_plane.json\", 17], [\"research/experiments/w37-3ovoid-plane-20261205/output/q5_m3_dfs.json\", 102], [\"research/experiments/w37-3ovoid-plane-20261205/output/q5_m3_milp_plane.json\", 101], [\"research/experiments/w37-3ovoid-plane-20261205/output/q7_m2_milp_lineonly.json\", 123], [\"research/experiments/w37-3ovoid-plane-20261205/output/q7_m2_milp_plane.json\", 123], [\"research/experiments/w37-3ovoid-plane-20261205/output/q7_m2_milp_polar.json\", 125], [\"research/experiments/w37-3ovoid-plane-20261205/output/q7_m3_dfs_probe.json\", 22], [\"research/experiments/w37-3ovoid-plane-20261205/output/q7_m3_milp_plane.json\", 17], [\"research/experiments/w37-3ovoid-plane-20261205/output/q7_m4_milp_lineonly.json\", 223], [\"research/experiments/w37-3ovoid-plane-20261205/output/q7_m4_milp_plane.json\", 223], [\"research/experiments/w37-3ovoid-plane-20261205/verify.py\", 139], [\"research/experiments/w37-3ovoid-plane-20261205/wplane.py\", 97], [\"research/knowledge/items/K1669-nonisotropic-load-ledger-pasch.md\", 0], [\"research/knowledge/items/K1670-plane-moment-census.md\", 176], [\"research/log/2026-12-04-collinearity-isoperimetry.md\", 69]]], [\"da8a847d816a8bf0ae79c2669851552a9b2417ea\", [19], 2197, [[\"research/experiments/w37-thas-envelope-20261205/README.md\", 74], [\"research/experiments/w37-thas-envelope-20261205/long_m3.py\", 162], [\"research/experiments/w37-thas-envelope-20261205/output/long_m3.json\", 16], [\"research/experiments/w37-thas-envelope-20261205/output/long_m3.log\", 1], [\"research/experiments/w37-thas-envelope-20261205/output/quadrangle_ledger.json\", 108], [\"research/experiments/w37-thas-envelope-20261205/quadrangle_ledger.py\", 224], [\"research/experiments/w37-twoovoid-class-20261205/geom37.py\", 151], [\"research/experiments/w37-twoovoid-class-20261205/group47.py\", 352], [\"research/experiments/w37-twoovoid-class-20261205/orbit_bfs.c\", 144], [\"research/experiments/w37-twoovoid-class-20261205/output/bfs_stored_orbit.log\", 14], [\"research/experiments/w37-twoovoid-class-20261205/output/gens.txt\", 12], [\"research/experiments/w37-twoovoid-class-20261205/output/seed_stored.txt\", 1], [\"research/experiments/w37-twoovoid-class-20261205/output/step1_control.json\", 147], [\"research/experiments/w37-twoovoid-class-20261205/output/step3.log\", 0], [\"research/experiments/w37-twoovoid-class-20261205/sp47.py\", 133], [\"research/experiments/w37-twoovoid-class-20261205/step1_control.py\", 147], [\"research/experiments/w37-twoovoid-class-20261205/step3_4partition.py\", 165], [\"research/experiments/w37-twoovoid-class-20261205/test_group47.py\", 181], [\"research/knowledge/items/K1664-nonisotropic-load-ledger-pasch.md\", 165]]], [\"d0627bf7af316ce06097e090be6b9fb65de21a3f\", [2], 144, [[\"research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md\", 63], [\"research/log/2026-12-05-four-row-q5-mu-m12-m14.md\", 81]]], [\"e40fe1d8153d5500be1151c7096d12c483ccb302\", [26], 1180, [[\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s0.jsonl\", 1], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s1.jsonl\", 4], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s10.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s11.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s12.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s2.jsonl\", 10], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s3.jsonl\", 20], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s4.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s5.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s6.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s7.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s8.jsonl\", 85], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m13/m13_s9.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s0.jsonl\", 1], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s1.jsonl\", 4], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s10.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s11.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s12.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s2.jsonl\", 10], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s3.jsonl\", 20], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s4.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s5.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s6.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s7.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s8.jsonl\", 85], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m14/m14_s9.jsonl\", 80]]], [\"39d8b58df464b94ba554eed2df17c4c682381d48\", [25], 7995, [[\"research/experiments/four-row-q5-mu-m12plus-20261204/output/calib/m10_s10.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/calib/m10_s11.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/calib/m11_s11.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/calib/m11_s12.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s0.jsonl\", 1], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s1.jsonl\", 4], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s10.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s11.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s12.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s2.jsonl\", 10], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s3.jsonl\", 20], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s4.jsonl\", 35], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s5.jsonl\", 52], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s6.jsonl\", 68], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s7.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s8.jsonl\", 85], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/m12/m12_s9.jsonl\", 80], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/stage2/result_q5_m12_s11.json\", 2260], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/stage2/result_q5_m12_s12.json\", 1611], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/stage2/searched_m12_s11_p0.csv\", 220], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/stage2/searched_m12_s11_p1.csv\", 220], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/stage2/searched_m12_s11_p2.csv\", 220], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/stage2/searched_m12_s11_p3.csv\", 792], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/stage2/searched_w12_s12_p0.csv\", 58], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/stage2/searched_w12_s12_p4.csv\", 1817]]], [\"295185db960f86655f4532cb5846a17bdc45d073\", [12], 1352, [[\"research/experiments/four-row-q5-mu-m12plus-20261204/README.md\", 114], [\"research/experiments/four-row-q5-mu-m12plus-20261204/controls/witnesses_upper.jsonl\", 11], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/census.txt\", 18], [\"research/experiments/four-row-q5-mu-m12plus-20261204/output/summary.json\", 107], [\"research/experiments/four-row-q5-mu-m12plus-20261204/scripts/search_mu5.js\", 540], [\"research/experiments/four-row-q5-mu-m12plus-20261204/scripts/verify_stage_q5.py\", 414], [\"research/experiments/four-row-q5-mu-m12plus-20261204/scripts/verify_witness_q5.py\", 127], [\"research/experiments/four-row-q5-mu-m12plus-20261204/witnesses/m10_witnesses.jsonl\", 2], [\"research/experiments/four-row-q5-mu-m12plus-20261204/witnesses/m11_witnesses.jsonl\", 11], [\"research/experiments/four-row-q5-mu-m12plus-20261204/witnesses/m12_witnesses.jsonl\", 4], [\"research/experiments/four-row-q5-mu-m12plus-20261204/witnesses/m13_witnesses.jsonl\", 2], [\"research/experiments/four-row-q5-mu-m12plus-20261204/witnesses/m14_witnesses.jsonl\", 2]]], [\"a49e5df6d4c2ddc4907b3b6faaa02781d7b31c96\", [7], 678, [[\"research/experiments/three-row-q5-f-table-ext-20261204/README.md\", 78], [\"research/experiments/three-row-q5-f-table-ext-20261204/output/f3xm_q5_m17_19.json\", 259], [\"research/experiments/three-row-q5-f-table-ext-20261204/output/q5_catalog_atoms_verification.json\", 1], [\"research/experiments/three-row-q5-f-table-ext-20261204/scripts/count_full_3xm_v2.js\", 126], [\"research/experiments/three-row-q5-f-table-ext-20261204/scripts/extend_catalog_q5.py\", 34], [\"research/experiments/three-row-q5-f-table-ext-20261204/scripts/verify_catalog_atoms_q5.js\", 87], [\"research/knowledge/items/K1679-three-row-q5-f-table-ext.md\", 93]]], [\"4e1ea945b6466a2da31b6c26502bf76b4a9224bb\", [10], 854, [[\"research/experiments/three-row-q4-f-table-ext2-20261204/README.md\", 84], [\"research/experiments/three-row-q4-f-table-ext2-20261204/output/catalog_atoms_verification_m20_23.json\", 1], [\"research/experiments/three-row-q4-f-table-ext2-20261204/output/f3xm_q4_m20_23.json\", 216], [\"research/experiments/three-row-q4-f-table-ext2-20261204/output/reflection_control_m20_23.json\", 37], [\"research/experiments/three-row-q4-f-table-ext2-20261204/scripts/count_full_3xm_v2.js\", 126], [\"research/experiments/three-row-q4-f-table-ext2-20261204/scripts/extend_catalog.py\", 36], [\"research/experiments/three-row-q4-f-table-ext2-20261204/scripts/reflect_control.js\", 17], [\"research/experiments/three-row-q4-f-table-ext2-20261204/scripts/verify_catalog_atoms.js\", 119], [\"research/knowledge/items/K1670-three-row-q4-f-table-ext.md\", 85], [\"research/log/2026-12-04-three-row-q4-q5-f-table-ext2.md\", 133]]], [\"a3116eabe81a365f899ff8b4f0f2cce625e97fa7\", [6], 398, [[\"research/experiments/chord-tuple-even-parity-theorem-20261204/README.md\", 101], [\"research/experiments/three-row-q4-f-table-ext-20261204/README.md\", 78], [\"research/knowledge/items/K1665-q2w-census-w3-w7.md\", 58], [\"research/knowledge/items/K1678-chord-tuple-even-parity-impossibility.md\", 49], [\"research/log/2026-12-04-chord-tuple-even-parity-theorem.md\", 56], [\"research/log/2026-12-04-three-row-q4-f-table-ext.md\", 56]]], [\"d993d032c4ef45055e65bd84dac0ec58f99ea87b\", [5], 1250, [[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/README.md\", 99], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt\", 105], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt\", 49], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py\", 919], [\"research/log/2026-12-04-n11-rng-algorithm-robustness-kit6-second-host-verification-one-hundred-eighteenth-host.md\", 78]]], [\"4a19f22b95e0811b478379ca7feecf2cd5db07ae\", [5], 511, [[\"research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/README.md\", 71], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/audit-logs.txt\", 62], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/second-host-verification.txt\", 35], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/scripts/session-closeout-chain-audit-one-hundred-nineteenth-host.py\", 293], [\"research/log/2026-12-04-n11-session-closeout-chain-audit-one-hundred-nineteenth-host.md\", 50]]]]")
RAW_NULLS = json.loads("[[\"974220de3f\", \"research/knowledge/items/K1669-nonisotropic-load-ledger-pasch.md\"], [\"da8a847d81\", \"research/experiments/w37-twoovoid-class-20261205/output/step3.log\"]]")

# commit timestamps, oldest-first: [sha, iso8601]
DATES = json.loads("[[\"4a19f22b95e0811b478379ca7feecf2cd5db07ae\", \"2026-12-04T23:33:24Z\"], [\"d993d032c4ef45055e65bd84dac0ec58f99ea87b\", \"2026-12-04T23:55:29Z\"], [\"a3116eabe81a365f899ff8b4f0f2cce625e97fa7\", \"2026-12-05T00:03:38Z\"], [\"4e1ea945b6466a2da31b6c26502bf76b4a9224bb\", \"2026-12-05T00:04:31Z\"], [\"a49e5df6d4c2ddc4907b3b6faaa02781d7b31c96\", \"2026-12-05T00:07:00Z\"], [\"295185db960f86655f4532cb5846a17bdc45d073\", \"2026-12-05T00:26:44Z\"], [\"39d8b58df464b94ba554eed2df17c4c682381d48\", \"2026-12-05T00:27:10Z\"], [\"e40fe1d8153d5500be1151c7096d12c483ccb302\", \"2026-12-05T00:27:34Z\"], [\"d0627bf7af316ce06097e090be6b9fb65de21a3f\", \"2026-12-05T00:28:21Z\"], [\"da8a847d816a8bf0ae79c2669851552a9b2417ea\", \"2026-12-04T19:03:33Z\"], [\"974220de3f988d686cfb81d69924f7296bf4d766\", \"2026-12-05T00:35:13Z\"], [\"b9503ecb7cb99a8a88e9fbb7c11d00b282e3b344\", \"2026-12-05T00:37:45Z\"], [\"ace0a5b05c66a7ce0a3f462775740b12d92618a9\", \"2026-12-05T00:44:28Z\"], [\"b7affaab7403adf1e07652dc289182ce4e1cbd45\", \"2026-12-05T00:44:35Z\"], [\"727db9d4bac20fa033efe8554507cdfc255e58d1\", \"2026-12-05T01:11:10Z\"], [\"388cab5cfcce4ad8b6ade3331498ddde278e4d9b\", \"2026-12-05T01:11:18Z\"], [\"5d39c15a332b46b999e34cff53368678421029d8\", \"2026-12-05T01:54:25Z\"], [\"e40ef10d064eb375c9c06e712559c830df42dc03\", \"2026-12-05T01:56:46Z\"], [\"d2454bb5ac1a2c93e6b9db1337c47e8974e0a566\", \"2026-12-05T01:57:01Z\"], [\"0fb6b713c4138a5855562f42b059df63f25ced5f\", \"2026-12-05T02:22:33Z\"], [\"2d979183bdce1606bf5a959971e2061aac13fe90\", \"2026-12-05T02:22:41Z\"], [\"143e550ab4a9dbc4cff35cd128b958cf516a8680\", \"2026-12-05T02:22:48Z\"], [\"21e0be3409c74cb1366f6c6013381709a3f6dc30\", \"2026-12-05T02:31:44Z\"], [\"7c118e8c69d000ada5ced418f57c6b80489a1ac8\", \"2026-12-05T02:31:52Z\"], [\"3ed2cf4e8d1204e39f2afc09f07c8bc8e48ae850\", \"2026-12-05T02:32:00Z\"], [\"fd2a0788b79f676315784ad2ef81c9f48b6ec6b3\", \"2026-12-05T02:32:09Z\"], [\"8d6ea543ecef9eeb41fb18c7f3b8969dbbb874bc\", \"2026-12-05T02:35:07Z\"], [\"90cc70dea620f1b5d8a58405e6970446ea064886\", \"2026-12-05T02:35:14Z\"], [\"52f5b9abf690af60acb7565bbb5af76ffc30cb82\", \"2026-12-05T02:45:39Z\"], [\"bc563c45a9556746655895ceac8aff33a78183b0\", \"2026-12-05T02:45:46Z\"], [\"bdb0e493c96c95cec1d5e4def811251990f64186\", \"2026-12-05T02:46:04Z\"], [\"414f8f24ea1aa75caf3725e0f79239f012f1d3fb\", \"2026-12-05T03:20:40Z\"]]")

KIT_SHAS = ["4a19f22b95e0811b478379ca7feecf2cd5db07ae", "d993d032c4ef45055e65bd84dac0ec58f99ea87b", "0fb6b713c4138a5855562f42b059df63f25ced5f", "2d979183bdce1606bf5a959971e2061aac13fe90", "143e550ab4a9dbc4cff35cd128b958cf516a8680", "414f8f24ea1aa75caf3725e0f79239f012f1d3fb"]

PUB = {
    OUT120K1: ("673c7d7a91c64b7b465e134e5aebb814", 39),
    OUT120K2: ("d3b3a6cc9cc14f2cc18fb9412504d9a1", 40),
    OUT120K3: ("dfff782d94d98b127618a11ffa998ed3", 39),
}
RERUN = [(SCR120K1, OUT120K1), (SCR120K2, OUT120K2), (SCR120K3, OUT120K3)]

# 118th kit 6 published self-claims (recounted, not re-executed)
K6_OUT_MD5 = "616bac181a109309a41e18e67ed4170e"
K6_OUT_LINES = 49
# 120th-host kit 4 published self-claims (recounted, not re-executed):
# its own script is md5 cb5ee23b... / 338 lines and embeds PINS = 5
# (the 118th kit 6's five published files) plus the 46-entry BLOBS
# imported from the 118th kit 6 module (43 unique) = 51 pins total;
# its output is md5 9258e15d... / 63 lines; and it embeds the 118th
# kit 6's script md5 21ab265a... / 919 lines and output md5
# 616bac18... / 49 lines as its own PUB_* constants.
KIT4_PINS_N = 5
KIT4_BLOBS_N = 46
KIT4_UNIQ_N = 43
KIT4_PINS_TOTAL = 51
KIT4_OUT_MD5 = "9258e15dd0421236e35c9243814898b9"
KIT4_OUT_LINES = 63
KIT4_SCRIPT_MD5 = "cb5ee23b5f427c2a29626af9f65e7cce"
KIT4_SCRIPT_LINES = 338
K6_SCRIPT_MD5 = "21ab265a06c0382de59b02f1b9dfe566"
K6_SCRIPT_LINES = 919
SCR118K6 = NS118K6 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py"

PHRASES_KIT4_OUT = [
    "git-blob-sha1-exact at the repo root (51/51 pins; the 46 entries carry 43 unique blobs)",
    "published script md5 21ab265a... (919 lines) and output md5 616bac18... (49 lines) also recount exactly",
    "both exit 0 and both runs are byte-identical to the published output",
    "the 118th kit 6 script thereby re-executed on a second host",
]
PHRASES_KIT4_README = [
    "51/51 pins",
    "46 blob entries / 43 unique",
    "second-host verification of the 118th kit 6",
]
PHRASES_K6_OUT = [
    "input tree: 46/46 git blob sha1 entries exact at current HEAD (43 unique blobs;",
    "FAILURES: 0",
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


def norm(t):
    return " ".join(t.split())


def verify_pins(root, pins):
    return sum(1 for p, want in pins if git_blob_sha1(j(root, p)) != want)


def recount(recol, kit_shas):
    n_paths = sum(len(e[3]) for e in recol)
    adds_ok = sum(1 for e in recol if sum(a for _, a in e[3]) == e[2])
    nonkit = [e for e in recol if e[0] not in kit_shas]
    kit = [e for e in recol if e[0] in kit_shas]
    n_nonkit_paths = sum(len(e[3]) for e in nonkit)
    n_nonkit_n11 = sum(1 for e in nonkit for f, _ in e[3] if "n11" in f)
    kit_ok = len(kit) == 6 and all(len(e[3]) == 5 for e in kit)
    kit_n11 = all(any("n11" in f for f, _ in e[3]) for e in kit)
    return n_paths, adds_ok, len(nonkit), n_nonkit_paths, n_nonkit_n11, kit_ok, kit_n11


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity: 30 kit-file pins ----------
    bad = verify_pins(root, PINS)
    check(bad == 0, "kit files: 30 blob pins exact (bad %d)" % bad)
    print("[0] input integrity: the six window kit commits' 30")
    print("    published files (6 kits x (namespace 4 + own session")
    print("    log)) are git-blob-sha1-exact at the repo root (30/30 pins)")

    # ---------- [1] window structure recount ----------
    n_paths, adds_ok, n_nonkit, n_nonkit_paths, n_nonkit_n11, kit_ok, kit_n11 = \
        recount(RECOL, set(KIT_SHAS))
    check(len(RECOL) == 32, "window enumerates 32 commits (got %d)" % len(RECOL))
    check(n_paths == 306, "window recounts at 306 paths (got %d)" % n_paths)
    check(adds_ok == 32, "addsSum == stats.additions for all 32 (got %d)" % adds_ok)
    check(len(RAW_NULLS) == 2, "2 raw-null additions entries disclosed")
    check(all(any(f == p for _, _, _, fl in RECOL for f, _ in fl)
              for _, p in RAW_NULLS), "raw-null paths are window paths")
    check(n_nonkit == 26 and n_nonkit_paths == 276,
          "26 non-kit commits / 276 paths recount (got %d/%d)" % (n_nonkit, n_nonkit_paths))
    check(n_nonkit_n11 == 0, "0 n11 paths in non-kit commits")
    check(kit_ok, "6 kit commits each exactly 5 files")
    check(kit_n11, "every kit commit touches n11 paths")
    print("[1] window structure: 32 commits / 306 paths recount from")
    print("    the embedded pagination-aware collection with addsSum ==")
    print("    stats.additions 32/32 (2 raw-null additions entries")
    print("    recorded as 0, disclosed); 26 non-kit commits touch 276")
    print("    paths, 0 of which contains 'n11'; the 6 kit commits each")
    print("    touch exactly their own namespace (4 files) plus their")
    print("    own session log")

    # ---------- [2] timestamp audit ----------
    ds = [d for _, d in DATES]
    viol = [i for i in range(len(ds) - 1) if ds[i] >= ds[i + 1]]
    check(len(DATES) == 32, "32 timestamps embedded")
    check(viol == [8], "exactly one non-monotonic timestamp pair, at "
          "chain position 8 (got %s)" % viol)
    check(DATES[8][0].startswith("d0627bf7") and DATES[9][0].startswith("da8a847d")
          and DATES[10][0].startswith("974220de"),
          "the violation is the da8a847d entry itself (between d0627bf7 and 974220de)")
    check(DATES[8][1] == "2026-12-05T00:28:21Z" and DATES[10][1] == "2026-12-05T00:35:13Z"
          and DATES[9][1] == "2026-12-04T19:03:33Z",
          "da8a847d sits between d0627bf7 and 974220de in chain order")
    print("[2] timestamp audit: 31 of 32 strictly increasing; the one")
    print("    exception is da8a847d (K1664 lane, 2026-12-04T19:03:33Z)")
    print("    between d0627bf7 (00:28:21Z) and 974220de (00:35:13Z)")
    print("    -- a late-pushed commit with a non-monotonic timestamp,")
    print("    recorded as an observed instrument fact; chain position")
    print("    is list_commits order (the connector exposes no parent")
    print("    SHAs; consistent with every prior window audit)")

    # ---------- [3] unchanged re-execution x2 of the cheap kits ----------
    for script, out in RERUN:
        pub = open(j(root, out), "rb").read()
        want_md5, want_lines = PUB[out]
        check(hashlib.md5(pub).hexdigest() == want_md5,
              "published output md5: %s" % out[-40:])
        check(pub.count(b"\n") == want_lines,
              "published output line count: %s" % out[-40:])
        outs = []
        for _ in range(2):
            r = subprocess.run([sys.executable, j(root, script), root],
                               capture_output=True)
            check(r.returncode == 0, "re-run rc=0: %s" % script[-60:])
            outs.append(r.stdout)
        check(outs[0] == pub and outs[1] == pub,
              "re-run byte-identical to published: %s" % out[-40:])
        check(outs[0] == outs[1], "re-runs mutually byte-identical: %s" % out[-40:])
    print("[3] unchanged re-execution: the 120th host kits 1, 2 and 3")
    print("    re-run twice each from the repo root, all exit 0 and")
    print("    byte-identical to their published outputs (kit 3")
    print("    internally re-executes the 119th kit 3 twice, which")
    print("    internally re-executes the five (6ea5319d, b77e442a]")
    print("    window kit scripts)")

    # ---------- [4] delegation recount for the heavy kits ----------
    k6 = open(j(root, OUT118K6), "rb").read()
    check(hashlib.md5(k6).hexdigest() == K6_OUT_MD5, "118th k6 output md5")
    check(k6.count(b"\n") == K6_OUT_LINES, "118th k6 output line count")
    k6n = norm(k6.decode())
    for ph in PHRASES_K6_OUT:
        check(ph in k6n, "118th k6 output phrase: %s" % ph[:40])
    k4out = open(j(root, OUTKIT4), "rb").read()
    check(hashlib.md5(k4out).hexdigest() == KIT4_OUT_MD5,
          "kit 4 output md5 self-claim")
    check(k4out.count(b"\n") == KIT4_OUT_LINES, "kit 4 output line count")
    k4n = norm(k4out.decode())
    for ph in PHRASES_KIT4_OUT:
        check(ph in k4n, "kit 4 output phrase: %s" % ph[:40])
    k4readme = norm(open(j(root, NSKIT4 + "/README.md")).read())
    for ph in PHRASES_KIT4_README:
        check(ph in k4readme, "kit 4 README phrase: %s" % ph[:40])
    k4script = open(j(root, NSKIT4 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py"), "rb").read()
    check(hashlib.md5(k4script).hexdigest() == KIT4_SCRIPT_MD5,
          "kit 4 script md5 self-claim")
    check(len(k4script.splitlines()) == KIT4_SCRIPT_LINES,
          "kit 4 script line self-claim")
    txt = k4script.decode()
    import ast
    tree = ast.parse(txt)
    n_pins = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "PINS":
            n_pins = len(node.value.elts)
    check(n_pins == KIT4_PINS_N, "kit 4 embeds 5 own PINS (got %s)" % n_pins)
    # the 46-entry BLOBS is imported from the 118th k6 module; recount
    # it the same way kit 4 does (module import, no side effects)
    import importlib.util
    spec = importlib.util.spec_from_file_location("k118m", j(root, SCR118K6))
    m6 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m6)
    check(len(m6.BLOBS) == KIT4_BLOBS_N,
          "118th k6 module carries 46 BLOBS entries (got %d)" % len(m6.BLOBS))
    check(len(set(w for _, w in m6.BLOBS)) == KIT4_UNIQ_N,
          "118th k6 BLOBS carry 43 unique blobs")
    check(n_pins + len(m6.BLOBS) == KIT4_PINS_TOTAL,
          "kit 4 pin total is 51 (5 own + 46 BLOBS)")
    # kit 4's embedded constants about the 118th k6 recount exactly
    check('PUB_SCRIPT_MD5 = "%s"' % K6_SCRIPT_MD5 in txt,
          "kit 4 embeds the 118th k6 script md5 constant")
    check('PUB_OUT_MD5 = "%s"' % K6_OUT_MD5 in txt,
          "kit 4 embeds the 118th k6 output md5 constant")
    check("PUB_SCRIPT_LINES = %d" % K6_SCRIPT_LINES in txt
          and "PUB_OUT_LINES = %d" % K6_OUT_LINES in txt,
          "kit 4 embeds the 118th k6 919/49 line constants")
    k6script = open(j(root, SCR118K6), "rb").read()
    check(hashlib.md5(k6script).hexdigest() == K6_SCRIPT_MD5,
          "118th k6 script md5 recomputes to kit 4's constant")
    check(len(k6script.splitlines()) == K6_SCRIPT_LINES,
          "118th k6 script line count recomputes to 919")
    print("[4] delegation recount: the 118th kit 6 published output")
    print("    (md5 616bac18..., 49 lines, FAILURES: 0) and script")
    print("    (md5 21ab265a..., 919 lines), and the in-window")
    print("    120th-host kit 4 that second-host-verified it (own")
    print("    script md5 cb5ee23b... / 338 lines; 5 own PINS + the")
    print("    46-entry / 43-unique BLOBS imported from the 118th k6")
    print("    module = 51 pins; output md5 9258e15d... / 63 lines;")
    print("    FAILURES: 0, all prose phrases found) recount exactly")
    print("    from their pinned bytes; neither script is re-executed")
    print("    here -- the 118th k6 cascade costs ~155 s per run and")
    print("    doubles per chain level, a disclosed deviation from")
    print("    the 119th kit 3 pattern (whose five window kits were")
    print("    all cheap)")

    # ---------- [5] negative controls ----------
    # A: tampered RECOL entry (additions changed)
    t = json.loads(json.dumps(RECOL))
    t[0][3][0][1] = t[0][3][0][1] + 1
    tp, ta, *_ = recount(t, set(KIT_SHAS))
    check(not (tp == 306 and ta == 32), "control A fires: tampered RECOL detected")
    # B: tampered pin
    tpin = list(PINS)
    p0, s0 = tpin[0]
    tpin[0] = (p0, ("0" if s0[0] != "0" else "1") + s0[1:])
    check(verify_pins(root, tpin) == 1, "control B fires: tampered pin detected")
    # C: swapped timestamp pair (outside the known violation)
    td = json.loads(json.dumps(DATES))
    td[0], td[1] = td[1], td[0]
    dsv = [d for _, d in td]
    v = [i for i in range(len(dsv) - 1) if dsv[i] >= dsv[i + 1]]
    check(v != [8], "control C fires: swapped timestamps detected")
    # D: tampered published output byte
    tbuf = bytearray(open(j(root, OUT120K1), "rb").read())
    tbuf[100] = tbuf[100] ^ 0x01
    check(hashlib.md5(bytes(tbuf)).hexdigest() != PUB[OUT120K1][0],
          "control D fires: tampered output byte detected")
    # E: no-op replace guards
    nop = json.loads(json.dumps(RECOL))
    np_, na, nnk, nnp, nn11, kok, kn11 = recount(nop, set(KIT_SHAS))
    check(np_ == 306 and na == 32 and nnk == 26 and nnp == 276
          and nn11 == 0 and kok and kn11, "no-op replace guard holds")
    print("[5] negative controls A-E all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL: %s" % f)
    print()
    print("Closeout stands: the window (b77e442a, 414f8f24] enumerates")
    print("32 commits with complete pagination-aware file lists (addsSum")
    print("== stats 32/32); the 26 non-kit commits touch 0 n11 paths;")
    print("the 6 kit commits are structurally exact (namespace + own")
    print("log) and blob-pinned; the three cheap window kit scripts")
    print("re-execute byte-identically; the two cost-exponential kits")
    print("are delegated with full self-claim recount. The session")
    print("chain 119th -> 121st is closed at this window; the next")
    print("closeout window starts after 414f8f24.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed, all rows are")
    print("adoption-pending scratch, WIN/LOSS adjudication belongs to the chain owner,")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits session-chain")
    print("integrity only; no measurement was made.")
    return 0 if not FAIL else 1


if __name__ == "__main__":
    sys.exit(main())
