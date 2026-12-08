# 2026-12-08 n11 hi=0-key measurement-cost analysis (1030Z census snapshot, 10:37Z session)

Session: 2026-12-08 ~10:37Z long-term-lane session. Motivation: the
newly staged class-8583 lane carries 30 of 58 rows with hi=0 keys
(the first substantial hi=0 population in a staged block lane; 5535
had 25, 1016 has 28). Question: do hi=0 keys (worklist hi column = 0)
cost more to measure, and should budget policy treat them specially?

## Method (fully reproducible from the published 1030Z census kit)

Parse the published raw-done-snapshot (5 parts, pins verified in the
re-parse log 93dc479e), dedup (row, kind) keeping the best cap, join
with the pinned probe-worklist hi column. n = 1,433 deduped raw gate
records (219 hi=0 / 1,214 hi>0), 1,221 same-cap resolved gate+third
pairs. All numbers are df-pn bookkeeping node counts; verdicts are
NOT consumed; every row stays adoption-pending scratch.

## Results

1. **Gate cost: hi=0 is slightly CHEAPER, not dearer.**
   - hi=0 (n=219): mean 6.61M, median 5.01M, p90 14.10M, max 40.84M
   - hi>0 (n=1,214): mean 7.69M, median 5.67M, p90 16.53M, max 38.10M
2. **30M escalation rate: hi=0 8.7% (19/219) vs hi>0 11.5%
   (140/1,214)** — hi=0 rows are LESS likely to need escalation.
3. **Within-class LOSS-only means (classes with >=5 of each kind):
   ratios hi0/hi1 = 1.53 (5535), 0.72 (10968), 1.03 (11490), 0.88
   (12857), 0.92 (13758), 0.76 (14103)** — mixed signs, mean ~0.97;
   no systematic hi=0 penalty. (5535's 1.53 is the lone >1 outlier
   and is the smallest-n class of the six.)
4. **third/gate node ratio (same-cap resolved pairs): hi=0 1.158
   (n=140) vs hi>0 1.159 (n=1,081)** — the known ~1.15 constant
   (156th-session analysis) extends to hi=0 unchanged, so third-cap
   escalation prediction works identically for hi=0 rows.
5. **WIN-rate observation (measurement records only, verdicts NOT
   consumed): aggregate WIN(1) rate is 9.1% (20/219) for hi=0 vs
   27.7% (336/1,214) for hi>0, but this is class-confounded: hi=0
   rows cluster in specific classes, and within-class comparisons are
   mixed with small n (12857: 5% vs 24%; 13758: 3% vs 12%; 14103:
   19% vs 24%; 11490: 8% vs 6%; 5535: 12% vs 20%; 10968: 0% vs 0%).
   No within-class hi->WIN claim is made here; adjudication is the
   chain owner's.

## Budget-policy conclusion

**No hi-based budget adjustment is warranted.** The 15M-first
protocol with 30M escalation stays justified for hi=0-heavy lanes
(8583's 30/58, 5535's precedent); if anything, expected hi=0 cost is
mildly below average (escalation 8.7% vs 11.5%). This joins the
156th-session finding that legal-count does not predict escalation
either: neither of the two cheap worklist features (legal, hi) is a
useful budget predictor, so per-row uniform budgeting remains the
right default and cost differences must be treated as
class/position-specific.

## Epistemic state

Standard 11x11 empty board UNKNOWN; all closure classes UNKNOWN.
Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention).
