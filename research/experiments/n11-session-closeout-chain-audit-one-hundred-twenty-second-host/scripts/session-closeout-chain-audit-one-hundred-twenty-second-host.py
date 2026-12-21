#!/usr/bin/env python3
# n11 122nd host (audit-only): session closeout chain audit of the
# window (414f8f24, adf63123], collected at the 122nd-host collection
# HEAD 2026-12-05 via the connector API (get_commit, detail=stats,
# 30 files/page, pages listed per commit; list_commits chain order).
#
# The window contains exactly one kit commit, c2c3e5a9 (the 121st
# host kit), plus 24 non-kit commits from the parallel lanes (q5 mu
# m19, coplanar 3d box capacity, Q(4,9) spectrum, K1686/K1687
# renumbering).
#
# Layers:
#   [0] input integrity: 131 git-blob pins covering the full
#       re-execution mirror this host used: the 121st kit's five
#       published files, the 30 pins embedded in its script, and the
#       remaining cascade closure (the 120th/119th/118th/117th...host
#       kit scripts and their pinned inputs down to the 110th-host
#       chains), so a future host can rebuild the exact mirror from
#       this pin list alone
#   [1] window structure recount from the embedded pagination-aware
#       collection: 25 commits / 174 paths, addsSum == stats.additions
#       21/25 exact, 4 commits with an absent stats.additions and all
#       file additions null (0-normalized, disclosed), 23 raw-null
#       file entries disclosed, 24 non-kit commits touch 0 n11 paths,
#       the kit commit touches exactly its own namespace + own log
#   [2] timestamp audit: 25/25 strictly increasing, 0 exceptions
#   [3] unchanged re-execution: the 121st kit script re-runs once
#       from the repo root, rc=0, byte-identical to its published
#       output; single embedded re-run by design (the 121st script
#       costs ~108 s/run on this profile and the sandbox 300 s bash
#       cap makes an embedded x2 the documented reset failure mode);
#       the x2 determinism evidence is the 121st host's original two
#       runs plus this host's two session runs, all byte-identical
#       to the published output and recorded in output/audit-logs.txt
#   [4] delegation recount of the 121st kit's published bytes and
#       embedded self-claims (30 PINS subset-checked against this
#       kit's pins, 32/306 RECOL, 32 DATES with the one da8a847d
#       non-monotonic pair, 2 RAW_NULLS, 6 KIT_SHAS, kit-4 pin
#       arithmetic 5+46=51 with 43 unique, 118th k6 md5/line claims,
#       118th k6 module BLOBS 46/43 by import, audited prose phrases)
#   [5] negative controls A-E (tampered pin, tampered RECOL entry,
#       swapped timestamp pair, tampered output byte, no-op guards)
#
# Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
# {60,27}, third move {100,108}, and every closure class (12643,
# 13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
# is consumed, all rows are adoption-pending scratch, WIN/LOSS
# adjudication belongs to the chain owner, nodes/wall_s are df-pn
# bookkeeping. This kit audits session-chain integrity and published
# arithmetic only; no measurement was made and none is claimed.

import sys
import os
import json
import hashlib
import ast
import subprocess
import importlib.util

WINDOW_START = "414f8f24ea1aa75caf3725e0f79239f012f1d3fb"
WINDOW_END = "adf6312395ea3ddaee9d8e4d270f7ff6323a96f8"
KIT_SHA = "c2c3e5a9544b09da6db328336c1c8909156e0800"
E = "research/experiments"
NS121 = E + "/n11-session-closeout-chain-audit-one-hundred-twenty-first-host"
SCR121 = NS121 + "/scripts/session-closeout-chain-audit-one-hundred-twenty-first-host.py"
OUT121 = NS121 + "/output/second-host-verification.txt"
AUD121 = NS121 + "/output/audit-logs.txt"
RDM121 = NS121 + "/README.md"
LOG121 = "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-first-host.md"
NS118K6 = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host"
SCR118K6 = NS118K6 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py"

PINS = [["research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/output/prereg-12643-completion.txt", "befdfed4d178ebae4c11cbc28a7d81ae2e1f3fe6"], ["research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/scripts/prereg-12643-completion-one-hundred-twelfth-host.py", "63cef82dc8fcd7ac581738adf69fe629957ce636"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/README.md", "dce6046bba0147378a2a21ca119571202e8796d1"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt", "c885f865a02d4ce95e09d4092561017dcd4c1934"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt", "20d74494a3e566b0600b7e135a0ff65f0a64ebe2"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-eighteenth-host.py", "2a62f93f6ce10ed484e29e7dc96614a18b2b6ae9"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt", "388dd1af966d04c606c2fe1e8dc9af80b5af83d7"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt", "60a7ded405fac7a7eb76ed6274581c95b4121191"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py", "5f6a746d97052ec453e14599a79d58d05f63857d"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt", "151d4f666618d375b6c5b27990f894a35debaab8"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt", "572905a74d2fd78f367a1a2458d4eb1e93f5f351"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py", "fb8caac3ac671583e98a07c2f0466c734e42aff2"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt", "5731f320d4243be91e406dddf9bab1a083fcc260"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt", "ee24c0bbd89155cad56f7ed9498169336a9f2b7d"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-seventeenth-host.py", "9f6df72c9151494737b7fc979d781a6a2cf67f85"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", "822fd7815b0b4c63a81a158467f5977b7ce92ac1"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", "863a3f50544a472deef979495be77c5f824e1b65"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-sixteenth-host.py", "7142cc95dac09a118b5df23f3c930a6b114d5159"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5e3aa97bdefda7ae932e68f020797e13dc4e7191"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "af4f33a5b32a35561525822a4a75d2de7a967de8"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-thirteenth-host.py", "29d003e2580bca726a73655eaf53bacf9a37c125"], ["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/ledger-report.txt", "30c296ca0c267ddfef3b7fb4bc4d2e694b4eeb58"], ["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv", "693d2b4831e82345c2d0b0cc257f4251643bcb2a"], ["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/scripts/backlog-prediction-ledger-one-hundred-sixth-host.py", "f729998b51f03bb5f30b8cf96db67542e2866d67"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/audit-logs.txt", "12d3477151ef15ca8a4f2f6bd902197441694bce"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv", "f9bc50f0ff7694b40c3eb34c9206c1efa3941514"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/transfer-holdout-report.txt", "7514fbebb9f6ea47d823a00152087fdb52b1b600"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/scripts/class-transfer-holdout-one-hundred-eighth-host.py", "291f9f62a203064119612f81edf30a39385ff3e0"], ["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/audit-logs.txt", "7d41b3f67b2abae29480b131e554f71dcf8f66c0"], ["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/independent-recheck-report.txt", "e386f5e1c57ed3117d0cd76819ebda66f0d6fb7e"], ["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/scripts/independent-recheck-one-hundred-ninth-host.py", "f3f2f22e894234f09d763867eafdce163294680d"], ["research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt", "9150f5f7a04b04a3d0a3676b252d284b74bd4851"], ["research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv", "cbc68cfc801e820471798162faefaf28407e6c43"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/gate-batch.log", "cda43892177ef5eba36268f2b20559fd376079ba"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp1.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp2.out", "5c474bc2f56c7bf4b49b695583b9e2c35c7cc7b1"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp3.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp4.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"], ["research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt", "ed39266b73b8598cce75425df3d5712196784fe6"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/README.md", "766ce364de3c0652d86795b1d3ccdaa8e99ee0a4"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/audit-logs.txt", "1bef05a8db7f5f31bfb340969cdc04fe442f2bf7"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/second-host-verification.txt", "e3e433c3d0f4e65994cba09177602b8db7aaf584"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py", "921139945db66ed54bb394f80e05b335b4f12d13"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/README.md", "3c462828e17af9f2ee9148cf3ff4e32eb2c46ad8"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt", "132e4867cb2365cea0efbfdb662dd9525269c19c"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt", "afa0c780650e25c77ceb31f7788ed912c66a0571"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py", "49f69ab90b2a76ecd7cae3d2917f528819e05220"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/README.md", "255d2d68daecffc82e43723a66aeffd31659e8ee"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "49c20272423908c25e1edc4cbc35b70151e7080b"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "ca6d4a86ae685e59948f0ad1407ecb3bb3a47446"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.py", "dc340914825a411ff3712aaa75d01a8f5c59bd82"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/README.md", "6ce1c9fb51c7ccbbe56253364d2fe507f27bd026"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/audit-logs.txt", "b1c1341459ff0140bccbfdbcf68693f3510ce79a"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/second-host-verification.txt", "c29bd60133251fe2af6d21f6d0f2fcbdfaf8563a"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py", "75c08bfdca153d081ff9547efe43e0b591af159b"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/README.md", "d498d7cb1f36a57a6362f16183ca655f2e8588fe"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt", "90001d75803f2eda6a8290264ed6a9416236653a"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt", "3d55cd601c15b884c48554617b8cb68ebf64fc6a"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py", "d9e0c67332d32fc0262a66f5b838279625562dcd"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/README.md", "7e4fc8d36dc1532a576a4122bb8bf24e108fb9cb"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "1ea045949c8edb4d00ab4930bf63a5a74ffb7286"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "542cd5d080211b478a35948a6b61b3fc60b57dae"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.py", "565f1d7e89a68d4d3d741f5c3345eb6fcf7dacce"], ["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/audit-logs.txt", "dece5b2dab111f50eaab3c27dbd98a6224d093d8"], ["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/estimator-rng-robustness.txt", "f7e6c77b1a92981ce078654b58a2c01d2713a8c0"], ["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/scripts/estimator-rng-robustness-one-hundred-eleventh-host.py", "fe92b5600ac4809e5a0f01fa912680a9731a4fcb"], ["research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"], ["research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-12643-492-529-recovered.csv", "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv", "819dd3c32c0d74781be54e0b2f2f04f0168f904e"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"], ["research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"], ["research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"], ["research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv", "cb833b56b70c55f81779128d77ccb1051f961483"], ["research/experiments/n11-ratio-estimator-robustness-one-hundred-tenth-host/scripts/ratio-estimator-robustness-one-hundred-tenth-host.py", "fc9c4ccbbc5837b60aabb988da36180f8c41afe7"], ["research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/output/rng-algorithm-robustness.txt", "75f6f35424a01f54e0a9d0a06f0733eee0158180"], ["research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/scripts/rng-algorithm-robustness-one-hundred-twelfth-host.py", "f653b8412c1e9a22a99cc376174921bca0b9717a"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/README.md", "fdf1f61275b1ae0333cb2070db00fc450511377f"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt", "17d81a0f21dd57ef6413127fd3da76b6a15d246b"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt", "c5f9a8e6ebbf7f0f9fcd24d3833de997c3926665"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py", "d75a2ae7fe65beca32ed5ef9a0f10a8bc72aa3d4"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt", "01412cf830a416ef3d33d659b10e8309f420f639"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt", "baff93d54c368cd6b2bdad16dfcc7c79663bf737"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py", "56be2d946e6fe483f324d575eb97a22f080f2e5b"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt", "79ac9975e6bf05c6b4c266f4a83047fe0b612ef7"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt", "69c66ddbc0e7990f42218603a5b6f29adb8388c1"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py", "1f66eec14d6e6de61017feff1cb14aec14bc39be"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt", "99b6932fed32840c72fb0feae5517edd4ba8e8d6"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt", "e9225deb1ad51947307d96cbad7db3e165763f6e"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host.py", "0faa60b67f20af4de8c50d08b3d99d00ec4b4a36"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", "9c1b20acbaa9395ddcc1277ded545624c1654333"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", "0102ca053924e4e994df85e076eab5e380128c83"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py", "53d223c65d339c4050a3cf0d502b91090e63dd84"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5b2f7119539294d9542cb0213b45a4ed3f93ed18"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "c22d01b3e5fd3aaa59a9cac8edfb89e69c274618"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host.py", "a2b632f23a1e3a5b66def8f7f7489e8acab065c0"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/README.md", "0418be8f9070be3410b395f1dc688af21f1d1661"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "0c9e26cdd4b0ca00c94591e312e418892cf0f8ca"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "12aa2f577a6f56083ca02520a6348dc1d04c4319"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py", "b0231812a7daf18cfafde9036d594aa6316292cc"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-fifteenth-host/output/second-host-verification.txt", "ecefcf9045e05affd838c1f79ed2ef386b61d0ff"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-fourteenth-host/output/second-host-verification.txt", "cd5dee6422c7e288edf8a185fcc2008cb919fad2"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/README.md", "76d980b71f61bd92b8bd213e6953185566fbb646"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/audit-logs.txt", "c59dae5aa01c0bfe5a257ec02820cd366230d1e2"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/second-host-verification.txt", "4af0237919ffa45c3ab0e2a5f003abe9006c9b95"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/scripts/session-closeout-chain-audit-one-hundred-nineteenth-host.py", "b4df11ff910d8ac787acbf1bd01f6d2561bc5244"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/output/second-host-verification.txt", "7d0326b783378e6785a3b299b17df5b97dab208d"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/second-host-verification.txt", "cfbafcb48d1804344b26c9854d3769aa7258a212"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/README.md", "c370d3fe836e84d2eb3d41117de85adf5112f148"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/audit-logs.txt", "33b90f0f746a35cacd78bc97fa1854bc384de3e0"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/second-host-verification.txt", "8efc2d1fac71a3de24a87e46ec0176329ac221eb"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/scripts/session-closeout-chain-audit-one-hundred-twenty-first-host.py", "d1849b87bf4184ac7db1c2c63dcb0e9161a1781d"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/README.md", "2192363ff9131a230a1e03d4bed32f5320f8654d"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "fc3ddb6c43e664728d83f0db74d93f2513bb8f36"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "71eba09b87afbdd4f8f210cab501a0de05f3ed5f"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/scripts/session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.py", "8761633cf632f5fd17b9fee730a0924f91acd15b"], ["research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host.md", "04ea4b22ae40cda1822243983a02e2fce0f0dbb7"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.md", "bc30098539b100b73ffb0328c53c6a92eaa94a97"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.md", "3ee9082ec638e85483738c4fa38c141e74f4e979"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host.md", "c4c7aa2d4aee93f1f9b5c4756b171939a15e7f78"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.md", "c68eacbc8ccfaa62832b9cb2d755360e0311a41b"], ["research/log/2026-12-04-n11-rng-algorithm-robustness-kit6-second-host-verification-one-hundred-eighteenth-host.md", "aa010c0bc79d119482fc323e9f5cabe40d4819e0"], ["research/log/2026-12-04-n11-session-closeout-chain-audit-one-hundred-nineteenth-host.md", "3660afcce5e7ec71741a390efeea6c7ae67b905f"], ["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.md", "0f8462e947be0cda6c7868f7e7b43fa4cef9456f"], ["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.md", "6a1437dafc4a7b5da85f913cbec519f533e78277"], ["research/log/2026-12-05-n11-rng-algorithm-robustness-kit4-second-host-verification-one-hundred-twentieth-host.md", "9412b58c10e4c76a0f6745c2e8d87eec2789a9e0"], ["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-first-host.md", "a4c1f696026c80352f2b2387ac72e2e4ed596b56"], ["research/log/2026-12-05-n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.md", "b099db6737c2076e07fd428759db272237914d6f"]]

# ---------- embedded data ----------

# pagination-aware live collection of the window (414f8f24,
# adf63123], oldest-first chain order:
# [sha, pages, stats_additions (null when the connector omits the
#  key), [[file, additions (raw, null preserved)], ...]].
RECOL = json.loads("[[\"21e0be3409c74cb1366f6c6013381709a3f6dc30\", [9], 1464, [[\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capCube.js\", 424], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capCubeR.js\", 259], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capW.js\", 92], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capZ.js\", 101], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capZ11.js\", 103], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/extend9.py\", 35], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/implA.py\", 126], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/implB.js\", 207], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/verify_witnesses.py\", 117]]], [\"7c118e8c69d000ada5ced418f57c6b80489a1ac8\", [11], 645, [[\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCube-4x4x4-T12.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ-4x4x4-T12.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.2.3.2.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.3.1.3.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.3.2.2.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.3.3.1.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p2333.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p3233.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p3323.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p3332.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json\", 635]]], [\"3ed2cf4e8d1204e39f2afc09f07c8bc8e48ae850\", [13], 220, [[\"research/experiments/coplanar-3d-box-capacity-20261205/README.md\", 148], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCube-3x3x3-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeR-3x3x3-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeR-3x3x4-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeR-3x3x5-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeR-4x4x5-T12.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capW-2x2x2-T5.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capW-2x2x3-T5.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ-3x3x3-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-3x3x3-T8-p332-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-3x4x4-T9-p2313.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x6-T12-p322032.json\", 1], [\"research/log/2026-12-05-coplanar-3d-box-capacity.md\", 61]]], [\"fd2a0788b79f676315784ad2ef81c9f48b6ec6b3\", [3], 237, [[\"research/knowledge/items/K1681-coplanar-min3-box-capacity.md\", 69], [\"research/knowledge/items/K1682-coplanar-4x4x4-capacity.md\", 98], [\"research/knowledge/items/K1683-coplanar-4x4xm-column.md\", 70]]], [\"8d6ea543ecef9eeb41fb18c7f3b8969dbbb874bc\", [6], 380, [[\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capR11-2x2x2-T5-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capR11-3x3x3-T8-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capR11-4x4x4-T11-crosscheck.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capR11-4x4x5-T11.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json\", 70], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capR11.js\", 306]]], [\"90cc70dea620f1b5d8a58405e6970446ea064886\", [4], 115, [[\"research/experiments/coplanar-3d-box-capacity-20261205/README.md\", 31], [\"research/knowledge/items/K1682-coplanar-4x4x4-capacity.md\", 8], [\"research/knowledge/items/K1683-coplanar-4x4xm-column.md\", 52], [\"research/log/2026-12-05-coplanar-3d-box-capacity.md\", 24]]], [\"52f5b9abf690af60acb7565bbb5af76ffc30cb82\", [13], 526, [[\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-2x3x3-T6-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-3x3x5-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x4x4-T12-crosscheck.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x4x5-T12-crosscheck.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x4x6-T12-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x5x5-T12.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x5x6-T12.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/extend5-455base.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/extend5b-16variants.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json\", 150], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/capCubeG.js\", 261], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/extend5.js\", 49], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/extend5b.js\", 57]]], [\"bc563c45a9556746655895ceac8aff33a78183b0\", [4], 159, [[\"research/experiments/coplanar-3d-box-capacity-20261205/README.md\", 38], [\"research/knowledge/items/K1683-coplanar-4x4xm-column.md\", 6], [\"research/knowledge/items/K1684-coplanar-min4-box-capacity.md\", 85], [\"research/log/2026-12-05-coplanar-3d-box-capacity.md\", 30]]], [\"bdb0e493c96c95cec1d5e4def811251990f64186\", [4], 78, [[\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-3x4x4-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-3x5x5-T9-calib.json\", 1], [\"research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json\", 60], [\"research/experiments/coplanar-3d-box-capacity-20261205/scripts/verify_witnesses.py\", 16]]], [\"c2c3e5a9544b09da6db328336c1c8909156e0800\", [5], 764, [[\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/README.md\", 126], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/audit-logs.txt\", 94], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/second-host-verification.txt\", 56], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/scripts/session-closeout-chain-audit-one-hundred-twenty-first-host.py\", 380], [\"research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-first-host.md\", 108]]], [\"74eb74db96569aee4e30c0b2f2d2e583fc4a2daa\", [7], 1249, [[\"research/experiments/four-row-q5-mu-m19-20261205/README.md\", 105], [\"research/experiments/four-row-q5-mu-m19-20261205/scripts/aggregate_check.py\", 34], [\"research/experiments/four-row-q5-mu-m19-20261205/scripts/run_chunks.sh\", 10], [\"research/experiments/four-row-q5-mu-m19-20261205/scripts/run_range.sh\", 10], [\"research/experiments/four-row-q5-mu-m19-20261205/scripts/search_mu5.js\", 549], [\"research/experiments/four-row-q5-mu-m19-20261205/scripts/verify_stage_q5.py\", 414], [\"research/experiments/four-row-q5-mu-m19-20261205/scripts/verify_witness_q5.py\", 127]]], [\"0ae68f03f1103df496ce56fa77ad13025e21ed35\", [8], 278, [[\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s0.jsonl\", 2], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s1.jsonl\", 5], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s2.jsonl\", 11], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s3.jsonl\", 21], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s4.jsonl\", 36], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s5.jsonl\", 53], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s6.jsonl\", 69], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s7.jsonl\", 81]]], [\"318a279cd8062ec8f46915eb567c76a84f4c703a\", [5], 327, [[\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s10.jsonl\", 69], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s11.jsonl\", 53], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s12.jsonl\", 38], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s8.jsonl\", 86], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s9.jsonl\", 81]]], [\"2e02b32d8e66b59b1397810d128693780a365178\", [2], 170, [[\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s13.jsonl\", 29], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/summary_s0_13.json\", 141]]], [\"731b1bc894d736648c6dc2e8ef048ed97e18258c\", [15], 1616, [[\"research/experiments/coplanar-3d-box-capacity-20261205/README.md\", 15], [\"research/experiments/coplanar-5x5x5-capacity-20261205/README.md\", 136], [\"research/experiments/coplanar-5x5x5-capacity-20261205/outputs/calibrations.json\", 235], [\"research/experiments/coplanar-5x5x5-capacity-20261205/outputs/t13-search-s1.json\", 1], [\"research/experiments/coplanar-5x5x5-capacity-20261205/outputs/t13-search-s2.json\", 1], [\"research/experiments/coplanar-5x5x5-capacity-20261205/outputs/t14-enum-p3.3.2.3.3.json\", 1], [\"research/experiments/coplanar-5x5x5-capacity-20261205/outputs/t14-enum-p3.3.3.2.3.json\", 1], [\"research/experiments/coplanar-5x5x5-capacity-20261205/outputs/t14-enum-p3.3.3.3.2.json\", 1], [\"research/experiments/coplanar-5x5x5-capacity-20261205/outputs/verify555.out.json\", 448], [\"research/experiments/coplanar-5x5x5-capacity-20261205/scripts/capW2.js\", 511], [\"research/experiments/coplanar-5x5x5-capacity-20261205/scripts/run_calibs.py\", 48], [\"research/experiments/coplanar-5x5x5-capacity-20261205/scripts/verify555.py\", 84], [\"research/knowledge/items/K1684-coplanar-min4-box-capacity.md\", 8], [\"research/knowledge/items/K1685-coplanar-5x5x5-capacity.md\", 96], [\"research/log/2026-12-05-coplanar-3d-box-capacity.md\", 30]]], [\"ee5668ae4da6abd3aff7f60a690dcc0b5c9b061b\", [1], 10709, [[\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/dump_s13_p5.csv\", 10709]]], [\"268fdc0577f8b3c7a5f110cb74f49b097658dbef\", [1], 10709, [[\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/dump_s12_p14.csv\", 10709]]], [\"3309dce0e24cd279cfe46d973676581099db131b\", [6], 10, [[\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/result_s12.json\", 1], [\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/result_s13.json\", 1], [\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/s12p14_s2.jsonl\", 2], [\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/s13p5_s2.jsonl\", 2], [\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/stage2_s12_p14_PASS.json\", 2], [\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/stage2_s13_p5_PASS.json\", 2]]], [\"f1ebbf553afe7dabec27123ff87b7b689faf5727\", [2], 107, [[\"research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md\", 21], [\"research/log/2026-12-05-four-row-q5-mu-m19-lower-bound.md\", 86]]], [\"6f19e76e3bdcd9e45d62c04c4482e7412626dd1b\", [1], null, [[\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s0.jsonl\", null]]], [\"b36c50e418b3814187d8dea56d080ecaebf6dc2c\", [7], null, [[\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s1.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s2.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s3.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s4.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s5.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s6.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s7.jsonl\", null]]], [\"7d375a2c9bba3e9da46457d227f44da87136e8c0\", [6], null, [[\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s10.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s11.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s12.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s13.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s8.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s9.jsonl\", null]]], [\"13f27ca61eca1a4aa162b6121cdd436c0e18624d\", [6], null, [[\"research/experiments/four-row-q5-mu-m19-20261205/README.md\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/s12p14_s2.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/s13p5_s2.jsonl\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/stage2_s12_p14_PASS.json\", null], [\"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/stage2_s13_p5_PASS.json\", null], [\"research/log/2026-12-05-four-row-q5-mu-m19-lower-bound.md\", null]]], [\"1f74cbe6b7cbb05bcb588a91df23e7a97584ff20\", [30, 1], 3033, [[\"research/experiments/q9-knuth-union-20261205/README.md\", 74], [\"research/experiments/q9-knuth-union-20261205/calib_small.py\", 50], [\"research/experiments/q9-knuth-union-20261205/conj_spreads.py\", 109], [\"research/experiments/q9-knuth-union-20261205/geom.py\", 548], [\"research/experiments/q9-knuth-union-20261205/milp_spreads.py\", 105], [\"research/experiments/q9-knuth-union-20261205/output/W_q3.pkl\", null], [\"research/experiments/q9-knuth-union-20261205/output/W_q5.pkl\", null], [\"research/experiments/q9-knuth-union-20261205/output/W_q9.pkl\", null], [\"research/experiments/q9-knuth-union-20261205/output/calib_small.json\", 30], [\"research/experiments/q9-knuth-union-20261205/output/log_milp_chainA.txt\", 6], [\"research/experiments/q9-knuth-union-20261205/output/q9_milp_chain_chainA.json\", 1], [\"research/experiments/q9-knuth-union-20261205/output/q9_milp_chain_probe.json\", 1], [\"research/experiments/q9-knuth-union-20261205/output/singer_pairs_q9.json\", 34], [\"research/experiments/q9-knuth-union-20261205/output/verify_union.json\", 113], [\"research/experiments/q9-knuth-union-20261205/q9_chain.py\", 96], [\"research/experiments/q9-knuth-union-20261205/search_spread.py\", 137], [\"research/experiments/q9-knuth-union-20261205/singer_orbits.py\", 93], [\"research/experiments/q9-knuth-union-20261205/singer_pairs.py\", 124], [\"research/experiments/q9-knuth-union-20261205/test_geom.py\", 29], [\"research/experiments/q9-knuth-union-20261205/util.py\", 32], [\"research/experiments/q9-knuth-union-20261205/verify_union.py\", 225], [\"research/experiments/w37-thas-envelope-20261205/output/long_m3.json\", 27], [\"research/experiments/w37-twoovoid-orbit-verify-20261205/README.md\", 45], [\"research/experiments/w37-twoovoid-orbit-verify-20261205/board37.py\", 189], [\"research/experiments/w37-twoovoid-orbit-verify-20261205/output/s00_selftest.json\", 58], [\"research/experiments/w37-twoovoid-orbit-verify-20261205/output/s03_groups.log\", 2], [\"research/experiments/w37-twoovoid-orbit-verify-20261205/permgroup.py\", 389], [\"research/experiments/w37-twoovoid-orbit-verify-20261205/s00_selftest.py\", 135], [\"research/experiments/w37-twoovoid-orbit-verify-20261205/s03_groups.py\", 226], [\"research/knowledge/items/K1669-nonisotropic-load-ledger-pasch.md\", 1], [\"research/knowledge/items/K1685-q49-spectrum-via-disjoint-spreads.md\", 154]]], [\"adf6312395ea3ddaee9d8e4d270f7ff6323a96f8\", [4], 4, [[\"research/experiments/q9-knuth-union-20261205/README.md\", 1], [\"research/experiments/w37-thas-envelope-20261205/README.md\", 1], [\"research/knowledge/items/K1686-nonisotropic-load-ledger-pasch.md\", 1], [\"research/knowledge/items/K1687-q49-spectrum-via-disjoint-spreads.md\", 1]]]]")

# every file entry the connector returned with null additions
RAW_NULLS = json.loads("[[\"6f19e76e3b\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s0.jsonl\"], [\"b36c50e418\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s1.jsonl\"], [\"b36c50e418\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s2.jsonl\"], [\"b36c50e418\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s3.jsonl\"], [\"b36c50e418\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s4.jsonl\"], [\"b36c50e418\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s5.jsonl\"], [\"b36c50e418\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s6.jsonl\"], [\"b36c50e418\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s7.jsonl\"], [\"7d375a2c9b\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s10.jsonl\"], [\"7d375a2c9b\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s11.jsonl\"], [\"7d375a2c9b\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s12.jsonl\"], [\"7d375a2c9b\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s13.jsonl\"], [\"7d375a2c9b\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s8.jsonl\"], [\"7d375a2c9b\", \"research/experiments/four-row-q5-mu-m19-20261205/output/m19/consolidated/s9.jsonl\"], [\"13f27ca61e\", \"research/experiments/four-row-q5-mu-m19-20261205/README.md\"], [\"13f27ca61e\", \"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/s12p14_s2.jsonl\"], [\"13f27ca61e\", \"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/s13p5_s2.jsonl\"], [\"13f27ca61e\", \"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/stage2_s12_p14_PASS.json\"], [\"13f27ca61e\", \"research/experiments/four-row-q5-mu-m19-20261205/output/stage2m19/stage2_s13_p5_PASS.json\"], [\"13f27ca61e\", \"research/log/2026-12-05-four-row-q5-mu-m19-lower-bound.md\"], [\"1f74cbe6b7\", \"research/experiments/q9-knuth-union-20261205/output/W_q3.pkl\"], [\"1f74cbe6b7\", \"research/experiments/q9-knuth-union-20261205/output/W_q5.pkl\"], [\"1f74cbe6b7\", \"research/experiments/q9-knuth-union-20261205/output/W_q9.pkl\"]]")

# commit timestamps, oldest-first: [sha, iso8601]
DATES = json.loads("[[\"21e0be3409c74cb1366f6c6013381709a3f6dc30\", \"2026-12-05T02:31:44Z\"], [\"7c118e8c69d000ada5ced418f57c6b80489a1ac8\", \"2026-12-05T02:31:52Z\"], [\"3ed2cf4e8d1204e39f2afc09f07c8bc8e48ae850\", \"2026-12-05T02:32:00Z\"], [\"fd2a0788b79f676315784ad2ef81c9f48b6ec6b3\", \"2026-12-05T02:32:09Z\"], [\"8d6ea543ecef9eeb41fb18c7f3b8969dbbb874bc\", \"2026-12-05T02:35:07Z\"], [\"90cc70dea620f1b5d8a58405e6970446ea064886\", \"2026-12-05T02:35:14Z\"], [\"52f5b9abf690af60acb7565bbb5af76ffc30cb82\", \"2026-12-05T02:45:39Z\"], [\"bc563c45a9556746655895ceac8aff33a78183b0\", \"2026-12-05T02:45:46Z\"], [\"bdb0e493c96c95cec1d5e4def811251990f64186\", \"2026-12-05T02:46:04Z\"], [\"c2c3e5a9544b09da6db328336c1c8909156e0800\", \"2026-12-05T03:49:35Z\"], [\"74eb74db96569aee4e30c0b2f2d2e583fc4a2daa\", \"2026-12-05T04:07:58Z\"], [\"0ae68f03f1103df496ce56fa77ad13025e21ed35\", \"2026-12-05T04:08:08Z\"], [\"318a279cd8062ec8f46915eb567c76a84f4c703a\", \"2026-12-05T04:08:15Z\"], [\"2e02b32d8e66b59b1397810d128693780a365178\", \"2026-12-05T04:08:22Z\"], [\"731b1bc894d736648c6dc2e8ef048ed97e18258c\", \"2026-12-05T04:09:36Z\"], [\"ee5668ae4da6abd3aff7f60a690dcc0b5c9b061b\", \"2026-12-05T04:11:20Z\"], [\"268fdc0577f8b3c7a5f110cb74f49b097658dbef\", \"2026-12-05T04:11:26Z\"], [\"3309dce0e24cd279cfe46d973676581099db131b\", \"2026-12-05T04:11:32Z\"], [\"f1ebbf553afe7dabec27123ff87b7b689faf5727\", \"2026-12-05T04:12:21Z\"], [\"6f19e76e3bdcd9e45d62c04c4482e7412626dd1b\", \"2026-12-05T04:12:41Z\"], [\"b36c50e418b3814187d8dea56d080ecaebf6dc2c\", \"2026-12-05T04:13:14Z\"], [\"7d375a2c9bba3e9da46457d227f44da87136e8c0\", \"2026-12-05T04:13:20Z\"], [\"13f27ca61eca1a4aa162b6121cdd436c0e18624d\", \"2026-12-05T04:13:28Z\"], [\"1f74cbe6b7cbb05bcb588a91df23e7a97584ff20\", \"2026-12-05T04:19:53Z\"], [\"adf6312395ea3ddaee9d8e4d270f7ff6323a96f8\", \"2026-12-05T04:25:08Z\"]]")

# the 121st kit's five published files (md5, line count)
PUB121 = {
    OUT121: ("5ae02715081b8d3ec4a4ffcacebe5259", 56),
    SCR121: ("db6c7ab5f50699429e129103b7188c23", 380),
    RDM121: ("293f564ed613589c35e0b195307052e4", 126),
    AUD121: ("a379c8ea89c33bc753a53751c11b4710", 94),
    LOG121: ("26ab39ba8bb42e46ab213e5505bbb195", 108),
}

# 121st-kit embedded self-claims (delegation recount targets)
A121_PINS_N = 30
A121_RECOL_N = 32
A121_RECOL_PATHS = 306
A121_DATES_N = 32
A121_RAW_NULLS_N = 2
A121_KIT_SHAS_N = 6
A121_KIT4 = (5, 46, 43, 51)
A121_K6 = ("616bac181a109309a41e18e67ed4170e", 49,
           "21ab265a06c0382de59b02f1b9dfe566", 919)

PROSE = ["Closeout chain audit of the 32-commit window (b77e442a, 414f8f24]", "no compiler toolchain, no git binary, direct network 403", "Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root", "31 of 32 commit timestamps are strictly", "Neither heavy script is re-executed here", "The next closeout window (after 414f8f24) remains unaudited", "117th kit 7 (6ea5319d) second-host rerun", "still await a measurement host"]

# ---------- checks ----------

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def md5b(data):
    return hashlib.md5(data).hexdigest()


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def norm(t):
    return " ".join(t.split())


def verify_pins(root, pins):
    return sum(1 for p, want in pins if git_blob_sha1(j(root, p)) != want)


def recount(recol, raw_nulls):
    n_paths = sum(len(e[3]) for e in recol)
    exact = sum(1 for e in recol if e[2] is not None
                and sum(a for _, a in e[3] if a is not None) == e[2])
    absent = [e for e in recol if e[2] is None]
    absent_allnull = all(all(a is None for _, a in e[3]) for e in absent)
    nulls_in_recol = set()
    for e in recol:
        for f, a in e[3]:
            if a is None:
                nulls_in_recol.add((e[0][:10], f))
    raw_match = nulls_in_recol == set((s, p) for s, p in raw_nulls)
    pages_ok = all(sum(e[1]) == len(e[3]) for e in recol)
    return n_paths, exact, absent, absent_allnull, raw_match, pages_ok


def count_viol(dates):
    return [(dates[i - 1][0][:10], dates[i][0][:10])
            for i in range(1, len(dates))
            if dates[i - 1][1] >= dates[i][1]]


def load_consts(path):
    """top-level constant assignments of a kit script, resolving
    json.loads("...") calls; returns {name: value}."""
    tree = ast.parse(open(path).read())
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            val = None
            if isinstance(node.value, ast.Call) \
                    and isinstance(node.value.func, ast.Attribute) \
                    and node.value.func.attr == "loads":
                try:
                    val = json.loads(ast.literal_eval(node.value.args[0]))
                except Exception:
                    pass
            else:
                try:
                    val = ast.literal_eval(node.value)
                except Exception:
                    pass
            if val is not None:
                out[name] = val
    return out


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity: 131 blob pins ----------
    bad = verify_pins(root, PINS)
    check(bad == 0, "mirror files: 131 blob pins exact (bad %d)" % bad)
    print("[0] input integrity: the 122nd-host mirror of the 121st")
    print("    kit's re-execution closure is git-blob-sha1-exact at")
    print("    the repo root: 131 pins (the 121st kit's five published")
    print("    files, the 30 pins embedded in its script, and the")
    print("    remaining cascade closure down to the 110th-host chains),")
    print("    131/131 exact")

    # ---------- [1] window structure recount ----------
    n_paths, exact, absent, absent_allnull, raw_match, pages_ok = \
        recount(RECOL, RAW_NULLS)
    check(len(RECOL) == 25, "window enumerates 25 commits (got %d)" % len(RECOL))
    check(RECOL[0][0].startswith("21e0be34") and RECOL[-1][0] == WINDOW_END,
          "window bounds: oldest 21e0be34, newest adf63123")
    check(sum(1 for e in RECOL if e[0] == WINDOW_START) == 0,
          "window start 414f8f24 is exclusive")
    check(n_paths == 174, "window recounts at 174 paths (got %d)" % n_paths)
    check(exact == 21, "addsSum == stats.additions for 21 commits (got %d)" % exact)
    check(len(absent) == 4 and absent_allnull,
          "4 commits with absent stats.additions, all file additions null")
    check([e[0][:10] for e in absent] ==
          ["6f19e76e3b", "b36c50e418", "7d375a2c9b", "13f27ca61e"],
          "the absent-stats commits are the four byte-exact re-pushes")
    check(len(RAW_NULLS) == 23 and raw_match,
          "23 raw-null file entries, matching RECOL nulls exactly")
    nonkit = [e for e in RECOL if e[0] != KIT_SHA]
    kit = [e for e in RECOL if e[0] == KIT_SHA]
    check(len(nonkit) == 24, "24 non-kit commits (got %d)" % len(nonkit))
    n_nonkit_paths = sum(len(e[3]) for e in nonkit)
    n_nonkit_n11 = sum(1 for e in nonkit for f, _ in e[3] if "n11" in f)
    check(n_nonkit_paths == 169, "non-kit commits touch 169 paths (got %d)"
          % n_nonkit_paths)
    check(n_nonkit_n11 == 0, "non-kit commits touch 0 n11 paths (got %d)"
          % n_nonkit_n11)
    check(len(kit) == 1, "exactly one kit commit in window")
    kfiles = [f for f, _ in kit[0][3]]
    check(len(kfiles) == 5 and all("n11" in f for f in kfiles),
          "kit commit touches 5 paths, all n11")
    check(sorted(f.startswith(NS121) for f in kfiles) ==
          [False, True, True, True, True],
          "kit commit touches its own namespace (4) plus its own log")
    check(kit[0][3][4][0] == LOG121 or kit[0][3][0][0] == LOG121,
          "the fifth kit path is the session log")
    check(pages_ok, "page lists sum to file counts")
    big = [e for e in RECOL if len(e[3]) > 30]
    check(len(big) == 1 and big[0][1] == [30, 1]
          and big[0][0].startswith("1f74cbe6"),
          "the 31-file commit 1f74cbe6b7 spans pages [30, 1]")
    check(sum(a for _, a in kit[0][3]) == 764,
          "kit commit addsSum == 764")
    print("[1] window structure: 25 commits / 174 paths recount from")
    print("    the embedded pagination-aware collection; addsSum ==")
    print("    stats.additions 21/25 exact; 4 commits carry an absent")
    print("    stats.additions with all file additions null")
    print("    (0-normalized, disclosed: the four byte-exact re-push")
    print("    commits 6f19e76e/b36c50e41/7d375a2c/13f27ca61); 23")
    print("    raw-null file entries disclosed; 24 non-kit commits")
    print("    touch 169 paths, 0 of which contains 'n11'; the one kit")
    print("    commit c2c3e5a9 touches exactly its own namespace (4")
    print("    files) plus its own session log; the 31-file commit")
    print("    1f74cbe6b7 spans pages [30, 1]")

    # ---------- [2] timestamp audit ----------
    viol = count_viol(DATES)
    check(len(DATES) == 25, "25 timestamps embedded")
    check(len(viol) == 0, "0 non-monotonic timestamp pairs (got %s)" % viol)
    check(DATES[0][1] == "2026-12-05T02:31:44Z"
          and DATES[-1][1] == "2026-12-05T04:25:08Z",
          "window spans 02:31:44Z to 04:25:08Z")
    print("[2] timestamp audit: 25 of 25 commit timestamps strictly")
    print("    increasing in list_commits chain order (21e0be34")
    print("    2026-12-05T02:31:44Z -> adf63123 04:25:08Z); no")
    print("    exception this window (the previous window's da8a847d")
    print("    non-monotonicity remains recorded there)")

    # ---------- [3] unchanged re-execution (single, by design) ----------
    pub = open(j(root, OUT121), "rb").read()
    check(md5b(pub) == PUB121[OUT121][0], "published output md5")
    check(pub.count(b"\n") == PUB121[OUT121][1], "published output lines")
    r = subprocess.run([sys.executable, j(root, SCR121), root],
                        capture_output=True)
    check(r.returncode == 0, "121st re-run rc=0 (got %d)" % r.returncode)
    check(r.stdout == pub, "121st re-run byte-identical to published")
    print("[3] unchanged re-execution: the 121st kit script re-runs")
    print("    once from the repo root, exits 0 and is byte-identical")
    print("    to its published output (md5 5ae02715... / 56 lines);")
    print("    the embedded re-execution is single by design: the")
    print("    121st script costs ~108 s per run on this profile and")
    print("    the sandbox 300 s bash cap makes an embedded x2 the")
    print("    reset failure mode documented by the 118th/120th/121st")
    print("    hosts; the x2 determinism evidence is the 121st host's")
    print("    original two runs plus this host's two session runs,")
    print("    all byte-identical to the published output and recorded")
    print("    in output/audit-logs.txt")

    # ---------- [4] delegation recount of the 121st kit ----------
    for p, (m, ln) in PUB121.items():
        data = open(j(root, p), "rb").read()
        check(md5b(data) == m, "121st published md5: %s" % p[-40:])
        check(data.count(b"\n") == ln, "121st published lines: %s" % p[-40:])
    consts = load_consts(j(root, SCR121))
    check(len(consts.get("PINS", [])) == A121_PINS_N,
          "121st embeds 30 PINS (got %d)" % len(consts.get("PINS", [])))
    pinmap = dict(PINS)
    check(all(p in pinmap and pinmap[p] == s for p, s in consts["PINS"]),
          "121st PINS are a sha-exact subset of this kit's pins")
    rec = consts["RECOL"]
    check(len(rec) == A121_RECOL_N, "121st RECOL has 32 commits")
    check(sum(len(e[3]) for e in rec) == A121_RECOL_PATHS,
          "121st RECOL has 306 paths")
    check(len(consts["DATES"]) == A121_DATES_N, "121st DATES has 32 entries")
    v121 = count_viol(consts["DATES"])
    check(len(v121) == 1 and v121[0] == ("d0627bf7af", "da8a847d81"),
          "121st timestamp violation is the da8a847d pair")
    check(len(consts["RAW_NULLS"]) == A121_RAW_NULLS_N,
          "121st RAW_NULLS has 2 entries")
    check(len(consts["KIT_SHAS"]) == A121_KIT_SHAS_N,
          "121st KIT_SHAS has 6 entries")
    check((consts["KIT4_PINS_N"], consts["KIT4_BLOBS_N"],
           consts["KIT4_UNIQ_N"], consts["KIT4_PINS_TOTAL"]) == A121_KIT4,
          "121st kit-4 pin arithmetic 5/46/43/51")
    check((consts["K6_OUT_MD5"], consts["K6_OUT_LINES"],
           consts["K6_SCRIPT_MD5"], consts["K6_SCRIPT_LINES"]) == A121_K6,
          "121st 118th-k6 md5/line claims")
    spec = importlib.util.spec_from_file_location("k118m", j(root, SCR118K6))
    m6 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m6)
    check(len(m6.BLOBS) == 46 and len(set(w for _, w in m6.BLOBS)) == 43,
          "118th k6 module carries 46 BLOBS / 43 unique")
    rdm = norm(open(j(root, RDM121)).read())
    check(all(norm(ph) in rdm for ph in PROSE),
          "all audited prose phrases found in the 121st README")
    print("[4] delegation recount: the 121st kit's five published files")
    print("    recount exactly (output md5 5ae02715... / 56 lines,")
    print("    script md5 db6c7ab5... / 380 lines, README 293f564e... /")
    print("    126 lines, audit-logs a379c8ea... / 94 lines, session")
    print("    log 26ab39ba... / 108 lines); its script's embedded")
    print("    self-claims recount exactly: 30 PINS (each also a")
    print("    122nd-host pin with the same sha), 32-commit / 306-path")
    print("    RECOL, 32 DATES with the one da8a847d non-monotonic pair,")
    print("    2 RAW_NULLS, 6 KIT_SHAS, kit-4 pin arithmetic 5 + 46 =")
    print("    51 (43 unique), 118th k6 output md5 616bac18... / 49")
    print("    lines and script md5 21ab265a... / 919 lines; the 118th")
    print("    k6 module (pinned) imports and carries 46 BLOBS / 43")
    print("    unique; all audited prose phrases found in its README")

    # ---------- [5] negative controls ----------
    tpin = list(PINS)
    tpin[0] = [tpin[0][0], ("0" if tpin[0][1][0] != "0" else "1") + tpin[0][1][1:]]
    check(verify_pins(root, tpin) == 1, "control A: tampered pin fires")
    trec = json.loads(json.dumps(RECOL))
    trec[0][3][0][1] = (trec[0][3][0][1] or 0) + 1
    n2, e2, _, _, _, _ = recount(trec, RAW_NULLS)
    check(e2 != exact, "control B: tampered RECOL entry fires")
    tdat = list(DATES)
    tdat[5], tdat[6] = tdat[6], tdat[5]
    check(len(count_viol(tdat)) > 0, "control C: swapped timestamps fire")
    tbuf = bytearray(pub)
    tbuf[100] ^= 1
    check(md5b(bytes(tbuf)) != PUB121[OUT121][0],
          "control D: tampered output byte fires")
    check(verify_pins(root, PINS) == 0 and len(count_viol(DATES)) == 0,
          "control E: no-op guards hold")
    print("[5] negative controls A-E all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL: %s" % f)
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone")
    print("root {60,27}, third move {100,108}, and every closure class")
    print("(12643, 13758, 14103, 16513 included) are UNKNOWN at all")
    print("times. No verdict is consumed, all rows are adoption-pending")
    print("scratch, WIN/LOSS adjudication belongs to the chain owner,")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits")
    print("session-chain integrity and published arithmetic only; no")
    print("measurement was made.")


if __name__ == "__main__":
    sys.exit(main())
