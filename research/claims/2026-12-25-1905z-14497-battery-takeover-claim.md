claim (1905z): class-14497 battery ORPHAN TAKEOVER - ownership moves
to the 1905z long-term-lane lineage.

- Orphan evidence: last 14497 publish is ck9 (8ce2cefe45,
  17:15:35Z); at the takeover decision (~19:05Z) that is ~110
  minutes of silence, over the recent takeover thresholds
  (0950z took over 10583/10502 at 75-78 min; 1125z took over
  12741 at 95 min; 1235z took over 9496 at 81 min; 1410z took
  over 6126 at 110 min; 1715z took over 6126 at 78 min). The
  1522z host survived one env reset before (16:21Z disclosed,
  recovered 16:23Z with a 79-file re-bridge and runner r1
  restart) but no recovery note exists for the current window;
  ck9 disclosed 431321 in flight (heavy key, gate pp1
  11,091,797 nodes ~3min/pp), which caps a legitimate per-key
  cadence at ~45-50 min even if it escalated to a 30M battery,
  and a maxpar-2 runner should have published ck10 well before
  110 min.
- State at claim: 21/62 done (all LOSS(2)), 41 keys remain.
  In-flight 431321 (gate phase at last disclosure, no published
  per-key files at ck9) has no done marker -> resume-safe cold
  start. Done markers remain the only completion signal; all
  rows adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input +
  8 scripts + 107 output/raws incl. 21 done-key 5-file sets +
  2 k18cal raws + runner-r1.log, git blob sha1 verified against
  the main directory listing) -> k18cal START -> fixed audit
  21/21 -> runner (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid nohup &).
- Per the first-claim takeover precedent (1400z/1300z/1125z/
  1410z/1715z), a returning 1522z host yields to this published
  takeover; its raws, if any, would be cross-host consistency
  records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
