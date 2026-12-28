# n11 u63 dual-partner coverage sweep (1650z, 2026-12-28): per-key measurement status of all 345 new63<->carried dual-service keys against the partner batteries

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Read-only planning computation over
  already-published raws. No verdict is asserted or consumed; WIN/LOSS
  adjudication, inheritance/adoption of any measurement into a future
  new63-band battery, and class-closure decisions are the chain owner's
  exclusive right. Every verdict quoted here is adoption-pending scratch
  from the partner battery's own published raws.
- No measurements were run (no engine execution this session). check.py /
  build.py not run (no repo checkout; n11-lane convention). PC unreachable
  (scheduled task).
- All files in this kit use LF line endings.

## Why this kit exists

The 1530z third-party xcheck kit
(n11-u63-citation-xcheck-1515z-thirdparty-xcheck-1530z-20261228) published
the dual-partner battery-status table (345 new63<->carried dual-service
keys / 110 partner classes) with a class-level status column and
explicitly deferred the per-key coverage sweep to a future session. This
kit is that sweep: for each of the 345 dual keys, whether the carried
side's battery already measured that key, and with what verdict. The
value: any partner-measured dual key is a candidate inherited measurement
for the future new63-class battery (one 15M/30M measurement saved per
key, if the chain owner adopts inheritance), and any partner-WIN dual
key would make the new class citation-closable.

## Method

- Input: the published dual-partner table (345 rows; fetched copy
  byte-identical to kit output/dual-partner-status-u63.csv, which was
  fetch-back verified 13/13 byte-exact at 15:5xZ).
- Partner battery kit resolution: the 35 partner classes with a
  battery-era kit (21 closed-post-A8-inventory + 7 closed-in-window +
  2 in-flight + 4 unresolved + 1 stale) were resolved to their exact kit
  paths from their closure/stake commits (get_commit on each closure
  sha; kit path taken from the commit's changed files). The 4
  citation-closable-skipped-u62 classes have no battery (skipped by
  design), and the 71 pre-window classes have no battery-era kit.
- Coverage: each kit's output/raw listing was enumerated; a dual key is
  "measured-at-partner" iff a done-{kid}.txt exists in the partner kit.
  Verdicts for all 25 measured keys were read from the done files
  themselves (KEY_DONE ... res15=N), with INDET escalations resolved
  against the partner closure commit messages (c3c4032f, f3f99523,
  b329ab7e).
- Worklist check: the 15 pending keys of the in-flight (29762, 34070)
  and stale (14846) batteries were checked against input/keys-{class}.txt
  (62-key worklists): all 15 are IN-WORKLIST (they are expected to be
  measured when those batteries progress).
- Ledger check: the 2026-12-18 public verdict ledger refresh
  (n11-public-verdict-ledger-refresh-1015z-20261218, 3,224 rows / 3,015
  unique keys) contains **0 of the 345 dual keys** (re-verified this
  session against the published CSV), so no dual key had a published
  pre-battery-era measurement either.

## Result (output/dual-partner-coverage-sweep-u63.csv, 345 rows)

| sweep_status | keys |
|---|---|
| measured-at-partner | 25 |
| pending-in-worklist (in-flight battery: 29762, 34070) | 10 |
| pending-in-worklist (stale battery: 14846) | 5 |
| not-measured (battery closed) | 67 |
| not-measured (unresolved/stalled battery) | 3 |
| no-battery (u62 citation skip: 29201/30158/30613/31765) | 12 |
| no-battery-kit-found (pre-window; 0/345 in the 12-18 ledger) | 223 |

The 25 measured keys split by partner verdict:

- **21 LOSS-resolved** (20 LOSS(2)@15M + 1 LOSS(2)@30M battery
  (436472, INDET@15M escalated; 12741 closure c3c4032f)). These cover
  **18 distinct new63 classes** with at least one inheritable LOSS
  measurement: 6526, 9399, 9486, 10897, 12124 (2 keys), 12166, 12243,
  14593, 14672 (2 keys), 14711 (2 keys), 14783, 23768, 23769, 30635,
  33006, 33877, 33880, 34598.
- **1 WIN**: 954144 (serves 33879) - this is the already-published 33779
  STOP_AT_WIN witness; 33879 is one of the 7 citation-closable classes.
  No NEW citation-closable candidate is created by this sweep.
- **3 INDET unresolved**: 323428 (serves 9399; 12741 battery-exhausted
  terminal INDET@30M), 274934 (serves 14593; 7626 closure: 1 INDET@30M),
  369389 (serves 14593; 10502 closure: documented Addendum-1 case,
  flagged).

Notable: **6526 (viable_rank 212, the next unclaimed fail-close queue
item) has one inheritable LOSS measurement** (223864 via the 9609
FULL-LOSS battery) - a future 6526@63 battery would start from 62
unmeasured keys instead of 63 if the chain owner adopts inheritance.

The 10 in-flight pending keys are dual keys of 29762/34070 serving
{17121, 30653, 34321, 34919, 34942} on both sides (each of these five
new63 classes has TWO in-flight dual partners, so either battery
measuring its key covers the class).

## Integrity checks (output/audit-log.txt)

A1 row count: 345 rows, key set identical to the published dual-partner
table. A2 every measured row cites a done-{kid}.txt path inside the
named partner kit. A3 ledger overlap 0/345 (3,015 unique ledger keys).
A4 15/15 pending keys IN-WORKLIST in their batteries' 62-key worklists.
A5 status partition sums to 345. A6 the 25 verdict strings match the
done files / closure messages quoted.

## Layout

- `output/dual-partner-coverage-sweep-u63.csv` - 345 rows: kid, key,
  new63_class, partner_class, partner_battery_status, partner_kit,
  sweep_status, partner_verdict.
- `output/audit-log.txt` - the checks above.
- `MANIFEST-sha256` - file hashes at publish time (self-line
  true-empty-hash convention).

Limitations: coverage is against the partner battery kits as published
at sweep time (2026-12-28 ~16:50Z); in-flight batteries (29762, 34070)
and the stale battery (14846) may measure more keys later. For the 67
battery-closed unmeasured keys, whether the key was in that battery's
62-key worklist was not separately established (the battery is closed
either way, so the key is not covered by it). Valid only under the SAME
frozen r6 sources as the 1530z xcheck kit; if the chain owner adopts new
sources, all bands must be re-derived before use.

11x11 empty board UNKNOWN.
