# n11-29762 closure third-party xcheck (1855z)

Independent scratch re-verification of the published class-29762
STOP_AT_WIN terminal closure (19/62; ck1 f5a20a84 + ck2 a350afcb
+ ck3 2fb8ceb5, 1700z lane, 2026-12-28).

## Method

- xcheck_29762_closure.py: written from scratch for this xcheck
  (no kit script reused). Checks X1-X9: done-marker count/parse,
  per-key battery structure (pp4, b4 iff res15==0, resolving-cap
  node-exact + result uniformity, legal vs keys file), third
  A/B pair-identity with the A30/B30 escalation and the supp
  A60/B60 60M path, third-final == gate concordance,
  stop-first-win names 496101 with resfin=1, costchild CSV
  consistency (19 rows, verdicts/nodes vs raws, all pairs
  identical), k18cal END pins (2,794,769 / 3,206,199 /
  1,825,665 / ttOverwrites 66,792), 496101 dual service
  (keys-14846.txt intersection), LOSS-only invariant on the
  other 18 done keys.
- Parsed state basis: the local kit raws verified git-blob-sha1-
  exact against main at the ck1/ck2 fetch-backs (see
  fetch-listing-sha1.json for the full parsed-file manifest).
- keys-14846.txt fetched from the published 14846 kit for the
  dual-service check.

## Result

- XCHECK done-keys=19 FAIL=0 - ALL PASS (xcheck-output.log).
- The 496101 WIN(1) is two-impl concordant (gate b1-b4 @30M
  node-exact 25,564,878 4/4 + supp third A60/B60 @60M
  pair-identical result=1 nodes 15,239,233); 887629 LOSS(2)
  full battery; 17 prior LOSS(2) @15M.
- This xcheck does NOT adjudicate WIN/LOSS: 496101 is
  adoption-pending scratch; adjudication is the chain owner's
  exclusive right. 11x11 empty board UNKNOWN; verdicts NOT
  consumed.
