#!/usr/bin/env python3
# n11 124th host (audit-only): session closeout chain audit of the
# window (7c2d793c, e8b07790], collected at the 124th-host collection
# HEAD 2026-12-05 via the connector API (get_commit, detail=stats,
# 30 files/page, pages listed per commit; list_commits chain order).
#
# The window contains two kit commits (the 123rd host kit and the
# 122nd host kit 2, the second-host verification of the 117th kit 7)
# plus nine non-kit commits from the parallel lanes (the K1688
# even-q census, the K1689 q=8 F(m) table, the q=7 mu-level census
# m=10..12 and its m=7..9 extension, the q=7 mu+1 level census
# m=10,11, the m=10 s22 full solution list, the m=11 s23 solution
# list parts 1/2 and 2/2, and the 2-part publication doc).
#
# Layers:
#   [0] input integrity: 146 git-blob pins covering the full
#       re-execution mirror this host used: the 123rd kit's five
#       published files, the 122nd kit 2's five published files,
#       and the 136 pins embedded in the 123rd script (the 122nd
#       kit's re-execution closure down to the 110th-host chains),
#       so a future host can rebuild the exact mirror from this
#       pin list alone
#   [1] window structure recount from the embedded pagination-aware
#       collection: 11 commits / 89 paths, addsSum == stats.additions
#       11/11 exact, 0 absent-stats commits, 1 raw-null file entry
#       (2150a4fe, four-row-q7 census_m9_s19.jsonl) matching the
#       RECOL nulls exactly, 9 non-kit commits touch 79 paths with
#       0 n11 paths, the 2 kit commits each touch exactly their own
#       namespace (4 files) plus their own session log, every commit
#       fits on a single collection page (max 21 files < 30 cap)
#   [2] timestamp audit: 11/11 strictly increasing, 0 exceptions
#   [3] unchanged re-execution: the 123rd kit script re-runs once
#       from the repo root, rc=0, byte-identical to its published
#       output; single embedded re-run by design (the 123rd script
#       costs ~108 s per run on this profile, dominated by its own
#       embedded 122nd re-execution, and the sandbox 300 s bash cap
#       makes an embedded x2 the documented reset failure mode);
#       the x2 determinism evidence is the 123rd host's original
#       four runs plus this host's two session runs, all
#       byte-identical to the published output and recorded in
#       output/audit-logs.txt
#   [4] delegation recount of the 123rd kit's published bytes and
#       embedded self-claims (136 PINS subset-checked against this
#       kit's pins, 9/76 RECOL, 9 DATES with 0 non-monotonic pairs,
#       0 RAW_NULLS, window bounds (adf63123, 7c2d793c], the 122nd
#       kit commit 206f2b90 carried in its KITS with matching
#       namespace / session log / addsSum 813 and every KITS
#       addsSum matched against its RECOL, PUB122 5 entries each
#       re-verified against the pinned 122nd-kit bytes, the 122nd
#       delegation constants, kit-4 pin arithmetic 5+46=51 with 43
#       unique, 118th k6 md5/line claims, 118th k6 module BLOBS
#       46/43 by import, audited prose phrases). The 123rd script
#       has no KIT_SHA constant (unlike the 122nd); its kit-commit
#       identity is carried by its KITS list, and this recount
#       verifies it there.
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

WINDOW_START = "7c2d793c74dca6969678c5507f8ed435e9c68237"
WINDOW_END = "e8b0779001677a9e3d1dbfc741f8d92079ef9603"
E = "research/experiments"
NS123 = E + "/n11-session-closeout-chain-audit-one-hundred-twenty-third-host"
SCR123 = NS123 + "/scripts/session-closeout-chain-audit-one-hundred-twenty-third-host.py"
OUT123 = NS123 + "/output/second-host-verification.txt"
AUD123 = NS123 + "/output/audit-logs.txt"
RDM123 = NS123 + "/README.md"
LOG123 = "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-third-host.md"
NS122K2 = E + "/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host"
LOG122K2 = "research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-second-host.md"
NS122 = E + "/n11-session-closeout-chain-audit-one-hundred-twenty-second-host"
LOG122 = "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-second-host.md"
NS118K6 = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host"
SCR118K6 = NS118K6 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py"

PINS = [["research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/output/prereg-12643-completion.txt", "befdfed4d178ebae4c11cbc28a7d81ae2e1f3fe6"], ["research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/scripts/prereg-12643-completion-one-hundred-twelfth-host.py", "63cef82dc8fcd7ac581738adf69fe629957ce636"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/README.md", "dce6046bba0147378a2a21ca119571202e8796d1"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt", "c885f865a02d4ce95e09d4092561017dcd4c1934"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt", "20d74494a3e566b0600b7e135a0ff65f0a64ebe2"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-eighteenth-host.py", "2a62f93f6ce10ed484e29e7dc96614a18b2b6ae9"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt", "388dd1af966d04c606c2fe1e8dc9af80b5af83d7"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt", "60a7ded405fac7a7eb76ed6274581c95b4121191"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py", "5f6a746d97052ec453e14599a79d58d05f63857d"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt", "151d4f666618d375b6c5b27990f894a35debaab8"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt", "572905a74d2fd78f367a1a2458d4eb1e93f5f351"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py", "fb8caac3ac671583e98a07c2f0466c734e42aff2"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt", "5731f320d4243be91e406dddf9bab1a083fcc260"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt", "ee24c0bbd89155cad56f7ed9498169336a9f2b7d"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-seventeenth-host.py", "9f6df72c9151494737b7fc979d781a6a2cf67f85"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", "822fd7815b0b4c63a81a158467f5977b7ce92ac1"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", "863a3f50544a472deef979495be77c5f824e1b65"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-sixteenth-host.py", "7142cc95dac09a118b5df23f3c930a6b114d5159"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5e3aa97bdefda7ae932e68f020797e13dc4e7191"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "af4f33a5b32a35561525822a4a75d2de7a967de8"], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-thirteenth-host.py", "29d003e2580bca726a73655eaf53bacf9a37c125"], ["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/ledger-report.txt", "30c296ca0c267ddfef3b7fb4bc4d2e694b4eeb58"], ["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv", "693d2b4831e82345c2d0b0cc257f4251643bcb2a"], ["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/scripts/backlog-prediction-ledger-one-hundred-sixth-host.py", "f729998b51f03bb5f30b8cf96db67542e2866d67"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/audit-logs.txt", "12d3477151ef15ca8a4f2f6bd902197441694bce"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv", "f9bc50f0ff7694b40c3eb34c9206c1efa3941514"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/transfer-holdout-report.txt", "7514fbebb9f6ea47d823a00152087fdb52b1b600"], ["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/scripts/class-transfer-holdout-one-hundred-eighth-host.py", "291f9f62a203064119612f81edf30a39385ff3e0"], ["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/audit-logs.txt", "7d41b3f67b2abae29480b131e554f71dcf8f66c0"], ["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/independent-recheck-report.txt", "e386f5e1c57ed3117d0cd76819ebda66f0d6fb7e"], ["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/scripts/independent-recheck-one-hundred-ninth-host.py", "f3f2f22e894234f09d763867eafdce163294680d"], ["research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt", "9150f5f7a04b04a3d0a3676b252d284b74bd4851"], ["research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv", "cbc68cfc801e820471798162faefaf28407e6c43"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/gate-batch.log", "cda43892177ef5eba36268f2b20559fd376079ba"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp1.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp2.out", "5c474bc2f56c7bf4b49b695583b9e2c35c7cc7b1"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp3.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp4.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"], ["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"], ["research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt", "ed39266b73b8598cce75425df3d5712196784fe6"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/README.md", "766ce364de3c0652d86795b1d3ccdaa8e99ee0a4"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/audit-logs.txt", "1bef05a8db7f5f31bfb340969cdc04fe442f2bf7"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/second-host-verification.txt", "e3e433c3d0f4e65994cba09177602b8db7aaf584"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py", "921139945db66ed54bb394f80e05b335b4f12d13"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/README.md", "3c462828e17af9f2ee9148cf3ff4e32eb2c46ad8"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt", "132e4867cb2365cea0efbfdb662dd9525269c19c"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt", "afa0c780650e25c77ceb31f7788ed912c66a0571"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py", "49f69ab90b2a76ecd7cae3d2917f528819e05220"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/README.md", "255d2d68daecffc82e43723a66aeffd31659e8ee"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "49c20272423908c25e1edc4cbc35b70151e7080b"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "ca6d4a86ae685e59948f0ad1407ecb3bb3a47446"], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.py", "dc340914825a411ff3712aaa75d01a8f5c59bd82"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/README.md", "6ce1c9fb51c7ccbbe56253364d2fe507f27bd026"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/audit-logs.txt", "b1c1341459ff0140bccbfdbcf68693f3510ce79a"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/second-host-verification.txt", "c29bd60133251fe2af6d21f6d0f2fcbdfaf8563a"], ["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py", "75c08bfdca153d081ff9547efe43e0b591af159b"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/README.md", "d498d7cb1f36a57a6362f16183ca655f2e8588fe"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt", "90001d75803f2eda6a8290264ed6a9416236653a"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt", "3d55cd601c15b884c48554617b8cb68ebf64fc6a"], ["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py", "d9e0c67332d32fc0262a66f5b838279625562dcd"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/README.md", "7e4fc8d36dc1532a576a4122bb8bf24e108fb9cb"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "1ea045949c8edb4d00ab4930bf63a5a74ffb7286"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "542cd5d080211b478a35948a6b61b3fc60b57dae"], ["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.py", "565f1d7e89a68d4d3d741f5c3345eb6fcf7dacce"], ["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/audit-logs.txt", "dece5b2dab111f50eaab3c27dbd98a6224d093d8"], ["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/estimator-rng-robustness.txt", "f7e6c77b1a92981ce078654b58a2c01d2713a8c0"], ["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/scripts/estimator-rng-robustness-one-hundred-eleventh-host.py", "fe92b5600ac4809e5a0f01fa912680a9731a4fcb"], ["research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"], ["research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-12643-492-529-recovered.csv", "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv", "819dd3c32c0d74781be54e0b2f2f04f0168f904e"], ["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"], ["research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"], ["research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"], ["research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv", "cb833b56b70c55f81779128d77ccb1051f961483"], ["research/experiments/n11-ratio-estimator-robustness-one-hundred-tenth-host/scripts/ratio-estimator-robustness-one-hundred-tenth-host.py", "fc9c4ccbbc5837b60aabb988da36180f8c41afe7"], ["research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/output/rng-algorithm-robustness.txt", "75f6f35424a01f54e0a9d0a06f0733eee0158180"], ["research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/scripts/rng-algorithm-robustness-one-hundred-twelfth-host.py", "f653b8412c1e9a22a99cc376174921bca0b9717a"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/README.md", "fdf1f61275b1ae0333cb2070db00fc450511377f"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt", "17d81a0f21dd57ef6413127fd3da76b6a15d246b"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt", "c5f9a8e6ebbf7f0f9fcd24d3833de997c3926665"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py", "d75a2ae7fe65beca32ed5ef9a0f10a8bc72aa3d4"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt", "01412cf830a416ef3d33d659b10e8309f420f639"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt", "baff93d54c368cd6b2bdad16dfcc7c79663bf737"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py", "56be2d946e6fe483f324d575eb97a22f080f2e5b"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt", "79ac9975e6bf05c6b4c266f4a83047fe0b612ef7"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt", "69c66ddbc0e7990f42218603a5b6f29adb8388c1"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py", "1f66eec14d6e6de61017feff1cb14aec14bc39be"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt", "99b6932fed32840c72fb0feae5517edd4ba8e8d6"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt", "e9225deb1ad51947307d96cbad7db3e165763f6e"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host.py", "0faa60b67f20af4de8c50d08b3d99d00ec4b4a36"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", "9c1b20acbaa9395ddcc1277ded545624c1654333"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", "0102ca053924e4e994df85e076eab5e380128c83"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py", "53d223c65d339c4050a3cf0d502b91090e63dd84"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5b2f7119539294d9542cb0213b45a4ed3f93ed18"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "c22d01b3e5fd3aaa59a9cac8edfb89e69c274618"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host.py", "a2b632f23a1e3a5b66def8f7f7489e8acab065c0"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/README.md", "0418be8f9070be3410b395f1dc688af21f1d1661"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "0c9e26cdd4b0ca00c94591e312e418892cf0f8ca"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "12aa2f577a6f56083ca02520a6348dc1d04c4319"], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py", "b0231812a7daf18cfafde9036d594aa6316292cc"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-fifteenth-host/output/second-host-verification.txt", "ecefcf9045e05affd838c1f79ed2ef386b61d0ff"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-fourteenth-host/output/second-host-verification.txt", "cd5dee6422c7e288edf8a185fcc2008cb919fad2"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/README.md", "76d980b71f61bd92b8bd213e6953185566fbb646"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/audit-logs.txt", "c59dae5aa01c0bfe5a257ec02820cd366230d1e2"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/second-host-verification.txt", "4af0237919ffa45c3ab0e2a5f003abe9006c9b95"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/scripts/session-closeout-chain-audit-one-hundred-nineteenth-host.py", "b4df11ff910d8ac787acbf1bd01f6d2561bc5244"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/output/second-host-verification.txt", "7d0326b783378e6785a3b299b17df5b97dab208d"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/second-host-verification.txt", "cfbafcb48d1804344b26c9854d3769aa7258a212"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/README.md", "c370d3fe836e84d2eb3d41117de85adf5112f148"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/audit-logs.txt", "33b90f0f746a35cacd78bc97fa1854bc384de3e0"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/second-host-verification.txt", "8efc2d1fac71a3de24a87e46ec0176329ac221eb"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/scripts/session-closeout-chain-audit-one-hundred-twenty-first-host.py", "d1849b87bf4184ac7db1c2c63dcb0e9161a1781d"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/README.md", "2192363ff9131a230a1e03d4bed32f5320f8654d"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt", "fc3ddb6c43e664728d83f0db74d93f2513bb8f36"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt", "71eba09b87afbdd4f8f210cab501a0de05f3ed5f"], ["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/scripts/session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.py", "8761633cf632f5fd17b9fee730a0924f91acd15b"], ["research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host.md", "04ea4b22ae40cda1822243983a02e2fce0f0dbb7"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.md", "bc30098539b100b73ffb0328c53c6a92eaa94a97"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.md", "3ee9082ec638e85483738c4fa38c141e74f4e979"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host.md", "c4c7aa2d4aee93f1f9b5c4756b171939a15e7f78"], ["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.md", "c68eacbc8ccfaa62832b9cb2d755360e0311a41b"], ["research/log/2026-12-04-n11-rng-algorithm-robustness-kit6-second-host-verification-one-hundred-eighteenth-host.md", "aa010c0bc79d119482fc323e9f5cabe40d4819e0"], ["research/log/2026-12-04-n11-session-closeout-chain-audit-one-hundred-nineteenth-host.md", "3660afcce5e7ec71741a390efeea6c7ae67b905f"], ["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.md", "0f8462e947be0cda6c7868f7e7b43fa4cef9456f"], ["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.md", "6a1437dafc4a7b5da85f913cbec519f533e78277"], ["research/log/2026-12-05-n11-rng-algorithm-robustness-kit4-second-host-verification-one-hundred-twentieth-host.md", "9412b58c10e4c76a0f6745c2e8d87eec2789a9e0"], ["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-first-host.md", "a4c1f696026c80352f2b2387ac72e2e4ed596b56"], ["research/log/2026-12-05-n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.md", "b099db6737c2076e07fd428759db272237914d6f"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/README.md", "003aa116fed916f0d5bcbdca99d64e2c2b8e3d26"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/audit-logs.txt", "b3b93976c04753fd9ce10bf518e48181044d1d69"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/second-host-verification.txt", "1c57e954538b52aa540e05dddcbf3d976fae2623"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-one-hundred-twenty-second-host.py", "fce98c215cb9a90c668c0809ec8a894c5d49d67c"], ["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-second-host.md", "56139febea85e187d88a92fa14927e042a846602"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/README.md", "32df610a56971b336db39779a3ee7751c8d473ec"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/output/audit-logs.txt", "e96e7809caea0e3748b6b199647bb5597bd1f359"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/output/second-host-verification.txt", "05f6795417e996a92d7727a5171e2c1c44d09031"], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/scripts/session-closeout-chain-audit-one-hundred-twenty-third-host.py", "81c5c8e518d5e2558b28e8a1f61b2fd4c61c814c"], ["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-third-host.md", "09cd653d390df2708ea16525cac0daf5771af72a"], ["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/README.md", "f366a0d4a42573b92194f63b7871c61f98b12e80"], ["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/output/audit-logs.txt", "532011efa151ba629193693ce1095c93be4e30c4"], ["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/output/second-host-verification.txt", "3c4a1132b6ad469c258be5b6cb40d98cfdd5d799"], ["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host.py", "91d5beb7bc1c08f505e5f8a3513818ae8d8da69e"], ["research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-second-host.md", "bf1d782e9b1e0687a2d7a18e9084ca0c8ac556c8"]]

# pagination-aware live collection of the window (7c2d793c,
# e8b07790], oldest-first chain order:
# [sha, pages, stats_additions (null when the connector omits the
# key), [[file, additions (raw, null preserved)], ...]].
RECOL = json.loads("[[\"419eb59cdfa06683fd22d2b5629cca4bd9985f4e\", [12], 6984, [[\"research/experiments/q9-knuth-union-20261205/output/m5_cover.json\", 20], [\"research/experiments/q9-knuth-union-20261205/output/m5_cover.log\", 1], [\"research/experiments/w37-even-q-census-20261205/README.md\", 79], [\"research/experiments/w37-even-q-census-20261205/census_even.py\", 125], [\"research/experiments/w37-even-q-census-20261205/geom_even.py\", 200], [\"research/experiments/w37-even-q-census-20261205/output/census_even.json\", 107], [\"research/experiments/w37-even-q-census-20261205/output/census_even_q4.json\", 1151], [\"research/experiments/w37-even-q-census-20261205/output/census_even_q8.json\", 4863], [\"research/experiments/w37-even-q-census-20261205/output/census_q8.log\", 12], [\"research/experiments/w37-even-q-census-20261205/output/verify_q4.json\", 93], [\"research/experiments/w37-even-q-census-20261205/verify_q4.py\", 156], [\"research/knowledge/items/K1688-even-q-census-refutes-conjecture.md\", 177]]], [\"89ce389845a803dfa4e113c17e2158af30203927\", [11], 1210, [[\"research/experiments/four-row-q8-f-table-m73-500-20261205/README.md\", 164], [\"research/experiments/four-row-q8-f-table-m73-500-20261205/output/analysis.jsonl\", 181], [\"research/experiments/four-row-q8-f-table-m73-500-20261205/output/census_log.jsonl\", 39], [\"research/experiments/four-row-q8-f-table-m73-500-20261205/output/f_table.jsonl\", 181], [\"research/experiments/four-row-q8-f-table-m73-500-20261205/output/local_only_table.json\", 1], [\"research/experiments/four-row-q8-f-table-m73-500-20261205/output/regression_m8_72.jsonl\", 65], [\"research/experiments/four-row-q8-f-table-m73-500-20261205/output/verification_summary.json\", 22], [\"research/experiments/four-row-q8-f-table-m73-500-20261205/scripts/census_4xm.js\", 79], [\"research/experiments/four-row-q8-f-table-m73-500-20261205/scripts/ie_full_4xm.js\", 304], [\"research/knowledge/items/K1689-four-row-q8-f-table-m73-500.md\", 122], [\"research/log/2026-12-05-four-row-q8-f-table-m73-500.md\", 52]]], [\"485761ff6792616b6a9755d595fd54ebd2d7649b\", [5], 867, [[\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/README.md\", 148], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/output/audit-logs.txt\", 102], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/output/second-host-verification.txt\", 60], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/scripts/session-closeout-chain-audit-one-hundred-twenty-third-host.py\", 427], [\"research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-third-host.md\", 130]]], [\"db69381243fe3f3bcae098854663f305c8e5545b\", [17], 3518, [[\"research/experiments/four-row-q7-mu-level-census-20261205/README.md\", 140], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_m10_s21.jsonl\", 12], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_m11_s22.jsonl\", 16], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_m12_s23.jsonl\", 20], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_result_m10_s21.json\", 870], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_result_m11_s22.json\", 442], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_result_m12_s23.json\", 190], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/checksums.txt\", 45], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/geom_verify.log\", 3], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/orbit_representatives.json\", 532], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/py_fullperm_m10_s21.log\", 20], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/py_fullperm_m11_s22.log\", 10], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/py_fullperm_m12_s23.log\", 4], [\"research/experiments/four-row-q7-mu-level-census-20261205/scripts/census_stage2.py\", 532], [\"research/experiments/four-row-q7-mu-level-census-20261205/scripts/search_mu7_census.js\", 561], [\"research/knowledge/items/K1677-four-row-q7-mu410-412-decided.md\", 62], [\"research/log/2026-12-05-four-row-q7-mu-level-census.md\", 59]]], [\"2150a4fe27be5eb8fc000250fd044797885c3641\", [21], 14297, [[\"research/experiments/four-row-q7-mu-level-census-20261205/README.md\", 94], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_m7_s18.jsonl\", 144], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_m8_s18.jsonl\", 6], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_m9_s19.jsonl\", null], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_m9_s20.jsonl\", 28], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_result_m7_s18.json\", 3660], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_result_m8_s18.json\", 3660], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_result_m9_s19.json\", 2434], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_result_m9_s20.json\", 1519], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/checksums.txt\", 287], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/controlW_m7_s18.log\", 1], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/controlW_m8_s18.log\", 1], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/controlW_m9_s20.log\", 1], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/geom_verify_m789.log\", 3], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/orbit_representatives_m789.json\", 2090], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/py_fullperm_m7_s18.log\", 84], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/py_fullperm_m8_s18.log\", 84], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/py_fullperm_m9_s19.log\", 56], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/py_fullperm_m9_s20.log\", 35], [\"research/knowledge/items/K1677-four-row-q7-mu410-412-decided.md\", 49], [\"research/log/2026-12-05-four-row-q7-mu-level-census-m789.md\", 61]]], [\"441bbe0f171fd2c51777669504edbd3d375ec87d\", [5], 1212, [[\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/README.md\", 113], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/output/audit-logs.txt\", 90], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/output/second-host-verification.txt\", 34], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host.py\", 868], [\"research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-second-host.md\", 107]]], [\"43f9add8cfbbd2b2393f1540457aca76249e0fad\", [12], 1040, [[\"research/experiments/four-row-q7-mu-level-census-20261205/README.md\", 48], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_result_m10_s22.json\", 442], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_result_m11_s23.json\", 190], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/checksums.txt\", 24], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/controlW_m10_s22.log\", 1], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/controlW_m11_s23.log\", 1], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/geom_verify_mu1.log\", 2], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/orbit_summary_mu1.json\", 237], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/py_fullperm_m10_s22.log\", 10], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/py_fullperm_m11_s23.log\", 4], [\"research/knowledge/items/K1677-four-row-q7-mu410-412-decided.md\", 18], [\"research/log/2026-12-05-four-row-q7-muplus1-census.md\", 63]]], [\"0b4a5a55cebe27ca921dd962567ded127eda531e\", [1], 10316, [[\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_m10_s22.jsonl\", 10316]]], [\"0682cf81ae64ed2dcf402d8cc4c866940b8c1d06\", [1], 11749, [[\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_m11_s23_part1.jsonl\", 11749]]], [\"d311e94003390ba8ecc86e2755b360c32e434272\", [1], 11749, [[\"research/experiments/four-row-q7-mu-level-census-20261205/output/census_m11_s23_part2.jsonl\", 11749]]], [\"e8b0779001677a9e3d1dbfc741f8d92079ef9603\", [3], 13, [[\"research/experiments/four-row-q7-mu-level-census-20261205/README.md\", 9], [\"research/experiments/four-row-q7-mu-level-census-20261205/output/checksums.txt\", 2], [\"research/knowledge/items/K1677-four-row-q7-mu410-412-decided.md\", 2]]]]")

# every file entry the connector returned with null additions
RAW_NULLS = json.loads("[[\"2150a4fe27\", \"research/experiments/four-row-q7-mu-level-census-20261205/output/census_m9_s19.jsonl\"]]")

# commit timestamps, oldest-first: [sha, iso8601]
DATES = json.loads("[[\"419eb59cdfa06683fd22d2b5629cca4bd9985f4e\", \"2026-12-05T05:18:48Z\"], [\"89ce389845a803dfa4e113c17e2158af30203927\", \"2026-12-05T05:36:45Z\"], [\"485761ff6792616b6a9755d595fd54ebd2d7649b\", \"2026-12-05T05:37:58Z\"], [\"db69381243fe3f3bcae098854663f305c8e5545b\", \"2026-12-05T05:54:38Z\"], [\"2150a4fe27be5eb8fc000250fd044797885c3641\", \"2026-12-05T06:00:04Z\"], [\"441bbe0f171fd2c51777669504edbd3d375ec87d\", \"2026-12-05T06:03:16Z\"], [\"43f9add8cfbbd2b2393f1540457aca76249e0fad\", \"2026-12-05T06:12:35Z\"], [\"0b4a5a55cebe27ca921dd962567ded127eda531e\", \"2026-12-05T06:13:15Z\"], [\"0682cf81ae64ed2dcf402d8cc4c866940b8c1d06\", \"2026-12-05T06:14:21Z\"], [\"d311e94003390ba8ecc86e2755b360c32e434272\", \"2026-12-05T06:14:41Z\"], [\"e8b0779001677a9e3d1dbfc741f8d92079ef9603\", \"2026-12-05T06:15:23Z\"]]")

# the two kit commits in the window:
# [sha, namespace, session-log path, addsSum]
KITS = [["485761ff6792616b6a9755d595fd54ebd2d7649b", "research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host", "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-third-host.md", 867], ["441bbe0f171fd2c51777669504edbd3d375ec87d", "research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host", "research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-second-host.md", 1212]]

# the 123rd kit's five published files (md5, line count)
PUB123 = {"research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/README.md": ["9181f698852878195f108f473a4aea90", 148], "research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/output/audit-logs.txt": ["9cc7368c90c6d91a069c04dfe321eb9d", 102], "research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/output/second-host-verification.txt": ["8f6501d98a416f6e9ddf2976923161e7", 60], "research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/scripts/session-closeout-chain-audit-one-hundred-twenty-third-host.py": ["254dd3adcfde4f98b30751be6968da9b", 427], "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-third-host.md": ["0c03fb8ec5be90c8d213414a8e292d9a", 130]}

# 123rd-script embedded self-claims (delegation recount targets)
A123_PINS_N = 136
A123_RECOL_N = 9
A123_RECOL_PATHS = 76
A123_DATES_N = 9
A123_DATES_VIOL = 0
A123_RAW_NULLS_N = 0
A123_WINDOW = ("adf6312395ea3ddaee9d8e4d270f7ff6323a96f8",
               "7c2d793c74dca6969678c5507f8ed435e9c68237")
A123_KIT_SHA122 = "206f2b907ce2ec4d4bf33cc4902a639d5ceb7969"
A123_PUB122_N = 5
A123_A122 = (131, 25, 174, 25, 0, 23)
A123_WINDOW122 = ("414f8f24ea1aa75caf3725e0f79239f012f1d3fb",
                  "adf6312395ea3ddaee9d8e4d270f7ff6323a96f8",
                  "c2c3e5a9544b09da6db328336c1c8909156e0800")
A123_PUB121_N = 5
A123_A121 = (30, 32, 306, 32, 2, 6)
A123_KIT4 = (5, 46, 43, 51)
A123_K6 = ("616bac181a109309a41e18e67ed4170e", 49,
           "21ab265a06c0382de59b02f1b9dfe566", 919)
A123_K6_BLOBS = (46, 43)

PROSE = ["Closeout chain audit of the 9-commit window (adf63123, 7c2d793c]", "no compiler toolchain, no git binary, direct network 403", "Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root", "9 of 9 commit timestamps are strictly", "The embedded re-execution is single by design", "The next closeout window (after 7c2d793c) remains unaudited", "The 117th kit 7 (6ea5319d) second-host rerun still awaits a host", "still await a measurement host"]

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

    # ---------- [0] input integrity: 146 blob pins ----------
    bad = verify_pins(root, PINS)
    check(bad == 0, "mirror files: 146 blob pins exact (bad %d)" % bad)
    print("[0] input integrity: the 124th-host mirror of the 123rd")
    print("    kit's re-execution closure is git-blob-sha1-exact at")
    print("    the repo root: 146 pins (the 123rd kit's five published")
    print("    files, the 122nd kit 2's five published files, and the")
    print("    136 pins embedded in the 123rd script -- the 122nd")
    print("    kit's re-execution closure down to the 110th-host")
    print("    chains), 146/146 exact")

    # ---------- [1] window structure recount ----------
    n_paths, exact, absent, absent_allnull, raw_match, pages_ok = \
        recount(RECOL, RAW_NULLS)
    check(len(RECOL) == 11, "window enumerates 11 commits (got %d)" % len(RECOL))
    check(RECOL[0][0].startswith("419eb59c") and RECOL[-1][0] == WINDOW_END,
          "window bounds: oldest 419eb59c, newest e8b07790")
    check(sum(1 for e in RECOL if e[0] == WINDOW_START) == 0,
          "window start 7c2d793c is exclusive")
    check(n_paths == 89, "window recounts at 89 paths (got %d)" % n_paths)
    check(exact == 11, "addsSum == stats.additions for 11 commits (got %d)" % exact)
    check(len(absent) == 0, "0 commits with absent stats.additions")
    check(len(RAW_NULLS) == 1 and raw_match,
          "1 raw-null file entry, matching RECOL nulls exactly")
    check(RAW_NULLS == [["2150a4fe27",
                        "research/experiments/four-row-q7-mu-level-census-20261205/output/census_m9_s19.jsonl"]],
          "the raw-null entry is 2150a4fe census_m9_s19.jsonl")
    kit_shas = set(k[0] for k in KITS)
    kit_entries = [e for e in RECOL if e[0] in kit_shas]
    nonkit = [e for e in RECOL if e[0] not in kit_shas]
    check(len(kit_entries) == 2, "2 kit commits in window (got %d)" % len(kit_entries))
    check(len(nonkit) == 9, "9 non-kit commits (got %d)" % len(nonkit))
    n_nonkit_paths = sum(len(e[3]) for e in nonkit)
    n_nonkit_n11 = sum(1 for e in nonkit for f, _ in e[3] if "n11" in f)
    check(n_nonkit_paths == 79, "non-kit commits touch 79 paths (got %d)"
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
    check(max(len(e[3]) for e in RECOL) == 21,
          "max files per commit is 21 (< 30 cap)")
    print("[1] window structure: 11 commits / 89 paths recount from")
    print("    the embedded pagination-aware collection; addsSum ==")
    print("    stats.additions 11/11 exact; 0 commits with an absent")
    print("    stats.additions; 1 raw-null file entry (2150a4fe,")
    print("    four-row-q7-mu-level-census census_m9_s19.jsonl),")
    print("    matching the RECOL nulls exactly; 9 non-kit commits")
    print("    touch 79 paths, 0 of which contains 'n11'; the 2 kit")
    print("    commits (the 123rd host kit and the 122nd host kit 2)")
    print("    each touch exactly their own namespace (4 files) plus")
    print("    their own session log; every commit fits on a single")
    print("    collection page (max 21 files < 30 cap)")

    # ---------- [2] timestamp audit ----------
    viol = count_viol(DATES)
    check(len(DATES) == 11, "11 timestamps embedded")
    check(len(viol) == 0, "0 non-monotonic timestamp pairs (got %s)" % viol)
    check(DATES[0][1] == "2026-12-05T05:18:48Z"
          and DATES[-1][1] == "2026-12-05T06:15:23Z",
          "window spans 05:18:48Z to 06:15:23Z")
    print("[2] timestamp audit: 11 of 11 commit timestamps strictly")
    print("    increasing in list_commits chain order (419eb59c")
    print("    2026-12-05T05:18:48Z -> e8b07790 06:15:23Z); no")
    print("    exception this window")

    # ---------- [3] unchanged re-execution (single, by design) ----------
    pub = open(j(root, OUT123), "rb").read()
    check(md5b(pub) == PUB123[OUT123][0], "published output md5")
    check(pub.count(b"\n") == PUB123[OUT123][1], "published output lines")
    r = subprocess.run([sys.executable, j(root, SCR123), root],
                       capture_output=True)
    check(r.returncode == 0, "123rd re-run rc=0 (got %d)" % r.returncode)
    check(r.stdout == pub, "123rd re-run byte-identical to published")
    print("[3] unchanged re-execution: the 123rd kit script re-runs")
    print("    once from the repo root, exits 0 and is byte-identical")
    print("    to its published output (md5 8f6501d9... / 60 lines);")
    print("    the embedded re-execution is single by design: the")
    print("    123rd script costs ~108 s per run on this profile")
    print("    (its own embedded 122nd re-execution dominates) and")
    print("    the sandbox 300 s bash cap makes an embedded x2 the")
    print("    documented reset failure mode; the x2 determinism")
    print("    evidence is the 123rd host's original four runs plus")
    print("    this host's two session runs, all byte-identical to")
    print("    the published output and recorded in")
    print("    output/audit-logs.txt")

    # ---------- [4] delegation recount of the 123rd kit ----------
    for p, (m, ln) in PUB123.items():
        data = open(j(root, p), "rb").read()
        check(md5b(data) == m, "123rd published md5: %s" % p[-40:])
        check(data.count(b"\n") == ln, "123rd published lines: %s" % p[-40:])
    consts = load_consts(j(root, SCR123))
    check(len(consts.get("PINS", [])) == A123_PINS_N,
          "123rd embeds 136 PINS (got %d)" % len(consts.get("PINS", [])))
    pinmap = dict(PINS)
    check(all(p in pinmap and pinmap[p] == s for p, s in consts["PINS"]),
          "123rd PINS are a sha-exact subset of this kit's pins")
    rec = consts["RECOL"]
    check(len(rec) == A123_RECOL_N, "123rd RECOL has 9 commits")
    check(sum(len(e[3]) for e in rec) == A123_RECOL_PATHS,
          "123rd RECOL has 76 paths")
    check(len(consts["DATES"]) == A123_DATES_N, "123rd DATES has 9 entries")
    check(len(count_viol(consts["DATES"])) == A123_DATES_VIOL,
          "123rd DATES has 0 non-monotonic pairs")
    check(len(consts["RAW_NULLS"]) == A123_RAW_NULLS_N,
          "123rd RAW_NULLS has 0 entries")
    check((consts["WINDOW_START"], consts["WINDOW_END"]) == A123_WINDOW,
          "123rd window bounds")
    kits123 = consts["KITS"]
    check(len(kits123) == 5, "123rd KITS has 5 entries")
    k122 = [k for k in kits123 if k[0] == A123_KIT_SHA122]
    check(len(k122) == 1 and k122[0][1] == NS122
          and k122[0][2] == LOG122 and k122[0][3] == 813,
          "123rd KITS carries the 122nd kit commit 206f2b90 with"
          " matching namespace / session log / addsSum 813")
    recmap = {e[0]: e for e in rec}
    check(all(k[0] in recmap
              and sum(a for _, a in recmap[k[0]][3]) == k[3]
              for k in kits123),
          "every 123rd KITS addsSum matches its RECOL entry")
    pub122 = consts["PUB122"]
    check(len(pub122) == A123_PUB122_N, "123rd PUB122 has 5 entries")
    for p, (m, ln) in pub122.items():
        data = open(j(root, p), "rb").read()
        check(md5b(data) == m,
              "123rd PUB122 md5 matches pinned file: %s" % p[-40:])
        check(data.count(b"\n") == ln,
              "123rd PUB122 lines match pinned file: %s" % p[-40:])
    check((consts["A122_PINS_N"], consts["A122_RECOL_N"],
           consts["A122_RECOL_PATHS"], consts["A122_DATES_N"],
           consts["A122_DATES_VIOL"], consts["A122_RAW_NULLS_N"])
          == A123_A122, "123rd 122nd delegation constants")
    check(tuple(consts["A122_WINDOW"]) == A123_WINDOW122,
          "123rd 122nd window bounds and kit sha")
    check(consts["A122_PUB121_N"] == A123_PUB121_N,
          "123rd PUB121 entry count")
    check(tuple(consts["A122_A121"]) == A123_A121,
          "123rd 121st delegation constants")
    check(tuple(consts["A122_KIT4"]) == A123_KIT4,
          "123rd kit-4 pin arithmetic 5/46/43/51")
    check(tuple(consts["A122_K6"]) == A123_K6,
          "123rd 118th-k6 md5/line claims")
    check(tuple(consts["A122_K6_BLOBS"]) == A123_K6_BLOBS,
          "123rd 118th-k6 BLOBS claim")
    spec = importlib.util.spec_from_file_location("k118m", j(root, SCR118K6))
    m6 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m6)
    check((len(m6.BLOBS), len(set(w for _, w in m6.BLOBS))) == A123_K6_BLOBS,
          "118th k6 module carries 46 BLOBS / 43 unique")
    rdm = norm(open(j(root, RDM123)).read())
    check(all(norm(ph) in rdm for ph in PROSE),
          "all audited prose phrases found in the 123rd README")
    print("[4] delegation recount: the 123rd kit's five published files")
    print("    recount exactly (output md5 8f6501d9... / 60 lines,")
    print("    script md5 254dd3ad... / 427 lines, README 9181f698... /")
    print("    148 lines, audit-logs 9cc7368c... / 102 lines, session")
    print("    log 0c03fb8e... / 130 lines); its script's embedded")
    print("    self-claims recount exactly: 136 PINS (each also a")
    print("    124th-host pin with the same sha), 9-commit / 76-path")
    print("    RECOL, 9 DATES with 0 non-monotonic pairs, 0")
    print("    RAW_NULLS, window bounds (adf63123, 7c2d793c], the")
    print("    122nd kit commit 206f2b90 carried in its KITS with")
    print("    matching namespace / session log / addsSum 813 and")
    print("    every KITS addsSum matched against its RECOL, PUB122")
    print("    5 entries each re-verified against the pinned")
    print("    122nd-kit bytes, the 122nd delegation constants (131")
    print("    PINS / 25 commits / 174 paths / 25 dates / 23 raw-nulls")
    print("    / window (414f8f24, adf63123] with kit sha c2c3e5a9 /")
    print("    PUB121 5 / kit-4 arithmetic 5 + 46 = 51 with 43 unique")
    print("    / 118th k6 output md5 616bac18... / 49 lines and")
    print("    script md5 21ab265a... / 919 lines); the 118th k6")
    print("    module (pinned) imports and carries 46 BLOBS / 43")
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
    check(md5b(bytes(tbuf)) != PUB123[OUT123][0],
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
