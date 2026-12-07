// exact arrangement count for decide_2bm_v4 (replicates generator + sw symmetry + budget precheck)
const b = parseInt(process.argv[2]), m = parseInt(process.argv[3]), T = parseInt(process.argv[4]);
const U = 2*m-3, R = 2*b;
let total = 0, kept = 0;
const byType = {};
function* arrangements() {
  for (let t3 = 0; t3 <= R; t3++) {
    for (let t2 = 0; t2 + t3 <= R; t2++) {
      for (let t1 = 0; t3 + t2 + t1 <= R; t1++) {
        if (3*t3 + 2*t2 + t1 !== T) continue;
        if (3*t3 + t2 > U) continue;
        const idx = []; for (let i = 0; i < R; i++) idx.push(i);
        const combos = (n, k) => { const res = []; const rec = (start, cur) => { if (cur.length === k) { res.push(cur.slice()); return; } for (let i = start; i < n; i++) { cur.push(i); rec(i+1, cur); cur.pop(); } }; rec(0, []); return res; };
        for (const rows3 of combos(R, t3)) {
          const r3 = new Set(rows3);
          const rest = idx.filter(i => !r3.has(i));
          for (const rows2 of combos(rest.length, t2)) {
            const r2 = new Set(rows2.map(i => rest[i]));
            const rest2 = rest.filter(i => !r2.has(i));
            for (const rows1 of combos(rest2.length, t1)) {
              const r1 = new Set(rows1.map(i => rest2[i]));
              const arr = new Array(R).fill(0);
              for (const i of r3) arr[i] = 3;
              for (const i of r2) arr[i] = 2;
              for (const i of r1) arr[i] = 1;
              yield arr;
            }
          }
        }
      }
    }
  }
}
for (const arr of arrangements()) {
  total++;
  const sw = arr.slice(b).concat(arr.slice(0, b));
  let cmp = 0;
  for (let i = 0; i < R && cmp === 0; i++) cmp = arr[i] - sw[i];
  if (cmp < 0) continue;
  kept++;
  const sig = arr.slice().sort((x,y)=>y-x).join('');
  byType[sig] = (byType[sig]||0)+1;
}
console.log(JSON.stringify({box:[2,b,m], target:T, total_patterns: total, kept_after_sw: kept, byType}, null, 1));
