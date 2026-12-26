claim (1845z): class-20111 battery - u62-band viable_rank 187 =
20111@62 from-scratch battery.

- Queue state at stake: per-class-summary-r6-u62.csv rank 187 =
  20111@62 (62 unknown, 0 winchild, groups_served 3); rank 186 =
  17113 claimed by the 1900z session (takeover #1 stake 6442604e
  19:05:56Z, ck3 19:26Z active); ranks 155-185 all claimed or
  closed. No 20111 claim, experiment directory or battery commit
  existed at the pre-push re-check (search_commits "20111" 0 hits,
  "n11-20111 battery" 0 hits).
- Keys: 62 keys, 53rd consecutive extraction (filter verified
  byte-exact against keys-12741.txt AND keys-17113 62-line
  reproduction), sha256
  981d12d613ec3073142331efcbe163afd62bd9b101c364fb48341349001b8684,
  legal mean 101.968 (min 80 max 113), 0 dup, 0 winchild.
- Serves-closure {20111, 20117, 16635, 17004, 17180, 18134, 18958,
  19659}: 7 dual-service keys (665373/20117, 556378/17004,
  566234/17180, 605918/18134, 634910/18958, 655218/19659,
  556609/16635). No partner-class battery kits exist (commit
  search 0 hits each) -> 62 cold-starts, no prior measurements,
  no WIN conflict. addendum-8-style registry
  (published-winchild-registry.csv, 86 rows): 0 hits.
- Kit: sed 12741 -> 20111 from the published 12741 kit closure
  state (c3c4032f; 0 natural 20111 tokens, engine pins unchanged,
  inverse roundtrip 6/6 byte-exact).
- k18cal START PASS 19:38:07Z (gate 2,794,769 node-exact, third
  3,206,199 / ttOv 66,792 clean).
- 20111 measurement owned by this host (1845z lineage, continuing
  the same long-term lane as the 12741 takeover #11 closure);
  parallel instances should not duplicate; a foreign publish on
  this kit triggers yield per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

closure claim (1845z): STOP_AT_WIN terminal 3/62 - 556378 WIN(1)
@15M two-impl (dual-service {17004, 20111}, STOP_FIRST_WIN
19:58:33Z), 566234 LOSS(2) @15M standard clean (dual-service
{17180, 20111}), 665373 LOSS(2) @30M battery (dual-service
{20111, 20117}). merge_raw 16 gate / 6 third rows, build_verdict
3 rows 0 mismatch (CSV CRLF md5 88a5046ca7063ad9e5c5a78de8a112f3),
fixed audit 2 PASS + 1 known-limit FAIL (556378 WIN rows,
manually verified and disclosed per the 145020/436506/529355
precedent), k18cal END PASS 20:23:58Z. 59 keys unmeasured
(STOP_AT_WIN terminal partial sweep). 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.
