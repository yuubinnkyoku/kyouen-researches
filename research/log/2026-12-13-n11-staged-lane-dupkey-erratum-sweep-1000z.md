# 2026-12-13 n11 staged-lane assembler dupkey-prose erratum sweep (1000z session)

Session: 2026-12-13 ~10:45Z repo-side long-term-lane session (1000z).
While fixing the 20418 lane's assembler docstring (see the interim
session log), the same template-leftover erratum was found in SEVEN
other PREPARED-NOT-STARTED staged lanes. All seven were fixed in
place (knowledge-mount lane kits) before any launch; no launched or
completed lane is affected.

## The erratum

The 4137-template assembler docstring line

    Duplicate keys: intra-segment 0; cross vs rows 1..2220 = 0 ...
    both reporting zero duplicates.

was carried verbatim into later staged lanes by ordered string
replacement, even for segments that DO have cross-segment duplicate
keys. Functional code was never affected (the assembler's dupkey
cross-check line references the staging logs; node-exactness,
two-impl agreement, and pin logic read the raws, not the docstring),
but the docstring contradicted each lane's own staging log and
README, and a completion kit quoting it would publish wrong dupkey
prose.

## Lanes fixed (all PREPARED, NOT STARTED at fix time)

Corrected prose per lane (all partner raws re-verified this session
from the lane output dirs AND the 0830z census ledger + raw-done
snapshot — both sources checked; independent python string-keyed
re-derivation over the full 63,758-row worklist):

- 175th-class4725 (rows 2332-2387): backward 1 — r2377 = r363
  (class 5830), cache-sourced WIN(1) via r544end.cache, NO battery
  raws: first-battery corroboration rule. Forward 1 (r2380 = r7038,
  class 5842, unmeasured).
- 184th-class8816 (rows 2612-2667): backward 1 — r2653 = r128
  (class 8811), cache-sourced LOSS(2), first-battery rule (matches
  the lane README). Forward 2 (r2651 = r5494, r2667 = r12397).
- 185th-class14102 (rows 3284-3339): backward 1 — r3338 = r634
  (class 14103), GATE-ONLY battery LOSS(2) 4/4 @7,230,832 (15M,
  143rd-gate-lane; key 1190357676509364256:0 verified identical):
  gate node-exact pin; the fresh third pair is the FIRST third
  measurement of this key. Forward 1 (r3293 = r26286, class 12301).
- 221st-class6239 (rows 2444-2499): backward 1 — r2464 = r1430
  (class 5160), WIN(1) gate @3,826,299 + third @4,445,847
  pair-identical (167th lane, raws re-verified): node-exact pin.
  Forward 2 (r2468 = r3627; r2499 = r2560 MUTUAL staged pair).
- 222nd-class8247 (rows 2556-2611): backward 2 — r2558 = r1415
  (class 5160), WIN(1) gate @4,318,696 + third @5,010,375
  pair-identical: node-exact pin; r2560 = r2499 (MUTUAL staged).
  Forward 1 (r2580 = r3646).
- 223rd-class10237 (rows 3060-3115): backward 1 — r3087 = r1515
  (class 14743), LOSS(2) gate @6,064,545 + third @6,931,559
  pair-identical (169th lane, raws re-verified): node-exact pin.
  Forward 6 (r3064 = r11063, r3065 = r12981, r3067 = r17433,
  r3073 = r4772, r3093 = r63237, r3101 = r18018).
- 226th-class7948 (rows 4535-4591): backward 1 — r4535 = r246
  (class 1518), cache-sourced LOSS(2), first-battery rule (matches
  the 0900z staging log). Forward 8 (r4538 = r6063 = r24825,
  r4540 = r10987, r4546 = r6440 = r24961, r4559 = r13668,
  r4580 = r14149, r4588 = r18575).

Each fixed docstring carries an ERRATUM marker attributing the
correction to this session. All seven assemblers py_compile PASS
after the fix. The 224th-class7791 lane (staged 0900z) already had
correct prose and was not touched; the 227th-class20418 and the two
lanes staged this session (228th-11566, 229th-8522) were written
with correct prose from the start (20418's own leftover was fixed
earlier this session, see the interim log).

## Lesson

Ordered-string-replacement template adaptation copies docstrings
verbatim; every adapted lane must re-derive its dupkey prose from
its own segment (and check BOTH the census ledger AND the raw-done
snapshot for partner measured status — the ledger alone misses
lane-battery measurements, as found in the 8522 staging).

## Epistemic state

11x11 empty board remains UNKNOWN. No verdicts consumed; no
functional code changed; all affected lanes remain PREPARED, NOT
STARTED; nodes are df-pn ledger counts, not distances.
