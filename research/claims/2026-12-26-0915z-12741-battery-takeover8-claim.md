# claim: class-12741 battery takeover #8 (0735z session, 2026-12-26)

## Orphan claim (before the kit bridge)

- Last published activity on the class-12741 battery: ck11
  008c42e8 06:21:41Z (+436482 +436487 LOSS(2) @15M standard
  clean, keys 23/62 complete raws) by the 0537z takeover #7
  lineage. Silence since: ~175 min at the 09:15Z re-check
  (0537z host death pattern: no recovery note, no runner
  disclosure since the takeover #7 evidence d0387e6a
  05:50:45Z).
- Pre-stake re-check at HEAD 1247ac54 (09:15Z): no foreign
  12741 stake / takeover / ck / recovery publication since
  ck11. Active long-lane hosts at the re-check: 0850z
  lineage on 14767 (ck15 d0f790a9 09:11:01Z), 0640z lineage
  on 14791 (ck22 a5084c6c 08:19:31Z) - no 12741 claim by
  them. This session earlier closed the 11038 battery
  62/62 (b56821ed + fix 1247ac54) and now moves its runner
  capacity to 12741.
- In-flight keys at host death: unknown partials only (no
  done markers lost; resume-safe by the done-marker skip
  convention). Published state unchanged: 23/62 done, 39
  remaining.
- Plan: kit re-bridge (blob-sha1 verified) + engine pin
  sha256 check + k18cal START bracket + fixed audit of all
  23 done keys + runner r18 (setsid, maxpar 2, STOP_AT_WIN=1,
  budget 100000s) from the unmeasured keys in published
  priority order; per-key ck publications with fetch-back
  verification; battery log update.
- Epistemic state: 11x11 empty board **UNKNOWN** (unchanged);
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone.
