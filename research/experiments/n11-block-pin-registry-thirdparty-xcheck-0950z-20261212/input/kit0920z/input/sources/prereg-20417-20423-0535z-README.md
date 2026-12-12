# n11 20417/20423 prereg groundwork (0535z): staged-lane dup structures independently re-derived, r1995/r1994 stale-README corrections, six backward value pins registered from primary raws

Groundwork for the FUTURE class-20417 and class-20423 prereg kits
(staged lanes `_n11-182nd-class20417-lane` rows 6840-6897 and
`_n11-183rd-class20423-lane` rows 6898-6955, staged 2026-12-08, NOT
STARTED; closeout queue ranks 3-4 after class 18683/19299 in the
official post-drain census 0415z/069cc6a8). Authored 2026-12-12
~05:3xZ by the 05:0xZ long-term-lane session while the class-18683
lane (relaunched 05:11Z, claim addendum 9ea474ef) runs. Same
methodology as the 19299 groundwork kit (23e88c8f). No lane was
launched here.

## Machine-derived structure (scripts/analyze_block_dups.py, stdlib, exit 0, OK=5 BAD=0)

- class 20417: rows 6840..6897, 58 rows / 58 distinct keys, intra 0.
  Boundary: r6839 class 19299, r6898 class 20423. Backward cross dups
  5, forward 2 (r6894==r8248 class 20418, r6896==r6951 class 20423).
- class 20423: rows 6898..6955, 58 rows / 58 distinct keys, intra 0.
  Boundary: r6897 class 20417, r6956 class 22150. Backward cross dups
  6, forward 1 (r6952==r8252 class 20418).

## Stale-README corrections (same pattern as the 19299 kit)

Both staged READMEs (written 2026-12-08 ~11:4xZ) list the class-16686
partners as "UNMEASURED, no current obligation". Both are STALE: the
208th class-16686 lane (run 2026-12-11) measured them with FULL
batteries. Pins re-read from primary raws:

- r6851==r1995 (20417): r1995 gate 15M result=2 @4,159,179; third
  pair result=2 @4,778,031 pair-identical (208th lane raws). NEW pin.
- r6909==r1994 (20423): r1994 gate 15M result=2 @5,181,462; third
  pair result=2 @5,984,537 pair-identical (208th lane raws). NEW pin.

## Backward obligation table at authoring time

class 20417:

| id | pairing | status |
|----|---------|--------|
| OB-a | r6849==r842 (16901) | staged-README pin, re-verified from primary raws: gate 2 @6,115,460 / third 2 @7,010,880 pair-identical |
| OB-b | r6851==r1995 (16686) | NEW value pin registered here (stale-README correction) |
| OB-c | r6869==r6723 (18683) | PENDING: r6723 is the LAST queue row (position 58) of the in-flight 18683 lane |
| OB-d | r6876==r6838 (19299) | PENDING: 19299 lane not started |
| OB-e | r6884==r912 (19749) | staged-README pin, re-verified: gate 2 @2,448,637 / third 2 @2,748,333 pair-identical |

class 20423:

| id | pairing | status |
|----|---------|--------|
| OB-a | r6907==r835 (16901) | staged-README pin, re-verified: gate 2 @5,755,092 / third 2 @6,623,275 pair-identical |
| OB-b | r6909==r1994 (16686) | NEW value pin registered here (stale-README correction) |
| OB-c | r6927==r6717 (18683) | PENDING: r6717 is queue position 52 of the in-flight 18683 lane |
| OB-d | r6936==r6837 (19299) | PENDING: 19299 lane not started |
| OB-e | r6942==r914 (19749) | staged-README pin, re-verified: gate 2 @2,731,189 / third 2 @3,078,646 pair-identical |
| OB-f | r6951==r6896 (20417) | MUTUAL PAIR: r6896 is a forward row of the 20417 lane itself; whichever of 20417/20423 runs first pins the other (r1717 mechanism, intra-block) |

## Operational notes for the launching sessions

1. The 18683 completion kit must register the r6723 and r6717 pins
   (values from its own r6723/r6717 raws) for the 20417/20423 lanes,
   exactly as it must register r6701 for the 19299 lane.
2. The mutual r6896==r6951 pair means 20417 and 20423 closeouts are
   linked; the later lane carries the earlier lane's pin.
3. Census expectations for each lane must be pre-registered against
   the census baseline current at its launch (the 11th edition after
   the 18683 closeout, then the 12th after 19299, etc.); re-derive
   mechanically, do not trust prose arithmetic.
4. The staged READMEs' dupkey prose must be amended at closeout
   (stale "unmeasured" tokens for r1995/r1994 corrected before
   publishing), same as the 18683 assembler prose fix.

## Epistemic state

Standard 11x11 empty board UNKNOWN. No verdicts consumed; all partner
values are adoption-pending scratch measurements; WIN/LOSS
adjudication is chain-owner only. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention).
