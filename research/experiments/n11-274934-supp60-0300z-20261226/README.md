# n11-274934 supp60 (0300z, 2026-12-26)

60M third supplement for key 274934 (class-7626 costchild), the only
INDET-at-30M key from a closed battery with no 60M data at the
addendum-36 cutoff. Run by the 0300z long-term-lane session as a
60M-lane measurement (the knowledge-base 60M/200M lane candidate
list). No battery ownership touched: 7626 is CLOSED (STOP_AT_WIN
terminal 47/62, 1940z session); this is an append-only supplement
to one published key's raw transcript.

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing here changes that.
- **Verdicts are NOT consumed.** This is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone.
- 274934 remains **INDET** - this supplement does NOT resolve it.

## Key and prior history (published raws, blob-sha1 verified)

- key 1152921504606847008:17196908544, legal 106 (keys-7626.txt row 10).
- gate pp1-4 @15M INDET node-exact 15,000,000; 30M battery b1-b4
  INDET node-exact 30,000,000; third A/B/A30/B30 @30M all INDET
  runlimit:cap 30,000,001 ttOv 25,805,688 (done capres=30000000
  res15=0 07:07:46Z, 0510z session).
- Engine pins verified before the run: third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (same engine as every u62/u59-band kit).

## Method

- Exact third_run invocation from measure_one_7626.sh with cap
  raised to 60,000,000 (the 3502-session 60M-escalation precedent;
  protocol-cap exceedance disclosed here):
  `node third_impl.js --lo=1152921504606847008 --hi=17196908544
  --stones=5 --legal=106 --row=274934 --cap=60000000 --memo-power=22`
  piped through `sed "s/^/274934,60000000,A60,/"` (and B60),
  A60 and B60 in parallel on 2 cores (setsid nohup, detached).
- Wall: A60 410.08s / B60 406.42s (03:11-03:17:55Z).

## Result

- **A60/B60 @60M pair-identical INDET runlimit:cap** - both rows
  60,000,001 nodes, inner 29,155,412, ttOverwrites 55,805,686,
  quads 95,670, memoPower 22, key/lo/hi/legal identical to the
  published 30M rows.
- 274934 is the **first cross-battery INDET-at-30M key to survive
  the 60M third lane** (369389 and 368339 both resolved LOSS(2) at
  60M: 54,943,827 / 42,922,436). It stays INDET and becomes a
  **200M lane candidate**.
- No gate b60 was run (nothing to confirm while third is INDET).

## Disposition

- The two rows are appended to
  research/experiments/n11-7626-battery-0510z-20261223/output/raw/third-274934.txt
  (append-only, 369389 supp60 precedent).
- Audit ledger flag updated: indet30 -> indet30,supp60-third-INDET-60000001
  (addendum-37). Totals unchanged (still INDET-at-30M class, 6 keys).
- 11x11 UNKNOWN. Verdicts not consumed.
