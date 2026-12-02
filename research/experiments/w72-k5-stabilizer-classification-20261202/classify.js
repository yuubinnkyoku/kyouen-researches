// w72 classify.js — k=5 stabilizer-type census verification over w71 leg outputs.
// Fast lane w72 (2026-12-02). Parses outputs/w71_leg_<q>.txt orbit rows (k=5),
// infers the abstract stabilizer type from the element-order profile + fp map,
// and checks:
//   (A) TYPE-IN-LIST   : every inferred type belongs to the allowed list of
//                        Theorem 5T: {T1, C2, C3, C4, C5, V4, S3, D5, A4, F20, A5}
//                        (no S4/D4/C6/or>=6 elements ever appear).
//   (B) SPLIT-PREDICT  : split prediction from Theorem 5S:
//                          |Stab| odd            -> split
//                          only-order-2 types    -> split iff q === 1 mod 4
//                          order-4 types (C4,F20)-> split iff q === 1 mod 8
//                          A5                    -> split iff q === 1 mod 4
//                        equals the observed per-orbit split flag.
//   (C) OCCUR-CONGR    : occurrence congruences of the observed types:
//                          C4, F20       -> 4 | q-1 (ord-4 element split semisimple)
//                          F20 (p!=5)    -> 20 | q-1 (C4 acting faithfully on split C5)
//                          S3, A4        -> 3 | q-1 or char 3 (ord-3 element)
//                          D5, C5, F20, A5 -> 5 | q^2-1 or char 5
//                          A5            -> 3 | q-1 and 5 | q^2-1
//   (D) NOSPLIT-INV    : no k=5 orbit row contains an fp=0 even-order element:
//                        aggregate fp map has key "0" only if all even-order
//                        elements... (approximate aggregate check: for odd-order
//                        profiles only, i.e. types C3/C5 where fp 0 is allowed
//                        for nonsplit semisimple odd order). Concretely: for
//                        types containing order-2 or order-4 elements, the
//                        fp map must not contain fp=0 (nonsplit involutions /
//                        nonsplit order-4 elements cannot stabilize an odd set).
//   (E) K7-ODD-LEMMA (spot): k=7 orbit rows (odd set) — every even-order element
//                        in the allowed list must be split semisimple: aggregate
//                        fp maps of rows whose orders contain "2","4","6" must not
//                        contain fp=0 UNLESS char 3 with order-3 unipotents
//                        (pattern 1+3+3 has fp=1 but fp=0 would still be even
//                        order). We check: rows with even orders and fp containing
//                        "0" are flagged; expected none.
// Usage: node classify.js            (scans outputs/w71_leg_*.txt in cwd)
'use strict';
const fs = require('fs');

const TYPE_OF_PROFILE = {}; // profile key -> type name
function profileKey(orders){ return Object.keys(orders).sort((a,b)=>a-b).map(o=>o+':'+orders[o]).join(','); }
// (profile, char, fp of order-5 elements) -> type
function inferType(orders, q, fpMap){
  const k = profileKey(orders);
  switch(k){
    case '1:1': return 'T1';
    case '1:1,2:1': return 'C2';
    case '1:1,3:2': return 'C3';
    case '1:1,2:1,4:2': return 'C4';
    case '1:1,5:4': return 'C5';
    case '1:1,2:3': return 'V4';
    case '1:1,2:3,3:2': return 'S3';
    case '1:1,2:5,5:4': return 'D5';
    case '1:1,2:3,3:8': return 'A4';
    case '1:1,2:5,4:10,5:4': return 'F20';
    case '1:1,2:15,3:20,5:24': return 'A5';
    default: return 'UNKNOWN('+k+')';
  }
}
function predictSplit(type, q){
  if (q % 2 === 0) return 0; // PSL = PGL
  switch(type){
    case 'T1': case 'C3': case 'C5': return 1; // odd order
    case 'C2': case 'V4': case 'S3': case 'D5': case 'A4': case 'A5': return (q % 4 === 1) ? 1 : 0;
    case 'C4': case 'F20': return (q % 8 === 1) ? 1 : 0;
    default: return null;
  }
}
function maxEvenOrder(orders){ let m=0; for(const o of Object.keys(orders)) if(+o%2===0) m=Math.max(m,+o); return m; }

// parse leg files
const dir = 'outputs';
const files = fs.readdirSync(dir).filter(f=>/^w71_leg_(\d+)\.txt$/.test(f)).sort((a,b)=>legQ(a)-legQ(b));
function legQ(f){ return +f.match(/^w71_leg_(\d+)\.txt$/)[1]; }
const results = [];
let curQ = null, curP = null;
for(const f of files){
  const q = legQ(f);
  const txt = fs.readFileSync(dir+'/'+f, 'utf8');
  const lines = txt.split('\n');
  for(const ln of lines){
    let m = ln.match(/^q=(\d+) p=(\d+) k=(\d+) /);
    if(m){ curQ = +m[1]; curP = +m[2]; }
    m = ln.match(/^   orbit stab=(\d+) stabPSL=(\d+) split=(\d+) count=(\d+) orders=(\{.*\}) fp=(\{.*\}) rep=(\[[^\]]*\])/);
    if(!m) continue;
    const stab=+m[1], stabPSL=+m[2], split=+m[3], count=+m[4];
    const orders=JSON.parse(m[5]); const fpMap=JSON.parse(m[6]);
    const kMatch = txt.slice(0, txt.indexOf(ln)).match(/k=(\d+) \|PGL\|/g);
    // find the k for this row: track last "q=.. p=.. k=.." header
    const hdr = txt.slice(0, txt.indexOf(ln)).match(/q=(\d+) p=(\d+) k=(\d+) \|PGL\|/g);
    const k = hdr ? +hdr[hdr.length-1].match(/k=(\d+)/)[1] : 0;
    results.push({q, k, stab, stabPSL, split, count, orders, fpMap, rep:m[7], leg:f});
  }
}
const k5 = results.filter(r=>r.k===5);
const k7 = results.filter(r=>r.k===7);
console.log('parsed rows: total='+results.length+' k5='+k5.length+' k7='+k7.length);

// ---- checks ----
let fails = 0;
const tally = {}; // q -> {type: {n, splitSum, predSplit}}
for(const r of k5){
  const type = inferType(r.orders, r.q, r.fpMap);
  const pred = predictSplit(type, r.q);
  const q = r.q;
  if(!tally[q]) tally[q]={};
  if(!tally[q][type]) tally[q][type]={n:0, obsSplit:0, predSplit:pred, stab:r.stab};
  tally[q][type].n++; tally[q][type].obsSplit += r.split;
  if(tally[q][type].flavor===undefined){
    let fl='';
    if(r.orders['5']!==undefined){
      const n5=r.orders['5'];
      if((r.fpMap['1']||0)>=n5) fl='C5unip'; else if((r.fpMap['0']||0)>=n5) fl='C5nonsplit'; else if((r.fpMap['2']||0)>=n5) fl='C5split';
    }
    if(r.orders['3']!==undefined && r.q%3===0 && (r.fpMap['1']||0)>=r.orders['3']) fl=(fl?fl+'+':'')+'C3unip';
    else if(r.orders['3']!==undefined && !fl) fl='';
    tally[q][type].flavor=fl;
  }
  // (A) type in list
  if(type.startsWith('UNKNOWN')){ fails++; console.log('FAIL type-not-in-list q='+q+' profile='+profileKey(r.orders)); }
  // (B) split prediction
  if(pred !== null && pred !== r.split){ fails++; console.log('FAIL split-predict q='+q+' type='+type+' pred='+pred+' obs='+r.split); }
  if(pred !== null && pred !== null && r.stabPSL !== (r.split ? r.stab : r.stab/2) && r.stab !== 1){ /* stabPSL consistency already in w71 hom */ }
  // (C) occurrence congruences
  const p = r.fpMap && Object.keys(r.fpMap).length ? primeOf(q) : primeOf(q);
  function assert(c, msg){ if(!c){ fails++; console.log('FAIL occur q='+q+' type='+type+' '+msg); } }
  if(type==='C4'||type==='F20') assert((q-1)%4===0, 'needs 4|q-1');
  if(type==='F20' && q%5!==0) assert((q-1)%20===0, 'needs 20|q-1 (semisimple C5)');
  if(type==='S3'||type==='A4') assert((q-1)%3===0 || q%3===0, 'needs 3|q-1 or char 3');
  if(['D5','C5','F20','A5'].includes(type)) assert((q*q-1)%5===0 || q%5===0, 'needs 5|q^2-1 or char 5');
  if(type==='A5') assert((q-1)%3===0 && ((q*q-1)%5===0), 'A5 needs 3|q-1 and 5|q^2-1');
  // (D) Lemma O1 aggregate consistency (odd k): every even-order element is split
  //     semisimple (fp=2), fp=0 only for odd-order elements:
  //       count(fp=2) >= #even-order elements, count(fp=0) <= #odd-order > 1.
  //     For C2/V4 additionally the fp map must be exactly {"2": #involutions}.
  const evenN = Object.keys(r.orders).filter(o=>+o>1 && +o%2===0).reduce((s,o)=>s+r.orders[o],0);
  const oddN = Object.keys(r.orders).filter(o=>+o>1 && +o%2===1).reduce((s,o)=>s+r.orders[o],0);
  const fp2 = r.fpMap['2']||0, fp0 = r.fpMap['0']||0;
  if(fp2 < evenN){ fails++; console.log('FAIL lemmaO1-fp2 q='+q+' type='+type+' fp2='+fp2+' < evenOrder='+evenN+' fp='+JSON.stringify(r.fpMap)); }
  if(fp0 > oddN){ fails++; console.log('FAIL lemmaO1-fp0 q='+q+' type='+type+' fp0='+fp0+' > oddOrder='+oddN+' fp='+JSON.stringify(r.fpMap)); }
  const fpNoId = {}; for(const key of Object.keys(r.fpMap)){ const v=+key; if(!(v===q+1 && r.fpMap[key]===1)) fpNoId[key]=r.fpMap[key]; }
  if((type==='C2'||type==='V4') && (Object.keys(fpNoId).length!==1 || !fpNoId['2'])){ fails++; console.log('FAIL lemmaO1-involution-only q='+q+' type='+type+' fp='+JSON.stringify(r.fpMap)); }
}
function primeOf(q){ let p=2; while(q%p!==0)p++; return p; }

// (E) k=7 spot lemma
for(const r of k7){
  const evenN = Object.keys(r.orders).filter(o=>+o>1 && +o%2===0).reduce((s,o)=>s+r.orders[o],0);
  const oddN = Object.keys(r.orders).filter(o=>+o>1 && +o%2===1).reduce((s,o)=>s+r.orders[o],0);
  const fp2 = r.fpMap['2']||0, fp0 = r.fpMap['0']||0;
  if(fp2 < evenN || fp0 > oddN){ fails++; console.log('FAIL k7 lemmaO1 q='+r.q+' orders='+JSON.stringify(r.orders)+' fp='+JSON.stringify(r.fpMap)); }
}

// ---- check (F): Theorem E predicted orbit counts per type ----
//   S3-orbits  = [3|q-1]
//   D5-orbits  = [5|q-1] + [5|q+1]
//   F20-orbits = [char5]
//   C4-orbits  = [4|q-1][char!=5]
//   C2-orbits  = (q-3)/4 - [3|q-1] - [5|q-1] - [5|q+1] - [char5]/2 - C4/2
//   T1-orbits  = orbitsPGL - (q-3)/4 - [char5]/2 - C4/2
function theoremE(q, nPGL){
  const char5 = (q%5===0);
  const c4 = ((q-1)%4===0 && !char5) ? 1 : 0;
  const s3 = ((q-1)%3===0)?1:0;
  const d5 = ((q-1)%5===0?1:0) + ((q+1)%5===0?1:0);
  const f20 = char5?1:0;
  const c2 = (q-3)/4 - s3 - d5 - f20/2 - c4/2;
  const t1 = nPGL - (q-3)/4 - f20/2 - c4/2;
  return {T1:t1, C2:c2, C4:c4, S3:s3, D5:d5, F20:f20};
}
// collect observed per-q orbit counts (k=5)
const obsN = {}; for(const r of k5){ obsN[r.q] = (obsN[r.q]||0)+1; }
const typeN = {}; for(const q of Object.keys(tally)){ typeN[q]={}; for(const t of Object.keys(tally[q])) typeN[q][t]=tally[q][t].n; }
for(const q of Object.keys(obsN).map(Number).sort((a,b)=>a-b)){
  const pred = theoremE(q, obsN[q]);
  const obs = typeN[q]||{};
  for(const t of ['T1','C2','C4','S3','D5','F20']){
    const o = obs[t]||0;
    if(pred[t] !== o){ fails++; console.log('FAIL theoremE q='+q+' type='+t+' pred='+pred[t]+' obs='+o); }
  }
}

// ---- report ----
console.log('\nq | type-census (k=5): type x n [obsSplit, predicted]');
const qs = Object.keys(tally).map(Number).sort((a,b)=>a-b);
for(const q of qs){
  const parts = Object.keys(tally[q]).map(t=>{
    const c = tally[q][t];
    let fl=''; if(['C5','D5','F20','A5'].includes(t)){ fl = c.flavor? '['+c.flavor+']' : ''; } else if(c.flavor){ fl='['+c.flavor+']'; }
    return t+fl+'x'+c.n+'(sp='+c.obsSplit+'/'+c.predSplit+')';
  });
  console.log('q='+q+' (mod4='+q%4+', mod8='+q%8+'): '+parts.join(' '));
}
console.log('\nTOTAL FAILS: '+fails);
