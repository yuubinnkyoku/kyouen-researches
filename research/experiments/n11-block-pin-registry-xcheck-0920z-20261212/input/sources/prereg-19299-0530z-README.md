# n11 19299 prereg groundwork (0530z): staged-lane dup structure independently re-derived, r1973 stale-README correction, three backward value pins registered, r6810==r6701 pending the in-flight 18683 lane

Groundwork for the FUTURE class-19299 prereg kit (lane
`_n11-181st-class19299-lane`, staged 2026-12-08, NOT STARTED, closeout
queue rank 2 after class 18683 in the official post-drain census
0415z/069cc6a8). Authored 2026-12-12 ~05:2xZ by the 05:0xZ long-term
lane session while the class-18683 lane (relaunched 05:11Z, claim
addendum 9ea474ef) runs. No lane was launched here; this kit only
pre-registers machine-verified facts so the launching session can
complete the prereg obligations kit faster and with values already
grounded in primary raws.

## What this kit establishes (all machine-derived, deterministic)

`scripts/analyze_19299_dups.py` (stdlib only, exit 0, OK=5 BAD=0,
output/dup-analysis-19299.txt) re-derives from the pinned probe
worklist (sha256 202992f5434aeeaa..., byte-identical to every lane
copy):

- Segment: rows 6782..6839, 58 rows, all serving_class 19299, 58
  distinct keys, intra-segment duplicates 0. Boundary: r6781 class
  18958 (no lane), r6840 class 20417 (staged-unstarted 182nd lane).
- Backward cross-class duplicate partners: 4.
- Forward cross-class partners: 3 (r6832==r8232 class 20418,
  r6837==r6936 class 20423, r6838==r6876 class 20417), all
  unmeasured, r1717 mechanism, no current pins.

## Key correction: r6791==r1973 is NO LONGER "unmeasured"

The staged 19299 lane README (written 2026-12-08 ~11:30Z) lists
"r6791 = r1973 (class 16686): UNMEASURED, no current obligation".
That claim is STALE: the 208th class-16686 lane (run 2026-12-11)
later measured r1973 with a FULL battery. This kit re-reads the
PRIMARY raws (not prose) and registers the node-exact pin:

- r1973 gate 15M result=2 @4,408,264 (`r1973.done`)
- r1973 third pair result=2 @5,058,506 @15M pair-identical
  (`r1973.third.done`, third.A `third,1973,...,2,5058506,...`)

So the 19299 lane carries FOUR backward pin obligations at launch
time (three value-registered here, one pending):

| id | pairing | pin status |
|----|---------|-----------|
| OB-a | r6791==r1973 (16686) | VALUE-REGISTERED here (NEW; 208th lane raws) |
| OB-b | r6793==r862 (16901) | value pin already in the staged README, re-verified from primary raws here: gate 2 @3,531,578 / third 2 @4,022,698 pair-identical |
| OB-c | r6810==r6701 (18683) | PENDING: r6701 is queue position 36 of the in-flight class-18683 lane; the 18683 completion kit must register this pin with the measured value (r1717 precedent), and the 19299 prereg kit then carries it |
| OB-d | r6822==r894 (19749) | value pin already in the staged README, re-verified from primary raws here: gate 2 @3,240,501 / third 2 @3,679,363 pair-identical |

## Operational note for the 19299 launching session

1. Before launch, author the full prereg obligations kit (0450z
   18683 pattern): obligations CSV with the FOUR backward pins
   (OB-c value comes from the 18683 lane output r6701.done /
   r6701.third.done), forward pairings registered without values,
   census expectations pre-registered against the post-18683 census
   baseline (the 11th census edition), and a deterministic verifier
   run twice byte-identical.
2. The staged README's dupkey prose must be amended at closeout the
   same way the 18683 assembler prose was (stale "unmeasured"
   tokens corrected before publishing).
3. Census expectations arithmetic (to pre-register after the 11th
   edition lands): full58 scenario adds 58 raw rows; r6793/r6822
   move ledger-only -> raw (ledger-only drops by 2); new keys = 54
   (4 of the 58 keys are already key-measured via partners
   r1973/r862/r6701/r894 once the 18683 lane lands); all four
   backward groups close node-exactly (+4 closed). These numbers
   must be re-derived mechanically against the actual 11th-edition
   baseline before registration; do not trust this prose alone.

## Epistemic state

Standard 11x11 empty board UNKNOWN. No verdicts consumed; all partner
values are adoption-pending scratch measurements; WIN/LOSS
adjudication is chain-owner only. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention).
