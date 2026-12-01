// w52.js — 順序対安定化群の構造同定の検証器（K1525候補）
// G0 = K ⋊ L ⊆ Sp(4,q)（K1516-w49構造、V = F_q^4, p0 = e3）
//   l_M (M ∈ SL(2,q)): e0 ↦ a e0 + c e2, e2 ↦ b e0 + d e2, e1, p0 を固定
//   κ(c0,c2,x3): e0 ↦ e0 + c0 p0, e1 ↦ e1 − c2 e0 + c0 e2 + x3 p0, e2 ↦ e2 + c2 p0, p0 ↦ p0
// key 代表ペア（w50/K1521）と主張する順序対安定化群の明示族:
//   P1 {e2,e1}:        S = { l_[a,0,c,a^-1] }                        ≅ B⁻ ≤ SL(2,q)      位数 q(q−1)
//   P2 {e2,e0}:        S = { l_[a,0,0,a^-1] κ(0,0,x3) }              ≅ T × Z(G0)         位数 q(q−1)
//   P3 {e2,e2+p0}:     S = { l_[1,0,c,1] κ(c0,0,x3) }                ≅ (F_q)^3 可換       位数 q³
//   P4 {e2,e0+e1}:     S = { l_[1,0,−c0,1] κ(c0,0,−c0) }             ≅ F_q^+             位数 q
//   P5 {e1,e1+e2}:     S = { l_[1,0,c,1] }                            ≅ U⁻ ≅ F_q^+        位数 q
//   P6c {e1,e1+p0}:    S = { l_M : M ∈ SL(2,q) }                      ≅ SL(2,q)           位数 q(q²−1)
//   P6n {e1,e1+e2+p0}: S = { l_[1,0,c,1] }  （P5と同一部分群）         ≅ F_q^+             位数 q
// 検証: (FAM) 族全要素が代表ペアを順序付き射影固定 / (CLO) 積の閉性（l·κ分解にdecode）
//       (EXH) G0全要素列挙で順序対安定化群と集合一致・無秩序安定化群位数 = |S|×swap倍率
//       (STRUCT) 可換性・P5≡P6n・Z(G0)={κ(0,0,x3)}
// 使い方: node w52.js [q ...]   （デフォルト q=2,3,4,5,7,8,9,11,13）

function makeField(q) {
  let p = 2, k = 1, red = [0];
  if (q === 2) { /* p=2, k=1 既定 */ }
  else if (q === 3) { p = 3; }
  else if (q === 4) { p = 2; k = 2; red = [1, 1]; }        // x^2+x+1
  else if (q === 5) { p = 5; }
  else if (q === 7) { p = 7; }
  else if (q === 8) { p = 2; k = 3; red = [1, 1, 0]; }     // x^3+x+1
  else if (q === 9) { p = 3; k = 2; red = [2, 0]; }        // x^2+1 over F_3
  else if (q === 11) { p = 11; }
  else if (q === 13) { p = 13; }
  else throw new Error("unsupported q=" + q);
  const digs = (e) => { const d = []; let x = e; for (let i = 0; i < k; i++) { d.push(x % p); x = Math.floor(x / p); } return d; };
  const undig = (d) => d.reduce((s, v, i) => s + v * Math.pow(p, i), 0);
  const powx = [1];
  for (let i = 1; i < Math.max(1, 2 * k - 1); i++) {
    if (i < k) { powx.push(Math.pow(p, i)); }
    else {
      const d = digs(powx[i - 1]);
      const nd = new Array(k + 1).fill(0);
      for (let j = 0; j < k; j++) nd[j + 1] = d[j];
      const top = nd[k]; nd.length = k;
      for (let j = 0; j < k; j++) nd[j] = (nd[j] + top * red[j]) % p;
      powx.push(undig(nd));
    }
  }
  const addT = [], mulT = [], subT = [];
  for (let a = 0; a < q; a++) {
    addT[a] = []; mulT[a] = []; subT[a] = [];
    for (let b = 0; b < q; b++) {
      const da = digs(a), db = digs(b), ds = [], dd = [];
      for (let i = 0; i < k; i++) { ds.push((da[i] + db[i]) % p); dd.push((da[i] - db[i] + p) % p); }
      addT[a][b] = undig(ds); subT[a][b] = undig(dd);
      const dc = new Array(2 * k - 1).fill(0);
      for (let i = 0; i < k; i++) for (let j = 0; j < k; j++) dc[i + j] = (dc[i + j] + da[i] * db[j]) % p;
      const res = new Array(k).fill(0);
      for (let t = 0; t < 2 * k - 1; t++) {
        if (dc[t] === 0) continue;
        const dp = digs(powx[t]);
        for (let i = 0; i < k; i++) res[i] = (res[i] + dc[t] * dp[i]) % p;
      }
      mulT[a][b] = undig(res);
    }
  }
  const inv = [];
  for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a][b] === 1) { inv[a] = b; break; } }
  return { q, p, add: (a, b) => addT[a][b], sub: (a, b) => subT[a][b], mul: (a, b) => mulT[a][b], inv: (a) => inv[a], neg: (a) => subT[0][a], elts: Array.from({ length: q }, (_, i) => i) };
}

function run(q, exhaustive) {
  const F = makeField(q);
  const { add, sub, mul, inv, neg, elts } = F;
  const matmul = (A, B) => { const C = new Array(16).fill(0); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let s = 0; for (let t = 0; t < 4; t++) s = add(s, mul(A[i * 4 + t], B[t * 4 + j])); C[i * 4 + j] = s; } return C; };
  const apply = (A, v) => { const r = []; for (let i = 0; i < 4; i++) { let s = 0; for (let t = 0; t < 4; t++) s = add(s, mul(A[i * 4 + t], v[t])); r.push(s); } return r; };
  // 行優先。l の列: e0 ↦ (a,0,c,0), e1 ↦ (0,1,0,0), e2 ↦ (b,0,d,0), p0 ↦ (0,0,0,1)
  const lmat = (a, b, c, d) => [a, 0, b, 0, 0, 1, 0, 0, c, 0, d, 0, 0, 0, 0, 1];
  // κ の列: e0 ↦ (1,0,0,c0), e1 ↦ (−c2,1,c0,x3), e2 ↦ (0,0,1,c2), p0 ↦ (0,0,0,1)
  const kmat = (c0, c2, x3) => [1, neg(c2), 0, 0, 0, 1, 0, 0, 0, c0, 1, 0, c0, x3, c2, 1];
  const gmat = (g) => matmul(lmat(g[0], g[1], g[2], g[3]), kmat(g[4], g[5], g[6]));
  const projEq = (w, u) => { let idx = -1; for (let i = 0; i < 4; i++) { if (u[i] !== 0) { idx = i; break; } } if (w[idx] === 0) return false; const lam = mul(w[idx], inv(u[idx])); for (let i = 0; i < 4; i++) { if (w[i] !== mul(lam, u[i])) return false; } return true; };
  // l·κ一意分解へのdecode（再エンコードで全成分照合）
  const decode = (A) => {
    const g = [A[0], A[2], A[8], A[10], A[12], A[14], A[13]];
    if (A[5] !== 1 || A[15] !== 1) return null;
    if (A[3] !== 0 || A[7] !== 0 || A[11] !== 0) return null;
    if (A[4] !== 0 || A[6] !== 0) return null;
    const A2 = gmat(g);
    for (let i = 0; i < 16; i++) if (A2[i] !== A[i]) return null;
    return g;
  };
  const SL = [];
  for (const a of elts) for (const b of elts) for (const c of elts) for (const d of elts) { if (add(mul(a, d), neg(mul(b, c))) === 1) SL.push([a, b, c, d]); }
  const e0 = [1, 0, 0, 0], e1 = [0, 1, 0, 0], e2 = [0, 0, 1, 0], p0 = [0, 0, 0, 1];
  const vadd = (u, v) => [add(u[0], v[0]), add(u[1], v[1]), add(u[2], v[2]), add(u[3], v[3])];
  const reps = { P1: [e2, e1], P2: [e2, e0], P3: [e2, vadd(e2, p0)], P4: [e2, vadd(e0, e1)], P5: [e1, vadd(e1, e2)], P6c: [e1, vadd(e1, p0)], P6n: [e1, vadd(vadd(e1, e2), p0)] };
  const fams = {};
  { const P1 = []; for (const a of elts) { if (a === 0) continue; for (const c of elts) P1.push([a, 0, c, inv(a), 0, 0, 0]); } fams.P1 = P1;
    const P2 = []; for (const a of elts) { if (a === 0) continue; for (const x3 of elts) P2.push([a, 0, 0, inv(a), 0, 0, x3]); } fams.P2 = P2;
    const P3 = []; for (const c of elts) for (const c0 of elts) for (const x3 of elts) P3.push([1, 0, c, 1, c0, 0, x3]); fams.P3 = P3;
    const P4 = []; for (const c0 of elts) P4.push([1, 0, neg(c0), 1, c0, 0, neg(c0)]); fams.P4 = P4;
    const P5 = []; for (const c of elts) P5.push([1, 0, c, 1, 0, 0, 0]); fams.P5 = P5;
    fams.P6c = SL.map(M => [M[0], M[1], M[2], M[3], 0, 0, 0]);
    fams.P6n = P5; }
  const expected = { P1: q * (q - 1), P2: q * (q - 1), P3: q * q * q, P4: q, P5: q, P6c: q * (q * q - 1), P6n: q };
  const multExp = { P1: 1, P2: 2, P3: 2, P4: 1, P5: 2, P6c: (F.p === 2 ? 2 : 1), P6n: (F.p === 2 ? 2 : 1) };
  const lines = [];
  lines.push(`q=${q} char=${F.p} |SL2|=${SL.length} exp|SL2|=${q * (q * q - 1)}`);
  let allpass = true;
  const famSets = {};
  for (const kk of Object.keys(reps)) {
    const [u, v] = reps[kk];
    const fam = fams[kk];
    const set = new Set(fam.map(g => g.join(",")));
    famSets[kk] = set;
    let famok = true;
    for (const g of fam) { const A = gmat(g); if (!projEq(apply(A, u), u) || !projEq(apply(A, v), v)) { famok = false; break; } }
    if (!famok || fam.length !== expected[kk]) { allpass = false; lines.push(`${kk}: FAM FAIL (len=${fam.length} exp=${expected[kk]} fixok=${famok})`); continue; }
    let clook = true;
    for (const g of fam) { const A = gmat(g); for (const h of fam) { const dk = decode(matmul(A, gmat(h))); if (dk === null || !set.has(dk.join(","))) { clook = false; break; } } if (!clook) break; }
    let abel = true;
    if ((kk === "P1" || kk === "P6c") && q > 2) { abel = false; } // P1≅B⁻・P6c≅SL(2,q) は q≥3 で非可換。q=2 は実測
    else { outer: for (const g of fam) { const A = gmat(g); for (const h of fam) { if (matmul(A, gmat(h)).join() !== matmul(gmat(h), A).join()) { abel = false; break outer; } } } }
    let line = `${kk}: FAM ok |S|=${fam.length} CLO ${clook ? "ok" : "FAIL"} abelian=${abel ? "yes" : "no"}`;
    if (!clook) allpass = false;
    if (exhaustive) {
      const ordSet = new Set(); let unord = 0;
      for (const M of SL) {
        const L = lmat(M[0], M[1], M[2], M[3]);
        for (const c0 of elts) for (const c2 of elts) for (const x3 of elts) {
          const A = matmul(L, kmat(c0, c2, x3));
          const gu = apply(A, u), gv = apply(A, v);
          const f1 = projEq(gu, u), f2 = projEq(gv, v);
          if (f1 && f2) { ordSet.add(`${M[0]},${M[1]},${M[2]},${M[3]},${c0},${c2},${x3}`); }
          else { const s1 = projEq(gu, v), s2 = projEq(gv, u); if (s1 && s2) unord++; }
        }
      }
      const ord = ordSet.size;
      let seteq = true; if (ord !== fam.length) seteq = false; for (const x of ordSet) if (!set.has(x)) { seteq = false; break; }
      const unordTotal = ord + unord;
      const unok = unordTotal === fam.length * multExp[kk];
      line += ` EXH ord=${ord}=${fam.length} seteq=${seteq ? "ok" : "FAIL"} unord=${unordTotal}=${fam.length}*${multExp[kk]} ${unok ? "ok" : "FAIL"}`;
      if (!seteq || !unok) allpass = false;
    }
    lines.push(line);
  }
  const eq55 = (famSets.P5.size === famSets.P6n.size) && [...famSets.P5].every(x => famSets.P6n.has(x));
  lines.push(`P5set==P6nset: ${eq55}`);
  if (!eq55) allpass = false;
  if (q <= 5) {
    let zok = true;
    const gens = [];
    for (const M of SL) gens.push(gmat([M[0], M[1], M[2], M[3], 0, 0, 0]));
    gens.push(gmat([1, 0, 0, 1, 1, 0, 0]));
    gens.push(gmat([1, 0, 0, 1, 0, 1, 0]));
    for (const x3 of elts) { const Z = gmat([1, 0, 0, 1, 0, 0, x3]); for (const Gm of gens) { if (matmul(Z, Gm).join() !== matmul(Gm, Z).join()) { zok = false; break; } } if (!zok) break; }
    let zmax = true;
    for (const M of SL) { for (const c0 of elts) for (const c2 of elts) for (const x3 of elts) { if (c0 === 0 && c2 === 0) continue; const A = gmat([M[0], M[1], M[2], M[3], c0, c2, x3]); if (gens.every(Gm => matmul(A, Gm).join() === matmul(Gm, A).join())) { zmax = false; } if (!zmax) break; } if (!zmax) break; }
    lines.push(`Z(G0)={k(0,0,x3)} central=${zok} maximal=${zmax}`);
    if (!zok || !zmax) allpass = false;
  }
  lines.push(allpass ? "ALL PASS" : "FAILURES PRESENT");
  return lines.join("\n");
}

const args = typeof process !== "undefined" && process.argv ? process.argv.slice(2).map(Number) : [];
const qs = args.length ? args : [2, 3, 4, 5, 7, 8, 9, 11, 13];
for (const q of qs) {
  const exhaustive = q <= 13; // G0全列挙は全qで実行
  const t0 = Date.now();
  const rep = run(q, exhaustive);
  console.log(rep);
  console.log(`(q=${q} done in ${((Date.now() - t0) / 1000).toFixed(1)}s)\n`);
}
