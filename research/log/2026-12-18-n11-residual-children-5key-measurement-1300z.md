# 2026-12-18 n11 residual-children 5-key direct measurement (1300z long lane)

Session: 2026-12-18 ~13:02Z long-term-lane session (fresh sandbox,
native execution upgraded at ~13:05Z). Latest main re-fetched before
work: HEAD 4d742d6c (fast-lane 1245z), matching the knowledge resume.
No parallel lane activity found (no new commits during the session
window up to publication).

## What was done (resume items 1 and 2 of the 1230z ifadopted refresh)

**Item 1 (top priority): the 5 residual children were directly
measured.** The 1230z addendum identified the exact 5 canonical S5
keys behind the 4 near-free classes' coverage gap (11779/19299/20417/
23482) and addendum-2 proved they are absent from every completed
lane; the resume note was that closing them needs direct df-pn
measurement and that this sandbox has no engine. This session built
the measurement environment from published repo artifacts instead:

- Primary: `jsreplay.js` (sha256 845856175d3c793a...), the published
  node-exact replica of the cpp exact-replay path. The pinned host bin
  (36542394eb3f7ab0) could not be rebuilt: this sandbox has no
  C/C++ compiler (gcc/g++/cc/clang/tcc/zig/rustc all absent, no
  package installs possible). Disclosure in the kit README.
- Third: `third_impl.js` (sha256 08ea958ff59c3234...), byte-exact
  against the lane pin (k07 kit copy).
- **k18cal bracket, both ends of the battery, both engines
  node-exact against the published lane pins**: gate
  `88,0,15000000,2,2794769` (4/4 bracket passes), third
  `third,k18cal,5,88,88,2,3206199,1825665` with
  `ttOverwrites=66792` (2/2 bracket runs).

Protocol per lane convention: gate 4 fresh-cold passes @15M
(node-exact across passes), 30M battery branch on 4/4 INDET (not
needed), third A/B pair at the resolving cap (node-identical,
wallS excluded). Single sequential driver, 13:10:23Z-13:19:11Z.

**Results: 5/5 LOSS(2) @15M, zero WIN, zero INDET, zero
escalations, two-implementation agreement 5/5.**

| s5_index | class | key | legal | gate @15M | third @15M |
|---:|---:|---|---:|---:|---:|
| 93823 | 11779 | 1297036830121656320:131073 | 84 | 2 @5,512,708 | 2 @6,352,203 |
| 645317 | 19299 | 1153062242096250880:67633152 | 80 | 2 @2,430,527 | 2 @2,746,268 |
| 671129 | 20417 | 1155173373140013056:131072 | 80 | 2 @2,928,981 | 2 @3,322,190 |
| 550446 | 23482 | 1153203048571469824:16 | 74 | 2 @1,651,408 | 2 @1,842,650 |
| 744767 | 23482 | 1152921573611536384:16 | 82 | 2 @3,005,192 | 2 @3,394,318 |

Assembler audits 44/44 PASS, deterministic (run1==run2). own-bug
found and fixed before publication: k18cal bracket prefix tag
`third` collided with the output's own leading `third,` token in
`parse_third` (A0 parse artifact; measurement rows unaffected).

**Class-level consequence (projection, conditional on ledger
adoption):** the 1230z X4 analysis showed these were the only
unknown cost children left for the 4 classes under ifadopted; with
all 5 measured LOSS(2), classes 11779, 19299, 20417, 23482 join
1016/10237/10968 as free under ifadopted (free_now 35 -> 39,
conditional). This is the published analysis applied to the new
rows; the formal re-projection (re-running
`ifadopted_frontier_refresh.py` with this CSV as an additional
fail-closed source) is the natural next kit. The 5 keys have no
worklist rows, so `public_ledger_refresh.py` cannot consume them
as-is (RANGE conflicts by design); the kit CSV
(`residual-children-verdicts-1300z.csv`) deliberately avoids the
`results-gate-` name and the ledger annex question is left to the
chain owner.

**Item 2: census-closable x viable cross**
(`output/census-viable-cross-1300z.csv`, joins only). 38 of the 40
census-closable classes appear in the 638-row viable ranking (8901
and 16304 do not: already not-unknown under ifadopted). The
measurement-priority queue after the residual 5: 8816 (viable_rank
21, 55/56 unknown, 1 measured LOSS already), then 23426, 29046,
7948, 13080, 10056, 12359, 12549, 13248, 13397, 19659, 31542,
32858, 33576, 5231, 8176... The 48-unknown viable head (16757,
23963, 20421, 30345...) is entirely outside the census-closable
set: the frozen lane program's next-cheapest targets are the
~55-58-unknown census-closable classes.

## Kit

research/experiments/n11-residual-children-5key-measurement-1300z-20261218/
(README, MANIFEST-sha256, scripts 5, input 9, output 14 incl. full
raw transcripts). Pinned inputs sha256-verified byte-exact against
the publishing kits' MANIFESTs (residual-children-nearfree 30982a31,
census-closable-selections 1d4d42e3, closure-candidates-viable
183db20f).

## Epistemic state

Standard 11x11 empty board UNKNOWN. All 5 rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger bookkeeping, not
distances. The class-free statement is a projection conditional on
ledger adoption, not an adjudicated fact. check.py/build.py not run
(no repo checkout; n11-lane convention). PC unreachable
(scheduled task).

## Next steps

1. Formal re-projection: re-run the 1230z
   `ifadopted_frontier_refresh.py` with this kit's CSV as an
   additional fail-closed source (graph rebuild ~10 min class host);
   expected: ifadopted free_now 35 -> 39, per-root/worklist/greedy
   deltas quantified.
2. Lane program priority after the residual 5: class 8816 (55
   unknown, 1 measured LOSS), then the census-viable cross queue.
3. Ledger annex decision (chain owner): how worklist-external
   children (s5_index-keyed) enter the public verdict ledger.
