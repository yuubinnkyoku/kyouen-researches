// progress65.js <out.jsonl> <e> : exact pending-work computation from slice65 records
const fs = require('fs');
const outf = process.argv[2]; const eTot = BigInt(process.argv[3]);
const doneSet = new Set(), splitMap = new Map(); let doneLeaves=0n, doneClosed=0n, doneMult=0n, doneCyc=0n, doneNodes=0n;
for (const line of fs.readFileSync(outf,'utf8').split('\n')) { const t=line.trim(); if(!t) continue; let r; try{r=JSON.parse(t)}catch(e){continue}
  if (r.type==='done' && r.complete) { doneSet.add(r.slice); doneLeaves+=BigInt(r.leaves); doneClosed+=BigInt(r.closed); doneMult+=BigInt(r.closedMultSum); doneCyc+=BigInt(r.cyclic); doneNodes+=BigInt(r.nodes); }
  else if (r.type==='split') splitMap.set(r.slice, {c0:BigInt(r.c0), c1:BigInt(r.c1)}); }
// pending = leaves of split tree not done and not split
let pendCount=0, pendC=0n; const stack=[{s:'',c:eTot}];
while (stack.length) { const w=stack.pop();
  if (doneSet.has(w.s)) { pendCount++; continue; }
  if (splitMap.has(w.s)) { const cc=splitMap.get(w.s); stack.push({s:w.s+'0',c:cc.c0}); stack.push({s:w.s+'1',c:cc.c1}); continue; }
  pendC+=w.c; pendCount++; }
// sanity: done slice c sum + pendC == eTot
let doneC=0n; for (const s of doneSet) { // recompute c of done slices by walking
  let c=null; const stack2=[{s:'',c:eTot}]; // find path
  // simpler: walk tree collecting done leaves' c
}
// walk tree once to collect done c
let doneCsum=0n; const st=[{s:'',c:eTot}];
while (st.length) { const w=st.pop();
  if (doneSet.has(w.s)) { doneCsum+=w.c; continue; }
  if (splitMap.has(w.s)) { const cc=splitMap.get(w.s); st.push({s:w.s+'0',c:cc.c0}); st.push({s:w.s+'1',c:cc.c1}); } }
console.log(JSON.stringify({mode:'progress65', file:outf, e:eTot.toString(),
  doneSlices:doneSet.size, doneC:doneCsum.toString(), doneCfrac:+(Number(doneCsum*10000n/eTot)/100).toFixed(2),
  pendSlices:pendCount, pendC:pendC.toString(), pendCfrac:+(Number(pendC*10000n/eTot)/100).toFixed(2),
  invariant: (doneCsum+pendC===eTot) ? 'OK' : 'VIOLATION',
  leaves:doneLeaves.toString(), closed:doneClosed.toString(), closedMultSum:doneMult.toString(), cyclic:doneCyc.toString(), nodes:doneNodes.toString()}));
