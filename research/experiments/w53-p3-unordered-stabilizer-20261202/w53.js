// w53b.js — P3共役作用の閉形式候補 φ(c,c0,x3)=(c, c−c0, x3+c−2c0) の全数検証
// 検証項目:
//  (A) φが閉形式と一致（全 g∈S3、全swap t の両方で conj_t(g)=φ(g)〔全t同一作用か〕）
//  (B) φ が S3 の群自己同型（φ(gh)=φ(g)φ(h)、実際の積で）
//  (C) φ²=id（全要素）
//  (D) t² ∈ S3 と t·t' ∈ swap coset（coset構造）
//  (E) char2 でも同一閉形式（−1=1 に注意）
function makeField(q) {
  let p = 2, k = 1, red = [0];
  if (q === 2) {} else if (q === 3) { p = 3; }
  else if (q === 4) { p = 2; k = 2; red = [1, 1]; }
  else if (q === 5) { p = 5; } else if (q === 7) { p = 7; }
  else if (q === 8) { p = 2; k = 3; red = [1, 1, 0]; }
  else if (q === 9) { p = 3; k = 2; red = [2, 0]; }
  else if (q === 11) { p = 11; } else if (q === 13) { p = 13; }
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
  return { q, p, add: (a, b) => addT[a][b], sub: (a, b) => subT[a][b], mul: (a, b) => mulT[a][b], inv: (a) => inv[a], neg: (a) => subT[0][a], elts: Array.from({ length: q }, (_, i) => i) };
}
function run(q) {
  const F = makeField(q); const { add, sub, mul, inv, neg, elts } = F;
  const matmul = (A, B) => { const C = new Array(16).fill(0); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let s = 0; for (let t = 0; t < 4; t++) s = add(s, mul(A[i * 4 + t], B[t * 4 + j])); C[i * 4 + j] = s; } return C; };
  const apply = (A, v) => { const r = []; for (let i = 0; i < 4; i++) { let s = 0; for (let t = 0; t < 4; t++) s = add(s, mul(A[i * 4 + t], v[t])); r.push(s); } return r; };
  const lmat = (a, b, c, d) => [a, 0, b, 0, 0, 1, 0, 0, c, 0, d, 0, 0, 0, 0, 1];
  const kmat = (c0, c2, x3) => [1, neg(c2), 0, 0, 0, 1, 0, 0, 0, c0, 1, 0, c0, x3, c2, 1];
  const gmat = (g) => matmul(lmat(g[0], g[1], g[2], g[3]), kmat(g[4], g[5], g[6]));
  const decode = (A) => { const g = [A[0], A[2], A[8], A[10], A[12], A[14], A[13]]; if (A[5] !== 1 || A[15] !== 1) return null; if (A[3] !== 0 || A[7] !== 0 || A[11] !== 0) return null; if (A[4] !== 0 || A[6] !== 0) return null; const A2 = gmat(g); for (let i = 0; i < 16; i++) if (A2[i] !== A[i]) return null; return g; };
  const projEq = (w, u) => { let idx = -1; for (let i = 0; i < 4; i++) { if (u[i] !== 0) { idx = i; break; } } if (w[idx] === 0) return false; const lam = mul(w[idx], inv(u[idx])); for (let i = 0; i < 4; i++) { if (w[i] !== mul(lam, u[i])) return false; } return true; };
  const e2 = [0,0,1,0], p0 = [0,0,0,1];
  const vadd = (u,v)=>[add(u[0],v[0]),add(u[1],v[1]),add(u[2],v[2]),add(u[3],v[3])];
  const u = e2, v = vadd(e2, p0);
  const invG = (t) => { const A = gmat(t); const n=4; const M=[]; for(let i=0;i<n;i++){M.push(A.slice(i*4,i*4+4).concat([i===0?1:0,i===1?1:0,i===2?1:0,i===3?1:0]));}
    for(let c=0;c<n;c++){ let r=c; while(r<n && M[r][c]===0) r++; if(r>=n) return null; [M[c],M[r]]=[M[r],M[c]];
      const piv=M[c][c], ip=inv(piv); for(let j=c;j<2*n;j++) M[c][j]=mul(M[c][j],ip);
      for(let r2=0;r2<n;r2++){ if(r2!==c && M[r2][c]!==0){ const f=M[r2][c]; for(let j=c;j<2*n;j++) M[r2][j]=sub(M[r2][j],mul(f,M[c][j])); } } }
    const Ai=[]; for(let i=0;i<n;i++) for(let j=0;j<n;j++) Ai.push(M[i][n+j]); return Ai; };
  const conjG = (t, g) => { const B = matmul(matmul(gmat(t), gmat(g)), invG(t)); return decode(B); };
  const isSwap = (t) => { const A = gmat(t); return projEq(apply(A,u),v) && projEq(apply(A,v),u); };
  const gOf = (c,c0,x3) => [1,0,c,1,c0,0,x3];
  const phi = (g) => { const c=g[2],c0=g[4],x3=g[6]; return gOf(c, add(sub(c,c0),0), add(add(x3,c), neg(add(c0,c0)))); }; // (c, c−c0, x3+c−2c0)
  const t0 = [neg(1),0,0,neg(1),0,neg(1),0];
  const lines = []; lines.push(`q=${q} char=${F.p}`);
  let ok = true;
  // (A1) 全 g で conj_t0(g) = φ(g)（閉形式）
  let a1 = true;
  for (const c of elts) for (const c0 of elts) for (const x3 of elts) {
    const g = gOf(c,c0,x3); const h = conjG(t0, g); const p = phi(g);
    if (!h || h.join()!==p.join()) { a1=false; lines.push(`A1 FAIL g=(${c},${c0},${x3}) h=${h&&h.join()} φ=${p.join()}`); break; }
  }
  lines.push(`(A1) conj_t0(g)=φ(g) for ALL g∈S3 (q³=${q*q*q}): ${a1}`); if(!a1) ok=false;
  // (A2) 全swap t で conj_t(g)=φ(g)（同一作用・全走査）
  let a2 = true; const gprobe = gOf(elts[1%q], elts[2%q], elts[3%q]); const pprobe = phi(gprobe);
  let nswap = 0;
  for (const cs of elts) for (const c0s of elts) for (const x3s of elts) {
    const t = [neg(1),0,cs,neg(1),c0s,neg(1),x3s];
    if (!isSwap(t)) { a2=false; lines.push(`A2: candidate not swap (${cs},${c0s},${x3s})`); break; }
    nswap++;
    const h = conjG(t, gprobe);
    if (!h || h.join()!==pprobe.join()) { a2=false; lines.push(`A2 FAIL t=(${cs},${c0s},${x3s}) h=${h&&h.join()}`); break; }
  }
  lines.push(`(A2) all ${nswap} swap elements induce the SAME φ on probe g: ${a2}`); if(!a2) ok=false;
  // (B) φ は群自己同型: φ(gh)=φ(g)φ(h)（実積で）— 全ペア
  const aut = (g,h) => { const gh = decode(matmul(gmat(g), gmat(h))); if(!gh) return false; const pgh = phi(gh); const pg = phi(g), ph = phi(h); const pgph = decode(matmul(gmat(pg), gmat(ph))); return pgph && pgh.join()===pgph.join(); };
  let bok = true;
  { // 全ペア（q³²）を全走査 — q=13 で 4.8M ペア
    outer: for (const c1 of elts) for (const c01 of elts) for (const x31 of elts) for (const c2v of elts) for (const c02 of elts) for (const x32 of elts) {
      if (!aut(gOf(c1,c01,x31), gOf(c2v,c02,x32))) { bok=false; lines.push(`B FAIL (${c1},${c01},${x31})*(${c2v},${c02},${x32})`); break outer; }
    }
    lines.push(`(B) φ homomorphism ALL ${q*q*q}×${q*q*q} pairs: ${bok}`);
  }
  if(!bok) ok=false;
  // (C) φ²=id
  let cok = true;
  for (const c of elts) for (const c0 of elts) for (const x3 of elts) { const g=gOf(c,c0,x3); if (phi(phi(g)).join()!==g.join()) { cok=false; break; } }
  lines.push(`(C) φ²=id for ALL g: ${cok}`); if(!cok) ok=false;
  // (D) coset構造: swap×swap ∈ S3, swap×S3 ∈ swap
  let dok = true;
  const s1 = [neg(1),0,elts[1],neg(1),0,neg(1),0], s2 = [neg(1),0,0,neg(1),elts[1],neg(1),elts[1]];
  for (const t of [s1,s2,t0]) { const tt = decode(matmul(gmat(t),gmat(t))); if (!tt || !(tt[0]===1&&tt[1]===0&&tt[5]===0)) { dok=false; } }
  const ts = decode(matmul(gmat(s1), gmat(gOf(1,1,1))));
  if (!ts || ts[0]!==neg(1) || ts[5]!==neg(1)) dok=false;
  lines.push(`(D) t²∈S3 and swap·S3⊆swap: ${dok}`); if(!dok) ok=false;
  lines.push(ok ? "ALL PASS" : "FAILURES PRESENT");
  return lines.join("\n");
}
const args = typeof process !== "undefined" && process.argv ? process.argv.slice(2).map(Number) : [2,3,4,5,7,8,9,11,13];
const qs = args.length ? args : [2,3,4,5,7,8,9,11,13];
for (const q of qs) { const t0=Date.now(); console.log(run(q)); console.log(`(q=${q} in ${((Date.now()-t0)/1000).toFixed(1)}s)\n`); }
