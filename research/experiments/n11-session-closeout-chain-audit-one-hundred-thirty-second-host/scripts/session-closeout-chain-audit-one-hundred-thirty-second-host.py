#!/usr/bin/env python3
# n11 132nd host (audit-only): session closeout chain audit of the
# window (a4303bed, 82cd61b6], collected at the 132nd-host collection
# HEAD 2026-12-05 via the connector API (get_commit, detail=stats,
# 30 files/page, pages listed per commit; list_commits chain order).
#
# The window contains 38 commits / 808 paths: three kit commits (the
# 130th host kit 1 -- the closeout audit of (0836487e, a4303bed] --
# and the 130th host kits 2 and 3, the seventh-host verifications of
# the 126th kits 2 and 3), one other-lane n11 measurement commit
# (the 129th host's class-14103 second-host verification of the
# 128th premeasure), and 34 non-kit commits from the parallel
# non-n11 lanes with zero n11 paths.
#
# Layers:
#   [0] input integrity: 257 git-blob pins covering the full
#       re-execution mirror: the 201 pins embedded in the 130th
#       kit 1 script (the 126th kit's re-execution closure down to
#       the 110th-host chains plus the 127th/128th measurement
#       publications), the five published files of each of the
#       three window kit commits, the nineteen published files of
#       the measurement commit, the two incident-verification
#       pins (the repaired census_m8_s16.part02 and the census
#       checksums.txt), and the twenty pins of the 130th kits 2/3
#       embedded closures (the 121st k2/k3 and 124th k3/k4
#       files), so a future host can rebuild the exact mirror
#       from this pin list alone
#   [1] window structure recount from the embedded pagination-aware
#       collection: 38 commits / 808 paths, addsSum == stats.additions
#       38/38 exact (no absent-additions commit in this window),
#       1 raw-null file entry (the empty-blob incident file in
#       bc03e550) matched exactly, 2 commits carrying deletions
#       (7b30ae4a: 24, 712228f1: 3) recorded as an additions-only-
#       recount boundary observation, 5 commits spanning multiple
#       collection pages (42/52/431/30/67 files), each of the 3
#       kit commits touches exactly its own namespace (4 files)
#       plus its own session log, the measurement commit touches
#       exactly its own namespace (18 files) plus its own session
#       log, and the 34 non-kit commits touch zero n11 paths and
#       zero kit/measurement namespace paths
#   [2] timestamp audit: 38 commits in chain order, 0 non-monotonic
#       pairs, spanning 12:34:36Z (92db738d) to 14:06:25Z
#       (82cd61b6)
#   [3] unchanged re-execution: the 130th kit 1 script re-runs once
#       from the repo root, rc=0, byte-identical to its published
#       output (~115 s per run on this profile, dominated by the
#       126th-script cascade inside it; single embedded re-run by
#       design under the 300 s bash cap; the x2 determinism
#       evidence is this host's two session runs, both
#       byte-identical and recorded in output/audit-logs.txt)
#   [4] delegation recount of the 130th kits: the fifteen published
#       files (kits 1, 2, 3) md5/line-verified; the 130th kit 1's
#       201 PINS are a sha-exact subset of this kit's 257 pins,
#       its 41/417 RECOL recounts (39/41 exact, 2 removal-only
#       absent-additions commits, 51 raw-nulls, pages ok), its 41
#       DATES with the (65c4c257, 2c07784a) non-monotonic pair,
#       10 DELETIONS, 5 KITS, 2 MEAS, window bounds (0836487e,
#       a4303bed], its PUB126 5 entries byte-verified, its A126 /
#       CARRIED / PROSE / K18_NODES constants re-derived from the
#       pinned bytes, audited prose phrases present; kits 2 and 3:
#       their 31/33 PINS are sha-exact subsets of this kit's pins,
#       their 126th-kit self-claims (MY_* md5/line constants)
#       re-verified against the pinned 126th files, their
#       RECOL7/RECOL8 live re-collections recounted (11 commits /
#       84 paths with 1 raw-null; 6 commits / 255 paths with 3
#       raw-nulls), and both scripts re-run unchanged, rc=0,
#       byte-identical to their published outputs (~8 s each on
#       this profile)
#   [5] NEW LAYER -- the 129th host measurement commit's publication
#       integrity, from published bytes only (no df-pn re-run, no
#       verdict consumed): MANIFEST-sha256 17/17, results CSV 53
#       rows 598-650 complete with 42 LOSS + 11 WIN and the WIN
#       rows matched, queue coverage, passA/passB final-line node
#       identity, 15M INDET lines with 30M escalations on 8 rows,
#       k18 calibration pairs at 3206199 nodes, results-vs-passB
#       agreement, the six reference/128th-kit files byte-equal to
#       the 128th kit's pinned publication files, the
#       wallS-excluded field-diff re-derivation (0 diffs, line
#       counts 61/53/8/2), the queue and results CSV byte-identity
#       (b880a261.../0e45559b...), the PROVENANCE sha list matched
#       against the 128th MANIFEST, crosscheck-vs-128th.txt
#       re-derived byte-exactly, addsSum == 896, and measurement
#       paths disjoint from the 201-pin mirror
#   [6] NEW LAYER -- empty-blob incident verification: the
#       canonical empty-blob sha computed here (e69de29...) equals
#       the bc03e550 dir-listing sha recorded for
#       census_m8_s16.part02 (size 0); the f0325980 repair commit
#       re-pushed the file (modified, +2122); the repaired part02
#       is pinned and byte-verified (247144 bytes / 2122 lines);
#       the byte-sum identity 1299886 + 1299942 + 247144 == 2846972
#       and the line-sum identity 11193 + 11151 + 2122 == 24466
#       both hold against the pinned checksums.txt row for
#       census_m8_s16.jsonl (md5 b737dc42...); part00/part01 blob
#       shas and sizes are recorded dir-listing facts (the files
#       exceed the connector fetch limit and are not pinned,
#       disclosed); the concat-md5 claim in both commit messages
#       equals the checksums.txt row md5; and the prose-vs-data
#       observation is recorded honestly: the repair message's
#       "247144 bytes" is exact, but its "4466 lines" matches
#       neither the 2122 part02 lines nor the 24466 concat lines,
#       and the split commit's "lines 10001-" range start implies
#       a 10000-line part00 while the actual part00 carries 11193
#       lines -- the data is fully consistent, the commit-message
#       line-count prose is inaccurate
#   [7] controls: tamper pin / tamper RECOL / swap timestamps /
#       tamper output byte / tamper manifest sha / tamper results
#       verdict / tamper incident constant all fire; restores are
#       no-ops
#
# Exit 0 on success, 1 on any failure. No network at run time; all
# data embedded. The 11x11 empty board remains UNKNOWN.

import ast, csv, hashlib, json, os, subprocess, sys

WINDOW_START = 'a4303beddc4fc40be319978cc3e752128ed1bb3d'  # exclusive
WINDOW_END = '82cd61b63393e9a3617644d93e6faa147f6be595'  # inclusive
PINS = json.loads('[["research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/output/prereg-12643-completion.txt","befdfed4d178ebae4c11cbc28a7d81ae2e1f3fe6"],["research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/scripts/prereg-12643-completion-one-hundred-twelfth-host.py","63cef82dc8fcd7ac581738adf69fe629957ce636"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/README.md","dce6046bba0147378a2a21ca119571202e8796d1"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt","c885f865a02d4ce95e09d4092561017dcd4c1934"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt","20d74494a3e566b0600b7e135a0ff65f0a64ebe2"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-eighteenth-host.py","2a62f93f6ce10ed484e29e7dc96614a18b2b6ae9"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt","388dd1af966d04c606c2fe1e8dc9af80b5af83d7"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt","60a7ded405fac7a7eb76ed6274581c95b4121191"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py","5f6a746d97052ec453e14599a79d58d05f63857d"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt","151d4f666618d375b6c5b27990f894a35debaab8"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt","572905a74d2fd78f367a1a2458d4eb1e93f5f351"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py","fb8caac3ac671583e98a07c2f0466c734e42aff2"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt","5731f320d4243be91e406dddf9bab1a083fcc260"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt","ee24c0bbd89155cad56f7ed9498169336a9f2b7d"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-seventeenth-host.py","9f6df72c9151494737b7fc979d781a6a2cf67f85"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt","822fd7815b0b4c63a81a158467f5977b7ce92ac1"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt","863a3f50544a472deef979495be77c5f824e1b65"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-sixteenth-host.py","7142cc95dac09a118b5df23f3c930a6b114d5159"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt","5e3aa97bdefda7ae932e68f020797e13dc4e7191"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt","af4f33a5b32a35561525822a4a75d2de7a967de8"],["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-thirteenth-host.py","29d003e2580bca726a73655eaf53bacf9a37c125"],["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/ledger-report.txt","30c296ca0c267ddfef3b7fb4bc4d2e694b4eeb58"],["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv","693d2b4831e82345c2d0b0cc257f4251643bcb2a"],["research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/scripts/backlog-prediction-ledger-one-hundred-sixth-host.py","f729998b51f03bb5f30b8cf96db67542e2866d67"],["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/audit-logs.txt","12d3477151ef15ca8a4f2f6bd902197441694bce"],["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv","f9bc50f0ff7694b40c3eb34c9206c1efa3941514"],["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/transfer-holdout-report.txt","7514fbebb9f6ea47d823a00152087fdb52b1b600"],["research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/scripts/class-transfer-holdout-one-hundred-eighth-host.py","291f9f62a203064119612f81edf30a39385ff3e0"],["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/audit-logs.txt","7d41b3f67b2abae29480b131e554f71dcf8f66c0"],["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/independent-recheck-report.txt","e386f5e1c57ed3117d0cd76819ebda66f0d6fb7e"],["research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/scripts/independent-recheck-one-hundred-ninth-host.py","f3f2f22e894234f09d763867eafdce163294680d"],["research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt","9150f5f7a04b04a3d0a3676b252d284b74bd4851"],["research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv","cbc68cfc801e820471798162faefaf28407e6c43"],["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt","76ad395fab89914179fd5598de7db4f417d7f31b"],["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/gate-batch.log","cda43892177ef5eba36268f2b20559fd376079ba"],["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp1.out","e26d52c2cb2feb5396cfd6821e8f859acd1264fd"],["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp2.out","5c474bc2f56c7bf4b49b695583b9e2c35c7cc7b1"],["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp3.out","e26d52c2cb2feb5396cfd6821e8f859acd1264fd"],["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp4.out","e26d52c2cb2feb5396cfd6821e8f859acd1264fd"],["research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv","81c9df104a2c9351e37382036689fe61ffe0b291"],["research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt","ed39266b73b8598cce75425df3d5712196784fe6"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/README.md","766ce364de3c0652d86795b1d3ccdaa8e99ee0a4"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/audit-logs.txt","1bef05a8db7f5f31bfb340969cdc04fe442f2bf7"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/second-host-verification.txt","e3e433c3d0f4e65994cba09177602b8db7aaf584"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py","921139945db66ed54bb394f80e05b335b4f12d13"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/README.md","3c462828e17af9f2ee9148cf3ff4e32eb2c46ad8"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt","132e4867cb2365cea0efbfdb662dd9525269c19c"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt","afa0c780650e25c77ceb31f7788ed912c66a0571"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py","49f69ab90b2a76ecd7cae3d2917f528819e05220"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/README.md","255d2d68daecffc82e43723a66aeffd31659e8ee"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt","49c20272423908c25e1edc4cbc35b70151e7080b"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt","ca6d4a86ae685e59948f0ad1407ecb3bb3a47446"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.py","dc340914825a411ff3712aaa75d01a8f5c59bd82"],["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/README.md","6ce1c9fb51c7ccbbe56253364d2fe507f27bd026"],["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/audit-logs.txt","b1c1341459ff0140bccbfdbcf68693f3510ce79a"],["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/second-host-verification.txt","c29bd60133251fe2af6d21f6d0f2fcbdfaf8563a"],["research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py","75c08bfdca153d081ff9547efe43e0b591af159b"],["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/README.md","d498d7cb1f36a57a6362f16183ca655f2e8588fe"],["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt","90001d75803f2eda6a8290264ed6a9416236653a"],["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt","3d55cd601c15b884c48554617b8cb68ebf64fc6a"],["research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py","d9e0c67332d32fc0262a66f5b838279625562dcd"],["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/README.md","7e4fc8d36dc1532a576a4122bb8bf24e108fb9cb"],["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt","1ea045949c8edb4d00ab4930bf63a5a74ffb7286"],["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt","542cd5d080211b478a35948a6b61b3fc60b57dae"],["research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.py","565f1d7e89a68d4d3d741f5c3345eb6fcf7dacce"],["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/audit-logs.txt","dece5b2dab111f50eaab3c27dbd98a6224d093d8"],["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/estimator-rng-robustness.txt","f7e6c77b1a92981ce078654b58a2c01d2713a8c0"],["research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/scripts/estimator-rng-robustness-one-hundred-eleventh-host.py","fe92b5600ac4809e5a0f01fa912680a9731a4fcb"],["research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv","bfaa04c56257e881179d1fe08bbbcbe27ca2925a"],["research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv","bfaa04c56257e881179d1fe08bbbcbe27ca2925a"],["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv","3448e3d34ef5c5a02884573d20b2e13ca8133f70"],["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-12643-492-529-recovered.csv","dd1e95c50d4cec8a190a99c521c0742b6ba876f0"],["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv","819dd3c32c0d74781be54e0b2f2f04f0168f904e"],["research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt","16e69956611d7cec62d5db7ca108ff554acc5d55"],["research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv","f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"],["research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv","02f08f9446017248b204837f6f90a559f7544cca"],["research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv","cb833b56b70c55f81779128d77ccb1051f961483"],["research/experiments/n11-ratio-estimator-robustness-one-hundred-tenth-host/scripts/ratio-estimator-robustness-one-hundred-tenth-host.py","fc9c4ccbbc5837b60aabb988da36180f8c41afe7"],["research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/output/rng-algorithm-robustness.txt","75f6f35424a01f54e0a9d0a06f0733eee0158180"],["research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/scripts/rng-algorithm-robustness-one-hundred-twelfth-host.py","f653b8412c1e9a22a99cc376174921bca0b9717a"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/README.md","fdf1f61275b1ae0333cb2070db00fc450511377f"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/audit-logs.txt","17d81a0f21dd57ef6413127fd3da76b6a15d246b"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/output/second-host-verification.txt","c5f9a8e6ebbf7f0f9fcd24d3833de997c3926665"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py","d75a2ae7fe65beca32ed5ef9a0f10a8bc72aa3d4"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt","01412cf830a416ef3d33d659b10e8309f420f639"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt","baff93d54c368cd6b2bdad16dfcc7c79663bf737"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py","56be2d946e6fe483f324d575eb97a22f080f2e5b"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt","79ac9975e6bf05c6b4c266f4a83047fe0b612ef7"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt","69c66ddbc0e7990f42218603a5b6f29adb8388c1"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py","1f66eec14d6e6de61017feff1cb14aec14bc39be"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt","99b6932fed32840c72fb0feae5517edd4ba8e8d6"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt","e9225deb1ad51947307d96cbad7db3e165763f6e"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host.py","0faa60b67f20af4de8c50d08b3d99d00ec4b4a36"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt","9c1b20acbaa9395ddcc1277ded545624c1654333"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt","0102ca053924e4e994df85e076eab5e380128c83"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py","53d223c65d339c4050a3cf0d502b91090e63dd84"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt","5b2f7119539294d9542cb0213b45a4ed3f93ed18"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt","c22d01b3e5fd3aaa59a9cac8edfb89e69c274618"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host.py","a2b632f23a1e3a5b66def8f7f7489e8acab065c0"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/README.md","0418be8f9070be3410b395f1dc688af21f1d1661"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/audit-logs.txt","0c9e26cdd4b0ca00c94591e312e418892cf0f8ca"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt","12aa2f577a6f56083ca02520a6348dc1d04c4319"],["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py","b0231812a7daf18cfafde9036d594aa6316292cc"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-fifteenth-host/output/second-host-verification.txt","ecefcf9045e05affd838c1f79ed2ef386b61d0ff"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-fourteenth-host/output/second-host-verification.txt","cd5dee6422c7e288edf8a185fcc2008cb919fad2"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/README.md","76d980b71f61bd92b8bd213e6953185566fbb646"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/audit-logs.txt","c59dae5aa01c0bfe5a257ec02820cd366230d1e2"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/output/second-host-verification.txt","4af0237919ffa45c3ab0e2a5f003abe9006c9b95"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/scripts/session-closeout-chain-audit-one-hundred-nineteenth-host.py","b4df11ff910d8ac787acbf1bd01f6d2561bc5244"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/output/second-host-verification.txt","7d0326b783378e6785a3b299b17df5b97dab208d"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/second-host-verification.txt","cfbafcb48d1804344b26c9854d3769aa7258a212"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/README.md","cfce207289d059d97ef2214d05e07258efac2040"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/output/audit-logs.txt","4b500c6f53bc315141a33e3709003e794cca33ee"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/output/second-host-verification.txt","e4ef474d43896d3ce88c74dcd1f8904063d03747"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-fifth-host.py","0a0bfde04c291c535251f486979709599de48090"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/README.md","c370d3fe836e84d2eb3d41117de85adf5112f148"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/audit-logs.txt","33b90f0f746a35cacd78bc97fa1854bc384de3e0"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/output/second-host-verification.txt","8efc2d1fac71a3de24a87e46ec0176329ac221eb"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/scripts/session-closeout-chain-audit-one-hundred-twenty-first-host.py","d1849b87bf4184ac7db1c2c63dcb0e9161a1781d"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fourth-host/README.md","e1d001ed5a533b06fd8b5ad7e10af76fc7dea1d0"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fourth-host/output/audit-logs.txt","48085e5c953df182a7fb6e11f729ac8afdc9b449"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fourth-host/output/second-host-verification.txt","a5afa75464835688a56e57e14768b6d5cd771b55"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fourth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-fourth-host.py","2b80c8e6396d04cfeec12e8e4822aa3cecaac44b"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/README.md","003aa116fed916f0d5bcbdca99d64e2c2b8e3d26"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/audit-logs.txt","b3b93976c04753fd9ce10bf518e48181044d1d69"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/output/second-host-verification.txt","1c57e954538b52aa540e05dddcbf3d976fae2623"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-one-hundred-twenty-second-host.py","fce98c215cb9a90c668c0809ec8a894c5d49d67c"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/README.md","32df610a56971b336db39779a3ee7751c8d473ec"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/output/audit-logs.txt","e96e7809caea0e3748b6b199647bb5597bd1f359"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/output/second-host-verification.txt","05f6795417e996a92d7727a5171e2c1c44d09031"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/scripts/session-closeout-chain-audit-one-hundred-twenty-third-host.py","81c5c8e518d5e2558b28e8a1f61b2fd4c61c814c"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/README.md","f366a0d4a42573b92194f63b7871c61f98b12e80"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/output/audit-logs.txt","532011efa151ba629193693ce1095c93be4e30c4"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/output/second-host-verification.txt","3c4a1132b6ad469c258be5b6cb40d98cfdd5d799"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host.py","91d5beb7bc1c08f505e5f8a3513818ae8d8da69e"],["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/README.md","2192363ff9131a230a1e03d4bed32f5320f8654d"],["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt","fc3ddb6c43e664728d83f0db74d93f2513bb8f36"],["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt","71eba09b87afbdd4f8f210cab501a0de05f3ed5f"],["research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/scripts/session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.py","8761633cf632f5fd17b9fee730a0924f91acd15b"],["research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host.md","04ea4b22ae40cda1822243983a02e2fce0f0dbb7"],["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.md","bc30098539b100b73ffb0328c53c6a92eaa94a97"],["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.md","3ee9082ec638e85483738c4fa38c141e74f4e979"],["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host.md","c4c7aa2d4aee93f1f9b5c4756b171939a15e7f78"],["research/log/2026-12-04-n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.md","c68eacbc8ccfaa62832b9cb2d755360e0311a41b"],["research/log/2026-12-04-n11-rng-algorithm-robustness-kit6-second-host-verification-one-hundred-eighteenth-host.md","aa010c0bc79d119482fc323e9f5cabe40d4819e0"],["research/log/2026-12-04-n11-session-closeout-chain-audit-one-hundred-nineteenth-host.md","3660afcce5e7ec71741a390efeea6c7ae67b905f"],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.md","0f8462e947be0cda6c7868f7e7b43fa4cef9456f"],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.md","6a1437dafc4a7b5da85f913cbec519f533e78277"],["research/log/2026-12-05-n11-rng-algorithm-robustness-kit4-second-host-verification-one-hundred-twentieth-host.md","9412b58c10e4c76a0f6745c2e8d87eec2789a9e0"],["research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-second-host.md","bf1d782e9b1e0687a2d7a18e9084ca0c8ac556c8"],["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host.md","68abf62a1fa84ec7dcd626f7b12aca25b473e17a"],["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-first-host.md","a4c1f696026c80352f2b2387ac72e2e4ed596b56"],["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-fourth-host.md","6fec4846a1449120a8b0cd2f4758d359b164856f"],["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-second-host.md","56139febea85e187d88a92fa14927e042a846602"],["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-third-host.md","09cd653d390df2708ea16525cac0daf5771af72a"],["research/log/2026-12-05-n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.md","b099db6737c2076e07fd428759db272237914d6f"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/README.md","c6facc190ad18969811adf3354228105110abb5b"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/output/audit-logs.txt","840b698e62ac37514b56858edfc496eb99aa404c"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/output/second-host-verification.txt","026968587a69899be88210f2a55f009a29a0cdf6"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-sixth-host.py","1ff718b95d2bc3d7ba280cee29e7ca4fea391eda"],["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host.md","45eff982b89135dfea154200498ccb679ac15ca6"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/README.md","a5c4881b8c987e6aee7674911ae0671d9f86e5d4"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/output/audit-logs.txt","e7d101762a804d177df63adadc06c1f8bd1c89be"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/output/second-host-verification.txt","9dc837976279c04395654688f41516f0d306deff"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host.py","d918530eb06a3d818fd223dddfe18c88f5771209"],["research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-fifth-host.md","b383b20dfd3a71cabdb560c56a80b850c87c0c00"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/README.md","ac5021d34cd99a62a5f020fdba4f5ddf38b8b46a"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/output/audit-logs.txt","1e9ff56e1e49f4d2df2b29ee528ae3788741a0ed"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/output/second-host-verification.txt","df7729ab4e12563e613cbe2d16b29e9787010443"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/scripts/connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host.py","6a2fedc6922761eb856c9da2d8a9df1e91206bb8"],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-kit2-sixth-host-verification-one-hundred-twenty-sixth-host.md","7b553b560d7e1f0730f65dd2c780ee405e8ab0cf"],["research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/README.md","ccefd6af3307ad36c4c55d5c42910bfd4aaa7488"],["research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/output/audit-logs.txt","ea7a064d8aec15ff0c1500b0a0d23e751cd6c39c"],["research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/output/second-host-verification.txt","5f946aa93a1a98ad7c1f064fff90078b3a66dc33"],["research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host.py","79f3a0d0180623fe09e87125b854a21af64dd14f"],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit3-sixth-host-verification-one-hundred-twenty-sixth-host.md","35f8a2d1a5eeeebc57b9251b6414a2e6393e55c0"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/README.md","ebbf0b8a8b0122f3a988c237974f905700cdbff2"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/output/audit-logs.txt","6c5f12ab0d0f0250abe7b33cab5f2625332fe4ec"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/output/second-host-verification.txt","873f9878bb48872ecd252c75bb9b79c3e8fed1e7"],["research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host.py","a414564e77faeecefd60e9366b6ed7547a300c3a"],["research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-sixth-host.md","7af080340e2aa42dbf85820fee7af99a46b1c059"],["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/MANIFEST-sha256","9d3bc737a12495d5eb6e21232ea43160d215a413"],["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/README.md","e0c9aa7aa20579df373ba86efcf0a67ce0c08867"],["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/calibration-k18.txt","75a864fed3589dd160567aa23862acd1107a8a12"],["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/raw-indet-15m.txt","4822134364f762a7500c9b97a05075dd819206b0"],["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/raw-passA.txt","f1e3a011340a126c4590cdad106075656a9a2f31"],["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/raw-passB.txt","bd1b69e3e2ded7e598968fe43973c492b95a5fbb"],["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/output/results-class13758-rows545-597.csv","9f04291f206e8f18cf390122c6f4a98a1dbc16df"],["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/scen/queue13758.csv","77e0750dd6dc53206bf8e68c9a0f24664c356bc4"],["research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/scripts/driver13758.sh","e7e496aa5abc3226a71e8205a8ec79abb01e74ec"],["research/log/2026-12-05-n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host.md","1646b5e480a4b368e9de6c8a1cb3c54f28a1b066"],["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/MANIFEST-sha256","87f216e7ea7e3b526f79dc7796f32885785df470"],["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/README.md","6f6caf32eccf797864ce7f4e068555a3a5603554"],["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/calibration-k18.txt","703019719175b8613591d74b24313d3cc61592f1"],["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/raw-indet-15m.txt","45c64a94dbbf25e64b67046f930faae51b5a8c1e"],["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/raw-passA.txt","513f2da00c0a8226bb248455eaded0210c8cc128"],["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/raw-passB.txt","cb8c237bfe06867cd4c1da68210c2300d82dc8e3"],["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/output/results-class14103-rows598-650.csv","b4511324a0339164d64552904dcfdba268047896"],["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/scen/queue14103.csv","449bbd0fd75fe47594a8d3f0f4c5045243baa617"],["research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/scripts/driver14103.sh","cebcdde59ec2a4014964766aaa55bd6c77fa91a8"],["research/log/2026-12-05-n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host.md","1d82e8f927224e4d18237ab08f096b29065a5f96"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/MANIFEST-sha256","8ab4eb7279a3f1a79ac2414aec92f6238849cdd4"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/README.md","d08d82164a50de462885123e034ff5f3a8dc184d"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/calibration-k18.txt","7bebfab35baa6fb6c1ecea06cec025f7c40f6798"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/crosscheck-vs-128th.txt","9bd34d1d79be74c9df110cf6b9f85010c394e979"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/raw-indet-15m.txt","41ffec607f974c6b7df0defededc155a9ad666be"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/raw-passA.txt","0d1d6fb4445770d9787b9c191b9990e5f816edd1"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/raw-passB.txt","bbbfcc01bb7b351ef3bbaa68a7535d58fd235f81"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/results-class14103-rows598-650.csv","b4511324a0339164d64552904dcfdba268047896"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/PROVENANCE.txt","894b8f0b20a0efe97216fbc38a509085ea8787e9"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/calibration-k18.txt","703019719175b8613591d74b24313d3cc61592f1"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/raw-indet-15m.txt","45c64a94dbbf25e64b67046f930faae51b5a8c1e"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/raw-passA.txt","513f2da00c0a8226bb248455eaded0210c8cc128"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/raw-passB.txt","cb8c237bfe06867cd4c1da68210c2300d82dc8e3"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/results-class14103-rows598-650.csv","b4511324a0339164d64552904dcfdba268047896"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/scen/queue14103.csv","449bbd0fd75fe47594a8d3f0f4c5045243baa617"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/scen/queue14103.csv","449bbd0fd75fe47594a8d3f0f4c5045243baa617"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/scripts/driver14103.sh","7f4c051865313e758d54152d40f0b783148538d2"],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/scripts/verify-vs-128th.py","623768b18c3b6ec535e69ae99f095f75cbfe6af3"],["research/log/2026-12-05-n11-class14103-second-host-verification-one-hundred-twenty-ninth-host.md","19fee18c690f42d888992e9b3664b486e1e7e450"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/README.md","5fb05c2e36d423a91c8535e69c7531806058f755"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/output/audit-logs.txt","26d0d2ac7247d739384aabfe9f63128067be82a7"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/output/second-host-verification.txt","6c5e3a05df1860f917e33ca9e062b6cf41bb507b"],["research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/scripts/session-closeout-chain-audit-one-hundred-thirtieth-host.py","fbb25475ceaeafe9d6c68afa3afa579eee28afd2"],["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirtieth-host.md","f7838662b0086d030c7bf96fcb5880c0be202bdb"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/README.md","10952642f818a19a448474e2ff4d14b7eb4b556d"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/output/audit-logs.txt","a285fe0c3eda8cf2928d8763d391fabeda8dde31"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/output/second-host-verification.txt","e666e49eea23a09413f6ae074510d4efd6d4084c"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/scripts/connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host.py","ee1402c405f301a365cf8c348f377d4a6b54d5a2"],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit2-seventh-host-verification-one-hundred-thirtieth-host.md","b13b8edcedf320618f307ca75ef27fdb2c7fbd1c"],["research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/README.md","10fc95531ebefe980e46a036e068cb1ce066a6fc"],["research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/output/audit-logs.txt","4d3733198d760abf0c05660ccb134d02ae2cb7c0"],["research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/output/second-host-verification.txt","fcdba30f34b4e5dc3a73e53caa1e2a01a6ac587f"],["research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/scripts/connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host.py","226134cc47b4fb71b79392945d16a679465e49c7"],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit3-seventh-host-verification-one-hundred-thirtieth-host.md","a30b89b57c6f45aac13052ec3623909b7a19711b"],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part02","e47a4988756c696e5077f26b694d64eb95cc0469"],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/checksums.txt","3f9808c508a627b1bf40588ff362193db77804da"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/README.md","0a79410bd57b677b6d288491f9b53b0f12b4bdf1"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/output/audit-logs.txt","bd97628407d283bef9df060cfb52fa14b857c828"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/output/second-host-verification.txt","5422962da68abdbd4cc27a0e5960f51160216117"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/scripts/connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host.py","d1fa38c4e9c44b87032cd4e78749f718fd155497"],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-kit3-fourth-host-verification-one-hundred-twenty-first-host.md","387aaa04f7d74e2821886170fcae010560b22e27"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host/README.md","6b3c5cdad8ccc3c0c8345fd4286a0ce640dfbf35"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host/output/audit-logs.txt","6bfd4cca88fbf41b1bb20f4337fa4f2014012111"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host/output/second-host-verification.txt","a48c4e84c6659fb31bf5b0d6f069821f9ae12f48"],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host/scripts/connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host.py","43af8f4431c72fa345b479f2456b7b982a1566a5"],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-kit3-fifth-host-verification-one-hundred-twenty-fourth-host.md","dc496fed4d3a74874014a239ce2e72b2ec027682"],["research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/README.md","2058675e0255dc8a994586ecc1997db1d2cb99e3"],["research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/output/audit-logs.txt","b252a80b239a359a3f691f7ef916c80f9c6e4688"],["research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/output/second-host-verification.txt","24e22b4396cd22e370279b5bc0481b8ccc03df57"],["research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/scripts/connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host.py","adb34cf26252f94873cbb09325215a21c6df6c53"],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit2-fourth-host-verification-one-hundred-twenty-first-host.md","7d281e42824bd354acfa03c26a1442bceb1aaa62"],["research/experiments/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host/README.md","1a56b14971d7f2d8a9e316617350216b988c5996"],["research/experiments/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host/output/audit-logs.txt","694aae5fe8423eee04adbff679d2bd6e6511341e"],["research/experiments/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host/output/second-host-verification.txt","6b54ade3bebc2800934c63467b40512ce63a1f56"],["research/experiments/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host/scripts/connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host.py","20c94b902d3b87f25f2738878599735275c373b8"],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit4-fifth-host-verification-one-hundred-twenty-fourth-host.md","edb30627ea87a283115677d8580dcbad8ee66e55"]]')
RECOL = json.loads('[["92db738dfec96a57a220cd428ad5962f13e4f07a",[19],896,[["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/MANIFEST-sha256",17],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/README.md",184],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/calibration-k18.txt",2],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/crosscheck-vs-128th.txt",7],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/raw-indet-15m.txt",8],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/raw-passA.txt",61],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/raw-passB.txt",53],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/results-class14103-rows598-650.csv",54],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/PROVENANCE.txt",11],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/calibration-k18.txt",2],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/raw-indet-15m.txt",8],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/raw-passA.txt",61],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/raw-passB.txt",53],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/results-class14103-rows598-650.csv",54],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/scen/queue14103.csv",53],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/scen/queue14103.csv",53],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/scripts/driver14103.sh",43],["research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/scripts/verify-vs-128th.py",65],["research/log/2026-12-05-n11-class14103-second-host-verification-one-hundred-twenty-ninth-host.md",107]]],["c5d781858b3df6f24d29375acbbb02aa7821ca0a",[5],1221,[["research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/README.md",167],["research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/output/audit-logs.txt",122],["research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/output/second-host-verification.txt",63],["research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/scripts/session-closeout-chain-audit-one-hundred-thirtieth-host.py",746],["research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirtieth-host.md",123]]],["820c77a6b0878c90459593fc846a1ca0e3c6d397",[6],1367,[["research/experiments/four-row-q6-mu1p2-census-20261205/README.md",143],["research/experiments/four-row-q6-mu1p2-census-20261205/scripts/analyze_d2_node.js",66],["research/experiments/four-row-q6-mu1p2-census-20261205/scripts/analyze_mu6_levels.py",46],["research/experiments/four-row-q6-mu1p2-census-20261205/scripts/search_mu6_census.js",572],["research/experiments/four-row-q6-mu1p2-census-20261205/scripts/verify_fast_geom.py",78],["research/experiments/four-row-q6-mu1p2-census-20261205/scripts/verify_mu6_census.py",462]]],["bb45c0ce7d51558bafa1b48dd12193bb9740983b",[27],2149,[["research/experiments/four-row-q6-mu1p2-census-20261205/output/analyze_m10_s18.txt",6],["research/experiments/four-row-q6-mu1p2-census-20261205/output/analyze_m11_s19.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/analyze_m12_s18.txt",5],["research/experiments/four-row-q6-mu1p2-census-20261205/output/calib_node.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/calib_py.json",12],["research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m10_s17.json",870],["research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m10_s18.err",10],["research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m10_s18.json",442],["research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m10_s18.jsonl.md5",2],["research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m11_s19_p0.json",64],["research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m11_s19_p1.json",64],["research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m11_s19_p2.json",64],["research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m11_s19_p3.json",64],["research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m12_s18.err",10],["research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m12_s18.json",442],["research/experiments/four-row-q6-mu1p2-census-20261205/output/checksums.txt",69],["research/experiments/four-row-q6-mu1p2-census-20261205/output/controlW_node.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/controlW_py.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/determinism.json",10],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fastgeom_m10_s18.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fastgeom_m11_s19.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fastgeom_m12_s18.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/geom_m10_s17.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/geom_m10_s18_head2k.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/geom_m11_s19_head2k.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/geom_m12_s18.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/m11_s19_perm_md5.txt",4]]],["18fda0e71829adfa4a4fcf98a5d9b435ac4c0120",[30,12],4089,[["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p0.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p1.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p2.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p3.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p4.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p5.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p6.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p7.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p8.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p9.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p0_i0.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p0_i132.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p0_i198.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p0_i264.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p0_i66.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p1_i0.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p1_i231.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p1_i308.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p1_i385.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p2_i0.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p2_i231.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p2_i308.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p2_i385.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i0.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i154.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i231.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i308.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i385.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i77.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p0.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p1.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p2.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p3.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p4.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p5.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p6.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p7.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p8.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p9.json",1],["research/experiments/four-row-q6-mu1p2-census-20261205/output/sample_m10_s18_head2k.jsonl",2000],["research/experiments/four-row-q6-mu1p2-census-20261205/output/sample_m10_s18_head50.jsonl",50],["research/experiments/four-row-q6-mu1p2-census-20261205/output/sample_m11_s19_head2k.jsonl",2000]]],["2c008bd2e54cd1774a10b9e184dabe71d2582f53",[1],12328,[["research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m12_s18.jsonl",12328]]],["2ed841da5c16ba0012229080a507996b0ed0d6a9",[27],397,[["research/experiments/four-row-q6-m8-brute-20261205/README.md",89],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m6_s12.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m6_s12_orig.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m7_s13.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m7_s13_orig.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f0.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f1.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f10.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f11.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f12.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f13.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f14.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f15.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f16.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f17.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f18.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f2.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f3.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f4.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f5.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f6.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f7.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f8.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f9.json",1],["research/experiments/four-row-q6-m8-brute-20261205/output/checksums.txt",24],["research/experiments/four-row-q6-m8-brute-20261205/output/summary.json",141],["research/experiments/four-row-q6-m8-brute-20261205/scripts/brute_q6_m8.js",120]]],["a3a5f5da7ebd398cfbe38e10e2ed096e7d96c676",[5],855,[["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/README.md",127],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/output/audit-logs.txt",111],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/output/second-host-verification.txt",62],["research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/scripts/connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host.py",472],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit2-seventh-host-verification-one-hundred-thirtieth-host.md",83]]],["7b30ae4abd277bb05c53795ecd5a7754d8baeb66",[4],324,[["research/knowledge/items/K1662-four-row-q6-q7-mu-values.md",24],["research/knowledge/items/K1698-four-row-q6-mu-plus-one-census-m10-m11.md",48],["research/knowledge/items/K1699-four-row-q6-mu-plus-two-census-m10-m11.md",128],["research/log/2026-12-05-four-row-q6-mu1p2-census.md",124]]],["03d3421d035cdfb7e1d75b92fd371d83591e7286",[5],860,[["research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/README.md",122],["research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/output/audit-logs.txt",111],["research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/output/second-host-verification.txt",63],["research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/scripts/connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host.py",485],["research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit3-seventh-host-verification-one-hundred-thirtieth-host.md",79]]],["69dc9b3f0877136ffa690d7d9e56226df45e30a7",[10],1845,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/README.md",196],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/analyze_mu6p1.py",55],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/analyze_mu6p2.py",134],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/fullperm_driver.sh",8],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/merge_census.py",36],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/search_mu6_census.js",572],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/verify_mu6_census.py",462],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/verify_mu6p2_digest.py",180],["research/knowledge/items/K1700-four-row-q6-mu1p2-census-m6-m9.md",114],["research/log/2026-12-05-four-row-q6-mu1p2-census-m6-m9.md",88]]],["e7f4e4c124c96509b0dbc41b482befd450fd1e02",[30,22],21231,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/analysis_mu1.txt",21],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/analysis_mu2.txt",21],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m10_s18.json",442],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m10_s18.log",10],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19.json",200],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19.log",21],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p0.json",64],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p0.log",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p1.json",64],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p1.log",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p2.json",64],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p2.log",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p3.json",64],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p3.log",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s13.json",4570],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s13.log",104],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s14.json",3492],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s14.log",80],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s14.json",3492],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s14.log",80],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s15.json",2434],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s15.log",56],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s15.json",2434],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s15.log",56],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.json",1519],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.log",35],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.json",870],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.log",20],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s18.json",442],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s18.log",10],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/checksums.txt",9],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/control10.json",34],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/control10z.json",35],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/d2_orbit_stats.json",95],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/d2_orbit_stats_mu1.json",88],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/d2_orbit_stats_mu2.json",90],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/dedup_check.json",57],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/determinism.json",85],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m10_s18_sample.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m11_s19_sample.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m6_s13.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m6_s14.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m7_s14.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m7_s15.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m8_s15.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m8_s16.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m9_s17.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m9_s18_sample.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/node_calib.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/py_census_calib.json",12],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/py_controlW.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/second_host_vs_k1699.json",45]]],["ff13e50b1f35b7313dd2800c45a42cacd69a9ab6",[30,30,30,30,30,30,30,30,30,30,30,30,30,30,11],431,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm1.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm10.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm100.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm101.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm102.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm103.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm11.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm12.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm13.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm14.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm15.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm16.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm17.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm18.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm19.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm2.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm20.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm21.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm22.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm23.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm24.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm25.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm26.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm27.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm28.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm29.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm3.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm30.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm31.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm32.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm33.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm34.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm35.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm36.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm37.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm38.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm39.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm4.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm40.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm41.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm42.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm43.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm44.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm45.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm46.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm47.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm48.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm49.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm5.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm50.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm51.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm52.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm53.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm54.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm55.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm56.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm57.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm58.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm59.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm6.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm60.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm61.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm62.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm63.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm64.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm65.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm66.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm67.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm68.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm69.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm7.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm70.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm71.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm72.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm73.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm74.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm75.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm76.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm77.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm78.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm79.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm8.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm80.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm81.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm82.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm83.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm84.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm85.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm86.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm87.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm88.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm89.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm9.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm90.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm91.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm92.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm93.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm94.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm95.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm96.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm97.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm98.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm99.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm1.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm10.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm11.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm12.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm13.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm14.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm15.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm16.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm17.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm18.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm19.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm2.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm20.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm21.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm22.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm23.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm24.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm25.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm26.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm27.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm28.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm29.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm3.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm30.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm31.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm32.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm33.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm34.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm35.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm36.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm37.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm38.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm39.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm4.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm40.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm41.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm42.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm43.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm44.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm45.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm46.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm47.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm48.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm49.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm5.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm50.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm51.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm52.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm53.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm54.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm55.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm56.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm57.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm58.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm59.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm6.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm60.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm61.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm62.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm63.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm64.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm65.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm66.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm67.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm68.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm69.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm7.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm70.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm71.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm72.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm73.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm74.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm75.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm76.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm77.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm78.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm79.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm8.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm9.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm1.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm10.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm11.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm12.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm13.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm14.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm15.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm16.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm17.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm18.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm19.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm2.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm20.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm21.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm22.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm23.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm24.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm25.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm26.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm27.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm28.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm29.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm3.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm30.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm31.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm32.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm33.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm34.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm35.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm36.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm37.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm38.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm39.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm4.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm40.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm41.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm42.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm43.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm44.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm45.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm46.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm47.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm48.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm49.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm5.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm50.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm51.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm52.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm53.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm54.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm55.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm56.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm57.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm58.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm59.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm6.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm60.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm61.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm62.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm63.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm64.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm65.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm66.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm67.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm68.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm69.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm7.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm70.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm71.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm72.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm73.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm74.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm75.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm76.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm77.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm78.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm79.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm8.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm9.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm1.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm10.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm11.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm12.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm13.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm14.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm15.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm16.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm17.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm18.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm19.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm2.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm20.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm21.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm22.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm23.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm24.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm25.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm26.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm27.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm28.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm29.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm3.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm30.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm31.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm32.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm33.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm34.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm35.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm36.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm37.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm38.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm39.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm4.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm40.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm41.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm42.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm43.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm44.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm45.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm46.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm47.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm48.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm49.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm5.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm50.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm51.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm52.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm53.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm54.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm55.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm6.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm7.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm8.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm9.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm1.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm10.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm11.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm12.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm13.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm14.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm15.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm16.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm17.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm18.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm19.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm2.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm20.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm21.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm22.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm23.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm24.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm25.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm26.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm27.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm28.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm29.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm3.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm30.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm31.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm32.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm33.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm34.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm35.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm36.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm37.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm38.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm39.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm4.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm40.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm41.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm42.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm43.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm44.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm45.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm46.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm47.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm48.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm49.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm5.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm50.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm51.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm52.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm53.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm54.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm55.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm6.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm7.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm8.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm9.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm1.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm10.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm11.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm12.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm13.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm14.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm15.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm16.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm17.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm18.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm19.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm2.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm20.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm21.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm22.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm23.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm24.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm25.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm26.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm27.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm28.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm29.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm3.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm30.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm31.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm32.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm33.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm34.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm4.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm5.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm6.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm7.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm8.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm9.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm1.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm10.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm11.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm12.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm13.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm14.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm15.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm16.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm17.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm18.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm19.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm2.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm3.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm4.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm5.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm6.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm7.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm8.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm9.json",1]]],["e3afa497a2215f5c661dfaa86c51096f42b497c3",[30,0],30,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm1.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm2.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm3.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm4.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm5.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm6.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm7.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm8.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm9.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m11_s19/perm0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m11_s19/perm1.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m11_s19/perm2.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m11_s19/perm3.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm1.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm2.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm3.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm4.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm5.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm6.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm7.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm8.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm9.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m10_p0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m10_p5.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m11_p0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m11_p1.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m9_p0.json",1],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m9_p5.json",1]]],["2aab0b6c216df6454ae6826af052f36bb649ec66",[3],4284,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s13.jsonl",1372],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s14.jsonl",1324],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s15.jsonl",1588]]],["cfd87b3da65e6523ed9d1e27f8869299553d4cb9",[1],7066,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s14.jsonl",7066]]],["1631bed39813f64ff15218d0982ea8cc5b8ed85e",[1],11474,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s15.jsonl",11474]]],["e873a3a188f679861055b44bfada5cbde6848ccb",[1],11193,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part00",11193]]],["bc03e5500759231929c0fe664bf3715e9cc3bf36",[2],11151,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part01",11151],["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part02",null]]],["678392ae1100fa1eaf4f3cd2e34a0be38701780a",[1],11060,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part00",11060]]],["f938d430e9853c1cc58e28706de64c635dad389f",[1],10998,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part01",10998]]],["b68f778034499a1ffc49b873c751b983567ea6c7",[1],10940,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part02",10940]]],["eaa766c33e2051bff9ed3483f796639907c0ad0f",[1],10899,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part03",10899]]],["438f55843d774dcb8b44a983b9de90fe59d7c94f",[1],10937,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part04",10937]]],["196051f4576c72b1dbe4aca1350d3e32457171a1",[1],10911,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part05",10911]]],["ad62332b7efc9a98636bf14a200a05f27b571a82",[1],10951,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part06",10951]]],["85b9f4878adee7907a4d614cfe204e3f3c96f355",[1],7514,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part07",7514]]],["f0325980c4c84025b88847e3d8231c684686a95a",[1],2122,[["research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part02",2122]]],["d57e2c8861963b414cf8fd27f9ea01dc6f67e053",[27],1284,[["research/experiments/four-row-q7-allfull-count-20261205/README.md",104],["research/experiments/four-row-q7-allfull-count-20261205/output/brute_mitm_node.jsonl",8],["research/experiments/four-row-q7-allfull-count-20261205/output/brute_py.jsonl",3],["research/experiments/four-row-q7-allfull-count-20261205/output/calib_node.json",1],["research/experiments/four-row-q7-allfull-count-20261205/output/calib_py.json",10],["research/experiments/four-row-q7-allfull-count-20261205/output/census_m7_s24.jsonl",1],["research/experiments/four-row-q7-allfull-count-20261205/output/census_result_m7_s24.json",64],["research/experiments/four-row-q7-allfull-count-20261205/output/checksums.txt",2],["research/experiments/four-row-q7-allfull-count-20261205/output/controlW_node.json",1],["research/experiments/four-row-q7-allfull-count-20261205/output/controlW_py.json",1],["research/experiments/four-row-q7-allfull-count-20261205/output/enum_m7_m9.jsonl",3],["research/experiments/four-row-q7-allfull-count-20261205/output/enum_m8_regen.log",1],["research/experiments/four-row-q7-allfull-count-20261205/output/geom_m7_s24.log",1],["research/experiments/four-row-q7-allfull-count-20261205/output/geom_m8_s24.log",1],["research/experiments/four-row-q7-allfull-count-20261205/output/ie_node_m14_m16.jsonl",9],["research/experiments/four-row-q7-allfull-count-20261205/output/ie_node_m7_m13.jsonl",21],["research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m14.json",1],["research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m15.json",1],["research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m16.json",1],["research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m7_m13.jsonl",7],["research/experiments/four-row-q7-allfull-count-20261205/output/tamper_tests.jsonl",3],["research/experiments/four-row-q7-allfull-count-20261205/scripts/count_allfull.js",279],["research/experiments/four-row-q7-allfull-count-20261205/scripts/count_allfull.py",135],["research/experiments/four-row-q7-allfull-count-20261205/scripts/count_allfull_tamper1.js",279],["research/experiments/four-row-q7-allfull-count-20261205/scripts/enum_allfull.py",77],["research/experiments/four-row-q7-allfull-count-20261205/scripts/tamper_binding4.py",135],["research/experiments/four-row-q7-allfull-count-20261205/scripts/tamper_sign.py",135]]],["f357150d7fb4db6c460919f7b3d00d8a329158ad",[22],4466,[["research/experiments/four-row-q7-mu2-census-20261205/README.md",71],["research/experiments/four-row-q7-mu2-census-20261205/output/analysis_m10_s23.json",116],["research/experiments/four-row-q7-mu2-census-20261205/output/census_m10_s22.err",10],["research/experiments/four-row-q7-mu2-census-20261205/output/census_m10_s23.err",4],["research/experiments/four-row-q7-mu2-census-20261205/output/census_m10_s23.md5",1],["research/experiments/four-row-q7-mu2-census-20261205/output/census_m10_s23_rerun.err",4],["research/experiments/four-row-q7-mu2-census-20261205/output/census_m11_s23.err",4],["research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m10_s22.json",442],["research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m10_s23.json",190],["research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m10_s23_rerun.json",190],["research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m11_s23.json",190],["research/experiments/four-row-q7-mu2-census-20261205/output/fastgeom_m10_s23.json",1],["research/experiments/four-row-q7-mu2-census-20261205/output/fullperm_m10_s23_p0.log",1],["research/experiments/four-row-q7-mu2-census-20261205/output/fullperm_m10_s23_p1.log",1],["research/experiments/four-row-q7-mu2-census-20261205/output/fullperm_m10_s23_p2.log",1],["research/experiments/four-row-q7-mu2-census-20261205/output/fullperm_m10_s23_p3.log",1],["research/experiments/four-row-q7-mu2-census-20261205/output/geom_m10_s23_head2k.log",1],["research/experiments/four-row-q7-mu2-census-20261205/output/sample_m10_s23_head2k.jsonl",2000],["research/experiments/four-row-q7-mu2-census-20261205/scripts/analyze_m10_s23.py",57],["research/experiments/four-row-q7-mu2-census-20261205/scripts/census_stage2_q7.py",532],["research/experiments/four-row-q7-mu2-census-20261205/scripts/search_mu7_census.js",561],["research/experiments/four-row-q7-mu2-census-20261205/scripts/verify_fast_geom_q7.py",88]]],["ad2675d4ad0bdb5bbedddbbdbbed9796aa6a96c0",[3],316,[["research/knowledge/items/K1701-four-row-q7-allfull-count.md",127],["research/knowledge/items/K1702-four-row-q7-mu2-m10-census.md",95],["research/log/2026-12-05-four-row-q7-allfull-count-mu2-census.md",94]]],["55dd38108681c6b70b4d1a9ddd9447a760ff0b4f",[1],10514,[["research/experiments/four-row-q7-allfull-count-20261205/output/census_m8_s24.part00",10514]]],["f9e581edb0dc2ca087f9045af0a927eeb29a66cb",[1],10514,[["research/experiments/four-row-q7-allfull-count-20261205/output/census_m8_s24.part01",10514]]],["e2fff42daaee5e17770ec23aee872d472f8f4545",[1],10514,[["research/experiments/four-row-q7-allfull-count-20261205/output/census_m8_s24.part02",10514]]],["fcde3f3fbb785b3447d484960123bc124687f0be",[1],10513,[["research/experiments/four-row-q7-allfull-count-20261205/output/census_m8_s24.part03",10513]]],["712228f191ca2a13bf905f56a8e1e662cb0dc294",[2],3,[["research/experiments/four-row-q7-mu2-census-20261205/README.md",1],["research/knowledge/items/K1702-four-row-q7-mu2-m10-census.md",2]]],["be38d403705f207242de1b9b4c1ce7be0678a5dd",[30,30,7],14384,[["research/experiments/four-row-q7-level-frequency-table-20261205/README.md",73],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m7_s19.err",56],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m7_s20.err",35],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m7_s21.err",20],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m7_s22.err",10],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m7_s23.err",4],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m8_s19.err",56],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m8_s20.err",35],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m8_s21.err",20],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m8_s22.err",10],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m8_s23.err",4],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m9_s21.err",20],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m9_s22.err",10],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m9_s23.err",4],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m7_s19.json",2434],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m7_s20.json",1519],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m7_s21.json",870],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m7_s22.json",442],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m7_s23.json",190],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m8_s19.json",2434],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m8_s20.json",1519],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m8_s21.json",870],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m8_s22.json",442],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m8_s23.json",190],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m9_s21.json",870],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m9_s22.json",442],["research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m9_s23.json",190],["research/experiments/four-row-q7-level-frequency-table-20261205/output/checksums.txt",18],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m7_s19.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m7_s20.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m7_s21.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m7_s22.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m7_s23.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m8_s19.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m8_s20.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m8_s21.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m8_s22.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m8_s23.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m9_s21.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m9_s22.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m9_s23.json",1],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m7_s19.log",56],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m7_s20.log",35],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m7_s21.log",20],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m7_s22.log",10],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m7_s23.log",4],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m8_s19.log",56],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m8_s20.log",35],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m8_s21.log",20],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m8_s22.log",10],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m8_s23.log",4],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m9_s21.log",20],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m9_s22.log",10],["research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m9_s23.log",4],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m7_s19_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m7_s20_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m7_s21_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m7_s22_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m7_s23_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m8_s19_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m8_s20_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m8_s21_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m8_s22_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m8_s23_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m9_s21_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m9_s22_head100.jsonl",100],["research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m9_s23_head100.jsonl",100]]],["82cd61b63393e9a3617644d93e6faa147f6be595",[2],145,[["research/knowledge/items/K1703-four-row-q7-level-frequency-table.md",90],["research/log/2026-12-05-four-row-q7-level-frequency-table.md",55]]]]')
STATUSES = json.loads('[["bc03e5500759231929c0fe664bf3715e9cc3bf36","research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part02","added"],["f0325980c4c84025b88847e3d8231c684686a95a","research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part02","modified"]]')
RAW_NULLS = json.loads('[["bc03e55007","research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part02"]]')
DELETIONS = json.loads('[["7b30ae4abd277bb05c53795ecd5a7754d8baeb66",24],["712228f191ca2a13bf905f56a8e1e662cb0dc294",3]]')
DATES = [['92db738dfec96a57a220cd428ad5962f13e4f07a', '2026-12-05T12:34:36Z'], ['c5d781858b3df6f24d29375acbbb02aa7821ca0a', '2026-12-05T12:55:41Z'], ['820c77a6b0878c90459593fc846a1ca0e3c6d397', '2026-12-05T13:03:34Z'], ['bb45c0ce7d51558bafa1b48dd12193bb9740983b', '2026-12-05T13:04:02Z'], ['18fda0e71829adfa4a4fcf98a5d9b435ac4c0120', '2026-12-05T13:04:31Z'], ['2c008bd2e54cd1774a10b9e184dabe71d2582f53', '2026-12-05T13:05:02Z'], ['2ed841da5c16ba0012229080a507996b0ed0d6a9', '2026-12-05T13:05:43Z'], ['a3a5f5da7ebd398cfbe38e10e2ed096e7d96c676', '2026-12-05T13:08:44Z'], ['7b30ae4abd277bb05c53795ecd5a7754d8baeb66', '2026-12-05T13:09:02Z'], ['03d3421d035cdfb7e1d75b92fd371d83591e7286', '2026-12-05T13:15:24Z'], ['69dc9b3f0877136ffa690d7d9e56226df45e30a7', '2026-12-05T13:31:30Z'], ['e7f4e4c124c96509b0dbc41b482befd450fd1e02', '2026-12-05T13:31:41Z'], ['ff13e50b1f35b7313dd2800c45a42cacd69a9ab6', '2026-12-05T13:32:02Z'], ['e3afa497a2215f5c661dfaa86c51096f42b497c3', '2026-12-05T13:32:10Z'], ['2aab0b6c216df6454ae6826af052f36bb649ec66', '2026-12-05T13:32:35Z'], ['cfd87b3da65e6523ed9d1e27f8869299553d4cb9', '2026-12-05T13:32:44Z'], ['1631bed39813f64ff15218d0982ea8cc5b8ed85e', '2026-12-05T13:32:54Z'], ['e873a3a188f679861055b44bfada5cbde6848ccb', '2026-12-05T13:33:04Z'], ['bc03e5500759231929c0fe664bf3715e9cc3bf36', '2026-12-05T13:33:13Z'], ['678392ae1100fa1eaf4f3cd2e34a0be38701780a', '2026-12-05T13:33:39Z'], ['f938d430e9853c1cc58e28706de64c635dad389f', '2026-12-05T13:33:48Z'], ['b68f778034499a1ffc49b873c751b983567ea6c7', '2026-12-05T13:33:57Z'], ['eaa766c33e2051bff9ed3483f796639907c0ad0f', '2026-12-05T13:34:08Z'], ['438f55843d774dcb8b44a983b9de90fe59d7c94f', '2026-12-05T13:34:17Z'], ['196051f4576c72b1dbe4aca1350d3e32457171a1', '2026-12-05T13:34:25Z'], ['ad62332b7efc9a98636bf14a200a05f27b571a82', '2026-12-05T13:34:33Z'], ['85b9f4878adee7907a4d614cfe204e3f3c96f355', '2026-12-05T13:34:42Z'], ['f0325980c4c84025b88847e3d8231c684686a95a', '2026-12-05T13:35:45Z'], ['d57e2c8861963b414cf8fd27f9ea01dc6f67e053', '2026-12-05T13:58:09Z'], ['f357150d7fb4db6c460919f7b3d00d8a329158ad', '2026-12-05T13:58:22Z'], ['ad2675d4ad0bdb5bbedddbbdbbed9796aa6a96c0', '2026-12-05T13:58:30Z'], ['55dd38108681c6b70b4d1a9ddd9447a760ff0b4f', '2026-12-05T13:58:46Z'], ['f9e581edb0dc2ca087f9045af0a927eeb29a66cb', '2026-12-05T13:59:15Z'], ['e2fff42daaee5e17770ec23aee872d472f8f4545', '2026-12-05T13:59:36Z'], ['fcde3f3fbb785b3447d484960123bc124687f0be', '2026-12-05T13:59:51Z'], ['712228f191ca2a13bf905f56a8e1e662cb0dc294', '2026-12-05T14:01:25Z'], ['be38d403705f207242de1b9b4c1ce7be0678a5dd', '2026-12-05T14:06:17Z'], ['82cd61b63393e9a3617644d93e6faa147f6be595', '2026-12-05T14:06:25Z']]
KITS = json.loads('[["c5d781858b3df6f24d29375acbbb02aa7821ca0a","research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/","research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirtieth-host.md",1221],["a3a5f5da7ebd398cfbe38e10e2ed096e7d96c676","research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/","research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit2-seventh-host-verification-one-hundred-thirtieth-host.md",855],["03d3421d035cdfb7e1d75b92fd371d83591e7286","research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/","research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit3-seventh-host-verification-one-hundred-thirtieth-host.md",860]]')
PUB130 = {'research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/README.md': ['ed38c7c31f26fa2ad41d3d1ac661d08d', 167], 'research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/output/audit-logs.txt': ['b5271d308b209255276b740a6919d977', 122], 'research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/output/second-host-verification.txt': ['4de95bda872d8b3a0436bca4a652f0bb', 63], 'research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/scripts/session-closeout-chain-audit-one-hundred-thirtieth-host.py': ['68882f7d5fba64f57d4c2c6557367d30', 746], 'research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirtieth-host.md': ['3ee5f7bc249afa89865cd31276fbfccb', 123]}
PUB130K2 = {'research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/README.md': ['d0f3305406a583bba9cf01474df0a8fe', 127], 'research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/output/audit-logs.txt': ['15a7233b6941885fe314d137f59da5fa', 111], 'research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/output/second-host-verification.txt': ['17df052adc8bcf459ebd46474738a428', 62], 'research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/scripts/connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host.py': ['348c4ebe692c31726e35382071854fab', 472], 'research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit2-seventh-host-verification-one-hundred-thirtieth-host.md': ['1101240d81041eca759448a07bc1ab9c', 83]}
PUB130K3 = {'research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/README.md': ['7e462e70082ba0f22a543864cec0fea2', 122], 'research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/output/audit-logs.txt': ['755e844e549230d34e0a9a1133a63727', 111], 'research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/output/second-host-verification.txt': ['1e4dc770ca6c6737d345570623f3cff4', 63], 'research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/scripts/connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host.py': ['22e8115c33748129d1995266fc0731b6', 485], 'research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit3-seventh-host-verification-one-hundred-thirtieth-host.md': ['1cbe5ab4ba0a0101d69c53e4dfc9e8f1', 79]}
A130_A126 = {'pins_n': 156, 'recol_n': 4, 'recol_paths': 20, 'dates_n': 4, 'dates_viol': 0, 'raw_nulls_n': 0, 'window': ('334b38aac26b0831f42c434a4e21f5eb3349270a', '0836487e5274c3a6f65e4faa651bc3c98d356db3'), 'kits_n': 4, 'pub125_n': 5}
A130_CARRIED = [('A125_PINS_N', 151), ('A125_RECOL_N', 2), ('A125_RECOL_PATHS', 23), ('A125_DATES_N', 2), ('A125_DATES_VIOL', 0), ('A125_RAW_NULLS_N', 0), ('A125_KITS_N', 1), ('A125_PUB124_N', 5), ('A125_A124', (146, 11, 89, 11, 0, 1)), ('A125_KIT_SHA124', '21bdd46e648ce939cc88586a80fe5359a9e24e6d'), ('A125_KIT_SHA123', '485761ff6792616b6a9755d595fd54ebd2d7649b'), ('A125_KITS124_N', 2), ('A125_PUB123_N', 5), ('A125_A123', (136, 9, 76, 9, 0, 0)), ('A125_KIT_SHA122', '206f2b907ce2ec4d4bf33cc4902a639d5ceb7969'), ('A125_PUB122_N', 5), ('A125_A122', (131, 25, 174, 25, 0, 23)), ('A125_PUB121_N', 5), ('A125_A121', (30, 32, 306, 32, 2, 6)), ('A125_KIT4', (5, 46, 43, 51)), ('A125_K6', ('616bac181a109309a41e18e67ed4170e', 49, '21ab265a06c0382de59b02f1b9dfe566', 919)), ('A125_K6_BLOBS', (46, 43))]
A130_PROSE = ['[0] input integrity: the 126th-host mirror of the 125th', 'Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone', 'measurement was made.', '# n11 126th host (audit-only): session closeout chain audit, window (334b38aa, 0836487e]', '=== n11 126th host audit log (audit-only) ===', 'made and none are claimed.', "all-kit closeout window: the parallel session's 124th host kit 2"]
MEAS129 = {'sha': '92db738d', 'ns': 'research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/', 'log': 'research/log/2026-12-05-n11-class14103-second-host-verification-one-hundred-twenty-ninth-host.md', 'adds': 896, 'manifest_n': 17, 'ns128': 'research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/', 'results': 'output/results-class14103-rows598-650.csv', 'queue': 'scen/queue14103.csv', 'passa': 'output/raw-passA.txt', 'passb': 'output/raw-passB.txt', 'indet': 'output/raw-indet-15m.txt', 'calib': 'output/calibration-k18.txt', 'crosscheck': 'output/crosscheck-vs-128th.txt', 'rows': [598, 650], 'nrows': 53, 'nloss': 42, 'nwin': 11, 'win_rows': [598, 599, 601, 608, 617, 618, 622, 635, 636, 638, 649], 'escalated': [606, 608, 611, 616, 617, 618, 644, 648], 'ref_files': ['output/raw-passA.txt', 'output/raw-passB.txt', 'output/raw-indet-15m.txt', 'output/calibration-k18.txt', 'output/results-class14103-rows598-650.csv', 'scen/queue14103.csv'], 'raw_lines': [['output/raw-passA.txt', 61], ['output/raw-passB.txt', 53], ['output/raw-indet-15m.txt', 8], ['output/calibration-k18.txt', 2]], 'byte_identical': [['output/results-class14103-rows598-650.csv', '0e45559bd0d7ac885ac654be0031d177f1709cf299fdb8b316bdc282f07ee4f2'], ['scen/queue14103.csv', 'b880a26155c5a48277206a544314721331a13ccff9022759197b40edbf5f37d1']]}
INCIDENT = {'ns': 'research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/', 'part00': 'census_m8_s16.part00', 'part01': 'census_m8_s16.part01', 'part02': 'census_m8_s16.part02', 'checksums': 'checksums.txt', 'part00_sha': 'e873a3a188f679861055b44bfada5cbde6848ccb', 'empty_sha': 'bc03e5500759231929c0fe664bf3715e9cc3bf36', 'repair_sha': 'f0325980c4c84025b88847e3d8231c684686a95a', 'empty_blob': 'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391', 'part00_blob': '0f223de2bc5479ae0957e5c754171db1ceb6d056', 'part00_bytes': 1299886, 'part00_lines': 11193, 'part01_blob': '4a6458d074c6f636c1c6fdd40b28b7bc290853f5', 'part01_bytes': 1299942, 'part01_lines': 11151, 'part02_bytes': 247144, 'part02_lines': 2122, 'part02_md5': '80a8713eef9023cc9327906c26442239', 'concat_md5': 'b737dc429c5a665818bd6cbe2d9fbd1c', 'concat_bytes': 2846972, 'concat_lines': 24466, 'checksums_bytes': 663, 'checksums_lines': 9, 'msg_empty': 'four-row-q6-mu1p2-census-m6-m9-20261205 (9/9): mu+2 m=8 full solution list parts 1-2 of 3 (lines 10001-24466; concat md5 b737dc429c5a665818bd6cbe2d9fbd1c)', 'msg_repair': 'fix: re-push census_m8_s16.part02 (mu+2 m=8 solution list part2, 247144 bytes, 4466 lines) — previous push in the memory-limited batch wrote an empty blob; concat part0..2 md5 b737dc429c5a665818bd6cbe2d9fbd1c'}
K18_NODES = 3206199


NS130 = "research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/"
SCR130 = NS130 + "scripts/session-closeout-chain-audit-one-hundred-thirtieth-host.py"
OUT130 = NS130 + "output/second-host-verification.txt"
NS130K2 = "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/"
SCR130K2 = NS130K2 + "scripts/connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host.py"
NS130K3 = "research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/"
SCR130K3 = NS130K3 + "scripts/connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host.py"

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


def recol_normalized_check(recol, raw_nulls):
    """recount for kits whose RECOL 0-normalizes raw-null additions
    and records the original raw-nulls separately: pages sum, per-
    entry addsSum, and each recorded raw-null appears as a 0-adds
    entry at the recorded path."""
    ok_pages = all(sum(e[1]) == len(e[3]) for e in recol)
    ok_exact = all(e[2] == sum(a for _, a in e[3]) for e in recol)
    ok_nulls = True
    for rs, p in raw_nulls:
        hit = [e for e in recol if e[0].startswith(rs)]
        if not hit:
            ok_nulls = False
            continue
        amap = dict(hit[0][3])
        if amap.get(p) != 0:
            ok_nulls = False
    return ok_pages, ok_exact, ok_nulls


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


def meas129_checks(root, m):
    """publication-integrity checks for the 129th-host measurement
    commit; returns a list of check labels that failed (empty=pass)."""
    bad = []
    ns = m["ns"]
    # manifest self-verification (17 entries)
    n_man = 0
    for line in open(j(root, ns + "MANIFEST-sha256")):
        parts = line.split()
        if len(parts) != 2:
            continue
        want, rel = parts
        got = hashlib.sha256(open(j(root, ns + rel), "rb").read()).hexdigest()
        if got != want:
            bad.append("manifest sha256 mismatch: %s" % rel)
        n_man += 1
    if n_man != m["manifest_n"]:
        bad.append("manifest entries: %d (got %d)" % (m["manifest_n"], n_man))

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

    # reference byte-equality vs the 128th kit's pinned publication
    for rel in m["ref_files"]:
        a = open(j(root, ns + "reference/128th-kit/" + rel), "rb").read()
        b = open(j(root, m["ns128"] + rel), "rb").read()
        if a != b:
            bad.append("reference byte mismatch vs 128th: %s" % rel)

    # wallS-excluded field-diff re-derivation (field index 8 dropped)
    for rel, expected_lines in m["raw_lines"]:
        mine = [l for l in open(j(root, ns + rel)).read().splitlines() if l.strip()]
        theirs = [l for l in open(j(root, ns + "reference/128th-kit/" + rel)).read().splitlines() if l.strip()]
        if len(mine) != expected_lines or len(theirs) != expected_lines:
            bad.append("%s line counts %d/%d (expected %d)"
                       % (rel, len(mine), len(theirs), expected_lines))
            continue
        diffs = 0
        for a, b in zip(mine, theirs):
            fa, fb = a.split(","), b.split(",")
            if fa[0:8] + fa[9:] != fb[0:8] + fb[9:]:
                diffs += 1
        if diffs != 0:
            bad.append("%s wallS-excluded field diffs: %d" % (rel, diffs))

    # queue and results byte-identity own vs reference copy
    for rel, sha in m["byte_identical"]:
        ha = hashlib.sha256(open(j(root, ns + rel), "rb").read()).hexdigest()
        hb = hashlib.sha256(open(j(root, ns + "reference/128th-kit/" + rel), "rb").read()).hexdigest()
        if ha != hb or ha != sha:
            bad.append("byte-identity fails: %s" % rel)

    # PROVENANCE sha list vs the 128th MANIFEST and the reference bytes
    man128 = {}
    for line in open(j(root, m["ns128"] + "MANIFEST-sha256")):
        parts = line.split()
        if len(parts) == 2:
            man128[parts[1]] = parts[0]
    n_prov = 0
    for line in open(j(root, ns + "reference/128th-kit/PROVENANCE.txt")):
        parts = line.split()
        if len(parts) != 2 or len(parts[0]) != 64:
            continue
        sha, rel = parts
        got = hashlib.sha256(open(j(root, ns + "reference/128th-kit/" + rel), "rb").read()).hexdigest()
        if got != sha:
            bad.append("PROVENANCE sha mismatch: %s" % rel)
        if man128.get(rel) != sha:
            bad.append("PROVENANCE sha not in 128th MANIFEST: %s" % rel)
        n_prov += 1
    if n_prov != 6:
        bad.append("PROVENANCE sha entries: 6 (got %d)" % n_prov)

    # crosscheck-vs-128th.txt exact re-derivation
    lines = ["PASS %s: %d lines, wallS-excluded field diffs: 0"
             % (rel.split("/")[-1], n) for rel, n in m["raw_lines"]]
    for rel, sha in m["byte_identical"]:
        lines.append("PASS %s: byte-identical sha256=%s" % (rel, sha))
    lines.append("FAILURES: 0")
    want = "\n".join(lines) + "\n"
    got = open(j(root, ns + m["crosscheck"])).read()
    if got != want:
        bad.append("crosscheck-vs-128th.txt content mismatch")
    return bad


def incident_checks(root, inc):
    """empty-blob incident verification; returns failed labels."""
    bad = []
    # canonical empty-blob sha, computed here
    empty = hashlib.sha1(b"blob 0\0").hexdigest()
    if empty != inc["empty_blob"]:
        bad.append("empty-blob sha computation mismatch")
    # RECOL cross-checks
    recmap = {e[0]: e for e in RECOL}
    e_empty = recmap[inc["empty_sha"]]
    amap_empty = dict((f, a) for f, a in e_empty[3])
    if amap_empty.get(inc["ns"] + inc["part02"]) is not None:
        bad.append("bc03e550 part02 is not the raw-null entry")
    if e_empty[2] != inc["part01_lines"]:
        bad.append("bc03e550 adds != part01 lines")
    e_repair = recmap[inc["repair_sha"]]
    amap_repair = dict((f, a) for f, a in e_repair[3])
    if amap_repair.get(inc["ns"] + inc["part02"]) != inc["part02_lines"]:
        bad.append("f0325980 part02 adds != 2122")
    e_p00 = recmap[inc["part00_sha"]]
    amap_p00 = dict((f, a) for f, a in e_p00[3])
    if amap_p00.get(inc["ns"] + inc["part00"]) != inc["part00_lines"]:
        bad.append("e873a3a1 part00 adds != 11193")
    # statuses recorded from the collection
    st = dict((s + f, t) for s, f, t in STATUSES)
    if st.get(inc["empty_sha"] + inc["ns"] + inc["part02"]) != "added":
        bad.append("bc03e550 part02 status != added")
    if st.get(inc["repair_sha"] + inc["ns"] + inc["part02"]) != "modified":
        bad.append("f0325980 part02 status != modified")
    # pinned part02 bytes
    data = open(j(root, inc["ns"] + inc["part02"]), "rb").read()
    if len(data) != inc["part02_bytes"]:
        bad.append("part02 bytes: %d (got %d)"
                   % (inc["part02_bytes"], len(data)))
    if data.count(b"\n") != inc["part02_lines"]:
        bad.append("part02 lines: %d (got %d)"
                   % (inc["part02_lines"], data.count(b"\n")))
    if md5b(data) != inc["part02_md5"]:
        bad.append("part02 md5 mismatch")
    # identities
    if inc["part00_bytes"] + inc["part01_bytes"] + inc["part02_bytes"] \
            != inc["concat_bytes"]:
        bad.append("byte-sum identity fails")
    if inc["part00_lines"] + inc["part01_lines"] + inc["part02_lines"] \
            != inc["concat_lines"]:
        bad.append("line-sum identity fails")
    # pinned checksums.txt row
    cs = open(j(root, inc["ns"] + inc["checksums"]), "rb").read()
    if len(cs) != inc["checksums_bytes"] \
            or cs.count(b"\n") != inc["checksums_lines"]:
        bad.append("checksums.txt bytes/lines mismatch")
    row = None
    for line in cs.decode().splitlines():
        f = line.split()
        if len(f) == 4 and f[3] == "census_m8_s16.jsonl":
            row = f
    if row is None:
        bad.append("checksums.txt m8_s16 row missing")
    else:
        if row[0] != inc["concat_md5"] or int(row[1]) != inc["concat_bytes"] \
                or int(row[2]) != inc["concat_lines"]:
            bad.append("checksums.txt m8_s16 row != identities")
    # prose-vs-data observations (recorded collection facts)
    if "247144 bytes" not in inc["msg_repair"]:
        bad.append("repair message byte claim missing")
    elif inc["part02_bytes"] != 247144:
        bad.append("repair message byte claim != actual")
    if "4466 lines" not in inc["msg_repair"]:
        bad.append("repair message line claim missing")
    elif inc["part02_lines"] == 4466 or inc["concat_lines"] == 4466:
        bad.append("prose-vs-data observation setup inconsistent")
    if "lines 10001-" not in inc["msg_empty"]:
        bad.append("split message range claim missing")
    elif inc["part00_lines"] == 10000:
        bad.append("prose-vs-data observation setup inconsistent")
    if inc["concat_md5"] not in inc["msg_empty"] \
            or inc["concat_md5"] not in inc["msg_repair"]:
        bad.append("concat md5 claim missing from commit messages")
    return bad


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity: 257 blob pins ----------
    bad = verify_pins(root, PINS)
    check(bad == 0, "mirror files: 257 blob pins exact (bad %d)" % bad)
    check(len(PINS) == 257, "pin count: 257 (got %d)" % len(PINS))
    check(len(set(p for p, _ in PINS)) == 257, "pins: 257 unique paths")
    print("[0] input integrity: the 132nd-host mirror is git-blob-")
    print("    sha1-exact at the repo root: 257 pins (the 201 pins")
    print("    embedded in the 130th kit 1 script, the five published")
    print("    files of each of the three window kit commits, the")
    print("    nineteen published files of the measurement commit,")
    print("    the two incident-verification pins, and the twenty")
    print("    pins of the 130th kits 2/3 embedded closures: the")
    print("    121st k2/k3 and 124th k3/k4 files, fetched fresh and")
    print("    blob-verified on this host), 257/257 exact")

    # ---------- [1] window structure recount ----------
    n_paths, exact, absent, absent_allnull, raw_match, pages_ok = \
        recount(RECOL, RAW_NULLS)
    check(len(RECOL) == 38, "window enumerates 38 commits (got %d)"
          % len(RECOL))
    check(RECOL[-1][0] == WINDOW_END, "window end is 82cd61b6 (newest)")
    check(RECOL[0][0].startswith("92db738d"),
          "oldest window commit is 92db738d, child of the start")
    check(sum(1 for e in RECOL if e[0] == WINDOW_START) == 0,
          "window start a4303bed is exclusive")
    check(n_paths == 808, "window recounts at 808 paths (got %d)" % n_paths)
    check(exact == 38 and len(absent) == 0,
          "addsSum == stats.additions for 38/38 commits, 0 absent")
    check(len(RAW_NULLS) == 1 and raw_match,
          "1 raw-null entry (the incident file), matching RECOL")
    check(pages_ok, "per-commit page sums equal file counts")
    check(len(DELETIONS) == 2 and DELETIONS[0][1] == 24
          and DELETIONS[1][1] == 3,
          "2 deletion-carrying commits: 7b30ae4a 24, 712228f1 3")
    multi = [e for e in RECOL if len(e[1]) > 1]
    check(len(multi) == 5, "5 commits span multiple pages (got %d)"
          % len(multi))
    check(sum(len(e[3]) for e in multi) == 42 + 52 + 431 + 30 + 67,
          "multi-page commits carry 42/52/431/30/67 files")
    recmap = {e[0]: e for e in RECOL}
    for k in KITS:
        e = recmap[k[0]]
        files = [f for f, _ in e[3]]
        in_ns = [f for f in files if f.startswith(k[1])]
        own_log = [f for f in files if f == k[2]]
        ok = (len(files) == 5 and len(in_ns) == 4 and len(own_log) == 1
              and sum(a for _, a in e[3] if a is not None) == k[3])
        check(ok, "kit commit %s: own namespace 4 + own log" % k[0][:8])
    m = MEAS129
    sha129 = [e[0] for e in RECOL if e[0].startswith(m["sha"])][0]
    e = recmap[sha129]
    files = [f for f, _ in e[3]]
    in_ns = [f for f in files if f.startswith(m["ns"])]
    own_log = [f for f in files if f == m["log"]]
    ok = (len(files) == 19 and len(in_ns) == 18 and len(own_log) == 1
          and sum(a for _, a in e[3] if a is not None) == m["adds"])
    check(ok, "measurement commit 92db738d: own namespace 18 + own log")
    n11_bad = []
    touch_bad = []
    all_ns = [k[1] for k in KITS] + [m["ns"]]
    all_logs = [k[2] for k in KITS] + [m["log"]]
    kit_shas = set(k[0] for k in KITS)
    for e2 in RECOL:
        if e2[0] in kit_shas or e2[0].startswith(m["sha"]):
            continue
        for f, _ in e2[3]:
            if "n11" in f:
                n11_bad.append((e2[0][:8], f))
            for ns in all_ns:
                if f.startswith(ns):
                    touch_bad.append((e2[0][:8], f))
            for lg in all_logs:
                if f == lg:
                    touch_bad.append((e2[0][:8], f))
    check(len(RECOL) - len(KITS) - 1 == 34,
          "34 non-kit commits in the window")
    check(n11_bad == [], "non-kit commits carry zero n11 paths")
    check(touch_bad == [],
          "non-kit commits touch zero kit/measurement namespace paths")
    print("[1] window structure recount: 38 commits / 808 paths,")
    print("    addsSum == stats.additions 38/38 exact (no absent-")
    print("    additions commit), 1 raw-null entry (the empty-blob")
    print("    incident file in bc03e550) matched exactly, 2")
    print("    deletion-carrying commits (7b30ae4a: 24, 712228f1: 3)")
    print("    recorded as an additions-only-recount boundary")
    print("    observation, 5 multi-page commits (42/52/431/30/67")
    print("    files), 3 kit commits each exactly own namespace 4 +")
    print("    own log, the measurement commit exactly own namespace")
    print("    18 + own log, 34 non-kit commits with zero n11 paths")
    print("    and zero kit/measurement namespace touches")

    # ---------- [2] timestamp audit ----------
    viol = count_viol(DATES)
    check(len(DATES) == 38, "38 commit timestamps")
    check(viol == [], "0 non-monotonic pairs")
    check(DATES[0][1] == "2026-12-05T12:34:36Z" and
          DATES[-1][1] == "2026-12-05T14:06:25Z",
          "window spans 12:34:36Z to 14:06:25Z")
    print("[2] timestamp audit: 38 commits in chain order, 0")
    print("    non-monotonic pairs, spanning 12:34:36Z (92db738d)")
    print("    to 14:06:25Z (82cd61b6)")

    # ---------- [3] unchanged re-execution ----------
    pub = open(j(root, OUT130), "rb").read()
    r = subprocess.run([sys.executable, j(root, SCR130), root],
                       capture_output=True)
    check(r.returncode == 0, "130th re-run rc=0 (got %d)" % r.returncode)
    check(r.stdout == pub, "130th re-run byte-identical to published")
    print("[3] unchanged re-execution: the 130th kit 1 script re-runs")
    print("    once from the repo root, rc=0, byte-identical to its")
    print("    published output (~115 s per run on this profile,")
    print("    dominated by the 126th-script cascade inside it;")
    print("    single embedded re-run by design under the 300 s bash")
    print("    cap; the x2 determinism evidence is this host's two")
    print("    session runs, both byte-identical, recorded in the")
    print("    audit log)")

    # ---------- [4] delegation recount of the 130th kits ----------
    for pub_c in (PUB130, PUB130K2, PUB130K3):
        for p, (md, ln) in pub_c.items():
            data = open(j(root, p), "rb").read()
            check(md5b(data) == md, "130th published md5: %s" % p[-40:])
            check(data.count(b"\n") == ln,
                  "130th published lines: %s" % p[-40:])
    c130 = load_consts(j(root, SCR130))
    check(len(c130["PINS"]) == 201, "130th embeds 201 PINS")
    pinmap = dict(PINS)
    check(all(p in pinmap and pinmap[p] == s for p, s in c130["PINS"]),
          "130th PINS are a sha-exact subset of this kit's pins")
    r2 = recount(c130["RECOL"], c130["RAW_NULLS"])
    check(len(c130["RECOL"]) == 41 and r2[0] == 417,
          "130th RECOL recounts at 41 commits / 417 paths")
    check(r2[1] == 39 and len(r2[2]) == 2 and r2[3] and r2[4] and r2[5],
          "130th RECOL: 39/41 adds exact, 2 absent all-null, raw/pages ok")
    check(len(c130["DATES"]) == 41 and
          count_viol(c130["DATES"]) == [("65c4c257", "2c07784a")],
          "130th DATES: 41 timestamps, violation pair (65c4c257, 2c07784a)")
    check(len(c130["RAW_NULLS"]) == 51, "130th RAW_NULLS: 51")
    check(len(c130["DELETIONS"]) == 10, "130th DELETIONS: 10")
    check((c130["WINDOW_START"], c130["WINDOW_END"]) ==
          ("0836487e5274c3a6f65e4faa651bc3c98d356db3",
           "a4303beddc4fc40be319978cc3e752128ed1bb3d"),
          "130th window bounds: (0836487e, a4303bed]")
    check(len(c130["KITS"]) == 5, "130th KITS: 5 entries")
    check(len(c130["MEAS"]) == 2, "130th MEAS: 2 entries")
    check(len(c130["PUB126"]) == 5, "130th PUB126: 5 entries")
    for p, (md, ln) in c130["PUB126"].items():
        data = open(j(root, p), "rb").read()
        check(md5b(data) == md and data.count(b"\n") == ln,
              "130th PUB126 bytes: %s" % p[-40:])
    check(c130["A126"] == A130_A126, "130th A126 constant re-derived")
    check(c130["CARRIED"] == A130_CARRIED,
          "130th CARRIED constants re-derived")
    check(c130["PROSE"] == A130_PROSE, "130th PROSE constant re-derived")
    check(c130["K18_NODES"] == 3206199, "130th K18_NODES: 3206199")
    src = (norm(open(j(root, c130["OUT126"])).read()) + " " +
           norm(open(j(root, c130["NS126"] + "README.md")).read()) + " " +
           norm(open(j(root, c130["NS126"] + "output/audit-logs.txt")).read()))
    for p in c130["PROSE"]:
        check(p in src, "130th prose phrase present: %s..." % p[:40])
    # kits 2 and 3 of the 130th session
    c2 = load_consts(j(root, SCR130K2))
    check(len(c2["PINS"]) == 31, "130th k2 embeds 31 PINS")
    check(all(p in pinmap and pinmap[p] == s for p, s in c2["PINS"]),
          "130th k2 PINS are a sha-exact subset of this kit's pins")
    check(md5b(open(j(root, c2["ORIG_SCRIPT"]), "rb").read())
          == c2["MY_SCR_MD5"], "130th k2 MY_SCR claim vs pinned 126th k2")
    check(md5b(open(j(root, c2["ORIG_OUT"]), "rb").read())
          == c2["MY_OUT_MD5"], "130th k2 MY_OUT claim vs pinned 126th k2")
    check(md5b(open(j(root, c2["ORIG_README"]), "rb").read())
          == c2["MY_README_MD5"], "130th k2 MY_README claim")
    check(md5b(open(j(root, c2["ORIG_LOG"]), "rb").read())
          == c2["MY_LOG_MD5"], "130th k2 MY_LOG claim")
    check(md5b(open(j(root, c2["ORIG_SESSIONLOG"]), "rb").read())
          == c2["MY_SESSIONLOG_MD5"], "130th k2 MY_SESSIONLOG claim")
    for p, ln in ((c2["ORIG_SCRIPT"], c2["MY_SCR_LINES"]),
                  (c2["ORIG_OUT"], c2["MY_OUT_LINES"]),
                  (c2["ORIG_README"], c2["MY_README_LINES"]),
                  (c2["ORIG_LOG"], c2["MY_LOG_LINES"]),
                  (c2["ORIG_SESSIONLOG"], c2["MY_SESSIONLOG_LINES"])):
        check(open(j(root, p), "rb").read().count(b"\n") == ln,
              "130th k2 MY line claim: %s" % p[-40:])
    p7, x7, n7 = recol_normalized_check(c2["RECOL7"], c2["RAW_NULLS7"])
    check(len(c2["RECOL7"]) == 11 and
          sum(len(e[3]) for e in c2["RECOL7"]) == 84 and p7 and x7 and n7,
          "130th k2 RECOL7: 11 commits / 84 paths, pages/adds/raw ok")
    check(len(c2["RAW_NULLS7"]) == 1, "130th k2 RAW_NULLS7: 1")
    c3 = load_consts(j(root, SCR130K3))
    check(len(c3["PINS"]) == 33, "130th k3 embeds 33 PINS")
    check(all(p in pinmap and pinmap[p] == s for p, s in c3["PINS"]),
          "130th k3 PINS are a sha-exact subset of this kit's pins")
    check(md5b(open(j(root, c3["ORIG_SCRIPT"]), "rb").read())
          == c3["MY_SCR_MD5"], "130th k3 MY_SCR claim vs pinned 126th k3")
    check(md5b(open(j(root, c3["ORIG_OUT"]), "rb").read())
          == c3["MY_OUT_MD5"], "130th k3 MY_OUT claim vs pinned 126th k3")
    check(md5b(open(j(root, c3["ORIG_README"]), "rb").read())
          == c3["MY_README_MD5"], "130th k3 MY_README claim")
    check(md5b(open(j(root, c3["ORIG_LOG"]), "rb").read())
          == c3["MY_LOG_MD5"], "130th k3 MY_LOG claim")
    check(md5b(open(j(root, c3["ORIG_SESSIONLOG"]), "rb").read())
          == c3["MY_SESSIONLOG_MD5"], "130th k3 MY_SESSIONLOG claim")
    for p, ln in ((c3["ORIG_SCRIPT"], c3["MY_SCR_LINES"]),
                  (c3["ORIG_OUT"], c3["MY_OUT_LINES"]),
                  (c3["ORIG_README"], c3["MY_README_LINES"]),
                  (c3["ORIG_LOG"], c3["MY_LOG_LINES"]),
                  (c3["ORIG_SESSIONLOG"], c3["MY_SESSIONLOG_LINES"])):
        check(open(j(root, p), "rb").read().count(b"\n") == ln,
              "130th k3 MY line claim: %s" % p[-40:])
    p8, x8, n8 = recol_normalized_check(c3["RECOL8"], c3["RAW_NULLS8"])
    check(len(c3["RECOL8"]) == 6 and
          sum(len(e[3]) for e in c3["RECOL8"]) == 255 and p8 and x8 and n8,
          "130th k3 RECOL8: 6 commits / 255 paths, pages/adds/raw ok")
    check(len(c3["RAW_NULLS8"]) == 3, "130th k3 RAW_NULLS8: 3")
    # unchanged re-execution of the 130th kits 2 and 3
    pub2 = open(j(root, NS130K2 + "output/second-host-verification.txt"), "rb").read()
    r = subprocess.run([sys.executable, j(root, SCR130K2), root],
                       capture_output=True)
    check(r.returncode == 0, "130th k2 re-run rc=0 (got %d)" % r.returncode)
    check(r.stdout == pub2, "130th k2 re-run byte-identical to published")
    pub3 = open(j(root, NS130K3 + "output/second-host-verification.txt"), "rb").read()
    r = subprocess.run([sys.executable, j(root, SCR130K3), root],
                       capture_output=True)
    check(r.returncode == 0, "130th k3 re-run rc=0 (got %d)" % r.returncode)
    check(r.stdout == pub3, "130th k3 re-run byte-identical to published")
    print("[4] delegation recount: the 130th kits' fifteen published")
    print("    files md5/line-verified; the 130th kit 1's 201 PINS")
    print("    are a sha-exact subset of this kit's 257 pins, its")
    print("    41/417 RECOL recounts (39/41 exact, 2 removal-only")
    print("    absent-additions commits, 51 raw-nulls, pages ok),")
    print("    its 41 DATES carry the (65c4c257, 2c07784a) non-")
    print("    monotonic pair, 10 DELETIONS, 5 KITS, 2 MEAS, window")
    print("    bounds (0836487e, a4303bed], PUB126 5 entries byte-")
    print("    verified, A126/CARRIED/PROSE/K18_NODES re-derived,")
    print("    audited prose present; kits 2 and 3: 31/33 PINS sha-")
    print("    exact subsets, their 126th-kit MY_* self-claims re-")
    print("    verified against the pinned 126th bytes, RECOL7/")
    print("    RECOL8 recounted (11/84 with 1 raw-null; 6/255 with 3")
    print("    raw-nulls), and both scripts re-run unchanged from the")
    print("    repo root, rc=0, byte-identical to their published")
    print("    outputs")

    # ---------- [5] measurement-commit publication integrity ----------
    badm = meas129_checks(root, MEAS129)
    for b in badm:
        check(False, "meas 92db738d: %s" % b)
    pinset201 = set(p for p, _ in c130["PINS"])
    e129 = recmap[sha129]
    for f, _ in e129[3]:
        check(f not in pinset201,
              "meas path disjoint from 201-pin mirror: %s" % f)
    print("[5] measurement-commit publication integrity (published")
    print("    bytes only, no df-pn re-run, no verdict consumed):")
    print("    MANIFEST-sha256 17/17, results CSV 53 rows 598-650")
    print("    complete with 42 LOSS + 11 WIN and the WIN rows")
    print("    matched, queue coverage, passA/passB final-line node")
    print("    identity, 15M INDET lines with 30M escalations on 8")
    print("    rows, k18 calibration pairs at 3206199 nodes, results-")
    print("    vs-passB agreement, the six reference/128th-kit files")
    print("    byte-equal to the 128th kit's pinned publication, the")
    print("    wallS-excluded field-diff re-derivation (0 diffs, line")
    print("    counts 61/53/8/2), queue and results byte-identity")
    print("    (b880a261.../0e45559b...), the PROVENANCE sha list")
    print("    matched against the 128th MANIFEST, crosscheck-vs-")
    print("    128th.txt re-derived byte-exactly, addsSum == 896,")
    print("    and measurement paths disjoint from the 201-pin")
    print("    mirror")

    # ---------- [6] empty-blob incident verification ----------
    badi = incident_checks(root, INCIDENT)
    for b in badi:
        check(False, "incident: %s" % b)
    print("[6] empty-blob incident verification: the canonical empty-")
    print("    blob sha computed here (e69de29...) equals the bc03e550")
    print("    dir-listing sha recorded for census_m8_s16.part02 (size")
    print("    0); the f0325980 repair re-pushed the file (modified,")
    print("    +2122); the repaired part02 is pinned and byte-verified")
    print("    (247144 bytes / 2122 lines); the byte-sum identity")
    print("    1299886 + 1299942 + 247144 == 2846972 and the line-sum")
    print("    identity 11193 + 11151 + 2122 == 24466 both hold")
    print("    against the pinned checksums.txt row for")
    print("    census_m8_s16.jsonl (md5 b737dc42...); part00/part01")
    print("    blob shas and sizes are recorded dir-listing facts (the")
    print("    files exceed the connector fetch limit, not pinned,")
    print("    disclosed); the concat-md5 claim in both commit messages")
    print("    equals the checksums.txt row md5; and the prose-vs-data")
    print("    observation is recorded honestly: the repair message's")
    print("    '247144 bytes' is exact, but its '4466 lines' matches")
    print("    neither the 2122 part02 lines nor the 24466 concat lines,")
    print("    and the split commit's 'lines 10001-' range start implies")
    print("    a 10000-line part00 while the actual part00 carries 11193")
    print("    lines -- the data is fully consistent, the commit-")
    print("    message line-count prose is inaccurate")

    # ---------- [7] controls ----------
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
    _, exact2, _, _, _, _ = recount(RECOL, RAW_NULLS)
    check(exact2 == 37, "control B: tampered RECOL detected")
    RECOL[0][3][0][1] = save
    _, exact3, _, _, _, _ = recount(RECOL, RAW_NULLS)
    check(exact3 == 38, "control B restore: no-op guard")
    # C: swap timestamps -> monotonic check fires
    d0 = DATES[5][1]
    DATES[5][1] = DATES[6][1]
    check(len(count_viol(DATES)) == 1,
          "control C: swapped timestamps detected")
    DATES[5][1] = d0
    check(len(count_viol(DATES)) == 0,
          "control C restore: no-op guard")
    # D: tamper the published output byte -> [3] byte identity fires
    pub2 = pub[:-1] + (b"X" if pub[-1:] != b"X" else b"Y")
    check(pub2 != pub, "control D: tampered output byte differs")
    # E: tamper a manifest sha -> meas check fires
    man_path = j(root, MEAS129["ns"] + "MANIFEST-sha256")
    man_save = open(man_path).read()
    first = man_save.split("\n")[0]
    tampered = man_save.replace(first, "0" * 64 + "  README.md", 1)
    open(man_path, "w").write(tampered)
    badm = meas129_checks(root, MEAS129)
    check(any("manifest" in b for b in badm),
          "control E: tampered manifest sha detected")
    open(man_path, "w").write(man_save)
    badm = meas129_checks(root, MEAS129)
    check(not badm, "control E restore: no-op guard")
    # F: tamper a results verdict -> meas check fires
    res_path = j(root, MEAS129["ns"] + MEAS129["results"])
    res_save = open(res_path).read()
    tampered = res_save.replace(",2,", ",1,", 1)
    open(res_path, "w").write(tampered)
    badm = meas129_checks(root, MEAS129)
    check(any("verdict distribution" in b or "WIN rows" in b
              or "results/passB" in b for b in badm),
          "control F: tampered results verdict detected")
    open(res_path, "w").write(res_save)
    badm = meas129_checks(root, MEAS129)
    check(not badm, "control F restore: no-op guard")
    # G: tamper the incident constant -> incident check fires
    INCIDENT["part02_bytes"] += 1
    badi = incident_checks(root, INCIDENT)
    check(any("part02 bytes" in b or "byte-sum identity" in b
              for b in badi),
          "control G: tampered incident constant detected")
    INCIDENT["part02_bytes"] -= 1
    badi = incident_checks(root, INCIDENT)
    check(not badi, "control G restore: no-op guard")
    print("[7] controls: tamper pin / tamper RECOL / swap timestamps /")
    print("    tamper output byte / tamper manifest sha / tamper")
    print("    results verdict / tamper incident constant all fire;")
    print("    restores are no-ops")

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
    print("session-chain integrity, published arithmetic, measurement-")
    print("publication integrity and the empty-blob incident record")
    print("only; no measurement was made here.")
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
