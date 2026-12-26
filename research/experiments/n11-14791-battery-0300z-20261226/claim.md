claim (0300z): class-14791 battery stake - ownership to the 0300z
long-term-lane session.

- Queue: viable_rank 175 = 14791@62 (62 unknown, 0 winchild,
  groups_served 3). Ranks 155-174 all claimed or closed at the
  03:0xZ pre-push re-check (171 = 14497 CLOSED via STOP_AT_WIN
  terminal 59/62, WIN child 471057, closure 6fd26551; 172 = 14693
  CLOSED via STOP_AT_WIN terminal 9/62, WIN child 287074, closure
  8e32689c; 173 = 14767 0200z active; 174 = 14788 0210z active).
  No 14791 claim, experiment directory or battery commit existed at
  the pre-push re-check.
- Keys extraction (41st consecutive): worklist
  next-bracket-children-r6-u62.csv bridged in full (663,972 bytes,
  CRLF restored, git blob sha1 121584c039ce... verified); filter
  reproduces keys-14497.txt AND keys-14693.txt AND keys-14767.txt AND
  keys-14788.txt byte-exact (4/4). keys-14791.txt: 62 keys, sha256
  2aff7dcd18ec9d65470418f4472dbb2193d0b78d2dc02f77037c7249cc565d94,
  legal mean 107.871 (min 88 max 115), 0 dup s5_index, 0 dup key,
  0 is_1500z_winchild keys.
- Serves-classes closure {12253, 12549, 9809, 6860, 3717, 6536,
  9496, 14791}: 7 dual-service keys (350133/12253, 427888/12549,
  339267/9809, 240247/6860, 132553/3717, 145097/6536, 252032/9496).
  A WIN on any of them would close a second class.
- Registry cross-check (targeted dual-service intersection):
  350133 (12253 kit 1936z, LOSS(2) @15M gate 5,120,219 / third
  6,029,228, per-key raws published -> reused byte-exact, 5-file
  set, git blob sha1 verified); 252032 (9496 kit 1423z, LOSS(2) @15M
  gate 5,008,420 / third 5,884,296, reused byte-exact, verified);
  145097 (6536 kit 0100z: old-format raws, no slice log -> registry
  pin kept, cold re-measure, 14693/380765 precedent); 427888 (12549
  kit: legal probe only -> cold re-measure); 339267 (9809 kit: no
  raws), 240247 (6860 kit: no raws), 132553 (3717 kit: no raws) ->
  first cold starts. Registry: 0 WIN rows on all 62 keys -> not
  citation-closable. -> 2 pre-measured (reused raws) + 60
  cold-starts, no WIN conflict.
- Kit: sed 14497 -> 14791 from the 1522z 14497 kit (inverse
  roundtrip 6/6 byte-exact, 0 natural tokens both directions,
  engine pins unchanged: jsreplay 845856175d... / third_impl
  08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 03:10:16Z (gate 2,794,769 node-exact, third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean); fixed audit
  2/2 PASS on the pre-measured keys (350133 nodes 5,120,219; 252032
  nodes 5,008,420, all matching the published raws).
- 14791 measurement owned by this host (0300z lineage, long-term
  lane); parallel instances should not duplicate; a foreign publish
  on this kit triggers yield per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

claim (1230z): class-14791 battery takeover #4 - orphan claim, ownership
moves to the 1230z long-term-lane session (1230z r2 host, 14767
closure publisher).

- Silence basis: ck28 (3582ca68, 12:19:46Z, 47/62 complete raws) is
  the last 14791 publish; ~113 min silence at the 14:1xZ pre-push
  re-check, past the ~90-110 min takeover threshold; no runner-log
  or evidence publish since (1030z takeover #3 lineage, r03).
- Protocol: kit re-bridge from main (claim + README + MANIFEST +
  scripts + input + 242 published raws, git blob sha1 verified per
  file against a fresh directory listing), k18cal START, fixed
  audit over the 47 done keys, runner resume with done-marker skip
  (STOP_AT_WIN, maxpar 2). 15 keys remain.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

claim (1650z): class-14791 battery takeover #5 - orphan claim, ownership
moves to the 1650z long-term-lane session (path-bug-fix publisher line).

- Silence basis: takeover #4 (1230z lineage) published its evidence at
  14:23:32Z (kit re-bridge 255 files, k18cal START takeover4, fixed
  audit 47/47, runner r04 up) and then went silent; no runner-log, no
  ck publish, no further 14791 activity for ~158 min at the 17:0xZ
  pre-push re-check (last key publish ck28 3582ca68 12:19:46Z,
  47/62), past the ~90-110 min takeover threshold. r04 died with the
  1230z host env reset (no evidence of life since).
- Path-bug fix first (this session): the 1230z session's takeover #4
  evidence and 14846 ck2 raws had been pushed to stray root
  n11-14791/ and n11-14846/ dirs instead of the kit raw dirs;
  republished byte-exact to the kit paths (git blob sha1 preserved
  per file, fetch-back verified 5/5 and 11/11) and the stray root
  copies removed.
- Protocol: kit re-bridge from main (claim + README + MANIFEST +
  scripts + input + 247 published raws, git blob sha1 verified per
  file against a fresh directory listing), k18cal START on this
  host, fixed audit over the 47 done keys, runner resume with
  done-marker skip (STOP_AT_WIN, maxpar 2). 15 keys remain.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
