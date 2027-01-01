# n11-31764 battery completion audit (1500z, 2027-01-01) - independent re-parse of the published 63/63 state

Independent third-party-style CONSISTENCY audit of the PUBLISHED main state
of the n11-31764 battery at the post-ck38 completion state (b68a4917,
14:46:27Z, 63/63 done). Works ONLY from the three main-published merged
artifacts + the published CSV + the pinned keys file - the per-key raw
files are reconstructed locally by splitting the published merged raws
on the kid field (the merge is a pure priority-ordered concatenation, so
the split is exact iff the rebuild reproduces the merged files, which it
does byte-exactly). No battery-local measurement state is used, no engine
is run, no runner is launched.

## Inputs (all fetched fresh from main @ b68a4917)

- output/raw/raw-gate-passes.txt: 101,536 B / 280 gate rows (full-length
  fetch, no 64KB reader truncation; byte count == ck38 push size).
- output/raw/raw-third.txt: 20,831 B / 140 third rows.
- output/costchild-verdict-31764.csv: 5,796 B on main (CRLF), 64 lines.
- input/keys-31764.txt: sha256 61fc85978e14a82255ea1e936562a6fd7ccb5034
  1ad4b4b7b6843a19fe5f647e (== claim.md pin), 63 keys.
- Battery scripts audit_31764.py / build_verdict_31764.py /
  merge_raw_31764.sh as published on main (kit scripts dir).

## Results (output/ logs in this kit)

1. Split->merge_raw full rebuild reproduces the published merged raws
   byte-exactly (cmp clean, both files). 280 gate / 140 third rows.
2. audit_31764.py on the reconstructed per-key state:
   done-keys=63 PASS=63 FAIL=0, REMAINING 0 keys, exit 0
   (output/audit-complete-1500z.log). Every done key: >=4 gate rows at
   the resolving cap, 4/4 fresh-cold node-exact, third A/B
   pair-identical (excluding wall_s), legal derived == expected on every
   row, 0 WIN rows below 60M, escalation records well-formed
   (774395/916578/926803/600093 third-escalation @30M; 925556 deep-trap
   60M c-tier + A60/B60).
3. build_verdict_31764.py rebuild from the published raws reproduces the
   published CSV content exactly (LF-normalized compare clean;
   output/csv-rebuild.log rows: 63, gate==third mismatches or pair
   mismatches: 0). CRLF disclosure: the repo CSV is CRLF (csv.writer
   default), the fetch bridge's local write normalized it to LF; the
   compare is content-exact after LF normalization and the ck38 push
   itself preserved CRLF byte-exactly (published blob sha
   0b9008742044b5811691148257fc281193173e56 == measurement-host local
   file blob sha, verified at ck38 fetch-back).
4. CSV cross-checks (output/csv-crosscheck.log, ALL PASS): 63 rows,
   63 distinct kids == the 63-key battery keyset, legal column == keys
   file for all 63, gate verdict == third verdict on all 63 rows,
   third_pair identical on all 63 rows.
5. Final tally from the published CSV: 57 LOSS(2) @15M + 5 LOSS(2)
   @30M (495348/527608/887283/918433/179642) + 1 WIN(1) @60M
   (925556, adjudication-pending). No stop-first-win marker exists on
   the battery (no WIN below 60M).

## Epistemic state

- This is a consistency audit of published evidence, NOT an
  adjudication. The 925556 WIN(1) @60M row remains a chain-owner
  adjudication candidate; verdicts are NOT consumed; all rows are
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Measurement provenance: the 58 pre-ck38 keys were measured by the
  0030z-1245z lanes (r1-r11 runners, with a growing third-party xcheck
  cover published by the 0605z-1330z xcheck lanes); the 5 ck38 keys (461959/378429/66382/284510/
  179642) were measured by the 1400z takeover3 lane (r12 drive,
  stake f218e804). Third-party xcheck of the 5 new keys remains open
  for a future lane.
