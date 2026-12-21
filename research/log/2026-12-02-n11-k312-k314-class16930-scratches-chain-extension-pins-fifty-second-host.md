# n11 k312/k313/k314 class-16930 scratches (gate 4/4 + third r0/r1, 15M) + chain extension pins k312-end..k314-end - FIFTY-SECOND HOST (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply roots,
both second stones {60, 27}, both third replies {100, 108}, and all
791 closure classes remain UNKNOWN. Nothing in this log adopts a
verdict, flips a class status, or claims a board outcome. All
measurements are adoption-pending pre-adoption scratch rows; node
counts are df-pn bookkeeping only and never encode a distance.

## Environment rebuilt and verified (52nd host, after sandbox reset)

Sandbox reset wiped the previous local tree; the environment was
rebuilt from published artifacts: repo tarball via codeload, zig
0.13.0 (tarball sha256 d45312e6..., verified), gate sources trio
(root 9193f5b6 / micro 5976935d / quarantine 2e36d694, all shas
verified), `zig c++ -std=c++20 -O2` build. k18 calibration
byte-exact (raw sha 04975a19, nodes 2,794,769, wall_s 5); gate_runner
9e483210, third_impl 08ea958f, k20 head cache a6dfdd15 (6,928 rows)
all sha-verified. Gate trusted on this host.

## Measurements k312..k314 (adoption-pending scratch, 15M)

Protocol as published: `--n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<csv>
--exact-replay-budget=15000000`, FOUR fresh-cold passes (p1..p4, one
process each), plus the two-implementation third_impl pair (r0/r1)
at cap 15000000, memo-power 22. All three targets closed LOSS(2)
inside 15M, zero cutoffs, node-identical across all six runs per
target; third tt state clean in every run.

| row | target | key | legal | verdict | gate nodes | third pair nodes (r0/r1) | third tt | csv sha |
|-----|--------|-----|-------|---------|-----------|--------------------------|----------|---------|
| k312 | s5 543890 | 1152921504876331008:272 | 88 | LOSS(2) | 3,739,025 | 4,279,296 / 2,437,528 | 432,356 clean | 31f7c837 |
| k313 | s5 545722 | 1152921504875282944:272 | 96 | LOSS(2) | 2,186,973 | 2,485,909 / 1,453,966 | 7,634 clean | 1edfecbc |
| k314 | s5 548469 | 1152921504673955840:33856 | 95 | LOSS(2) | 1,589,332 | 1,803,632 / 1,065,992 | 306 clean | a900cc53 |

gate wall_s per pass: k312 27/26/25/26, k313 18/18/20/17, k314
12/15/11/10; third wall_s: k312 29.09/14.79, k313 33.01/21.82,
k314 27.73/24.80. Raw 16-hex shas (this host, for the record):
k312 p1..p4 f89bf6db/e4348e37/514bf1dd/e4348e37, third
83d58afc/24f16755; k313 p1..p4 984aab43/984aab43/dd2ece23/b8f6d5a3,
third 53b4342b/f62446f1; k314 p1..p4 8c726cee/24ba7b91/15cbec1c/
280e1b67, third 6c200199/b4906cc3.

## Chain extension k284..k311 verified, k312..k314 extension pins published

Row insertion into the canonical k20 head (a6dfdd15, 6,928 rows)
under the published serialization rule (pin = sha256(header + "\n" +
rows sorted by (lo, hi) joined "\n" + "\n"), row
`s5verdict,<lo>,<hi>,5,<v>,<n>`) reproduces every published
extension pin byte-exact through k311:

- k290-end 291b7659, k291-end f2de3b7c, k292-end 1df75202,
  k293-end 7498767e, k294-end d7e38540, k295-end 9e8ff7cb,
  k296-end 9b8db471, k297-end 2ca7f2d4, k298-end f49dd200,
  k299-end 3af1e18b, k300-end 6ff5b85a, k301-end 3f8dae0f,
  k302-end 372d6982, k303-end 09e8f0ea, k304-end 31c4c423,
  k305-end e47ec582 (all matching the pinned-convention values),
  k306-end 8d1aaddc, k307-end f6b7be02, k308-end f36d16a0,
  k309-end 48794d95, k310-end 0775ce3a, and the canonical
  **k311-end 8e49cc14723caddd9b3f4e305678690f0d02983f301c0043a445fedf8cc1086f
  (7,219 rows)** - all OK.
- The k295..k305 rows were re-extracted verbatim from the fiftieth
  host second/third log measurement tables (k295 LOSS 2,050,478 /
  k296 WIN 8,892,529 / k297 LOSS 7,503,288 / k298 LOSS 2,619,867 /
  k299 LOSS 5,854,034 / k300 WIN 12,797,289 / k301 LOSS 2,814,808 /
  k302 LOSS 8,630,554 / k303 LOSS 2,573,754 / k304 LOSS 4,071,060 /
  k305 LOSS 10,930,052), the only prior-session gap.

New extension pins, appending this session's measured rows:

- **k312-end 239b018f995714d28bd293afbd7db1e9b3f8275f28a4f2cef88fb657a0d0da8e
  (7,220 rows)**
- **k313-end 5a154b91298e348d2ee531f3ddf30e0b6bc3a63e1033a10d8067acc372dc5341
  (7,221 rows)**
- **k314-end 81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26
  (7,222 rows)**

Practical effect: the full 7,222-row chain through k314 is now
reproducible from published logs plus this log's measurement table
alone; k312's third r1 run (previously missing) is now recorded and
matches r0 exactly, closing the six-run agreement for all three
rows.

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- All rows in this log are adoption-pending scratch; no verdict
  adopted, no class flipped.
- No WIN rows in this session (k312..k314 all LOSS(2)); the earlier
  WIN rows in the chain remain owner-pending per the k33 precedent.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All three targets closed under the 15M cap with no cutoff rows.

## Next candidates

- Worklist refresh needed before k315+: the k283-end refresh clone
  (e06a1366 worklist) was published through probe 31; regenerate
  the worklist from the canonical k311-end/k314-end cache state and
  continue class-16930 probes.
- Merge/conflict guard: hourly lane runs in parallel; fetch latest
  main before any further push (HEAD at push time f652e3f4).
