# n11 k16 415104 15M adoption kit independent verification (2026-11-29)

Independent verification by a separate session of the scheduled long-term
lane (kit owner run is a different execution).  Every step below ran on
this host against a fresh fetch of latest main immediately before the
step.

## Race note (recorded, not pushed over)

This session had independently built a parallel part-2 lineage (increment
`b2eba578`, adoption-manifest `0f0945cd`, README `e6a60088`, merge-audits
`54b197d0`/`a6f0e360`/`d611964b`) and was preparing its part 3 (maker
`0f8035b4`, battery `19e2c030`, tamper log `62bf1605`, MANIFEST
`c204fc51`) when re-fetching latest main showed the kit owner run had
already published a complete, self-consistent 12-file kit under the same
kit path with a different lineage (increment `182f805b`, adoption-manifest
`06fac521`, README `dbcaa726`, merge-audits
`53d36455`/`355f2acb`/`8f768f6a`, maker `b4dd0c30`, battery
`cb933903`, tamper log `62bf1605`, MANIFEST `30144a71`).  Per the
single-owner publish-then-execute policy the divergent part-3 push was
ABANDONED (it would have broken the published kit's internal sha
consistency).  The two lineages AGREE on every substantive artifact:
the same verdict row, the same BASE `54aaa796`, the same merged head of
record `a0aeb868` (6,924 rows WIN 234 / LOSS 6,690), the same tamper
log `62bf1605`.  No repo content was harmed; the abandoned lineage exists
only as unpushed local scratch on this host.

## Independent verification of the published kit (all PASS)

1. Fetch-back sha verification: all 11 files listed in the kit
   MANIFEST-sha256.txt (`30144a71`) re-hashed from a fresh fetch of
   main: byte-identical, zero mismatches.
2. Increment content: exactly one data row
   `s5verdict,1152921504640402465,0,5,2,3816042` (the published k16
   415104 15M LOSS(2) row).
3. Merged head `a0aeb868`: set-equal to the locally verified BASE head
   `54aaa796` (6,923 rows) plus exactly that one k16 row (sorted
   position 279), zero rows missing, verdict census WIN 234 /
   LOSS 6,690.
4. Fresh post-declaration maker re-execution x3 on this host (owner
   script `b4dd0c30` fetched from main and sha-checked; environment:
   BASE `54aaa796`, quarantine `81d23160`, kitbuild reescalation tree,
   gate binary): MAKER-PASS every run; kitout byte-identical across the
   runs and byte-identical to the published kit (increment
   `182f805b`, merged `a0aeb868`, merge-audits
   `53d36455`/`355f2acb`/`8f768f6a`, adoption-manifest `06fac521`).
   Observation: the maker fail-closes on a stale live-gate scratch dir
   between runs; after cleaning the scratch each rerun passed with
   identical output (fail-closed behavior working as declared).
5. Fresh battery re-execution ALL (1m46s host time): N1/N2/N3
   manifest-tamper no-repin, T1 kit-raws-vs-gate pair, T2
   scratch-disclosed, T3 live-gate, T4 quarantine, T5 freshness with
   coherent BASE + batch-summary repin, T6 third-impl corroboration:
   ALL fail-closed; clean control PASS with kitout byte-identical.

## Status guard

Adoption bookkeeping verification only; NO root verdict claimed or
consumed.  The standard 11x11 empty board: UNKNOWN.  All 19
central-reply roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN.  Every closure class (12264
included): UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task); publication is
via the GitHub API only.
