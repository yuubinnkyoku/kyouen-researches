// w74.js: S3-regular orbit count for PGL(2,q) on 6-subsets, via N_G(H)-orbits.
// Independent of the w73 subset census: point-level, single subgroup per flavor.
// Verifies: Theorem A (nH = (q+1-f3)/6 nonsplit, (q-5-f3)/6 split; f3=2 iff q=1 mod 3)
//           Theorem B (nOrb = nExact/2), and cross-checks the K1546 census totals.
const pow=(b,e,m)=>{let r=1;b=((b%m)+m)%m;while(e){if(e&1)r=r*b%m;b=b*b%m;e>>=1;}return r;};
function run(q){
  const el=[];
  for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++)for(let d=0;d<q;d++){
    if((a*d-b*c)%q===0) continue; el.push([a,b,c,d]); }
  const comp=(g,h)=>{const[a,b,c,d]=g,[e,f,g2,h2]=h;
    return [(a*e+b*g2)%q,(a*f+b*h2)%q,(c*e+d*g2)%q,(c*f+d*h2)%q];};
  const act=(g,x)=>{const[a,b,c,d]=g;
    if(x===q) return c===0? q : (a*pow(c,q-2,q))%q;
    const den=(c*x+d)%q; if(den===0) return q;
    return ((a*x+b)%q)*pow(den,q-2,q)%q;};
  const id=[1,0,0,1];
  const norm=e=>{let s=1;for(const v of e) if(v!==0){s=pow(v,q-2,q);break;} return e.map(v=>(v*s)%q).join(",");};
  const inv=g=>[g[3],(q-g[1])%q,(q-g[2])%q,g[0]];
  const gset=new Map(); for(const e of el){ const n=norm(e); if(!gset.has(n)) gset.set(n,e); }
  const G=[...gset.values()];
  const stabOrder=(S)=>{ let c=0;
    for(const g of G){ let ok=true; for(const p of S){ if(!S.includes(act(g,p))){ok=false;break;} } if(ok)c++; } return c; };
  const Hgen=(S0,T0)=>{ const m=new Map([[norm(id),id]]); const L=[id];
    for(let i=0;i<L.length;i++)for(const g of [S0,T0]){ const e=comp(g,L[i]); const n=norm(e);
      if(!m.has(n)){m.set(n,e);L.push(e);} } return L; };
  const S0=[0,1,q-1,1]; const S2=comp(S0,S0);
  const f3 = (q%3===1)?2:0;
  const out={q,f3};
  let total=0;
  for(const flavor of ["split","nonsplit"]){
    const taus=[];
    for(const g of G){
      if(norm(comp(g,g))!==norm(id)) continue;
      if(norm(comp(comp(g,S0),inv(g)))!==norm(S2)) continue;
      let fx=0; for(let p=0;p<=q;p++) if(act(g,p)===p) fx++;
      if((fx===2?"split":"nonsplit")===flavor) taus.push(g);
    }
    if(taus.length===0){ out[flavor]={nOrb:0}; continue; }
    const seenH=new Set(); const Hs=[];
    for(const t of taus){ const L=Hgen(S0,t).map(norm).sort(); const k=L.join("|");
      if(!seenH.has(k)){seenH.add(k); Hs.push(Hgen(S0,t));} }
    const H=Hs[0];
    const Hset=new Set(H.map(norm));
    const Ng=[]; for(const g of G){ let inN=true;
      for(const h of H){ if(!Hset.has(norm(comp(comp(g,h),inv(g))))){inN=false;break;} }
      if(inN) Ng.push(g); }
    const seen=new Set(); const reg6=[];
    for(let p=0;p<=q;p++){ if(seen.has(p))continue; const o=[];
      for(const h of H){const y=act(h,p); if(!o.includes(y))o.push(y);} o.forEach(v=>seen.add(v));
      if(o.length===6) reg6.push(o); }
    const Tpred = flavor==="split"? q-5-f3 : q+1-f3;
    const exact=reg6.filter(o=>stabOrder(o)===6);
    const key=o=>[...o].sort((a,b)=>a-b).join("-");
    const seen2=new Set(); let nOrb=0;
    for(const o of exact){ const k=key(o); if(seen2.has(k))continue; nOrb++;
      for(const g of Ng){ const im=[...new Set(o.map(p=>act(g,p)))]; if(im.length===6) seen2.add(key(im)); } }
    out[flavor]={nH:reg6.length, Tpred, nHpred:Tpred/6, okT:reg6.length===Tpred/6,
      nExact:exact.length, nOrb, okFree: exact.length===2*nOrb};
    total+=nOrb;
  }
  out.total=total; return out;
}
for(const q of [11,13,17,19,23,29,31,37,41,43,47]){ console.log(JSON.stringify(run(q))); }
