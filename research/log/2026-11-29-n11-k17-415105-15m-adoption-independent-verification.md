# n11 k17 415105 15M adoption kit independent verification (2026-11-29)

Independent verification by a separate session of the scheduled long-term
lane (kit owner run is a different execution).  Every step below ran on
this host against a fresh fetch of latest main immediately before the
step.

## Race note (recorded, not pushed over)

This session had independently built a complete parallel adoption Part
lineage locally (maker `make_adoption_k17_415105.py` sha
`408c37782be01f2a83c349ea5aafee8208d9b4166bd2f049a355e9139c9e737f`,
battery `battery_k17_415105.py` sha
`950006320a4fb976c55417d897fdb0c2a3eee4edbc452ab46a084b7274bdbe25`,
increment `009f39b4c07cf98685bef92d1f9decea4bbc4baa6ea9ef0c80543de067f184e7`,
adoption-manifest `2f0eeaabb591fff5e9090d48cc630cd21f4cab6d0766cd9c954cfbca46f822d0`,
merge-audits
`ed12bd3214ce4ab160a6228ca6fdef1efca45490df8dba82178cfe5d94d6747f` /
`67176e1b8ca4539b78b26efc6b966daaae12c5de09957846a8ec13b81c92888f` /
`40f4fcf6b514e48c7be31bea895de7d24f3f8423dd6009ada7b87bebf4088ca3`)
and had already run its pre-declaration maker x2 (both MAKER-PASS with
identical increment/merged/audit shas) plus its full adapted tamper
battery (N1/N2/N3 manifest-tamper no-repin, T1 kit-raws-vs-gate pair,
T2 scratch-disclosed, T3 live-gate, T4 quarantine, T5 freshness, T6
third-impl corroboration: ALL 10 fail-closed, clean control PASS with
kitout byte-identical) when re-fetching latest main showed the owner run
had already published the complete adoption Part under the same paths
with a different lineage (declaration `9e338e18`, kit `3107e06d`,
completion `5f534dad`; increment `73135c8c`, adoption-manifest
`da7abe0c`, merge-audits `9dfeba80`/`497ff4ea`/`0f6492e1`, maker
`3075c705`, battery `34783431`, tamper log `abd874c8`).  Per the
single-owner publish-then-execute policy the divergent declaration/kit/
completion pushes were ABANDONED (they would have broken the published
kit's internal sha consistency).  The two lineages AGREE on every
substantive artifact: the same verdict row
`s5verdict,1152921504606848033,8192,5,2,3052694` (the published k17
415105 15M LOSS(2) row, s5 index 415105, serving class 12264, the NINTH
consecutive worklist-head LOSS of the chain), the same BASE `a0aeb868`
(6,924 rows WIN 234 / LOSS 6,690), the same merged head of record
`5d4106a5` (6,925 rows WIN 234 / LOSS 6,691, byte-identical to the
premeasure SCEN cache of commit `52da97d2`), and the same 10/10
fail-closed battery outcome.  No repo content was harmed; the abandoned
lineage exists only as unpushed local scratch on this host.

## Independent verification of the published kit (all PASS)

1. Fetch-back sha verification: all 11 files listed in the kit
   MANIFEST-sha256.txt re-hashed from a fresh fetch of main:
   byte-identical, zero mismatches (DECLARATION, README,
   adoption-manifest, increment, merge-audits x3, merged cache, maker,
   battery, tamper log).
2. Increment content: exactly one data row
   `s5verdict,1152921504606848033,8192,5,2,3052694`; merged cache
   contains exactly that one k17 row beyond the BASE head.
3. Merged head `5d4106a5`: byte-identical to this session's OWN
   independently built hand-merge output (different maker script text,
   same fail-closed procedure, five calibrated published-head
   reproductions) - an independent reproduction of the adopted head of
   record, not a re-hash of the published bytes alone.  Verdict census
   WIN 234 / LOSS 6,691, rows 6,925.
4. Fresh maker re-execution x2 on this host (owner script `3075c705`
   fetched from main and sha-checked; environment: BASE `a0aeb868`,
   quarantine `81d23160`, kitbuild reescalation tree, gate binary):
   MAKER-PASS every run; kitout byte-identical across the runs and
   byte-identical to the published kit (increment `73135c8c`, merged
   `5d4106a5`, merge-audits `9dfeba80`/`497ff4ea`/`0f6492e1`,
   adoption-manifest `da7abe0c`).  The maker fail-closes on a stale
   live-gate scratch dir between runs; after cleaning the scratch each
   rerun passed with identical output (fail-closed behavior working as
   declared).
5. Fresh battery re-execution with the owner battery `34783431`
   fetched from main, all 10 cases: N1/N2/N3 manifest-tamper no-repin,
   T1 kit-raws-vs-gate pair, T2 scratch-disclosed, T3 live-gate, T4
   quarantine, T5 freshness with coherent BASE + batch-summary repin,
   T6 third-impl corroboration: ALL fail-closed; clean control PASS
   with kitout byte-identical.

## Status guard

Adoption bookkeeping verification only; NO root verdict claimed or
consumed.  The standard 11x11 empty board: UNKNOWN.  All 19
central-reply roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN.  Every closure class (12264
included): UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task); publication is
via the GitHub API only.
