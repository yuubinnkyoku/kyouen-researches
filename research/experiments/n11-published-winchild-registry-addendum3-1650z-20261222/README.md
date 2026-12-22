# n11 published-winchild registry addendum-3 (1650z, 2026-12-22): 16246 +
# 14568 + 17004 closure verdict CSVs and 16831 in-flight raws incorporated
# (8 new rows), in-flight sweep re-verified

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone. WIN rows here are
  projection inputs under ifadopted_r6, not adjudicated verdicts.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The 1500z addendum-2 ended with: published verdict rows 2,050, WIN rows
88, kits with a published verdict CSV 95. Since then four batteries
published new verdict evidence: the class-16246 closure (1550z session,
STOP_AT_WIN terminal 4/61, verdict CSV 4 rows, 16:19Z), the class-14568
closure (parallel 1550z session, STOP_AT_WIN terminal 2/61, verdict CSV
2 rows), the class-16831 battery (1550z session, in flight, 4 done keys
published as raws at ck1/ck2), and the class-17004 closure (this 1650z
session, STOP_AT_WIN terminal 2/61, verdict CSV 2 rows). This addendum-3
incorporates all of them read-only, zero new engine computation:

1. **16246 closure CSV incorporated into the baseline** (4 rows:
   terminal WIN 547560 + post-stop completions 528105 WIN(1) and 547566
   WIN(1) @30M escalation, plus 546529 LOSS(2) measured pre-stop, per the
   kit's closure section). Dual-service: 547560 serves 16246 + 30409
   (u57), 528105 serves 16246 + 31157 (u60), 546529 serves 16246 +
   31542 (u57, LOSS row); 547566 single-service. 16246 closable by its
   own battery; 30409 and 31157 gain WIN witnesses (adoption-pending).
2. **14568 closure CSV incorporated** (2 rows: WIN 392668, LOSS 474840
   @30M escalation). 392668 is dual-service (11172 + 14568, per the
   14568 closure claim): 14568 is closable by its own battery (like
   8825/6503/12213), and 11172 (own battery closed 0550z with 6 rows incl.
   WIN 221289/273233) gains an additional independent WIN witness. No new
   citation-closable class; 14568 remains projected excluded_now pending
   chain-owner adjudication. 474840 is dual-service (13811 + 14568),
   LOSS(2) two-impl.
3. **17004 closure CSV incorporated** (2 rows: WIN 561903, LOSS 561868
   @30M battery). 561903 serves 17004 + 18134: 17004 is closable by its
   own battery (like 8825/6503/12213) and 18134 (closed 0650z) gains a
   second independent WIN witness. Both adoption-pending.
4. **16831 in-flight raws-derived rows** (4 rows: 559751, 495097,
   533570, 507216, all LOSS(2) two-impl, per the 1450z raws-read
   convention; 507216 third INDET @15M -> A30/B30 @30M LOSS(2)). These
   are pre-measured coverage for future batteries (32892/33072 duals).
5. **In-flight sweep re-verified** (raws listings fetched this session):
   the 14 previously-listed in-flight kits have unchanged done-marker
   counts vs the 1500z sweep and 0 stop-first-win markers. 16831 is in
   flight (4 done keys); 17044 was staked by the 1720z session at 17:27Z
   (in flight, not yet in raws-derived accounting).

## Updated totals (addendum-2 close -> this addendum-3)

- Published verdict rows: 2,050 (addendum-2 close) + 4 (the 16246
  closure CSV, published 16:19Z, incorporated into this addendum's
  baseline) = 2,054 -> **2,062** (+8; 0 duplicates vs baseline,
  machine-checked on kid+kit_class; 2,062 unique kid+kit_class pairs).
- WIN rows: 88 (addendum-2 close) + 3 (16246 closure: 528105, 547560,
  547566) = 91 baseline -> **93** (+392668, +561903; both
  verdict-CSV-backed). All adoption-pending, verdicts NOT consumed.
- Kits with a published verdict CSV: 95 (addendum-2 close) + 1 (16246,
  16:19Z) = 96 baseline -> **98** (+14568, +17004).
- In-flight kits (raws only): 14 old kits unchanged; +16831 (4 done
  keys) and +17044 (staked 17:27Z) tracked by their own claims.
- u61 citation-closable set: unchanged (26782, 7486, 9435 +
  own-battery closures 8825/6503/12213/14568/16246/17004-projection);
  cross-band: 18134 gains a second independent WIN witness (561903),
  11172 an additional WIN witness (392668), 30409 (u57) and 31157 (u60)
  WIN witnesses via the 16246 closure (547560 / 528105) -- all
  adoption-pending.

## Reproduction

- input/ holds the fetched sources verbatim (byte-exact where pinned):
  the 0900z published-verdict-rows.csv (sha256 dc0be814..., = the
  addendum-2 kit's input pin), the 1450z addendum rows (sha256
  03988159..., = the addendum-2 kit's input pin), the addendum-2 rows
  (sha256 f70db79b..., = the addendum-2 kit's output pin), the 16246
  closure CSV (md5 6578c8b3... raw-CRLF, = the kit's published pin), the
  14568 closure CSV (md5 aac3c29b... raw-CRLF, = the closure claim's
  pin), the 17004 closure CSV (md5 27202be4... raw, = this session's
  ck2 pin), keys-16831.txt (2,281 B, = the published 16831 kit input
  size), and the 8 published 16831 per-key raw files (gate/third x 4
  kids, sizes 1464/1448/1444/1428 and 299/606/292/286 B, = the
  published ck1 raw sizes). The four registry-row CSVs fetched as
  LF-normalized text were reconstructed to the published CRLF originals
  and verified hash-exact against the published pins before inclusion.
- scripts/build_addendum3.py rebuilds all outputs deterministically
  from input/ alone (asserts baseline row counts 1927/66/57/4, LOSS
  two-impl gate==third with pair-identical third, legal==expected, and
  0 duplicates vs the union baseline; verified byte-exact across 2 runs
  this session, re-verified after the CRLF reconstruction).

## Session log

research/log/2026-12-22-17004-battery-1650z.md (this session; addendum-3
section in the claim).
Claim: research/claims/2026-12-22-1650z-registry-addendum3-claim.md
