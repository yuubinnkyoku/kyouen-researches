const w87 = require('./w87.js');
const b = require('./w88b.js');
const { pEval } = b._h;
let allOk = true;
for (const k of [4, 5, 6, 7]) {
  const a = b.analyze(k);
  for (const q of [11, 13, 17, 19]) {
    if (q <= k) continue;
    const log = [];
    w87.censusOne(q, k, log);
    const line = log.find(s => s.includes('PGLorbits'));
    const m = line && line.match(/PGLorbits=(\d+) PSLorbits=(\d+) Gsplit=(\d+)/);
    if (!m) { console.log(`q=${q} k=${k}: census skipped/failed: ${log.join('|')}`); continue; }
    const [ , npgl, npsl, gs ] = m.map(Number);
    const myPGL = pEval(a.pgl.polys.get(q % a.pgl.M), q).n;
    const myPSL = pEval(a.psl.polys.get(q % a.psl.M), q).n;
    const myGS = pEval(a.gs.polys.get(q % a.gs.M), q).n;
    const ok = npgl === Number(myPGL) && npsl === Number(myPSL) && gs === Number(myGS);
    if (!ok) allOk = false;
    console.log(`q=${q} k=${k}: census ${ngl0(npgl)}/${npsl}/${gs} vs polys ${myPGL}/${myPSL}/${myGS} ${ok ? 'OK' : 'MISMATCH'}`);
  }
}
function ngl0(x){return x}
console.log(allOk ? 'ALL OK' : 'MISMATCH FOUND');
