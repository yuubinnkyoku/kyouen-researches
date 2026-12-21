# n11 pin-horizon b37/b40/b41 partner-raw re-derivation xcheck (0515z, 2026-12-16)

Fourth independent verification layer for the b37/b40/b41 kits, and the
complement of the 0453z main-only kit
(`n11-pinhz-b37-40-41-mainonly-xcheck-0453z-20261216`, 181 checks BAD=0,
published 04:59Z while this kit was being built — acknowledged, not
duplicated). The division of labor:

- 0419z kit: third-party xcheck against mount lane raws (547 checks).
- 0453z kit: main-only re-verification (181 checks); partner ledgers
  taken from the drivers' pinned values; also re-verified the 0419z
  kit's 75-entry MANIFEST.
- THIS kit: the one partner-side path the 0453z kit did not use —
  partner gate/third ledgers re-derived from the partner battery host
  kits' `raw-gate-passes.txt.part{1,2}of2` and `raw-third.txt`
  published on main (238th r1632 / 220th r1033 / 223rd r1768 / 226th
  r2026 host kits), matched node-for-node against the far-row kit
  outputs. This needs neither the mount nor trust in the drivers'
  pinned constants: the partner side is now re-derivable from main
  alone, by two structurally different routes (driver-pinned ledgers
  in 0453z; host-kit raw ledgers here), and both routes agree.

## Result

118/118 checks PASS, three runs byte-identical
(`output/xcheck-run{1,2,3}.txt`, identical sha256). Four mutation
tests (single-digit tamper in kit gate output, single-digit tamper in
partner host raw-third, one-byte tamper in claim evidence copy,
marker tamper in measure.log) all FAIL as required
(`output/mutation-tests.txt`).

## Checks

- M0: MANIFEST-sha256 full verification of the three kits; subset
  verification (every present file matches its entry) of the four
  partner host kits.
- B: per-kit internals — output inventory, zero-byte .err, gate 4/4
  node-exact on replay fields 4-8 with key pins, third A/B pair
  node-identical on fields 1-8,10- (wallS excluded), .done /
  .gate.fields4-8 / .third.done agreement, input.csv printf form,
  worklist-line consistency, driver sha256 pins, measure.log shape
  (marker counts, fleet pin prefixes, claim sha prefixes, monotonic
  timestamps), no findings markers.
- X: claim docs byte-identical (main == evidence main copy ==
  evidence claim-commit copy, the latter fetched this session at the
  pinned claim commits 00593845 / 8c5987ae / 07a523ff / 715c1da2),
  claim-before-measure, claim sha prefix in the driver START line,
  claim-meta pins.
- C (the new layer): partner gate 4/4 node-exact and equal to the kit
  gate fields4-8 (b41: both the 15M INDET battery 90,0,15000000,0,15000000
  and the 30M decisive battery 90,0,30000000,1,29074428); partner third
  A/B pair equal to the kit third on fields 3-8,10- (b41: partner third
  INDEF at both lane caps, runlimit:cap; the kit-internal escalated
  third @40M pair and its cross-row identity with r30015 are checked in
  B4e).

## Disclosed limitations

- The probe worklist file (sha256 202992f5...) is not on main; group
  membership (exactly-2-member) is taken from the claim docs and the
  kit worklist-line files, not re-derived from the full worklist.
- Fleet pins (host_bin, third_impl.js) are mount artifacts; this
  checker verifies only their 16-hex prefixes as recorded in the
  measure.log START lines, not the binaries themselves.
- The main-vs-claim-commit byte identity of the claim docs was
  established this session by fetching both revisions from GitHub;
  the checker re-verifies the staged copies, not the fetch.
- 0-byte .err files: sha256 pins are the empty hash; on a fresh
  checkout they verify as ordinary empty files.
- This kit does not re-verify the 0419z kit's MANIFEST (75 entries);
  the 0453z kit did that (bad=0) and it is not repeated here.

## Reproduction

From a main checkout containing this kit at
`research/experiments/n11-pinhz-b37-40-41-partnerraw-xcheck-0515z-20261216/`:

```
python3 research/experiments/n11-pinhz-b37-40-41-partnerraw-xcheck-0515z-20261216/scripts/mainonly_xcheck.py <repo-root>
```

The output is path-independent and deterministic; it must match
`output/xcheck-run1.txt` byte-for-byte (exit 0, `RESULT ALL_PASS`).

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned caps,
NOT board verdicts. No verdicts are consumed; no win/loss claims are
made. The 11x11 empty board remains UNKNOWN.
