# 2026-12-31 2230z n11-30688 independent re-audit from main (2230z long-term lane)

Cross-lane independent re-verification of the n11-30688 battery
(2100z long-term lane, r1) published raws, in the spirit of the 2100z
lane's sweep (0cb369c9 / 91ce7ff5 / 593e4283 / 8152e51b): all 6 published
done keys re-parsed in this lane's fresh sandbox with the kit's
published audit_30688.py (sha256
5db6185d0a4bf213b93787a87ba58d1fdbe931bdc0ef6a0c54330a361ba72059) and
published input/keys-30688.txt (sha256
d358bbe34cfaf54587623bb84e6859bc2b8410590b4d760de7f14d1a1d221a47),
raws fetched from main (24 per-key files: done/gate/third/legal for
904096, 904475, 887074, 562517, 903502, 904996).

## Result: 6/6 PASS, output byte-identical to the kit's own audit-ck4 log

    PASS 904096 capres=15000000 res15=2 result=2 nodes=4811761
    PASS 904475 capres=15000000 res15=2 result=2 nodes=4970092
    PASS 887074 capres=15000000 res15=2 result=2 nodes=4796405
    PASS 562517 capres=30000000 res15=0 result=2 nodes=18252330
    PASS 903502 capres=15000000 res15=2 result=2 nodes=13560748
    PASS 904996 capres=15000000 res15=2 result=2 nodes=9121104
    AUDIT done-keys=6 PASS=6 FAIL=0

- All 6 keys LOSS(2): 5 standard clean @15M + 1 30M-battery (562517,
  b1-b4 @30M node-exact) + 1 third-escalation pattern accepted by the
  audit (903502, A30/B30 @30M pair-identical result=2 = gate result).
- Node counts byte-exact vs the published ck1-ck4 messages (9c0942ae /
  a220a3b4 / c632debf / 82c7e8b7) and byte-identical full output vs the
  kit's own audit-ck4-2240z.log (including the REMAINING 57 list).
- REMAINING 57 confirms the r1 in-flight 904999/905001 are unpublished
  as of 22:44Z (no done markers on main for them).

With this, the 30688 battery's full published raw set has a cross-lane
re-parse (the 2100z lane's sweep covered 30645/30625/30635/28405/14711/
15540/16081/20116; 30688 was staked after that sweep). Verification
note, NOT a stake claim, NOT an adjudication.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.
