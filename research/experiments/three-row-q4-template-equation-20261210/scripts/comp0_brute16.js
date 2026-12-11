// brute_comp0b.js — M=16 拡張 + comp0 トリプルのパターン記録
function concyclic211(doubleRow, p, q, s1, s2) {
  const P = p + q, pq = p * q;
  if (doubleRow === 0) return s2*s2 - P*s2 + 2*P*s1 - 2*s1*s1 - pq + 2 === 0;
  if (doubleRow === 1) return s1*s1 + s2*s2 - P*s1 - P*s2 + 2*pq + 2 === 0;
  return s1*s1 - P*s1 + 2*P*s2 - 2*s2*s2 - pq + 2 === 0;
}
function atomsOf(rows) {
  const atoms = [];
  const sums = rows.map(r => r[0] + r[1]);
  for (const [i,j] of [[0,1],[0,2],[1,2]]) {
    if (sums[i] === sums[j]) atoms.push({mask:(1<<(2*i))|(1<<(2*i+1))|(1<<(2*j))|(1<<(2*j+1)), n220:1});
  }
  for (let d = 0; d < 3; d++) {
    const others = [0,1,2].filter(r => r !== d);
    const [lo,hi] = others[0] < others[1] ? others : [others[1], others[0]];
    for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) {
      if (concyclic211(d, rows[d][0], rows[d][1], rows[lo][a], rows[hi][b]))
        atoms.push({mask:(1<<(2*d))|(1<<(2*d+1))|(1<<(2*lo+a))|(1<<(2*hi+b)), n220:0, d});
    }
  }
  return atoms;
}
const FULL = 0b111111;
function main() {
  const M = parseInt(process.env.M || '16', 10);
  const comp0ByEq = { all: new Map(), one: new Map(), zero: new Map() };
  const onePairComp0 = [];
  let unions = 0;
  for (let x0 = 0; x0 < M; x0++) for (let x1 = x0+1; x1 < M; x1++)
  for (let y0 = 0; y0 < M; y0++) for (let y1 = y0+1; y1 < M; y1++)
  for (let z0 = 0; z0 < M; z0++) for (let z1 = z0+1; z1 < M; z1++) {
    const rows = [[x0,x1],[y0,y1],[z0,z1]];
    unions++;
    const atoms = atomsOf(rows);
    // comp0 トリプル（全 211）被覆
    let c0 = 0; const pats = new Map();
    const n = atoms.length;
    for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) {
      if (atoms[i].n220 || atoms[j].n220 || atoms[k].n220) continue;
      const u = atoms[i].mask | atoms[j].mask | atoms[k].mask;
      if ((u & FULL) === FULL) {
        c0++;
        const dc = [atoms[i].d, atoms[j].d, atoms[k].d].sort().join('');
        pats.set(dc, (pats.get(dc)||0)+1);
      }
    }
    if (c0 === 0) continue;
    const sums = rows.map(r => r[0]+r[1]);
    const eq = (sums[0]===sums[1] && sums[1]===sums[2]) ? 'all' :
               (sums[0]===sums[1]||sums[1]===sums[2]||sums[0]===sums[2]) ? 'one' : 'zero';
    const key = JSON.stringify(rows.map(r=>r.slice().sort((a,b)=>a-b)));
    if (!comp0ByEq[eq].has(key)) comp0ByEq[eq].set(key, {rows: rows.map(r=>r.slice()), pats: [...pats]});
    if (eq === 'one') onePairComp0.push({rows, sums, pats: [...pats]});
  }
  console.log(`M=${M} unions=${unions}`);
  for (const eq of ['all','one','zero']) {
    console.log(`comp0-hosting ${eq}-pair classes: ${comp0ByEq[eq].size}`);
    let cnt = 0;
    for (const [k, v] of comp0ByEq[eq]) {
      if (eq !== 'all' && cnt++ < 12) console.log('   ', JSON.stringify(v.rows), 'pats', JSON.stringify(v.pats));
    }
  }
  // zero-pair のパターン集計
  const patHist = new Map();
  for (const [k, v] of comp0ByEq.zero) for (const [p, c] of v.pats) patHist.set(p, (patHist.get(p)||0)+1);
  console.log('zero-pair comp0 patterns:', JSON.stringify([...patHist]));
}
main();
