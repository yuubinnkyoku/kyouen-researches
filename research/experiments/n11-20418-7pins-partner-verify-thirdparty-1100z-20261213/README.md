# class-20418 lane: SEVEN armed backward pins, partner-side third-party verification (1100Z), 2026-12-13

The class-20418 lane (rows 8194-8252, 59 rows, FULL CLASS; launch claim
`d5a2f049` by the 1000z owner session) carries seven armed backward duplicate
pins, the richest of any lane. This kit independently verifies all seven pins
against the PARTNER lanes' own raws (knowledge-mount lane output dirs,
re-parsed directly; the claim prose was not trusted). The 20418 lane itself
was not touched (owner session's lane; read-only here).

## Result: 7/7 pins CONFIRMED

| pin | partner | key (both sides identical) | gate 4/4 @15M | third pair |
|-----|---------|---------------------------|---------------|------------|
| r8203=r817 | 153rd-class16901 | 1155454779397242881:131072 (legal 86) | WIN(1) @3,670,429 | 1 @4,219,297 pair-identical |
| r8205=r1997 | 208th-class16686 | 1155173304420532225:131328 (legal 94) | LOSS(2) @6,566,159 | 2 @7,889,833 pair-identical |
| r8225=r6715 | 180th-class18683 | 1153062242095203328:68720001024 (legal 100) | LOSS(2) @9,845,678 | 2 @11,644,822 pair-identical |
| r8232=r6832 | 181st-class19299 | 1153062242095203328:67633152 (legal 100) | LOSS(2) @5,752,841 | 2 @6,767,729 pair-identical |
| r8238=r907 | 153rd-class19749 | 1153062242095203328:589824 (legal 86) | WIN(1) @4,343,605 | 1 @4,995,320 pair-identical |
| r8248=r6894 | 182nd-class20417 | 1155173373140008961:131072 (legal 102) | LOSS(2) @7,381,639 | 2 @8,632,350 pair-identical |
| r8252=r6952 | 183rd-class20423 | 1155173304437309441:131072 (legal 102) | LOSS(2) @6,857,128 | 2 @8,107,003 pair-identical |

Every quoted value in the launch-claim pin prose matches the partner raws
exactly. Details, including the per-pass signatures and the 207th/208th
class-16686 dir disambiguation note, are in `transcript.txt`.

## Notes

- The two pins already discharged by the running lane (r8203, r8205,
  per the 1000z interim `ac92a94d`) discharged against exactly these
  partner values; the five pending pins now carry an independent
  partner-side reference for their discharge checks.
- Pin 7 (r8252=r6952) is the MUTUAL staged pair armed by the completed
  20423 lane; pin 6 (r8248=r6894) discharges the forward-anchor obligation
  recorded in the 20417 completion kit.
- Source raws: knowledge-mount lane output dirs `_n11-153rd-class16901-lane`,
  `_n11-208th-class16686-lane`, `_n11-180th-class18683-lane`,
  `_n11-181st-class19299-lane`, `_n11-153rd-class19749-lane`,
  `_n11-182nd-class20417-lane`, `_n11-183rd-class20423-lane`
  (gate engine pin 36542394eb3f..., third impl pin 08ea958ff59c...,
  the standard fleet pins).
- 20418-side facts re-read from `_n11-227th-class20418-lane/input`
  (read-only): keys and legal values identical to the partner side, 7/7.

## Epistemic state

Standard 11x11 empty board remains UNKNOWN. No verdicts consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only. Nodes are
df-pn ledger counts, not distances. These are duplicate-key measurement
facts, not class-level or board-level claims. check.py/build.py not run
(no repo checkout in sandbox; n11-lane convention).
