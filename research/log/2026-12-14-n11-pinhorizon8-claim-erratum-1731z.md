# n11 pin-horizon batch 8 claim ERRATUM (1731z session, 2026-12-14, ~17:57Z)

## Error

The batch 8 claim (d7019977,
`research/log/2026-12-14-n11-pinhorizon8-side-claim-1731z.md`) states
that r54221's duplicate-key group
(1157425104234217474:269484032) is 4-member (r66, r960, r962,
r54221) and that r960 is a measured second context. This is WRONG.

## Correct group structure (exact string grep, this session)

`grep ',1157425104234217474,269484032,' probe-worklist.csv` returns
exactly two rows:

- r962 (s5 754617, legal 101, class 23482, measured, the map's
  pinned partner)
- r54221 (s5 754617, legal 101, class 23965, this batch's target)

**The group is exactly-2-member.** r66 (lo ...473, legal 80, class
23964) and r960 (lo ...473, legal 80, class 23482) carry a DIFFERENT
key (1157425104234217473:269484032) and form their own separate
2-member group (r960 measured, r66 unmeasured -- a distinct future
pin obligation, not part of batch 8).

## Root cause (lesson, machine-level)

The 4-member reading came from an `awk -v L=<19-digit> '$3==L'`
derivation. awk compares numerically when both sides look numeric,
and 1157425104234217473 / 1157425104234217474 (19 digits, > 2^53)
collapse to the same IEEE double, so rows with key ...473 falsely
matched L=...474. **Integer keys beyond 2^53 must be compared as
strings (grep / python str dict), never with awk numeric field
comparison.** This is the same class of discipline the repo already
records ("string-compared, python string-keyed dict derivation");
the awk shortcut violated it. All other five batch-8 groups were
re-verified with exact string grep this session: each returns
exactly 2 rows (partner + target), keys and legal values identical
to the claim table.

## Impact on the measurement (none)

The batch 8 measurement is unaffected: r54221's expected ledger is
pinned against r962 (the map's partner), whose raws were re-read
directly from `_n11-154th-class23482-lane/output/` (gate
`101,0,15000000,2,2796857`, third
`5,101,101,2,3222232,1781333,...,ttOverwrites=65621,...`), and
r54221's own worklist line (re-read: `54221,754617,
1157425104234217474,269484032,101,23965,...`) matches r962's
lo/hi/legal exactly. The driver's in-driver partner comparison and
all six measure_row pins are correct as published. The kit verifier
will enforce exactly-2-member for all six groups including r54221.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication
chain-owner-only.
