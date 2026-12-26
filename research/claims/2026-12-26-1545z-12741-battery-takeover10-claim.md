# claim: class-12741 battery takeover #10 (1545z session, 2026-12-26)

## Orphan claim (before the runner start)

- Last published activity on the class-12741 battery: ck24 01d16ee3
  13:22:53Z by the 1120z takeover #9 lineage (r20; keys 39/62 complete
  raws, +436476 LOSS(2)). Silence since: ~152 min at the 15:55Z
  re-check, zero ck publications (next would be ck25), no recovery
  note, no runner disclosure.
- Orphan rationale: past the 120-min orphan bar (takeover #8 / #9
  precedents: ~125 min / ~113 min); the r20 host-death pattern matches
  the established env-reset precedents on this class (0537z / 2010z /
  ~11:31Z / ~12:25Z / ~14:33Z).
- Pre-stake re-check at HEAD c22219b7 (15:55Z): no foreign 12741
  stake / takeover / ck / recovery publication since 01d16ee3.
  Active long-lane hosts at the re-check: 1330z lineage on 17025
  (stake c649df35 15:30:46Z), 1445z lineage on 17081 (stake 2a12b967
  15:42:37Z), 1500z fastlane on richfloor - no 12741 claim by them.
- In-flight keys at host death: unknown partials only (no done
  markers lost; resume-safe by the done-marker skip convention).
  Published state unchanged: 39/62 done (37 LOSS(2) + 323428
  INDET-at-30M + 436506 60M-category), 23 remaining, WIN 0.
- Bridge (done before this push): 226 files re-bridged from HEAD
  c22219b7 and git-blob-sha1 verified byte-exact (16 kit
  meta/scripts/input/CSV + 210 output/raw; 0 mismatch; CSV CRLF
  preserved at 1530B, blob 4c08151a). Engine sha256 pins match
  (jsreplay 845856175d..., third_impl 08ea958ff59c...). k18cal
  START PASS 15:53:04Z (gate pp1/pp2 node-exact 2,794,769; third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean). Fixed audit
  39 done = 38 PASS + 1 known-limit FAIL (436506 60M-category,
  145020/436506 precedent).
- Plan: runner r21 (setsid, maxpar 2, STOP_AT_WIN=1, budget 100000s)
  from the 23 unmeasured keys in published priority order (436491 +
  436492 first); per-key ck publications with fetch-back
  verification; battery log update.
- Epistemic state: 11x11 empty board **UNKNOWN** (unchanged);
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone.
