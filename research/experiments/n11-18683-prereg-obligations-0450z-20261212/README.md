# n11-18683 prereg obligations kit (0450z, 2026-12-12) — pre-launch value registration for the class-18683 lane

Third-party (repo-side long-term lane session) pre-registration of the
SEVEN dup obligations of the class-18683 lane
(`_n11-180th-class18683-lane`, probe worklist rows r6666-r6723, 58 rows,
FULL CLASS), authored and machine-verified BEFORE launch. The lane was
staged 2026-12-08 (~10:06Z session) and has never been started
(output/ empty, 0 files — machine-confirmed by the verifier's S6).
Launch happens strictly AFTER this registration is published on main.

## Why this kit exists

The 0415z post-drain coverage census (commit 069cc6a8) made this session
the official post-drain census session and named class 18683 the
closeout-queue head (58 rows, 2 ledger-covered measured rows, 55
remaining keys). The staged 180th lane README (2026-12-08) carried pin
obligations for r6677==r860 and r6706==r888 but correctly listed r6675
as "UNMEASURED, no current obligation" — at staging time its partner
r1964 (class 16686) had no raw. The 208th class-16686 lane has since
measured r1964 (full battery), so the r6675 obligation NOW exists. Per
the staged README's own instruction ("if r1964 ... get measured
elsewhere first, add the corresponding pin obligations ... before
publishing"), this kit consolidates and VALUE-REGISTERS all obligations
before the lane's first measurement exists.

## Obligations (input/obligations-18683.csv, 7/7)

Backward (partner measured; the lane's fresh measurement must
reproduce verdict AND node count exactly, gate done AND third done):

- **OB1** r6675 == r1964 (class 16686, 208th lane): gate
  `2 4808485 15000000`, third `2 5578960 15000000 pair-identical`
  (LOSS(2)). NEW value registration in this kit.
- **OB2** r6677 == r860 (class 16901, 153rd lane): gate
  `1 5041501 15000000`, third `1 5829819 15000000 pair-identical`
  (WIN(1)). Same values as the staged-lane README pin (2026-12-08);
  r6677 is ledger-covered (verdict-inherited WIN via gate-16901) and
  the lane re-measures it fresh, discharging the pin node-exactly.
- **OB3** r6706 == r888 (class 19749, 153rd lane): gate
  `2 4569398 15000000`, third `2 5261541 15000000 pair-identical`
  (LOSS(2)). Same values as the staged-lane README pin; r6706 is
  ledger-covered (verdict-inherited LOSS via gate-19749).

Forward (partner unmeasured at registration; NO values registered —
whichever side is measured first creates the obligation for the other,
r1717 precedent, 213th kit):

- **FW1** r6701 == r6810 (class 19299, staged-unlaunched 181st lane)
- **FW2** r6715 == r8225 (class 20418, no staged lane yet)
- **FW3** r6717 == r6927 (class 20423, staged-unlaunched 183rd lane)
- **FW4** r6723 == r6869 (class 20417, staged-unlaunched 182nd lane)

## Evidence and verification

- `input/partners-gather-18683.txt` — byte-exact gather of the 3
  partner raw sets (24 files: pp1-4.out, .done, third.A, third.B,
  third.done per partner), sha256
  5fb3225543abcbea2e4356bf1e8310186964698dbcd063afdbc65ecf6731de15;
  per-file sha256 pins in `input/partners-sha256-pins.txt`.
- `input/worklist-extract-18683.txt` — 65 worklist rows (58 class rows
  + 7 partner rows), sha256 fd1eacc6..., extracted deterministically
  from the pinned probe-worklist.csv (202992f5..., byte-identical to
  every prior lane copy).
- `scripts/verify_18683_obligations.py` — deterministic stdlib verifier,
  run twice, byte-identical, exit 0: **25 OK / 0 BAD / 0 NOTES**
  (output/run1.log, output/run2.log, output/determinism.txt).
  S1 gather integrity; S2 partner batteries (gate 4/4 node-exact,
  third A/B pair-identical, key- and legal-exact); S3 worklist
  cross-checks (58 contiguous class rows, 58 distinct keys, 0
  intra-class dups, all 7 pairings key/class/legal-consistent);
  S4 no premature forward values; S5 census-expectations arithmetic;
  S6 optional mount checks (staged README pin transcription, facts
  file 58/58, worklist pin, output/ EMPTY pre-launch state).

## Census expectations (input/census-expectations-18683.csv)

Pre-registered for the FIRST post-18683-lane coverage census, from the
0415z baseline (gate 2418 / third 2285 / ledger-only 674 / rows 3092 /
keys 2882 / secured 55/55 / closed 64):

- **full58** (staged 58-row queue on the fresh lane dir — the driver
  skips only rows with done markers in its OWN output, so the two
  ledger-covered rows are re-measured): gate 2476 / third 2343 /
  ledger-only 672 / rows 3148 / keys 2937 / secured 56/56 /
  closed 67 (+3: all three backward groups close node-exactly).
- **reduced56** (a successor rebuilds the queue without the two
  ledger-covered rows): gate 2474 / third 2341 / ledger-only 674 /
  rows 3148 / keys 2937 / secured 56/56 / closed 65 (+1: only the
  r1964/r6675 group closes).

Both scenarios: new keys 55 = 58 rows − 3 backward-dup rows; class
18683 becomes row-secured 58/58 and key-secured 58/58 (row-secured
counts the raw+ledger union). A PARTIAL lane (deadline stop / env
reset) matches neither scenario and must be reported as partial.

## Epistemic state

Standard 11x11 empty board UNKNOWN. No verdict is consumed; all rows
are adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn ledger counts, not distances. check.py/build.py
not run (no repo checkout in sandbox; n11-lane convention).
