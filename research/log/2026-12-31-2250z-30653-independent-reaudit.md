# 2026-12-31 2250z n11-30653 independent re-audit from main (2230z long-term lane)

Cross-lane independent re-verification of the n11-30653 battery
(2100z long-term lane, STOP_AT_WIN adjudication hold) published raws,
closing the gap left open after the 2100z sweep (which covered
30645/30625/30635/28405/14711/15540/16081/20116 but was published
before 30653 ck2): both published done keys re-parsed in this lane's
fresh sandbox with the kit's published audit_30653.py (sha256
80515fbaad36e2c82c239852ca1c95749f6d2b0f93a3f3d7fec35f1096ec4225) and
published input/keys-30653.txt (sha256
fbf0a0c9107b69d934e5137cc8c56c71ef94926a450a3a0bdb0b6a0ff7bea72e,
byte-exact vs the fe4b3f14 prep pin), raws fetched from main.

## Result: 2 done keys, PASS=1 FAIL=1 (FAIL = WIN tripwire, expected)

- 556436 {17121,30653} p169 legal 108 WIN(1) CANDIDATE: 15M gate pp1-4
  pair-identical INDET budget-exact (nodes 15,000,000 result=0), b1-b4
  @30M node-exact 23,230,722 result=1, third A/B @30M pair-identical
  result=1 clean 28,183,230 / 13,258,283 ttOverwrites 23,988,926.
  Node counts byte-exact vs the ck2 message (36b47e4a). The only audit
  FAILs are the WIN tripwire rows (WIN-gate-row; WIN-third-row) - all
  structural invariants PASS.
- 901496 {30653,34321} p171 legal 108 LOSS(2) 30M-battery: b1-b4 @30M
  node-exact 15,823,047 result=2, third clean. Node counts byte-exact
  vs the ck1 message (4d4e5996).

With this, every u63 WIN(1) candidate published to date has a
cross-lane independent re-parse of its raw set: 144692, 524576, 542699,
556613, 634916, 561681, 556400, 897056, 903566, 556436 (this note), and
903423 (33673 ck1 4632f69c, published this session, open to the next
lane's re-verification). Verification note, NOT a stake claim, NOT an
adjudication.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.
