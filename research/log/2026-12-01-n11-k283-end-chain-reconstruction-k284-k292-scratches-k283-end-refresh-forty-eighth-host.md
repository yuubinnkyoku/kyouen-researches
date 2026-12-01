# n11 k283-end chain reconstruction from published logs + k284..k292 scratches + k283-end refresh - FORTY-EIGXTH HOST (2026-12-01)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply roots,
both second stones {60, 27}, both third replies {100, 108}, and all
791 closure classes remain UNKNOWN. Nothing in this log adopts a
verdict, flips a class status, or claims a board outcome. All
measurements are adoption-pending pre-adoption scratch rows; the
WIN rows of this session stay owner-pending (k33 precedent, WIN-stop
rule).

## Full-chain reconstruction from published logs alone (byte-exact)

This host rebuilt the entire current canonical n11 chain k20 head
`a6dfdd15...` (6,928 rows, sha-verified) + k21..k283 increments
(263 rows) from the published lane logs ONLY (all 220 published
n11 lane logs fetched via the git tree API; no unpublished local
state used). Serialization rule: pin = sha256(header + "\n" +
sorted rows joined "\n" + "\n"), sort key (len(lo), lo, len(hi), hi),
row `s5verdict,<lo>,<hi>,5,<v>,<n>`.

- The previously-unidentified 16 rows (k53, k62, k76..k80, k85..k89,
  k131..k134) were located verbatim in the sixteenth/eighteenth/
  twenty-fifth/twenty-seventh/thirty-fourth-host logs, including the
  corrected k85/k86 gate nodes (8,976,982 / 16,685,872; the 27th-host
  k85/k86 log rows, NOT the k81/k82 nodes) and the k131..k134
  class-13342 frontier rows.
- Pin lattice reproduced byte-exactly: k21..k42 (SCEN chain
  30db3ff3..6b598d4b), k50 4b8af76b, k52..k64, and a CONTINUOUS run
  k70..k283 ending at the canonical **k283-end pin
  8f558d2e5e155f4a8335c2c5ed490ca6fd037fcea8867d77dcb5d3040183fd31
  (7,191 rows)** - byte-identical to the forty-sixth-host publication.
  Rows k43..k49, k51, k69 fall inside verified pin intervals and are
  confirmed retroactively by the lattice.
- Practical effect: the full 7,191-row chain cache is now
  independently reproducible from published artifacts by any host,
  with no reliance on the original host's local state.

## Gate build and calibration (this host)

zig 0.13.0 (tarball sha256 d45312e6..., verified), gate sources trio
at commit 154f3b7a fetched from raw.githubusercontent (main's
cpp/solvers differ; trio shas verified: root 9193f5b6..., micro
5976935d..., quarantine 2e36d694...), built with
`zig c++ -std=c++20 -O2`. k18 calibration (input csv sha 40a6aa78,
regenerated machine-typed `target,0,5,1152921504606848033,268435456,88,0,0,0,0,0`):
15M replay byte-exact with the published precedent - raw sha
**04975a19**, nodes 2,794,769, wall_s 5. Gate trusted on this host.

## Measurements k284..k292 (adoption-pending scratch, 15M)

Protocol as published: `--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=15000000`, FOUR
fresh-cold passes (one process per pass), plus a two-implementation
third_impl.js (08ea958f) pair at cap 15000000, memo-power 22.

| row | target | key | legal | verdict | gate nodes | third pair nodes | third tt | csv sha |
|-----|--------|-----|-------|---------|-----------|------------------|---------|----------|
| k284 | s5 561369 | 1152921504606994432:264 | 85 | WIN(1) | 7,883,431 | 9,202,129 | 5,007,842 | d8ca4417 |
| k285 | s5 561384 | 1152921504606986240:264 | 88 | WIN(1) | 8,604,542 | 10,163,516 | 5,969,213 | 63b6605c |
| k286 | s5 561412 | 1152921504640532480:264 | 87 | WIN(1) | 6,525,077 | 7,580,729 | 3,387,097 | 21485f47 |
| k287 | s5 561426 | 1152921504623755264:264 | 82 | WIN(1) | 2,256,678 | 2,570,960 | 11,671 | 11011f28 |
| k288 | s5 561457 | 1152921573326454784:264 | 78 | WIN(1) | 1,911,740 | 2,190,294 | 3,130 | 3442fb01 |
| k289 | s5 561493 | 1152921504606879744:68719478848 | 90 | WIN(1) | 3,642,273 | 4,228,200 | 416,506 | 7b6c4226 |
| k290 | s5 91793 | 10376293541730058240:272 | 93 | LOSS(2) | 4,631,275 | 5,334,954 | 1,210,510 | 6de64273 |
| k291 | s5 185003 | 1153484454828703744:272 | 85 | WIN(1) | 10,770,254 | 12,593,747 | 8,399,443 | 8f6d209c |
| k292 | s5 203419 | 3458764514088976384:272 | 81 | WIN(1) | 7,489,274 | 8,626,319 | 4,432,062 | 6fc23f7b |

All 4/4 gate node-exact (wall_s straddles disclosed: k284 17/16,
k285 18/17, k286 13/12, k287 4 all, k288 3 all, k289 7 all, k290 9
all, k291 22 all, k292 15 all); all third pairs node-identical,
legal == legal clean, verdict-level agreement gate/third on all
nine rows. GATE-PASS lines:
`85,15000000,1,7883431`, `88,15000000,1,8604542`,
`87,15000000,1,6525077`, `82,15000000,1,2256678`,
`78,15000000,1,1911740`, `90,15000000,1,3642273`,
`93,15000000,2,4631275`, `85,15000000,1,10770254`,
`81,15000000,1,7489274`.

k284..k289 are the six whole class-16957 worklist head rows of the
k283-end refresh below (probe_order 1..6). All six measured WIN on
this host: the hypothetical class-16957 membership block is
EXHAUSTED-in-scratch (owner-pending; mirrors the k87 class-5343
precedent). k290..k292 are the first three class-16930 (rank-2)
worklist rows.

## Chain-end pins (this host, from the reconstructed k283-end chain)

- k284-end 5c29b57384d6bc870cbeafb888c38435c9f6080e5d3e1a4f07f4f8e0ea2e55b0 (7,192 rows)
- k285-end 1b91becaad283f8a112ab7dfd7c23cbb43e594169c981bca51a15bfdd30b5d70 (7,193)
- k286-end b589ff9f8570ebd48b6761f1a6037ddbee3005b6dde82adcda0b93b517651b93 (7,194)
- k287-end 921404b3b260f00f66318d1a70fe4de6ff5892b4f389193b877ef6fd2aad6785 (7,195)
- k288-end 698a245fdb8e22972e9310951681b4b8d1e1a3c651a484465e7b9879ff7067c9 (7,196)
- k289-end d03fcccb80bb6a66f3608470c117fabd28f335152073c813ff3dfeffddd8c0cd (7,197)
- k290-end 291b7659aaaf4057d2943ef576afcc31f11002092326f18a248a233286abc28f (7,198)
- k291-end f2de3b7c810ca0f189c5538d5b910ec4e9db95e2fb53abf82d32e428c27f4b4a (7,199)
- k292-end 1df75202b18b21b8f62c0cc4b5c44541156dc749bda01a9f37e1a10c46a1f55c (7,200)

## k283-end refresh (read-only planning; two runs byte-identical)

Byte-clone of the published k22 415110 refresh script (f306885e)
with exactly the three regions changed (docstring, CACHE path,
expected cache sha = the reconstructed k283-end pin 8f558d2e...).
All five planning inputs fetched and sha-verified (graph 54f9c364,
update8 b658290a, board 954d3a10, policy 78655e94, quarantine
81d23160). Run twice: all four outputs byte-identical
(closure-classes.csv 66d252b6, per-root-coverage.csv 35dcfc4a,
probe-worklist.csv e06a1366, refresh-summary.json acdc0939).

- census: class_status_counts.unknown = **34,061** (k275-end was
  34,081; the k276..k283 WIN block measures the win-excluded
  mechanism, not a claim).
- class 16957: rank-1, unknown_now **6** (was 14 at k275-end),
  worklist head probe_order 1..6 = k284..k289 above.
- class 16930: rank-2, unknown_now 51; worklist rows 7.. = s5 91793
  `10376293541730058240:272` legal 93 (k290), s5 185003
  `1153484454828703744:272` legal 85 (k291), s5 203419
  `3458764514088976384:272` legal 81 (k292), s5 305820
  `5764607523302670336:272` legal 88 (next), s5 382876
  `1152921504875347968:272` legal 83, ...
- worklist_total 63,906.

## Class-16957 scratch tally (artifact ordering, no class claim)

Cumulative class-16957 scratch tally on measured-order artifacts
(all 15M unless noted): 42 WIN vs 7 LOSS (k276..k289 block all WIN).
This is a measurement-order tally only; class status stays UNKNOWN
and owner-pending.

## Next candidates (pre-validated legal)

k293 = s5 305820 `5764607523302670336:272` legal 88, k294 = s5
382876 `1152921504875347968:272` legal 83, then further class-16930
worklist rows.

## Reproducibility and status

- Parallel-lane check before push: HEAD db26974c (fast-lane K1513
  and K1511 cleanup only; no n11 conflicts, no K-number collisions
  with this log; the n11 lane does not use K numbers).
- 11x11 empty board and all roots/classes: UNKNOWN. No verdict
  consumed, no row adopted, no class flipped. WIN-stop for
  k284..k289/k291/k292 and the whole k42..k89 block stays with the
  chain owner. Nodes and wall_s are bookkeeping, never verdicts.
