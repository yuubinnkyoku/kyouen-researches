# claim (1650z): published-winchild registry addendum-3 - 16246 + 14568 + 17004 closure verdict CSVs and 16831 in-flight raws incorporated (8 new rows, 0 dups), WIN 91 -> 93, CSV kits 96 -> 98, zero new computation

- Trigger: the addendum-2's stated re-aggregation condition fired four
  times - the class-16246 battery published its closure verdict CSV
  (STOP_AT_WIN terminal 4/61, first WIN 547560 at 16:06:50Z, closure
  evidence on main by 16:19Z), the class-14568 closure published its
  verdict CSV (STOP_AT_WIN terminal 2/61, WIN 392668, 16:12Z bracket),
  the class-16831 battery published 4 done keys as raws (ck1/ck2), and
  this session's class-17004 closure published its verdict CSV
  (STOP_AT_WIN terminal 2/61, WIN 561903, ck2 0cf4307969).
- This addendum-3 re-aggregates all of them read-only, zero new engine
  computation:
  1. The 16246 closure CSV (4 rows: WIN 547560 terminal, WIN 528105 and
     WIN 547566 post-stop completions, LOSS 546529 pre-stop) is
     incorporated into the baseline (addendum-2 close 2,050 + 4 =
     2,054 rows; WIN 88 + 3 = 91; CSV kits 95 + 1 = 96). Dual-service:
     547560 serves 16246 + 30409 (u57), 528105 serves 16246 + 31157
     (u60), 546529 serves 16246 + 31542 (u57, LOSS row); 547566
     single-service. 16246 closable by its own battery; 30409 and 31157
     gain WIN witnesses (adoption-pending).
  2. 14568 closure CSV incorporated (2 rows: WIN 392668, LOSS 474840).
     392668 dual-service 11172 + 14568: 14568 closable by own battery;
     11172 (closed 0550z, 6 rows incl. WIN 221289/273233) gains an
     additional independent WIN witness. 474840 dual-service 13811 +
     14568, LOSS(2).
  3. 17004 closure CSV incorporated (2 rows: WIN 561903, LOSS 561868).
     561903 serves 17004 + 18134: 17004 closable by own battery; 18134
     (closed 0650z) gains a second independent WIN witness.
  4. 16831 in-flight raws-derived rows (4: 559751, 495097, 533570,
     507216, all LOSS(2) two-impl per the 1450z raws-read convention;
     507216 third INDET @15M -> A30/B30 @30M LOSS(2)). Pre-measured
     coverage for future batteries (32892/33072 duals); 16831 remains
     in flight, managed by the 1550z session.
  5. In-flight sweep re-verified (fetches this session): the 14
     previously-listed in-flight kits have unchanged done-marker counts
     vs the 1500z sweep (35/1/46/47/38/17/10/10/43/26/30/17/5/5) and 0
     stop-first-win markers. 17044 staked by the 1720z session at 17:27Z
     (in flight, tracked by its own claim).
- 0 duplicates vs the 2,054-row union baseline (kid+kit_class machine
  check). Updated totals: verdict rows 2,054 -> **2,062**; WIN rows
  91 -> **93**; kits with a published verdict CSV 96 -> **98**.
- Determinism: build_addendum3.py rebuilds all outputs from input/
  alone, byte-exact across 2 runs this session (re-verified after the
  input CRLF reconstruction). Input pins verified hash-exact vs the
  published originals: base registry sha256 dc0be814..., 1450z rows
  03988159..., addendum-2 rows f70db79b..., 16246 CSV md5 6578c8b3...,
  14568 CSV md5 aac3c29b..., 17004 CSV md5 27202be4... (raw), 16831
  keys + 8 raw files size-matched to the published ck1 raws.
- Read-only planning ledger: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: CLOSED (addendum-3 complete; next re-aggregation when further
  in-flight kits publish verdict CSVs or raws)
