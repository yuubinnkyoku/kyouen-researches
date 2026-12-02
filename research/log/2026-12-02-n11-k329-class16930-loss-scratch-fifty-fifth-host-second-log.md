# n11 k329 class-16930 LOSS scratch (probe_order 15) - FIFTY-FIFTH HOST second log (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes remain UNKNOWN. Nothing in this log adopts a verdict,
flips a class status, or claims a board outcome. All rows are
adoption-pending pre-adoption scratch; node counts are df-pn
bookkeeping only and never encode a distance.

Continuation of the fifty-fifth-host first log (commit 634122cf):
same verified environment (k18-calibrated gate, k314-end chain
81bd431e..., refresh worklist 63,758 rows, byte-identical 2-run
regeneration).

## Measurement k329 (adoption-pending scratch, 15M)

Worklist probe_order 15, serving class 16930.
`target,0,5,1152921504875282448,272,90,0,0,0,0,0` (csv sha256
45933c7f9d0d01bfedb4d5b764eb49024a217464ea056b609498c179b65fd923).

- gate (4 fresh-cold passes, 15M): ALL FOUR
  `replay,0,5,90,0,15000000,2,11735927,<wall>,1152921504875282448,272`
  - **LOSS(2), nodes 11,735,927 = 78.2% of budget**, 4/4 node-exact,
    raw shas 9b1f3691/a0efb7bb/9e19edcd/eb00365e (wall_s-only diffs
    58/59/57/38), zero 15M truncation.
- third_impl.js pair (cap 400M, wallcap 260, memo-power 22): both
  `third,r?,5,90,90,2,13799645,7520879,...` (f94ebf09/84169066,
  wall-only diff, wall 98.10/100.39 s)
  - **LOSS(2), nodes 13,799,645, expansions 7,520,879, legal 90 == 90
    clean**, pair node-identical, ttOverwrites 9,605,341.

Two independent implementations agree: LOSS(2).

## Hypothetical chain extension pin (owner-pending)

Appending k315..k329 (this session's nine rows, all
adoption-pending) to the canonical k314-end chain under the published
serialization rule (k314-end remains head of record):

- **k329-end 4739c29b6b0417c1ab62e844ced6db10883fc72900666e68cbb1cce04e6cbc42**
  (7,237 rows)

Chain row appended (adoption-pending):

```
s5verdict,1152921504875282448,272,5,2,11735927   (k329, gate-node count)
```

## Next worklist entries (probe_order 16.., class 16930, unmeasured)

k330 1152921504875315200:272 legal 97 (s5 560908), k331
1152921504942391296:272 legal 88 (s5 560932), k332
1152921642314235904:272 legal 89 (s5 560956).

## Status guards

11x11 empty board: **UNKNOWN**. Adoption-pending scratch row only.
No verdict adopted, no class flipped, no board outcome claimed.