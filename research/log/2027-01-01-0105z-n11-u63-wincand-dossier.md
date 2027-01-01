# 2027-01-01 0105z n11 u63 WIN-candidate dossier (long-term lane)

Adjudication-support consolidation of all 12 u63-band WIN(1)
candidates published on main as of 2027-01-01 00:05Z (census 3090e1ae):
research/experiments/n11-u63-wincand-dossier-0100z-20270101
(output/wincand-dossier.json + scripts/dossier_xcheck.py +
output/dossier-xcheck-0100z.log).

## Why

The chain owner's adjudication queue has 12 pending WIN candidates
whose evidence is spread across 10 battery kits, 5 xcheck kits, 6
re-audit logs and 2 remeasure kits. The dossier puts every evidence
pointer and headline number in one machine-readable place so the
adjudication can rest on independently checked raws without
re-searching. Built while the 31762 battery is adjudication-pending
halted (916580 STOP_FIRST_WIN 23:45:38Z; runner restart forbidden;
no adjudication commit on main as of this push) and no runner was
launched this session.

## What is verified how

- Mapping layer, machine-verified fail-closed (dossier_xcheck.py,
  stdlib only): each candidate kid is WIN-tripwired by EXACTLY its
  owner battery's published audit and appears in NO other battery's
  audit (no PASS anywhere else, so no cross-battery WIN/LOSS conflict
  is possible for these kids); the WIN-tripwire set across all 19
  published u63 audits is EXACTLY the 12 candidates. ALL PASS;
  negative tests: tampered owner battery -> exit 1, dropped candidate
  -> exit 1, restored -> exit 0.
- Numbers layer: gate/third/legal counts quoted verbatim from the
  immutable published logs cited per candidate (not re-derived here).
- Cross-lane layer: every candidate has >= 1 independent verification;
  tiers disclosed (fresh-cold engine re-measure: 903423 a4677fe7,
  916580 5083e015; restored-raws re-audit: 8; third-party xcheck
  kits: 5, with 556613/634916 carrying two concordant xchecks each).

## Headline (see the kit README table for the full 12-row view)

12/12 candidates: gate 4/4 node-exact result=1 at the resolving cap +
pair-identical third-impl confirmation. Deepest: 144692 (60M supp60).
Three-observation key: 561681. Citation-closable-lineage dual: 556436
({17121,30653}). Third-escalated: 897056 (30M). 30M battery route:
556436. Marker-race key: 634916.

## Epistemic state

Dossier note, NOT a stake claim, NOT an adjudication. 11x11 empty
board UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the
chain owner's exclusive right. All rows adoption-pending scratch.
