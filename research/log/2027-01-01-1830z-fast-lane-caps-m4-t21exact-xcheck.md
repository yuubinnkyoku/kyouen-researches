# 2027-01-01 1830z fast lane: caps m4 T21-EXACT independent-assembly xcheck

Session start 18:31Z.  Planned deliverable was the T21-EXACT kit;
latest-main re-probe before ANY push (per operating rules) showed
the 1750z fast lane session had ALREADY published T21-EXACT as its
third deliverable (commit 3fff5c72, 18:36:33Z, K8473, kit
caps-m4row-t21exact-20270101, 137,633 checks, md5
1fad2af5d178ac2cd0ef0609c70c75d7).  The 1830z session had built a
COMPLETE, independently assembled T21-EXACT certificate in parallel
(own generator, own assembler, own gate grids: 131,824 checks,
md5 2f9e5ef7d0cc3ec896d18269ca30d225, tamper 10/10 fail-closed,
ALL PASS on the assembled gates).  No duplicate theorem push was
made; instead the parallel kit was converted into the deliverable
the workflow asks for at this stage: an independent verification.

## Work

1. Fetched the published K8473 kit (README, verifier, output json,
   MANIFEST) - MANIFEST sha256 match confirmed
   (0b5ec92e... for the published verifier).
2. xcheck_t21.py: loads BOTH verifiers as modules, 7 fail-closed
   gates.  Two construction bugs in the xcheck itself were caught
   by its own first run (D21_* shift tables exist only for the
   shifts each slice actually uses - enumerate dir() instead of
   assuming all four; PINS (d_21 values) and PEEK22 (d_22 values)
   collide on (a,v) keys and must be checked against the right
   engine entry point).
3. ALL PASS, 20,983 checks: X1-ENGINE 11,400 (diff(t,0,a,v),
   t=2..21, identical), X2-D21GRID 4,140 (a in [22,90) x v in
   [0,60) + {120,200}, identical), X3-BAND 178, X4-ZEROSET 5,120
   (both engines: d_21 = 0 iff v <= (a-22)//21), X5-TABLES 108
   (the independently generated table constants are EXACTLY EQUAL,
   including the identical D21_* name sets; one naming difference
   EXC2121 vs EXC2021, same numbers), X6-PINS 36 (7 exception/
   clean values + 11 k=22 peek pins recomputed by both engines;
   the d_22(28,1) pin is not in the published README but the
   published engine reproduces it), TX-TAMPER 1 (corrupted engine
   detected).
4. Published caps-m4row-t21exact-xcheck-20270101: the second
   certificate (scripts/verify_t21exact.py), the xcheck script,
   both output jsons, MANIFEST, README with an explicit honesty
   note (same-author parallel-assembly class, NOT third-party;
   the n11-* third-party xchecks are stronger).  K8473 evidence
   field updated with the xcheck (same-proposition evidence
   update per AGENTS.md; no new K item for one experiment).

## Results

- T21-EXACT now has TWO independently assembled, ALL-PASS machine
  certificates that agree on every engine grid point, every table
  constant, and every pinned value probed (20,983 checks).  No
  discrepancy of any kind was found.
- The 1830z kit's two template strengthenings (disclosed in its
  docstring) are now on record in the published xcheck kit:
  G6-SMALL identity check extended to v = 0..a+1 (a+2 points,
  complete as a polynomial), and the G4-OUT exponent bound stated
  in the exact form used at the a=63 base step
  (20^(a-21) <= 20^42 * 21^(a-63), equality at a=63).
- k=22 peek pins (finite observation, T22 candidate) are
  double-engine-confirmed, including the extra d_22(28,1) pin.
- Race handling: the planned T21 publication was detected as
  already done on the pre-push re-probe and was NOT duplicated.
  The parallel work was salvaged as an xcheck instead of being
  discarded.

## Notes for the next session

- T22-EXACT remains UNPUBLISHED as of 18:52Z (last caps commit
  3fff5c72 at 18:36:33Z).  The 1750z lane's cadence (T19 18:13,
  T20 18:24, T21 18:36, ~12 min/kit) suggests it may take T22
  next; re-probe immediately before building.  If T22 is taken,
  T23-EXACT becomes buildable the moment T22 lands (B23 needs
  d_21 >= 0 = K8473 published; G23-POS needs W_22 > 0 = TT-POS-T22
  from the T22 kit; forecast a0(22) = floor(ln22/ln(22/21))+1 and
  a0(23) = floor(ln23/ln(23/22))+1, to be machine-confirmed).
- Peek pins for T22 already double-confirmed: a=23 {1,2},
  a=24 {1,2}, a=25 {1}, a=26 {1}, a=27 clean (w(22)=4, fifth
  consecutive four-row band, finite observation).
- The 1830z T21 tables (t21_tables.json) and generator/assembler
  pipeline are reusable as the T22/T23 base; the builder
  verification loop (reproduce the T20 kit's 85 constant tables
  from first principles) passed before any T21 object was
  generated.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
