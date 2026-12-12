'use strict';
// Search tilings of the induction block [2B-2, 2B+9] (12 values) into 4
// realizable triples with vertices in [0, B+5], for B = 3,9,15,...,45.
// Goal: find a vertex-offset pattern (relative to B) that works for ALL B.
const fs = require('fs');
function validTriple(v1,v2,v3,b){ // b = B+6 here (vertex max = B+5)
  if (v1+v3-v2 <= 0 || (v1+v3-v2)%2!==0) return null;
  const y2=(v1+v3-v2)/2; if (y2<1) return null;
  const y1=v1-y2; if (y1<0||y1>=y2) return null;
  const y3=v3-y2; if (y3<=y2||y3>b-1) return null;
  return {y1,y2,y3};
}
function enumerate(B){
  const b = B+6, lo = 2*B-2, hi = 2*B+9;
  const vals = []; for (let v=lo; v<=hi; v++) vals.push(v);
  const used = new Set(); const trips = []; const all = [];
  function dfs(){
    if (trips.length===4){ all.push(trips.map(t=>t.slice())); return; }
    let m = null; for (const v of vals) if (!used.has(v)) { m=v; break; }
    if (m==null) return;
    for (const v2 of vals){ if (v2<=m||used.has(v2)) continue;
      for (const v3 of vals){ if (v3<=v2||used.has(v3)) continue;
        const g = validTriple(m,v2,v3,b); if (!g) continue;
        used.add(m); used.add(v2); used.add(v3); trips.push([[m,v2,v3],[g.y1,g.y2,g.y3]]);
        dfs();
        trips.pop(); used.delete(m); used.delete(v2); used.delete(v3);
      }
    }
  }
  dfs();
  return all;
}
const results = {};
for (const B of [3,9,15,21,27,33,39,45]){
  const tilings = enumerate(B);
  results[B] = tilings.length;
  // offset signature: vertices minus B
  const sigs = new Set();
  for (const t of tilings){
    sigs.add(t.map(x=>x[1].map(y=>y-B).join(',')).join('|'));
  }
  if (B===3||B===9) console.log(`B=${B}: ${tilings.length} tilings; sample:`, JSON.stringify(tilings[0]));
  else console.log(`B=${B}: ${tilings.length} tilings`);
  fs.writeFileSync(`output/blocktilings_B${B}.json`, JSON.stringify({B, count: tilings.length, first: tilings.slice(0,5)}, null, 1));
}
// common offset signatures across all B
const common = new Set();
let first = true;
for (const B of [3,9,15,21,27,33,39,45]){
  const tilings = enumerate(B);
  const sigs = new Set(tilings.map(t=>t.map(x=>x[1].map(y=>y-B).join(',')).sort().join('|')));
  if (first){ for (const s of sigs) common.add(s); first=false; }
  else for (const s of [...common]) if (!sigs.has(s)) common.delete(s);
}
console.log('common offset signatures across all B:', common.size);
let i=0; for (const s of common){ console.log('SIG:', s); if (++i>=6) break; }
