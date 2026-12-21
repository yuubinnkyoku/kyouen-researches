// enum_2del4add_2813.js — COMPLETE pure misses-2 (2 del + K add) neighborhood enumeration in B(2,8,13).
// For each removed pair {r1,r2} ⊆ base: DFS over all Sum2-feasible add-sets of size K = T-(|base|-2)
// from catalog\base (PURE shell: re-adds of r1,r2 excluded — misses-0/1 shells already published K1901/K1905).
// Safe ⇒ Sum2-clean (K1755), so this enumeration is complete for the neighborhood |base\S|=2.
// Resume: per-removal-pair JSONL append; done pairs skipped on restart.
'use strict';
const fs = require('fs');
const witFile = process.argv[2], tag = process.argv[3], T = parseInt(process.argv[4]);
const budgetMs = parseInt(process.argv[5] || '2700000');
const cat = JSON.parse(fs.readFileSync(process.argv[6] || 'cat_2_8_13.json','utf8'));
const [a,b,m] = cat.box; const N = cat.n_points; const U = 2*m-3;
const BASE = JSON.parse(fs.readFileSync(witFile,'utf8')).witness;
const inW = new Uint8Array(N); for(const p of BASE) inW[p]=1;
const K = T - (BASE.length - 2);
const rowOf=p=>(p%2)*b+((p>>1)%b), zOf=p=>Math.floor(p/(2*b));
const quadIdx = Array.from({length:N},()=>[]);
cat.quads.forEach((q,qi)=>q.forEach(p=>quadIdx[p].push(qi)));
function pairSums(zs){const o=[];for(let i=0;i<zs.length;i++)for(let j=i+1;j<zs.length;j++)o.push(zs[i]+zs[j]);return o;}
const outJsonl = `enum_2d4a_${tag}.pairs.jsonl`;
const doneSet = new Set();
if (fs.existsSync(outJsonl)) for (const line of fs.readFileSync(outJsonl,'utf8').split('\n')) {
  if (!line.trim()) continue; try { doneSet.add(JSON.parse(line).rm.join(',')); } catch(e){}
}
let gFeas=0, gMinViol=1e9, nWit=0, dump=[];
const t0=Date.now();
const out = { write: (s)=>fs.appendFileSync(outJsonl, s) };
const pairs=[];
for(let i1=0;i1<BASE.length;i1++)for(let i2=i1+1;i2<BASE.length;i2++)pairs.push([BASE[i1],BASE[i2]]);
let done=0;
for(const rm of pairs){
  const key=rm.join(',');
  if(doneSet.has(key)){done++;continue;}
  if(Date.now()-t0>budgetMs){process.stderr.write(`BUDGET stop at ${done}/${pairs.length} pairs\n`);break;}
  const base=BASE.filter(x=>x!==rm[0]&&x!==rm[1]);
  const inB=new Uint8Array(N); for(const p of base) inB[p]=1;
  const rows=Array.from({length:2*b},()=>[]);
  for(const p of base) rows[rowOf(p)].push(zOf(p));
  const wSums=new Set(); for(const r of rows) for(const s of pairSums(r)) wSums.add(s);
  const qc=new Int32Array(cat.quads.length);
  for(const p of base) for(const qi of quadIdx[p]) qc[qi]++;
  let feasible=0, minViol=1e9; const wits=[];
  const chosen=[];
  function sumsOkWith(p, usedSums){
    const r=rowOf(p), z=zOf(p); const ns=[];
    for(const zz of rows[r]) { const s=z+zz; if(s>U) return null; ns.push(s); }
    for(const cp of chosen) if(rowOf(cp)===r){ const s=z+zOf(cp); if(s>U) return null; ns.push(s); }
    for(const s of ns){ if(usedSums.has(s)||wSums.has(s)) return null; }
    const u=new Set(usedSums); for(const s of ns) u.add(s);
    return u;
  }
  function violOf(pts){
    let viol=0; const seen=new Set();
    for(const p of pts) for(const qi of quadIdx[p]){
      if(seen.has(qi)) continue; seen.add(qi);
      const q=cat.quads[qi]; let ac=0;
      for(const x of q) if(pts.includes(x)) ac++;
      if(qc[qi]+ac===4) viol++;
    }
    return viol;
  }
  function dfs(start, usedSums){
    if(chosen.length===K){
      feasible++;
      const pts=[...chosen];
      const v=violOf(pts);
      if(v<minViol) minViol=v;
      if(v===0) wits.push([...base,...pts].sort((x,y)=>x-y));
      else if(v<=2 && dump.length<4000) dump.push({rm:[...rm], add:pts.slice().sort((x,y)=>x-y), viol:v});
      return;
    }
    for(let p=start;p<N;p++){
      if(inW[p]) continue; // pure shell: skip ALL base points incl. removed r1,r2 (no re-adds)
      const r=rowOf(p);
      let inRow=0; for(const cp of chosen) if(rowOf(cp)===r) inRow++;
      if(rows[r].length+inRow+1>3) continue;
      const u=sumsOkWith(p, usedSums);
      if(u===null) continue;
      chosen.push(p); dfs(p+1, u); chosen.pop();
    }
  }
  dfs(0, new Set());
  gFeas+=feasible; if(minViol<gMinViol) gMinViol=minViol; nWit+=wits.length;
  out.write(JSON.stringify({rm, feasible, minViol, n_wit:wits.length})+"\n");
  for(const w of wits){ fs.writeFileSync(`enum_2d4a_${tag}_WITNESS_${rm.join('_')}.json`, JSON.stringify({box:cat.box, target:T, witness:w, rm, note:'SAFE SET FOUND — verify with witness_check.py immediately'},null,1)); }
  done++;
  if(done%16===0){ const el=((Date.now()-t0)/1000)|0; process.stderr.write(`prog pairs=${done}/${pairs.length} feas=${gFeas} minViol=${gMinViol} wit=${nWit} t=${el}s\n`); }
}

fs.writeFileSync(`enum_2d4a_${tag}.dump.json`, JSON.stringify(dump));
// aggregate from JSONL (authoritative across resumes)
let totFeas=0, totWit=0, gMin=Infinity, nLines=0;
for (const line of fs.readFileSync(outJsonl,'utf8').split('\n')) {
  if (!line.trim()) continue; const o=JSON.parse(line); nLines++;
  totFeas+=o.feasible; totWit+=o.n_wit; if(o.minViol<gMin) gMin=o.minViol;
}
const summary={box:cat.box, base:witFile, base_n:BASE.length, target:T, neighborhood:'2del+Kadd-pure (misses-2)', K,
  pairs_total:pairs.length, pairs_recorded:nLines, pairs_this_run:done,
  total_feasible:totFeas, global_min_viol:gMin===Infinity?null:gMin, witnesses:totWit, elapsed_s:((Date.now()-t0)/1000)|0,
  complete: nLines===pairs.length};
fs.writeFileSync(`enum_2d4a_${tag}.json`, JSON.stringify(summary,null,1));
console.log(JSON.stringify(summary));