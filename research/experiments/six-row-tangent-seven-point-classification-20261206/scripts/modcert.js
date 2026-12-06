// Six-row tangent 7-point circle settings: universal obstruction certificates.
// Setting = signed distance triple (j1,j2,j3), j_i in {-5..-1,1..5}, distinct.
// Requirement: u_i^2 = j_i(H - j_i)  (positive squares), H = 2(h-k) signed.
// Obstruction: modulus M with no residue h mod M making all j_i(h-j_i) squares mod M.
'use strict';

// squares mod M (set)
function sqrSet(M){ const s = new Set(); for(let x=0;x<M;x++) s.add((x*x)%M); return s; }

// all configs from the probe: k in 0..5, choose 3 rows from the other 5 rows
function configs(){
  const out = [];
  for(let k=0;k<6;k++){
    const rows=[0,1,2,3,4,5].filter(r=>r!==k);
    for(let a=0;a<rows.length;a++)for(let b=a+1;b<rows.length;b++)for(let c=b+1;c<rows.length;c++)
      out.push({k, rows:[rows[a],rows[b],rows[c]], j:[rows[a]-k,rows[b]-k,rows[c]-k]});
  }
  return out;
}
// canonical setting: sign-flip invariant (H -> -H maps j -> -j)
function canon(j){ 
  const j2 = j.map(x=>-x);
  const key = j => j.slice().sort((a,b)=>a-b).join(',');
  const k1=key(j), k2=key(j2);
  return k1<k2? k1 : k2;
}

const MODS = [];
{ // build candidate moduli: products of prime powers
  const pps = [8,16,32,64,3,9,27,5,25,7,11,13,17,19,23,29,31,37,41,43,47];
  // try individual and lcm combos
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  const lcm=(a,b)=>a/gcd(a,b)*b;
  const base=[16,9,5,7,11,13,17,19,23];
  // singles
  for(const p of pps) MODS.push(p);
  // pairwise lcms of small prime powers
  for(const a of [8,16,32,3,9,5,7]) for(const b of [8,16,32,3,9,5,7,11,13,17,19,23,29,31]){
    if(a===b) continue; const L=lcm(a,b); if(L<=100000) MODS.push(L);
  }
  for(const a of base) for(const b of base){ if(a===b)continue; for(const c of base){ if(c===a||c===b)continue; const L=lcm(lcm(a,b),c); if(L<=100000) MODS.push(L);} }
  const uniq=[...new Set(MODS)].sort((a,b)=>a-b);
  MODS.length=0; MODS.push(...uniq);
}

function obstruction(j, M){
  const sq = sqrSet(M);
  for(let h=0; h<M; h++){
    let ok = true;
    for(const jj of j){
      let v = ((jj% M)*((h - jj)%M))%M; if(v<0)v+=M;
      if(!sq.has(v)){ ok=false; break; }
    }
    if(ok) return null; // surviving residue class
  }
  return true; // no surviving residue: obstruction at M
}

// for reporting: find surviving residue classes mod M (for alive analysis)
function survivors(j, M){
  const sq = sqrSet(M); const out=[];
  for(let h=0; h<M; h++){
    let ok=true;
    for(const jj of j){ let v=((jj%M)*((h-jj)%M))%M; if(v<0)v+=M; if(!sq.has(v)){ok=false;break;} }
    if(ok) out.push(h);
  }
  return out;
}

const cfgs = configs();
const settingMap = new Map(); // canonKey -> {js:[...], cfgs:[...]}
for(const c of cfgs){
  const key = canon(c.j);
  if(!settingMap.has(key)) settingMap.set(key, {j: key.split(',').map(Number), cfgs: []});
  settingMap.get(key).cfgs.push(c);
}
const results = [];
for(const [key, s] of settingMap){
  // find smallest obstruction modulus
  let found = null;
  for(const M of MODS){ if(obstruction(s.j, M)){ found = M; break; } }
  results.push({setting:key, j:s.j, nCfgs:s.cfgs.length, obstructM: found});
}
results.sort((a,b)=> (a.obstructM===null)-(b.obstructM===null) || a.setting.localeCompare(b.setting));
const alive = results.filter(r=>r.obstructM===null);
const dead = results.filter(r=>r.obstructM!==null);
console.log(JSON.stringify({nSettings: results.length, deadWithCert: dead.length, alive: alive.map(r=>({setting:r.setting})), deadSample: dead.slice(0,40).map(r=>({s:r.setting, M:r.obstructM}))}, null, 1));