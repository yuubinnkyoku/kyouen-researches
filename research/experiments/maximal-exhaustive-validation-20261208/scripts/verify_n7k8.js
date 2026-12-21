// Independent verification of the n7 k8 complete enumeration:
// (1) every witness is safe + maximal against the independently-verified catalog
// (2) witnesses are pairwise D4-inequivalent (exactly one representative per orbit)
// (3) K1226's published configurations map into the enumerated orbit set
const fs = require('fs');
const N = 7;
const curves = JSON.parse(fs.readFileSync('output/catalog_n7.json', 'utf8')).rich.map(c => c.pts);
const d = JSON.parse(fs.readFileSync('output/maximal_n7_k8.json', 'utf8'));
const wits = d.witnesses;
function maps() {
  const fs8 = [(x,y)=>[x,y],(x,y)=>[N-1-x,y],(x,y)=>[x,N-1-y],(x,y)=>[N-1-x,N-1-y],
               (x,y)=>[y,x],(x,y)=>[N-1-y,x],(x,y)=>[y,N-1-x],(x,y)=>[N-1-y,N-1-x]];
  return fs8.map(f => { const a = new Array(N*N); for (let y=0;y<N;y++) for (let x=0;x<N;x++) { const [u,v]=f(x,y); a[x+N*y]=u+N*v; } return a; });
}
const M = maps();
const canon = w => M.map(m => JSON.stringify([...w].map(p=>m[p]).sort((a,b)=>a-b))).sort()[0];
// (1) safety + maximality
let bad = 0, nonmax = 0;
for (const w of wits) {
  const S = new Set(w);
  for (const c of curves) { let k=0; for (const p of c) if (S.has(p)) k++; if (k>=4) { bad++; break; } }
  outer: for (let p=0;p<N*N;p++) {
    if (S.has(p)) continue;
    for (const c of curves) {
      if (!c.includes(p)) continue;
      let k=0; for (const q of c) if (S.has(q)) k++;
      if (k===3) continue outer;
    }
    nonmax++; break;
  }
}
console.log('witnesses:', wits.length, 'unsafe:', bad, 'nonmaximal:', nonmax);
// (2) orbit distinctness
const seen = new Set(); let dup = 0;
for (const w of wits) { const c = canon(w); if (seen.has(c)) dup++; seen.add(c); }
console.log('distinct orbits:', seen.size, 'duplicates:', dup);
// orbit size histogram cross-check
const hist = {};
for (const w of wits) { const s = new Set([...w].map(()=>0)); const imgs = new Set(M.map(m => JSON.stringify([...w].map(p=>m[p]).sort((a,b)=>a-b)))); hist[imgs.size] = (hist[imgs.size]||0)+1; }
console.log('orbit size histogram:', JSON.stringify(hist));
// (3) K1226 configs map into our orbits
const ourOrbits = new Set(wits.map(canon));
const k1226 = {
  'n7k8-main': [17,19,22,26,27,28,30,31],
  'rot2leader': [3,6,14,19,29,34,42,45],
  'nocollin1': [10,12,15,20,25,27,42,45],
  'nocollin2': [10,12,14,23,39,40,45,46]
};
for (const [name, x] of Object.entries(k1226)) console.log(name, 'in our orbit set:', ourOrbits.has(canon(x)));
console.log(bad===0 && nonmax===0 && dup===0 ? 'ALL INDEPENDENT CHECKS PASS' : 'CHECKS FAILED');
