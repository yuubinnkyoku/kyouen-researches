# n11 34197 dup-group raw-level closure (1640z Dec 13, third-party session)

Third-party (no lane owned, nothing written to any lane dir) raw-level
in-repo closure of the COMPLETE class-34197 cross-class duplicate-key
group: all four pairs, both sides grounded in primary raws.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (including 34197,
16513, 34263) UNKNOWN at all times. No verdict is consumed by this
closure; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Result: CLOSURE_OK=258 CLOSURE_BAD=0 (2 runs byte-identical)

## What is closed

| pair | partner side | status before | this kit |
|------|--------------|----------------|----------|
| r3013 == r659 (class 16513) | 1050z lane completion kit raws (in-repo) | record-level (1630z kit, commit 12ee2774) | **raw level both sides** |
| r3014 == r696 (class 16513) | 1050z lane completion kit raws (in-repo) | record-level (1630z kit) | **raw level both sides** |
| r3054 == r1174 (class 34263) | 173rd-host segment kit raws (in-repo) | open ("pending dupkey obligation", 0220z scan) | **closed raw level** |
| r3058 == r1175 (class 34263) | 173rd-host segment kit raws (in-repo) | reparse Q8 cross-lane vs 162nd raws | **closed raw level, second independent 34263 grounding** |

- The 0220z Dec-9 third-party dupkey-scan listed r3054==r1174 and
  r3058==r1175 as "pending dupkey obligations ... LOSS(2) expected
  (173rd-battery-34263 lineage)". Both expectations are discharged:
  both sides measured LOSS(2) and agree node-exact.
- The 1630z kit's grounding asymmetry for r659==r3013 / r696==r3014
  ("34197 per-row raws are NOT in the repo") is resolved: the 34197
  lane per-row raws live on the persistent knowledge mount
  (`_n11-217th-class34197-lane/output/`) and are sha256-pinned by the
  in-repo closeout kit's `hashes-manifest.txt` (458 pins, all consumed
  files verified). The closeout S3/S4/S5 and reparse Q3/Q4/Q8 records
  remain as independent cross-checks and all agree.
- All four pairs agree on key, legal, gate verdict+nodes, third
  verdict+nodes, AND the third-impl bookkeeping fields ttHits and
  ttOverwrites (same 15M cap): r3013/r659 ttOv=3,634,902 ttHits=4,143,056;
  r3014/r696 ttOv=8,872,547 ttHits=6,926,795; r3054/r1174 ttOv=65,186
  ttHits=1,883,419; r3058/r1175 ttOv=74,944 ttHits=1,846,579. This
  extends the cross-lane ttOverwrites/ttHits determinism observation
  (1535z/1615z kits) to the full 34197 group at equal caps.
- The 162nd-lane mount raws for r1174/r1175 were additionally
  cross-checked against the 173rd kit's consolidated values (gate
  4/4, third A, ttOverwrites) — all agree.

## Method

From-scratch checker (`scripts/dup_group_34197_rawlevel_closure.py`):

- S0: transport pins — 16 in-repo files by git blob SHA-1 vs GitHub
  directory listings; 24 mount raws (4 rows x [.done, .third.done,
  third A/B, pp1-4]) by sha256 vs the closeout kit's in-repo
  hashes-manifest (458 entries).
- S1: 34197 side raw level: per-pass replay lines 4/4 node-exact,
  .done agreement, third A/B node-identical clean, .third.done
  pair-identical agreement, closeout S3/S4 + reparse Q3/Q4 record
  agreement, for r3013/r3014/r3054/r3058.
- S2: partner sides from in-repo kit raws (16513: r659/r696 incl. the
  131st premeasure cross-check; 34263: r1174/r1175 incl. input csv
  key/legal) + S2b: 162nd-lane mount raw cross-check.
- S3: pair closures raw-level (key/legal/verdict/nodes/ttHits/
  ttOverwrites/quads equality).
- S4: reparse Q8 key lines for all four pairs; 0220z expectation
  discharge; reparse Q8 r3058 cross-lane line agreement.

check.py / build.py were not run (no repo checkout in sandbox;
convention disclosure as in prior kits). User's computer unreachable
(scheduled task run); the 4137/4725 lane containers are likewise
unreachable this session. The knowledge mount survived this
session's sandbox reset; all consumed mount files are sha256-pinned
by in-repo manifests, so no evidence depends on unverifiable local
state.

## Files

- `scripts/dup_group_34197_rawlevel_closure.py` — from-scratch checker.
- `output/closure-transcript.txt` — run 1 (CLOSURE_OK=258 BAD=0).
- `output/closure-transcript-run2.txt` — run 2, byte-identical to run 1.
- `MANIFEST-sha256` — pins of all files in this kit.
