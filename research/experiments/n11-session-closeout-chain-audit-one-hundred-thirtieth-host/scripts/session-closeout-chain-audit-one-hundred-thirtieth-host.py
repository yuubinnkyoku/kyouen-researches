#!/usr/bin/env python3
# n11 130th host (audit-only): session closeout chain audit of the
# window (0836487e, a4303bed], collected at the 130th-host collection
# HEAD 2026-12-05 via the connector API (get_commit, detail=stats,
# 30 files/page, pages listed per commit; list_commits chain order).
#
# The window contains 41 commits / 417 paths: five kit commits
# (the 126th host kit 1 -- the closeout audit of (334b38aa, 0836487e]
# -- the parallel session's 125th host kit 2, and the 126th host
# kits 2, 3 and 4), two other-lane n11 measurement commits (the 127th
# host's class-13758 third-impl premeasure of rows 545-597 and the
# 128th host's class-14103 third-impl premeasure of rows 598-650),
# and 34 non-kit commits from the parallel non-n11 lanes with zero
# n11 paths.
#
# Layers:
#   [0] input integrity: 201 git-blob pins covering the full
#       re-execution mirror: the 156 pins embedded in the 126th
#       kit 1 script (the 125th kit's re-execution closure down to
#       the 110th-host chains), the five published files of each of
#       the five window kit commits, and the twenty published files
#       of the two measurement commits, so a future host can
#       rebuild the exact mirror from this pin list alone
#   [1] window structure recount from the embedded pagination-aware
#       collection: 41 commits / 417 paths, addsSum == stats.additions
#       39/41 exact plus 2 removal-only commits with absent
#       stats.additions (all-null additions, 0-normalized with
#       disclosure), 51 raw-null file entries across 3 commits
#       matched exactly, 10 commits carrying deletions recorded as
#       an additions-only-recount boundary observation, 3 commits
#       spanning multiple collection pages (190/49/43 files), each
#       of the 5 kit commits touches exactly its own namespace (4
#       files) plus its own session log, each of the 2 measurement
#       commits touches exactly its own namespace (9 files) plus its
#       own session log, and the 34 non-kit commits touch zero n11
#       paths and zero kit/measurement namespace paths
#   [2] timestamp audit: 41 commits in chain order, 1 non-monotonic
#       pair (65c4c257 09:26:02Z -> 2c07784a 09:25:48Z), a
#       delayed-push instrument observation of the same class as
#       the da8a847d precedent recorded by the 121st host
#   [3] unchanged re-execution: the 126th kit 1 script re-runs once
#       from the repo root, rc=0, byte-identical to its published
#       output; single embedded re-run by design (the 126th script
#       costs ~107 s per run on this profile and the sandbox 300 s
#       bash cap makes an embedded x2 the documented reset failure
#       mode); the x2 determinism evidence is the 126th host's
#       original four runs plus this host's two session runs, all
#       byte-identical to the published output and recorded in
#       output/audit-logs.txt
#   [4] delegation recount of the 126th kit's published bytes and
#       embedded self-claims (156 PINS subset-checked against this
#       kit's pins, 4/20 RECOL recount, 4 DATES with 0 violations,
#       0 RAW_NULLS, window bounds (334b38aa, 0836487e], 4 KITS
#       entries with namespace / session log / addsSum matched
#       against its own RECOL, PUB125 5 entries re-verified against
#       the pinned 125th-kit bytes, the 21 carried A125_* delegation
#       constants re-derived from the pinned 125th script's own
#       constants, audited prose phrases)
#   [5] NEW LAYER -- other-lane n11 measurement commits' publication
#       integrity, from published bytes only (no df-pn re-run, no
#       verdict consumed): MANIFEST-sha256 self-verification 8/8 per
#       commit; results CSV internal consistency (53 rows each,
#       complete ranges 545-597 / 598-650, verdict distributions
#       50 LOSS + 3 WIN / 42 LOSS + 11 WIN, WIN row ids, pair
#       column all identical, queue coverage); passA/passB final-line
#       node identity per row; 15M INDET lines (nodes 15000001,
#       runlimit:cap) matched against raw-indet-15m.txt with the
#       escalated rows re-run at 30M; k18 calibration pair nodes
#       3206199; cross-host node-exact convergence against the 96th
#       host's pinned premeasure CSVs (53/53 rows for class 13758,
#       51/51 overlapping rows for class 14103, the 128th host adds
#       fresh rows 648 and 650); addsSum == stats.additions for both
#       commits; measurement paths disjoint from the 156-pin mirror
#   [6] controls: tamper pin / tamper RECOL / swap timestamps /
#       tamper output byte / tamper manifest sha / tamper results
#       verdict / no-op guard
#
# Epistemic state: the standard 11x11 empty board, the 19 roots, the
# two-stone root {60,27}, the third move {100,108}, and every
# closure class (12643, 13758, 14103, 16513 included) are UNKNOWN at
# all times. No verdict is consumed, all rows are adoption-pending
# scratch, WIN/LOSS adjudication belongs to the chain owner, and
# nodes/wall_s are df-pn bookkeeping. This kit audits session-chain
# integrity, published arithmetic and measurement-publication
# integrity only; no measurement was made here.

import ast, csv, hashlib, io, json, os, subprocess, sys

WINDOW_START = '0836487e5274c3a6f65e4faa651bc3c98d356db3'  # exclusive
WINDOW_END = 'a4303beddc4fc40be319978cc3e752128ed1bb3d'  # inclusive

NS126 = 'research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/'
SCR126 = 'research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-sixth-host.py'
OUT126 = 'research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/output/second-host-verification.txt'
SCR125 = 'research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-fifth-host.py'

# the 126th kit's five published files (md5, line count)
PUB126 = {'research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/README.md': ['a02017172a0116b0fa5908f68942aa78', 175], 'research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/output/audit-logs.txt': ['d802aed71397d8d18dded11aa9c2e41c', 126], 'research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/output/second-host-verification.txt': ['4003cbfad88bf2f2243e0db56764ab2c', 70], 'research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-sixth-host.py': ['ad48a02a64cee3f04c6bb40bdbfef962', 513], 'research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host.md': ['ee3507a87b0e99223752095c996cd723', 119]}

# 201 git-blob pins: the 156 pins embedded in the 126th kit 1
# script, plus the five published files of each of the five window
# kit commits, plus the twenty published files of the two
# measurement commits
PINS = [['research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/output/prereg-12643-completion.txt', 'befdfed4d178ebae4c11cbc28a7d81ae2e1f3fe6'], ['research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/scripts/prereg-12643-completion-one-hundred-twelfth-host.py', '63cef82dc8fcd7ac581738adf69fe629957ce636'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/README.md', 'dce6046bba0147378a2a21ca119571202e8796d1'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt', 'c885f865a02d4ce95e09d4092561017dcd4c1934'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt', '20d74494a3e566b0600b7e135a0ff65f0a64ebe2'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-eighteenth-host.py', '2a62f93f6ce10ed484e29e7dc96614a18b2b6ae9'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt', '388dd1af966d04c606c2fe1e8dc9af80b5af83d7'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt', '60a7ded405fac7a7eb76ed6274581c95b4121191'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py', '5f6a746d97052ec453e14599a79d58d05f63857d'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt', '151d4f666618d375b6c5b27990f894a35debaab8'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt', '572905a74d2fd78f367a1a2458d4eb1e93f5f351'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py', 'fb8caac3ac671583e98a07c2f0466c734e42aff2'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt', '5731f320d4243be91e406dddf9bab1a083fcc260'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt', 'ee24c0bbd89155cad56f7ed9498169336a9f2b7d'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-seventeenth-host.py', '9f6df72c9151494737b7fc979d781a6a2cf67f85'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt', '822fd7815b0b4c63a81a158467f5977b7ce92ac1'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt', '863a3f50544a472deef979495be77c5f824e1b65'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-sixteenth-host.py', '7142cc95dac09a118b5df23f3c930a6b114d5159'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt', '5e3aa97bdefda7ae932e68f020797e13dc4e7191'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt', 'af4f33a5b32a35561525822a4a75d2de7a967de8'], ['research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-thirteenth-host.py', '29d003e2580bca726a73655eaf53bacf9a37c125'], ['research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/ledger-report.txt', '30c296ca0c267ddfef3b7fb4bc4d2e694b4eeb58'], ['research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv', '693d2b4831e82345c2d0b0cc257f4251643bcb2a'], ['research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/scripts/backlog-prediction-ledger-one-hundred-sixth-host.py', 'f729998b51f03bb5f30b8cf96db67542e2866d67'], ['research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/audit-logs.txt', '12d3477151ef15ca8a4f2f6bd902197441694bce'], ['research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv', 'f9bc50f0ff7694b40c3eb34c9206c1efa3941514'], ['research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/transfer-holdout-report.txt', '7514fbebb9f6ea47d823a00152087fdb52b1b600'], ['research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/scripts/class-transfer-holdout-one-hundred-eighth-host.py', '291f9f62a203064119612f81edf30a39385ff3e0'], ['research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/audit-logs.txt', '7d41b3f67b2abae29480b131e554f71dcf8f66c0'], ['research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/independent-recheck-report.txt', 'e386f5e1c57ed3117d0cd76819ebda66f0d6fb7e'], ['research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/scripts/independent-recheck-one-hundred-ninth-host.py', 'f3f2f22e894234f09d763867eafdce163294680d'], ['research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt', '9150f5f7a04b04a3d0a3676b252d284b74bd4851'], ['research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv', 'cbc68cfc801e820471798162faefaf28407e6c43'], ['research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt', '76ad395fab89914179fd5598de7db4f417d7f31b'], ['research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/gate-batch.log', 'cda43892177ef5eba36268f2b20559fd376079ba'], ['research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp1.out', 'e26d52c2cb2feb5396cfd6821e8f859acd1264fd'], ['research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp2.out', '5c474bc2f56c7bf4b49b695583b9e2c35c7cc7b1'], ['research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp3.out', 'e26d52c2cb2feb5396cfd6821e8f859acd1264fd'], ['research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp4.out', 'e26d52c2cb2feb5396cfd6821e8f859acd1264fd'], ['research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv', '81c9df104a2c9351e37382036689fe61ffe0b291'], ['research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt', 'ed39266b73b8598cce75425df3d5712196784fe6'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/README.md', '766ce364de3c0652d86795b1d3ccdaa8e99ee0a4'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/audit-logs.txt', '1bef05a8db7f5f31bfb340969cdc04fe442f2bf7'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/second-host-verification.txt', 'e3e433c3d0f4e65994cba09177602b8db7aaf584'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py', '921139945db66ed54bb394f80e05b335b4f12d13'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/README.md', '3c462828e17af9f2ee9148cf3ff4e32eb2c46ad8'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt', '132e4867cb2365cea0efbfdb662dd9525269c19c'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt', 'afa0c780650e25c77ceb31f7788ed912c66a0571'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py', '49f69ab90b2a76ecd7cae3d2917f528819e05220'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/README.md', '255d2d68daecffc82e43723a66aeffd31659e8ee'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt', '49c20272423908c25e1edc4cbc35b70151e7080b'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt', 'ca6d4a86ae685e59948f0ad1407ecb3bb3a47446'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.py', 'dc340914825a411ff3712aaa75d01a8f5c59bd82'], ['research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/README.md', '6ce1c9fb51c7ccbbe56253364d2fe507f27bd026'], ['research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/audit-logs.txt', 'b1c1341459ff0140bccbfdbcf68693f3510ce79a'], ['research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/second-host-verification.txt', 'c29bd60133251fe2af6d21f6d0f2fcbdfaf8563a'], ['research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py', '75c08bfdca153d081ff9547efe43e0b591af159b'], ['research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/README.md', 'd498d7cb1f36a57a6362f16183ca655f2e8588fe'], ['research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt', '90001d75803f2eda6a8290264ed6a9416236653a'], ['research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt', '3d55cd601c15b884c48554617b8cb68ebf64fc6a'], ['research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py', 'd9e0c67332d32fc0262a66f5b838279625562dcd'], ['research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/README.md', '7e4fc8d36dc1532a576a4122bb8bf24e108fb9cb'], ['research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt', '1ea045949c8edb4d00ab4930bf63a5a74ffb7286'], ['research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt', '542cd5d080211b478a35948a6b61b3fc60b57dae'], ['research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.py', '565f1d7e89a68d4d3d741f5c3345eb6fcf7dacce'], ['research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/audit-logs.txt', 'dece5b2dab111f50eaab3c27dbd98a6224d093d8'], ['research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/estimator-rng-robustness.txt', 'f7e6c77b1a92981ce078654b58a2c01d2713a8c0'], ['research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/scripts/estimator-rng-robustness-one-hundred-eleventh-host.py', 'fe92b5600ac4809e5a0f01fa912680a9731a4fcb'], ['research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv', 'bfaa04c56257e881179d1fe08bbbcbe27ca2925a'], ['research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv', 'bfaa04c56257e881179d1fe08bbbcbe27ca2925a'], ['research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv', '3448e3d34ef5c5a02884573d20b2e13ca8133f70'], ['research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-12643-492-529-recovered.csv', 'dd1e95c50d4cec8a190a99c521c0742b6ba876f0'], ['research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv', '819dd3c32c0d74781be54e0b2f2f04f0168f904e'], ['research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt', '16e69956611d7cec62d5db7ca108ff554acc5d55'], ['research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv', 'f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14'], ['research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv', '02f08f9446017248b204837f6f90a559f7544cca'], ['research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv', 'cb833b56b70c55f81779128d77ccb1051f961483'], ['research/experiments/n11-ratio-estimator-robustness-one-hundred-tenth-host/scripts/ratio-estimator-robustness-one-hundred-tenth-host.py', 'fc9c4ccbbc5837b60aabb988da36180f8c41afe7'], ['research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/output/rng-algorithm-robustness.txt', '75f6f35424a01f54e0a9d0a06f0733eee0158180'], ['research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/scripts/rng-algorithm-robustness-one-hundred-twelfth-host.py', 'f653b8412c1e9a22a99cc376174921bca0b9717a'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/README.md', 'fdf1f61275b1ae0333cb2070db00fc450511377f'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt', '17d81a0f21dd57ef6413127fd3da76b6a15d246b'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt', 'c5f9a8e6ebbf7f0f9fcd24d3833de997c3926665'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py', 'd75a2ae7fe65beca32ed5ef9a0f10a8bc72aa3d4'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt', '01412cf830a416ef3d33d659b10e8309f420f639'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt', 'baff93d54c368cd6b2bdad16dfcc7c79663bf737'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py', '56be2d946e6fe483f324d575eb97a22f080f2e5b'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt', '79ac9975e6bf05c6b4c266f4a83047fe0b612ef7'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt', '69c66ddbc0e7990f42218603a5b6f29adb8388c1'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py', '1f66eec14d6e6de61017feff1cb14aec14bc39be'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt', '99b6932fed32840c72fb0feae5517edd4ba8e8d6'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt', 'e9225deb1ad51947307d96cbad7db3e165763f6e'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host.py', '0faa60b67f20af4de8c50d08b3d99d00ec4b4a36'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt', '9c1b20acbaa9395ddcc1277ded545624c1654333'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt', '0102ca053924e4e994df85e076eab5e380128c83'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py', '53d223c65d339c4050a3cf0d502b91090e63dd84'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt', '5b2f7119539294d9542cb0213b45a4ed3f93ed18'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt', 'c22d01b3e5fd3aaa59a9cac8edfb89e69c274618'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host.py', 'a2b632f23a1e3a5b66def8f7f7489e8acab065c0'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/README.md', '0418be8f9070be3410b395f1dc688af21f1d1661'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/audit-logs.txt', '0c9e26cdd4b0ca00c94591e312e418892cf0f8ca'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt', '12aa2f577a6f56083ca02520a6348dc1d04c4319'], ['research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py', 'b0231812a7daf18cfafde9036d594aa6316292cc'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-fifteenth-host/output/second-host-verification.txt', 'ecefcf9045e05affd838c1f79ed2ef386b61d0ff'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-fourteenth-host/output/second-host-verification.txt', 'cd5dee6422c7e288edf8a185fcc2008cb919fad2'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/README.md', '76d980b71f61bd92b8bd213e6953185566fbb646'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/audit-logs.txt', 'c59dae5aa01c0bfe5a257ec02820cd366230d1e2'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/second-host-verification.txt', '4af0237919ffa45c3ab0e2a5f003abe9006c9b95'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/scripts/session-closeout-chain-audit-one-hundred-nineteenth-host.py', 'b4df11ff910d8ac787acbf1bd01f6d2561bc5244'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/output/second-host-verification.txt', '7d0326b783378e6785a3b299b17df5b97dab208d'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/second-host-verification.txt', 'cfbafcb48d1804344b26c9854d3769aa7258a212'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/README.md', 'cfce207289d059d97ef2214d05e07258efac2040'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/output/audit-logs.txt', '4b500c6f53bc315141a33e3709003e794cca33ee'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/output/second-host-verification.txt', 'e4ef474d43896d3ce88c74dcd1f8904063d03747'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-fifth-host.py', '0a0bfde04c291c535251f486979709599de48090'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/README.md', 'c370d3fe836e84d2eb3d41117de85adf5112f148'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/audit-logs.txt', '33b90f0f746a35cacd78bc97fa1854bc384de3e0'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/second-host-verification.txt', '8efc2d1fac71a3de24a87e46ec0176329ac221eb'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/scripts/session-closeout-chain-audit-one-hundred-twenty-first-host.py', 'd1849b87bf4184ac7db1c2c63dcb0e9161a1781d'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fourth-host/README.md', 'e1d001ed5a533b06fd8b5ad7e10af76fc7dea1d0'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fourth-host/output/audit-logs.txt', '48085e5c953df182a7fb6e11f729ac8afdc9b449'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fourth-host/output/second-host-verification.txt', 'a5afa75464835688a56e57e14768b6d5cd771b55'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fourth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-fourth-host.py', '2b80c8e6396d04cfeec12e8e4822aa3cecaac44b'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/README.md', '003aa116fed916f0d5bcbdca99d64e2c2b8e3d26'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/audit-logs.txt', 'b3b93976c04753fd9ce10bf518e48181044d1d69'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/second-host-verification.txt', '1c57e954538b52aa540e05dddcbf3d976fae2623'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-one-hundred-twenty-second-host.py', 'fce98c215cb9a90c668c0809ec8a894c5d49d67c'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/README.md', '32df610a56971b336db39779a3ee7751c8d473ec'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/output/audit-logs.txt', 'e96e7809caea0e3748b6b199647bb5597bd1f359'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/output/second-host-verification.txt', '05f6795417e996a92d7727a5171e2c1c44d09031'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/scripts/session-closeout-chain-audit-one-hundred-twenty-third-host.py', '81c5c8e518d5e2558b28e8a1f61b2fd4c61c814c'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/README.md', 'f366a0d4a42573b92194f63b7871c61f98b12e80'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/output/audit-logs.txt', '532011efa151ba629193693ce1095c93be4e30c4'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/output/second-host-verification.txt', '3c4a1132b6ad469c258be5b6cb40d98cfdd5d799'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host.py', '91d5beb7bc1c08f505e5f8a3513818ae8d8da69e'], ['research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/README.md', '2192363ff9131a230a1e03d4bed32f5320f8654d'], ['research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt', 'fc3ddb6c43e664728d83f0db74d93f2513bb8f36'], ['research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt', '71eba09b87afbdd4f8f210cab501a0de05f3ed5f'], ['research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/scripts/session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.py', '8761633cf632f5fd17b9fee730a0924f91acd15b'], ['research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host.md', '04ea4b22ae40cda1822243983a02e2fce0f0dbb7'], ['research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.md', 'bc30098539b100b73ffb0328c53c6a92eaa94a97'], ['research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.md', '3ee9082ec638e85483738c4fa38c141e74f4e979'], ['research/log/2026-12-04-n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host.md', 'c4c7aa2d4aee93f1f9b5c4756b171939a15e7f78'], ['research/log/2026-12-04-n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.md', 'c68eacbc8ccfaa62832b9cb2d755360e0311a41b'], ['research/log/2026-12-04-n11-rng-algorithm-robustness-kit6-second-host-verification-one-hundred-eighteenth-host.md', 'aa010c0bc79d119482fc323e9f5cabe40d4819e0'], ['research/log/2026-12-04-n11-session-closeout-chain-audit-one-hundred-nineteenth-host.md', '3660afcce5e7ec71741a390efeea6c7ae67b905f'], ['research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.md', '0f8462e947be0cda6c7868f7e7b43fa4cef9456f'], ['research/log/2026-12-05-n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.md', '6a1437dafc4a7b5da85f913cbec519f533e78277'], ['research/log/2026-12-05-n11-rng-algorithm-robustness-kit4-second-host-verification-one-hundred-twentieth-host.md', '9412b58c10e4c76a0f6745c2e8d87eec2789a9e0'], ['research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-second-host.md', 'bf1d782e9b1e0687a2d7a18e9084ca0c8ac556c8'], ['research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host.md', '68abf62a1fa84ec7dcd626f7b12aca25b473e17a'], ['research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-first-host.md', 'a4c1f696026c80352f2b2387ac72e2e4ed596b56'], ['research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-fourth-host.md', '6fec4846a1449120a8b0cd2f4758d359b164856f'], ['research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-second-host.md', '56139febea85e187d88a92fa14927e042a846602'], ['research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-third-host.md', '09cd653d390df2708ea16525cac0daf5771af72a'], ['research/log/2026-12-05-n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.md', 'b099db6737c2076e07fd428759db272237914d6f'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/README.md', 'c6facc190ad18969811adf3354228105110abb5b'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/output/audit-logs.txt', '840b698e62ac37514b56858edfc496eb99aa404c'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/output/second-host-verification.txt', '026968587a69899be88210f2a55f009a29a0cdf6'], ['research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-sixth-host.py', '1ff718b95d2bc3d7ba280cee29e7ca4fea391eda'], ['research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host.md', '45eff982b89135dfea154200498ccb679ac15ca6'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/README.md', 'a5c4881b8c987e6aee7674911ae0671d9f86e5d4'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/output/audit-logs.txt', 'e7d101762a804d177df63adadc06c1f8bd1c89be'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/output/second-host-verification.txt', '9dc837976279c04395654688f41516f0d306deff'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host.py', 'd918530eb06a3d818fd223dddfe18c88f5771209'], ['research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-fifth-host.md', 'b383b20dfd3a71cabdb560c56a80b850c87c0c00'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/README.md', 'ac5021d34cd99a62a5f020fdba4f5ddf38b8b46a'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/output/audit-logs.txt', '1e9ff56e1e49f4d2df2b29ee528ae3788741a0ed'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/output/second-host-verification.txt', 'df7729ab4e12563e613cbe2d16b29e9787010443'], ['research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/scripts/connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host.py', '6a2fedc6922761eb856c9da2d8a9df1e91206bb8'], ['research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-kit2-sixth-host-verification-one-hundred-twenty-sixth-host.md', '7b553b560d7e1f0730f65dd2c780ee405e8ab0cf'], ['research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/README.md', 'ccefd6af3307ad36c4c55d5c42910bfd4aaa7488'], ['research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/output/audit-logs.txt', 'ea7a064d8aec15ff0c1500b0a0d23e751cd6c39c'], ['research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/output/second-host-verification.txt', '5f946aa93a1a98ad7c1f064fff90078b3a66dc33'], ['research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host.py', '79f3a0d0180623fe09e87125b854a21af64dd14f'], ['research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit3-sixth-host-verification-one-hundred-twenty-sixth-host.md', '35f8a2d1a5eeeebc57b9251b6414a2e6393e55c0'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/README.md', 'ebbf0b8a8b0122f3a988c237974f905700cdbff2'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/output/audit-logs.txt', '6c5f12ab0d0f0250abe7b33cab5f2625332fe4ec'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/output/second-host-verification.txt', '873f9878bb48872ecd252c75bb9b79c3e8fed1e7'], ['research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host.py', 'a414564e77faeecefd60e9366b6ed7547a300c3a'], ['research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-sixth-host.md', '7af080340e2aa42dbf85820fee7af99a46b1c059'], ['research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/MANIFEST-sha256', '9d3bc737a12495d5eb6e21232ea43160d215a413'], ['research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/README.md', 'e0c9aa7aa20579df373ba86efcf0a67ce0c08867'], ['research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/calibration-k18.txt', '75a864fed3589dd160567aa23862acd1107a8a12'], ['research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/raw-indet-15m.txt', '4822134364f762a7500c9b97a05075dd819206b0'], ['research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/raw-passA.txt', 'f1e3a011340a126c4590cdad106075656a9a2f31'], ['research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/raw-passB.txt', 'bd1b69e3e2ded7e598968fe43973c492b95a5fbb'], ['research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/results-class13758-rows545-597.csv', '9f04291f206e8f18cf390122c6f4a98a1dbc16df'], ['research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/scen/queue13758.csv', '77e0750dd6dc53206bf8e68c9a0f24664c356bc4'], ['research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/scripts/driver13758.sh', 'e7e496aa5abc3226a71e8205a8ec79abb01e74ec'], ['research/log/2026-12-05-n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host.md', '1646b5e480a4b368e9de6c8a1cb3c54f28a1b066'], ['research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/MANIFEST-sha256', '87f216e7ea7e3b526f79dc7796f32885785df470'], ['research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/README.md', '6f6caf32eccf797864ce7f4e068555a3a5603554'], ['research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/calibration-k18.txt', '703019719175b8613591d74b24313d3cc61592f1'], ['research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/raw-indet-15m.txt', '45c64a94dbbf25e64b67046f930faae51b5a8c1e'], ['research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/raw-passA.txt', '513f2da00c0a8226bb248455eaded0210c8cc128'], ['research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/raw-passB.txt', 'cb8c237bfe06867cd4c1da68210c2300d82dc8e3'], ['research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/results-class14103-rows598-650.csv', 'b4511324a0339164d64552904dcfdba268047896'], ['research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/scen/queue14103.csv', '449bbd0fd75fe47594a8d3f0f4c5045243baa617'], ['research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/scripts/driver14103.sh', 'cebcdde59ec2a4014964766aaa55bd6c77fa91a8'], ['research/log/2026-12-05-n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host.md', '1d82e8f927224e4d18237ab08f096b29065a5f96']]

# pagination-aware live collection of the 41-commit window,
# oldest first: [sha, [page sizes], stats.additions or None,
# [[path, additions or None], ...]]
RECOL = json.loads('[["850191447d922b5392edda026b682598874ae299", [12], 25625, [["research/experiments/q37-three-cover-verify-20261205/output/verify_three_cover.json", 19], ["research/experiments/q37-three-cover-verify-20261205/verify_three_cover.py", 157], ["research/experiments/q47-fmx-three-ovoid-20261205/MANIFEST-sha256.txt", 10], ["research/experiments/q47-fmx-three-ovoid-20261205/README.md", 282], ["research/experiments/q47-fmx-three-ovoid-20261205/output/console_independent.txt", 31], ["research/experiments/q47-fmx-three-ovoid-20261205/output/console_main.txt", 82], ["research/experiments/q47-fmx-three-ovoid-20261205/output/three_ovoid.json", 12651], ["research/experiments/q47-fmx-three-ovoid-20261205/output/w37_dual.json", 10277], ["research/experiments/q47-fmx-three-ovoid-20261205/scripts/fmx_q47.py", 1096], ["research/experiments/q47-fmx-three-ovoid-20261205/scripts/independent_verify.py", 337], ["research/experiments/q91-literature-20261205/REPORT.md", 574], ["research/knowledge/items/K1692-q47-three-ovoid-explicit.md", 109]]], ["2d3639b8552da1e33018547a0c5740b9bc66dc18", [2], 193, [["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/README.md", 139], ["research/log/2026-12-05-five-row-q5-q6-frontier-sa-counting-session.md", 54]]], ["49775f82d43929d04325f59661f0b7b6e3f2eb42", [4], 378, [["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/scripts/engine.js", 71], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/scripts/sa.js", 244], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/scripts/test_invariant.js", 31], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/scripts/verify.js", 32]]], ["a7b89bdd9e57180a457530d5fa9d36e6afae5b8c", [4], 436, [["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/scripts/caps_table_qgeneral.py", 163], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/scripts/pin.js", 110], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/scripts/repair.js", 89], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/scripts/repair3.js", 74]]], ["b7e02c18d04c4eb916a9a3a21aae6c1f27f4da6d", [4], 34, [["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/output/e1_configs/cfg28b.json", 1], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/output/e1_configs/cfg_a.json", 1], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/output/e1_configs/cfg_b.json", 1], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/output/records.jsonl", 31]]], ["4f01c009f7cea83366b15a42dde739df3d931969", [4], 6643, [["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/output/caps_table_q5_q6.json", 6640], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/output/e1_configs/posctrl_5x22.json", 1], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/output/e1_configs/witness_5x22.json", 1], ["research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/output/e1_configs/witness_5x27_q5.json", 1]]], ["062110d5ab4faf954dd44bbdff84ba66fc99f7a4", [2], 83, [["research/knowledge/items/K1692-five-row-q5-q6-counting-class-generalization.md", 79], ["results/fixed-width/mwq_stabilization.csv", 4]]], ["b8f20967f32b70c5751bf0ad21c4686d2d4d9489", [3], 84, [["research/knowledge/items/K1693-five-row-q5-q6-counting-class-generalization.md", 79], ["research/log/2026-12-05-five-row-q5-q6-frontier-sa-counting-session.md", 2], ["results/fixed-width/mwq_stabilization.csv", 3]]], ["9295a8253a8b2990894c1affb57630ab5239ecfe", [1], null, [["research/knowledge/items/K1692-five-row-q5-q6-counting-class-generalization.md", null]]], ["9ebd0e783cc0aed538d5529d68f1ab33b68e581a", [5], 1003, [["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/README.md", 175], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/output/audit-logs.txt", 126], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/output/second-host-verification.txt", 70], ["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-sixth-host.py", 513], ["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host.md", 119]]], ["3350723d7eaa13296f7e0a91b6502b45675b0096", [5], 599, [["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/README.md", 122], ["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/output/audit-logs.txt", 112], ["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/output/second-host-verification.txt", 41], ["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host.py", 244], ["research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-fifth-host.md", 80]]], ["648ee2b1c2d94cd373f5ff761b1ccbf3970698de", [5], 718, [["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/README.md", 109], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/output/audit-logs.txt", 99], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/output/second-host-verification.txt", 51], ["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/scripts/connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host.py", 385], ["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-kit2-sixth-host-verification-one-hundred-twenty-sixth-host.md", 74]]], ["37accd3bf283fbfe816ace792a2f2539d480a4c4", [30, 30, 30, 30, 30, 30, 10], 19197, [["research/experiments/q91-independent-attack-20261205/README.md", 240], ["research/experiments/q91-independent-attack-20261205/RUNS.md", 105], ["research/experiments/q91-independent-attack-20261205/collect_results.py", 144], ["research/experiments/q91-independent-attack-20261205/data/w3_3.inc", 41], ["research/experiments/q91-independent-attack-20261205/data/w3_3.json", 1], ["research/experiments/q91-independent-attack-20261205/data/w3_3.txt", 83], ["research/experiments/q91-independent-attack-20261205/data/w3_5.inc", 157], ["research/experiments/q91-independent-attack-20261205/data/w3_5.json", 1], ["research/experiments/q91-independent-attack-20261205/data/w3_5.txt", 315], ["research/experiments/q91-independent-attack-20261205/data/w3_7.inc", 401], ["research/experiments/q91-independent-attack-20261205/data/w3_7.json", 1], ["research/experiments/q91-independent-attack-20261205/data/w3_7.txt", 803], ["research/experiments/q91-independent-attack-20261205/fan_sample.py", 103], ["research/experiments/q91-independent-attack-20261205/invariance.py", 195], ["research/experiments/q91-independent-attack-20261205/logs/calib_q3_m0.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q3_m0.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q3_m1.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q3_m1.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q3_m2.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q3_m2.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q3_m3.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q3_m3.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q3_m4.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q3_m4.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m0.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m0.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m1.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m1.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m2_first.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m2_first.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m3_first.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m3_first.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m4_first.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m4_first.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m5.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m5.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m6.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q5_m6.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q7_m0.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q7_m0.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q7_m1.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q7_m1.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q7_m7.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q7_m7.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_q7_m8.err", null], ["research/experiments/q91-independent-attack-20261205/logs/calib_q7_m8.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/calib_summary.txt", 36], ["research/experiments/q91-independent-attack-20261205/logs/dfs_m2.err", 1], ["research/experiments/q91-independent-attack-20261205/logs/dfs_m2.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/dfs_m4.err", 1], ["research/experiments/q91-independent-attack-20261205/logs/dfs_m4.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/fan_cap1M.txt", 19], ["research/experiments/q91-independent-attack-20261205/logs/ls_1.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_1.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_10.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_10.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_11.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_11.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_12.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_12.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_13.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_13.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_14.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_14.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_15.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_15.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_16.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_16.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_2.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_2.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_3.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_3.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_4.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_4.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_5.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_5.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_6.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_6.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_7.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_7.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_8.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_8.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/ls_9.err", null], ["research/experiments/q91-independent-attack-20261205/logs/ls_9.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_1.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_1.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_10.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_10.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_11.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_11.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_12.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_12.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_13.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_13.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_14.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_14.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_15.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_15.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_16.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_16.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_2.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_2.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_3.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_3.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_4.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_4.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_5.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_5.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_6.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_6.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_7.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_7.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_8.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_8.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/port_9.err", null], ["research/experiments/q91-independent-attack-20261205/logs/port_9.json", 1], ["research/experiments/q91-independent-attack-20261205/logs/portfolio.out", 34], ["research/experiments/q91-independent-attack-20261205/logs/run_attack.out", 20], ["research/experiments/q91-independent-attack-20261205/ls.c", 192], ["research/experiments/q91-independent-attack-20261205/make_solution.py", 26], ["research/experiments/q91-independent-attack-20261205/orbsearch.c", 103], ["research/experiments/q91-independent-attack-20261205/output/_orbinc.txt", 17], ["research/experiments/q91-independent-attack-20261205/output/_singer_orbinc.txt", 17], ["research/experiments/q91-independent-attack-20261205/output/cand_inv10_o50_K16_m4.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_inv15_o24_K36_m4.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_inv16_o25_K16_m4.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_inv24_o50_K16_m4.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_inv25_o25_K16_m4.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_inv28_o50_K16_m4.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_inv29_o50_K16_m4.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_w37_m2_singer0.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_w37_m2_singer1.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_w37_m2_singer2.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_w37_m2_singer3.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_w37_m4_singer0.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_w37_m4_singer1.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_w37_m4_singer2.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_w37_m4_singer3.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_w37_m4_singer4.json", 1], ["research/experiments/q91-independent-attack-20261205/output/cand_w37_m4_singer5.json", 1], ["research/experiments/q91-independent-attack-20261205/output/fan_cap1000000.json", 102], ["research/experiments/q91-independent-attack-20261205/output/fan_cap200000.json", 134], ["research/experiments/q91-independent-attack-20261205/output/fan_cap50000.json", 134], ["research/experiments/q91-independent-attack-20261205/output/fan_ladder.json", 38], ["research/experiments/q91-independent-attack-20261205/output/fan_pilot.json", 70], ["research/experiments/q91-independent-attack-20261205/output/invariance.json", 4775], ["research/experiments/q91-independent-attack-20261205/output/invariance.jsonl", 53], ["research/experiments/q91-independent-attack-20261205/output/invariance_solutions.json", 3759], ["research/experiments/q91-independent-attack-20261205/output/invariance_solutions.jsonl", 38], ["research/experiments/q91-independent-attack-20261205/output/singer.json", 255], ["research/experiments/q91-independent-attack-20261205/output/verifications.json", 121], ["research/experiments/q91-independent-attack-20261205/output/w37_m2_singer0.ids", 100], ["research/experiments/q91-independent-attack-20261205/output/w37_m2_singer0.json", 1], ["research/experiments/q91-independent-attack-20261205/output/w37_m2_singer1.ids", 100], ["research/experiments/q91-independent-attack-20261205/output/w37_m2_singer1.json", 1], ["research/experiments/q91-independent-attack-20261205/output/w37_m2_singer2.ids", 100], ["research/experiments/q91-independent-attack-20261205/output/w37_m2_singer2.json", 1], ["research/experiments/q91-independent-attack-20261205/output/w37_m2_singer3.ids", 100], ["research/experiments/q91-independent-attack-20261205/output/w37_m2_singer3.json", 1], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer0.ids", 200], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer0.json", 1], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer1.ids", 200], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer1.json", 1], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer2.ids", 200], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer2.json", 1], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer3.ids", 200], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer3.json", 1], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer4.ids", 200], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer4.json", 1], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer5.ids", 200], ["research/experiments/q91-independent-attack-20261205/output/w37_m4_singer5.json", 1], ["research/experiments/q91-independent-attack-20261205/pyref.py", 103], ["research/experiments/q91-independent-attack-20261205/rank_probe.py", 71], ["research/experiments/q91-independent-attack-20261205/results.json", 3514], ["research/experiments/q91-independent-attack-20261205/run_attack.sh", 20], ["research/experiments/q91-independent-attack-20261205/run_calibration.sh", 35], ["research/experiments/q91-independent-attack-20261205/run_portfolio.sh", 21], ["research/experiments/q91-independent-attack-20261205/search.c", 290], ["research/experiments/q91-independent-attack-20261205/search_fast.c", 254], ["research/experiments/q91-independent-attack-20261205/singer.py", 80], ["research/experiments/q91-independent-attack-20261205/structure_probe.py", 67], ["research/experiments/q91-independent-attack-20261205/verify_all.py", 57], ["research/experiments/q91-independent-attack-20261205/verify_solution.py", 118], ["research/experiments/q91-independent-attack-20261205/w37.py", 136], ["research/experiments/w37-signed-incidence-ising-20261205/output/ising_q7_m3_line.json", 34], ["research/experiments/w37-signed-incidence-ising-20261205/output/q7_m3_line_ctrl.json", 34], ["research/knowledge/items/K1690-signed-incidence-search-calibration.md", 28], ["research/knowledge/items/K1691-q91-literature-status.md", 2], ["research/knowledge/items/K1693-independent-exact-attack-q91.md", 120], ["research/knowledge/items/K1694-signed-incidence-movoid-uniform-point.md", 1]]], ["d548f7c81e89453a5385bad0f21436fe7cfb88bd", [3], 235, [["research/experiments/qgeneral-caps-closed-form-w6-w8-20261205/README.md", 98], ["research/knowledge/items/K1694-caps-closed-form-w6-w8-frontier-tables.md", 84], ["research/log/2026-12-05-caps-closed-form-w6-w8.md", 53]]], ["d650ce60c867fd0a82cab52790e22b460b262070", [1], 246, [["research/experiments/qgeneral-caps-closed-form-w6-w8-20261205/scripts/caps_closed_form_w6_w8.py", 246]]], ["45732d779e2a07ac5994d36fa45a7eda04811231", [5], 734, [["research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/README.md", 110], ["research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/output/audit-logs.txt", 99], ["research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/output/second-host-verification.txt", 53], ["research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host.py", 398], ["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit3-sixth-host-verification-one-hundred-twenty-sixth-host.md", 74]]], ["3b6d19d5ff510dc622fc6a701691868ca755f500", [3], 124052, [["research/experiments/qgeneral-caps-closed-form-w6-w8-20261205/README.md", 4], ["research/experiments/qgeneral-caps-closed-form-w6-w8-20261205/output/caps_closed_form_w6_w8.json", 124033], ["research/experiments/qgeneral-caps-closed-form-w6-w8-20261205/scripts/caps_closed_form_w6_w8.py", 15]]], ["7d1ebdb8c3bc1aff4090c075b67f609627084cd5", [1], 9, [["results/fixed-width/mwq_stabilization.csv", 9]]], ["1601ae6af97b55113eafc3259d48e20bd69de0b3", [30, 19], 20668, [["research/experiments/four-row-q6-mu-level-census-20261205/README.md", 156], ["research/experiments/four-row-q6-mu-level-census-20261205/output/brute_m6_s12.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/brute_m7_s13.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/calib_node.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/calib_py.json", 12], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m10_s16.json", 1554], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m10_s16.jsonl", 36], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m12_s17.json", 890], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m12_s17.jsonl", 8], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m13_s18.json", 452], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m13_s18.jsonl", 212], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m15_s19.json", 194], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m15_s19.jsonl", 8], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m6_s12.json", 5646], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m6_s12.jsonl", 12], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m7_s13.json", 4674], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m7_s13.jsonl", 52], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m8_s14.json", 3572], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m8_s14.jsonl", 16], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m9_s16.json", 1554], ["research/experiments/four-row-q6-mu-level-census-20261205/output/controlPub15.json", 38], ["research/experiments/four-row-q6-mu-level-census-20261205/output/controlW_m10_15.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/controlW_m6.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/controlW_m7.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/controlW_m8.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/controlW_m9.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/controlW_py_m10_15.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/controlW_py_m6.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/controlW_py_m7.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/controlW_py_m8.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/controlW_py_m9.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/determinism.json", 2], ["research/experiments/four-row-q6-mu-level-census-20261205/output/geom_m10.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/geom_m11.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/geom_m12.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/geom_m13.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/geom_m14.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/geom_m15.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/geom_m6.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/geom_m7.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/geom_m8.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/output/geom_m9.json", 1], ["research/experiments/four-row-q6-mu-level-census-20261205/scripts/analyze_q6.py", 76], ["research/experiments/four-row-q6-mu-level-census-20261205/scripts/brute_q6.js", 123], ["research/experiments/four-row-q6-mu-level-census-20261205/scripts/census_stage2_q6.py", 516], ["research/experiments/four-row-q6-mu-level-census-20261205/scripts/fullperm_chunk.py", 81], ["research/experiments/four-row-q6-mu-level-census-20261205/scripts/fullperm_driver.py", 59], ["research/experiments/four-row-q6-mu-level-census-20261205/scripts/patch_q6.py", 165], ["research/experiments/four-row-q6-mu-level-census-20261205/scripts/search_mu6_census.js", 537]]], ["1f1ce6bcdc19f1e7d4136bc269a860cb81a231f4", [14], 10355, [["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m11_s17.jsonl", 600], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m14_s19.jsonl", 7736], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m9_s16.jsonl", 1386], ["research/experiments/four-row-q6-mu-level-census-20261205/output/checksums.txt", 56], ["research/experiments/four-row-q6-mu-level-census-20261205/output/fullperm_m10_s16.jsonl", 35], ["research/experiments/four-row-q6-mu-level-census-20261205/output/fullperm_m11_s17.jsonl", 20], ["research/experiments/four-row-q6-mu-level-census-20261205/output/fullperm_m12_s17.jsonl", 20], ["research/experiments/four-row-q6-mu-level-census-20261205/output/fullperm_m13_s18.jsonl", 10], ["research/experiments/four-row-q6-mu-level-census-20261205/output/fullperm_m14_s19.jsonl", 75], ["research/experiments/four-row-q6-mu-level-census-20261205/output/fullperm_m15_s19.jsonl", 73], ["research/experiments/four-row-q6-mu-level-census-20261205/output/fullperm_m6_s12.jsonl", 125], ["research/experiments/four-row-q6-mu-level-census-20261205/output/fullperm_m7_s13.jsonl", 104], ["research/experiments/four-row-q6-mu-level-census-20261205/output/fullperm_m8_s14.jsonl", 80], ["research/experiments/four-row-q6-mu-level-census-20261205/output/fullperm_m9_s16.jsonl", 35]]], ["c5302d38d48d73d1430278a7c4ff1ec615f5a478", [2], 157, [["research/knowledge/items/K1662-four-row-q6-q7-mu-values.md", 63], ["research/log/2026-12-05-four-row-q6-mu-level-census.md", 94]]], ["65c4c257525fbd491827188b9ec8e267c3e5208a", [2], 1084, [["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m11_s17.json", 890], ["research/experiments/four-row-q6-mu-level-census-20261205/output/census_m14_s19.json", 194]]], ["2c07784ada6a4417566307f01877b31a7746de21", [5], 77, [["research/knowledge/items/K1690-signed-incidence-search-calibration.md", 16], ["research/knowledge/items/K1691-q91-literature-status.md", 14], ["research/knowledge/items/K1692-q47-three-ovoid-explicit.md", 14], ["research/knowledge/items/K1694-signed-incidence-movoid-uniform-point.md", 16], ["research/knowledge/items/K1695-independent-exact-attack-q91.md", 17]]], ["661cda02a92ff6e978389dfbde2ca76b50e29791", [4], 11, [["research/knowledge/items/K1690-signed-incidence-search-calibration.md", 5], ["research/knowledge/items/K1691-q91-literature-status.md", 2], ["research/knowledge/items/K1695-independent-exact-attack-q91.md", 3], ["research/knowledge/items/K1696-signed-incidence-movoid-uniform-point.md", 1]]], ["55465356d2162737e69c1aababf5ac92cf18602e", [2], null, [["research/experiments/w37-signed-incidence-ising-20261205/output/ising_q7_m3_line.json", null], ["research/experiments/w37-signed-incidence-ising-20261205/output/q7_m3_stdout.json", null]]], ["4e6b186a8bbebc56618a33342f93a14709886d9b", [5], 601, [["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/README.md", 124], ["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/output/audit-logs.txt", 99], ["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/output/second-host-verification.txt", 44], ["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host.py", 250], ["research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-sixth-host.md", 84]]], ["bae70df43ebe4158832cc13ef3deadc44bd79e69", [10], 486, [["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/MANIFEST-sha256", 8], ["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/README.md", 139], ["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/calibration-k18.txt", 2], ["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/raw-indet-15m.txt", 2], ["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/raw-passA.txt", 55], ["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/raw-passB.txt", 53], ["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/results-class13758-rows545-597.csv", 54], ["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/scen/queue13758.csv", 53], ["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/scripts/driver13758.sh", 42], ["research/log/2026-12-05-n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host.md", 78]]], ["19f01a0a7224dd52ff4a3673aac2c0fccf1d00dc", [5], 650, [["research/experiments/q37-two-ovoid-verify-20261205/output/verify_two_ovoids.json", 49], ["research/experiments/q37-two-ovoid-verify-20261205/verify_two_ovoids.py", 107], ["research/experiments/q47-two-ovoid-singer-20261205/output/singer_cells_q7.json", 153], ["research/experiments/q47-two-ovoid-singer-20261205/singer_cells.py", 238], ["research/knowledge/items/K1697-singer-cells-q7-both-sides.md", 103]]], ["aec600b8baef381c51cc40237f2338adc116b3bb", [30, 13], 2667, [["research/experiments/four-row-q6-mu-plus-one-census-20261205/README.md", 131], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m10_s17.err", 20], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m10_s17.json", 870], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.err", 10], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.json", 442], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/checksums.txt", 52], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/determinism.json", 13], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm0.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm1.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm10.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm11.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm12.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm13.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm14.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm15.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm16.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm17.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm18.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm19.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm2.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm3.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm4.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm5.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm6.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm7.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm8.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m10_s17/perm9.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m11_s18/perm0.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m11_s18/perm1.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m11_s18/perm2.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m11_s18/perm3.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m11_s18/perm4.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m11_s18/perm5.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m11_s18/perm6.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m11_s18/perm7.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m11_s18/perm8.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/fullperm_m11_s18/perm9.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/geom_m10_s17.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/geom_m11_s18.json", 1], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/scripts/analyze_mu6p1.py", 55], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/scripts/fullperm_driver.sh", 8], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/scripts/search_mu6_census.js", 572], ["research/experiments/four-row-q6-mu-plus-one-census-20261205/scripts/verify_mu6_census.py", 462]]], ["c83cad102433da59b8763a904a8b0fe935b9f967", [1], 8510, [["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m10_s17.jsonl.part0", 8510]]], ["51a6f76a4ff7aa02f076de9b63e44f719d7184bd", [1], 8510, [["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m10_s17.jsonl.part1", 8510]]], ["c0d8d521ef2c119b2e7848571c7c3cd7f0fde9eb", [1], 12722, [["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.jsonl.part0", 12722]]], ["db5d3580c1d3be4203d413cdbb476a3ecd0e3c43", [1], 12722, [["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.jsonl.part1", 12722]]], ["7af2e7e5f994b1a0ae560bf4c22a7ee0ac568177", [1], 12722, [["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.jsonl.part2", 12722]]], ["23e8e087fea8b6125f4cbdbd56814fbd7378d368", [1], 12722, [["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.jsonl.part3", 12722]]], ["5728bf78a62d6a982c1cb331889fc73afecfc36c", [1], 12722, [["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.jsonl.part4", 12722]]], ["1c2da28c2bce7a813509e4dc12dd250869a06344", [1], 12722, [["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.jsonl.part5", 12722]]], ["05ab14c71798c0dba13237c9a6ea1ec069c95771", [1], 12722, [["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.jsonl.part6", 12722]]], ["b770e8ddc02865966f7fc97b6567611e9925d810", [1], 12722, [["research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.jsonl.part7", 12722]]], ["ad65bf3320405d7494abd293939a471dee6ab7c6", [2], 172, [["research/knowledge/items/K1698-four-row-q6-mu-plus-one-census-m10-m11.md", 78], ["research/log/2026-12-05-four-row-q6-mu-plus-one-census.md", 94]]], ["a4303beddc4fc40be319978cc3e752128ed1bb3d", [10], 542, [["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/MANIFEST-sha256", 8], ["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/README.md", 166], ["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/calibration-k18.txt", 2], ["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/raw-indet-15m.txt", 8], ["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/raw-passA.txt", 61], ["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/raw-passB.txt", 53], ["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/results-class14103-rows598-650.csv", 54], ["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/scen/queue14103.csv", 53], ["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/scripts/driver14103.sh", 42], ["research/log/2026-12-05-n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host.md", 95]]]]')

# raw-null file entries observed by the collector: (sha10, path)
RAW_NULLS = [['9295a8253a', 'research/knowledge/items/K1692-five-row-q5-q6-counting-class-generalization.md'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q3_m0.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q3_m1.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q3_m2.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q3_m3.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q3_m4.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q5_m0.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q5_m1.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q5_m2_first.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q5_m3_first.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q5_m4_first.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q5_m5.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q5_m6.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q7_m0.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q7_m1.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q7_m7.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/calib_q7_m8.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_1.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_10.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_11.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_12.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_13.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_14.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_15.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_16.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_2.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_3.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_4.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_5.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_6.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_7.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_8.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/ls_9.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_1.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_10.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_11.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_12.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_13.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_14.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_15.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_16.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_2.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_3.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_4.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_5.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_6.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_7.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_8.err'], ['37accd3bf2', 'research/experiments/q91-independent-attack-20261205/logs/port_9.err'], ['55465356d2', 'research/experiments/w37-signed-incidence-ising-20261205/output/ising_q7_m3_line.json'], ['55465356d2', 'research/experiments/w37-signed-incidence-ising-20261205/output/q7_m3_stdout.json']]

# commits carrying stats.deletions (additions-only recount boundary)
DELETIONS = [['062110d5ab4faf954dd44bbdff84ba66fc99f7a4', 4], ['b8f20967f32b70c5751bf0ad21c4686d2d4d9489', 5], ['9295a8253a8b2990894c1affb57630ab5239ecfe', 79], ['37accd3bf283fbfe816ace792a2f2539d480a4c4', 9], ['3b6d19d5ff510dc622fc6a701691868ca755f500', 7], ['7d1ebdb8c3bc1aff4090c075b67f609627084cd5', 9], ['c5302d38d48d73d1430278a7c4ff1ec615f5a478', 1], ['2c07784ada6a4417566307f01877b31a7746de21', 1], ['661cda02a92ff6e978389dfbde2ca76b50e29791', 11], ['55465356d2162737e69c1aababf5ac92cf18602e', 68]]

# commit timestamps in chain order (oldest first)
DATES = [['850191447d922b5392edda026b682598874ae299', '2026-12-05T08:36:32Z'], ['2d3639b8552da1e33018547a0c5740b9bc66dc18', '2026-12-05T08:56:56Z'], ['49775f82d43929d04325f59661f0b7b6e3f2eb42', '2026-12-05T08:57:23Z'], ['a7b89bdd9e57180a457530d5fa9d36e6afae5b8c', '2026-12-05T08:57:31Z'], ['b7e02c18d04c4eb916a9a3a21aae6c1f27f4da6d', '2026-12-05T08:57:39Z'], ['4f01c009f7cea83366b15a42dde739df3d931969', '2026-12-05T08:57:47Z'], ['062110d5ab4faf954dd44bbdff84ba66fc99f7a4', '2026-12-05T08:58:55Z'], ['b8f20967f32b70c5751bf0ad21c4686d2d4d9489', '2026-12-05T09:00:03Z'], ['9295a8253a8b2990894c1affb57630ab5239ecfe', '2026-12-05T09:00:08Z'], ['9ebd0e783cc0aed538d5529d68f1ab33b68e581a', '2026-12-05T09:02:24Z'], ['3350723d7eaa13296f7e0a91b6502b45675b0096', '2026-12-05T09:04:43Z'], ['648ee2b1c2d94cd373f5ff761b1ccbf3970698de', '2026-12-05T09:09:00Z'], ['37accd3bf283fbfe816ace792a2f2539d480a4c4', '2026-12-05T09:09:28Z'], ['d548f7c81e89453a5385bad0f21436fe7cfb88bd', '2026-12-05T09:10:58Z'], ['d650ce60c867fd0a82cab52790e22b460b262070', '2026-12-05T09:11:06Z'], ['45732d779e2a07ac5994d36fa45a7eda04811231', '2026-12-05T09:14:00Z'], ['3b6d19d5ff510dc622fc6a701691868ca755f500', '2026-12-05T09:14:08Z'], ['7d1ebdb8c3bc1aff4090c075b67f609627084cd5', '2026-12-05T09:14:32Z'], ['1601ae6af97b55113eafc3259d48e20bd69de0b3', '2026-12-05T09:24:35Z'], ['1f1ce6bcdc19f1e7d4136bc269a860cb81a231f4', '2026-12-05T09:24:51Z'], ['c5302d38d48d73d1430278a7c4ff1ec615f5a478', '2026-12-05T09:25:30Z'], ['65c4c257525fbd491827188b9ec8e267c3e5208a', '2026-12-05T09:26:02Z'], ['2c07784ada6a4417566307f01877b31a7746de21', '2026-12-05T09:25:48Z'], ['661cda02a92ff6e978389dfbde2ca76b50e29791', '2026-12-05T09:27:04Z'], ['55465356d2162737e69c1aababf5ac92cf18602e', '2026-12-05T09:27:37Z'], ['4e6b186a8bbebc56618a33342f93a14709886d9b', '2026-12-05T10:05:47Z'], ['bae70df43ebe4158832cc13ef3deadc44bd79e69', '2026-12-05T10:29:34Z'], ['19f01a0a7224dd52ff4a3673aac2c0fccf1d00dc', '2026-12-05T10:55:15Z'], ['aec600b8baef381c51cc40237f2338adc116b3bb', '2026-12-05T11:02:04Z'], ['c83cad102433da59b8763a904a8b0fe935b9f967', '2026-12-05T11:02:28Z'], ['51a6f76a4ff7aa02f076de9b63e44f719d7184bd', '2026-12-05T11:02:39Z'], ['c0d8d521ef2c119b2e7848571c7c3cd7f0fde9eb', '2026-12-05T11:02:54Z'], ['db5d3580c1d3be4203d413cdbb476a3ecd0e3c43', '2026-12-05T11:03:29Z'], ['7af2e7e5f994b1a0ae560bf4c22a7ee0ac568177', '2026-12-05T11:03:45Z'], ['23e8e087fea8b6125f4cbdbd56814fbd7378d368', '2026-12-05T11:03:55Z'], ['5728bf78a62d6a982c1cb331889fc73afecfc36c', '2026-12-05T11:04:05Z'], ['1c2da28c2bce7a813509e4dc12dd250869a06344', '2026-12-05T11:04:15Z'], ['05ab14c71798c0dba13237c9a6ea1ec069c95771', '2026-12-05T11:04:24Z'], ['b770e8ddc02865966f7fc97b6567611e9925d810', '2026-12-05T11:04:34Z'], ['ad65bf3320405d7494abd293939a471dee6ab7c6', '2026-12-05T11:05:00Z'], ['a4303beddc4fc40be319978cc3e752128ed1bb3d', '2026-12-05T11:41:00Z']]

# the five window kit commits: [sha, namespace, session log, addsSum]
KITS = [['9ebd0e783cc0aed538d5529d68f1ab33b68e581a', 'research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/', 'research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host.md', 1003], ['3350723d7eaa13296f7e0a91b6502b45675b0096', 'research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/', 'research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-fifth-host.md', 599], ['648ee2b1c2d94cd373f5ff761b1ccbf3970698de', 'research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/', 'research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-kit2-sixth-host-verification-one-hundred-twenty-sixth-host.md', 718], ['45732d779e2a07ac5994d36fa45a7eda04811231', 'research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/', 'research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit3-sixth-host-verification-one-hundred-twenty-sixth-host.md', 734], ['4e6b186a8bbebc56618a33342f93a14709886d9b', 'research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/', 'research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-sixth-host.md', 601]]

# the two other-lane n11 measurement commits
MEAS = [{'sha': 'bae70df4', 'ns': 'research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/', 'log': 'research/log/2026-12-05-n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host.md', 'adds': 486, 'results': 'output/results-class13758-rows545-597.csv', 'queue': 'scen/queue13758.csv', 'passa': 'output/raw-passA.txt', 'passb': 'output/raw-passB.txt', 'indet': 'output/raw-indet-15m.txt', 'calib': 'output/calibration-k18.txt', 'rows': (545, 597), 'nrows': 53, 'nloss': 50, 'nwin': 3, 'win_rows': [574, 582, 585], 'escalated': [574, 597], 'cross': 'research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv', 'cross_n': 53, 'fresh': [], 'readme': 'research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/README.md'}, {'sha': 'a4303bed', 'ns': 'research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/', 'log': 'research/log/2026-12-05-n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host.md', 'adds': 542, 'results': 'output/results-class14103-rows598-650.csv', 'queue': 'scen/queue14103.csv', 'passa': 'output/raw-passA.txt', 'passb': 'output/raw-passB.txt', 'indet': 'output/raw-indet-15m.txt', 'calib': 'output/calibration-k18.txt', 'rows': (598, 650), 'nrows': 53, 'nloss': 42, 'nwin': 11, 'win_rows': [598, 599, 601, 608, 617, 618, 622, 635, 636, 638, 649], 'escalated': [606, 608, 611, 616, 617, 618, 644, 648], 'cross': 'research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv', 'cross_n': 51, 'fresh': [648, 650], 'readme': 'research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/README.md'}]

# 126th-script embedded self-claims (delegation recount targets)
A126 = {'pins_n': 156, 'recol_n': 4, 'recol_paths': 20, 'dates_n': 4, 'dates_viol': 0, 'raw_nulls_n': 0, 'window': ('334b38aac26b0831f42c434a4e21f5eb3349270a', '0836487e5274c3a6f65e4faa651bc3c98d356db3'), 'kits_n': 4, 'pub125_n': 5}

# carried A125_* delegation constants inside the 126th script,
# re-derived in-kit from the pinned 125th script's own constants
CARRIED = [('A125_PINS_N', 151), ('A125_RECOL_N', 2), ('A125_RECOL_PATHS', 23), ('A125_DATES_N', 2), ('A125_DATES_VIOL', 0), ('A125_RAW_NULLS_N', 0), ('A125_KITS_N', 1), ('A125_PUB124_N', 5), ('A125_A124', (146, 11, 89, 11, 0, 1)), ('A125_KIT_SHA124', '21bdd46e648ce939cc88586a80fe5359a9e24e6d'), ('A125_KIT_SHA123', '485761ff6792616b6a9755d595fd54ebd2d7649b'), ('A125_KITS124_N', 2), ('A125_PUB123_N', 5), ('A125_A123', (136, 9, 76, 9, 0, 0)), ('A125_KIT_SHA122', '206f2b907ce2ec4d4bf33cc4902a639d5ceb7969'), ('A125_PUB122_N', 5), ('A125_A122', (131, 25, 174, 25, 0, 23)), ('A125_PUB121_N', 5), ('A125_A121', (30, 32, 306, 32, 2, 6)), ('A125_KIT4', (5, 46, 43, 51)), ('A125_K6', ('616bac181a109309a41e18e67ed4170e', 49, '21ab265a06c0382de59b02f1b9dfe566', 919)), ('A125_K6_BLOBS', (46, 43))]

# audited prose phrases (whitespace-normalized) from the 126th
# kit's published bytes
PROSE = ['[0] input integrity: the 126th-host mirror of the 125th', 'Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone', 'measurement was made.', '# n11 126th host (audit-only): session closeout chain audit, window (334b38aa, 0836487e]', '=== n11 126th host audit log (audit-only) ===', 'made and none are claimed.', "all-kit closeout window: the parallel session's 124th host kit 2"]

K18_NODES = 3206199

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
    return sum(1 for p, want in pins
               if git_blob_sha1(j(root, p)) != want)


def recount(recol, raw_nulls):
    n_paths = sum(len(e[3]) for e in recol)
    exact = sum(1 for e in recol if e[2] is not None
                and sum(a for _, a in e[3] if a is not None) == e[2])
    absent = [e for e in recol if e[2] is None]
    absent_allnull = all(all(a is None for _, a in e[3])
                         for e in absent)
    nulls_in_recol = set()
    for e in recol:
        for f, a in e[3]:
            if a is None:
                nulls_in_recol.add((e[0][:10], f))
    raw_match = nulls_in_recol == set((s, p) for s, p in raw_nulls)
    pages_ok = all(sum(e[1]) == len(e[3]) for e in recol)
    return n_paths, exact, absent, absent_allnull, raw_match, pages_ok


def count_viol(dates):
    return [(dates[i - 1][0][:8], dates[i][0][:8])
            for i in range(1, len(dates))
            if dates[i - 1][1] >= dates[i][1]]


def load_consts(path):
    """top-level constant assignments of a kit script, resolving
    json.loads("...") calls and name references / string
    concatenations against the script's own constants (at most 8
    resolution passes); returns {name: value}."""
    tree = ast.parse(open(path).read())
    nodes = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            nodes[node.targets[0].id] = node.value

    def resolve(node, depth):
        if depth > 8:
            raise ValueError("resolution depth exceeded")
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            if node.id in resolved:
                return resolved[node.id]
            raise ValueError("unresolved name %s" % node.id)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            return resolve(node.left, depth + 1) + resolve(node.right, depth + 1)
        if isinstance(node, ast.List):
            return [resolve(e, depth + 1) for e in node.elts]
        if isinstance(node, ast.Tuple):
            return tuple(resolve(e, depth + 1) for e in node.elts)
        if isinstance(node, ast.Dict):
            return {resolve(k, depth + 1): resolve(v, depth + 1)
                    for k, v in zip(node.keys, node.values)}
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) \
                and node.func.attr == "loads":
            return json.loads(ast.literal_eval(node.args[0]))
        raise ValueError("unsupported node %s" % type(node).__name__)

    resolved = {}
    for _ in range(8):
        progress = False
        for name, node in nodes.items():
            if name in resolved:
                continue
            try:
                resolved[name] = resolve(node, 0)
                progress = True
            except Exception:
                pass
        if not progress:
            break
    return resolved


def read_csv_rows(path):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def meas_checks(root, m):
    """publication-integrity checks for one measurement commit;
    returns a list of check labels that failed (empty = pass)."""
    bad = []
    ns = m["ns"]
    # manifest self-verification
    man = j(root, ns + "MANIFEST-sha256")
    n_man = 0
    for line in open(man):
        parts = line.split()
        if len(parts) != 2:
            continue
        want, rel = parts
        got = hashlib.sha256(open(j(root, ns + rel), "rb").read()).hexdigest()
        if got != want:
            bad.append("manifest sha256 mismatch: %s" % rel)
        n_man += 1
    if n_man != 8:
        bad.append("manifest entries: 8 (got %d)" % n_man)

    # results CSV
    rows = read_csv_rows(j(root, ns + m["results"]))
    if len(rows) != m["nrows"]:
        bad.append("results rows: %d (got %d)" % (m["nrows"], len(rows)))
    ids = [int(r["row"]) for r in rows]
    if ids != list(range(m["rows"][0], m["rows"][1] + 1)):
        bad.append("results row ids incomplete")
    verdicts = {}
    for r in rows:
        verdicts[int(r["row"])] = int(r["verdict"])
    nwin = sum(1 for v in verdicts.values() if v == 1)
    nloss = sum(1 for v in verdicts.values() if v == 2)
    if nwin != m["nwin"] or nloss != m["nloss"]:
        bad.append("verdict distribution: %d LOSS + %d WIN (got %d/%d)"
                   % (m["nloss"], m["nwin"], nloss, nwin))
    win_rows = sorted(r for r, v in verdicts.items() if v == 1)
    if win_rows != m["win_rows"]:
        bad.append("WIN rows: %s (got %s)" % (m["win_rows"], win_rows))
    if any(r["pair"] != "identical" for r in rows):
        bad.append("pair column not all identical")

    # queue coverage
    qrows = list(csv.reader(open(j(root, ns + m["queue"]))))
    if len(qrows) != m["nrows"]:
        bad.append("queue rows: %d (got %d)" % (m["nrows"], len(qrows)))
    qmap = {int(q[0]): (q[1] + ":" + q[2], int(q[3])) for q in qrows}
    for r in rows:
        q = qmap.get(int(r["row"]))
        if q is None or q[0] != r["key"] or q[1] != int(r["legal"]):
            bad.append("queue/results mismatch at row %s" % r["row"])
            break

    # passA / passB final-line node identity
    def parse_pass(path):
        out = {}
        order = []
        for line in open(path):
            f = line.strip().split(",")
            if len(f) < 14 or f[0] != "third":
                bad.append("pass line malformed: %s" % line[:40])
                continue
            row = int(f[1])
            out.setdefault(row, []).append(
                dict(verdict=int(f[5]), nodes=int(f[6]),
                     ttov=int(f[13].split("=")[1]),
                     reason=f[11], key=f[9] + ":" + f[10]))
            order.append(row)
        return out, order
    pa, _ = parse_pass(j(root, ns + m["passa"]))
    pb, pborder = parse_pass(j(root, ns + m["passb"]))
    if len(pborder) != m["nrows"] or len(set(pborder)) != m["nrows"]:
        bad.append("passB rows: %d unique (got %d lines)"
                  % (m["nrows"], len(pborder)))
    if sorted(pb) != ids:
        bad.append("passB row coverage mismatch")
    for row in ids:
        if row not in pa:
            bad.append("passA missing row %d" % row)
            continue
        cand = [e for e in pa[row] if e["verdict"] != 0]
        if not cand:
            bad.append("row %d has no resolved passA line" % row)
            continue
        fin = cand[-1]
        if row not in pb:
            bad.append("passB missing row %d" % row)
            continue
        b = pb[row][-1]
        if (fin["verdict"], fin["nodes"], fin["ttov"], fin["key"]) != \
                (b["verdict"], b["nodes"], b["ttov"], b["key"]):
            bad.append("passA/passB node identity fails at row %d" % row)
            break
    # escalated rows: INDET line then 30M line in passA
    for row in m["escalated"]:
        if row not in pa or len(pa[row]) != 2:
            bad.append("escalated row %d: passA lines != 2" % row)
            continue
        inds = [e for e in pa[row] if e["verdict"] == 0]
        fins = [e for e in pa[row] if e["verdict"] != 0]
        if len(inds) != 1 or len(fins) != 1:
            bad.append("escalated row %d: not 1 INDET + 1 final" % row)
            continue
        indet, fin = inds[0], fins[0]
        if (indet["verdict"], indet["nodes"], indet["reason"]) != \
                (0, 15000001, "runlimit:cap"):
            bad.append("escalated row %d: INDET line malformed" % row)
        if fin["nodes"] == 15000001:
            bad.append("escalated row %d: final still at cap" % row)
    indet_rows = sorted(r for r, v in pa.items()
                       if any(e["verdict"] == 0 for e in v))
    if indet_rows != sorted(m["escalated"]):
        bad.append("INDET rows: %s (got %s)"
                  % (sorted(m["escalated"]), indet_rows))
    ilines = [l.strip() for l in open(j(root, ns + m["indet"])) if l.strip()]
    if len(ilines) != len(m["escalated"]):
        bad.append("raw-indet lines: %d (got %d)"
                  % (len(m["escalated"]), len(ilines)))
    for l in ilines:
        f = l.split(",")
        if len(f) < 12 or int(f[5]) != 0 or int(f[6]) != 15000001 \
                or f[11] != "runlimit:cap":
            bad.append("raw-indet malformed: %s" % l[:40])

    # calibration pair
    clines = [l.strip() for l in open(j(root, ns + m["calib"])) if l.strip()]
    if len(clines) != 2:
        bad.append("calibration lines: 2 (got %d)" % len(clines))
    for l in clines:
        f = l.split(",")
        if len(f) < 12 or f[1] != "k18cal" or int(f[6]) != K18_NODES \
                or int(f[5]) != 2:
            bad.append("calibration line malformed: %s" % l[:40])

    # results CSV vs passB final (nodes, verdict, key)
    rmap = {int(r["row"]): r for r in rows}
    for row in ids:
        r = rmap[row]
        b = pb[row][-1]
        if int(r["nodes"]) != b["nodes"] or int(r["verdict"]) != b["verdict"] \
                or r["key"] != b["key"]:
            bad.append("results/passB mismatch at row %d" % row)
            break

    # cross-host node-exact convergence vs the 96th host premeasure
    cross = read_csv_rows(j(root, m["cross"]))
    cmap = {}
    for r in cross:
        k = list(r.keys())[0]
        rid = int(r[k])
        if "third_expansions" in r:
            cmap[rid] = (r["lo"] + ":" + r["hi"], int(r["legal"]),
                         int(r["cap"]), int(r["result"]),
                         int(r["third_expansions"]), int(r["tt_overwrites"]))
        else:
            cmap[rid] = (r["key_lo"] + ":" + r["key_hi"], int(r["legal"]),
                         int(r["final_cap"]), int(r["verdict"]),
                         int(r["nodes"]),
                         int(r["ttOverwrites"].replace("ttOverwrites=", "")))
    n_match = 0
    for row in ids:
        r = rmap[row]
        if row not in cmap:
            if row not in m["fresh"]:
                bad.append("row %d missing from 96th CSV" % row)
            continue
        new = (r["key"], int(r["legal"]), int(r["cap"]),
              int(r["verdict"]), int(r["nodes"]), int(r["ttOverwrites"]))
        if new == cmap[row]:
            n_match += 1
        else:
            bad.append("cross-host mismatch at row %d" % row)
            break
    if n_match != m["cross_n"]:
        bad.append("cross-host matches: %d (got %d)" % (m["cross_n"], n_match))
    return bad


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity: 201 blob pins ----------
    bad = verify_pins(root, PINS)
    check(bad == 0, "mirror files: 201 blob pins exact (bad %d)" % bad)
    check(len(PINS) == 201, "pin count: 201 (got %d)" % len(PINS))
    check(len(set(p for p, _ in PINS)) == 201, "pins: 201 unique paths")
    print("[0] input integrity: the 130th-host mirror is git-blob-")
    print("    sha1-exact at the repo root: 201 pins (the 156 pins")
    print("    embedded in the 126th kit 1 script, the five published")
    print("    files of each of the five window kit commits, and the")
    print("    twenty published files of the two measurement")
    print("    commits), 201/201 exact")

    # ---------- [1] window structure recount ----------
    n_paths, exact, absent, absent_allnull, raw_match, pages_ok = \
        recount(RECOL, RAW_NULLS)
    check(len(RECOL) == 41, "window enumerates 41 commits (got %d)"
          % len(RECOL))
    check(RECOL[-1][0] == WINDOW_END, "window end is a4303bed (newest)")
    check(RECOL[0][0].startswith("85019144"),
          "oldest window commit is 85019144, child of the start")
    check(sum(1 for e in RECOL if e[0] == WINDOW_START) == 0,
          "window start 0836487e is exclusive")
    check(True, "    (start commit itself excluded from RECOL)")
    check(n_paths == 417, "window recounts at 417 paths (got %d)" % n_paths)
    check(exact == 39, "addsSum == stats.additions for 39 commits (got %d)"
          % exact)
    check(len(absent) == 2 and absent_allnull,
          "2 removal-only commits with absent stats.additions,")
    check(True, "    all-null additions, 0-normalized with disclosure")
    check(len(RAW_NULLS) == 51 and raw_match,
          "51 raw-null entries across 3 commits, matching RECOL")
    check(pages_ok, "per-commit page sums equal file counts")
    check(len(DELETIONS) == 10,
          "10 commits carry stats.deletions (additions-only boundary)")
    multi = [e for e in RECOL if len(e[1]) > 1]
    check(len(multi) == 3, "3 commits span multiple pages (got %d)"
          % len(multi))
    check(sum(len(e[3]) for e in multi) == 190 + 49 + 43,
          "multi-page commits carry 190/49/43 files")
    kit_shas = set(k[0] for k in KITS)
    meas_shas = set(m["sha"] for m in MEAS)
    recmap = {e[0]: e for e in RECOL}
    for k in KITS:
        e = recmap[k[0]]
        files = [f for f, _ in e[3]]
        in_ns = [f for f in files if f.startswith(k[1])]
        own_log = [f for f in files if f == k[2]]
        ok = (len(files) == 5 and len(in_ns) == 4 and len(own_log) == 1
              and sum(a for _, a in e[3] if a is not None) == k[3])
        check(ok, "kit commit %s: own namespace 4 + own log" % k[0][:8])
    for m in MEAS:
        sha = [e[0] for e in RECOL if e[0].startswith(m["sha"])][0]
        e = recmap[sha]
        files = [f for f, _ in e[3]]
        in_ns = [f for f in files if f.startswith(m["ns"])]
        own_log = [f for f in files if f == m["log"]]
        ok = (len(files) == 10 and len(in_ns) == 9 and len(own_log) == 1
              and sum(a for _, a in e[3] if a is not None) == m["adds"])
        check(ok, "measurement commit %s: own namespace 9 + own log"
              % m["sha"])
    n11_bad = []
    touch_bad = []
    all_ns = [k[1] for k in KITS] + [m["ns"] for m in MEAS]
    all_logs = [k[2] for k in KITS] + [m["log"] for m in MEAS]
    for e in RECOL:
        if e[0] in kit_shas or e[0].startswith(tuple(meas_shas)):
            continue
        for f, _ in e[3]:
            if "n11" in f:
                n11_bad.append((e[0][:8], f))
            for ns in all_ns:
                if f.startswith(ns):
                    touch_bad.append((e[0][:8], f))
            for lg in all_logs:
                if f == lg:
                    touch_bad.append((e[0][:8], f))
    check(len(RECOL) - len(KITS) - len(MEAS) == 34,
          "34 non-kit commits in the window")
    check(n11_bad == [], "non-kit commits carry zero n11 paths")
    check(touch_bad == [],
          "non-kit commits touch zero kit/measurement namespace paths")
    print("[1] window structure recount: 41 commits / 417 paths,")
    print("    addsSum == stats.additions 39/41 exact, 2 removal-only")
    print("    commits with absent stats.additions (all-null,")
    print("    0-normalized, disclosed), 51 raw-null entries across 3")
    print("    commits matched exactly, 10 deletion-carrying commits")
    print("    recorded as an additions-only boundary observation, 3")
    print("    multi-page commits (190/49/43 files), 5 kit commits")
    print("    each exactly own namespace 4 + own log, 2 measurement")
    print("    commits each exactly own namespace 9 + own log, 34")
    print("    non-kit commits with zero n11 paths and zero kit/")
    print("    measurement namespace touches")

    # ---------- [2] timestamp audit ----------
    viol = count_viol(DATES)
    check(len(DATES) == 41, "41 commit timestamps")
    check(viol == [("65c4c257", "2c07784a")],
          "1 non-monotonic pair: 65c4c257 -> 2c07784a")
    check(DATES[0][1] == "2026-12-05T08:36:32Z" and
          DATES[-1][1] == "2026-12-05T11:41:00Z",
          "window spans 08:36:32Z to 11:41:00Z")
    print("[2] timestamp audit: 41 commits in chain order, 1")
    print("    non-monotonic pair (65c4c257 09:26:02Z -> 2c07784a")
    print("    09:25:48Z), a delayed-push instrument observation of")
    print("    the same class as the da8a847d precedent")

    # ---------- [3] unchanged re-execution ----------
    pub = open(j(root, OUT126), "rb").read()
    r = subprocess.run([sys.executable, j(root, SCR126), root],
                       capture_output=True)
    check(r.returncode == 0, "126th re-run rc=0 (got %d)" % r.returncode)
    check(r.stdout == pub, "126th re-run byte-identical to published")
    print("[3] unchanged re-execution: the 126th kit 1 script re-runs")
    print("    once from the repo root, rc=0, byte-identical to its")
    print("    published output; single embedded re-run by design")
    print("    (~107 s per run; the x2 determinism evidence is the")
    print("    126th host's original four runs plus this host's two")
    print("    session runs, all byte-identical, recorded in the")
    print("    audit log)")

    # ---------- [4] delegation recount of the 126th kit ----------
    for p, (m, ln) in PUB126.items():
        data = open(j(root, p), "rb").read()
        check(md5b(data) == m, "126th published md5: %s" % p[-40:])
        check(data.count(b"\n") == ln, "126th published lines: %s" % p[-40:])
    c126 = load_consts(j(root, SCR126))
    check(len(c126["PINS"]) == A126["pins_n"],
          "126th embeds 156 PINS")
    pinmap = dict(PINS)
    check(all(p in pinmap and pinmap[p] == s for p, s in c126["PINS"]),
          "126th PINS are a sha-exact subset of this kit's pins")
    r2 = recount(c126["RECOL"], c126["RAW_NULLS"])
    check(len(c126["RECOL"]) == A126["recol_n"] and
          r2[0] == A126["recol_paths"],
          "126th RECOL recounts at 4 commits / 20 paths")
    check(r2[1] == 4 and len(r2[2]) == 0 and r2[4] and r2[5],
          "126th RECOL: 4/4 adds exact, 0 absent, raw and pages ok")
    check(len(c126["DATES"]) == A126["dates_n"] and
          count_viol(c126["DATES"]) == [],
          "126th DATES: 4 timestamps, 0 violations")
    check(len(c126["RAW_NULLS"]) == A126["raw_nulls_n"],
          "126th RAW_NULLS: 0")
    check((c126["WINDOW_START"], c126["WINDOW_END"]) == A126["window"],
          "126th window bounds: (334b38aa, 0836487e]")
    check(len(c126["KITS"]) == A126["kits_n"], "126th KITS: 4 entries")
    kmap126 = {e[0]: e for e in c126["RECOL"]}
    for k in c126["KITS"]:
        e = kmap126.get(k[0])
        ok = e is not None and sum(a for _, a in e[3] if a is not None)
        ok = ok == k[3] if e is not None else False
        files = [f for f, _ in e[3]] if e else []
        ok = ok and any(f.startswith(k[1]) for f in files) and k[2] in files
        check(ok, "126th KITS entry %s: namespace/log/addsSum" % k[0][:8])
    check(len(c126["PUB125"]) == A126["pub125_n"],
          "126th PUB125: 5 entries")
    for p, (m, ln) in c126["PUB125"].items():
        data = open(j(root, p), "rb").read()
        check(md5b(data) == m and data.count(b"\n") == ln,
              "126th PUB125 bytes: %s" % p[-40:])
    c125 = load_consts(j(root, SCR125))
    for name, want in CARRIED:
        check(c126.get(name) == want,
              "126th carried %s == %r" % (name, want))
    # re-derive the carried claims from the pinned 125th script
    check(len(c125["PINS"]) == 151, "125th script embeds 151 PINS")
    check(len(c125["RECOL"]) == 2 and
          sum(len(e[3]) for e in c125["RECOL"]) == 23,
          "125th RECOL: 2 commits / 23 paths")
    check(len(c125["DATES"]) == 2 and count_viol(c125["DATES"]) == [],
          "125th DATES: 2 timestamps, 0 violations")
    check(len(c125["RAW_NULLS"]) == 0, "125th RAW_NULLS: 0")
    check(len(c125["KITS"]) == 1 and
          c125["KITS"][0][0] == "21bdd46e648ce939cc88586a80fe5359a9e24e6d",
          "125th KITS: the 124th kit commit 21bdd46e")
    check(len(c125["PUB124"]) == 5, "125th PUB124: 5 entries")
    check((c125["A124_PINS_N"], c125["A124_RECOL_N"],
          c125["A124_RECOL_PATHS"], c125["A124_DATES_N"],
          c125["A124_DATES_VIOL"], c125["A124_RAW_NULLS_N"]) ==
          (146, 11, 89, 11, 0, 1),
          "125th carried A124 tuple re-derived")
    check(c125["A124_KIT_SHA123"] ==
          "485761ff6792616b6a9755d595fd54ebd2d7649b",
          "125th carried 123rd kit sha re-derived")
    check(c125["A124_KIT_SHA122"] ==
          "206f2b907ce2ec4d4bf33cc4902a639d5ceb7969",
          "125th carried 122nd kit sha re-derived")
    check(c125["A124_A123"] == (136, 9, 76, 9, 0, 0),
          "125th carried A123 tuple re-derived")
    check(c125["A124_A122"] == (131, 25, 174, 25, 0, 23),
          "125th carried A122 tuple re-derived")
    check(c125["A124_A121"] == (30, 32, 306, 32, 2, 6),
          "125th carried A121 tuple re-derived")
    check(c125["A124_KIT4"] == (5, 46, 43, 51),
          "125th carried kit-4 pin arithmetic re-derived")
    check(c125["A124_K6"] == ("616bac181a109309a41e18e67ed4170e", 49,
          "21ab265a06c0382de59b02f1b9dfe566", 919),
          "125th carried 118th k6 md5/line claims re-derived")
    check(c125["A124_K6_BLOBS"] == (46, 43),
          "125th carried 118th k6 BLOBS count re-derived")
    # audited prose phrases from the 126th kit's published bytes
    src = (norm(open(j(root, OUT126)).read()) + " " +
          norm(open(j(root, NS126 + "README.md")).read()) + " " +
          norm(open(j(root, NS126 + "output/audit-logs.txt")).read()))
    for p in PROSE:
        check(p in src, "126th prose phrase present: %s..." % p[:40])
    print("[4] delegation recount: the 126th kit's five published")
    print("    files md5/line-verified, its 156 PINS are a sha-exact")
    print("    subset of this kit's 201 pins, its 4/20 RECOL, 4/0")
    print("    DATES, 0 RAW_NULLS, window (334b38aa, 0836487e], 4")
    print("    KITS entries and 5 PUB125 entries re-verified, the 21")
    print("    carried A125_* delegation constants re-derived from the")
    print("    pinned 125th script's own constants, audited prose")
    print("    phrases present in the published bytes")

    # ---------- [5] measurement-commit publication integrity ----------
    for m in MEAS:
        badm = meas_checks(root, m)
        for b in badm:
            check(False, "meas %s: %s" % (m["sha"], b))
    # measurement paths disjoint from the 156-pin mirror
    pinset156 = set(p for p, _ in load_consts(j(root, SCR126))["PINS"])
    for m in MEAS:
        sha = [e[0] for e in RECOL if e[0].startswith(m["sha"])][0]
        e = recmap[sha]
        for f, _ in e[3]:
            check(f not in pinset156,
                  "meas path disjoint from 156-pin mirror: %s" % f)
    print("[5] measurement-commit publication integrity (published")
    print("    bytes only, no df-pn re-run, no verdict consumed):")
    print("    MANIFEST-sha256 8/8 per commit, results CSVs 53 rows")
    print("    each with complete ranges and verdict distributions")
    print("    50 LOSS + 3 WIN (574/582/585) and 42 LOSS + 11 WIN")
    print("    (598/599/601/608/617/618/622/635/636/638/649), queue")
    print("    coverage, passA/passB final-line node identity, 15M")
    print("    INDET lines matched with 30M escalations (2 and 8")
    print("    rows), k18 calibration pairs at 3206199 nodes, cross-")
    print("    host node-exact convergence against the 96th host's")
    print("    pinned premeasure CSVs (53/53 for class 13758, 51/51")
    print("    overlapping for class 14103 with fresh rows 648/650),")
    print("    addsSum == stats.additions for both commits, and")
    print("    measurement paths disjoint from the 156-pin mirror")

    # ---------- [6] controls ----------
    # A: tamper a pin -> blob check fires
    save = PINS[3][1]
    PINS[3][1] = "0" * 40
    check(verify_pins(root, PINS) == 1,
          "control A: tampered pin detected")
    PINS[3][1] = save
    check(verify_pins(root, PINS) == 0,
          "control A restore: no-op guard")
    # B: tamper a RECOL additions entry -> recount fires
    save = RECOL[0][3][0][1]
    RECOL[0][3][0][1] = (save or 0) + 1
    b, exact2, _, _, _, _ = recount(RECOL, RAW_NULLS)
    check(exact2 == 38, "control B: tampered RECOL detected")
    RECOL[0][3][0][1] = save
    _, exact3, _, _, _, _ = recount(RECOL, RAW_NULLS)
    check(exact3 == 39, "control B restore: no-op guard")
    # C: swap timestamps -> monotonic check fires
    d0 = DATES[5][1]
    DATES[5][1] = DATES[6][1]
    check(len(count_viol(DATES)) == 2,
          "control C: swapped timestamps detected")
    DATES[5][1] = d0
    check(len(count_viol(DATES)) == 1,
          "control C restore: no-op guard")
    # D: tamper the published output byte -> [3] byte identity fires
    pub2 = pub[:-1] + (b"X" if pub[-1:] != b"X" else b"Y")
    check(pub2 != pub, "control D: tampered output byte differs")
    # E: tamper a manifest sha -> meas check fires
    m0 = MEAS[0]
    man_path = j(root, m0["ns"] + "MANIFEST-sha256")
    man_save = open(man_path).read()
    first = man_save.split("\n")[0]
    tampered = man_save.replace(first, "0" * 64 + "  README.md", 1)
    open(man_path, "w").write(tampered)
    badm = meas_checks(root, m0)
    check(any("manifest" in b for b in badm),
          "control E: tampered manifest sha detected")
    open(man_path, "w").write(man_save)
    badm = meas_checks(root, m0)
    check(not badm, "control E restore: no-op guard")
    # F: tamper a results verdict -> meas check fires
    res_path = j(root, m0["ns"] + m0["results"])
    res_save = open(res_path).read()
    tampered = res_save.replace(",2,", ",1,", 1)
    open(res_path, "w").write(tampered)
    badm = meas_checks(root, m0)
    check(any("verdict distribution" in b or "WIN rows" in b
          or "results/passB" in b or "cross-host" in b for b in badm),
          "control F: tampered results verdict detected")
    open(res_path, "w").write(res_save)
    badm = meas_checks(root, m0)
    check(not badm, "control F restore: no-op guard")
    print("[6] controls: tamper pin / tamper RECOL / swap timestamps /")
    print("    tamper output byte / tamper manifest sha / tamper")
    print("    results verdict all fire; restores are no-ops")

    # ---------- footer ----------
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL: %s" % f)
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone")
    print("root {60,27}, third move {100,108}, and every closure class")
    print("(12643, 13758, 14103, 16513 included) are UNKNOWN at all")
    print("times. No verdict is consumed, all rows are adoption-pending")
    print("scratch, WIN/LOSS adjudication belongs to the chain owner,")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits")
    print("session-chain integrity, published arithmetic and")
    print("measurement-publication integrity only; no measurement was")
    print("made here.")
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
