# n11 4725 esc-watcher: r2340 RESOLVED third-party xcheck (1435Z), 2026-12-13

Independent third-party verification of the class-4725 60M side-escalation
watcher kit (`n11-4725-60m-esc-watcher-1325z-20261213`) at its d8352a02
state (published 13:55Z by the 1200z owner session): **r2340 RESOLVED
side-60M WIN-form** raws + r2341 lane-30M INDET raws. The 1325z session
verified this kit at its 13:27Z pre-r2340 state (MANIFEST 4/4 + logic
review); this xcheck covers the r2340 escalation raws added afterwards.
Verifier: 1435z long-term-lane session, independent container; lane
container / knowledge mount unreachable, repo data only.

## Method

All 40 kit files fetched via GitHub API, **git blob SHA-1 40/40 byte-exact**
against the repo tree listing. `scripts/xcheck_4725.py <kit-dir>` re-derives
every check from the kit's own files; transcript in `output/`.

## Result: 31/31 PASS

- **V1** MANIFEST-sha256 39/39 (this kit's manifest uses no `./` prefix).
- **V2** r2340 lane-30M INDET state: 15M 4/4 INDET (`101,0,15000000,0,15000000`),
  30M 4/4 INDET (`101,0,30000000,0,30000000`, gate-indef-30m), third A 15M
  and 30M both runlimit:cap (`0,15000001` / `0,30000001`), `.done` /
  `.third.done` indef markers exact.
- **V3** r2340 60M escalation RESOLVED WIN-form: gate 4/4 node-exact
  `101,0,60000000,1,46548012` (**WIN-form @46,548,012**); third A/B pair
  node-identical (wallS 333.02 / 354.87 excluded) **result=1 @56,176,276**;
  `.esc.gate` / `.esc.done` markers exact; two-impl agreement; node ratio
  1.2068 (recorded observed; band ~1.185, prior upper 1.206 from the 4137
  r2288 kit).
- **V4** r2341 lane-30M INDET state: 15M/30M 4/4 INDET
  (`102,0,...`), third A 15M/30M runlimit:cap, indef markers exact.
  (r2341's own 60M escalation was in progress at publication; not in scope.)
- **V5** key/legal consistency: input.csv, all pp.out replay key fields and
  all third lines agree (r2340 `1729945206880469000:0` legal 101; r2341
  `1729945206880469120:0` legal 102); third legal declared/derived consistent.
- **V6** esc.log and watcher.log internally consistent; the third A/B lines
  quoted in esc.log byte-match the raw files; dispatch/finish timestamps
  consistent (r2340 full 13:24:50 -> 13:50:57 rc=0; r2341 dispatched 13:50:57).
- **V7** input.csv sha256 pins match the README (0e39f7f4..., 0a818aa5...).

## ERRATUM (kit files unchanged, raws authoritative)

**README prose key digits**: the README writes the two row keys as
`1729945206860469000:0` and `1729945206860469120:0` (4 places: the
"Rows escalated" section and both per-row sections). Every machine
artifact says `1729945206880469000` / `1729945206880469120` instead:
the sha-pinned input.csvs, all pp.out replay key fields, all third lines,
and esc.log. The prose dropped/transposed a digit (position 11-12: "86"
vs "88"). Values, verdicts and node counts are unaffected; any future
quoting of these keys must use the raws' `...880469xxx` form.

## Reproduce

```sh
python3 research/experiments/n11-4725-r2340-esc-xcheck-thirdparty-1435z-20261213/scripts/xcheck_4725.py \
  research/experiments/n11-4725-60m-esc-watcher-1325z-20261213
# expect: TOTAL: 31/31 PASS
```

## Epistemic state

Standard 11x11 empty board remains **UNKNOWN**. r2340's WIN-form is a
row-level 5-stone probe battery measurement (adoption-pending scratch,
verdict NOT consumed, chain-owner adjudication only); nodes are df-pn
ledger counts, not distances. check.py/build.py not run (no repo
checkout; n11-lane convention).
