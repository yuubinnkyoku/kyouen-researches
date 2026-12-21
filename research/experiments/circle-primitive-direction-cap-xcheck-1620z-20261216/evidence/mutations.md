MUT (external, scratch copies only; published kit untouched; each run in isolated
scripts/+output/ dirs because the verifier writes ../output/log.json)

m1: sed 's/n0P === 118, { n0P, expected: 118 }/n0P === 117, { n0P, expected: 117 }/'
  -> rc=1, allPass=false, failed checks: [CHK-THRESH-P-PIN]   DETECTED
m2: sed 's/const B_NUM = 122901n/const B_NUM = 122900n/'
  -> rc=1, allPass=false, failed checks: [CHK-CONST-B, CHK-K2529-CROSS-MIN]   DETECTED
m3: sed 's/exh.totalCircles === 633708/exh.totalCircles === 633707/'
  -> rc=1, allPass=false, failed checks: [CHK-CIRCLE-EXH-COUNT-K2529]   DETECTED

3/3 detected. The kit's internal CHK-MUT (6 mutations) also passed in each X1 rerun.
Operational note: the first mutation attempt ran the mutated scripts in a flat dir,
so all three wrote to the same ../output/log.json and clobbered the X1 artifact;
X1 log.json was restored from the fetched stage copy (md5 re-verified ee9c63e9...)
before the isolated rerun recorded here.
