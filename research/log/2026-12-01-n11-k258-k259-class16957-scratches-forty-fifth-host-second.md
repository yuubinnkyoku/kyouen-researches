# n11 k258/k259 class-16957 scratches (1 LOSS + 1 WIN) + chain pins k258-end/k259-end - FORTY-FIFTH HOST, second same-session log (2026-12-01)

Second log of the forty-fifth host (same environment as the first
log: chain rebuild k21..k252, k253..k257 measurements and the k254-end
refresh are published there). This log covers the next two k254-end
worklist heads, k258 and k259. Non-commit pre-adoption scratch rows on
the what-if chain. NOTHING here adopts a row, consumes a verdict, or
claims a board outcome.

**Standard 11x11 empty board: UNKNOWN.** All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}:
UNKNOWN. Every closure class: UNKNOWN.

Protocol per row: true legal derived with third_impl.js `--legal=-1`
(matched the worklist advisory on every row), 15M standard budget, 4
fresh-cold gate passes, node fields identical on all four; third_impl
pair (`--cap=15000000 --memo-power=22`), pair node-identical, clean.
Two independent implementations agree on every result. All rows
owner-pending, NOT adopted.

- **k258 = s5 537973 `1153202979583688704:264` legal 78**: input csv
  4d496463. **LOSS(2), gate nodes 190,606 = 1.3%** (4/4 node-exact,
  wall 0 s on all four). third_impl pair both LOSS(2) 220,774 /
  ttHits 114,570 / ttOverwrites 0, clean. Second LOSS of the
  class-16957 series (after k249); the series tally is now 18 WIN vs
  2 LOSS scratch rows, still all unadjudicated, no class-level claim.
- **k259 = s5 539885 `1152925902653489152:264` legal 86**: input csv
  35e56aac. **WIN(1), gate nodes 9,472,155 = 63.1%** (4/4 node-exact,
  wall 17/18/19 s). third_impl pair both WIN(1) 11,079,304 /
  ttHits 6,010,868 / ttOverwrites 6,885,000, clean.

Virtual chain-end pins (owner-pending, nothing adopted):

- k258-end 0726dae0bcd5be207465d452808cf1ad908ef343149f57e11301be10344f4dad
  (7,166 rows, virtual WIN 313 / LOSS 6,853)
- k259-end 25c46001c3c7a331bb0cff4ef39d74937b7fc66060bf190f78bcfc8899b91d62
  (7,167 rows, virtual WIN 314 / LOSS 6,853)

Next worklist heads (k254-end refresh worklist, k260+): k260 = s5
541944 `1152921506754461696:264` legal 88, k261 = s5 545698
`1152921504606978560:264` legal 90 (all class 16957). k255..k259
above are the first five heads of this same worklist, measured across
this session's two logs. A k259-end refresh has not been run yet
(next session candidate; the k259 WIN flip is conditional on the
owner's adjudication).

## Reminder

All scratch rows are pre-adoption measurements on the what-if chain.
WIN and LOSS here are experimental df-pn results pending the owner's
adjudication; nothing consumes a verdict and no board outcome is
claimed. The 11x11 empty board remains UNKNOWN; the 18-vs-2
class-16957 WIN/LOSS scratch tally is not a class verdict and not a
board verdict.
