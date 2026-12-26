# scratch/bminus-round24

Round24: B-anti reduced systems and direct non-B-fixed search for W(3,7) line-side 2-covers.
Scratch only; no tracked edits, no commits.

## Corrected headline (membership correction)

Direct CP-SAT found a **valid non-B-fixed 2-cover** ([out/CANDIDATE_maxmix_fix2_s1.json](out/CANDIDATE_maxmix_fix2_s1.json), 100 lines, loads `{2:400}`, k=82 mixed B-pairs), but it is **NOT a new cover, orbit, or profile**. Root's tracked spwalk membership test from the candidate hex to tracked **known1428** (2400 transvections, max 20M steps, seed 180300, 16 threads) hit at **step 34540** (wall 0.014 s). The candidate is an **Sp-transport of known1428, hence in the same known orbit**. Its matching skew-CN histogram `{0:2356,1:1664,2:456,3:72,4:2}` (known `H_A`) and abstract line-graph Aut4 (identity + 3 nonidentity, each moving 96/fixing 4 vertices) are consistent with the geometric conjugate pseudo-involution `h=gBg^-1` (8 fixed lines on the 400 lines, 4 selected), not an abstract anomaly.

**Earlier drafts calling this a breakthrough/new orbit are retracted.**

## What remains verified

- Canonical geometry and B permutation rebuilt; B has 0 fixed points, 8 fixed lines `[180,186,223,241,272,290,327,333]` + 196 line transpositions. All tracked known10080 masks are size100, load2, and B-fixed: they form the **B-fixed census**, not the whole known Sp orbit.
- Candidate validity (independent, using only tracked geometry/orbit data): 100 lines, every point load 2; B-pair states mixed82/both7/neither107 + 4 selected fixed lines (4+2*7+82=100); `Nw=0`, `Hw=-8w`; `e=s-Bs` entries `+1:82,-1:82,0:236`; `M0x=0` exact; `w_+=w-2e` B-invariant with entries `+1:164,+3:18,-1:218`, norm² `544=1200-8*82`, `Kz=0` exact. Literal membership in tracked known10080 is False, but this does not imply novelty.
- Reduced ranks: `M0` (200x196, `Ne=0` on 196 pair coords) real/modular rank **112**, nullity **84**; `K` (200x204, B-invariant `w_+`) rank **113**, nullity **91**. Modular ranks match for p=2,3,5,7 and large primes.
- Ternary CP-SAT on `M0x=0`, `x∈{-1,0,1}^196`, nonzero: FEASIBLE incumbents k=24 and k=28, both `M0x=0` exact; best bound 9, minimality not claimed; those two short vectors not lift-tested. The candidate supplies a liftable kernel vector at k=82 — a known-orbit cover, so nonzero `e` does **not** imply outside the known Sp orbit (consistent with the corrected reading of K3481).
- Candidate is not disjoint from tracked known10080: intersections range 8..45; with Y0/first known mask 32.

## Honest run statuses

- Direct CP-SAT: first `maxmix_s1` run crashed in callback at t≈103 s after producing a solution (TypeError in validation line, no certificate saved); 45 s fixed rerun UNKNOWN; 180 s fixed rerun `maxmix_fix2_s1` FEASIBLE with one solution at t=72.1 s, k=82, saved candidate. Three other variants never launched (PowerShell argument error).
- PySAT: first encoding invalid (reused aux ids + wrong XOR signs), UNSAT discarded. Aux-fixed only still had wrong XOR signs, no verdict. Both-fixed CNF passes known-cover validation, but the 60 s run did not interrupt CaDiCaL and was terminated with no verdict.
- Membership test: root's tracked spwalk HIT known1428 at step34540; saved as `out/membership_walk_correction.json`.

## Conclusion

B-minus/reduced-e search finds valid non-B-fixed covers, but **cannot certify novelty by itself**: the B-fixed census omits non-B-fixed transports of known-orbit covers. Walk-membership/orbit testing is required. No breakthrough, no new orbit/profile.

## Reproduce (from repo root)

```
python scratch/bminus-round24/01_build.py
python scratch/bminus-round24/03_ranks.py
python scratch/bminus-round24/05_ternary_cpsat.py min 100 1
python scratch/bminus-round24/02_direct_cpsat.py maxmix 180 1 8 maxmix_fix2_s1
python scratch/bminus-round24/07_verify.py
python scratch/bminus-round24/09_independent_check.py
```

See [REPORT.md](REPORT.md) and [results.json](results.json).
