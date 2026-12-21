# 2d row4 spectrum 1250z third-party xcheck (1310z, 2026-12-12) - full third-party verification of the row a=4/a=5 kill-type spectrum kit (a2637d35): 21/21 transport pins, all 17 outputs byte-identical on two independent reruns, every table fact re-extracted and confirmed, and all 5 published witnesses independently re-validated against the ablib authority predicates (0 violations) - kit item now K2192 (renumbered from provisional K2191 by this session, commits 8a0fa098 + delete)

## What this is

Independent long-lane session verification of
`research/experiments/2d-row4-spectrum-1250z-20261212` (commit
a2637d35, 2026-12-12T12:50:48Z), the kill-type spectrum enumeration
for row a=4 (plus two a=5 boards) of the 2D strip capacity cap(a,b),
published by a parallel fast-lane session. The kit's knowledge item
was published under a provisional id K2191 that collided with the
main-first K2191-parabola-zerosum-sqrt-conjecture (bf469bbe); this
session renumbered it to K2192 per the AGENTS.md rule (commits
8a0fa098 add + follow-up delete of the old file; the item content is
unchanged except id and a renumber note). This xcheck references the
item as K2192 throughout.

## Checks (all PASS; 0 BAD)

- **X1 transport**: all 21 kit files fetched from main and
  re-hashed; every sha256 equals the kit MANIFEST pin (README
  43ec70aa..., scripts ablib 04d82a10... / row4_spectrum b83cffcd...
  / row4_witness 8fa342b6... / twod_capacity3 86fc5e20..., and all
  17 output JSONs). ablib.js and twod_capacity3.js are additionally
  byte-identical to the copies this session already fetched for the
  colfull6 engine kit (same pins).
- **X2 reruns**: all 17 enumerations rerun twice on this host
  (scripts unmodified, fetched byte-exact). **published == rerun1 ==
  rerun2 byte-identical (cmp), 17/17**. The full set (12 spectrum
  runs incl. (4,8)@12 with profOk=9,834,496 and (5,6)@11 with
  profOk=26,542,500, plus 5 witness searches) completes in under a
  minute of wall time on one core.
- **X3 facts**: every number in the K2192 item's main table
  re-extracted from the outputs and confirmed: (4,3)@7 792/72 all
  2+1+1 only1111=0; (4,5)@10 80,000/0 (pure Lemma-S pigeonhole);
  (4,6)@10 732,000/4,872 {3,3,2,2} only1111=16 with forced class
  {3,3,3,1} absent (parity kill); (4,7)@11 3,601,500/5,664
  {3,3,3,2} only1111=4; (4,8)@12 9,834,496/2,256 {3,3,3,3} all
  2+1+1 only1111=0; (5,5)@10 67,440 only1111=12 (forced
  {3,3,2,1,1}: 6,000); (5,6)@11 320,640 only1111=80 (forced
  {3,3,3,1,1} absent). Calibration values vs the K2188 kit
  published numbers all confirmed ((3,3)@6: 6, (3,4)@7: 24,
  (3,5)@8: 24, (3,6)@9: 0, (4,4)@8: 600 = 384+216, only1111=4).
  authorityMismatch=0 in all 12 spectrum outputs.
- **X4 witnesses independently validated**
  (scripts/witness_validate.js, own code, 2 runs byte-identical):
  each of the 5 published witnesses (w_4x4_at7 ... w_4x8_at11)
  checked directly against ablib's forbidden4 AND forbidden4_rat
  over all C(T,4) quads (0 violations each), within-column pair sums
  globally distinct (0 duplicates; the correct 2+2 cocircular
  quantity), and column-occupancy profile equal to the published
  profile. SAT-side claims (cap(4,4) >= 7 ... cap(4,8) >= 11 with
  profiles and SC/slack values) are hereby independently confirmed
  by direct predicate evaluation, not just script-output trust.
- **Disclosed method note**: this session's first witness-validator
  draft counted *cross-column* pair sums (wrong quantity for the
  2+2 cocircular criterion) and produced spurious duplicates; the
  correct quantity is the *within-column* pair sum, compared across
  columns. The corrected validator passes 5/5. Wrong-quantity
  reproduction, not a kit defect - same lesson family as the 1300z
  gate rerun (verify the rule definition before claiming mismatch).

## Verdict

The row4 spectrum kit is sound and fully reproducible: transport,
determinism, every enumerated fact, and the SAT-side witnesses all
verify on an independent host. The K2192 item's computation claims
(third-party reconfirmation of published UNSAT values for
(4,3)@7, (4,5)@10, (4,6)@10, (4,7)@11, (4,8)@12, (5,5)@10,
(5,6)@11) carry this session's endorsement. The paper-proof claims
(the c2=0 parity-kill lemma, the (4,5) two-line paper bound) remain
paper claims; the machine-checked instances are consistent with them
(forced-class counts 0 where the lemma predicts impossibility).

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed. The spectrum is a
finite machine enumeration (complete over the (R)+(S)-valid space);
the parity lemma is a universal paper claim whose machine instances
are consistent. check.py/build.py not run (no repo checkout; lane
convention). The user's computer was not reachable (scheduled task
run). Lanes read only; no driver launched.

## Reproduce

```
# scripts + inputs: fetch the 1250z kit (MANIFEST-pinned) or reuse
# this kit's rerun_driver.sh with the published scripts:
bash scripts/rerun_driver.sh        # X2 (writes output/sp_rr_*.json, w_rr_*.json)
node scripts/witness_validate.js    # X4 (expects published/*.json + scripts/ablib.js)
```

All deterministic; consecutive runs are byte-identical.
