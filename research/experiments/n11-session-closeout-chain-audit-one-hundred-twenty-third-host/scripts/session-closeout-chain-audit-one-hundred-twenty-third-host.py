#!/usr/bin/env python3
# n11 123rd host (audit-only): session closeout chain audit of the
# window (adf63123, 7c2d793c], collected at the 123rd-host collection
# HEAD 2026-12-05 via the connector API (get_commit, detail=stats,
# 30 files/page, pages listed per commit; list_commits chain order).
#
# The window contains five kit commits (the 121st host kits 1-4 and
# the 122nd host kit) plus four non-kit commits from the parallel
# lanes (coplanar min=5 boxes / 5x5x5 / 5x5x6 capacity, the K1687
# limit note + m=5 script, the (5,5,6) T=15 chunk records, the
# K1688 5x5x6 capacity item).
#
# Layers:
#   [0] input integrity: 136 git-blob pins covering the full
#       re-execution mirror this host used: the 122nd kit's five
#       published files, the 131 pins embedded in its script, and
#       the cascade closure down to the 110th-host chains, so a
#       future host can rebuild the exact mirror from this pin
#       list alone
#   [1] window structure recount from the embedded pagination-aware
#       collection: 9 commits / 76 paths, addsSum == stats.additions
#       9/9 exact, 0 absent-stats commits, 0 raw-null file entries,
#       4 non-kit commits touch 51 paths with 0 n11 paths, the 5
#       kit commits each touch exactly their own namespace (4
#       files) plus their own session log, every commit fits on a
#       single collection page (max 26 files < 30 cap)
#   [2] timestamp audit: 9/9 strictly increasing, 0 exceptions
#   [3] unchanged re-execution: the 122nd kit script re-runs once
#       from the repo root, rc=0, byte-identical to its published
#       output; single embedded re-run by design (the 122nd script
#       costs ~2 minutes per run on this profile, dominated by its
#       own embedded 121st re-execution, and the sandbox 300 s
#       bash cap makes an embedded x2 the documented reset failure
#       mode); the x2 determinism evidence is the 122nd host's
#       original two runs plus this host's two session runs, all
#       byte-identical to the published output and recorded in
#       output/audit-logs.txt
#   [4] delegation recount of the 122nd kit's published bytes and
#       embedded self-claims (131 PINS subset-checked against this
#       kit's pins, 25/174 RECOL, 25 DATES with 0 non-monotonic
#       pairs, 23 RAW_NULLS, window bounds + kit sha, PUB121 5
#       entries, the 121st delegation constants, kit-4 pin
#       arithmetic 5+46=51 with 43 unique, 118th k6 md5/line claims,
#       118th k6 module BLOBS 46/43 by import, audited prose
#       phrases)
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

import ast
import hashlib
import importlib.util
import json
import os
import subprocess
import sys

WINDOW_START = "adf6312395ea3ddaee9d8e4d270f7ff6323a96f8"
WINDOW_END = "7c2d793c74dca6969678c5507f8ed435e9c68237"
E = "research/experiments"
NS122 = E + "/n11-session-closeout-chain-audit-one-hundred-twenty-second-host"
SCR122 = NS122 + "/scripts/session-closeout-chain-audit-one-hundred-twenty-second-host.py"
OUT122 = NS122 + "/output/second-host-verification.txt"
AUD122 = NS122 + "/output/audit-logs.txt"
RDM122 = NS122 + "/README.md"
LOG122 = "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-second-host.md"
NS121 = E + "/n11-session-closeout-chain-audit-one-hundred-twenty-first-host"
SCR121 = NS121 + "/scripts/session-closeout-chain-audit-one-hundred-twenty-first-host.py"
OUT121 = NS121 + "/output/second-host-verification.txt"
AUD121 = NS121 + "/output/audit-logs.txt"
RDM121 = NS121 + "/README.md"
LOG121 = "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-first-host.md"
PUB121_NAMES = {"OUT121": OUT121, "SCR121": SCR121, "RDM121": RDM121,
                "AUD121": AUD121, "LOG121": LOG121}
NS118K6 = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host"
SCR118K6 = NS118K6 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py"

PINS = [["research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/output/prereg-12643-completion.txt", "befdfed4d178ebae4c11cbc28a7d81ae2e1f3fe6"], ["research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/scripts/prereg-12643-completion-one-hundred-twelfth-host.py", "63cef82dc8fcd7ac581738adf69fe629957ce636"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/README.md", "dce6046bba0147378a2a21ca119571202e8796d1"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt", "c885f865a02d4ce95e09d4092561017dcd4c1934"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt", "20d74494a3e566b0600b7e135a0ff65f0a64ebe2"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-eighteenth-host.py", "2a62f93f6ce10ed484e29e7dc96614a18b2b6ae9"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt", "388dd1af966d04c606c2fe1e8dc9af80b5af83d7"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt", "60a7ded405fac7a7eb76ed6274581c95b4121191"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py", "5f6a746d97052ec453e14599a79d58d05f63857d"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt", "151d4f666618d375b6c5b27990f894a35debaab8"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt", "572905a74d2fd78f367a1a2458d4eb1e93f5f351"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py", "fb8caac3ac671583e98a07c2f0466c734e42aff2"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt", "5731f320d4243be91e406dddf9bab1a083fcc260"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt", "ee24c0bbd89155cad56f7ed9498169336a9f2b7d"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-seventeenth-host.py", "9f6df72c9151494737b7fc979d781a6a2cf67f85"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", "822fd7815b0b4c63a81a158467f5977b7ce92ac1"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", "863a3f50544a472deef979495be77c5f824e1b65"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-sixteenth-host.py", "7142cc95dac09a118b5df23f3c930a6b114d5159"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5e3aa97bdefda7ae932e68f020797e13dc4e7191"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "af4f33a5b32a35561525822a4a75d2de7a967de8"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-thirteenth-host.py", "29d003e2580bca726a73655eaf53bacf9a37c125"], ["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/ledger-report.txt", "30c296ca0c267ddfef3b7fb4bc4d2e694b4eeb58"], ["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv", "693d2b4831e82345c2d0b0cc257f4251643bcb2a"], ["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/scripts/backlog-prediction-ledger-one-hundred-sixth-host.py", "f729998b51f03bb5f30b8cf96db67542e2866d67"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/audit-logs.txt", "12d3477151ef15ca8a4f2f6bd902197441694bce"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv", "f9bc50f0ff7694b40c3eb34c9206c1efa3941514"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/transfer-holdout-report.txt", "7514fbebb9f6ea47d823a00152087fdb52b1b600"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/scripts/class-transfer-holdout-one-hundred-eighth-host.py", "291f9f62a203064119612f81edf30a39385ff3e0"], ["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/audit-logs.txt", "7d41b3f67b2abae29480b131e554f71dcf8f66c0"], ["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/independent-recheck-report.txt", "e386f5e1c57ed3117d0cd76819ebda66f0d6fb7e"], ["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/scripts/independent-recheck-one-hundred-ninth-host.py", "f3f2f22e894234f09d763867eafdce163294680d"], ["research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt", "9150f5f7a04b04a3d0a3676b252d284b74bd4851"], ["research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv", "cbc68cfc801e820471798162faefaf28407e6c43"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/gate-batch.log", "cda43892177ef5eba36268f2b20559fd376079ba"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp1.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp2.out", "5c474bc2f56c7bf4b49b695583b9e2c35c7cc7b1"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp3.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp4.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"], ["research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt", "ed39266b73b8598cce75425df3d5712196784fe6"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/README.md", "766ce364de3c0652d86795b1d3ccdaa8e99ee0a4"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/audit-logs.txt", "1bef05a8db7f5f31bfb340969cdc04fe442f2bf7"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/second-host-verification.txt", "e3e433c3d0f4e65994cba09177602b8db7aaf584"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py", "921139945db66ed54bb394f80e05b335b4f12d13"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/README.md", "3c462828e17af9f2ee9148cf3ff4e32eb2c46ad8"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt", "132e4867cb2365cea0efbfdb662dd9525269c19c"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt", "afa0c780650e25c77ceb31f7788ed912c66a0571"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py", "49f69ab90b2a76ecd7cae3d2917f528819e05220"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/README.md", "255d2d68daecffc82e43723a66aeffd31659e8ee"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "49c20272423908c25e1edc4cbc35b70151e7080b"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "ca6d4a86ae685e59948f0ad1407ecb3bb3a47446"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.py", "dc340914825a411ff3712aaa75d01a8f5c59bd82"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/README.md", "6ce1c9fb51c7ccbbe56253364d2fe507f27bd026"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/audit-logs.txt", "b1c1341459ff0140bccbfdbcf68693f3510ce79a"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/second-host-verification.txt", "c29bd60133251fe2af6d21f6d0f2fcbdfaf8563a"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py", "75c08bfdca153d081ff9547efe43e0b591af159b"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/README.md", "d498d7cb1f36a57a6362f16183ca655f2e8588fe"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt", "90001d75803f2eda6a8290264ed6a9416236653a"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt", "3d55cd601c15b884c48554617b8cb68ebf64fc6a"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py", "d9e0c67332d32fc0262a66f5b838279625562dcd"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/README.md", "7e4fc8d36dc1532a576a4122bb8bf24e108fb9cb"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "1ea045949c8edb4d00ab4930bf63a5a74ffb7286"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "542cd5d080211b478a35948a6b61b3fc60b57dae"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.py", "565f1d7e89a68d4d3d741f5c3345eb6fcf7dacce"], ["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/audit-logs.txt", "dece5b2dab111f50eaab3c27dbd98a6224d093d8"], ["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/estimator-rng-robustness.txt", "f7e6c77b1a92981ce078654b58a2c01d2713a8c0"], ["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/scripts/estimator-rng-robustness-one-hundred-eleventh-host.py", "fe92b5600ac4809e5a0f01fa912680a9731a4fcb"], ["research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"], ["research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-12643-492-529-recovered.csv", "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv", "819dd3c32c0d74781be54e0b2f2f04f0168f904e"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"], ["research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"], ["research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"], ["research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv", "cb833b56b70c55f81779128d77ccb1051f961483"], ["research/experiments/n11-ratio-estimator-robustness-one-hundred-tenth-host/scripts/ratio-estimator-robustness-one-hundred-tenth-host.py", "fc9c4ccbbc5837b60aabb988da36180f8c41afe7"], ["research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/output/rng-algorithm-robustness.txt", "75f6f35424a01f54e0a9d0a06f0733eee0158180"], ["research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/scripts/rng-algorithm-robustness-one-hundred-twelfth-host.py", "f653b8412c1e9a22a99cc376174921bca0b9717a"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/README.md", "fdf1f61275b1ae0333cb2070db00fc450511377f"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt", "17d81a0f21dd57ef6413127fd3da76b6a15d246b"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt", "c5f9a8e6ebbf7f0f9fcd24d3833de997c3926665"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py", "d75a2ae7fe65beca32ed5ef9a0f10a8bc72aa3d4"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt", "01412cf830a416ef3d33d659b10e8309f420f639"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt", "baff93d54c368cd6b2bdad16dfcc7c79663bf737"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py", "56be2d946e6fe483f324d575eb97a22f080f2e5b"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt", "79ac9975e6bf05c6b4c266f4a83047fe0b612ef7"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt", "69c66ddbc0e7990f42218603a5b6f29adb8388c1"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py", "1f66eec14d6e6de61017feff1cb14aec14bc39be"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt", "99b6932fed32840c72fb0feae5517edd4ba8e8d6"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt", "e9225deb1ad51947307d96cbad7db3e165763f6e"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host.py", "0faa60b67f20af4de8c50d08b3d99d00ec4b4a36"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", "9c1b20acbaa9395ddcc1277ded545624c1654333"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", "0102ca053924e4e994df85e076eab5e380128c83"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py", "53d223c65d339c4050a3cf0d502b91090e63dd84"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5b2f7119539294d9542cb0213b45a4ed3f93ed18"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "c22d01b3e5fd3aaa59a9cac8edfb89e69c274618"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host.py", "a2b632f23a1e3a5b66def8f7f7489e8acab065c0"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/README.md", "0418be8f9070be3410b395f1dc688af21f1d1661"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "0c9e26cdd4b0ca00c94591e312e418892cf0f8ca"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "12aa2f577a6f56083ca02520a6348dc1d04c4319"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py", "b0231812a7daf18cfafde9036d594aa6316292cc"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-fifteenth-host/output/second-host-verification.txt", "ecefcf9045e05affd838c1f79ed2ef386b61d0ff"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-fourteenth-host/output/second-host-verification.txt", "cd5dee6422c7e288edf8a185fcc2008cb919fad2"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/README.md", "76d980b71f61bd92b8bd213e6953185566fbb646"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/audit-logs.txt", "c59dae5aa01c0bfe5a257ec02820cd366230d1e2"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/second-host-verification.txt", "4af0237919ffa45c3ab0e2a5f003abe9006c9b95"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/scripts/session-closeout-chain-audit-one-hundred-nineteenth-host.py", "b4df11ff910d8ac787acbf1bd01f6d2561bc5244"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/output/second-host-verification.txt", "7d0326b783378e6785a3b299b17df5b97dab208d"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/second-host-verification.txt", "cfbafcb48d1804344b26c9854d3769aa7258a212"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/README.md", "c370d3fe836e84d2eb3d41117de85adf5112f148"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/audit-logs.txt", "33b90f0f746a35cacd78bc97fa1854bc384de3e0"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/second-host-verification.txt", "8efc2d1fac71a3de24a87e46ec0176329ac221eb"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/scripts/session-closeout-chain-audit-one-hundred-twenty-first-host.py", "d1849b87bf4184ac7db1c2c63dcb0e9161a1781d"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/README.md", "2192363ff9131a230a1e03d4bed32f5320f8654d"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "fc3ddb6c43e664728d83f0db74d93f2513bb8f36"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "71eba09b87afbdd4f8f210cab501a0de05f3ed5f"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/scripts/session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.py", "8761633cf632f5fd17b9fee730a0924f91acd15b"], ["research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host.md", "04ea4b22ae40cda1822243983a02e2fce0f0dbb7"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.md", "bc30098539b100b73ffb0328c53c6a92eaa94a97"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.md", "3ee9082ec638e85483738c4fa38c141e74f4e979"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host.md", "c4c7aa2d4aee93f1f9b5c4756b171939a15e7f78"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.md", "c68eacbc8ccfaa62832b9cb2d755360e0311a41b"], ["research/log/2026-12-04-n11-rng-algorithm-robustness-kit6-second-host-verification-one-hundred-eighteenth-host.md", "aa010c0bc79d119482fc323e9f5cabe40d4819e0"], ["research/log/2026-12-04-n11-session-closeout-chain-audit-one-hundred-nineteenth-host.md", "3660afcce5e7ec71741a390efeea6c7ae67b905f"], ["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.md", "0f8462e947be0cda6c7868f7e7b43fa4cef9456f"], ["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.md", "6a1437dafc4a7b5da85f913cbec519f533e78277"], ["research/log/2026-12-05-n11-rng-algorithm-robustness-kit4-second-host-verification-one-hundred-twentieth-host.md", "9412b58c10e4c76a0f6745c2e8d87eec2789a9e0"], ["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-first-host.md", "a4c1f696026c80352f2b2387ac72e2e4ed596b56"], ["research/log/2026-12-05-n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.md", "b099db6737c2076e07fd428759db272237914d6f"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/README.md", "003aa116fed916f0d5bcbdca99d64e2c2b8e3d26"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/audit-logs.txt", "b3b93976c04753fd9ce10bf518e48181044d1d69"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/second-host-verification.txt", "1c57e954538b52aa540e05dddcbf3d976fae2623"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-one-hundred-twenty-second-host.py", "fce98c215cb9a90c668c0809ec8a894c5d49d67c"], ["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-second-host.md", "56139febea85e187d88a92fa14927e042a846602"]]

# pagination-aware live collection of the window (adf63123,
# 7c2d793c], oldest-first chain order:
# [sha, pages, stats_additions (null when the connector omits the
#  key), [[file, additions (raw, null preserved)], ...]].
RECOL = json.loads("[[\"7ce6afc63d5952f3fe0d9374e5b5173f813835e1\", [5], 767, [[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host/README.md\", 127], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host/output/audit-logs.txt\", 93], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host/output/second-host-verification.txt\", 72], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host.py\", 373], [\"research/log/2026-12-05-n11-rng-algorithm-robustness-kit1-second-host-verification-one-hundred-twenty-first-host.md\", 102]]], [\"308fc9d2f33d5d916d5a3a1d13741101c7f28d39\", [15], 982, [[\"research/experiments/coplanar-min5-box-capacity-20261205/README.md\", 70], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t14-556-search-s1.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t14-556-verify.out.json\", 85], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t14-556-witness.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t14-566-search-s1.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t14-566-search-s2.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t14-566-verify.out.json\", 239], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t14-566-witnesses.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c0.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c1a.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c1b.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c2a.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/scripts/capW2.js\", 511], [\"research/experiments/coplanar-min5-box-capacity-20261205/scripts/verify_box.py\", 51], [\"research/log/2026-12-05-coplanar-3d-box-capacity.md\", 17]]], [\"dad6fe2a56385b0766bca3679303dae452f4b481\", [5], 505, [[\"research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/README.md\", 79], [\"research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/output/audit-logs.txt\", 57], [\"research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/output/second-host-verification.txt\", 37], [\"research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/scripts/connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host.py\", 272], [\"research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit2-fourth-host-verification-one-hundred-twenty-first-host.md\", 60]]], [\"8f1fa567dd9f1511b7e5ca79ac0d04524351563e\", [2], 162, [[\"research/experiments/q9-knuth-union-20261205/m5_cover.py\", 157], [\"research/knowledge/items/K1687-q49-spectrum-via-disjoint-spreads.md\", 5]]], [\"7e3995666bc5f67e05bc0268b403f5883adffb46\", [5], 501, [[\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/README.md\", 77], [\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/output/audit-logs.txt\", 59], [\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/output/second-host-verification.txt\", 38], [\"research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/scripts/connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host.py\", 265], [\"research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-kit3-fourth-host-verification-one-hundred-twenty-first-host.md\", 62]]], [\"f2e0f0529fda4b792cc465fcbb712a46783e9f15\", [8], 8, [[\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c3a.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c3b.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c4a.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c4b.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c5a.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c5b.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c6a.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c6b.json\", 1]]], [\"50ffc1d87f4577250f7484de9cde243782032822\", [5], 540, [[\"research/experiments/n11-session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host/README.md\", 80], [\"research/experiments/n11-session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host/output/audit-logs.txt\", 67], [\"research/experiments/n11-session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host/output/second-host-verification.txt\", 41], [\"research/experiments/n11-session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host/scripts/session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host.py\", 279], [\"research/log/2026-12-05-n11-session-closeout-chain-audit-kit4-fourth-host-verification-one-hundred-twenty-first-host.md\", 73]]], [\"206f2b907ce2ec4d4bf33cc4902a639d5ceb7969\", [5], 813, [[\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/README.md\", 145], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/audit-logs.txt\", 98], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/second-host-verification.txt\", 58], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-one-hundred-twenty-second-host.py\", 379], [\"research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-second-host.md\", 133]]], [\"7c2d793c74dca6969678c5507f8ed435e9c68237\", [26], 315, [[\"research/experiments/coplanar-min5-box-capacity-20261205/README.md\", 73], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c7a.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c7b.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c8a.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c8b.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c9a.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c9b.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c9c.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-557-negsearch-summary.json\", 71], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-557-search-s1.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-557-search-s11.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-557-search-s2.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-557-search-s3.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-557-search-s4.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-557-search-s5.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-557-search-s6.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-557-search-s7.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-557-search-s8.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-566-negsearch-summary.json\", 43], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-566-search-s11.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-566-search-s5.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-566-search-s6.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-566-search-s7.json\", 1], [\"research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-566-search-s8.json\", 1], [\"research/knowledge/items/K1688-coplanar-5x5x6-capacity.md\", 91], [\"research/log/2026-12-05-coplanar-3d-box-capacity.md\", 16]]]]")

# every file entry the connector returned with null additions
RAW_NULLS = json.loads("[]")

# commit timestamps, oldest-first: [sha, iso8601]
DATES = json.loads("[[\"7ce6afc63d5952f3fe0d9374e5b5173f813835e1\", \"2026-12-05T04:29:47Z\"], [\"308fc9d2f33d5d916d5a3a1d13741101c7f28d39\", \"2026-12-05T04:31:03Z\"], [\"dad6fe2a56385b0766bca3679303dae452f4b481\", \"2026-12-05T04:34:26Z\"], [\"8f1fa567dd9f1511b7e5ca79ac0d04524351563e\", \"2026-12-05T04:37:02Z\"], [\"7e3995666bc5f67e05bc0268b403f5883adffb46\", \"2026-12-05T04:37:41Z\"], [\"f2e0f0529fda4b792cc465fcbb712a46783e9f15\", \"2026-12-05T04:42:34Z\"], [\"50ffc1d87f4577250f7484de9cde243782032822\", \"2026-12-05T04:50:00Z\"], [\"206f2b907ce2ec4d4bf33cc4902a639d5ceb7969\", \"2026-12-05T04:53:45Z\"], [\"7c2d793c74dca6969678c5507f8ed435e9c68237\", \"2026-12-05T05:00:06Z\"]]")

# the five kit commits in the window:
# [sha, namespace, session-log path, addsSum]
KITS = [["7ce6afc63d5952f3fe0d9374e5b5173f813835e1", "research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host", "research/log/2026-12-05-n11-rng-algorithm-robustness-kit1-second-host-verification-one-hundred-twenty-first-host.md", 767], ["dad6fe2a56385b0766bca3679303dae452f4b481", "research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host", "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit2-fourth-host-verification-one-hundred-twenty-first-host.md", 505], ["7e3995666bc5f67e05bc0268b403f5883adffb46", "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host", "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-kit3-fourth-host-verification-one-hundred-twenty-first-host.md", 501], ["50ffc1d87f4577250f7484de9cde243782032822", "research/experiments/n11-session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host", "research/log/2026-12-05-n11-session-closeout-chain-audit-kit4-fourth-host-verification-one-hundred-twenty-first-host.md", 540], ["206f2b907ce2ec4d4bf33cc4902a639d5ceb7969", "research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host", "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-second-host.md", 813]]

# the 122nd kit's five published files (md5, line count)
PUB122 = {"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/second-host-verification.txt": ["3a5a10932d5aa816f4837592a5de84af", 58], "research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-one-hundred-twenty-second-host.py": ["6ff6ebf7506522e09093cab23d1aad4a", 379], "research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/README.md": ["29e22fbca236be8ae32d76b3c993b6e7", 145], "research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/audit-logs.txt": ["e75f372f27491729f0e5563c7f8ecb62", 98], "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-second-host.md": ["9c80133c293d9321f98b5af1915f700f", 133]}

# 122nd-script embedded self-claims (delegation recount targets)
A122_PINS_N = 131
A122_RECOL_N = 25
A122_RECOL_PATHS = 174
A122_DATES_N = 25
A122_DATES_VIOL = 0
A122_RAW_NULLS_N = 23
A122_WINDOW = ("414f8f24ea1aa75caf3725e0f79239f012f1d3fb",
               "adf6312395ea3ddaee9d8e4d270f7ff6323a96f8",
               "c2c3e5a9544b09da6db328336c1c8909156e0800")
A122_PUB121_N = 5
A122_A121 = (30, 32, 306, 32, 2, 6)
A122_KIT4 = (5, 46, 43, 51)
A122_K6 = ("616bac181a109309a41e18e67ed4170e", 49,
           "21ab265a06c0382de59b02f1b9dfe566", 919)
A122_K6_BLOBS = (46, 43)

PROSE = ["Closeout chain audit of the 25-commit window (414f8f24, adf63123]", "no compiler toolchain, no git binary, direct network 403", "Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root", "25 of 25 commit timestamps are strictly", "The embedded re-execution is single by design", "The next closeout window (after adf63123) remains unaudited", "The 117th kit 7 (6ea5319d) second-host rerun still awaits a host", "still await a measurement host"]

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


def load_pub121(path, name_map):
    """the PUB121 dict of a kit script, resolving Name keys via the
    given {name: repo-path} map; {path: (md5, lines)} or None."""
    tree = ast.parse(open(path).read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id == "PUB121" \
                and isinstance(node.value, ast.Dict):
            out = {}
            for k, v in zip(node.value.keys, node.value.values):
                if isinstance(k, ast.Name) and k.id in name_map:
                    out[name_map[k.id]] = ast.literal_eval(v)
                else:
                    try:
                        out[ast.literal_eval(k)] = ast.literal_eval(v)
                    except Exception:
                        return None
            return out
    return None


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity: 136 blob pins ----------
    bad = verify_pins(root, PINS)
    check(bad == 0, "mirror files: 136 blob pins exact (bad %d)" % bad)
    print("[0] input integrity: the 123rd-host mirror of the 122nd")
    print("    kit's re-execution closure is git-blob-sha1-exact at")
    print("    the repo root: 136 pins (the 122nd kit's five published")
    print("    files, the 131 pins embedded in its script, and the")
    print("    cascade closure down to the 110th-host chains),")
    print("    136/136 exact")

    # ---------- [1] window structure recount ----------
    n_paths, exact, absent, absent_allnull, raw_match, pages_ok = \
        recount(RECOL, RAW_NULLS)
    check(len(RECOL) == 9, "window enumerates 9 commits (got %d)" % len(RECOL))
    check(RECOL[0][0].startswith("7ce6afc6") and RECOL[-1][0] == WINDOW_END,
          "window bounds: oldest 7ce6afc6, newest 7c2d793c")
    check(sum(1 for e in RECOL if e[0] == WINDOW_START) == 0,
          "window start adf63123 is exclusive")
    check(n_paths == 76, "window recounts at 76 paths (got %d)" % n_paths)
    check(exact == 9, "addsSum == stats.additions for 9 commits (got %d)" % exact)
    check(len(absent) == 0, "0 commits with absent stats.additions")
    check(len(RAW_NULLS) == 0 and raw_match,
          "0 raw-null file entries, matching RECOL nulls exactly")
    kit_shas = set(k[0] for k in KITS)
    kit_entries = [e for e in RECOL if e[0] in kit_shas]
    nonkit = [e for e in RECOL if e[0] not in kit_shas]
    check(len(kit_entries) == 5, "5 kit commits in window (got %d)" % len(kit_entries))
    check(len(nonkit) == 4, "4 non-kit commits (got %d)" % len(nonkit))
    n_nonkit_paths = sum(len(e[3]) for e in nonkit)
    n_nonkit_n11 = sum(1 for e in nonkit for f, _ in e[3] if "n11" in f)
    check(n_nonkit_paths == 51, "non-kit commits touch 51 paths (got %d)"
          % n_nonkit_paths)
    check(n_nonkit_n11 == 0, "non-kit commits touch 0 n11 paths (got %d)"
          % n_nonkit_n11)
    for sha, ns, log, addsum in KITS:
        ent = [e for e in RECOL if e[0] == sha][0]
        files = [f for f, _ in ent[3]]
        check(len(files) == 5 and all("n11" in f for f in files),
              "kit commit %s touches 5 paths, all n11" % sha[:10])
        check(sum(1 for f in files if f.startswith(ns)) == 4,
              "kit commit %s touches its own namespace (4 files)" % sha[:10])
        check(log in files,
              "kit commit %s touches its own session log" % sha[:10])
        check(sum(a for _, a in ent[3]) == addsum,
              "kit commit %s addsSum == %d" % (sha[:10], addsum))
    check(pages_ok, "page lists sum to file counts")
    check(all(len(e[1]) == 1 for e in RECOL),
          "every commit fits on a single collection page")
    check(max(len(e[3]) for e in RECOL) == 26,
          "max files per commit is 26 (< 30 cap)")
    print("[1] window structure: 9 commits / 76 paths recount from")
    print("    the embedded pagination-aware collection; addsSum ==")
    print("    stats.additions 9/9 exact; 0 commits with an absent")
    print("    stats.additions; 0 raw-null file entries; 4 non-kit")
    print("    commits touch 51 paths, 0 of which contains 'n11';")
    print("    the 5 kit commits (the 121st host kits 1-4 and the")
    print("    122nd host kit) each touch exactly their own namespace")
    print("    (4 files) plus their own session log; every commit fits")
    print("    on a single collection page (max 26 files < 30 cap)")

    # ---------- [2] timestamp audit ----------
    viol = count_viol(DATES)
    check(len(DATES) == 9, "9 timestamps embedded")
    check(len(viol) == 0, "0 non-monotonic timestamp pairs (got %s)" % viol)
    check(DATES[0][1] == "2026-12-05T04:29:47Z"
          and DATES[-1][1] == "2026-12-05T05:00:06Z",
          "window spans 04:29:47Z to 05:00:06Z")
    print("[2] timestamp audit: 9 of 9 commit timestamps strictly")
    print("    increasing in list_commits chain order (7ce6afc6")
    print("    2026-12-05T04:29:47Z -> 7c2d793c 05:00:06Z); no")
    print("    exception this window")

    # ---------- [3] unchanged re-execution (single, by design) ----------
    pub = open(j(root, OUT122), "rb").read()
    check(md5b(pub) == PUB122[OUT122][0], "published output md5")
    check(pub.count(b"\n") == PUB122[OUT122][1], "published output lines")
    r = subprocess.run([sys.executable, j(root, SCR122), root],
                        capture_output=True)
    check(r.returncode == 0, "122nd re-run rc=0 (got %d)" % r.returncode)
    check(r.stdout == pub, "122nd re-run byte-identical to published")
    print("[3] unchanged re-execution: the 122nd kit script re-runs")
    print("    once from the repo root, exits 0 and is byte-identical")
    print("    to its published output (md5 3a5a1093... / 58 lines);")
    print("    the embedded re-execution is single by design: the")
    print("    122nd script costs ~2 minutes per run on this profile")
    print("    (its own embedded 121st re-execution dominates) and")
    print("    the sandbox 300 s bash cap makes an embedded x2 the")
    print("    documented reset failure mode; the x2 determinism")
    print("    evidence is the 122nd host's original two runs plus")
    print("    this host's two session runs, all byte-identical to")
    print("    the published output and recorded in")
    print("    output/audit-logs.txt")

    # ---------- [4] delegation recount of the 122nd kit ----------
    for p, (m, ln) in PUB122.items():
        data = open(j(root, p), "rb").read()
        check(md5b(data) == m, "122nd published md5: %s" % p[-40:])
        check(data.count(b"\n") == ln, "122nd published lines: %s" % p[-40:])
    consts = load_consts(j(root, SCR122))
    check(len(consts.get("PINS", [])) == A122_PINS_N,
          "122nd embeds 131 PINS (got %d)" % len(consts.get("PINS", [])))
    pinmap = dict(PINS)
    check(all(p in pinmap and pinmap[p] == s for p, s in consts["PINS"]),
          "122nd PINS are a sha-exact subset of this kit's pins")
    rec = consts["RECOL"]
    check(len(rec) == A122_RECOL_N, "122nd RECOL has 25 commits")
    check(sum(len(e[3]) for e in rec) == A122_RECOL_PATHS,
          "122nd RECOL has 174 paths")
    check(len(consts["DATES"]) == A122_DATES_N, "122nd DATES has 25 entries")
    check(len(count_viol(consts["DATES"])) == A122_DATES_VIOL,
          "122nd DATES has 0 non-monotonic pairs")
    check(len(consts["RAW_NULLS"]) == A122_RAW_NULLS_N,
          "122nd RAW_NULLS has 23 entries")
    check((consts["WINDOW_START"], consts["WINDOW_END"], consts["KIT_SHA"])
          == A122_WINDOW, "122nd window bounds and kit sha")
    pub121 = load_pub121(j(root, SCR122), PUB121_NAMES)
    check(pub121 is not None and len(pub121) == A122_PUB121_N,
          "122nd PUB121 has 5 entries")
    check(set(pub121) == set(PUB121_NAMES.values()),
          "122nd PUB121 keys are the 121st kit's five files")
    for p, (m, ln) in pub121.items():
        data = open(j(root, p), "rb").read()
        check(md5b(data) == m,
              "122nd PUB121 md5 matches pinned file: %s" % p[-40:])
        check(data.count(b"\n") == ln,
              "122nd PUB121 lines match pinned file: %s" % p[-40:])
    check((consts["A121_PINS_N"], consts["A121_RECOL_N"],
           consts["A121_RECOL_PATHS"], consts["A121_DATES_N"],
           consts["A121_RAW_NULLS_N"], consts["A121_KIT_SHAS_N"])
          == A122_A121, "122nd 121st delegation constants")
    check(tuple(consts["A121_KIT4"]) == A122_KIT4,
          "122nd kit-4 pin arithmetic 5/46/43/51")
    check(tuple(consts["A121_K6"]) == A122_K6,
          "122nd 118th-k6 md5/line claims")
    spec = importlib.util.spec_from_file_location("k118m", j(root, SCR118K6))
    m6 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m6)
    check((len(m6.BLOBS), len(set(w for _, w in m6.BLOBS))) == A122_K6_BLOBS,
          "118th k6 module carries 46 BLOBS / 43 unique")
    rdm = norm(open(j(root, RDM122)).read())
    check(all(norm(ph) in rdm for ph in PROSE),
          "all audited prose phrases found in the 122nd README")
    print("[4] delegation recount: the 122nd kit's five published files")
    print("    recount exactly (output md5 3a5a1093... / 58 lines,")
    print("    script md5 6ff6ebf7... / 379 lines, README 29e22fbc... /")
    print("    145 lines, audit-logs e75f372f... / 98 lines, session")
    print("    log 9c80133c... / 133 lines); its script's embedded")
    print("    self-claims recount exactly: 131 PINS (each also a")
    print("    123rd-host pin with the same sha), 25-commit / 174-path")
    print("    RECOL, 25 DATES with 0 non-monotonic pairs, 23")
    print("    RAW_NULLS, window bounds (414f8f24, adf63123] with kit")
    print("    commit c2c3e5a9, PUB121 5 entries each re-verified")
    print("    against the pinned 121st-kit bytes, the 121st delegation")
    print("    constants (30 PINS / 32 commits / 306 paths / 32 dates /")
    print("    2 raw-nulls / 6 kit shas, kit-4 arithmetic 5 + 46 = 51")
    print("    with 43 unique, 118th k6 output md5 616bac18... / 49")
    print("    lines and script md5 21ab265a... / 919 lines); the 118th")
    print("    k6 module (pinned) imports and carries 46 BLOBS / 43")
    print("    unique; all audited prose phrases found in its README")

    # ---------- [5] negative controls ----------
    tpin = list(PINS)
    tpin[0] = [tpin[0][0], ("0" if tpin[0][1][0] != "0" else "1") + tpin[0][1][1:]]
    check(verify_pins(root, tpin) == 1, "control A: tampered pin fires")
    trec = json.loads(json.dumps(RECOL))
    trec[0][3][0][1] = trec[0][3][0][1] + 1
    n2, e2, _, _, _, _ = recount(trec, RAW_NULLS)
    check(e2 != exact, "control B: tampered RECOL entry fires")
    tdat = list(DATES)
    tdat[2], tdat[3] = tdat[3], tdat[2]
    check(len(count_viol(tdat)) > 0, "control C: swapped timestamps fire")
    tbuf = bytearray(pub)
    tbuf[100] ^= 1
    check(md5b(bytes(tbuf)) != PUB122[OUT122][0],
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
    return 0


if __name__ == "__main__":
    sys.exit(main())
