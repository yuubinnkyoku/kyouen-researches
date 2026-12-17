// ---------------- driver: sample xcheck direct vs canon on tier-1 orbits ----------------
const recs = [];
for (const line of fs.readFileSync('run65-out.jsonl', 'utf8').split('\n')) {
  const t = line.trim(); if (!t) continue;
  const r = JSON.parse(t);
  if (r.complete && r.prefix === '') recs.push(r);
}
// deterministic LCG
let seed = 123456789n;
function rnd() { seed = (seed * 1103515245n + 12345n) % 2147483648n; return Number(seed % 1000000007n) / 1000000007; }
const EMAX_SAMPLE = 3000000n;
const closedPos = recs.filter(r => r.closed > 0 && BigInt(r.e) <= EMAX_SAMPLE);
const closedZero = recs.filter(r => r.closed === 0 && BigInt(r.e) <= EMAX_SAMPLE);
const hBig = recs.filter(r => r.h > 1 && BigInt(r.e) <= EMAX_SAMPLE);
const sample = [
  ...closedPos.slice(0, 40),
  ...hBig.slice(0, 15),
  ...(() => { const arr = closedZero.slice(); const out = []; while (out.length < 30 && arr.length) out.push(arr.splice(Math.floor(rnd() * arr.length), 1)[0]); return out; })(),
];
const out = { mode: 'sample-xcheck-tier1', sampled: sample.length, checks: [], pass: 0, fail: 0 };
for (const r of sample) {
  const rd = runCasePruned(65, 65, r.k, r.extras, DOM65B, { recordCyclic: true });
  const okClosed = rd.closed === r.closedMultSum;
  const okCyclic = rd.cyclic === r.cyclic;
  const okLeaves = rd.leaves >= r.leaves;
  const ok = okClosed && okCyclic && okLeaves;
  if (ok) out.pass++; else out.fail++;
  out.checks.push({ rep: r.rep, k: r.k, h: r.h, e: r.e, closedPos: r.closed > 0,
    directClosed: rd.closed, canonMultSum: r.closedMultSum, directCyclic: rd.cyclic, canonCyclic: r.cyclic,
    directLeaves: rd.leaves, canonLeaves: r.leaves, okClosed, okCyclic, okLeaves, ok });
}
out.allPass = out.fail === 0;
console.log(JSON.stringify(out, null, 1));
