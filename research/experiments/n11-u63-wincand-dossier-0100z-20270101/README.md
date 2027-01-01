# n11 u63 WIN-candidate adjudication-support dossier (0100z lane, 2027-01-01)

One-place consolidation of the evidence pointers and headline numbers
of ALL 12 u63-band WIN(1) candidates published on main as of
2027-01-01 00:05Z (census commit 3090e1ae), so the chain owner's
WIN/LOSS adjudication can rest on independently checked raws without
re-searching the repo. Built by the 2345z long-term lane as the
follow-up to the 0005z verdict census
(n11-u63-verdict-census-0005z-20270101), while the 31762 battery is
adjudication-pending halted (916580 STOP_FIRST_WIN 23:45:38Z, runner
restart forbidden) and no chain-owner adjudication had landed on main.

## Contents

- `output/wincand-dossier.json` - machine-readable dossier, one entry
  per candidate: kid, battery class, dual classes, priority p, legal,
  resolution route (15M direct / 30M battery / supp60 / third
  escalation), gate + third headline node counts, original
  publication pointers (kit / ck logs / commits where confirmed),
  audit-tripwire log path, and the full list of cross-lane
  verification artifacts with their kinds.
- `scripts/dossier_xcheck.py` - fail-closed machine verification of
  the mapping layer (stdlib only).
- `output/dossier-xcheck-0100z.log` - verification output: structure /
  mapping / completeness ALL PASS, plus two negative tests
  (tampered owner battery -> exit 1; dropped candidate -> exit 1;
  restored -> exit 0).

## Verification layers (what is machine-checked vs cited)

1. Mapping layer (machine-verified): each candidate kid appears as a
   WIN tripwire FAIL row (WIN-gate-row; WIN-third-row) in EXACTLY its
   stated battery's published audit log and in NO other battery's
   audit (no PASS row anywhere else either) - so no cross-battery
   WIN/LOSS conflict is possible for these 12 kids; and the
   WIN-tripwire set across all 19 audits is EXACTLY the 12 candidates.
   Source: the same 19 published audit logs as the 0005z census
   (snapshot fetched byte-exact from main ~00:00Z; each audit is an
   immutable published file, paths in the census README).
2. Numbers layer (cited, not re-derived): gate/third/legal node counts
   are quoted verbatim from the immutable published logs/kits listed
   per candidate in the JSON. Every cited path is a published file on
   main.
3. Cross-lane layer (cited): every candidate has at least one
   independent (different-lane) verification. Tiers: fresh-cold ENGINE
   re-measure with full concordance (903423 via a4677fe7, 916580 via
   5083e015 - the engines were re-run, not just raws re-parsed);
   restored-raws independent re-audit (144692, 524576, 542699, 561681,
   556400, 897056, 903566, 556436); third-party xcheck kits (144692
   130 checks, 524576 105, 542699 204, 556613+634916 247 + a second
   concordant 320-check xcheck each).

## The 12 candidates (headline view)

| kid | battery | dual | p | legal | resolving cap | gate nodes | third A/B nodes |
|-----|---------|------|---|-------|---------------|-----------|-----------------|
| 144692 | 14711 | {6439,14711} | 613 | 98 | 60M supp60 | 30,940,884 | 37,732,365 / 18,652,102 |
| 524576 | 15540 | {15540,16211} | 554 | 106 | 15M | 7,238,433 | 8,655,598 / 4,352,856 |
| 542699 | 16081 | {16081,16562} | 563 | 104 | 15M | 4,752,296 | 5,588,678 / 2,844,198 |
| 556613 | 20116 | {16635,20116} | 143 | 96 | 15M | 3,437,913 | 4,028,218 (pair) |
| 634916 | 20116 | {18958,20116} | 145 | 96 | 15M | 6,373,924 | 7,474,851 (pair) |
| 561681 | 28405 | {16982,28405} | 92 | 94 | 15M | 8,746,160 | 10,324,091 / 5,510,880 |
| 897056 | 30625 | {30625,33005} | 471 | 108 | 15M gate / 30M third | 13,830,172 | 16,748,149 / 8,049,537 |
| 903566 | 30625 | {30625,32198} | 474 | 96 | 15M | 8,628,838 | 10,324,848 / 5,164,827 |
| 556400 | 30635 | {17103,30635} | 491 | 96 | 15M | 4,857,849 | 5,702,914 / 3,005,597 |
| 556436 | 30653 | {17121,30653} | 169 | 108 | 30M battery | 23,230,722 | 28,183,230 / 13,258,283 |
| 903423 | 33673 | {30599,33673} | 95 | 92 | 15M | 4,647,605 | 5,405,195 / 2,901,480 |
| 916580 | 31762 | {31157,31762} | 455 | 100 | 15M | 8,001,609 | 9,623,564 / 4,854,165 |

All 12 are gate 4/4 node-exact result=1 at the resolving cap with
pair-identical third-implementation confirmation (the third impl is
an independent engine; pair-identity is the in-run determinism check).
Special cases: 144692 is the deepest (battery INDET at 30M, resolved
by the cross-wave supp60 60M ladder); 561681 has three independent
node-exact observations (r0/r1 concurrent workers, lost r2 transcript
record, clean r2b); 556436's dual partner 17121 is citation-closable
lineage (adjudication-relevant input); 897056's third needed 30M
escalation; 556613/634916 each carry two concordant third-party
xchecks; 903423 and 916580 carry full fresh-cold engine re-measures.

## Epistemic state

Dossier note, NOT a stake claim, NOT an adjudication. 11x11 empty
board UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the
chain owner's exclusive right. All rows adoption-pending scratch.
