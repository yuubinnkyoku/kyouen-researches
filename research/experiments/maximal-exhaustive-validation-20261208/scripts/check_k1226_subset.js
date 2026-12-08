// Check that all 331 K1226 bounded-census leaders lie in our 3722-orbit enumeration.
const fs = require('fs');
const N = 7;
function maps() {
  const fs8 = [(x,y)=>[x,y],(x,y)=>[N-1-x,y],(x,y)=>[x,N-1-y],(x,y)=>[N-1-x,N-1-y],
               (x,y)=>[y,x],(x,y)=>[N-1-y,x],(x,y)=>[y,N-1-x],(x,y)=>[N-1-y,N-1-x]];
  return fs8.map(f => { const a = new Array(N*N); for (let y=0;y<N;y++) for (let x=0;x<N;x++) { const [u,v]=f(x,y); a[x+N*y]=u+N*v; } return a; });
}
const M = maps();
const canon = w => M.map(m => JSON.stringify([...w].map(p=>m[p]).sort((a,b)=>a-b))).sort()[0];
const ours = new Set(JSON.parse(fs.readFileSync('output/maximal_n7_k8.json','utf8')).witnesses.map(canon));
const theirs = JSON.parse(fs.readFileSync('output/k1226_leaders.json','utf8'));
let inOurs = 0; const missing = [];
for (const t of theirs) { if (ours.has(canon(t))) inOurs++; else missing.push(t); }
console.log('K1226 leaders:', theirs.length, 'contained in our orbits:', inOurs, 'missing:', missing.length);
if (missing.length) console.log('MISSING:', JSON.stringify(missing.slice(0,5)));
console.log(inOurs === theirs.length ? 'SUBSET CHECK PASS: all 331 K1226 leaders are in the 3722-orbit enumeration' : 'SUBSET CHECK FAILED');
