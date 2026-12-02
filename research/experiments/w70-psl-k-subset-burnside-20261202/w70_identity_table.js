'use strict';
// w70_identity_table.js —
// (a) PSL counting identity: 1 + (q^2-1) + [sums] = q(q^2-1)/2 for all odd prime powers q <= 1000,
//     plus the same over the closed-form orbit-count numerators for k=2..8 (complement symmetry).
// (b) value table of N_k^PSL(q) (closed form) and G_split(k,q) for q up to 300, k=2..6.
const src=require('fs').readFileSync(__dirname+'/w70.js','utf8');
const cut=src.indexOf('// ---------- main ----------');
eval(src.slice(0,cut)+';globalThis.__={NkPSL,GsplitCF,totient};');
const {NkPSL,GsplitCF}=globalThis.__;
const totient=globalThis.__.totient;
function isPrimePower(q){ for(let p=2;p*p<=q;p++){ if(q%p===0){ let x=q; while(x%p===0)x/=p; return x===1; } } return true; }
function primeOf(q){ for(let p=2;p*p<=q;p++){ if(q%p===0) return p; } return q; }
let out=[];
// (a) counting identity
let bad=0, cnt=0;
for(let q=3;q<=1000;q+=2){
  if(!isPrimePower(q)) continue;
  const p=primeOf(q);
  let s = 1n + BigInt(q*q-1);
  for(let d=3;d<=(q-1)/2;d++) if(((q-1)/2)%d===0) s += BigInt(q)*BigInt(q+1)*BigInt(totient(d))/2n;
  if(q%4===1) s += BigInt(q)*BigInt(q+1)/2n;
  for(let d=3;d<=(q+1)/2;d++) if(((q+1)/2)%d===0) s += BigInt(q)*BigInt(q-1)*BigInt(totient(d))/2n;
  if(q%4===3) s += BigInt(q)*BigInt(q-1)/2n;
  const target=BigInt(q)*BigInt(q*q-1)/2n;
  cnt++;
  if(s!==target){ bad++; out.push(`q=${q} IDENTITY MISMATCH ${s} vs ${target}`); }
}
out.push(`PSL counting identity: checked ${cnt} odd prime powers q<=1000, mismatches=${bad}`);
// complement symmetry of closed form for all q<=300, all k
let bad2=0;
for(let q=2;q<=300;q++){
  if(!isPrimePower(q)) continue;
  const p=primeOf(q);
  for(let k=0;k<=q+1;k++){
    if(NkPSL(q,p,k)!==NkPSL(q,p,q+1-k)) { bad2++; out.push(`q=${q} k=${k} COMPLEMENT FAIL`); }
  }
}
out.push(`complement symmetry N_k^PSL = N_{q+1-k}^PSL: all q<=300 prime powers, all k, failures=${bad2}`);
// (b) table
out.push('--- table: N_k^PSL(q) closed form (k=2..6) and G_split(k,q) ---');
out.push('q p N2 N3 N4 N5 N6 | G4 G5 G6');
for(let q=3;q<=300;q++){
  if(!isPrimePower(q)) continue;
  const p=primeOf(q);
  const v=[2,3,4,5,6].map(k=>NkPSL(q,p,k));
  const g=[4,5,6].map(k=>GsplitCF(q,p,k));
  out.push(`${q} ${p} ${v.join(' ')} | ${g.join(' ')}`);
}
require('fs').writeFileSync(__dirname+'/w70_identity_table.txt', out.join('\n')+'\n');
console.log(out.filter(l=>l.startsWith('PSL')||l.startsWith('complement')).join('\n'));

