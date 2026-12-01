// w53d.js — 標数2のP6nc swap元の全列挙とU⁻上の共役作用（(e1, e1+e2+p0)）
// G0全要素は重いので swap 候補を l_[a,b,c,d]·κ(c0,c2,x3) から直接全列挙せず、
// K1522形式候補 {l_[1,0,cs,1]κ(1,0,t)} を全数検査 + 念のためG0部分列挙で完整性確認はq=2,4のみ
function makeField(q) {
  let p = 2, k = 1, red = [0];
  if (q === 2) {} else if (q === 4) { p = 2; k = 2; red = [1, 1]; }
  else if (q === 8) { p = 2; k = 3; red = [1, 1, 0]; }
  else if (q === 16) { p = 2; k = 4; red = [1, 1, 0, 0]; }
  else throw new Error("q=" + q);
  const digs = (e) => { const d = []; let x = e; for (let i = 0; i < k; i++) { d.push(x % p); x = Math.floor(x / p); } return d; };
  const undig = (d) => d.reduce((s, v, i) => s + v * Math.pow(p, i), 0);
  const powx = [1];
  for (let i = 1; i < Math.max(1, 2 * k - 1); i++) {
    if (i < k) powx.push(Math.pow(p, i));
    else { const d = digs(powx[i - 1]); const nd = new Array(k + 1).fill(0); for (let j = 0; j < k; j++) nd[j + 1] = d[j]; const top = nd[k]; nd.length = k; for (let j = 0; j < k; j++) nd[j] = (nd[j] + top * red[j]) % p; powx.push(undig(nd)); }
  }
  const addT = [], mulT = [], subT = [];
  for (let a = 0; a < q; a++) { addT[a] = []; mulT[a] = []; subT[a] = []; for (let b = 0; b < q; b++) { const da = digs(a), db = digs(b), ds = [], dd = []; for (let i = 0; i < k; i++) { ds.push((da[i] + db[i]) % p); dd.push((da[i] - db[i] + p) % p); } addT[a][b] = undig(ds); subT[a][b] = undig(dd); const dm = []; for (let i = 0; i < k; i++) { let s = 0; for (let j = 0; j < k; j++) s = (s + da[j] * db[(i - j + k) % k]) % p; dm.push(s); } mulT[a][b] = dm.reduce((s, v, i) => s + v * Math.pow(p, i), 0); } }
  const inv = []; for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a][b] === 1) { inv[a] = b; break; } }
  return { q, p, add: (a, b) => addT[a][b], sub: (a, b) => subT[a][b], mul: (a, b) => mulT[a][b], inv: (a) => inv[a], neg: (a) => a, elts: Array.from({ length: q }, (_, i) => i) };
}
function run(q, exhaustive) {
  const F = makeField(q); const { add, sub, mul, inv, neg, elts } = F;
  const matmul = (A, B) => { const C = new Array(16).fill(0); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let s = 0; for (let t = 0; t < 4; t++) s = add(s, mul(A[i * 4 + t], B[t * 4 + j])); C[i * 4 + j] = s; } return C; };
  const apply = (A, v) => { const r = []; for (let i = 0; i < 4; i++) { let s = 0; for (let t = 0; t < 4; t++) s = add(s, mul(A[i * 4 + t], v[t])); r.push(s); } return r; };
  const lmat = (a, b, c, d) => [a, 0, b, 0, 0, 1, 0, 0, c, 0, d, 0, 0, 0, 0, 1];
  const kmat = (c0, c2, x3) => [1, neg(c2), 0, 0, 0, 1, 0, 0, 0, c0, 1, 0, c0, x3, c2, 1];
  const gmat = (g) => matmul(lmat(g[0], g[1], g[2], g[3]), kmat(g[4], g[5], g[6]));
  const decode = (A) => { const g = [A[0], A[2], A[8], A[10], A[12], A[14], A[13]]; if (A[5] !== 1 || A[15] !== 1) return null; if (A[3] !== 0 || A[7] !== 0 || A[11] !== 0) return null; if (A[4] !== 0 || A[6] !== 0) return null; const A2 = gmat(g); for (let i = 0; i < 16; i++) if (A2[i] !== A[i]) return null; return g; };
  const projEq = (w, u) => { let idx = -1; for (let i = 0; i < 4; i++) { if (u[i] !== 0) { idx = i; break; } } if (w[idx] === 0) return false; const lam = mul(w[idx], inv(u[idx])); for (let i = 0; i < 4; i++) { if (w[i] !== mul(lam, u[i])) return false; } return true; };
  const e1=[0,1,0,0], e2=[0,0,1,0], p0=[0,0,0,1];
  const vadd = (u,v)=>[add(u[0],v[0]),add(u[1],v[1]),add(u[2],v[2]),add(u[3],v[3])];
  const u = e1, v = vadd(vadd(e1,e2), p0); // P6nc代表
  const invG = (t) => { const A = gmat(t); const n=4; const M=[]; for(let i=0;i<n;i++){M.push(A.slice(i*4,i*4+4).concat([i===0?1:0,i===1?1:0,i===2?1:0,i===3?1:0]));}
    for(let c=0;c<n;c++){ let r=c; while(r<n && M[r][c]===0) r++; if(r>=n) return null; [M[c],M[r]]=[M[r],M[c]];
      const piv=M[c][c], ip=inv(piv); for(let j=c;j<2*n;j++) M[c][j]=mul(M[c][j],ip);
      for(let r2=0;r2<n;r2++){ if(r2!==c && M[r2][c]!==0){ const f=M[r2][c]; for(let j=c;j<2*n;j++) M[r2][j]=sub(M[r2][j],mul(f,M[c][j])); } } }
    const Ai=[]; for(let i=0;i<n;i++) for(let j=0;j<n;j++) Ai.push(M[i][n+j]); return Ai; };
  const conjG = (t, g) => decode(matmul(matmul(gmat(t), gmat(g)), invG(t)));
  const isSwap = (t) => { const A = gmat(t); return projEq(apply(A,u),v) && projEq(apply(A,v),u); };
  const inU = (g) => g[0]===1 && g[1]===0 && g[3]===1 && g[4]===0 && g[5]===0 && g[6]===0;
  const lines = [`q=${q} char=2 pair=(e1, e1+e2+p0) P6nc`];
  let ok = true;
  // 候補族 {l_[1,0,cs,1]κ(1,0,t)} を全数検査
  let swaps = [];
  for (const cs of elts) for (const t of elts) { const cand=[1,0,cs,1,1,0,t]; if (isSwap(cand)) swaps.push(cand); }
  lines.push(`candidate family {l_[1,0,cs,1]κ(1,0,t)}: ${q*q} tested, swaps found = ${swaps.length}`);
  if (swaps.length === 0) { lines.push("NO SWAPS in candidate family"); }
  // G0全列挙でswap全体を数える（q≤8で実行・16は候補族のみ）
  if (exhaustive) {
    let tot=0; const SL=[];
    for (const a of elts) for (const b of elts) for (const c of elts) for (const d of elts) { if (add(mul(a,d),mul(b,c))===1) SL.push([a,b,c,d]); }
    const found=[];
    for (const M of SL) for (const c0 of elts) for (const c2 of elts) for (const x3 of elts) {
      const g=[M[0],M[1],M[2],M[3],c0,c2,x3];
      if (isSwap(g)) found.push(g.join(","));
    }
    tot = found.length;
    const set = new Set(swaps.map(s=>s.join(",")));
    let sub = true; for (const f of found) if (!set.has(f)) { sub=false; lines.push("exhaustive swap NOT in candidate family: "+f); break; }
    lines.push(`G0 exhaustive: |swap|=${tot}, candidate family covers all: ${sub && tot===swaps.length}`);
    if (!(sub && tot===swaps.length)) ok=false;
  }
  // 共役作用: 全swapで conj(g(c)) = g(c)（自明）か
  if (swaps.length) {
    let trivial = true;
    for (const t of swaps) for (const c of elts) {
      const g=[1,0,c,1,0,0,0]; const h=conjG(t,g);
      if (!h || !inU(h) || h[2]!==c) { trivial=false; lines.push(`conj non-trivial t=${t.join(",")} c=${c} h=${h&&h.join()}`); break; }
    }
    lines.push(`(A) conj action on U⁻ is TRIVIAL for all ${swaps.length} swaps × all q g: ${trivial}`);
    if (!trivial) ok=false;
    // t0 = swaps[0] の位数
    const t0 = swaps[0];
    const t0sq = decode(matmul(gmat(t0),gmat(t0)));
    lines.push(`t0=${t0.join(",")} t0²=${t0sq?t0sq.join(","):"null"} (id? ${t0sq&&t0sq.join()==="1,0,0,1,0,0,0"})`);
  }
  lines.push(ok ? "ALL PASS" : "FAILURES PRESENT");
  return lines.join("\n");
}
const args = typeof process !== "undefined" && process.argv ? process.argv.slice(2).map(Number) : [];
const qs = args.length ? args : [2,4,8,16];
for (const q of qs) { const t0=Date.now(); console.log(run(q, q<=8)); console.log(`(q=${q} in ${((Date.now()-t0)/1000).toFixed(1)}s)\n`); }
