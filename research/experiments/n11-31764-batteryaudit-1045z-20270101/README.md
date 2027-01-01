# n11-31764 battery main-state audit (1045z, 2027-01-01) - independent third-party consistency audit of the published 52-key state

Independent third-party (cross-lane) CONSISTENCY audit of the
PUBLISHED main state of the n11-31764 battery at the post-ck34
state (c8c199b6, 10:55:25Z, 52/63 done). Works ONLY from the three
main-published merged artifacts - no battery-local state, no
re-measurement, no battery kit contact, no runner launch:

- input/raw-gate-passes.txt (233 replay rows)
- input/raw-third.txt (118 third rows)
- input/costchild-verdict-31764.csv (52 verdict rows)

Complements the per-key remeasure xchecks (which prove individual
keys' rows reproduce node-for-node in fresh-cold processes; 13
distinct keys xchecked as of this session) by checking the published
artifacts are internally consistent AS A SET.

## Checks (scripts/battery_audit_main_1045z.py, fail-closed, stdlib)

- A1 every CSV kid has gate rows and third rows in the merged raws
  (main-side re-verification that the ck31 merged-file truncation
  repair held: no published key is missing from the merged raws)
- A2 per key: the gate deciding tier at the CSV cap is exactly 4
  rows, 4/4 node-exact equal to the CSV nodes, result equal to the
  CSV verdict, key and legal equal to the CSV row
- A3 per key: upstream gate rows (below the deciding cap) are clean
  INDET cap-hits (result=0, nodes==cap, 4 per cap)
- A4 per key: the third deciding tier at the CSV third_cap is a
  pair-identical (ex tag, wall_s) result equal to the CSV
  third_verdict with expansion equal to the CSV third_nodes, status
  clean; upstream third rows are INDET runlimit:cap
- A5 cross-impl agreement: gate verdict == third verdict on every
  key; third_pair == identical on every key
- A6 WIN census: exactly one WIN(1), and it is 925556; all other
  51 keys LOSS(2); CSV has exactly 52 unique kids
- A7 extra-kid classification: merged-raw kids with no CSV row are
  classified as IN-FLIGHT partial rows (reported as FINDING) unless
  they carry a COMPLETE deciding tier, which would FAIL (an
  unpublished finished key is a real gap)

## Result - ALL CHECKS PASS (exit 0), one FINDING

- 52 keys: 51 LOSS(2) + 1 WIN(1) (925556 @60M). Gate==third
  agreement on every key. All deciding tiers 4/4 node-exact
  (gate) / pair-identical (third). All upstream tiers clean INDET
  cap-hits. No missing keys in the merged raws (ck31 repair held).
- FINDING (disclosure-level, not a data error): the merged
  raw-gate-passes.txt contains IN-FLIGHT partial rows for 2 kids
  with no CSV row and no per-key file on main: 872738 (pp1-pp2,
  10,457,729 nodes each, key 1152939096792892416:134250496) and
  818474 (pp1-pp3, 4,305,776 nodes each, key
  1152956688978936832:134250496) - runner r10's in-progress keys at
  the ck34 merge time. The rows are well-formed deterministic
  measurements, but the merged file is therefore NOT a pure
  concatenation of the per-key files published on main (the
  invariant established by the ck31 repair), and it cannot be
  rebuilt byte-exact from main's per-key files alone. Options for
  the battery-driving lane: merge only done keys, or publish the
  in-flight per-key raws alongside, or document the merge
  semantics. No action taken by this lane (non-competing
  discipline; the CSV and per-key raws are unaffected).

Tamper tests 4/4 fail-closed (delete a deciding gate row / CSV
verdict 2->1 / third expansion +1 / fake complete kid); inputs
restored byte-identical; clean re-run ALL PASS.

## Epistemic state

11x11 empty board UNKNOWN. This audit is an independent-verification
statement about the internal consistency of the published battery
artifacts. It is NOT a verdict, does NOT consume verdicts, and does
NOT adjudicate anything. All rows remain adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.
