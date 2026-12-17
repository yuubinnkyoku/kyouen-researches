# Mutation spot tests (session 1015z, target Q=118 s=81, single full-range chunk)

Baseline: `node config_enum_chunk.js --q0 118 --s 81 --uxlo 1 --uxhi 81`
→ `{pairs: 90332172, survivors: 2695832, denomExactScans: 306985, circles: 54}`,
min(minSpan5) over circles = **78** (= first(118)−1).

All three mutations are single-line `sed` diffs of the published
`config_enum_chunk.js` (documented here; full mutated sources are
regenerable with the exact sed commands below):

## MUT-A: denominator check removed (denomExact always true)

```sh
sed 's/return gcd(gcd(rx, ry), q0) === 1;/return true;/' config_enum_chunk.js > mutA_denom.js
node mutA_denom.js --q0 118 --s 81 --uxlo 1 --uxhi 81
```

Result: `denomExactScans: 1342161` (vs 306985), `circles: 78082` (vs 54),
runtime 14.5s (vs 2.5s), JSON output 41 MB (vs 300 KB). **KILL** — the
denominator-exactness filter is load-bearing; without it circles with
non-reduced denominators flood the result and minSpan5 is meaningless.

## MUT-B: subset span uses min instead of max

```sh
sed 's/const sp = Math.max(maxx - minx, maxy - miny);/const sp = Math.min(maxx - minx, maxy - miny);/' config_enum_chunk.js > mutB_span.js
node mutB_span.js --q0 118 --s 81 --uxlo 1 --uxhi 81
```

Result: circle count unchanged (54, expected — admission unchanged) but
min(minSpan5) = **69 ≠ 78**. **KILL** — detected by any downstream span
check (V5 of verify_first_even.py compares the subset span against the
reported minSpan5).

## MUT-C: subset span off-by-one (+1)

```sh
sed 's/const sp = Math.max(maxx - minx, maxy - miny);/const sp = Math.max(maxx - minx, maxy - miny) + 1;/' config_enum_chunk.js > mutC_spanoff.js
node mutC_spanoff.js --q0 118 --s 81 --uxlo 1 --uxhi 81
```

Result: min(minSpan5) = **79 ≠ 78**. **KILL** — same detection path as
MUT-B.

Verdict: 3/3 KILL. The published enumerator was additionally
mutation-tested in the 0130z/0230z/0315z sessions (6/6, spot 3/3, 4/4
KILL on the same code paths).
