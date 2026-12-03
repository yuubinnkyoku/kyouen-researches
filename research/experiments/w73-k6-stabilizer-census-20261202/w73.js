// w73.js — census of PGL(2,q) orbits on 6-subsets of P^1(F_q), q prime.
// Per-orbit: orbit size, stabilizer order, element-order profile, fp profile,
// stabilizer orbit structure on the 6 points, PSL-membership of stabilizer,
// PSL-split of the orbit. Independent Burnside cross-check of orbit count.
const QS = (process.argv[2] ? process.argv[2].split(",").map(Number) : [5,7,11,13,17,19,23,29,31,37,41]);

function run(q) {
  const t0 = Date.now();
  // Legendre
  const qr = new Uint8Array(q); qr[0]=0;
  for (let x=1;x<q;x++) qr[(x*x)%q] = 1; // marker table: qr[y]=1 iff y is a square
  const isQR = x => qr[((x%q)+q)%q]===1;
  // inverse table
  const inv = new Int32Array(q); inv[1]=1;
  for (let x=2;x<q;x++) inv[x] = (-(q/x|0)*inv[q%x])%q + ((-(q/x|0)*inv[q%x])%q<0?q:0);
  // generate PGL(2,q) elements: normalized [a,b,c,d] with first nonzero = 1
  const perms = []; // Uint8Array(q+1)
  const detQR = []; // boolean: representative det is QR (PSL membership, valid for prime q)
  const seen = new Set();
  for (let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++)for(let d=0;d<q;d++){
    const det = (a*d - b*c) % q;
    if (det === 0) continue;
    const t = [a,b,c,d];
    let nz = 0; while (t[nz]===0) nz++;
    const iv = inv[t[nz]];
    let key = 0;
    for (let i=0;i<4;i++){ key = key*q + (t[i]*iv)%q; }
    if (seen.has(key)) continue;
    seen.add(key);
    const A=(t[0]*iv)%q, B=(t[1]*iv)%q, C=(t[2]*iv)%q, D=(t[3]*iv)%q;
    const perm = new Uint8Array(q+1);
    for (let x=0;x<q;x++){
      const den = (C*x+D)%q;
      perm[x] = den===0 ? q : ((A*x+B)%q * inv[den])%q;
    }
    perm[q] = C===0 ? q : (A*inv[C])%q;
    perms.push(perm);
    detQR.push(isQR(det)); // det scales by square under normalization? NO - normalization scales by iv (not square). Use raw det.
  }
  const G = perms.length;
  const expected = q*(q*q-1);
  if (G !== expected) throw new Error(`|PGL| mismatch q=${q}: ${G} vs ${expected}`);
  // element orders + cycle structures (for Burnside fix6)
  const orders = new Int32Array(G);
  const cyc = []; // cycle length multiset per element
  for (let gi=0; gi<G; gi++){
    const p = perms[gi];
    const vis = new Uint8Array(q+1);
    const lens = [];
    for (let s=0;s<=q;s++){
      if (vis[s]) continue;
      let len=0, x=s;
      while(!vis[x]){vis[x]=1;len++;x=p[x];}
      lens.push(len);
    }
    cyc.push(lens);
    let o=1; for (const L of lens) o = lcm(o,L);
    orders[gi]=o;
  }
  // Burnside: #6-subsets fixed by g = #ways to choose cycles with total length 6
  let burn = 0n;
  for (let gi=0; gi<G; gi++){
    const lens = cyc[gi];
    // dp over cycle counts
    let dp = new Array(7).fill(0n); dp[0]=1n;
    for (const L of lens){
      for (let s=6; s>=0; s--){ if (s+L<=6) dp[s+L] += dp[s]; }
    }
    burn += dp[6];
  }
  const burnOrbits = Number(burn / BigInt(G));
  if (burn % BigInt(G) !== 0n) throw new Error(`Burnside non-integer q=${q}`);

  // orbit census on 6-subsets; points 0..q-1 affine, q = infinity
  const pack = S => S[0] + S[1]*64 + S[2]*4096 + S[3]*262144 + S[4]*16777216 + S[5]*1073741824; // 6 fields x 6 bits = 36 bits, exact in double
  const visited = new Set();
  const orbits = [];
  const img = new Uint8Array(6);
  let subsets = 0;
  for (let i0=0;i0<=q-5;i0++)for(let i1=i0+1;i1<=q-4;i1++)for(let i2=i1+1;i2<=q-3;i2++)for(let i3=i2+1;i3<=q-2;i3++)for(let i4=i3+1;i4<=q-1;i4++)for(let i5=i4+1;i5<=q;i5++){
    subsets++;
    const rep = [i0,i1,i2,i3,i4,i5];
    const rk = pack(rep);
    if (visited.has(rk)) continue;
    // orbit = {g.rep}
    const orbitKeys = new Set();
    for (let gi=0; gi<G; gi++){
      const p = perms[gi];
      for (let j=0;j<6;j++) img[j] = p[rep[j]];
      sort6(img);
      orbitKeys.add(pack(img));
    }
    for (const k of orbitKeys) visited.add(k);
    const size = orbitKeys.size;
    const stabOrder = G / size;
    // stabilizer elements + analysis
    let stabPSL = true, allPSL = true;
    const stabPerms = []; // permutations of 0..5 induced on rep
    const pos = new Int32Array(q+1).fill(-1);
    for (let j=0;j<6;j++) pos[rep[j]] = j;
    const orderCount = new Map();
    const fpCount = new Map(); const gfpCount = new Map();
    for (let gi=0; gi<G; gi++){
      const p = perms[gi];
      let ok = true;
      for (let j=0;j<6;j++){ const y = p[rep[j]]; if (pos[y]===-1){ ok=false; break; } }
      if (!ok){ if (detQR[gi]) allPSL = false; continue; }
      if (!detQR[gi]) stabPSL = false;
      const s5 = new Uint8Array(6);
      for (let j=0;j<6;j++) s5[j] = pos[p[rep[j]]];
      stabPerms.push(s5);
      const o = orders[gi];
      orderCount.set(o, (orderCount.get(o)||0)+1);
      let fp=0; for (let j=0;j<6;j++) if (s5[j]===j) fp++;
      fpCount.set(fp, (fpCount.get(fp)||0)+1);
      const gfp = cyc[gi].reduce((a,L)=>a+(L===1?1:0),0);
      gfpCount.set(gfp, (gfpCount.get(gfp)||0)+1);
    }
    // stabilizer orbit structure on the 6 points
    const svis = new Uint8Array(6);
    const part = [];
    for (let s=0;s<6;s++){
      if (svis[s]) continue;
      const st=[s]; svis[s]=1;
      for (let k=0;k<st.length;k++) for (const sp of stabPerms){ const y=sp[st[k]]; if(!svis[y]){svis[y]=1;st.push(y);} }
      part.push(st.length);
    }
    part.sort((a,b)=>b-a);
    const oprof = [...orderCount.entries()].sort((x,y)=>x[0]-y[0]).map(([o,n])=>o+"x"+n).join(",");
    const fprof = [...fpCount.entries()].sort((x,y)=>x[0]-y[0]).map(([o,n])=>o+":"+n).join(",");
    const gfprof = [...gfpCount.entries()].sort((x,y)=>x[0]-y[0]).map(([o,n])=>o+":"+n).join(",");
    orbits.push({rep, size, stabOrder, oprof, fprof, gfprof, part: part.join("+"), stabPSL, transitive: part.length===1});
  }
  // checks
  const N = orbits.length;
  if (N !== burnOrbits) throw new Error(`orbit count mismatch q=${q}: ${N} vs Burnside ${burnOrbits}`);
  let sizeSum = 0; for (const o of orbits) sizeSum += o.size;
  if (sizeSum !== subsets) throw new Error(`size sum mismatch q=${q}`);
  // sanity: orbit sizes divide |G|
  for (const o of orbits) if (o.size * o.stabOrder !== G) throw new Error(`orbit-stab mismatch q=${q}`);
  // type inventory
  const typeMap = new Map();
  for (const o of orbits){
    const sig = o.stabOrder + "|" + o.oprof + "|" + o.gfprof + "|" + o.part;
    if (!typeMap.has(sig)) typeMap.set(sig, {stabOrder:o.stabOrder, oprof:o.oprof, gfprof:o.gfprof, part:o.part, n:0, split:0, examples:[]});
    const t = typeMap.get(sig);
    t.n++; if (o.stabPSL) t.split++;
    if (t.examples.length<3) t.examples.push(o.rep.join("-"));
  }
  // PSL split count: orbits with stab ⊆ PSL split into two PSL orbits
  const nSplit = orbits.filter(o=>o.stabPSL).length;
  const out = {
    q, G, subsets, N, burnOrbits, nSplit, N_PSL_pred: N + nSplit,
    types: [...typeMap.entries()].map(([sig,t])=>({sig, stabOrder:t.stabOrder, oprof:t.oprof, gfprof:t.gfprof, part:t.part, n:t.n, splitIfStabInPSL:t.split, examples:t.examples})).sort((a,b)=>a.stabOrder-b.stabOrder || a.n-b.n),
    ms: Date.now()-t0,
  };
  return out;
}
function sort6(a){ for(let i=1;i<6;i++){const v=a[i];let j=i-1;while(j>=0&&a[j]>v){a[j+1]=a[j];j--;}a[j+1]=v;} }
function lcm(a,b){ const g=(x,y)=>y?g(y,x%y):x; return a/g(a,b)*b; }

const results = [];
for (const q of QS){
  const r = run(q);
  results.push(r);
  console.log(JSON.stringify(r));
}
if (!process.argv[3]) require('fs').writeFileSync('./outputs/summary.json', JSON.stringify(results));
console.error('done');
// ---- PSL direct census (independent check of index-2 split lemma) ----
function runPSL(qq){
  // reuse run() internals quickly: rebuild
  const q=qq;
  const inv=new Int32Array(q);inv[1]=1;for(let x=2;x<q;x++){const v=-(q/x|0)*inv[q%x]%q;inv[x]=v<0?v+q:v;}
  const qr=new Uint8Array(q);for(let x=1;x<q;x++)qr[(x*x)%q]=1;
  const perms=[],detQR=[];
  const seen=new Set();
  for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++)for(let d=0;d<q;d++){
    const det=(a*d-b*c)%q;if(det===0)continue;
    const t=[a,b,c,d];let nz=0;while(t[nz]===0)nz++;const iv=inv[t[nz]];
    let key=0;for(let i=0;i<4;i++)key=key*q+((t[i]*iv)%q);
    if(seen.has(key))continue;seen.add(key);
    const A=(t[0]*iv)%q,B=(t[1]*iv)%q,C=(t[2]*iv)%q,D=(t[3]*iv)%q;
    if(!qr[((det%q)+q)%q])continue;
    const perm=new Uint8Array(q+1);
    for(let x=0;x<q;x++){const den=(C*x+D)%q;perm[x]=den===0?q:((A*x+B)%q*inv[den])%q;}
    perm[q]=C===0?q:(A*inv[C])%q;
    perms.push(perm);detQR.push(true);
  }
  const G=perms.length;
  const expPSL=q*(q*q-1)/2;
  if(G!==expPSL)throw new Error("PSL order mismatch q="+q);
  const visited=new Set();
  let N=0;
  const pack=S=>S[0]+S[1]*64+S[2]*4096+S[3]*262144+S[4]*16777216+S[5]*1073741824;
  for(let i0=0;i0<=q-5;i0++)for(let i1=i0+1;i1<=q-4;i1++)for(let i2=i1+1;i2<=q-3;i2++)for(let i3=i2+1;i3<=q-2;i3++)for(let i4=i3+1;i4<=q-1;i4++)for(let i5=i4+1;i5<=q;i5++){
    const rep=[i0,i1,i2,i3,i4,i5];
    if(visited.has(pack(rep)))continue;
    const orbitKeys=new Set();
    for(let gi=0;gi<G;gi++){const p=perms[gi];const im=[p[rep[0]],p[rep[1]],p[rep[2]],p[rep[3]],p[rep[4]],p[rep[5]]];im.sort((x,y)=>x-y);orbitKeys.add(pack(im));}
    for(const k of orbitKeys)visited.add(k);
    N++;
  }
  return N;
}
if (process.argv[3]==='pslcheck'){
  for(const q of QS){ if(q>31) continue; console.log(JSON.stringify({q, N_PSL_direct: runPSL(q)})); }
}
// ---- universal split-law checker (per-flavor, from element membership rules) ----
if (process.argv[3]==='lawcheck'){
  const R = JSON.parse(require('fs').readFileSync('outputs/summary.json','utf8'));
  let fail=0, tot=0;
  for(const r of R){
    const q=r.q;
    const pred = (gfprofSig)=>{
      // returns whether this flavor is fully contained in PSL, or null if law not defined
      const [ , oprof, gf, part] = gfprofSig.split('|');
      // inventory of element flavors from oprof + gf
      // parse gf like "0:8,2:3,42:1"
      const inv = {};
      for(const tok of gf.split(',')){ const [k,v]=tok.split(':'); inv[k]=+v; }
      const idGfp = q+1;
      const nonId = {};
      for(const k in inv){ if(+k!==idGfp) nonId[k]=inv[k]; }
      // per order: determine flavor (split fp2 / nonsplit fp0 / unipotent fp1)
      const orders = oprof.split(',').map(s=>s.split('x'));
      // rule: order o element in PSL iff:
      //  semisimple split: o | (q-1)/2 ; nonsplit: o | (q+1)/2 ; unipotent: always in PSL
      //  (for o=2: split iff q≡1 mod 4, nonsplit iff q≡3 mod 4 — matches o|(q±1)/2)
      // map each non-id gfp bucket to an order via matching counts; simpler: a flavor is PSL-contained iff EVERY bucket's membership rule holds.
      // Determine order per bucket by matching multiplicities with oprof.
      const buckets = [];
      const prof = oprof.split(',').map(s=>s.split('x').map(Number));
      // for each order, expected fp: split=>2, nonsplit=>0, unipotent=>1
      for(const [o,n] of prof){
        if(o===1) continue;
        // possible fp patterns for order o in PGL(2,q), q prime>=7: semisimple only
        // split: fp2 ; nonsplit: fp0 (o | q+1) ; if o=2 both possible
        const cands=[];
        if (o % 2===1){ if(q%(o)===1%(o)) {} }
        if ((q-1)%o===0) cands.push({fp:2, inPSL:( (q-1)/2 )%o===0});
        if ((q+1)%o===0) cands.push({fp:0, inPSL:( (q+1)/2 )%o===0});
        buckets.push({o,n,cands});
      }
      // assign gfp buckets to orders greedily: for odd o, only one cand; for o=2 two cands distinguished by fp
      // build fp->total count map
      const fpTot={}; for(const k in nonId) fpTot[k]=(fpTot[k]||0)+nonId[k];
      // verify consistency: sum over orders of assigned counts equals fpTot
      // simple check: every order's cands must include an fp present in fpTot with enough count
      // We instead check the LAW directly: flavor in PSL iff for each order bucket the fp-assignment is PSL-consistent.
      // Do exact assignment via bipartite counting on small sets:
      // orders with |cands|==1 force fp; o=2 with two cands: fp determines flavor.
      let ok=true, sum={};
      for(const b of buckets){
        if(b.cands.length===0){ ok=false; break; }
        if(b.cands.length===1){ const f=b.cands[0].fp; sum[f]=(sum[f]||0)+b.n; if(!b.cands[0].inPSL) ok=false; }
        else { /* o=2: fp decides */ }
      }
      if(!ok) return false;
      // o=2 case: fp bucket counts for fp0/fp2 from inv must match: split inv in PSL iff q≡1 mod 4
      const q14 = (q%4===1);
      if(nonId['0']!==undefined || nonId['2']!==undefined){
        // involution flavor counts: need fpTot consistency with remaining after forced orders
        const rem={...fpTot};
        for(const k in sum){ rem[k]-=sum[k]; if(rem[k]<0) return false; }
        // remaining are involutions
        const n0=rem['0']||0, n2=rem['2']||0;
        if(n0>0 && !q14===false){} // nonsplit in PSL iff q≡3 mod 4
        if(n0>0 && (q%4!==3)) return false;
        if(n2>0 && (q%4!==1)) return false;
        if(n0+n2===0) {/* no involutions */}
        // also check that order-2 elements exist in oprof to account
      }
      return true;
    };
    for(const t of r.types){
      tot++;
      const p = pred(t.sig);
      const obs = t.splitIfStabInPSL>0; // at least assumes homogeneous; check stronger below
      const obsAll = (t.splitIfStabInPSL===t.n);
      const expectAll = p ? t.n : 0;
      if(t.splitIfStabInPSL!==expectAll){ fail++; console.log('LAWFAIL q='+q+' '+t.sig+' split='+t.splitIfStabInPSL+' expectAll='+expectAll); }
    }
  }
  console.log(JSON.stringify({lawCheckTypes:tot, fail}));
}
