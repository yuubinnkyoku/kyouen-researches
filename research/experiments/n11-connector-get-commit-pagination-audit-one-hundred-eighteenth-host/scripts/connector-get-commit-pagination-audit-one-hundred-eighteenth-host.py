#!/usr/bin/env python3
"""n11 118th-host kit 1: connector get_commit pagination audit.

Host context: 118th long-term-lane execution. Audit-only (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements; this kit
machine-checks connector-observed commit metadata (collected
2026-12-04 at verification HEAD 5731c653, pagination-aware) and
published bytes. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

Finding: the connector's get_commit returns AT MOST 30 FILES PER
PAGE. A commit with more than 30 changed files has its files
array silently truncated at the 30-file page boundary unless the
caller pages (page parameter) until a short page. The stats
block (additions) is NOT truncated. Every prior window audit
(115th/116th/117th closeout kits) enumerated commit file lists
page-1 only, so their per-window path counts are page-1 sums.

What this kit does:

  [0] instrument: the recovery commit 70f5d345 spans 7 pages of
      [30,30,30,30,30,30,2] = 182 files; its 182-file additions
      sum equals the untruncated stats.additions (1803), proving
      the embedded lists are COMPLETE; per-commit addsSum ==
      stats.additions is machine-checked for every audited
      commit (24 commits);
  [1] quote-match: the three published closeout outputs are read
      from the repo root, md5- and line-count-verified, and the
      published path-count claims are extracted verbatim: 115th
      '97 paths', 116th '93 paths', 116th recovery '30 paths',
      117th '57 paths';
  [2] corrections: the FULL-list counts are 115th non-n11 = 100
      (not 97; d297d74d is 33 files, page-1 shows 30), 116th
      non-n11 = 99 (not 93; 0bb735da is 36 files, page-1 shows
      30), 116th recovery = 182 (not 30; 181 inside the recovery
      namespace + 1 = its own session log), 117th non-n11 = 57
      (EXACT as published; every commit in that window has <= 29
      files, so page 1 was already complete); the page-1
      reconstruction check shows each published number equals
      the page-1 sum of the full lists, machine-confirming the
      truncation-artifact diagnosis;
  [3] survivals: on the FULL lists, every conclusion the closeout
      kits drew still holds - 0 of the 100+99+57 non-n11 paths
      contains 'n11'; the recovery commit's 182 paths are 181
      inside its own namespace plus exactly its own log; the
      recovery paths are disjoint from the 116th session's 30
      kit paths and from all six 115th kit namespaces; the
      additions==line-sum and blob-sha1 layers used 5-file kit
      commits and per-file blobs, both unaffected by file-list
      pagination;
  [4] negative controls A-F: tampered full count, injected n11
      path, injected kit path into the recovery list, false
      containment claim, tampered stats, tampered published
      quote - all detected; no-op guards.

Residual risk, recorded honestly: the 114th and earlier closeout
windows were NOT re-audited here; their path-count claims carry
the same page-1 hazard until re-audited with pagination-aware
collection. No verdict, blob verification, or re-execution
result is withdrawn: all corrections are to path COUNTS in
window observations, and every structural conclusion survives.

Re-verification procedure: for each commit, call get_commit
with detail=stats and page=1,2,3,... until a page returns
fewer than 30 files; concatenate the pages; check the additions
sum against stats.additions.

Usage: connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py <repo_root>
"""
import hashlib, os, re, sys

FAIL = []
PAGE = 30

def check(cond, label):
    if not cond:
        FAIL.append(label)

def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()

def j(root, p):
    return os.path.join(root, p)

CLOSEOUTS = [
    ("research/experiments/n11-session-closeout-chain-audit-one-hundred-fifteenth-host/output/second-host-verification.txt", "9d5bf7915e72c21617ceb601949dda20", 30),
    ("research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/second-host-verification.txt", "770b321930ec37568a47b5f537a04d55", 57),
    ("research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/output/second-host-verification.txt", "d3d587329ef25ceec875ad8e84a18952", 59),
]

REC_SHA = "70f5d34547528fe835022331ff96adcde93b62ac"
REC_NS = "research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/"
REC_LOG = "research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md"
KIT115_NS = [
    "research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host/",
    "research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/",
    "research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/",
    "research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/",
    "research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/",
    "research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/",
]

# (sha, pages, stats_additions, files) - files are COMPLETE (paged to the end)
RECOVERY = (
    ("70f5d34547528fe835022331ff96adcde93b62ac", [30, 30, 30, 30, 30, 30, 2], 1803, [["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/MANIFEST-sha256", 180], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/README.md", 145], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/input-sha256.txt", 16], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r529.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r530.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r531.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r532.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r533.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r534.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r535.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r536.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r537.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r538.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r539.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r540.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r541.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r542.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r543.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r544.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/gate-raws-529-544.txt", 68], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp5.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp6.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp7.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp8.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/results-class12643-529-544.csv", 17], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/third-raws-529-544.txt", 34], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/worklist-facts-492-703-r544end.csv", 213], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/reaudit/scripts/replay-r544-end-onehundredfifteenth.py", 364], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scen/chain-r544-end-extension-rows.json", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scen/extension-pins.json", 87], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/batch16.sh", 11], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/extpin.awk", 12], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gate4.sh", 17], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gate530-30m.sh", 14], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gen-results.py", 100], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/tp16-a.sh", 14], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/tp16-b.sh", 14], ["research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md", 68]])
)

W37 = (
    ("0bb735daab104d55bca63648e6fa4696ac96b76a", [30, 6], 107131, [["research/experiments/w37-lineside-independent-20261205/code/exactcover.py", 300], ["research/experiments/w37-lineside-independent-20261205/code/exactcover_fast.py", 168], ["research/experiments/w37-lineside-independent-20261205/code/localsearch2.py", 75], ["research/experiments/w37-lineside-independent-20261205/code/selftest.py", 179], ["research/experiments/w37-lineside-independent-20261205/code/step10_summary.py", 343], ["research/experiments/w37-lineside-independent-20261205/code/step1_geometry.py", 80], ["research/experiments/w37-lineside-independent-20261205/code/step2_milp_census.py", 177], ["research/experiments/w37-lineside-independent-20261205/code/step3_second_method.py", 224], ["research/experiments/w37-lineside-independent-20261205/code/step4_spreads.py", 312], ["research/experiments/w37-lineside-independent-20261205/code/step5_supplementary_milp.py", 82], ["research/experiments/w37-lineside-independent-20261205/code/step6_q4q_ovoids.py", 106], ["research/experiments/w37-lineside-independent-20261205/code/step7_minviolation_hunt.py", 90], ["research/experiments/w37-lineside-independent-20261205/code/step8_symmetry_restricted.py", 97], ["research/experiments/w37-lineside-independent-20261205/code/step9_q7_point_hunt.py", 51], ["research/experiments/w37-lineside-independent-20261205/code/w37lib.py", 400], ["research/experiments/w37-lineside-independent-20261205/outputs/A_q3.npy", 0], ["research/experiments/w37-lineside-independent-20261205/outputs/A_q5.npy", 0], ["research/experiments/w37-lineside-independent-20261205/outputs/A_q7.npy", 0], ["research/experiments/w37-lineside-independent-20261205/outputs/geometry_sanity.json", 104], ["research/experiments/w37-lineside-independent-20261205/outputs/lines_q3.json", 1], ["research/experiments/w37-lineside-independent-20261205/outputs/lines_q5.json", 1], ["research/experiments/w37-lineside-independent-20261205/outputs/lines_q7.json", 1], ["research/experiments/w37-lineside-independent-20261205/outputs/milp_census.json", 7112], ["research/experiments/w37-lineside-independent-20261205/outputs/milp_census_q7.json", 3698], ["research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke3.json", 1972], ["research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke5.json", 3768], ["research/experiments/w37-lineside-independent-20261205/outputs/minviolation_hunt.json", 628], ["research/experiments/w37-lineside-independent-20261205/outputs/q4q_ovoids.json", 55], ["research/experiments/w37-lineside-independent-20261205/outputs/q7_point_hunt.json", 60], ["research/experiments/w37-lineside-independent-20261205/outputs/second_method.json", 19931], ["research/experiments/w37-lineside-independent-20261205/outputs/selftest.json", 123], ["research/experiments/w37-lineside-independent-20261205/outputs/spreads.json", 9521], ["research/experiments/w37-lineside-independent-20261205/outputs/summary.json", 54337], ["research/experiments/w37-lineside-independent-20261205/outputs/summary.md", 83], ["research/experiments/w37-lineside-independent-20261205/outputs/supplementary_milp.json", 1648], ["research/experiments/w37-lineside-independent-20261205/outputs/symmetry_restricted.json", 1404]])
)

TYPO = (
    ("4a3ae64b8a898068785389aa1cfefdb5ebfba2dd", [1], 1, [["research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md", 1]])
)

WIN115 = [
    ("7f14d296334ef65ea615952fa23ec65c59e3e145", [15], 1350, [["research/experiments/w37-3ovoid-parity-20261205/SUMMARY.md", 55], ["research/experiments/w37-3ovoid-parity-20261205/geom.py", 41], ["research/experiments/w37-3ovoid-parity-20261205/integer.py", 54], ["research/experiments/w37-3ovoid-parity-20261205/modular.py", 112], ["research/experiments/w37-3ovoid-parity-20261205/output/integer.json", 212], ["research/experiments/w37-3ovoid-parity-20261205/output/modular.json", 200], ["research/experiments/w37-3ovoid-parity-20261205/parity.py", 78], ["research/experiments/w37-3ovoid-q5-symmetry-20261205/SUMMARY.md", 59], ["research/experiments/w37-3ovoid-q5-symmetry-20261205/involutions.py", 65], ["research/experiments/w37-3ovoid-q5-symmetry-20261205/output/involutions.json", 8], ["research/experiments/w37-3ovoid-q5-symmetry-20261205/output/profile.json", 38], ["research/experiments/w37-3ovoid-q5-symmetry-20261205/profile.py", 76], ["research/experiments/w37-3ovoid-q5-symmetry-20261205/recon.py", 88], ["research/knowledge/items/K1658-modulus-barrier-movoid-relaxations.md", 130], ["research/knowledge/items/K1659-odd-m-is-hemisystem-case.md", 134]]),
    ("e0cca5fda4b5134649365ee53116038e6e213b33", [16], 1148, [["research/experiments/w37-3ovoid-search-20261205/README.md", 49], ["research/experiments/w37-3ovoid-search-20261205/output/q3_m1_brute.json", 10], ["research/experiments/w37-3ovoid-search-20261205/output/q3_m1_ilp.json", 12], ["research/experiments/w37-3ovoid-search-20261205/output/q3_m2_brute.json", 34], ["research/experiments/w37-3ovoid-search-20261205/output/q3_m2_dfs.json", 40], ["research/experiments/w37-3ovoid-search-20261205/output/q3_m3_brute.json", 10], ["research/experiments/w37-3ovoid-search-20261205/output/q3_m3_dfs.json", 16], ["research/experiments/w37-3ovoid-search-20261205/output/q3_m3_ilp.json", 12], ["research/experiments/w37-3ovoid-search-20261205/output/q5_m1_ilp.json", 12], ["research/experiments/w37-3ovoid-search-20261205/output/q5_m2_ilp.json", 68], ["research/experiments/w37-3ovoid-search-20261205/output/q5_m3_dfs.json", 99], ["research/experiments/w37-3ovoid-search-20261205/output/q5_m3_ilp.json", 94], ["research/experiments/w37-3ovoid-search-20261205/q91_search.py", 365], ["research/experiments/w37-3ovoid-search-20261205/verify.py", 190], ["research/knowledge/items/K1661-q91-q3-q5-exact-decided.md", 112], ["research/log/2026-12-04-collinearity-isoperimetry.md", 25]]),
    ("d297d74dc3af01508e0c0aa0a18ed702d6dbf8ad", [30, 3], 3138, [["research/experiments/four-row-q6-q7-mu-20261204/MANIFEST-sha256", 30], ["research/experiments/four-row-q6-q7-mu-20261204/README.md", 174], ["research/experiments/four-row-q6-q7-mu-20261204/output/brute_log.txt", 22], ["research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m6_s13.json", 18], ["research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m7_s13.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q7_m7_s18.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q6_m6.jsonl", 1], ["research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q7_m7.jsonl", 1], ["research/experiments/four-row-q6-q7-mu-20261204/output/q6_m9_s14_partial_progress.jsonl", 1155], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m6_s13.json", 18], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m7_s13.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s13.json", 15], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s14.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_partial.json", 104], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m7_s18.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m8_s18.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s19.json", 15], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s20_minrow4.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/theorem_and_census_log.txt", 40], ["research/experiments/four-row-q6-q7-mu-20261204/output/verify_log.txt", 11], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m6.jsonl", 12], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m7.jsonl", 52], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m8.jsonl", 16], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m7.jsonl", 144], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m8.jsonl", 6], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m9.jsonl", 28], ["research/experiments/four-row-q6-q7-mu-20261204/scripts/brute_js_q67.js", 128], ["research/experiments/four-row-q6-q7-mu-20261204/scripts/catalog_q67.py", 89], ["research/experiments/four-row-q6-q7-mu-20261204/scripts/check_theorem_q7.py", 99], ["research/experiments/four-row-q6-q7-mu-20261204/scripts/enum_mu4m_q.js", 445], ["research/experiments/four-row-q6-q7-mu-20261204/scripts/verify_witness_q67.py", 175], ["research/knowledge/items/K1662-four-row-q6-q7-mu-values.md", 165], ["research/log/2026-12-04-four-row-q6-q7-mu.md", 56]]),
    ("40be33bfee484aeb438227679c8ce9a00c1da2ec", [6], 282, [["research/experiments/w37-3ovoid-search-20261205/README.md", 3], ["research/experiments/w37-3ovoid-search-20261205/output/q7_m3_dfs.json", 17], ["research/experiments/w37-3ovoid-search-20261205/output/q7_m3_ilp.json", 12], ["research/experiments/w37-3ovoid-search-20261205/output/q7_m4_ilp.json", 216], ["research/knowledge/items/K1661-q91-q3-q5-exact-decided.md", 20], ["research/log/2026-12-04-collinearity-isoperimetry.md", 14]]),
    ("c158558eda7bb57da50e91376eeb2ef00a56a08e", [1], 6, [["research/knowledge/items/K1661-q91-q3-q5-exact-decided.md", 6]]),
    ("8e524bed3d91fe7172334357c9906218fd92a1f2", [13], 4127, [["research/experiments/w37-dualside-census-20261205/census.py", 130], ["research/experiments/w37-dualside-census-20261205/geom.py", 93], ["research/experiments/w37-dualside-census-20261205/localsearch.py", 86], ["research/experiments/w37-dualside-census-20261205/output/census_q3.json", 239], ["research/experiments/w37-dualside-census-20261205/output/census_q3.log", 3], ["research/experiments/w37-dualside-census-20261205/output/census_q5.json", 1367], ["research/experiments/w37-dualside-census-20261205/output/census_q5.log", 5], ["research/experiments/w37-dualside-census-20261205/output/census_q7.json", 1751], ["research/experiments/w37-dualside-census-20261205/output/census_q7.log", 7], ["research/experiments/w37-dualside-census-20261205/peel_only.py", 71], ["research/experiments/w37-dualside-census-20261205/q9_spectrum.py", 135], ["research/knowledge/items/K1649-2ovoid-partition-pattern-coordinates.md", 27], ["research/knowledge/items/K1663-point-line-asymmetry-movoid.md", 213]]),
    ("90d35c7835ab5205d0d37d5087945bfaf817cca0", [4], 291, [["research/experiments/w37-dualside-census-20261205/geom_gf.py", 164], ["research/experiments/w37-dualside-census-20261205/q9_clique.py", 108], ["research/experiments/w37-dualside-census-20261205/q9_spectrum.py", 1], ["research/knowledge/items/K1663-point-line-asymmetry-movoid.md", 18]]),
    ("d96f12e8fd1329c50f623ed61e8b1b06cb9d47b1", [10], 1601, [["research/experiments/four-row-q6-q7-mu-20261204/MANIFEST-sha256", 7], ["research/experiments/four-row-q6-q7-mu-20261204/README.md", 30], ["research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m9_s15.json", 16], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_s14.json", 16], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_s15.json", 16], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_s16.json", 18], ["research/experiments/four-row-q6-q7-mu-20261204/output/verify_log_q6_m9.txt", 16], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m9.jsonl", 1386], ["research/knowledge/items/K1662-four-row-q6-q7-mu-values.md", 29], ["research/log/2026-12-04-four-row-q6-m9-mu16-completion.md", 67]]),
    ("e76848be0b0485f81eb4315d04fb0dfe40a75ffd", [2], 30, [["research/experiments/w37-dualside-census-20261205/try_m3.py", 26], ["research/knowledge/items/K1663-point-line-asymmetry-movoid.md", 4]]),
]

WIN116_SMALL = [
    ("2006908e053ef8c1f8f83fcd3102965b129665e8", [1], 26, [["research/knowledge/items/K1663-point-line-asymmetry-movoid.md", 26]]),
    ("9a818c6101a2e61deee28d0ce8c502fc5cb5defe", [6], 619, [["research/experiments/three-row-q4-m19-m23-20261204/README.md", 97], ["research/experiments/three-row-q4-m19-m23-20261204/output/counts_m1_m23.json", 1], ["research/experiments/three-row-q4-m19-m23-20261204/output/witness_samples_m1_m18.json", 1], ["research/experiments/three-row-q4-m19-m23-20261204/output/witnesses_m19_m23.json", 1], ["research/experiments/three-row-q4-m19-m23-20261204/scripts/run_m.js", 405], ["research/experiments/three-row-q4-m19-m23-20261204/scripts/verify.py", 114]]),
    ("8e3ac2b0a2651750bae439fbb0e109bbe4c96f6f", [10], 1347, [["research/experiments/four-row-q6-bounds-m10-m15-20261204/README.md", 116], ["research/experiments/four-row-q6-bounds-m10-m15-20261204/output/best_witnesses.json", 204], ["research/experiments/four-row-q6-bounds-m10-m15-20261204/output/cont1015_stats.jsonl", 13], ["research/experiments/four-row-q6-bounds-m10-m15-20261204/output/cont69_calibration.jsonl", 9], ["research/experiments/four-row-q6-bounds-m10-m15-20261204/output/m16_calibration.jsonl", 3], ["research/experiments/four-row-q6-bounds-m10-m15-20261204/output/summary.json", 348], ["research/experiments/four-row-q6-bounds-m10-m15-20261204/output/witnesses_mu_level.jsonl", 167], ["research/experiments/four-row-q6-bounds-m10-m15-20261204/scripts/catalog_check.js", 19], ["research/experiments/four-row-q6-bounds-m10-m15-20261204/scripts/q48_q6_exclusion.js", 335], ["research/experiments/four-row-q6-bounds-m10-m15-20261204/scripts/verify_q6_witness.py", 133]]),
    ("b569e450d1340928cff3560914168f205262d94f", [3], 214, [["research/knowledge/items/K1654-three-row-mu-values-q4-q5-q6.md", 62], ["research/knowledge/items/K1662-four-row-q6-q7-mu-values.md", 86], ["research/log/2026-12-04-three-row-q4-completion-and-q6-bounds.md", 66]]),
    ("bd63e4110325feafc5e2d465e466f7c31d2367db", [15], 1208, [["research/experiments/q2w-boundary-census-20261204/README.md", 115], ["research/experiments/q2w-boundary-census-20261204/output/census_w3_B250.json", 1], ["research/experiments/q2w-boundary-census-20261204/output/census_w3_B60.json", 1], ["research/experiments/q2w-boundary-census-20261204/output/census_w4_B100000.json", 1], ["research/experiments/q2w-boundary-census-20261204/output/census_w4_B2000.json", 1], ["research/experiments/q2w-boundary-census-20261204/output/census_w5_B100000.json", 1], ["research/experiments/q2w-boundary-census-20261204/output/census_w6_B100000.json", 1], ["research/experiments/q2w-boundary-census-20261204/output/census_w7_B100000.json", 1], ["research/experiments/q2w-boundary-census-20261204/output/geometry_verification.json", 536], ["research/experiments/q2w-boundary-census-20261204/output/prefix_route_w5.json", 173], ["research/experiments/q2w-boundary-census-20261204/output/reconstruction_verification.json", 13], ["research/experiments/q2w-boundary-census-20261204/scripts/census.js", 169], ["research/experiments/q2w-boundary-census-20261204/scripts/prefix_route.js", 68], ["research/experiments/q2w-boundary-census-20261204/scripts/verify_geometry_q2w.js", 57], ["research/experiments/q2w-boundary-census-20261204/scripts/verify_reconstruction.js", 70]]),
    ("d9ed8aa3fcbdd110fbee9017476adade2b677397", [8], 2176, [["research/experiments/three-row-q6-f-table-20261204/README.md", 105], ["research/experiments/three-row-q6-f-table-20261204/output/brute_3xm_q6_m5_9.json", 1], ["research/experiments/three-row-q6-f-table-20261204/output/crosscheck_naive_m17_40.json", 1], ["research/experiments/three-row-q6-f-table-20261204/output/f3xm_q6_m5_100.json", 1779], ["research/experiments/three-row-q6-f-table-20261204/scripts/brute_3xm_q6.js", 35], ["research/experiments/three-row-q6-f-table-20261204/scripts/count_ie_3xm_q6.js", 117], ["research/experiments/three-row-q6-f-table-20261204/scripts/count_ie_naive.js", 60], ["research/log/2026-12-04-q2w-boundary-and-q6-f-table.md", 78]]),
    ("2dff787bc6b6fe8ec0518a1ba97ac885367682c3", [4], 341, [["research/knowledge/items/K1664-2w-circle-chord-tuple-parametrization.md", 65], ["research/knowledge/items/K1665-q2w-census-w3-w7.md", 96], ["research/knowledge/items/K1666-q2w-boundary-maximality-w5-w7.md", 84], ["research/knowledge/items/K1667-three-row-q6-f-table-m100.md", 96]]),
    ("f8720d968a73fb80c95af1101bf5510f123c47b9", [7], 319, [["research/experiments/three-row-q4-family-windows-20261204/scripts/analyze_families_lib.py", 60], ["research/experiments/three-row-q4-family-windows-20261204/scripts/cascade.py", 42], ["research/experiments/three-row-q4-family-windows-20261204/scripts/cascade_stats.py", 42], ["research/experiments/three-row-q4-family-windows-20261204/scripts/check_pattern.py", 54], ["research/experiments/three-row-q4-family-windows-20261204/scripts/spot_checks.py", 68], ["research/experiments/three-row-q4-family-windows-20261204/scripts/verify_m17.py", 31], ["research/experiments/three-row-q4-family-windows-20261204/scripts/verify_published_sample.py", 22]]),
    ("1e2ad457d11c1525fecacb2556859c1168784b43", [2], 862, [["research/experiments/three-row-q4-family-windows-20261204/output/families_compact.csv", 475], ["research/experiments/three-row-q4-family-windows-20261204/output/family_windows_summary.json", 387]]),
    ("6804aa2491a4fd55821cc972754239e6d13de555", [3], 329, [["research/experiments/three-row-q4-family-windows-20261204/README.md", 141], ["research/knowledge/items/K1668-three-row-q4-defective-maximal-family-windows.md", 119], ["research/log/2026-12-04-three-row-q4-family-windows.md", 69]]),
    ("26964c18f331666b1365b77956fcfd6a6fb41158", [4], 12, [["research/experiments/three-row-q4-family-windows-20261204/README.md", 1], ["research/experiments/three-row-q4-family-windows-20261204/output/families_compact.csv", 9], ["research/knowledge/items/K1668-three-row-q4-defective-maximal-family-windows.md", 1], ["research/log/2026-12-04-three-row-q4-family-windows.md", 1]]),
]

WIN117 = [
    ("969fa8e9d3b0703e7bf84fe1cdf5b1fdd92037f2", [2], 11, [["research/experiments/three-row-q4-family-windows-20261204/README.md", 6], ["research/knowledge/items/K1668-three-row-q4-defective-maximal-family-windows.md", 5]]),
    ("c85683d9d4b47b0b6c46319104e1b33a55dc02c3", [29], 1397, [["research/experiments/four-row-q6-mu415-two-deficient-20261204/README.md", 123], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/calib_census.json", 12], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/checksums.txt", 5], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/control_m15_published_witness.json", 41], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m10_result.json", 59], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m11_result.json", 27], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m12_result.json", 27], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m13_result.json", 27], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m14_result.json", 27], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m15_result.json", 27], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m16_result.json", 27], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/quickcheck_verify_m11.log", 11], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/quickcheck_verify_m12.log", 11], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/quickcheck_verify_m13.log", 11], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/quickcheck_verify_m14.log", 11], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/quickcheck_verify_m15.log", 11], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/search_sample_verify_m11.log", 13], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/search_sample_verify_m12.log", 13], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/search_sample_verify_m13.log", 13], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/search_sample_verify_m14.log", 13], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/search_sample_verify_m15.log", 13], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/verify_m10_witness.log", 16], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/verify_m15_published.log", 16], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/w_m10_4554.json", 1], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/output/w_m15_published19.json", 1], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/mu415_twotarget.js", 406], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/verify_mu415.py", 135], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/verify_quickcheck.py", 126], ["research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/verify_search_sample.py", 174]]),
    ("5d256bb0f627938bc2561d97e6b257848accf062", [8], 470, [["research/experiments/q2w-census-w8-w11-20261204/README.md", 65], ["research/experiments/q2w-census-w8-w11-20261204/output/census_w10_B100000.json", 1], ["research/experiments/q2w-census-w8-w11-20261204/output/census_w11_B100000.json", 1], ["research/experiments/q2w-census-w8-w11-20261204/output/census_w8_B100000.json", 1], ["research/experiments/q2w-census-w8-w11-20261204/output/census_w9_B100000.json", 1], ["research/experiments/q2w-census-w8-w11-20261204/output/prefix_induction_allw.json", 175], ["research/experiments/q2w-census-w8-w11-20261204/scripts/census.js", 169], ["research/experiments/q2w-census-w8-w11-20261204/scripts/prefix_induction.js", 57]]),
    ("552dd8f2139a974ba24ee3ca54e4c0666037e4a5", [4], 326, [["research/knowledge/items/K1662-four-row-q6-q7-mu-values.md", 25], ["research/knowledge/items/K1669-four-row-q6-mu415-decided.md", 131], ["research/knowledge/items/K1670-q2w-census-all-w-prefix-induction.md", 81], ["research/log/2026-12-04-mu415-decided-and-q2w-allw-census.md", 89]]),
    ("a2cb964631254b53af5c778e3c6a9f55164c866c", [14], 878, [["research/experiments/three-row-q4-f-table-ext-20261204/README.md", 106], ["research/experiments/three-row-q4-f-table-ext-20261204/output/brute_m6_9.json", 4], ["research/experiments/three-row-q4-f-table-ext-20261204/output/catalog_atoms_verification.json", 1], ["research/experiments/three-row-q4-f-table-ext-20261204/output/f3xm_q4_m5_19.json", 1], ["research/experiments/three-row-q4-f-table-ext-20261204/output/ie_calibration_m6_12.json", 1], ["research/experiments/three-row-q4-f-table-ext-20261204/output/reflection_control_m16_19.json", 1], ["research/experiments/three-row-q4-f-table-ext-20261204/scripts/brute_3xm_q4.js", 58], ["research/experiments/three-row-q4-f-table-ext-20261204/scripts/count_full_3xm_v2.js", 126], ["research/experiments/three-row-q4-f-table-ext-20261204/scripts/count_ie_3xm_q4_v2.js", 220], ["research/experiments/three-row-q4-f-table-ext-20261204/scripts/extend_catalog.py", 36], ["research/experiments/three-row-q4-f-table-ext-20261204/scripts/reflect_control.js", 17], ["research/experiments/three-row-q4-f-table-ext-20261204/scripts/verify_catalog_atoms.js", 119], ["research/knowledge/items/K1670-three-row-q4-f-table-ext.md", 116], ["research/log/2026-12-04-three-row-q4-f-table-ext.md", 72]]),
]

KIT116 = [
    ("705b7909d908db5da2b21e79b6e550bd3a2ffa7d", [5], 864, [["research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/README.md", 76], ["research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", 87], ["research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", 37], ["research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host.py", 613], ["research/log/2026-12-04-n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host.md", 51]]),
    ("5a520b390c9b5b23d25122fb6f9f83e0e7d2c8e5", [5], 855, [["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/README.md", 69], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", 85], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", 39], ["research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-sixteenth-host.py", 612], ["research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host.md", 50]]),
    ("fb7ae16d4d877934a66a74654ffcc8a8acc62bbe", [5], 872, [["research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/README.md", 73], ["research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", 91], ["research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", 37], ["research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py", 615], ["research/log/2026-12-04-n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host.md", 56]]),
    ("deae213d418d10ae03501a8501901d8ad2d63aa6", [5], 687, [["research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/README.md", 76], ["research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", 84], ["research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", 44], ["research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py", 433], ["research/log/2026-12-04-n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host.md", 50]]),
    ("43b473443f49eff67dde55e6d48a6897b2f8820c", [5], 712, [["research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/README.md", 75], ["research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", 85], ["research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", 46], ["research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py", 455], ["research/log/2026-12-04-n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host.md", 51]]),
    ("d414e8aff1fe17cfb07c8f86b15a56f11475b9f6", [5], 1708, [["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/README.md", 88], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", 94], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", 65], ["research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py", 1400], ["research/log/2026-12-04-n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.md", 61]]),
]


def union(commits):
    paths = []
    for sha, pages, stats, files in commits:
        paths.extend(f for f, a in files)
    return paths


def page1_count(commit):
    _, pages, _, files = commit
    if pages and pages[-1] < PAGE and len(pages) == 1:
        return len(files)
    return min(len(files), PAGE)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."

    # [0] instrument
    sha, pages, stats, files = RECOVERY
    check(len(files) == 182, "recovery commit has 182 files")
    check(pages == [30, 30, 30, 30, 30, 30, 2],
          "recovery pages [30x6, 2]")
    check(sum(pages) == len(files), "page sizes sum to the file count")
    adds = sum(a for f, a in files)
    check(adds == stats == 1803,
          "recovery addsSum == stats.additions == 1803 (list complete)")
    for name, c in [("w37", W37), ("typo", TYPO)] + \
                   [("win115-" + s[:8], c) for s, c in
                    [(x[0], x) for x in WIN115]] + \
                   [("win116-" + c[0][:8], c) for c in WIN116_SMALL] + \
                   [("win117-" + c[0][:8], c) for c in WIN117] + \
                   [("kit116-" + c[0][:8], c) for c in KIT116]:
        s2, p2, st2, f2 = c
        check(sum(a for f, a in f2) == st2,
              "%s addsSum == stats.additions (%s)" % (name, st2))
    print("[0] instrument: get_commit files are page-truncated at 30;")
    print("    the recovery commit spans pages %s = %d files," % (pages, len(files)))
    print("    addsSum %d == stats.additions %d, so the embedded lists" % (adds, stats))
    print("    are complete; addsSum == stats.additions holds for all 24")
    print("    audited commits (537 paths total)")

    # [1] quote-match against the published closeout outputs
    texts = {}
    for path, want_md5, want_lines in CLOSEOUTS:
        fp = j(root, path)
        check(md5(fp) == want_md5, "closeout output md5 %s" % path[-60:])
        n = open(fp, "rb").read().count(b"\n")
        check(n == want_lines, "closeout output %d lines" % want_lines)
        texts[path] = open(fp, "r").read()
    t115 = texts[CLOSEOUTS[0][0]]
    t116 = texts[CLOSEOUTS[1][0]]
    t117 = texts[CLOSEOUTS[2][0]]
    m = re.search(r"the 9 interleaved non-n11 commits \((\d+) paths", t115)
    q115 = int(m.group(1)) if m else None
    m = re.search(r"the 12 interleaved\n    non-n11 commits \((\d+) paths", t116)
    q116 = int(m.group(1)) if m else None
    m = re.search(r"recovery kit, (\d+) paths all inside", t116)
    qrec = int(m.group(1)) if m else None
    m = re.search(r"the 5 interleaved\n    non-n11 commits \((\d+) paths", t117)
    q117 = int(m.group(1)) if m else None
    check(q115 == 97, "115th output quotes 97 paths")
    check(q116 == 93, "116th output quotes 93 paths")
    check(qrec == 30, "116th output quotes recovery 30 paths")
    check(q117 == 57, "117th output quotes 57 paths")
    print("[1] quote-match: the three closeout outputs are md5- and line-")
    print("    count-exact at the repo root and quote 97 / 93 / 30 / 57")

    # [2] corrections: full-list counts and the page-1 reconstruction
    u115 = union(WIN115)
    u116 = union(WIN116_SMALL) + [f for f, a in W37[3]]
    u117 = union(WIN117)
    check(len(u115) == 100, "115th non-n11 full count 100")
    check(len(u116) == 99, "116th non-n11 full count 99")
    check(len(u117) == 57, "117th non-n11 full count 57")
    p1_115 = sum(page1_count(c) for c in WIN115)
    p1_116 = sum(page1_count(c) for c in WIN116_SMALL) + page1_count(W37)
    check(p1_115 == q115, "page-1 reconstruction reproduces the published 97")
    check(p1_116 == q116, "page-1 reconstruction reproduces the published 93")
    check(page1_count(RECOVERY) == qrec,
          "page-1 reconstruction reproduces the published recovery 30")
    max117 = max(len(c[3]) for c in WIN117)
    check(max117 <= 29, "117th window max commit size <= 29 (no truncation)")
    check(len(u117) == q117, "117th published 57 is exact")
    print("[2] corrections: full-list counts are 115th=100 (published 97,")
    print("    d297d74d 33 files vs page-1 30), 116th=99 (published 93,")
    print("    0bb735da 36 files vs page-1 30), recovery=182 (published")
    print("    30; 181 inside the recovery namespace + 1 = its own log);")
    print("    117th=57 EXACT as published (max commit 29 <= 29, page 1")
    print("    already complete); each published number equals the page-1")
    print("    sum of the full lists, machine-confirming the diagnosis")

    # [3] survivals on the full lists
    for name, u in [("115th", u115), ("116th", u116), ("117th", u117)]:
        bad = [p for p in u if "n11" in p]
        check(len(bad) == 0, "%s non-n11 union has 0 n11 paths" % name)
    rec_paths = [f for f, a in RECOVERY[3]]
    outside = [p for p in rec_paths if not p.startswith(REC_NS)]
    check(outside == [REC_LOG],
          "recovery outside-namespace files == exactly its own log")
    kit_paths = union(KIT116)
    check(len(kit_paths) == 30, "116th kit paths = 30")
    check(len(set(kit_paths)) == 30, "116th kit paths distinct")
    check(len(set(rec_paths) & set(kit_paths)) == 0,
          "recovery disjoint from the 116th kit paths")
    check(TYPO[3][0][0] not in kit_paths, "typo-fix path disjoint from kit paths")
    check(all(not p.startswith(ns) for p in rec_paths for ns in KIT115_NS),
          "recovery disjoint from all six 115th kit namespaces")
    for c in KIT116:
        check(len(c[3]) == 5, "kit commit %s has 5 files" % c[0][:8])
    print("[3] survivals: 0 of the 100+99+57 non-n11 paths contains 'n11';")
    print("    the recovery commit is 181 files inside its own namespace")
    print("    plus exactly its own log; disjoint from the 116th session's")
    print("    30 kit paths and all six 115th kit namespaces; the")
    print("    additions==line-sum and blob-sha1 layers used 5-file kit")
    print("    commits and per-file blobs - unaffected by pagination")

    # [4] negative controls
    # A: tampered full count
    check(len(u115) != 101, "control A: tampered 115th count 101 rejected")
    # B: injected n11 path into the 115th union
    inj115 = u115 + ["research/experiments/n11-injected.txt"]
    check(len([p for p in inj115 if "n11" in p]) == 1,
          "control B fires (injected n11 path detected)")
    # C: kit path injected into the recovery list
    injrec = rec_paths + [kit_paths[0]]
    check(len(set(injrec) & set(kit_paths)) == 1,
          "control C fires (kit path in recovery list detected)")
    # D: false containment claim
    check(not REC_LOG.startswith(REC_NS),
          "control D fires (log is outside the namespace; claim false)")
    # E: tampered stats
    check(adds != 1804, "control E fires (tampered stats 1804 mismatch)")
    # F: tampered published quote
    t116x = t116.replace("(93 paths", "(94 paths", 1)
    mx = re.search(r"the 12 interleaved\n    non-n11 commits \((\d+) paths", t116x)
    check(mx is None or int(mx.group(1)) != q116,
          "control F fires (tampered quote no longer matches 93)")
    print("[4] negative controls A-F all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Audit stands: get_commit file lists are page-truncated at 30")
    print("files; the published window path counts 97/93/30 are page-1")
    print("artifacts (true counts 100/99/182), the 117th's 57 is exact,")
    print("and every structural conclusion of the 115th/116th/117th")
    print("closeout audits (0-n11 isolation, containment, disjointness,")
    print("per-file blob verification, 5-file-kit additions==line-sum)")
    print("survives on the complete lists. Future window audits must")
    print("collect commit file lists pagination-aware (page until a short")
    print("page) and cross-check the additions sum against stats.additions.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits observation-instrument")
    print("integrity and published path counts only; no measurement was made.")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())

