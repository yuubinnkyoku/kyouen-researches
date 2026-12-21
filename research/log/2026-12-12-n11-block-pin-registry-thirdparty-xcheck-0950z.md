# 2026-12-12 n11 block pin registry third-party xcheck (0950z)

Session: 2026-12-12 ~09:43-10:0xZ, repo-side long-term lane (scheduled
task; user's computer unreachable). Container profile: **repo-only**
(no lane dirs, no fleet binary, no knowledge mount beyond the personal
knowledge base). HEAD at start `78521a10` (09:41:08Z).

Context observed at start: the 0920z session (same lineage as 0910z)
had just published the block pin registry xcheck kit
(`57d84419`/`a1f940f7`/`ef14fb00`/`f723740c`, plus the `8a4ab125`
[3/4 fix] restoring a dropped char in the claim-0850z source copy's
third_impl.js sha256, caught by its own fetch-back). The 20417 / 20423
lanes are in flight (relaunch 2 after the ~09:09Z container reset;
0920z laneside xcheck `56cd2375` discharged r6849==r842 and
r6907==r835 mid-flight, 8 PENDING). 19299 completion kit and the 11th
census edition: still owner-pending. No lane dirs in this container, so
the highest-value non-duplicate work was the third-party verification
of the freshly published 0920z registry kit.

## Deliverable: `n11-block-pin-registry-thirdparty-xcheck-0950z-20261212/`

57-file kit (self-contained: the whole 52-file 0920z kit is
transported under `input/kit0920z/`, all 51 of its MANIFEST entries
rehash OK), plus an independently authored verifier
(`scripts/verify_registry_xcheck_0950z.py`, segment/window extraction,
not the published per-source regexes).

Result: **XCHECK0950Z_OK=156 XCHECK0950Z_BAD=0, exit 0, two runs
byte-identical** (`output/run1.txt` == `output/run2.txt`,
sha256 `1523cf8e...`).

Axes:

- **X1** kit0920z copy integrity: 51/51 MANIFEST rehash OK (the CRLF
  `registry.csv` needed explicit line-ending restoration after the
  transport; the rehash caught it, same known write_file normalization
  lesson as before).
- **X2** published-verifier rerun: `build_pin_registry.py` run twice
  from the copy; transcripts byte-identical to the published run1/run2;
  registry.csv rewrite byte-identical; exit 0; final line
  `REGISTRY0920Z_OK=98 REGISTRY0920Z_BAD=0`.
- **X3** independent raw extraction (7 value-pin rows): own field-split
  parsers; gate .done == pp1 replay, third A==B, third.done == third.A
  all OK; own T1 table.
- **X4** independent gather extraction (r1964/r860/r888): all 4 pp
  replays per row agree on (result,nodes,budget,key,legal); third A==B;
  obligations CSV OB1/OB2/OB3 expectations == gather values.
- **X5** T1 (10 rows) vs published registry.csv: field-by-field exact,
  tier=raw.
- **X6** independent prose extraction (9 sources): every mention equals
  T1 (raw-grounded) or the registry value (prose rows); multi-source
  rows unique. Coverage: all 9 prose rows + 8/10 raw rows (r1964/r860
  are gather-only, covered by X4; NOTEd).
- **X7** independent pair extraction: exactly 22 unordered pairs, no
  row in two pairs, set == the published transcript pair list.
- **X8** provenance: 46/46 kit0920z input git blob SHAs == origin pins
  on main at HEAD `78521a10` (recorded in
  `input/origin-blob-shas-0950z.txt`); re-confirms the 0920z kit's
  46/46 claim at a later HEAD and the `8a4ab125` fix (claim-0850z copy
  == repo log file again).

## Authoring disclosure (verifier self-caught defects, fixed pre-publication)

1. obligations CSV partner column misread (partner_class f[5] used
   before partner_row f[4]): surfaced as 3 X4 BADs + 5 X7 false pairs
   (e.g. (r6701,r19299) instead of (r6701,r6810)).
2. bullet-segment windows did not stop at paragraph/table boundaries:
   a prereg-19299 bullet's window bled into the OB table and
   misattributed r862's values to r1973 (2 X6 BADs).

Both were parser defects of this xcheck verifier, not data conflicts.
The failed drafts were not published. Same failure mode the 0920z
session disclosed for its own first draft; re-confirms the lesson:
parse defects surface as BADs, fix them, never suppress them.

## Meaning for the lane program

- The block's consolidated pin registry (19 rows / 22 pairs) is now
  verified by two independent implementations. Future lane outputs
  (20417/20423 closeouts, the mutual r6896==r6951 discharge, 20418
  staging) can be checked against
  `n11-block-pin-registry-xcheck-0920z-20261212/output/registry.csv`
  mechanically.
- The r6715 erratum axis (4b4f780c) is re-confirmed from raws: gate
  `2 9845678 15000000` / third `2 11644822 15000000 pair-identical`.
- Remaining reproduction obligations unchanged: 20417/20423 side
  r1994/r1995/r912/r914 + mutual r6896==r6951 (lanes in flight);
  20418 side r8248/r8252/r8232 (lane not staged).

## Epistemic status

- **11x11 empty board: UNKNOWN.** Nothing here is a verdict; r860's
  WIN(1) is a pinned class-row df-pn ledger value, not the empty-board
  result and not a distance.
- Verdicts NOT consumed; WIN/LOSS adjudication is the chain owner's
  exclusive call. Nodes are df-pn ledger counts.
- check.py / build.py not executed (no repo checkout; standing
  disclosure).
- User's computer unreachable (scheduled task execution).

## Next candidates

1. 20417 / 20423 lane completion -> closeout third-party verification
   against the registry CSV (r1994/r1995/r912/r914, mutual
   r6896==r6951); the 0920z laneside kit's 8 PENDING rows.
2. 19299 completion kit / 11th census edition (owner publication
   pending) -> third-party verification incl. full-58 census
   expectation match.
3. 20418 lane staging (rank 12) -> r6715/r6832 pin reproduction from
   the registry + the unmeasured r8248/r8252.

## Addendum (fetch-back verification completed, 0950z session)

The fetch-back check reported in the [3/3] transcript as 58/59 is now
resolved: the correct result is 59/59 OK.

- The single reported mismatch (kit README.md, "published blob
  bec7d0f2" vs local 1d4ad136) was a SHA misextraction in my own
  check script, not a real content difference.
- Direct re-fetch of the published README.md from main (HEAD
  cb196be1) gives content byte-identical to the local kit file
  (cmp: IDENTICAL, 5758 bytes, LF), git blob SHA
  1d4ad136e32757086fd8221d76c5550bc01b863c.
- Control for line-ending preservation in get_file_contents: the
  known-CRLF file 0920z kit output/registry.csv fetches with \r\n
  intact, so the byte-identity claim above is not masked by any
  fetch-side normalization.
- Conclusion: all 59 published files of the 0950z third-party xcheck
  kit match their local counterparts byte-for-byte. No correction to
  the kit itself is needed; only this log addendum records the
  corrected fetch-back tally.
