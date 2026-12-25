claim (1125z): class-12741 battery ORPHAN TAKEOVER - ownership moves
to the 1125z long-term-lane lineage.

- Orphan evidence: last 12741 publish ck5 (ae0abe16, 10:23:40Z);
  ~95 min silence at the takeover decision (11:58Z), over the
  recent takeover threshold (0950z took over 10583/10502 at
  75-78 min). The 0830z host survived one env reset before
  (09:28Z, recovery published) but no recovery note exists for
  the current window; the ck5-disclosed in-flight 30M battery
  key (436506) caps a legitimate cadence at ~45-50 min, and a
  maxpar-2 runner should have published ck6 well before 95 min.
- Kit re-bridge from main: 13 kit files (MANIFEST 12/12) +
  done/gate/third x 13 done keys + k18cal raws 2 = 42 files,
  all git blob sha1 verified against the main directory
  listing.
- k18cal START PASS 12:00:43Z (gate 2,794,769 node-exact,
  third 3,206,199 / ttOv 66,792; bracket appended to the kit
  k18cal raws).
- Fixed audit 13/13 PASS 0 FAIL.
- Runner r4 up 12:01:15Z (maxpar 2, STOP_AT_WIN, budget
  100000s; first keys 436506 (30M battery key, cold restart) +
  323428).
- Per the first-claim takeover precedent (1400z/1300z), a
  returning 0830z host yields to this published takeover; its
  raws, if any, would be cross-host consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
