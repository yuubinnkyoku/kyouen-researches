claim (1110z): class-14846 battery stake - ownership to the 1110z
long-term-lane session (0915z lineage; 14788 STOP_AT_WIN closure
publisher line, 14788 takeover #2 owner).

- Queue: viable_rank 176 = 14846@62 (62 unknown, 0 winchild).
  Ranks 155-175 all claimed or closed at the ~11:0xZ pre-push
  re-check (173 = 14767 0850z lineage active ck25 44/62; 174 =
  14788 CLOSED via STOP_AT_WIN terminal 13/62, WIN child 145020,
  closure 1983a798; 175 = 14791 1030z takeover #2 active, evidence
  eb3cf520). No 14846 claim, experiment directory or battery commit
  existed at the pre-push re-check (list_commits last 60 message
  scan 0 hits + code search no kit directory).
- Keys extraction (42nd consecutive): worklist
  next-bracket-children-r6-u62.csv bridged in full (663,972 bytes,
  CRLF restored, git blob sha1 121584c039ce... verified); filter
  reproduces keys-14497.txt AND keys-14693.txt AND keys-14767.txt
  AND keys-14788.txt AND keys-14791.txt byte-exact (5/5: direct
  file compare on 14497/14693/14767, sha256 pin match on
  14788/14791). keys-14846.txt: 62 keys, sha256
  95da22d8f4ec5fe664b541c42734db615fad807bb77ae8ef2e56116e1ff2bad1,
  legal mean 105.339 (min 90 max 113), 0 dup s5_index, 0 dup key,
  0 is_1500z_winchild keys.
- Serves-classes closure {14846, 29762, 34070, 34885, 34922}: 4
  dual-service keys (493434/34922, 496068/34885, 496085/34070,
  496101/29762). A WIN on any of them would close a second class.
- Registry cross-check (targeted dual-service intersection):
  493434 (34922 kit 2015z-20261220: done marker capres=15000000
  res15=2 LOSS(2) @15M 04:04:28Z, per-key gate/third raws published
  -> reused byte-exact, 5-file set, git blob sha1 verified; fixed
  audit 1/1 PASS nodes 4,559,319 / third 5,339,399 pair-identical);
  496068 (34885 kit 2015z-20261221 exists but has no done-496068
  raws -> first cold start); 496085 (no 34070 kit), 496101 (no
  29762 kit) -> first cold starts. Registry: 0 WIN rows on all 62
  keys -> not citation-closable. -> 1 pre-measured (reused raws) +
  61 cold-starts, no WIN conflict.
- Kit: sed 14788 -> 14846 from the 0210z 14788 kit (inverse
  roundtrip 6/6 byte-exact, 0 natural tokens both directions,
  engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 11:08:18Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean);
  fixed audit 1/1 PASS on the pre-measured key 493434.
- 14846 measurement owned by this host (1110z lineage, long-term
  lane); parallel instances should not duplicate; a foreign publish
  on this kit triggers yield per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

- Takeover #2 (1230z): orphan claim - ~115 min silence since the stake
  (6fe4cd52, 11:09:12Z) with no evidence commit, no kit files and no
  ck publishes on this battery path (dir listing claim.md only at
  the 13:0xZ pre-push re-check; list_commits path filter 1 hit = the
  stake itself). The 1110z session's locally-built kit was reset-lost;
  the published claim carries the full state (k18cal START PASS
  11:08:18Z on the lost host, keys-14846.txt sha256 pin
  95da22d8f4ec5fe664b541c42734db615fad807bb77ae8ef2e56116e1ff2bad1).
  Concurrent-lane scan at the same re-check: 14791 active (1030z
  takeover #3 ck28 47/62), 12741 active (1120z takeover #9 ck18
  32/62), 14767 active on this host (1230z takeover #3, ck27 47/62).
  14846 measurement ownership moves to the 1230z long-term-lane
  session; protocol: kit rebuild from main (sed 14788 -> 14846 from
  the published 0210z 14788 kit, inverse roundtrip byte-exact),
  keys re-extraction from the published u62 worklist (43rd
  consecutive, filter reproduces keys-14788.txt byte-exact, sha256
  pin match), 493434 raws reuse from the 34922 kit, k18cal START on
  this host, fixed audit 1/1, runner after the 14767 runner drains
  (2-core host, no oversubscription). 11x11 empty board UNKNOWN;
  verdicts NOT consumed.

claim (1650z): class-14846 battery takeover #3 - orphan claim, ownership
moves to the 1650z long-term-lane session (14791 takeover #5 host,
path-bug-fix publisher line).

- Silence basis: ck2 (77a9d4b7, 14:25:26Z, keys 5/62 - 495367/495500
  both LOSS(2) @15M) is the last 14846 measurement publish; the 1230z
  takeover #2 lineage then went silent, no runner-log, no ck publish,
  no further 14846 activity for ~175 min at the 17:2xZ pre-push
  re-check (search_commits 14846: only this session's path-bug
  hygiene republishes since), past the ~90-110 min takeover
  threshold. Runner r1 died with the 1230z host env reset.
- Path-bug fix first (this session): the 1230z session's ck2 raws
  (495367/495500 5-file sets + runner r1 log) had been pushed to a
  stray root n11-14846/ dir instead of the kit raw dir; republished
  byte-exact to the kit path (git blob sha1 preserved per file,
  fetch-back verified 11/11) and the stray root copies removed.
- Protocol: kit re-bridge from main (13 kit files + 29 published
  raws, git blob sha1 verified per file against a fresh directory
  listing), k18cal START on this host, fixed audit over the 5 done
  keys, runner r2 after the 14791 r05 runner drains (2-core host,
  no oversubscription; this host also owns 14791 takeover #5).
  57 keys remain.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
