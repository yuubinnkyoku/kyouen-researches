# claim: class-11038 battery takeover #4 (0735z session, 2026-12-26)

## Orphan claim (before the kit bridge)

- Last published activity on the class-11038 battery: ck35 f0762bc2
  06:09:33Z (+388549 LOSS(2) @15M standard clean, keys 49/62 complete
  raws) by the 0415z takeover #3 lineage. Silence since: 80+ min at
  the 07:30Z re-check (0415z host death pattern: per-key cadence was
  2-5 min through ck22-ck35, then zero commits; no recovery note, no
  runner disclosure since 05:31Z).
- Pre-stake re-check at HEAD (07:30-07:35Z): no foreign 11038
  stake / takeover / ck / recovery publication since ck35; the active
  long-lane hosts at the re-check are the 0640z lineage (6126
  STOP_AT_WIN terminal ck30 0f0219b3 07:07:40Z + addendum-42
  69d11a62 07:08:45Z) - no 11038 claim by them.
- In-flight keys at host death: unknown partials only (no done
  markers lost; resume-safe by the done-marker skip convention).
  Published state unchanged: 49/62 done (47 LOSS(2) + 388543
  INDET-at-30M battery-exhausted terminal + 1 more LOSS per ck35),
  13 remaining.
- Plan: kit re-bridge (blob-sha1 verified) + engine pin sha256 check
  + k18cal START bracket + fixed audit of all 49 done keys + runner
  r16 (setsid, maxpar 2, STOP_AT_WIN=1, budget 100000s) from the
  unmeasured keys in published priority order; per-key ck
  publications with fetch-back verification; battery log update
  (the log on main ends at the 05:30Z recovery section, 37/62 - the
  ck29-ck35 sections will be reconstructed from the published
  commits in this takeover's log update).
- Epistemic state: 11x11 empty board **UNKNOWN** (unchanged);
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's alone.
