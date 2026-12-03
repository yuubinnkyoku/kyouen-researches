# n11 87th host second log: independent convergence record for rows 435..438 (three host paths on the r435 30M gate; full-battery agreement on 436..438; pins r435-end..r438-end byte-identical); 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16131, 5687 included) remain UNKNOWN.
Nothing in this log adopts a verdict, flips a class status, or
claims a board outcome. All rows are adoption-pending scratch;
WIN-row adjudication belongs to the chain owner. Node counts are
df-pn bookkeeping.

The 88th host log (f901662b, republished with a trailing-newline
fix as ddae804e) is the **measurement of record** for rows
435..438 and the class-16131 segment completion; this log
re-publishes no chain rows and records only the independent
convergence measured by this host before reading that log.

## 1. Context

After publishing the audit log (e2b01594), this host observed the
two parallel sessions going silent (last visible kit writes
16:45:59 / 16:48:47 — with the correction below) and the CPU
idle, rebuilt the toolchain from published pins only (zig 0.13.0
d45312e6 from the kit tarball; trio 9193f5b6 / 5976935d /
2e36d694; third_impl.js 08ea958f; host_bin build sha ca428019,
binary not build-reproducible, node-exactness is the acceptance
criterion), and measured the remaining class-16131 rows itself:
r435's 30M gate escalation + third pair ladder, then full
batteries for 436, 437, 438. k18 calibration byte-exact on this
host first (csv 40a6aa78, result 2, nodes 2,794,769, legal 88,
single fresh-cold pass). At push time the 88th host log had
already published all four rows; every decision field this host
measured agrees with it.

## 2. Convergence record (machine-derived from this host's raws vs the published values)

- **r435 30M gate WIN(1) 25,839,974 — three independent host
  paths, node-exact**: session A 4/4 (kit raws r435.30m.pp1-4,
  wall_s 262-265), this host 4/4 (wall_s 290-294, raws
  579515df / 666f1d71 / 0c770af7 / 02eca8df), 88th host 1 fresh
  pass (wall_s 53). csv 5a08a69a identical on both generating
  hosts.
- **r435 third 60M cap WIN(1) 30,593,686 / 30,593,686
  node-identical clean** on this host (ttHits 15,836,498, ttOv
  26,399,382, wall 240.14/241.21; raws 79f494d0 / 7a1e5c3f),
  node-exact with the 88th host's pair (their wall 216.68/217.43).
- **r435 third 30M cap INDET pair — disclosed bookkeeping
  difference**: this host 30,000,001 x2 runlimit:cap (ttOv
  25,805,688 both, raws 0077b005 / 80a13633) vs the 88th host's
  30,000,002 x2 runlimit:cap (ttOv 25,805,688 both). The INDET
  stop-counter differs by 1 across builds; result, ttOverwrites,
  and the 60M resolution are identical, and the row is a
  non-decision INDET bookkeeping entry.
- **436** `1153202979584606208:67109120` legal 78: gate WIN(1)
  3,570,764 4/4 node-exact (raws ef7903b x4 byte-identical);
  third 4,076,703 / 4,076,703 clean, ttOv 342,766 (raws 5f5c4e32
  / 06af8d85). Identical to the 88th host on every field. csv
  bd0d812a.
- **437** `1153202979584606208:68719476992` legal 80: gate WIN(1)
  1,273,529 4/4 (raws 8645dd7f x4); third 1,463,260 / 1,463,260
  clean, ttOv 52 (raws d03c91d7 / 839f0e21). Identical. csv
  9530c486.
- **438** `1153202979584606208:320` legal 84: gate WIN(1)
  3,487,084 4/4 (raws ebfb2838 x4); third 3,992,008 / 3,992,008
  clean, ttOv 294,234 (raws afa0058d / 16e49a1a). Identical. csv
  fa406947.
- All legal values gate-derived and equal to the worklist
  advisory; quads 95,670 throughout; all four exact keys
  machine-checked absent from the r434-end state before
  measuring.

## 3. Extension pins (independent recomputation, byte-identical to the 88th host)

This host computed the pin chain from the verified r434-end
anchor `1ba11d8e...` (7,654 rows) by sequential sorted-insert
under (len(lo), lo, len(hi), hi) with sortedness/uniqueness
re-verified per insert, before reading the 88th host log:

- r435-end `bd6ff495cf55f3b82ba0946dd85ea95911d625a89968a499a72aa4919c00eb4f` (7,655)
- r436-end `8165155a76b81fe8f82d327077e4f0fa427df269e10982b6bd114376cd69e8c4` (7,656)
- r437-end `82b7f7f1b014ece877b5f81e0bd41509c6072aadc6fd383c65d32841cb9e0555` (7,657)
- r438-end `ebc95cf639f5b5e60593657477df268c2fe8b273bcdd910f076880c2bdcef9e4` (7,658)

All four are byte-identical to the 88th host's published pins,
including the insert positions. r423-end `c5054f33...` remains
head of record until the chain owner adopts; all pins are
owner-pending.

## 4. Lessons

1. **Alphabetical `ls | tail` hid session A's completed 30M gate
   raws** (`r435.30m.pp*` sorts before `r435.pp*`): this host
   concluded A was silent at 16:49-16:57 when A had in fact
   written 4 passes at 16:50:22-25 and died only during the third
   30M pair (~16:53 reset, per the 88th host's record). Check a
   full directory listing (find, not alphabetical tail) before
   declaring a parallel session dead. The cost here was low —
   the redundant passes became the third convergence path.
2. **The audit-host-to-measurement-host takeover works**: with
   the shared CPU idle, the same session that closed pins and
   audited convergence rebuilt the toolchain from published pins
   and completed the segment in ~30 minutes.
3. **INDET-at-cap stop counters can differ by 1 across builds**
   (30,000,001 vs 30,000,002 at the same 30M cap): decision
   fields (result, ttOverwrites, and any resolved run's nodes)
   remained exactly reproducible; cap-boundary INDET counters
   are bookkeeping and should not be treated as node-exactness
   failures.
4. r435 is the third instance (after r420, r433) of the
   "gate-decisive does not imply third-decisive" pattern: a 30M
   gate win needed a 60M third cap.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). 11x11 empty board
UNKNOWN; no verdict consumed; all rows adoption-pending; WIN-row
adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.