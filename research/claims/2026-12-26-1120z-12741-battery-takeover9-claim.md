# claim: class-12741 battery takeover #9 (1120z session, 2026-12-26)

## Orphan claim (before the kit bridge)

- Last published activity on the class-12741 battery: takeover #8
  evidence ed6d81b2 09:20:01Z by the 0735z lineage (stake bfa58865,
  kit re-bridge 143/143, k18cal START PASS 09:18:40Z, fixed audit
  22 PASS + 1 known-limit FAIL 436506, runner r18 up 09:19:18Z
  setsid maxpar 2 STOP_AT_WIN, first launches 436483 + 436475
  cold re-measures). Silence since: ~125 min at the 11:25Z re-check,
  with zero ck publications (next would be ck12).
- Orphan rationale: both r18 first-launch keys are standard 15M
  type; same-class precedents publish within ~5-35 min of launch at
  maxpar 2 (own ck10-ck11 cadence ~5-8 min/key; 14767 r5 ck20-ck25
  cadence ~5-11 min/key). 125 min with no publish, no recovery note,
  no runner disclosure matches the established host-death pattern
  (0537z/2010z precedents).
- Pre-stake re-check at HEAD e855fd8d (11:24:10Z): no foreign 12741
  stake / takeover / ck / recovery publication since ed6d81b2.
  Active long-lane hosts at the re-check: 0850z lineage on 14767
  (ck25 9b4350af 10:46:07Z), 1030z lineage on 14791 (ck25 92b71d43
  11:18:49Z), 1110z lineage on 14846 (stake 6fe4cd52 11:09:12Z) -
  no 12741 claim by them.
- In-flight keys at host death: unknown partials only (no done
  markers lost; resume-safe by the done-marker skip convention).
  Published state unchanged: 23/62 done (21 LOSS(2) + 323428
  INDET-at-30M + 436506 60M-category), 39 remaining.
- Plan: kit re-bridge (blob-sha1 verified) + engine pin sha256
  check + k18cal START bracket + fixed audit of all 23 done keys +
  runner r19 (setsid, maxpar 2, STOP_AT_WIN=1, budget 100000s) from
  the unmeasured keys in published priority order (436483 + 436475
  cold re-measures first); per-key ck publications with fetch-back
  verification; battery log update.
- Epistemic state: 11x11 empty board **UNKNOWN** (unchanged);
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone.
