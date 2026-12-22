# claim (1650z): class-17180 battery from-scratch stake (u61 band rank 130, next unclaimed after 17044)

- Session context: 1650z long-lane session (same session as the 17004
  battery stake + STOP_AT_WIN closure, claim
  2026-12-22-1650z-17004-battery-claim.md, and the registry addendum-3,
  claim 2026-12-22-1650z-registry-addendum3-claim.md). After publishing
  addendum-3 (227a657a, 23 files, fetch-back 23/23 blob-SHA
  byte-exact), this session stakes the next unclaimed queue item.
- Queue check immediately before push: rank 127 = 16831 in flight (1550z
  session), rank 128 = 17004 closed by this session (STOP_AT_WIN
  terminal 2/61, WIN child 561903 adoption-pending), rank 129 = 17044
  staked by the 1720z session at 17:27Z (in flight). **17180 unclaimed**
  (claims listing 0 matches for 17180 immediately before this push;
  stake race protocol honored). Citation-closable 26782/7486/9435 remain
  chain-owner adjudication pending (not adjudicated by this session).
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV; extraction filter reproduces the
  published keys-16831.txt AND keys-17004.txt byte-exact (23rd/24th
  consecutive repros, both re-verified this session against the CSV
  fetched fresh at 17:39Z). legal mean 102.3770 (min 84, max 111),
  priorities 87..7209, 0 dup s5_index, 0 dup key, 0 winchild.
- Registry cross-check (2,062-row combined registry: 1,927 0900z +
  66 1450z addendum + 57 addendum-2 + 4 16246 closure + 8 addendum-3,
  all published): 1 pre-measured key -- 561868 (LOSS(2) two-impl @30M
  battery, measured by the 17004 battery, registry row via addendum-3);
  60 first cold-starts. Dual-service 5 keys: 563582 (+18134, prio 87),
  564289 (+18958, prio 88), 564991 (+19659, prio 90), 494939 (+16635,
  prio 105), 561868 (+17004, prio 131, pre-measured).
- Staging: machine sed 17004 -> 17180 from the published 17004 kit
  (same-session lineage); sed roundtrip reproduces all 6 derived scripts
  byte-exact (6/6); jsreplay.js / third_impl.js / k18.csv byte-identical
  to the published 17004 kit (sha-pinned in-script, verified at the
  k18cal run). k18cal START bracket PASS 17:42:27Z: gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 (host value)
  / ttOverwrites=66,792, clean.
- Kit: research/experiments/n11-17180-battery-1650z-20261222/ (ck0).
- **11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed;
  all future measurements adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's alone.
- status: OPEN (battery staked; measurement to proceed under the
  STOP_AT_WIN protocol, resume-safe per-key raws)
