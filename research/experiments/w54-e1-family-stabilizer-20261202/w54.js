#!/usr/bin/env node
// w54.js — K1527 verifier: e1-family uniform stabilizer lemma (P5=P6nc=P6coll same-subgroup reason)
// Setup identical to w52-PROOF (K1516/K1521/K1522/K1525):
//   V=F_q^4, B(u,w)=u0w2+u1w3-u2w0-u3w1, p0=e3, g = l_M . kappa (kappa applied first), G0 = L.K
//   l_M (M=[[a,b],[c,d]] in SL(2,q)): e0->a e0+c e2, e2->b e0+d e2, fixes e1,p0
//   kappa(c0,c2,x3): e0->e0+c0 p0, e1->e1-c2 e0+c0 e2+x3 p0, e2->e2+c2 p0, p0->p0
// Claims (w54-PROOF.md):
//   T1 Lemma1  g(e1)~e1  =>  g=l_M (kappa part trivial)
//   T2 ThmA    Stab_ord(e1, e1+w+t p0) = { l_M : M w = w }  (independent of t, all char)
//   T3         |Stab_SL2(w)|=q (w!=0), param family iso (F_q,+); w=e2 -> exactly U^-={l_[1,0,c,1]}
//   T4         family constancy: all t give same 4x4 stabilizer set; w=0 (t!=0) -> whole L (P6coll)
//   T5         N_G0(U^-) = { l_[a,0,c,a^-1] kappa(c0,0,x3) } (full G0 enum, q<=13)
//   T5B/C      K'={kappa(c0,0,x3)} centralizes U^- elementwise; C_G0(U^-)=<l_-I>.U^-.K' (full enum q<=9)
//   T6         ordered-orbit separation P(e2,t) vs P(e2,s), t!=s (via N; full brute q<=5)
//   T7         unordered: {s: P(e2,t)~unord P(e2,s)} = {t,-t}; |Stab_unord|: t=0 -> 2q, else q odd/2q even (full G0, q<=7)
//   T8         Stab(e1)=L (|q(q^2-1)|), Stab(e2)={l_[a,0,c,a^-1]kappa(c0,0,x3)} (|q^3(q-1)|) (full enum q<=9, direction q>9)
//   T9         S_P3 = U^- x K' elementwise: product law additive, P3 rep pair stabilized
'use strict';
const QLIST = (process.argv.length > 2) ? process.argv.slice(2).map(Number) : [2,3,4,5,7,8,9,11,13];

function makeGF(q) {
  let p = 2; while (q % p !== 0) p++;
  let e = 1, t = q; while (t !== p) { t /= p; e++; }
  let poly = null;
  if (e > 1) {
    if (q === 4) poly = [1,1,1];
    else if (q === 8) poly = [1,1,0,1];
    else if (q === 9) poly = [1,0,1];
    else if (q === 16) poly = [1,1,0,0,1];
    else if (q === 25) poly = [2,0,1]; // x^2+2 over F5 (2 is a non-residue mod 5)
    else if (q === 27) poly = [1,2,0,1]; // x^3+2x+1 over F3
    else throw new Error('no poly for q=' + q);
  }
  const digits = (x) => { const a = []; for (let i = 0; i < e; i++) a.push(Math.floor(x / Math.pow(p, i)) % p); return a; };
  const fromDig = (a) => a.reduce((s, c, i) => s + c * Math.pow(p, i), 0);
  const pmul = (a, b) => { const r = new Array(a.length + b.length - 1).fill(0); for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] = (r[i + j] + a[i] * b[j]) % p; return r; };
  const pmod = (a) => { a = a.slice(); while (a.length > e) { const d = a.length - 1; const c = a[d]; if (c !== 0) for (let i = 0; i <= e; i++) a[d - e + i] = ((a[d - e + i] - c * poly[i]) % p + p) % p; a.length = d; } return a.map(x => ((x % p) + p) % p); };
  const ADD = [], SUB = [], MUL = [], NEG = new Array(q);
  for (let x = 0; x < q; x++) { ADD[x] = []; SUB[x] = []; MUL[x] = []; }
  for (let x = 0; x < q; x++) {
    const dx = digits(x);
    NEG[x] = fromDig(dx.map(c => (p - c) % p));
    for (let y = 0; y < q; y++) {
      const dy = digits(y);
      ADD[x][y] = fromDig(dx.map((c, i) => (c + dy[i]) % p));
      SUB[x][y] = fromDig(dx.map((c, i) => (c - dy[i] + p) % p));
      MUL[x][y] = e === 1 ? (x * y) % p : fromDig(pmod(pmul(dx, dy)));
    }
  }
  const INV = new Array(q).fill(-1);
  for (let x = 1; x < q; x++) for (let y = 1; y < q; y++) if (MUL[x][y] === 1) { INV[x] = y; break; }
  for (let x = 1; x < q; x++) if (INV[x] < 0) throw new Error('inv missing ' + x);
  const basis = []; for (let i = 0; i < e; i++) basis.push(Math.pow(p, i));
  return { q, p, e, basis, elems: Array.from({length:q},(_,i)=>i), add:(a,b)=>ADD[a][b], sub:(a,b)=>SUB[a][b], mul:(a,b)=>MUL[a][b], inv:(a)=>INV[a], neg:(a)=>NEG[a] };
}

function matmul(F, A, B) { const C = new Array(16).fill(0);
  for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) { let s = 0; for (let k = 0; k < 4; k++) s = F.add(s, F.mul(A[k*4+i], B[j*4+k])); C[j*4+i] = s; } return C; }
function matvec(F, A, v) { const r = [0,0,0,0];
  for (let j = 0; j < 4; j++) { const vj = v[j]; if (vj === 0) continue;
    r[0] = F.add(r[0], F.mul(A[j*4+0], vj)); r[1] = F.add(r[1], F.mul(A[j*4+1], vj));
    r[2] = F.add(r[2], F.mul(A[j*4+2], vj)); r[3] = F.add(r[3], F.mul(A[j*4+3], vj)); } return r; }
function inv4(F, A) {
  const rows = []; for (let i = 0; i < 4; i++) rows.push([A[i],A[4+i],A[8+i],A[12+i], i===0?1:0, i===1?1:0, i===2?1:0, i===3?1:0]);
  for (let col = 0; col < 4; col++) {
    let piv = -1; for (let r = col; r < 4; r++) if (rows[r][col] !== 0) { piv = r; break; }
    if (piv < 0) throw new Error('singular');
    [rows[col], rows[piv]] = [rows[piv], rows[col]];
    const iv = F.inv(rows[col][col]); rows[col] = rows[col].map(x => F.mul(x, iv));
    for (let r = 0; r < 4; r++) if (r !== col && rows[r][col] !== 0) { const f = rows[r][col]; rows[r] = rows[r].map((x, k) => F.sub(x, F.mul(f, rows[col][k]))); }
  }
  const R = new Array(16).fill(0); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) R[j*4+i] = rows[i][4+j]; return R; }
function lmat(F, M) { const [a,b,c,d] = M; return [a,0,c,0, 0,1,0,0, b,0,d,0, 0,0,0,1]; }
function kmat(F, c0, c2, x3) { const nc2 = F.neg(c2); return [1,0,0,c0, nc2,1,c0,x3, 0,0,1,c2, 0,0,0,1]; }
function projEq(F, u, v) {
  let i = 0; while (i < 4 && u[i] === 0) i++; if (i === 4) return false;
  let j = 0; while (j < 4 && v[j] === 0) j++; if (j === 4) return false;
  const lam = F.mul(v[i], F.inv(u[i]));
  for (let k = 0; k < 4; k++) if (F.mul(lam, u[k]) !== v[k]) return false; return true; }
function matmul2(F, A, B) { return [
  F.add(F.mul(A[0],B[0]), F.mul(A[1],B[2])), F.add(F.mul(A[0],B[1]), F.mul(A[1],B[3])),
  F.add(F.mul(A[2],B[0]), F.mul(A[3],B[2])), F.add(F.mul(A[2],B[1]), F.mul(A[3],B[3]))]; }

function sl2list(F) {
  const out = [];
  for (const a of F.elems) for (const b of F.elems) {
    if (a !== 0) { const iv = F.inv(a);
      for (const c of F.elems) { const d = F.mul(F.add(1, F.mul(b,c)), iv); out.push([a,b,c,d]); } }
    else if (b !== 0) { const c = F.neg(F.inv(b)); for (const d of F.elems) out.push([0,b,c,d]); }
  }
  return out;
}

let FAILED = 0;
function chk(name, ok, detail) { if (!ok) { FAILED++; console.log('FAIL ' + name + (detail ? ' :: ' + detail : '')); } else if (process.env.W54_VERBOSE) console.log('PASS ' + name + (detail ? ' :: ' + detail : '')); return ok; }

function run(q) {
  const T0 = Date.now();
  const F = makeGF(q);
  const SL2 = sl2list(F);
  chk('SANITY_SL2SIZE', SL2.length === q*(q*q-1), `q=${q} got ${SL2.length} expect ${q*(q*q-1)}`);
  const e0v=[1,0,0,0], e1v=[0,1,0,0], e2v=[0,0,1,0], p0v=[0,0,0,1];
  const Jform = (u,w) => F.sub(F.add(F.mul(u[0],w[2]), F.mul(u[1],w[3])), F.add(F.mul(u[2],w[0]), F.mul(u[3],w[1])));
  const basis4 = [e0v,e1v,e2v,p0v];
  let syn = true;
  for (const M of SL2) { const A = lmat(F,M);
    for (const u of basis4) for (const w of basis4) if (Jform(matvec(F,A,u), matvec(F,A,w)) !== Jform(u,w)) syn = false; }
  for (const c0 of (q<=9?F.elems:[0,1])) for (const c2 of (q<=9?F.elems:[0,1])) for (const x3 of (q<=9?F.elems:[0,1])) {
    const A = kmat(F,c0,c2,x3);
    for (const u of basis4) for (const w of basis4) if (Jform(matvec(F,A,u), matvec(F,A,w)) !== Jform(u,w)) syn = false; }
  chk('SANITY_SYMP', syn, `q=${q}`);

  // T1: kappa-kill
  let t1 = true;
  for (const M of SL2) { const [a,b,c,d] = M;
    for (const c0 of F.elems) for (const c2 of F.elems) { if (c0===0 && c2===0) continue;
      const nc2 = F.neg(c2);
      const x0 = F.add(F.mul(nc2,a), F.mul(c0,b));   // -c2 a + c0 b
      const x2 = F.add(F.mul(nc2,c), F.mul(c0,d));   // -c2 c + c0 d
      if (x0===0 && x2===0) t1 = false; } }
  for (const x3 of F.elems) { if (x3===0) continue;
    const g = matmul(F, lmat(F,[1,0,0,1]), kmat(F,0,0,x3));
    if (projEq(F, e1v, matvec(F,g,e1v))) t1 = false; }
  chk('T1_KAPPAKILL', t1, `q=${q}`);

  // T2: uniform lemma, both directions
  let Wsample = [];
  for (const x of F.elems) for (const y of F.elems) if (x!==0||y!==0) Wsample.push([x,y]);
  if (Wsample.length > 80) Wsample = [[1,0],[0,1],[1,1],[1,F.neg(1)],[1,2],[2,1],[1,3],[3,1],[2,3],[3,2],[1,4],[4,1],[5,2],[2,5],[5,3],[3,5],[7,1],[1,7],[7,2],[2,7]].filter(([x,y])=> x<q && y<q && (x!==0||y!==0));
  let Tset = F.elems; if (q > 16) Tset = [...new Set([0,1,F.p,F.basis[1]||1])];
  let t2 = true, t2c = 0;
  for (const w of Wsample) { const x = w[0], y = w[1];
    for (const M of SL2) { const [a,b,c,d] = M; const A = lmat(F,M);
      const fixes = F.add(F.mul(a,x), F.mul(b,y)) === x && F.add(F.mul(c,x), F.mul(d,y)) === y;
      for (const t of Tset) {
        const second = [x,1,y,t]; // e1 + w + t p0
        const stab = projEq(F, e1v, matvec(F,A,e1v)) && projEq(F, second, matvec(F,A,second));
        if (stab !== fixes) t2 = false;
        t2c++; } } }
  chk('T2_UNIFORM', t2, `q=${q} checks=${t2c}`);

  // T3: structure of Stab_SL2(w)
  let t3 = true;
  for (const w of Wsample) { const x = w[0], y = w[1];
    const key = (M) => M.join(',');
    const Stab = SL2.filter(M => F.add(F.mul(M[0],x),F.mul(M[1],y))===x && F.add(F.mul(M[2],x),F.mul(M[3],y))===y);
    if (Stab.length !== q) { t3 = false; continue; }
    let u = null;
    for (const uu of Wsample) { const dd = F.sub(F.mul(x,uu[1]), F.mul(y,uu[0])); if (dd !== 0) { const iv = F.inv(dd); u = [F.mul(iv,uu[0]), F.mul(iv,uu[1])]; break; } }
    if (!u) { t3 = false; continue; }
    const B2 = [x, u[0], y, u[1]], B2inv = [u[1], F.neg(u[0]), F.neg(y), x];
    const fam = F.elems.map(al => matmul2(F, matmul2(F, B2, [1, al, 0, 1]), B2inv));
    const S1 = new Set(Stab.map(key)), S2 = new Set(fam.map(key));
    let eq = S1.size===q && S2.size===q; for (const k of S1) if (!S2.has(k)) eq=false; for (const k of S2) if (!S1.has(k)) eq=false;
    if (!eq) { t3 = false; continue; }
    const alphaOf = (M) => { const mu0 = F.sub(F.add(F.mul(M[0],u[0]), F.mul(M[1],u[1])), u[0]);
      const mu1 = F.sub(F.add(F.mul(M[2],u[0]), F.mul(M[3],u[1])), u[1]);
      if (x !== 0) return F.mul(mu0, F.inv(x)); if (y !== 0) return F.mul(mu1, F.inv(y)); return 0; };
    const aToI = new Map(); fam.forEach((M,i)=>aToI.set(alphaOf(M), i));
    if (aToI.size !== q) { t3 = false; continue; }
    for (const Ma of fam) for (const Mb of fam) {
      const P = matmul2(F, Ma, Mb);
      const expI = aToI.get(F.add(alphaOf(Ma), alphaOf(Mb)));
      if (expI === undefined || key(P) !== key(fam[expI])) t3 = false; }
    if (x===0 && y===1) { const exp = new Set(F.elems.map(c => key([1,0,c,1])));
      let eq2 = Stab.length===q; for (const M of Stab) if (!exp.has(key(M))) eq2=false;
      for (const k of exp) if (!S1.has(k)) eq2=false;
      if (!eq2) t3 = false; } }
  chk('T3_STABSTRUCT', t3, `q=${q}`);

  // T4: family constancy
  let t4 = true;
  for (const t of F.elems) {
    const pair2 = [0,1,1,t]; // e1+e2+t p0
    for (const c of F.elems) { const A = lmat(F,[1,0,c,1]);
      if (!(projEq(F,e1v,matvec(F,A,e1v)) && projEq(F,pair2,matvec(F,A,pair2)))) t4 = false; }
    for (const M of SL2) { if (M[0]===1 && M[1]===0 && M[3]===1) continue; const A = lmat(F,M);
      if (projEq(F, pair2, matvec(F,A,pair2))) t4 = false; }
    if (t !== 0) { const pairc = [0,1,0,t]; // P6coll rep e1+t p0
      for (const M of SL2) { const A = lmat(F,M);
        if (!(projEq(F,e1v,matvec(F,A,e1v)) && projEq(F,pairc,matvec(F,A,pairc)))) t4 = false; } } }
  chk('T4_FAMILY', t4, `q=${q}`);

  // --- T5 normalizer (full G0 enum for q<=13) ---
  const lOf = (c) => lmat(F,[1,0,c,1]);
  const Uminus = new Set(F.elems.map(c => lOf(c).join(',')));
  const Lset = new Set(SL2.map(M => lmat(F,M).join(',')));
  const expectedN = new Set();
  for (const a of F.elems) if (a!==0) for (const c of F.elems) for (const c0 of F.elems) for (const x3 of F.elems)
    expectedN.add(matmul(F, lmat(F,[a,0,c,F.inv(a)]), kmat(F,c0,0,x3)).join(','));
  if (q <= 13) {
    const kinvArr = new Array(q*q*q);
    for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems)
      kinvArr[(c0*q + c2)*q + x3] = inv4(F, kmat(F,c0,c2,x3));
    const lInv = SL2.map(M => inv4(F, lmat(F,M)));
    const lBas = F.basis.map(bw => lOf(bw));
    const found = new Set();
    for (let mi = 0; mi < SL2.length; mi++) { const M = SL2[mi]; const A = lmat(F,M); const Ai = lInv[mi];
      for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems) {
        const K = kmat(F,c0,c2,x3); const g = matmul(F, A, K);
        const ginv = matmul(F, kinvArr[(c0*q + c2)*q + x3], Ai);
        let inN = true;
        for (let bi = 0; bi < lBas.length; bi++) {
          const conj = matmul(F, matmul(F, g, lBas[bi]), ginv);
          if (!Uminus.has(conj.join(','))) { inN = false; break; } }
        if (inN) found.add(g.join(',')); } }
    let eqN = found.size === expectedN.size; if (eqN) { for (const k of found) if (!expectedN.has(k)) { eqN = false; break; } }
    if (eqN) for (const k of expectedN) if (!found.has(k)) { eqN = false; break; }
    chk('T5_NORMALIZER', eqN, `q=${q} |N|=${found.size} expected=${expectedN.size}`);
  }
  // T5B: K' centralizes U^- elementwise (all q)
  let t5b = true;
  for (const c0 of F.elems) for (const x3 of F.elems) for (const c of F.elems) {
    const K = kmat(F,c0,0,x3), L = lOf(c);
    if (matmul(F,L,K).join(',') !== matmul(F,K,L).join(',')) t5b = false; }
  chk('T5B_KPRIME_CENTRALIZES', t5b, `q=${q}`);
  // T5C: C_G0(U^-) = <l_-I> . U^- . K' (full enum q<=9)
  if (q <= 9) {
    const expectedC = new Set();
    for (const eps of [1, F.neg(1)]) for (const c of F.elems) for (const c0 of F.elems) for (const x3 of F.elems)
      expectedC.add(matmul(F, lmat(F,[eps,0,F.mul(eps,c),eps]), kmat(F,c0,0,x3)).join(','));
    const found = new Set();
    for (const M of SL2) { const A = lmat(F,M); const Ai = inv4(F,A);
      for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems) {
        const g = matmul(F, A, kmat(F,c0,c2,x3)); const ginv = inv4(F,g);
        let inC = true;
        for (const bw of F.basis) { const lb = lOf(bw);
          if (matmul(F, matmul(F, g, lb), ginv).join(',') !== lb.join(',')) { inC = false; break; } }
        if (inC) found.add(g.join(',')); } }
    let eqC = found.size === expectedC.size; if (eqC) { for (const k of found) if (!expectedC.has(k)) { eqC=false; break; } }
    if (eqC) for (const k of expectedC) if (!found.has(k)) { eqC = false; break; }
    chk('T5C_CENTRALIZER', eqC, `q=${q} |C|=${found.size} expected=${expectedC.size}`);
  }

  // T6: ordered orbit separation via N (all q, constructed family) + full brute q<=5
  let Sset6 = F.elems; if (q > 13) Sset6 = [...new Set([0,1,2,F.p,F.basis[1]||1])];
  let t6 = true, t6c = 0;
  for (const a of F.elems) if (a!==0) for (const c of F.elems) for (const c0 of F.elems) for (const x3 of F.elems) {
    const g = matmul(F, lmat(F,[a,0,c,F.inv(a)]), kmat(F,c0,0,x3));
    for (const t of Sset6) for (const s of Sset6) { if (t===s) continue;
      if (projEq(F,e1v,matvec(F,g,e1v)) && projEq(F,[0,1,1,s],matvec(F,g,[0,1,1,t]))) t6 = false;
      t6c++; } }
  chk('T6_ORBSEP_NORMALIZER', t6, `q=${q} checks=${t6c}`);
  if (q <= 5) { let t6b = true;
    for (const M of SL2) { const A = lmat(F,M);
      for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems) {
        const g = matmul(F, A, kmat(F,c0,c2,x3));
        for (const t of F.elems) for (const s of F.elems) { if (t===s) continue;
          if (projEq(F,e1v,matvec(F,g,e1v)) && projEq(F,[0,1,1,s],matvec(F,g,[0,1,1,t]))) t6b = false; } } }
    chk('T6B_ORBSEP_FULL', t6b, `q=${q}`); }

  // T7: unordered orbit relation (full G0, q<=7)
  if (q <= 7) { let t7 = true;
    for (const t of F.elems) { const A = [0,1,1,t];
      const hits = new Set(); let stabU = 0;
      for (const M of SL2) { const Lm = lmat(F,M);
        for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems) {
          const g = matmul(F, Lm, kmat(F,c0,c2,x3));
          const i1 = matvec(F,g,e1v), ia = matvec(F,g,A);
          for (const s of F.elems) {
            if ((projEq(F,e1v,i1) && projEq(F,[0,1,1,s],ia)) || (projEq(F,[0,1,1,s],i1) && projEq(F,e1v,ia))) hits.add(s); }
          if ((projEq(F,e1v,i1)&&projEq(F,A,ia)) || (projEq(F,A,i1)&&projEq(F,e1v,ia))) stabU++; } }
      const expected = new Set([t, F.neg(t)]);
      let ok = hits.size === expected.size; if (ok) { for (const k of hits) if (!expected.has(k)) { ok=false; break; } }
      const expStabU = (t === 0) ? 2*q : (F.p === 2 ? 2*q : q);
      if (!ok || stabU !== expStabU) t7 = false; }
    chk('T7_UNORD', t7, `q=${q}`); }

  // T8: point stabilizers
  if (q <= 9) {
    const s1 = new Set(), s2 = new Set();
    for (const M of SL2) { const A = lmat(F,M);
      for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems) {
        const g = matmul(F, A, kmat(F,c0,c2,x3));
        if (projEq(F, e1v, matvec(F,g,e1v))) s1.add(g.join(','));
        if (projEq(F, e2v, matvec(F,g,e2v))) s2.add(g.join(',')); } }
    let ok1 = s1.size === Lset.size && s1.size === q*(q*q-1);
    if (ok1) for (const k of s1) if (!Lset.has(k)) { ok1=false; break; }
    chk('T8_STAB_E1', ok1, `q=${q} |Stab(e1)|=${s1.size} expect ${q*(q*q-1)}`);
    const exp2 = new Set();
    for (const a of F.elems) if (a!==0) for (const c of F.elems) for (const c0 of F.elems) for (const x3 of F.elems)
      exp2.add(matmul(F, lmat(F,[a,0,c,F.inv(a)]), kmat(F,c0,0,x3)).join(','));
    let ok2 = s2.size === exp2.size && s2.size === q*q*q*(q-1);
    if (ok2) { for (const k of s2) if (!exp2.has(k)) { ok2=false; break; } for (const k of exp2) if (!s2.has(k)) { ok2=false; break; } }
    chk('T8_STAB_E2', ok2, `q=${q} |Stab(e2)|=${s2.size} expect ${q*q*q*(q-1)}`);
  } else {
    // direction checks (kappa sampled for q>13, full for 11<=q<=13)
    const kS = q <= 13 ? F.elems : [...new Set([0,1,2,F.p,F.basis[1]||1])];
    let ok = true;
    for (const M of SL2) if (M[1] !== 0) { const A = lmat(F,M);
      for (const c0 of kS) for (const c2 of kS) for (const x3 of kS)
        if (projEq(F,e2v, matvec(F, matmul(F,A,kmat(F,c0,c2,x3)), e2v))) ok = false; }
    for (const M of SL2) { const A = lmat(F,M);
      for (const c2 of F.elems) if (c2!==0) for (const c0 of [0,1]) for (const x3 of [0,1])
        if (projEq(F,e2v, matvec(F, matmul(F,A,kmat(F,c0,c2,x3)), e2v))) ok = false; }
    chk('T8_STAB_E2_DIR', ok, `q=${q} kappaSample=${q<=13?'full':'sample'}`);
  }

  // T9: S_P3 = U^- x K'
  let t9 = true;
  { const N = q <= 9 ? q : 6;
    const cs = F.elems.slice(0,N);
    for (const c of cs) for (const c0 of cs) for (const x3 of cs)
      for (const c2 of cs) for (const c02 of cs) for (const x32 of cs) {
        const g = matmul(F, lOf(c), kmat(F,c0,0,x3));
        const h = matmul(F, lOf(c2), kmat(F,c02,0,x32));
        const exp = matmul(F, lOf(F.add(c,c2)), kmat(F,F.add(c0,c02),0,F.add(x3,x32)));
        if (matmul(F,g,h).join(',') !== exp.join(',')) t9 = false;
        if (!(projEq(F,e2v,matvec(F,g,e2v)) && projEq(F,[0,0,1,1],matvec(F,g,[0,0,1,1])))) t9 = false; } }
  chk('T9_P3_FACTOR', t9, `q=${q}`);

  console.log(`q=${q} done in ${((Date.now()-T0)/1000).toFixed(1)}s` + (FAILED===0 ? ' (all pass so far)' : ''));
}

for (const q of QLIST) {
  try { run(q); } catch (err) { FAILED++; console.log(`FAIL EXCEPTION q=${q}: ${err.message}`); }
}
console.log(FAILED === 0 ? 'ALL PASS' : `FAILURES: ${FAILED}`);
process.exit(FAILED === 0 ? 0 : 1);
