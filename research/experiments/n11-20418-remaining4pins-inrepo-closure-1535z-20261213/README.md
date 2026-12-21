# n11 20418 remaining-4-pins in-repo closure (1535z, 2026-12-13)

Third-party (1535z long-term-lane session) closure of the FOUR remaining
class-20418 backward pins from published repository data alone, extending
the 1435z xcheck addendum (`n11-20418-completion-xcheck-thirdparty-1435z-20261213`,
commit b1ca3c4b) which closed the other three pins (r8232, r8248, r8252)
from in-repo partner completion CSVs and left these four on the 1100z
partner-raws (knowledge-mount) record, stating that no in-repo partner CSV
exists for classes 16901/16686/18683/19749.

That statement was too narrow: the partner measurements ARE in the repo,
published by the segment-battery era kits and the 18683 livecheck/valuepin
kits, in raw form (stronger than a CSV). This kit re-derives both sides of
all four pins mechanically and closes them fully in-repo.

## Result: 455 OK / 0 BAD, exit 0, two runs byte-identical

```
r8203 = r817  (153rd-class16901)  WIN(1)  gate @3,670,429   third @4,219,297
r8205 = r1997 (208th-class16686)  LOSS(2) gate @6,566,159   third @7,889,833
r8225 = r6715 (180th-class18683)  LOSS(2) gate @9,845,678   third @11,644,822
r8238 = r907  (153rd-class19749)  WIN(1)  gate @4,343,605   third @4,995,320
```

With this kit, ALL SEVEN armed pins of the class-20418 lane are closed from
in-repo data on both sides; the lane's pin surface no longer depends on the
ephemeral knowledge mount.

## In-repo partner sources (per pin)

- **r8203=r817**: `n11-class16901-segment-810-862-battery-one-hundred-
  fifty-eighth-host` (158th host, 2026-12-06) — results CSV, raw-gate-passes,
  raw-third, r817.input.csv, rows-facts.
- **r8205=r1997**: `n11-class16686-segment-1946-2000-battery-two-hundred-
  seventeenth-host` (217th host, 2026-12-07/08) — results CSV, raw-gate-passes
  (part1of2+part2of2), raw-third, r1997.input.csv.
- **r8225=r6715**: THREE independent in-repo copies of the full raw set
  (pp1-pp4, .done, third.A/B, .third.done):
  1. `n11-18683-full-livecheck-20423-early-rows-thirdparty-1215z-20261212`
     input/lane18683/output/ (byte-copies of the lane raws) + the four
     published livecheck transcripts (mount/sc x run1/run2, all four
     byte-identical),
  2. `n11-20417-20423-groundwork-r6717-r6723-valuepins-0700z-20261212`
     input/ (the 0700z FW2-pin registration raws),
  3. `n11-block-pin-registry-xcheck-0920z-20261212` input/raws/ (pp1 + done
     + third pair) + output/registry.csv (registry row),
  plus the third pair also in
  `n11-20417-20423-groundwork-valuepins-thirdparty-xcheck-0730z-20261212`.
- **r8238=r907**: `n11-class19749-segment-863-915-battery-one-hundred-
  fifty-fifth-host` (155th host, 2026-12-06) — results CSV, raw-gate-passes,
  raw-third, r907.input.csv, rows-facts.

All segment/livecheck kits use the same pinned binaries as the 20418 lane
(gate 36542394eb3f..., third_impl.js 08ea958ff59c...).

## Checks (scripts/inrepo_pin_closure_20418.py, 455 checks)

- **S0**: every file used is verified against its kit's MANIFEST-sha256
  (byte-exact retrieval proof). The 1100z kit publishes no MANIFEST; it is
  used only as an S4 prose-tier cross-reference (NOTE, not BAD).
- **S1** (20418 fresh side, completion kit 1410z): results CSV row +
  4/4 node-exact gate battery from raw-gate-passes (result, nodes, key echo,
  legal on every pass) + third A/B pair-identical record at 30M from
  raw-third.
- **S2** (partner side): the same re-derivation from each partner kit's own
  raws; for r6715, per-row raw files parsed from all three copies,
  cross-copy byte-identity for every shared filename (pp1/done/third.A/
  third.B/third.done in 3-4 copies each), the four livecheck transcripts
  byte-identical and containing the r6715 battery lines, and the
  block-pin-registry row equal to the pin values. Bonus: the 16686 kit's
  documented part1+part2 concatenation sha256
  (4fc38db28fe01aa53888ae073736c818eb167b62ec562c0df7597fdaca467f3d)
  is reproduced.
- **S3** (pin agreement): key, legal, gate verdict+nodes, third verdict+nodes
  identical on both sides and equal to the pincheck_20418.py constants,
  which are PARSED from the kit script (not hardcoded in the verifier).
- **S4**: the 1100z transcript (mount-era partner-side record) quotes the
  same values for all four pins.

## New observation: ttOverwrites is cross-cap invariant

The partner third pairs ran at 15M; the 20418 fresh third pairs ran at 30M
(noderatio-v3 cross-cap determinism: the third implementation stops at the
same ledger nodes either way). Beyond the node counts, the ttOverwrites
counters are ALSO identical across the cap difference, for all four pins:

```
r8203/r817:   ttOverwrites=409165   r8205/r1997: ttOverwrites=3695928
r8225/r6715:  ttOverwrites=7450518   r8238/r907:  ttOverwrites=927552
```

(quads=95670 and memoPower=22 likewise identical). This is a stronger
reproduction signature than node-exactness alone and is now checked
mechanically (S2 "third ttOverwrites == fresh 30M pair").

## Reproduce

```
python3 scripts/inrepo_pin_closure_20418.py <repo_root>
```

Exit 0 iff all 455 checks pass. The script re-runs read-only against any
checkout that contains the eight kits listed above.

## Epistemic state

Standard 11x11 empty board remains UNKNOWN. No verdicts are consumed; all
rows are adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn ledger counts, not distances. These are duplicate-key
measurement-record agreements, not class-level or board-level claims. This
kit verifies published measurement records; it does not re-run any search.
check.py/build.py not run (no repo checkout in sandbox; n11-lane
convention).
