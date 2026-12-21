# n11: k283-end refresh reproduced from published bytes (third host) + k309..k311 class-16930 scratches (k309 WIN) + canonical extension pins through k311-end — fifty-first host, second log (2026-12-01)

## Overview

- The k283-end frontier refresh is reproduced byte-exactly for the third
  time (after the 48th and 50th hosts) from published bytes only, using
  the canonical k283-end chain cache reconstructed in this host's first
  log. All three data outputs match the published pins exactly.
- Three new worklist rows measured: **k309 WIN(1)** (this host's first
  WIN row), **k310 LOSS(2)**, **k311 LOSS(2)** — each four fresh-cold
  gate passes node-identical inside 15M, each corroborated by an
  identical third_impl.js (08ea958f) pair with independently derived
  legal counts matching the worklist.
- Canonical chain extension pins extended through **k311-end** on the
  canonical (owner-adjudication-pending) series of the first log.

## Refresh reproduction (recipe + verification)

- Script: clone of the published k22 refresh script f306885e... with the
  same three regions changed as the 48th/50th hosts (docstring note,
  CACHE path, expected cache sha 8f558d2e...).
- CACHE input: the canonical k283-end chain cache reconstructed in this
  host's first log (7,191 rows, file sha256 =
  8f558d2e5e155f4a8335c2c5ed490ca6fd037fcea8867d77dcb5d3040183fd31,
  i.e. the physical file hash equals the canonical k283-end pin).
- Five planning inputs fetched and sha-verified: dependency-graph
  54f9c364..., update8 b658290a..., Board independent.py 954d3a10...,
  evidence policy 78655e94..., quarantine 81d23160... (all exact).
- Outputs vs the published pins:
  - closure-classes.csv **66d252b6... byte-exact**
  - per-root-coverage.csv **35dcfc4a... byte-exact**
  - probe-worklist.csv (63,906 rows) **e06a1366... byte-exact**
- Practical effect: an independent end-to-end validation of this host's
  reconstructed chain cache — the refresh consumes the 7,191-row cache
  and its three outputs are byte-identical to the two prior hosts who
  used their own reconstructions. The worklist is again consumable by
  any future host in ~60 s.

## Measurements k309..k311 (adoption-pending scratch, 15M)

Same protocol as the first log. Worklist probe_order 26..28, all
serving class 16930.

| row | probe | target | key | legal | verdict | gate nodes | third pair nodes | third tt | csv sha |
|-----|-------|--------|-----|-------|---------|-----------|------------------|----------|---------|
| k309 | 26 | s5 536102 | 1152921504673955840:1096 | 78 | WIN(1) | 6,617,175 | 7,636,359 | 4,331,672 | 1044c6c9 |
| k310 | 27 | s5 537872 | 1161928704130023424:272 | 98 | LOSS(2) | 2,889,576 | 3,316,301 | 1,855,815 | 666b7f8e |
| k311 | 28 | s5 542007 | 1152921507022766080:272 | 92 | LOSS(2) | 5,577,665 | 6,464,363 | 3,541,960 | 3d8dea0a |

- All four gate passes per row identical on (legal,budget,result,nodes);
  all solved strictly inside 15M (no cutoffs). third_impl pairs
  identical within each row (walls 21.9/21.8, 10.1/10.2, 19.4/19.9 s);
  legal derived 78/98/92 matches the worklist; quads=95670 on all runs.
- k309 is the first WIN row measured by this host; a WIN label is a
  win-hit on its serving class only after owner adoption. Nothing here
  is a class or root claim.

## Canonical chain extension pins (scratch, owner-pending)

Continuing the canonical series of the first log (which starts from the
canonical k292-end 1df75202..., see the first log for k293..k308):

- +k309 s5verdict,1152921504673955840,1096,5,1,6617175 ->
  k309-end **48794d95e1df0308f6e066f57a1df3017d7108488da6bb726a18eb363c8e2dae** (7,217 rows)
- +k310 s5verdict,1161928704130023424,272,5,2,2889576 ->
  k310-end **0775ce3af3633be1b9568ba5533275f7b0eedb2855d003a9876204c7bc74912b** (7,218 rows)
- +k311 s5verdict,1152921507022766080,272,5,2,5577665 ->
  k311-end **8e49cc14723caddd9b3f4e305678690f0d02983f301c0043a445fedf8cc1086f** (7,219 rows)

The k311-end physical cache (header + 7,219 rows + trailing newline)
hashes to exactly the k311-end pin (file sha256 == pin). The k308-end
pin was recomputed on this pass and matches the first log byte-exactly.

## Status guards

- 11x11 empty-board verdict: **UNKNOWN**. No result in this log is a
  board-level claim.
- Class 16930: UNKNOWN. Class 16957: UNKNOWN. All k-numbered rows are
  adoption-pending scratch; WIN/LOSS labels are per-row win/loss-hits on
  their serving class only and become class claims only after
  chain-owner adoption. Nodes and wall_s are bookkeeping, never
  verdicts.
- The canonical k293+ pin series remains owner-adjudication-pending
  against the fiftieth-host series (first log).

## Next candidates

- From the reproduced worklist (probe_order 29..31, all class 16930):
  - k312 = s5 543890 `1152921504876331008:272` legal 88
  - k313 = s5 545722 `1152921504875282944:272` legal 96
  - k314 = s5 548469 `1152921504673955840:33856` legal 95
- Owner adjudication of the k293+ pin series (canonical vs
  fiftieth-host) remains the highest-value next step for chain
  integrity.
