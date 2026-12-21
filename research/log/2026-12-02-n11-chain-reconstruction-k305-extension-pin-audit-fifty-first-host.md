# n11 chain reconstruction k21..k305 (byte-exact at k283-end / k292-end) + fiftieth-host k293..k305 extension pins found NOT byte-reproducible — fifty-first host

## Overview

- Continues the long-term lane. This host rebuilt the full k21..k305
  chain from published bytes only (k20 head `a6dfdd15...`, 6,928 data
  rows + published lane-log rows), reproducing **k283-end
  `8f558d2e5e155f4a8335c2c5ed490ca6fd037fcea8867d77dcb5d3040183fd31`
  (7,191 rows)** and **k292-end
  `1df75202b18b21b8f62c0cc4b5c44541156dc749bda01a9f37e1a10c46a1f55c`
  (7,200 rows)** byte-exactly, plus the full published intermediate
  pin ladder (k21/k23/k32/k33/k35/k36/k38..k41, k50..k92, k283, k292).
- **Integrity finding**: the fiftieth-host chain-extension pins k293-end
  `9a134f98` .. k305-end `e5657ff8` (third log, commit `e6b686d6`)
  are **NOT reproducible from the published k292-end cache bytes plus
  the published k293 row** under the pinned serialization convention.
  Exhaustive negative test (below). Following the 46th-host
  private-serialization precedent (k42 `dfba0a06` / k86 `f7f812b2`),
  the 13 extension pins are classified as a private serialization
  pending chain-owner adjudication; a byte-reproducible alternative
  pin ladder under the pinned convention is published below.
- The k293..k305 MEASUREMENTS themselves (rows, verdicts, gate nodes,
  third_impl agreements) are not contested; only the serialization
  pins are. All rows remain adoption-pending scratch.

## Serialization convention (pinned, now fully determined)

- pin = sha256(header_line + '\n' + rows.join('\n') + '\n'); the head
  cache ordering is preserved and each new row is INSERTED at the
  lexicographic (lo, hi) position (BigInt compare, no full re-sort).
- **Root-cause bug found this host**: the composite key
  lo*2^32 + hi is NOT injective (hi regularly exceeds 2^32, e.g.
  68719476736), so a composite-key insertion lands at a wrong
  position and corrupts pins silently. This was the cause of the
  50th-host-era "k41-end pin mismatch" (self 5d23d55c vs published
  c49c0eb1): with the lexicographic comparator ALL published pins
  k21..k41 match, including k33 `18ae9db2` / k35 `d326c729` /
  k36 `86c87f57` / k38 `ee8f01a7` / k39 `47b17ff0` / k40 `4abc60ee` /
  k41 SCEN `c49c0eb1` (6,949 rows WIN 235 / LOSS 6,714, insert pos
  0-based 115 for k41). Never use composite keys for chain insertion.

## Reconstruction details

- Base: k20 head `a6dfdd15` (6,928 rows). Rows k21..k305 from
  published lane logs (bullet `kNN = s5 ... lo:hi` + replay lines +
  GATE-PASS values; re-escalated nodes for 25M/30M rows).
- Verified pin ladder reproduced byte-exactly: k21 `30db3ff3`,
  k23 `18c12d75`, k32 `27064e3a`, k33 `18ae9db2`, k35 `d326c729`,
  k36 `86c87f57`, k38 `ee8f01a7`, k39 `47b17ff0`, k40 `4abc60ee`,
  k41 SCEN `c49c0eb1`, k50 `4b8af76b` (6,958), k51 `bc2da539`,
  k52 `16318bd3`, k53 `c7f90498`, k54 `8419b6b5`, k55 `91b2bc3a`,
  k56 `1885680f`, k58 `79971174`, k59 `eeedd47f`, k60 `99534435`,
  k61 `b9e8f01b`, k62 `909e9149`, k63 `03ba1ce8`, k64 `fd840327`,
  k65 `9f06f4f8`, k66 `fe933ba1` (6,974), k67 `3b8b7468`,
  k68 `4b226b01`, k69 `d3181d36`, k70 `3d6eea35`, k71 `4f2e3155`,
  k72 `237310c6`, k73 `5f326b68`, k75 `fa366389`, k78 `97a75fbc`,
  k80 `0095b862`, k84 `c46c3d3e`, k87 `f7e67f3d`, k88 `6ffc9440`,
  k283-end `8f558d2e`, k290 `291b7659`, k291 `f2de3b7c`,
  k292-end `1df75202`.
- Extraction corrections this host (log-direct values superseding
  draft candidates): k42 `1315631633331650560:0` W 13,183,855;
  k44 `...5794689:0` W 15,616,012; k45 `...5794690:0` W 15,957,877;
  k46 `...5794692:0` W 14,303,810; k47 `...5794696:0` W 13,483,540;
  k49 `1747977197559218176:0` W 7,319,605; k50 `...5794720:0`
  W 8,882,182; k51 `1171516445255796736:0` W 12,424,953;
  k52 `...5798784:0` W 4,994,213; k53 `...5802880:0` W 8,317,071;
  k54 `...5811072:0` W 7,263,370; k55 `...5860224:0` W 2,621,847;
  k56 `...322903552:0` W 7,967,030; k57 `...845729280:0` W 8,432,253;
  k58 `...62435663872:0` W 22,942,323 (30M); k60
  `1171516720133701632:0` W 3,056,950; k62 `...5794688:64`
  W 4,860,191; k63 `1152921504606879744:4228` W 21,563,925 (25M);
  k65 `1459746821407506432:0` W 17,185,014 (30M); k66
  `1171516445255794688:4` W 20,312,294; k67 `...4688:128`
  W 3,347,117; k68 `1152921504606846977:4228` W 14,097,048;
  k80 `1152921504611041280:4228` W 16,230,465 (30M); k84
  `1152921504673955840:4228` W 7,662,388.
- The k42..k50 WIN rows ARE part of the published chain-end
  serialization (the "hypothetical chain" of the 16th..25th hosts);
  the SCEN-candidate fold prohibition is unchanged and owner-pending.

## The k293..k305 extension pins are not byte-reproducible

The fiftieth host (first log) states: k292-end reproduced byte-exact
(`1df75202`, 7,200 rows), then "k293 row
`s5verdict,5764607523302670336,272,5,2,2291059` -> k293-end pin
`9a134f98...` (7,201 rows)". This host reproduced k292-end
byte-exactly (same full sha) and then tested EVERY possible
serialization of base + that row:

- all 7,201 insertion positions (0..7200): no sha equals `9a134f98`;
- row variants (nodes 2,291,059 / 2,593,393 / 1,571,815 / res 1):
  no match at any position;
- file-format variants (trailing newline present/absent, CRLF,
  blank line after header, no header): no match at any position.

Therefore `9a134f98` cannot be derived from the published k292-end
bytes plus the published k293 row by any single-row insertion under
any of these formats. Since the second/third fiftieth-host logs build
k295..k305 pins "sequentially from" that base, all 13 extension pins
(`9a134f98`/`c84d751a`/`7c67b9ee`/`37eb577e`/`448adc0e`/`7a7cbc91`/
`b0fbe024`/`cf5e6dc8`/`6f93bffe`/`1e2c89e9`/`86750d67`/`fa44a923`/
`e5657ff8`) inherit the same status: **private serialization,
comparison-excluded pending chain-owner adjudication** (46th-host
precedent). Possible causes: an extension script that rewrites the
header line, a stale/mutated in-memory base, or a different join
convention; none are recoverable from published bytes.

## Alternative pinned-convention extension pins (this host)

Inserting the published k293..k305 rows (values as measured by the
48th/50th hosts, adoption-pending) into the byte-verified k292-end
cache under the pinned convention gives a fully reproducible ladder:

- k293-end `7498767ee7772aa3d5bb908e902c9ea9e54b9bd9fc788efc3d49d33a75652330` (7,201 rows)
- k294-end `d7e3854037fa421167598dad5b37a5fa89e6d6b7cec4dd7a566265a2d5cce365` (7,202)
- k295-end `9e8ff7cb2cb60106e313484c2e740a6a36fc0262ef6c3cd34543663a964c88a2` (7,203)
- k296-end `9b8db4712e34a7abd13b4de52ebb3f2f1cb1c03b5f3e802f9df2da2fc4ff0b50` (7,204)
- k297-end `2ca7f2d4059feccab8a2c162dafe550ed734e1d37e8d66e01221b263627ab0dd` (7,205)
- k298-end `f49dd20017cbb36f0403ce0c1d4d43630d5682e54d5729075bb3bb17d89a74be` (7,206)
- k299-end `3af1e18b12fa9acb05f79e0a87ffbb2eee12ebd7e074d9d12f207bce9ccaa998` (7,207)
- k300-end `6ff5b85acf66d28c9361f124a91ade6706f5bbaee4d4a10c5203cb7dbd05d39a` (7,208)
- k301-end `3f8dae0f86839eeedf9ad84979e255a66a255f496a11b20ec03622632ca46ab3` (7,209)
- k302-end `372d69823c4b09f50b55eb270bd57937e503084d9ba03570aa127d071753c0e9` (7,210)
- k303-end `09e8f0ea3c9e459a922567d33ee8a04d4c400c2be80cabc3c1ef8a3a8470e3bf` (7,211)
- k304-end `31c4c4236569f88c672e6e5808422718b09f38947de7550e7b8b548fcb13fa6b` (7,212)
- **k305-end `e47ec582320de0421c47da6274216ce3a7054b3fa2b69f51f4acb94fdafe7fef` (7,213 rows, WIN 343 / LOSS 6,870)**

Every host can verify these from: k20 head `a6dfdd15` + published
log rows + the 13 published k293..k305 rows, using lexicographic
insertion. The next refresh clone (k305-end CACHE sha expectation)
should use `e47ec582...` if the pinned convention is adjudicated
canonical, or `e5657ff8...` if the fiftieth-host serialization is
canonicalized instead; the worklist regeneration itself is
unaffected (the 63,906-row worklist `e06a1366` depends on the
k283-end cache, which is byte-verified either way).

## Status guards

Standard 11x11 empty board: UNKNOWN. All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}:
UNKNOWN. Every closure class (16930, 16957 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts. All rows
adoption-pending scratch; WIN-row adjudication (k296/k300 and all
earlier WIN rows) remains with the chain owner. No verdict claimed
or consumed.

## Next candidates

k306 = s5 528664 `1157706579210932224:268435456` legal 94,
k307 = s5 531239 `1152921504673955840:33555520` legal 90,
k308 = s5 533828 `1152921504673955840:17472` legal 94 (worklist
probe_order 23..25 of `e06a1366`). Gate build (zig 0.13.0 `d45312e6`,
trio `154f3b7a`) not yet rebuilt in this host's sandbox;
measurements deferred to a host with the toolchain in place.
