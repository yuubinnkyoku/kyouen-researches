X2 external mutations (scratch copies of the published script; published kit untouched):
  MUT-A  CHOP_NUM 239 -> 238 (deficit shrink 0.0049): NOT killed (rc=0, allPass).
         Consistent with the kit's published sensitivity band d in (0.637, 2.468):
         238/204 = 1.1667 stays inside the band, so threshold stays 71. Benign,
         documented, not a defect.
  MUT-A2 CHOP_NUM 239 -> 550 (deficit 2.696 > band cap 2.468): KILLED rc=1
         (CHK-THRESH-CHOP got 70, CHK-KP5-TABLE KP5(67) 67!=68,
          CHK-CENSUS-STRUCT chop budget violated n=3).
  MUT-B  drop primitive vector (1,1) from enumeration: KILLED rc=1, 5 checks
         (threshold 69, KP5(67)=67, tightEq 505 != 790, ...).
  MUT-C  KP5(68) spot expectation 68 -> 69: KILLED rc=1 (CHK-KP5-TABLE).
  MUT-D  census corner set uses n instead of s=n-1: KILLED rc=1
         (CHK-CENSUS-STRUCT chop budget violated n=3 m=4 corners=1).
  MUT-E  sqrtLo24 first return +1 (floor off-by-one): KILLED rc=1, 4 checks
         (witness perim n=3, S_lo(182) window excludes published value,
          4-corner circle perim != 4(n-1), ...).
  MUT-F  primVecs sorted descending: KILLED rc=1, 7 checks
         (threshold 3, sort machine-check i=8, KP5(67)=4, ...).
  Total: 6 killed / 1 benign-within-sensitivity-band (documented).
