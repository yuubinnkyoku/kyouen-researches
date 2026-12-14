# Residue-67 accounting closure audit (K2329): every one of the 67
# uncovered leftover states is on a PROVED reachability witness

Kit: `parabola-ddim-moment-curve-s0-residue67-closure-audit-1400z-20261214`
Date: 2026-12-14 (s0 fast lane, 1400z session)

After K2328 (DZ q=0, 1330z) every grammar schema of the
residue-67 accounting is proved.  This kit machine-audits the
CLOSURE itself, independently of the per-family proof kits:

- the 67 are REBUILT from scratch (published census semantics,
  K2316 R1 definition) -- count 67, m-split 16 + 51 + 0;
- every proved family's members are enumerated from the pinned
  sibling kits' own state forms over the full natural domains
  (m <= 110);
- coverage: 66/67 are members of proved families (raw covers
  overlap: MASTER's E=4 slice IS DX, 36 multi-tag states --
  allowed and reported);
- the published PARTITION (K2321 T5: 34 DX/Ds + 17 [DZ1 4 +
  TB1* 4 + TB2 2 + MASTER 7] + 2 TB2 small-m + 14 [13 sporadic
  members + S2]) is verified as an EXACT assignment by max-flow
  feasibility (66/66, every bucket quota met exactly);
- S2 = {-1},{1},[4,5] @ m=1, the single state uncovered by
  families, is verified by an EXPLICIT 2-step trace
  W(1) --(0,1)--> (-1),(2,3),(5) --(1,1)--> (-1),(1),(4,5):
  sym_apply-exact, intermediates valid, per-step inc 10 and 4
  (>= 4), total 14 == norm difference, <= cap 20;
- the DZ q=0 slice (K2328) is disclosed for what it is: a
  4-block family with 376 members m <= 110, 2 visible, and 0
  members among the (3-block) 67 -- the 67-side DZ covers come
  from the q=1 slice (K2327); the DZ schema is proved on both
  slices, the 67-side closure needs q=1 only.

## The audited claim (K2329)

Within the census scope (m <= 110, cap 20m, BFS semantics of
q20_extract.bfs), each of the 67 uncovered leftover 3-block
states has a proved reachability witness: 66 as members of
universally proved grammar families (DX/Ds K2318, DZ q=1
K2327, TB1* K2326, TB2 K2325, MASTER K2323, G1/G2/H/JP/KT/M/L
K2322, J/N K2324) and S2 via the explicit trace above.  The
enumeration of the 67 itself is a finite computation (census);
the reachability of each member is proved.  Optimality,
off-diagonal structure, and the 11x11 open board are out of
scope.

## Files

- `scripts/closure_audit.py`  the audit (checks C1-C7, final
  line `CLOSURE_OK checks=7`).
- `output/closure-log.json`  machine log (results, raw cover
  counts, multi-tags, the C5 assignment, S2 trace).
- `output/run1.log`, `output/run2.log`  two full runs,
  byte-identical (sha256 in MANIFEST).

## Pinned dependencies (sibling kits, relative imports)

- 0930z kit: q20_extract (bfs/sym_apply/W_blocks), l3_cover
  (census/valid_state/norms), l3_resid (build_leftover,
  fam_members_all), l3_dxe_core (tb2_state/tb2_m).
- 1000z kit: l3_master (dz_m/dz_state q=0 and q=1,
  master_state/master_ok).
- 1020z kit: l3_spor (the 9 sporadic family state forms and
  domain predicates).
- 1130z kit: l3_tb1s_proof (tb1s_members/tb1s_state/tb1s_m).

## Method notes

- The audit does NOT prove reachability; it audits coverage.
  The witnesses' own proofs are the pinned K items.
- The max-flow feasibility check (C5) is exact integer
  arithmetic; the bucket quotas are the published accounting
  (K2321 T5b: 17-side DZ1 4 + TB1* 4 + TB2 2 + MASTER 7; TB2
  small-m 2; sporadic 13 = G1 2, G2 2, H 4, J 1, JP 1, KT 1,
  M 1, N 1; S2 1).  L (K2322, proved) has quota 0: its visible
  67-side member S8 = G1(1)@3 = L(1)@3 is assigned to G1.
- Epistemic scope: census-scope enumeration is computational
  (rebuilt here and matching K2316 R1); member reachability is
  proved (universal symbolic proofs); S2 reachability is an
  explicit verified trace.
