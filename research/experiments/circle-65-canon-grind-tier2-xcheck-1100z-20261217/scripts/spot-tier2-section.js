// ---------------- spot-tier2 driver (appended) ----------------
const planPath = 'plan65.jsonl', outPath = 'run65-out.jsonl';
const plan = [];
for (const line of require('fs').readFileSync(planPath, 'utf8').split('\n')) { const t = line.trim(); if (t) plan.push(JSON.parse(line)); }
const recs = new Map();
for (const line of require('fs').readFileSync(outPath, 'utf8').split('\n')) {
  const t = line.trim(); if (!t) continue; const r = JSON.parse(t);
  if (r.complete && r.prefix === '') recs.set(r.rep, r);
}
// delta = plan rows 70035..70540 (tier-2 completion of this session)
const delta = plan.slice(70035, 70541);
const byE = delta.slice().sort((a, b) => (BigInt(a.e) < BigInt(b.e) ? -1 : BigInt(a.e) > BigInt(b.e) ? 1 : 0));
const picks = [];
for (const row of byE.slice(0, 10)) picks.push(row.rep);
// deterministic LCG for 2 random picks
let s = 20261217;
const rnd = () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
for (let i = 0; i < 2; i++) picks.push(delta[Math.floor(rnd() * delta.length)].rep);
const out = [];
for (const rep of picks) {
  const row = plan.find(r => r.rep === rep);
  const rec = recs.get(rep);
  if (!rec) { out.push({ rep, error: 'no record' }); continue; }
  const rd = runCasePruned(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true });
  const agree = rd.closed === rec.closedMultSum && rd.cyclic === rec.cyclic;
  out.push({ rep, k: row.k, h: row.h, e: row.e, directClosed: rd.closed, directCyclic: rd.cyclic,
    canonClosed: rec.closed, canonClosedMultSum: rec.closedMultSum, canonCyclic: rec.cyclic, agree });
  console.error(JSON.stringify(out[out.length - 1]));
}
console.log(JSON.stringify({ mode: 'spot-tier2', cases: out, allAgree: out.every(o => o.agree) }, null, 1));
