# claim: class-12741 battery takeover #11 (1845z session, 2026-12-26)

## Orphan claim (before the runner start)

- Last published activity on the class-12741 battery: ck36 e9febce5
  17:40:32Z by the 1705z recovery lineage (r22; keys 58/62 complete
  raws, +436471 LOSS(2) @15M standard clean). Silence since: ~70 min
  at the 18:52Z re-check, zero ck publications (next would be ck37),
  no recovery note, no runner disclosure.
- Orphan rationale: the r22 host-death pattern matches the
  established env-reset precedents on this class (0537z / 2010z /
  ~11:31Z / ~12:25Z / ~14:33Z / ~16:47Z); the 1705z session's sandbox
  env has been recycled by the hourly cadence (the 1750z session is
  active on 14846 sandbox lane s01 since 18:32Z and on 14791, with
  no 12741 activity). The r22 publication cadence was ~6 min per key
  (ck31 17:05:33Z -> ck36 17:40:32Z, 6 keys in 35 min); 70 min of
  silence with 4 keys remaining and no publication is far past that
  cadence. Below the 120-min bar but disclosed as an env-reset death
  inference, not an unexplained silence.
- Pre-stake re-check at HEAD 66b323e5 (18:50Z): no foreign 12741
  stake / takeover / ck / recovery publication since e9febce5.
  Active long-lane hosts at the re-check: 1650z/1750z lineages on
  14791 (ck42 41866b86 18:33:08Z), 1110z/1650z/1750z lineages on
  14846 (sandbox lane s01 start evidence 66b323e5 18:34:55Z) - no
  12741 claim by them.
- In-flight keys at host death: unknown partials only (no done
  markers lost; resume-safe by the done-marker skip convention).
  Published state unchanged: 58/62 done (56 LOSS(2) + 323428
  INDET-at-30M + 436506 60M-category), 4 remaining (332673, 10151,
  233212, 124946), WIN 0.
- Bridge (partial at this stake push, evidence commit to follow):
  scripts/input/meta re-bridged from HEAD 66b323e5 and git-blob-sha1
  verified byte-exact (8 scripts + 2 input + MANIFEST + claim + CSV
  + supp 2; 0 mismatch; CSV CRLF preserved at 1530B, blob 4c08151a).
  Engine sha256 pins match (jsreplay 845856175d..., third_impl
  08ea958ff59c...). output/raw bridge (305 files) continuing with
  per-file git-blob-sha1 verification against the directory listing.
- Plan: runner r23 (setsid, maxpar 2, STOP_AT_WIN=1, budget 100000s)
  from the 4 unmeasured keys in published priority order (332673 +
  10151 first, both legal probes expected 111/104); per-key ck
  publications with fetch-back verification; 62/62 or STOP_AT_WIN
  terminal -> closure pipeline (merge_raw -> build_verdict -> fixed
  audit -> k18cal END -> CSV publish).
- Epistemic state: 11x11 empty board **UNKNOWN** (unchanged);
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone.
