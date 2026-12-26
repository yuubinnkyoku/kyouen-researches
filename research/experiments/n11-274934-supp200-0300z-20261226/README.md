# n11-274934 supp200 (0300z, 2026-12-26)

200M third supplement for key 274934 (class-7626 costchild),
the first cross-battery INDET-at-30M key to survive the 60M
third lane (addendum-37). Run by the 0300z long-term-lane
session. No battery ownership touched: 7626 is CLOSED
(STOP_AT_WIN terminal 47/62, 1940z session); this is an
append-only supplement to one published key's raw transcript.

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing here changes that.
- **Verdicts are NOT consumed.** This is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.

## Prior history (published raws, blob-sha1 verified)

- key 1152921504606847008:17196908544, legal 106.
- gate pp1-4 @15M INDET node-exact 15,000,000; 30M battery
  b1-b4 INDET node-exact 30,000,000; third A/B/A30/B30 @30M
  all INDET runlimit:cap 30,000,001 ttOv 25,805,688.
- supp60 (addendum-37): A60/B60 @60M pair-identical INDET
  runlimit:cap 60,000,001 inner 29,155,412 ttOv 55,805,686.
- Engine pin: third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (same engine as every u62/u59-band kit; re-bridged from the
  14767 kit after the 04:02Z env reset wiped the first attempt
  launched 03:48Z, undetermined at wipe time).

## Method

- Exact third_run invocation with cap raised to 200,000,000
  (60M-escalation precedent; protocol-cap exceedance disclosed):
  `node third_impl.js --lo=1152921504606847008 --hi=17196908544
  --stones=5 --legal=106 --row=274934 --cap=200000000
  --memo-power=22` piped through `sed "s/^/274934,200000000,A200,/"`
  (and B200), A200/B200 in parallel on 2 cores (setsid nohup),
  sharing the host with the 14767 takeover runner r3 (maxpar 2).
- Wall: A200 1263.71s / B200 1260.80s (04:09-04:30:17Z).

## Result

- **A200/B200 @200M pair-identical LOSS(2) CLEAN RESOLUTION**:
  both rows result=2, nodes 89,673,482 (well under the 200M
  cap), inner 42,985,314, ttOverwrites 85,479,178, quads
  95,670, memoPower 22, status clean (NOT runlimit).
- 274934 **falls at 200M**: the first cross-battery
  INDET-at-30M key to survive 60M is resolved LOSS(2) at
  89.67M nodes. Of the 6 INDET-at-30M keys, 3 are now
  resolved by third supplements (369389/368339 @60M,
  274934 @200M); the remaining 3 (388543, 323428, 207215)
  all belong to active batteries.

## Disposition

- The two rows are appended to
  research/experiments/n11-7626-battery-0510z-20261223/output/raw/third-274934.txt
  (append-only; 369389 supp60 / 274934 supp60 precedents).
- Audit ledger flag updated: indet30,supp60-third-INDET-60000001
  -> +supp200-third-LOSS-89673482 (addendum-40). The record's
  battery measurement (res=0 INDET-at-30M) is unchanged; the
  200M resolution lives in the flag and this README.
- 11x11 UNKNOWN. Verdicts not consumed.
