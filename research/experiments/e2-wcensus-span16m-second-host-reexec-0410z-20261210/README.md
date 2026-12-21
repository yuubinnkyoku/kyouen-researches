# e2 w-census span16m kit, second-host re-execution (0410z, 2026-12-10)

Second-host (sandbox host, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11 w-census kit
`research/experiments/e2-wcensus-span16m-20261209` (item K1947: the big
w-census W=33,073,696 R=44,000,000 over 66,147,393 w-values in 34
blocks, producing the 668-point census complete for spans <= 16,536,848,
the 115-span complete spectrum with 28 new spans beyond the K1944
87-span list, the 110-branch table, and the A1-A6 analysis gates).
This kit is authored by the n11 long-term lane as a cross-lane
verification (same convention as the e3, e4, e10/e11/e12, cup-products,
morse-compression, round-64 dual and round-65 morse second-host
re-execution kits); the e2 kit belongs to the s11 lane. No claims are
changed by this kit.

The e2 kit is the direct parent of the e3 foundation kit (its
e2_w_census_span16m.log is a required input of e3_neither_patterns.js)
and the base of the whole e2-e12 chain, so an independent reproduction
of e2 on a second host closes the root gap of that chain below e3.

## Method

The three script files of the e2 kit (e2_w_census_big.js,
analyze_census16m.js, build_branch_table_16m.js) were fetched
zero-transcription from main and staged in sibling layout, together
with the kit MANIFEST-sha256.txt and the published progress log. Every
staged script was verified against both its repo git blob SHA-1 and its
published MANIFEST sha256 pin before anything ran: 3/3 MATCH (see
`verify/staging-pins.txt`). The comparison references (published
analyze_census16m.log, published e2_branch_table_16m.log, published
e2_w_census_span16m.log, and the K1944 e2_w_census_1m.log input from
e2-master-equation-branches-20261209) were fetched zero-transcription
and pin-verified the same way.

## Result: full reproduction

- Main census `node scripts/e2_w_census_big.js 33073696 44000000
  2000000` x2: both passes exit 0, ~12 min wall each on a single core;
  stdout header reproduces exactly `points found: 668; divisor-square
  tests: 29333870; stage3: 2609632774`, and both passes' stdout logs
  are byte-identical to the published e2_w_census_span16m.log
  (sha256 `ef6249ba1dbf8349ff06eaa9295cb0baab75e5ad1a9d6173df26c00702f84b57`,
  equal to the published MANIFEST pin).
- Progress logs: all 34 block lines are byte-identical between pass 1,
  pass 2 and the published progress log. The only difference from the
  published progress log is the UNDICI-EHPA node warning line, whose
  `(node:<pid>)` pid differs per host/process (published pid 189, this
  host pids 3221/3647); this is environmental noise, not script
  output, and is disclosed here.
- `node scripts/analyze_census16m.js <census> <K1944 1m census> 16536848`
  x2: exit 0, byte-identical to the published analyze_census16m.log
  (sha256 `dac81d911576f56ab75a8acd41a889c585ad04a429193730ab87dcbba5dfc250`).
  All A1-A6 gates reproduce: A1 subset 420/420, A2 spectrum 115 spans /
  28 new, A3 branch equation BAD=0, A4 BAD=0, A5 expected member check
  9*13853287^2 - 10*13142382^2 = 81, A6 r-flip dichotomy table.
- `node scripts/build_branch_table_16m.js <census> <out>` x2: exit 0,
  `wrote 110 branches, 668 point rows`, byte-identical to the published
  e2_branch_table_16m.log (sha256
  `72d005a18912fd21f09c62ca6df1a8a628f2be2871b08b8e04969416a2bc5c4a`).
- Determinism is structural (no Date, no randomness, fixed sieve
  limits, fixed block order, BigInt only), so byte-identity across
  hosts is expected and confirmed. See `verify/determinism-check.txt`.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- This kit changes no claims of K1947; it strengthens its verification
  base by a second host.
- check.py / build.py were not run (no repo checkout on this host;
  disclosed per convention). The user's mount was unreachable this
  session; nothing on it was read or changed.
