# claim (1650z): class-17180 battery from-scratch stake (u61 band rank 130, next unclaimed after 17044) — CLOSED (STOP_AT_WIN terminal 4/61, WIN child 494939; closure by the 2200z resume session)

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
- status: CLOSED (STOP_AT_WIN terminal 4/61, WIN child 494939
  adoption-pending; closure by the 2200z resume session)

## Closure addendum (2200z resume session, 22:24:35Z terminal)

- STOP_AT_WIN terminal 4/61: **WIN child 494939** (dual-service
  16635 + 17180, priority 105), fourth key measured in published
  priority order (keys 1-3: 563582/564289/564991, all LOSS(2) @15M).
  Gate 4/4 fresh-cold WIN node-exact @15M (nodes 5,891,759), third
  A/B pair-identical WIN @15M (nodes 6,848,751), legal 84 == expected,
  verdict CSV row identical-pair, 0 mismatches.
- Resume context (2200z): the battery was staked 1650z (ck0
  84d1956f2f, 17:43:26Z) and stalled with 0 keys measured; the 2200z
  long-lane session resumed it from scratch on a fresh host. Kit
  integrity re-verified before measurement (all 10 files sha256
  byte-exact against the MANIFEST pins; fail-closed engine pins
  enforced in-script at every run). k18cal START re-run PASS
  22:11:59Z (gate node-exact 2,794,769, third 3,206,199
  ttOverwrites=66,792, clean, quads=95,670, memoPower=22; re-run rows
  local-only). Host disclosure: cgroup CPU quota 1.0 core; maxpar 1
  used (2-worker contention measured ~60% throughput loss on this
  host). Pre-measured 561868 skipped per the cache-reuse convention
  (local marker only, not published, not counted; evidence remains
  the 17004 battery raws). Two killed-slice resume events disclosed
  (bash wall timeouts 290s/300s mid-key; skip-grep resume, zero lost
  rows).
- k18cal END bracket PASS at 22:28:38Z (manual run; STOP_AT_WIN
  bypasses the END block): gate 2x node-exact 2794769, third
  3,206,199 ttOverwrites=66,792. The published raw-k18cal files carry
  the stake-time START bracket (1650z host) + this END bracket
  (node-exact across hosts).
- Post-stop key 562780 (LOSS(2) @15M, gate 4/4 node-exact 4,791,797,
  third pair-identical 5,583,613): launched in the race window between
  the terminal worker's exit and the launch loop's stop-marker check
  (the stop check precedes wait -n); disclosed per the 16246
  post-stop convention, included in the closure CSV.
- 56 keys unmeasured (including pre-measured 561868); completeness
  not claimed. 0 further stop-first-win markers.
- 494939 is adoption-pending scratch; adjudication is the chain
  owner's alone. Cross-host xcheck pending per the 1500z convention.
  494939 is the first WIN witness for 17180 AND for 16635 (16635 has
  no registry rows for 494939; first cold-start here): if adopted, a
  dual-closure WIN (the 826480/26782 pattern).
- audit_17180.py latent path bug recorded, unfixed (pinned
  stake-time scripts; disclosure only; inherited unchanged through
  the sed chain). Its "0 WIN rows" invariant predates STOP_AT_WIN
  closures; the closure audit is the raw-side checks (4/4
  node-exact, pair-identical thirds, legal match, build_verdict 0
  mismatches, k18cal brackets) per the 29828 closure convention;
  audit-output.txt published (4 PASS + the terminal's expected
  WIN-row FAIL). 11x11 empty board UNKNOWN (unchanged); verdicts NOT
  consumed.
