# 2026-12-31 0330z fast lane: mult=17 search to 1e14 + search6@1e13 coverage-gap erratum (declaration)

Single-owner declaration (publish-then-execute convention, K8270/K8271 lane
continuation). Provisional K numbers: **K8272** (erratum + closure),
**K8273** (search extension); renumber at integration per AGENTS.md.

## Scope (a) — search6@1e13 coverage-gap erratum + closure (K8272)

The published search6 run at Smax=1e13 (kit
`research/experiments/three-row-q4-mult-first-occurrence-20261231/`,
commit eccc167d lineage) enumerated split primes p <= 1e4 only (hard cap
`pmax = 1e4` in `first_occurrence.js`), but exhaustiveness of the
"some split p with p^6 | s^2+8" candidate system at Smax requires
p <= (Smax^2+8)^(1/6) = **21544** at 1e13. The affected published claims:
"51 forced mults <= 100 (135 <= 200) proven absent <= 1e13", "mult=17
absent <= 1e13", "mult=14: 34006 spans <= 1e13", and "Complete for every
forced mult <= 1e13". (The 1e12 run is NOT affected: its p-bound is
exactly 1e4. The search11@1e15 run is NOT affected: mult=11 patterns
have max f >= 10, so p <= (1e30)^(1/10) = 1e3 = the cap used.)

Closure: enumerate ALL split primes p in (1e4, 21544] (299 primes),
Hensel-lift r^2 = -8 to p^6, and list every candidate s <= 1e13 on those
progressions (at most 2 per prime since p^6 > 1e24 > Smax); fully factor
any hit. Disclosure: this closure enumeration was already executed in
this session before this declaration push (it is a ~1-minute check);
result to be published with the completion log.

## Scope (b) — exhaustive forced-mult search to Smax = 1e14 (K8273)

mult=17 first-occurrence search (K8270 next task 1): exhaustive scan of
all candidates s <= 1e14 with some split prime p <= (1e14^2+8)^(1/6) =
46415 satisfying p^6 | s^2+8, using the same Hensel-progression +
inert-filter + full-factorization pipeline (engine adapted from
`first_occurrence.js`; split-prime cap raised from 1e4 to the correct
p-bound). Simultaneously exhaustive for every forced mult at 1e14.
Expected runtime ~20-30 min in checkpointed chunks. Outcomes: either the
mult=17 first occurrence (pattern {4,6}: p^6 q^4 | s^2+8, or {1,16}:
p^16 q | s^2+8) lies <= 1e14, or the certified absence bound extends to
1e14. Any new first occurrence of any forced mult will be
constructively verified (combo_verify.js adaptation) before publishing.

## Scope (c) — stretch: 1e15 extension

If session time allows after (b): extend to Smax = 1e15 (p-bound = 1e5,
exactly the trial-division sieve bound). ~2.5-3.5 h in chunks; will be
attempted only after (b) is complete and published; a partial,
unpublished extension is void (env resets between sessions).

## Conventions disclosure

No verdicts consumed; 11x11 empty-board UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's prerogative; repo check tools (check.py/build.py) not executed
(no local checkout; disclosure per lane convention); user PC unreachable
(scheduled task). K numbers provisional; renumber at integration.
