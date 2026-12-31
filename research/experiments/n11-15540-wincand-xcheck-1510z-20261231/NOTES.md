# n11-15540 WIN-candidate third-party xcheck (1455z long-term lane, 2026-12-31)

Independent re-verification of the published n11-15540 battery first
WIN(1) candidate, key 524576 (dual {15540, 16211} p554), from published
main raws only. Precedents: the 9399 closure xcheck (126/126), the
6526 / 14672 / 12124 closure xchecks, and the 287074 win-xcheck
pattern. The 15540 battery is STOPPED at 3/63 (STOP_AT_WIN fired on
its first key, ck1/ck2 published by the 1350z lane, commits 160322c0 /
9b10ef1c); chain-owner adjudication of the WIN candidate is pending.
This xcheck does NOT consume the verdict: it re-verifies the
published evidence package so the adjudication decision can rest on
independently checked raws.

## Scope and result

- Inputs: 21 published files of
  `research/experiments/n11-15540-battery-1010z-20261231`, fetched
  byte-exact from main (kit claim.md, ck1 log, keys file, all 3 done
  keys' per-key raw sets gate/third/legal/done, stop-first-win.txt,
  slice-524576.log, audit-ck1/ck2 logs, the raw-k18cal pair, and the
  kit's stale START-era MANIFEST for reference). No local/unpublished
  state used. The 15540 kit MANIFEST-sha256 is START-era and does not
  pin the ck1/ck2 raws; input fidelity is therefore verified by
  fetch-back against the main tree at publish time (see the log
  entry) rather than against the source-kit MANIFEST.
- `xcheck_524576_wincand.py` (stdlib only, fail-closed): 105 checks,
  0 issues, exit 0 (`output/xcheck.stdout.txt`).
- Verified, all PASS:
  - keys row: 524576 exactly once, legal 106, key
    1153202979583558144:34359738624 pinned on every raw row;
  - legal probe: legalDerived 106 == expected, runlimit:cap probe;
  - gate: pp1-pp4 @15M 4/4, budget-exact, result=1 (WIN at 15M, no
    30M battery rows), node-exact 7,238,433, legal 106 every row;
  - third: A/B @15M pair-identical excluding tag and wall_s,
    result=1, nodes 8,655,598, ttHits 4,352,856, ttOverwrites
    4,461,320, clean, legalA=legalB=106;
  - gate-third WIN concordance at the same resolving cap 15M;
  - done marker capres=15000000 res15=1; stop-first-win single line,
    timestamp-identical to KEY_DONE (STOP_AT_WIN protocol honored);
  - slice log: complete ONE_START -> LEGAL -> GATE pp1..pp4 ->
    THIRD A/B -> KEY_DONE -> STOP_FIRST_WIN -> ONE_END sequence,
    ordered, no BATTERY30M / no third escalation (consistent with
    res15=1);
  - audit tripwire: ck1/ck2 FAIL is exactly the 524576
    WIN-gate-row/WIN-third-row tripwire (14711 ck10 precedent), the
    two LOSS context keys PASS;
  - context keys: 524460 standard LOSS(2) @15M node-exact
    11,087,336 / third 13,303,048 pair-identical; 524382 15M gate
    4/4 INDET budget-exact 15,000,000 -> 30M battery b1-b4
    node-exact 15,932,427 result=2, third @30M pair-identical
    19,371,188 - the ck1/ck2 narratives match the raws on every
    number;
  - k18cal START + TAKEOVER brackets: gate pp1/pp2 node-exact
    2,794,769 result=2, third 3,206,199 / 1,825,665 / ttOv 66,792
    (engine calibration pinned at measurement time);
  - WIN scan: in the 3-key published raw set, result=1 rows belong
    to 524576 only (4 gate + 2 third);
  - narrative concordance: the ck1 log's numbers (7,238,433 /
    8,655,598 / 4,461,320 / legal 106 / 14:07:21Z) all match the
    raws;
  - file hygiene: every input ends with a newline, no NUL bytes
    (publish-truncation guard, 6526-D1 class).
- Negative tests (`output/negtest-summary.txt`): WIN injection
  (524460 third result 2->1), node mutation (7238433->7238434),
  dropped data row (pp4 replay row removed), and a 12-byte
  mid-line truncation are each caught; 4/4 FAIL as designed.
- Dual-key disclosure: 524576 also serves 16211 (rank 230),
  citation-closable per the 1750z queue prep (14783 kit claim.md
  quote); 16211 has no battery kit on main, so there is no prior
  measurement and no cross-kit witness obligation for this key. If
  the chain owner adopts 524576 as WIN(1), the citation-closable
  route for 16211 becomes available; this xcheck covers the
  evidence side of that decision.
- Result: 105/105 PASS, 0 issues. The WIN(1) candidate's published
  evidence package is internally consistent, concordant across
  gate/third/audit/slice/narrative, and independently re-verifiable
  from main alone.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.
