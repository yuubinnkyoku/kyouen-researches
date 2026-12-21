const fs = require('fs');
let src = fs.readFileSync('w74.js','utf8');
const cut = src.indexOf('// ---------- census');
eval(src.slice(0, cut).replace(/const fs = require\('fs'\);/,'').replace(/'use strict';/,''));
function analyze(p, n, p0) {
  const F = buildGF(p,n); const G = buildGroup(F); const NP = G.NP;
  const sets = new Map(); let n6 = 0, pairs = 0;
  for (let i = 0; i < G.els.length; i++) if (G.orders[i] === 6) {
    n6++;
    const P = G.els[i].perm; const done = new Uint8Array(NP);
    for (let s = 0; s < NP; s++) { if (done[s]) continue; let x=s,len=0; const o=[]; while(!done[x]){done[x]=1;o.push(x);x=P[x];len++;} if (len===6) { pairs++; const k=o.slice().sort((a,b)=>a-b).join(','); if (!sets.has(k)) sets.set(k, true); } }
  }
  // stab profile for ALL 6-cycle sets (limit work: for q=49, 9800 sets x |G| = heavy; sample stab for 200)
  const keys = [...sets.keys()].map(k => k.split(',').map(Number));
  const sample = keys.length <= 200 ? keys : keys.filter((_,i)=>i % Math.ceil(keys.length/200) === 0);
  const stabs = new Map();
  for (const S of sample) {
    const mask = new Uint8Array(NP); for (const s of S) mask[s]=1;
    let cnt = 0, has6 = 0;
    for (let i = 0; i < G.els.length; i++) { const Q = G.els[i].perm; let ok=true; for (const s of S) if (!mask[Q[s]]) {ok=false;break;} if (ok) { cnt++; if (G.orders[i]===6) has6++; } }
    const key = `${cnt}|${has6}`; stabs.set(key, (stabs.get(key)||0)+1);
  }
  console.log(`q=${F.q}: order6 els=${n6} pairs=${pairs} distinct 6-cycle sets=${keys.length} stabProfiles(sample ${sample.length})=${JSON.stringify([...stabs])}`);
}
// usage: node w74_sixcycle.js [p n] — 6-cycle family identification
const args = process.argv.slice(2);
if (args.length >= 2) analyze(Number(args[0]), Number(args[1]));
else { analyze(5,2); analyze(7,2); }
analyze(7,2,7);