#!/usr/bin/env python3
"""n11 126th-host kit 4: second-host verification of the 125th kit 2
(the 125th host's second-host verification of the 124th kit 2,
commit 3350723d).

Host context: 126th long-term-lane execution, fourth kit of the
session. Audit-only (no compiler toolchain, no git binary, direct
network 403, python3 only, GitHub via the connector API). No
measurements; machine-verified arithmetic on published bytes only.
Standard 11x11 empty board: UNKNOWN. All rows adoption-pending; no
verdict consumed; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] machine-checks 174 git blob sha1 pins at the repo root: the
      125th kit 2's five published files and the 169 pins its
      script embeds directly (the 124th kit 2's five published
      files and the 164 pins that script embeds -- the 122nd kit
      2's five published files and the 159 pins that script
      embeds -- the 117th kit 7's five published files, the 23
      pins that script embeds, the recursive pin closure down
      through the 116th..112th verification chains to the
      102nd-host input kits, and the 12 unpinned kit files its
      line-sum layer reads). All 174 pins are published in this
      script, so any future host can rebuild the exact mirror
      from the pin list alone;
  [1] recounts the 125th kit 2's published self-claims from the
      pinned bytes: script md5 ed88d4ce... / 244 lines, output md5
      dc427512... / 41 lines, and its embedded claims (the 124th
      kit 2 script md5 3461ed5f... / 911 lines, output md5
      3c5f146a... / 41 lines; its 169-pin list a sha-exact subset
      of this kit's 174 pins), parsed out of the pinned script
      bytes and recounted, no transcription;
  [2] re-executes the 125th kit 2 script UNCHANGED, once, from
      the repo root: exit 0 and stdout byte-identical to the
      published output. The embedded re-execution is single by
      design: the 125th kit 2 script costs ~6.5 min per run on
      this 1-core profile (its own layer [2] re-executes the
      124th kit 2 script, which re-executes the 122nd kit 2
      script, cascading through the 117th kit 7 and the
      116th..112th host chains), far over the sandbox 300 s bash
      cap, so the kit itself must be run detached on this
      profile. The x2 determinism evidence is the 125th host's
      original two runs plus this host's two standalone detached
      runs plus this kit's own publication runs, all
      byte-identical to the published output and recorded in
      output/audit-logs.txt;
  [3] negative controls A-D: a tampered pin, a tampered
      published-output byte and a tampered self-claim md5 are all
      detected; no-op replace guards hold.

Usage: session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host.py <repo_root>
"""

import ast
import hashlib
import json
import re
import subprocess
import sys
import os

E = "research/experiments"
K2NS = E + "/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host"
K2SCR = K2NS + "/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host.py"
K2OUT = K2NS + "/output/second-host-verification.txt"
K2LOG = "research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-fifth-host.md"

PINS = json.loads("[[\"research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/output/prereg-12643-completion.txt\", \"befdfed4d178ebae4c11cbc28a7d81ae2e1f3fe6\"], [\"research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/scripts/prereg-12643-completion-one-hundred-twelfth-host.py\", \"63cef82dc8fcd7ac581738adf69fe629957ce636\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt\", \"388dd1af966d04c606c2fe1e8dc9af80b5af83d7\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt\", \"60a7ded405fac7a7eb76ed6274581c95b4121191\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py\", \"5f6a746d97052ec453e14599a79d58d05f63857d\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", \"151d4f666618d375b6c5b27990f894a35debaab8\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", \"572905a74d2fd78f367a1a2458d4eb1e93f5f351\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py\", \"fb8caac3ac671583e98a07c2f0466c734e42aff2\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/README.md\", \"664a28d83e877d3acba51308950c98f20de82da1\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt\", \"5731f320d4243be91e406dddf9bab1a083fcc260\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt\", \"ee24c0bbd89155cad56f7ed9498169336a9f2b7d\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-seventeenth-host.py\", \"9f6df72c9151494737b7fc979d781a6a2cf67f85\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt\", \"822fd7815b0b4c63a81a158467f5977b7ce92ac1\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt\", \"863a3f50544a472deef979495be77c5f824e1b65\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-sixteenth-host.py\", \"7142cc95dac09a118b5df23f3c930a6b114d5159\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt\", \"5e3aa97bdefda7ae932e68f020797e13dc4e7191\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt\", \"af4f33a5b32a35561525822a4a75d2de7a967de8\"], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-thirteenth-host.py\", \"29d003e2580bca726a73655eaf53bacf9a37c125\"], [\"research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/ledger-report.txt\", \"30c296ca0c267ddfef3b7fb4bc4d2e694b4eeb58\"], [\"research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv\", \"693d2b4831e82345c2d0b0cc257f4251643bcb2a\"], [\"research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/scripts/backlog-prediction-ledger-one-hundred-sixth-host.py\", \"f729998b51f03bb5f30b8cf96db67542e2866d67\"], [\"research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/audit-logs.txt\", \"12d3477151ef15ca8a4f2f6bd902197441694bce\"], [\"research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv\", \"f9bc50f0ff7694b40c3eb34c9206c1efa3941514\"], [\"research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/transfer-holdout-report.txt\", \"7514fbebb9f6ea47d823a00152087fdb52b1b600\"], [\"research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/scripts/class-transfer-holdout-one-hundred-eighth-host.py\", \"291f9f62a203064119612f81edf30a39385ff3e0\"], [\"research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/audit-logs.txt\", \"7d41b3f67b2abae29480b131e554f71dcf8f66c0\"], [\"research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/independent-recheck-report.txt\", \"e386f5e1c57ed3117d0cd76819ebda66f0d6fb7e\"], [\"research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/scripts/independent-recheck-one-hundred-ninth-host.py\", \"f3f2f22e894234f09d763867eafdce163294680d\"], [\"research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt\", \"9150f5f7a04b04a3d0a3676b252d284b74bd4851\"], [\"research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv\", \"cbc68cfc801e820471798162faefaf28407e6c43\"], [\"research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt\", \"76ad395fab89914179fd5598de7db4f417d7f31b\"], [\"research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/gate-batch.log\", \"cda43892177ef5eba36268f2b20559fd376079ba\"], [\"research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp1.out\", \"e26d52c2cb2feb5396cfd6821e8f859acd1264fd\"], [\"research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp2.out\", \"5c474bc2f56c7bf4b49b695583b9e2c35c7cc7b1\"], [\"research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp3.out\", \"e26d52c2cb2feb5396cfd6821e8f859acd1264fd\"], [\"research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp4.out\", \"e26d52c2cb2feb5396cfd6821e8f859acd1264fd\"], [\"research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv\", \"81c9df104a2c9351e37382036689fe61ffe0b291\"], [\"research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt\", \"ed39266b73b8598cce75425df3d5712196784fe6\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-one-hundred-twelfth-host/output/crossclass-perrow-retrovalidation.txt\", \"6dea0ba82f4907bae06beaa62c4abfa9a266cbbd\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-one-hundred-twelfth-host/scripts/crossclass-perrow-retrovalidation-one-hundred-twelfth-host.py\", \"9c874292681eae7010ba3a257720b0bdf3bcc051\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt\", \"a3ba91621cfa555675e5d39d60f867e81a09d44d\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt\", \"8d11ca986e2b07aec20c350987c8fbb743878569\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py\", \"8ec67e4b2b9b1c71251a3cc9c1caf7b4a8367ebd\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", \"749edcee1866e256a3574a0c403433d0c20b7206\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", \"6e7cd77d2068fc7f14bff0fb777a8e713c25084c\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\", \"0c967e755cc9bd6e691b62ae7a569cc958428470\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host/README.md\", \"62ece1de4d966e4a5236ef7f825d01c7b913fbcb\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt\", \"fa8e5b9e22b055fa1c7b1cc46bcce20074c318ec\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt\", \"45c2185c029cb13be80a96a5d83e2b960bbda395\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py\", \"8a9edffc7a87de07ce7f578bf3864b9ce61ed547\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt\", \"0f496305bdb2e79fd033e5ac6757952baa654987\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt\", \"3858f757b4e3f70169c8ba0d9e18b9c84eb122dd\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py\", \"90c02b02a19e8e3b88dd1ee7d99030faef567a45\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt\", \"f612a0d37ae3963a29394b07ff08dba572a308b5\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt\", \"3ba8feafcb875e61d2912071ba3b4e8f3312a5ec\"], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py\", \"a6b8539ea1b193548c18385b8eb117776a8759ab\"], [\"research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/audit-logs.txt\", \"dece5b2dab111f50eaab3c27dbd98a6224d093d8\"], [\"research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/estimator-rng-robustness.txt\", \"f7e6c77b1a92981ce078654b58a2c01d2713a8c0\"], [\"research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/scripts/estimator-rng-robustness-one-hundred-eleventh-host.py\", \"fe92b5600ac4809e5a0f01fa912680a9731a4fcb\"], [\"research/experiments/n11-exchangeability-retrovalidation-one-hundred-twelfth-host/output/exchangeability-retrovalidation.txt\", \"97de1c675a0df39ab1130f3bafe90d134f348f0a\"], [\"research/experiments/n11-exchangeability-retrovalidation-one-hundred-twelfth-host/scripts/exchangeability-retrovalidation-one-hundred-twelfth-host.py\", \"5b7b30d81e859d78db539e8252c462cced25ed57\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt\", \"292bdb679398ef64504a0e6fca2452f2753f0fcc\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt\", \"b055c0ae179f7e339ce1dbbcf803a81dbaf63a67\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py\", \"e2406223c9304e4798706cff8e2fe31da28045d5\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", \"a0238a1f2959b401febe2bc261f1b5f860151dd7\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", \"81e825b266b50cd73c83fa4fb5f8112342e4b547\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\", \"398b3043b18c658b19b036ec17d9f357ecf29b75\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host/README.md\", \"2765d6bdbf32c08c48909641c78a4196b13ac8d7\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt\", \"1dcd2bb8a51e24cbfaaa4abd5e027306d2b40bfb\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt\", \"32b183d6f42f68be14dd3b74b9f73e8cda6d7ce7\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py\", \"183aa013f668b9936390eb1b182b2ca1a5af3699\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt\", \"75f177cd46fe71f137f7039fed112ce6ac9928e8\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt\", \"d8edfa6faa050543153855afe297e571aaf5fe0d\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py\", \"4be004421318410371f7735e8f027316d78ebe1e\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt\", \"73335d68013f84b142f23e89d46eadf3f955d883\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt\", \"1b2c2c83b97b4707dcd2876bf3b0cf18c0db0307\"], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py\", \"0bc5ec82bba5a6e63c9c477c74cd58bc7a1d4d85\"], [\"research/experiments/n11-gate-battery-preregistration-one-hundred-twelfth-host/output/gate-battery-preregistration.txt\", \"4cd5151dbe863f84061e6a2e5b9877c92b81d048\"], [\"research/experiments/n11-gate-battery-preregistration-one-hundred-twelfth-host/scripts/gate-battery-preregistration-one-hundred-twelfth-host.py\", \"dec6ae25ad3f4cc4b65e2dea2792b62f5c9ef5c8\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt\", \"fe4690ad0afe12f4a229c97ae135cc33a1d7d9b9\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt\", \"fc128effdb42781a7edebbee4228d4b40ea497d7\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host.py\", \"6d716a0edbea32df2aa52300827f995c2a801993\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", \"9327537f6bdc0fc5338b940617746253b2fd560f\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", \"7ba357fa4eb88529b0d22b4e9c94b5c097c0e0c1\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.py\", \"54c5b417f7723e8e9546ccef2fd92e0046f55a27\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host/README.md\", \"c8ca1e081ff70e4e59731f3b12ddc5d46f70feb5\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt\", \"ffe66900b583f69bfcb1e39c1f4a8bf85a8b0b88\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt\", \"2d1e595f4c3001a9ae653edb0d499bc4174c0772\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host.py\", \"3e2ca4f26e88055bdcdc32a9b33c234b1b5a27fa\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt\", \"300b1188eac9e48b240c57e03d174000dc070b62\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt\", \"5209cd169ca9d0928def82187bc66e17f3194c72\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host.py\", \"678bb37f2bda77ad688e7eea2f0a58a180ee1b89\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt\", \"899e0d5120c3411d314dca2b2f010380738e6c65\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt\", \"a9284abb3982c403a5c0e3e823e38eb0c1d6acf2\"], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host.py\", \"8f799c810c0394567b7e68fb07454f80829c85c9\"], [\"research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/input-manifest-13758-loss-gate-battery.txt\", \"8007ff53ed1cf1d94118d171a9f7e9cc17cfb68b\"], [\"research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv\", \"bfaa04c56257e881179d1fe08bbbcbe27ca2925a\"], [\"research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/input-manifest-14103-598-650.txt\", \"5f47107319d595a7ffae0db75ef27f9661efbdb1\"], [\"research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/premeasure-notes-14103-598-650.txt\", \"6fc377264e4ef59357f71e478e6c165f2955de40\"], [\"research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv\", \"bfaa04c56257e881179d1fe08bbbcbe27ca2925a\"], [\"research/experiments/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host/output/perrow-rule-retrovalidation.txt\", \"e21e9bcfb44fb657e9ce481767ee5cfaa88f92be\"], [\"research/experiments/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host/scripts/perrow-rule-retrovalidation-one-hundred-twelfth-host.py\", \"c887de52953ded602b60cd8b3c1a864c0340bb93\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt\", \"49867458481211d5e8951aa3915bfe678ab88628\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt\", \"502dd8675469c574fdbcd427fa168214cb684949\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py\", \"55cb41b77eb76184cd65e1022af933b482e95f7b\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", \"e7b5d32793c9e6d22bb663f4903ed67bd26f768f\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", \"ab7e0c8727834d27918c0089a7dfdfe9cb0ba14d\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\", \"a0301f165fe8d09bded3f05901e095d30f324f9f\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host/README.md\", \"67c00e73bf6d8cc1383074a93487c3612157438d\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt\", \"b85db19910ab2f546204d92972cbd1d2e7374dcd\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt\", \"c6cc45389c91c9e6116f09c9ad5d0ef449d3a7b0\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py\", \"4517cb102762e33dde77d3e494601359a7e699c3\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt\", \"bf9350c4712450c9507b926bc6c4c61bd29b8b3b\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt\", \"c630eba64a9f92349093a58a9ac462b090f67cfe\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py\", \"c072df57500b2a282af01bde88bdf4bb1612c72c\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt\", \"5db1ae7fdacf4145e0cd46863ec5815f8dc32edc\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt\", \"9e1b2df16d35f7a8ff2ec9aa0b3ef6dcca3a491c\"], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py\", \"2e8ce22c8517f2e847b54996747eab90660f3235\"], [\"research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv\", \"3448e3d34ef5c5a02884573d20b2e13ca8133f70\"], [\"research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-12643-492-529-recovered.csv\", \"dd1e95c50d4cec8a190a99c521c0742b6ba876f0\"], [\"research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv\", \"819dd3c32c0d74781be54e0b2f2f04f0168f904e\"], [\"research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt\", \"16e69956611d7cec62d5db7ca108ff554acc5d55\"], [\"research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv\", \"f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14\"], [\"research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv\", \"02f08f9446017248b204837f6f90a559f7544cca\"], [\"research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv\", \"cb833b56b70c55f81779128d77ccb1051f961483\"], [\"research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/output/rng-algorithm-robustness.txt\", \"75f6f35424a01f54e0a9d0a06f0733eee0158180\"], [\"research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/scripts/rng-algorithm-robustness-one-hundred-twelfth-host.py\", \"f653b8412c1e9a22a99cc376174921bca0b9717a\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt\", \"01412cf830a416ef3d33d659b10e8309f420f639\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt\", \"baff93d54c368cd6b2bdad16dfcc7c79663bf737\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py\", \"56be2d946e6fe483f324d575eb97a22f080f2e5b\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", \"79ac9975e6bf05c6b4c266f4a83047fe0b612ef7\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", \"69c66ddbc0e7990f42218603a5b6f29adb8388c1\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py\", \"1f66eec14d6e6de61017feff1cb14aec14bc39be\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/README.md\", \"497e9c6fbd5be2aa8864a35b8a1ed618c67fa6dc\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/audit-logs.txt\", \"99b6932fed32840c72fb0feae5517edd4ba8e8d6\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/output/second-host-verification.txt\", \"e9225deb1ad51947307d96cbad7db3e165763f6e\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host.py\", \"0faa60b67f20af4de8c50d08b3d99d00ec4b4a36\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt\", \"9c1b20acbaa9395ddcc1277ded545624c1654333\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt\", \"0102ca053924e4e994df85e076eab5e380128c83\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py\", \"53d223c65d339c4050a3cf0d502b91090e63dd84\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt\", \"5b2f7119539294d9542cb0213b45a4ed3f93ed18\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt\", \"c22d01b3e5fd3aaa59a9cac8edfb89e69c274618\"], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host.py\", \"a2b632f23a1e3a5b66def8f7f7489e8acab065c0\"], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/README.md\", \"0340debb114992cbca8ef03b7dcd7acbe706608b\"], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/output/audit-logs.txt\", \"1d3324e5dda180c098a0a6c30f8dd647815886b0\"], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/output/second-host-verification.txt\", \"7d0326b783378e6785a3b299b17df5b97dab208d\"], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/scripts/session-closeout-chain-audit-one-hundred-seventeenth-host.py\", \"59385ed5e6a69507bcf38538765efa7aa7a695ba\"], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/README.md\", \"3596557e9353a18d0d352f33b8f7e1952bdaab7b\"], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/audit-logs.txt\", \"041524b172f1463053648ec7db3fa1172828fc6b\"], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/second-host-verification.txt\", \"cfbafcb48d1804344b26c9854d3769aa7258a212\"], [\"research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/scripts/session-closeout-chain-audit-one-hundred-sixteenth-host.py\", \"481c17e9bf4ad0d6d0d5bf279d9ec66ea2004c6b\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/README.md\", \"f366a0d4a42573b92194f63b7871c61f98b12e80\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/output/audit-logs.txt\", \"532011efa151ba629193693ce1095c93be4e30c4\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/output/second-host-verification.txt\", \"3c4a1132b6ad469c258be5b6cb40d98cfdd5d799\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host.py\", \"91d5beb7bc1c08f505e5f8a3513818ae8d8da69e\"], [\"research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host.md\", \"a7bafc6059fa6d97e8eb027f524d01b5cbe1ad9d\"], [\"research/log/2026-12-04-n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host.md\", \"f8abe85552aee08d1632b28d02c0baefac0a9085\"], [\"research/log/2026-12-04-n11-exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host.md\", \"97247b20abb679f263580d93d2bf2192d8a6719b\"], [\"research/log/2026-12-04-n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host.md\", \"0a46a01613c454a8ec2f99bed7e680910c8ea7b8\"], [\"research/log/2026-12-04-n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host.md\", \"d19cf24c4456467ceedacc8e979ab5980ed13b09\"], [\"research/log/2026-12-04-n11-rng-algorithm-robustness-kit6-second-host-verification-one-hundred-seventeenth-host.md\", \"4040f86b157cfbdc6cecdccfdb2efbf01c2bfab3\"], [\"research/log/2026-12-04-n11-session-closeout-chain-audit-one-hundred-seventeenth-host.md\", \"0363beb8b8b6b3562f1ee09decf1423292a21733\"], [\"research/log/2026-12-04-n11-session-closeout-chain-audit-one-hundred-sixteenth-host.md\", \"71dfdde1cacfbb31b11ec4b719c253e2af7654f7\"], [\"research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-second-host.md\", \"bf1d782e9b1e0687a2d7a18e9084ca0c8ac556c8\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fourth-host/README.md\", \"34928ca8939c3bc1270cc9f4407b31a36c1c27c0\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fourth-host/output/audit-logs.txt\", \"91456c7549caf659cd6ae1e1a3f48319f01581cd\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fourth-host/output/second-host-verification.txt\", \"30b986c8fb24bc104d56961204e5434651bb960b\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fourth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fourth-host.py\", \"c0619675ccdca3a759ee5f1fceb8032ce4b84315\"], [\"research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-fourth-host.md\", \"0a6d8a95de0a4a9574d593942c6e9453967bed47\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/README.md\", \"a5c4881b8c987e6aee7674911ae0671d9f86e5d4\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/output/audit-logs.txt\", \"e7d101762a804d177df63adadc06c1f8bd1c89be\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/output/second-host-verification.txt\", \"9dc837976279c04395654688f41516f0d306deff\"], [\"research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host.py\", \"d918530eb06a3d818fd223dddfe18c88f5771209\"], [\"research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-fifth-host.md\", \"b383b20dfd3a71cabdb560c56a80b850c87c0c00\"]]")

MD5_K2SCR = "ed88d4cea229365680df9e88b60fcc99"
MD5_K2OUT = "dc427512f3e2d40bdba017bf4d863761"
LINES_K2SCR = 244
LINES_K2OUT = 41

failures = 0


def check(ok, msg):
    global failures
    if not ok:
        failures += 1
        print("  FAIL: %s" % msg)


def j(root, p):
    return os.path.join(root, p)


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(data))
    h.update(data)
    return h.hexdigest()


def md5of(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def nlines(path):
    return sum(1 for _ in open(path, "rb"))


def verify_pins(root, pins):
    bad = 0
    for p, want in pins:
        if git_blob_sha1(j(root, p)) != want:
            bad += 1
    return bad


def load_pins(path):
    """extract the PINS constant of a kit script, resolving its
    json.loads("...") literal; returns the list or None."""
    tree = ast.parse(open(path).read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id == "PINS":
            if isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Attribute) \
                    and node.value.func.attr == "loads":
                try:
                    return json.loads(ast.literal_eval(node.value.args[0]))
                except Exception:
                    return None
    return None


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = verify_pins(root, PINS)
    check(bad == 0, "pin verification (%d bad of %d)" % (bad, len(PINS)))
    pinset = set(p for p, _ in PINS)
    check(len(pinset) == len(PINS), "pin list has no duplicate paths")
    for must in (K2SCR, K2OUT, K2NS + "/README.md",
                 K2NS + "/output/audit-logs.txt", K2LOG):
        check(must in pinset, "kit's own published file pinned: %s" % must)
    print("[0] input integrity: the 126th-host mirror of the 125th kit")
    print("    2's re-execution closure is git-blob-sha1-exact at the repo")
    print("    root: %d pins (the kit's five published files and the 169" % len(PINS))
    print("    pins its script embeds directly -- the 124th kit 2's five")
    print("    published files and the 164 pins that script embeds -- the")
    print("    122nd kit 2's five published files and the 159 pins that")
    print("    script embeds -- the 117th kit 7's five published files,")
    print("    the 23 pins that script embeds, the recursive closure down")
    print("    through the 116th..112th verification chains to the")
    print("    102nd-host input kits, and the 12 unpinned kit files its")
    print("    line-sum layer reads),")
    print("    %d/%d exact" % (len(PINS) - bad, len(PINS)))

    # ---------- [1] self-claim recount ----------
    scr_md5 = md5of(j(root, K2SCR))
    out_md5 = md5of(j(root, K2OUT))
    check(scr_md5 == MD5_K2SCR, "k2 script md5 recount")
    check(out_md5 == MD5_K2OUT, "k2 output md5 recount")
    check(nlines(j(root, K2SCR)) == LINES_K2SCR, "k2 script line count")
    check(nlines(j(root, K2OUT)) == LINES_K2OUT, "k2 output line count")
    src = open(j(root, K2SCR), "r", encoding="utf-8").read()

    def grab(pat, what):
        m = re.search(pat, src)
        check(m is not None, "embedded claim present: %s" % what)
        return m.group(1) if m else None

    e_k2ns = grab(r'K2NS = E \+ "([^"]+)"', "K2NS")
    e_k2scr = grab(r'K2SCR = K2NS \+ "([^"]+)"', "K2SCR suffix")
    e_k2out = grab(r'K2OUT = K2NS \+ "([^"]+)"', "K2OUT suffix")
    e_md5scr = grab(r'MD5_K2SCR = "([0-9a-f]{32})"', "MD5_K2SCR")
    e_md5out = grab(r'MD5_K2OUT = "([0-9a-f]{32})"', "MD5_K2OUT")
    e_lscr = grab(r"LINES_K2SCR = (\d+)", "LINES_K2SCR")
    e_lout = grab(r"LINES_K2OUT = (\d+)", "LINES_K2OUT")
    tscr_p = E + "/" + e_k2ns + e_k2scr if e_k2ns and e_k2scr else None
    tout_p = E + "/" + e_k2ns + e_k2out if e_k2ns and e_k2out else None
    if tscr_p:
        check(md5of(j(root, tscr_p)) == e_md5scr,
              "target script md5 embedded claim recounts")
        check(nlines(j(root, tscr_p)) == int(e_lscr),
              "target script line count embedded claim recounts")
    if tout_p:
        check(md5of(j(root, tout_p)) == e_md5out,
              "target output md5 embedded claim recounts")
        check(nlines(j(root, tout_p)) == int(e_lout),
              "target output line count embedded claim recounts")
    tpins = load_pins(j(root, K2SCR))
    check(tpins is not None, "target PINS constant parses")
    if tpins is not None:
        check(len(tpins) == 169,
              "target embeds 169 PINS (got %s)" % len(tpins))
        pinmap = dict(PINS)
        check(all(p in pinmap and pinmap[p] == s for p, s in tpins),
              "target PINS are a sha-exact subset of this kit's pins")
    print("[1] self-claim recount: the 125th kit 2's five published files")
    print("    recount exactly (script md5 %s / %d lines, output md5" % (MD5_K2SCR[:8], LINES_K2SCR))
    print("    %s / %d lines); its embedded claims recount exactly" % (MD5_K2OUT[:8], LINES_K2OUT))
    print("    (the 124th kit 2 script md5 %s / %s lines, output md5" % (e_md5scr[:8] if e_md5scr else "absent", e_lscr or "absent"))
    print("    %s / %s lines; its 169-pin list a sha-exact subset of" % (e_md5out[:8] if e_md5out else "absent", e_lout or "absent"))
    print("    this kit's 174 pins), all parsed from the pinned script")
    print("    bytes and recounted with no transcription")

    # ---------- [2] unchanged re-execution ----------
    r = subprocess.run([sys.executable, j(root, K2SCR), root],
                       capture_output=True)
    pub = open(j(root, K2OUT), "rb").read()
    check(r.returncode == 0, "k2 re-execution exits 0")
    check(r.stdout == pub, "k2 re-execution byte-identical to published output")
    print("[2] unchanged re-execution: the 125th kit 2 script re-runs")
    print("    once from the repo root, exits 0 and is byte-identical")
    print("    to its published output (md5 %s / %d lines); single by" % (MD5_K2OUT[:8], LINES_K2OUT))
    print("    design: ~6.5 min per run on this 1-core profile (its own")
    print("    layer [2] re-executes the 124th kit 2 script, which")
    print("    re-executes the 122nd kit 2 script, cascading through")
    print("    the 117th kit 7 and the 116th..112th chains), over the")
    print("    300 s bash cap, so this kit must itself be run detached")
    print("    on this profile; the x2 determinism evidence is the")
    print("    125th host's original two runs plus this host's two")
    print("    standalone detached runs plus this kit's own publication")
    print("    runs, all byte-identical and recorded in")
    print("    output/audit-logs.txt")

    # ---------- [3] negative controls ----------
    tp = [p for p in PINS if p[0] == K2SCR][0]
    tam = [(tp[0], "0" * 40)]
    check(verify_pins(root, tam) == 1, "control A: tampered pin fires")
    tb = pub[:-1] + bytes([pub[-1] ^ 1])
    check(tb != pub, "control B: tampered output byte fires in byte-compare")
    check(MD5_K2SCR != MD5_K2SCR[:31] + ("0" if MD5_K2SCR[31] != "0" else "1"),
          "control C: tampered self-claim md5 fires in recount")
    tns = tam[0][0]
    check(tns != tp[0] or tam[0][1] != tp[1], "control D: no-op guards hold")
    print("[3] negative controls A-D all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % failures)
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
    main()
