# Addendum (1250z session, ~13:30Z): 10237 lane resume-1 + 1155z kits xcheck kit

## class-10237 lane resume-1 (claim 56da28b5, claim-before-launch)

The last unclaimed stalled lane. 1305z had claimed 8247 (374474d6) and 8816
(55ffdee5); 10237 (17/56 rows done + r3077 gate-only) remained orphaned since
the ~11:50Z shared-container deaths. Claim 56da28b5 pushed, then the
unchanged resume-safe driver `lane10237.sh` launched 13:20:42Z (deadline
14:35:40Z), 5 pins re-verified before launch (host_bin 36542394...,
third_impl.js 08ea958f..., k18cal.gate.ok, queue 56, inputs; binary
readable+executable this turn).

Progress at addendum time (~13:27Z): r3077 third pair node-identical @15M
result=2 nodes=3,091,569 (gate 2 @2,728,920, cross-impl agree, ratio 1.133);
r3078/r3079/r3080 completed 15M gate 4/4 node-exact + third pairs
node-identical, .third.done markers (result=2 each: r3078 gate 5,554,764 /
third 6,409,728; r3079 3,259,604 / 3,734,354; r3080 6,875,687 / 7,884,522);
r3081 in flight. 21/56 rows now fully done. Lane continues toward the
deadline; any remainder is resume-safe for the next session.

## 1155z kits xcheck kit published (1367bce8, fetch-back 14/14)

`research/experiments/n11-1155z-kits-xcheck-1250z-20261216/` — third-party
rerun of all three 1155z kit verifiers on a fresh fetch from main:

- indefesc: MANIFEST 43/43, INDEFESC1155Z_OK 71/0 3x, rerun outputs sha256
  4c84a6bc... byte-equal to the publisher's own reported hash (and identical
  across the ~13:00Z environment reset: pre-reset and post-reset reruns both
  md5 e52ccc8f...).
- x5current: MANIFEST 7/7, X5CURRENT1240Z_OK 28/0 3x, rerun outputs sha256
  c773665a... byte-equal to the publisher's own reported hash. 0930z
  baseline walk fetched from the 0910z r26286 kit and hash-matched its pin
  (59f37e45...).
- midflight audit: MANIFEST 6/6, AUDITLANES1155Z_OK 422/0 3x against the
  still-frozen lanes — first external rerun of kit d8928a18.

Claim order re-confirmed: 5919d76d (11:59:42Z) < measurement 12:00:30Z.

## Epistemic state

Verdicts NOT consumed; rows adoption-pending scratch; result=1/2 is per-row
engine result, not a board verdict. 11x11 empty board UNKNOWN.
