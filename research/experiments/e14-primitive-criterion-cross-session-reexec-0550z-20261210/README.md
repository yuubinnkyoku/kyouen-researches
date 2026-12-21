# e14 cross-session re-execution: primitive criterion fix (0550z, 2026-12-10)

Cross-session (independent conversation, sandbox host, node v22.23.5)
re-execution of the s11 fast lane kit
`research/experiments/e14-primitive-criterion-20261210` (published
e44646c6; item K2038: e13CF event-matrix alignment fix, never-primitive
0, SKIP 6 resolved, all 56 target classes with explicit points). The
authoring session's own 0535z re-execution was disclosed as a
same-conversation post-reset instance; this kit is the cross-session
re-execution that remained available. No claims are changed by this kit.

A distinctive feature of this re-execution: the re-executing session had
**independently discovered the same bug and the same six firstPrimHit
values before fetching the published kit** (see `session-log.md`),
so the reproduction also serves as an independent double-discovery
confirmation of the K2038 core claims.

## Method

All kit files were fetched zero-transcription from main and verified
against the published MANIFEST sha256 pins (7/7 MATCH, see
`verify/input-pins-verified.txt`). Provenance was re-established first:
`make_e14.py` (sha256 d7533667..., byte-identical to the published copy)
re-generated `e14_primitive_criterion.js` from the staged
`e11_corelock.js` (sha256 pin 41291ee2... verified in-script) +
`e13_block.js` lines 1..381 (sha256 pin 118281a6..., splice boundary
asserted by content) + `e14_block.js` (sha256 51c1b448...), and the
regenerated file is byte-identical to the published script
(sha256 e1c9663e...). The 9 pinned inputs (branches_110.txt, e10.log,
e3_analysis.log, e3_search-1..5.log, e12.log) were staged from the
e13 kit, verified against the kit's pins before execution, and
re-verified in-run by the script's S0/S7pre gates on each run.

## Result: full reproduction

`node kit/scripts/e14_primitive_criterion.js` x2 (setsid-detached,
stdout/stderr separated): exit 0 both runs, ~2m20s each, stderr =
per-branch wall-clock progress lines only.

- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 99319df3..., 9,766 B).
- E11_TOTAL_BAD=0 and E14_TOTAL_BAD=0 in both runs; no [BAD] lines;
  all in-run gates OK.

Reproduced headline numbers (K2038):

- Machine columns (hit exists, primitivity ignored = e12/e13
  semantics) vs pinned e12.log: **57/57 branch rows ALL MATCH**;
  in-scope classes=36,920, live=12,972, unresolved=0.
- **never-primitive 0**: hits>0 total 1,729 = formPrincipal 1,729
  (machine-principal = form-principal on the whole in-scope corpus);
  never-primitive corrections to the census: 0.
- **SKIP 6 resolved**: firstPrimHit = 4,081 / 3,739 / 3,057 / 4,729 /
  5,415 / 5,065 (all neg(377,197)); published 50 hits unchanged,
  non-minimal 0; **SKIP constructive points 6/6 fully verified**
  (equation, gcd, congruence, (E), gcd(X,r)=g, z-contract,
  point-cls=census); all 56 target principal-live classes with
  explicit points.
- Far firstPrimHit 35 classes (idx 205..281,659): 6 constructive
  full-point verifications + 35 independent mod-walk
  minimality/primitivity confirmations.
- Sweep constructive count under the fixed machinery: 570 (published
  historical: 570; skipped 434 -> 434, unchanged).
- Census confirmation: realized 1,060 = main 301 / flip 301 / both 46
  / neither 412; unrealized-live 11,912; hardness 154/288/412;
  K2012 corollary violations 0; neither-orbit bound 412 + 20,020 =
  20,432 unchanged.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- never-primitive 0 is a finite complete judgment over the in-scope
  (4*Delta' < 2^53) corpus, not a universal claim over all Delta'.
- This kit changes no claims; it strengthens the independent
  verifiability of K2038 (cross-session host, byte-identical
  reproduction, provenance chain re-established from pinned parts,
  and an independent pre-publication discovery of the same bug).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Computer unreachable this session (scheduled
  task without desktop app).

## Files

- `output/run1/e14.log`, `output/run2/e14.log` - re-execution runs (raw stdout)
- `verify/input-pins-verified.txt` - 7/7 kit sha256 + provenance + 9/9 input pins
- `verify/determinism-check.txt` - run comparison record
- `session-log.md` - chronological session record (incl. the independent
  discovery path)
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
