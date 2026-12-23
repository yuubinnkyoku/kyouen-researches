# n11 published-winchild registry addendum-7 (2350z, 2026-12-22)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Canonical addendum-7 to the published winchild registry: the delta
since addendum-6 (2020z, post-state 2,113 pair-unique rows / 2,063
unique kids / 98 WIN), reconstructed from byte-exact copies of the
published sources.

Delta: **69 rows = 3984 closure 1 (WIN 145989) + 17180 closure 5
(WIN 494939 dual-service 16635+17180, LOSS 562780/563582/564289/
564991) + 29004 closure 13 new of 38 (WIN 140131 + 12 LOSS; the
other 25 rows are already in addendum-5/6 and are verdict-cross-checked
25/25 agree, 0 WIN/LOSS conflicts) + 34138 in-flight raws-derived 3
(902997/925796/944302, all LOSS(2) two-impl @15M) + 4508 in-flight
raws-derived 8 + 34337 in-flight raws-derived 16 + 32892 in-flight
raws-derived 23 (all LOSS(2) @15M except 660015, LOSS(2) via the 30M
battery: res15=0 INDET @15M 4/4 node-exact, b1-b4 4/4 node-exact
15645494 @30M, third A/B pair-identical 18353078 @30M)**.
0 overlapping (kid,kit_class) pairs within the delta, 0 overlap with
the baseline union (machine-checked).

Post-state: **2,182 pair-unique rows / 2,132 unique kids / 101 WIN
rows (all adoption-pending scratch) / 110 distinct kit names of which
105 with a published verdict CSV (16831, 34138, 4508, 34337 and
32892 raws-derived only)**. New kids: 69 (every delta kid is new to
the registry; 0 dual-service kids, 0 verdict disagreements).
0 verdict conflicts across the full published chain (re-verified
in-session from the 9 published chain files + this delta).

The three new WIN rows are each backed by an independent cross-host
reproduction: 140131 by this session's 29004 closure xcheck (62/62
PASS, kit n11-29004-closure-xcheck-2350z-20261222, commits
910b8581/1cd89c51), 494939 by the 2130z 17180 closure xcheck (81/81
PASS), 145989 by the 2130z 3984 closure xcheck. The raws-derived rows
follow the 1450z raws-read convention (16831 precedent): gate pp1-pp4
uniform 4/4 node-exact, third A/B pair-identical, third==gate verdict,
legal cross-checked vs legal-<kid>.txt, key lo/hi cross-checked gate
vs third; 660015 follows the 2200z ck2 battery precedent (INDET @15M
disclosed, the 30M block is the verdict source).

## Kit

research/experiments/n11-published-winchild-registry-addendum7-2350z-20261222/
- input/: byte-exact copies (git blob-SHA verified) of the published
  sources: closure/costchild-verdict-3984.csv (blob 4995bcda85, 1
  row), closure/costchild-verdict-17180.csv (blob ecf91ac448, 5
  rows), closure/costchild-verdict-29004.csv (blob 2c7ec11c9e, 38
  rows), new-verdict-rows-addendum5.csv (blob 02f8109c5d, 18 rows),
  new-verdict-rows-addendum6.csv (blob f8b4d9a3b7, 31 rows), and the
  gate/third/legal raws for the 50 in-flight keys (150 files, LF
  byte-exact; CSVs keep their published line endings).
- scripts/build_addendum7.py: stage-1 self-contained builder (stdlib
  only, 2-run byte-exact determinism, all assertions hard-gated,
  input-CSV sha256 hard gates).
- scripts/stage2_verify_addendum7.py: stage-2 in-repo full-chain
  verifier (baseline 2,113/2,063/98/105 reproduction, 10 in-chain dups
  0 conflicts, delta 69/0/0/69/0, post-state 2,182/2,132/101/110).
  The 2350z session ran it against byte-exact local copies of the
  published files (git blob-SHA verified).
- output/: new-verdict-rows-addendum7.csv (69 rows, sha256
  b6b493111729050a9bc44033c898c8f60eb5831a117421b78c66c47fad483fda),
  inflight-kit-sweep-addendum7.csv (25 kits, re-verified 00:2xZ),
  checks.txt (sha256
  a927f7e45c8c310758daad6fb47c7d0daca0f0c622fbafd865142cf06a4ec878).
- MANIFEST-sha256: 162 lines, self-line true-empty-hash convention.

## Session context (2350z)

This session first published the independent cross-host xcheck of the
29004 battery closure terminal key 140131 (62/62 PASS 0 FAIL, 2-run
byte-exact, fresh-cold node-exact 11,321,357; kit
n11-29004-closure-xcheck-2350z-20261222, commits 910b8581/1cd89c51),
then built this addendum. The batteries themselves are managed by
their staking sessions (29004 1750z-b/2130z, 32892 1830z/2200z,
34138 1915z/2130z, 34337 2020z, 4508 2115z) and remain in flight or
closed by them; this addendum does not touch their kits. At the
00:2xZ snapshot: 32892 23/60 done (2200z in flight on 806155),
34138 10/61 done (2130z resume continuing), 34337 16 done, 4508 8
done; 3984 (1/1) and 17180 (5/61) closed STOP_AT_WIN; 14 legacy kits
unchanged; 23763/28750/29828 closed (unchanged).

## Next addendum

addendum-8 baseline = this kit's post-state (2,182 pair-unique).
