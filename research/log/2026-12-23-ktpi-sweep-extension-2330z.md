# 2026-12-23 ktpi sweep extension 2330z (fast lane)

Session 2330z (started 2026-12-22T23:29Z), published 2026-12-23T01:1xZ.
Kit: `research/experiments/ktpi-sweep-extension-2330z-20261222/`
K item: K2855. Extends K2675 (ktpi-shadow-1600z-20261219).

## What was done

1. **Stake** (23:38Z, commit 9456809f): claim
   `research/claims/2026-12-22-2330z-ktpi-sweep-extension-stake.md` —
   ktpi no-resumption strengthening, e42 kit untouched (2250z stake).
2. **Kit reproduction**: fetched the 4 published scripts; validated
   j=41/147/226/452 against the published det-slim.jsonl — full float
   precision identity (ratio 0.9842902310855156 / 0.9999948571506388 /
   0.9999968034854795 / 0.9999968034848409, shadow_rungs identical).
3. **Sweep j=601..1300** (700 members, chunked, incremental pushes):
   ALL NOFAIL. Combined with the published sweep: j=41..1300, 1260
   members, all NOFAIL.
4. **Integer dip verification n=3,4,5**: j=678/904/1130, ratio =
   cos(4nφ) with |diff| = 0.00e+00 at 15 digits.
5. **Plateau bands (NEW)**: ratio = cos(4⌊s⌋φ) float-exact blocks after
   each integer dip: n=1: 227..265, n=2: 453..492 (+island 496, diagonal
   interleave 493/494), n=3: 678..723, n=4: 904..949, n=5: 1130..1174.
   Boundaries b_n: b_1 straddles √2/8, b_3∩b_4∩b_5 = (0.1999, 0.2001)
   contains 1/5. [CONJECTURE] b_n → 1/5. Post-plateau winners:
   odd-eighth diagonal-cluster (n=1,2) vs +1-shifted mixed window (n≥3).
6. **Structural lean certificates**: j=267/301/350/377/420/452 all
   CERT-NOFAIL (n=2 integer dip + 1/3-family dips n=1,2 now unconditional).
   Ceiling: k=9944 OK (86.5 s), k=10846 OOM (exit 137).
7. **Digit-limit variant**: ktpi_sweep_hi.py (1-line diff, 200000→600000)
   for j ≥ 1167 (minTT > 200k digits).

## Incident: full sandbox reset

At ≈00:2xZ (during lean cert j=301/377) the execution environment was
reset (remote command failure + restart); ALL local files were lost
(sweep 700 records, plateau re-sweeps, lean certs, val spots). Recovery:
scripts re-fetched from the repo, 4-spot determinism check re-run
(identical), full sweep recomputed (identical values at all inspected
points), plateau re-sweeps recomputed, lean certs re-run (identical
verdicts/values). Lesson applied for the rest of the session: output
files are pushed to the repo per chunk immediately after completion.
Also lost an earlier cleanup attempt where a `wb`-reopen was killed
mid-write (sweep file truncated to 0); chunked per-range output files
avoid single-file rebuilds.

## Pushes

- 9456809f claim stake (23:38Z)
- fd05f147 chunk A j=601..780 (00:36Z)
- e470589e chunks B-E j=781..1300 (01:05Z)
- 202f565a plateau re-sweeps + det + lean certs + analysis + MANIFEST (01:05Z)
- (this commit) README + K2855 + log + scripts + claim close

## Next candidates (fast lane)

- b_n → 1/5: compute n=6 plateau (j≈1357..1403, k≈30k — sweep feasible
  ~4 s/j, lean OOM) to test the boundary bracket.
- Post-plateau +1-shifted mixed window: exact span law (analogue of the
  dip identity) — the window is the same family with offsets shifted by
  +1, so a sum-to-product identity with s* → s* − 1/4·(?) should exist;
  derive and verify at j=724/725/950/1175.
- 2/3-family dips at n=1,2 (j≈377 done for 1/3; 2/3 spots j≈... within
  the cert ceiling k ≤ 9944) — close the remaining "2/3 dips" half.
- Contiguous lean certs j=267..~460 (ceiling-bounded; ~50 s/j average).
