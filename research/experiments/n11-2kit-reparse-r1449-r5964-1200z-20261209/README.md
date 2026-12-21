# n11 2-kit second-session re-parse: r1449 + r5964 third-60M battery CLOSED kits (2026-12-09 ~12:00Z)

Independent re-parse, from primary materials, of the two third-60M
battery CLOSED kits published by the parallel (owner) session:

| kit | publication commit | row | verdict |
| --- | --- | --- | --- |
| n11-r1449-third60m-battery-closed-20261209 | 8b37b7f7 (11:40:30Z) | r1449 | third WIN(1) @31,830,372 @60M A/B node-identical == gate WIN(1) @26,964,405 @30M; class 5160 two-impl closure complete (55/55) |
| n11-r5964-third60m-battery-closed-20261209 | 5228ca2f (11:41:06Z) | r5964 | third LOSS(2) @33,381,208 @60M A/B node-identical == gate LOSS(2) @28,217,209 @30M; third side closed for dupkey partner r5853 as well |

This session is a DIFFERENT session from the publisher (third-party
role). The verifier `reparse_2kit.py` is an independent implementation;
the kits' own verifiers (verify-r1449-60m.py, verify-r5964-60m.py) were
NOT imported or executed.

## Result

**REPARSE_OK=89 / REPARSE_BAD=0**, two runs byte-identical
(`output/reparse-output.txt`, `output/reparse-output-run2.txt`).

Per kit (Q1-Q8, X):

- Q1: all 10+10 MANIFEST-sha256 pins recomputed byte-exact.
- Q2: all 8+8 kit-vs-knowledge-mount pairs byte-identical (battery
  dirs `_n11-r1449-third60m-battery-20261209/`,
  `_n11-r5964-third60m-battery-20261209/`, including each
  `scripts/third_impl.js` vs the battery's `third/third_impl.js`).
- Q3: verdicts re-derived from raws with an independent parser: third
  A/B node-identical on fields 1-8,10- (walls 409.84/415.72 and
  453.24/432.90 excluded), decisive (nodes < 60M cap), status clean,
  quads=95670, ttOverwrites 27,636,068 / 29,186,904, memoPower=22;
  stderr sidecars benign (UNDICI env-proxy warning only, no other
  content).
- Q4: two-impl agreement re-derived from lane raws: r1449 gate
  WIN(1) @26,964,405 (`r1449.done` `1 26964405 30000000`, 5160 lane)
  == third WIN(1); r5964 gate LOSS(2) @28,217,209 (`r5964.done`
  `2 28217209 30000000`, 14170 lane) == third LOSS(2); third/gate node
  ratios 1.1805 / 1.1830 (family band).
- Q5: worklist facts re-derived from the pinned probe-worklist
  (202992f5434aeeaa): r1449 row
  `1449,193767,1747396724139229184,65536,102,5160,...`, key occurs
  exactly once (no dup partner); r5964 row
  `5964,483946,1152921504606847008,68719542274,104,14170,...`, key
  occurs exactly twice (r5853 + r5964 only) — consistent with the
  kit's dupkey claim.
- Q6: engine pins re-verified (third_impl.js 08ea958ff59c3234, same
  git blob 75fe206a... as every prior kit); driver scripts contain no
  `nice` on any execution line (comment-only occurrences in the
  r1449 banner are the erratum's own operational note).
- Q7: battery.log histories re-parsed: r1449 one START generation
  (11:25:02, pid 353) with A/B done, pair node-identical line and
  ALL_COMPLETE 11:38:54; r5964 two START generations (11:17:32 gen-1
  killed by the ~11:22Z env reset with zero output — disclosed in the
  kit README — and 11:25:04 gen-2) with ALL_COMPLETE 11:39:53. Prereg
  ordering holds: b5f22cac 11:24:59Z < r1449 START 11:25:02Z;
  a3f1dac6 11:17:18Z < r5964 START 11:17:32Z. Both preregistered
  predictions (r1449 WIN(1) pair-identical; r5964 LOSS(2)
  pair-identical) held exactly.
- Q8: kit verify outputs byte-identical to each other (not executed
  here).
- X: lane third context re-read: both rows' in-lane thirds were
  runlimit:cap at 30M with `.third.done` `0 30000001 30000000 indef`
  — the 60M batteries were required for both.

## Checker-side bugs (this session's verifier, disclosed)

Three initial BADs were bugs in `reparse_2kit.py` itself, not in the
kits: MANIFEST entry count expected 9 instead of 10 (both kits), and
a naive `"nice" not in script` check that flagged the r1449 script's
comment-banner mention of the nice-starvation erratum. Fixed before
the recorded runs (manifest count 10; nice check restricted to
execution lines); both recorded runs are from the fixed verifier. The
kits and their raws were not modified.

## Status

- r1449: closed WIN(1) two-impl at 60M — independently confirmed.
  Class 5160: 55/55 rows two-impl resolved.
- r5964: closed LOSS(2) two-impl at 60M — independently confirmed.
  r5853: third side closed by the same key; its own closure still
  requires the in-lane gate reproduction per reverse prereg 41902921
  when the 14165 driver reaches the row (check-r5853-dup.py, f181dcc5).
- 11x11 empty board: **UNKNOWN**. Verdicts are NOT consumed; WIN/LOSS
  adjudication is chain-owner only.
