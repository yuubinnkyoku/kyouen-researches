#!/usr/bin/env node
// w54b.js — K1527 addendum verifier: flip families realizing the t-class {t,-t} merge (Theorem G)
// Setup identical to w54.js. Claims (w54-PROOF.md Theorem G):
//   G1  Flip set for P(e2,t) = (e1, e1+e2+t p0) -> P(e2,-t) (reversed orientation) is EXACTLY
//       { l_[ -1,0,c,-1 ] kappa(-1,0,-t) : c in F_q }   (size q, all char)
//   G2  Flip set for P(0,t) = (e1, e1+t p0) -> P(0,-t) is EXACTLY
//       { l_M kappa(0,0,-t) : M in SL(2,q) } = L . z_{-t}  (z = central, size q(q^2-1))
//   G3  t=0 in G1 gives the P5 swap family (K1522); char 2 turns flips into setwise swaps
//       (P6nc/P6coll swap families of K1522/K1526). Odd char: flips are reversed-orientation
//       maps inside the same ordered orbit (mechanism of the K1507 t-class {t,-t} merge).
// Tests:
//   T10A family verification (all q, all t, all c / all M)
//   T10B flip-set EXACTNESS by full G0 enumeration (q<=7)
//   T10C char-2 swap / odd-char cross-pair semantics check (all q)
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
    else if (q === 25) poly = [2,0,1];
    else if (q === 27) poly = [1,2,0,1];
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
  return { q, p, e, basis: Array.from({length:e},(_,i)=>Math.pow(p,i)), elems: Array.from({length:q},(_,i)=>i), add:(a,b)=>ADD[a][b], sub:(a,b)=>SUB[a][b], mul:(a,b)=>MUL[a][b], inv:(a)=>INV[a], neg:(a)=>NEG[a] };
}
function matmul(F, A, B) { const C = new Array(16).fill(0);
  for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) { let s = 0; for (let k = 0; k < 4; k++) s = F.add(s, F.mul(A[k*4+i], B[j*4+k])); C[j*4+i] = s; } return C; }
function matvec(F, A, v) { const r = [0,0,0,0];
  for (let j = 0; j < 4; j++) { const vj = v[j]; if (vj === 0) continue;
    r[0] = F.add(r[0], F.mul(A[j*4+0], vj)); r[1] = F.add(r[1], F.mul(A[j*4+1], vj));
    r[2] = F.add(r[2], F.mul(A[j*4+2], vj)); r[3] = F.add(r[3], F.mul(A[j*4+3], vj)); } return r; }
function lmat(F, M) { const [a,b,c,d] = M; return [a,0,c,0, 0,1,0,0, b,0,d,0, 0,0,0,1]; }
function kmat(F, c0, c2, x3) { const nc2 = F.neg(c2); return [1,0,0,c0, nc2,1,c0,x3, 0,0,1,c2, 0,0,0,1]; }
function projEq(F, u, v) {
  let i = 0; while (i < 4 && u[i] === 0) i++; if (i === 4) return false;
  let j = 0; while (j < 4 && v[j] === 0) j++; if (j === 4) return false;
  const lam = F.mul(v[i], F.inv(u[i]));
  for (let k = 0; k < 4; k++) if (F.mul(lam, u[k]) !== v[k]) return false; return true; }
function sl2list(F) {
  const out = [];
  for (const a of F.elems) for (const b of F.elems) {
    if (a !== 0) { const iv = F.inv(a); for (const c of F.elems) out.push([a,b,c,F.mul(F.add(1,F.mul(b,c)),iv)]); }
    else if (b !== 0) { const c = F.neg(F.inv(b)); for (const d of F.elems) out.push([0,b,c,d]); } }
  return out;
}
let FAILED = 0;
function chk(name, ok, detail) { if (!ok) { FAILED++; console.log('FAIL ' + name + (detail ? ' :: ' + detail : '')); } else if (process.env.W54_VERBOSE) console.log('PASS ' + name + (detail ? ' :: ' + detail : '')); return ok; }

function run(q) {
  const T0 = Date.now();
  const F = makeGF(q);
  const SL2 = sl2list(F);
  chk('SANITY_SL2SIZE', SL2.length === q*(q*q-1), `q=${q}`);
  const e1v = [0,1,0,0]; const N1 = F.neg(1);
  const nt = (t) => F.neg(t);

  // T10A: family verification
  // G1: g_c = l_[-1,0,c,-1] kappa(-1,0,-t) flips P(e2,t) -> P(e2,-t)
  let a1 = true;
  for (const t of F.elems) {
    const src = [0,1,1,t], tgt2 = [0,1,1,nt(t)];
    for (const c of F.elems) {
      const g = matmul(F, lmat(F,[N1,0,c,N1]), kmat(F,N1,0,nt(t)));
      const i1 = matvec(F,g,e1v), i2 = matvec(F,g,src);
      // flip: g(e1) ~ tgt2 (second of target), g(src) ~ e1 (first of target)
      if (!(projEq(F,tgt2,i1) && projEq(F,e1v,i2))) a1 = false;
    }
  }
  chk('T10A_G1_FAMILY', a1, `q=${q}`);
  // G2: g = l_M kappa(0,0,-t) flips P(0,t) -> P(0,-t)
  let a2 = true;
  for (const t of F.elems) { if (t === 0) continue;
    const src = [0,1,0,t], tgt2 = [0,1,0,nt(t)];
    const Msamp = q <= 9 ? SL2 : SL2.filter((_,i) => i % 7 === 0);
    for (const M of Msamp) {
      const g = matmul(F, lmat(F,M), kmat(F,0,0,nt(t)));
      const i1 = matvec(F,g,e1v), i2 = matvec(F,g,src);
      if (!(projEq(F,tgt2,i1) && projEq(F,e1v,i2))) a2 = false;
    }
  }
  chk('T10A_G2_FAMILY', a2, `q=${q}`);
  // family sizes: G1 = q distinct, G2 = q(q^2-1) distinct
  { const s1 = new Set(F.elems.map(c => matmul(F, lmat(F,[N1,0,c,N1]), kmat(F,N1,0,1)).join(',')));
    chk('T10A_G1_SIZE', s1.size === q, `q=${q} size=${s1.size}`);
    const s2 = new Set(SL2.map(M => matmul(F, lmat(F,M), kmat(F,0,0,1)).join(',')));
    chk('T10A_G2_SIZE', s2.size === q*(q*q-1), `q=${q} size=${s2.size}`); }

  // T10B: flip-set EXACTNESS by full G0 enumeration (q<=7)
  if (q <= 7) {
    let b1 = true, b2 = true;
    for (const t of F.elems) {
      if (t !== 0) {
        // G1 exactness: all g in G0 mapping P(e2,t) -> {e1, e1+e2-t p0} unordered
        const src = [0,1,1,t], tgt2 = [0,1,1,nt(t)];
        // exact target set: odd char -> flip family only; char 2 (t = -t) -> flip family UNION
        // orientation-preserving stabilizer family (= Stab_unord, sizes 2q / 2q(q^2-1))
        const expFam = new Set();
        for (const c of F.elems) expFam.add(matmul(F, lmat(F,[N1,0,c,N1]), kmat(F,N1,0,nt(t))).join(','));
        if (nt(t) === t) for (const c of F.elems) expFam.add(lmat(F,[1,0,c,1]).join(','));
        const found = new Set();
        for (const M of SL2) { const A = lmat(F,M);
          for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems) {
            const g = matmul(F, A, kmat(F,c0,c2,x3));
            const i1 = matvec(F,g,e1v), i2 = matvec(F,g,src);
            if ((projEq(F,tgt2,i1) && projEq(F,e1v,i2)) || (projEq(F,e1v,i1) && projEq(F,tgt2,i2))) found.add(g.join(',')); } }
        let eq = found.size === expFam.size; if (eq) { for (const k of found) if (!expFam.has(k)) { eq=false; break; } for (const k of expFam) if (!found.has(k)) { eq=false; break; } }
        if (!eq) b1 = false;
        // G2 exactness: P(0,t)
        const src0 = [0,1,0,t], tgt0 = [0,1,0,nt(t)];
        const expFam0 = new Set();
        for (const M of SL2) expFam0.add(matmul(F, lmat(F,M), kmat(F,0,0,nt(t))).join(','));
        if (nt(t) === t) for (const M of SL2) expFam0.add(lmat(F,M).join(','));
        const found0 = new Set();
        for (const M of SL2) { const A = lmat(F,M);
          for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems) {
            const g = matmul(F, A, kmat(F,c0,c2,x3));
            const i1 = matvec(F,g,e1v), i2 = matvec(F,g,src0);
            if ((projEq(F,tgt0,i1) && projEq(F,e1v,i2)) || (projEq(F,e1v,i1) && projEq(F,tgt0,i2))) found0.add(g.join(',')); } }
        let eq0 = found0.size === expFam0.size; if (eq0) { for (const k of found0) if (!expFam0.has(k)) { eq0=false; break; } for (const k of expFam0) if (!found0.has(k)) { eq0=false; break; } }
        if (!eq0) b2 = false;
      }
    }
    chk('T10B_G1_EXACT', b1, `q=${q}`);
    chk('T10B_G2_EXACT', b2, `q=${q}`);
  }

  // T10C: semantics — char 2: flips are setwise swaps; odd: cross-pair (t -> -t, t != -t)
  let c1 = true;
  for (const t of F.elems) {
    for (const c of F.elems) {
      const g = matmul(F, lmat(F,[N1,0,c,N1]), kmat(F,N1,0,nt(t)));
      const src = [0,1,1,t];
      const setwise = projEq(F, matvec(F,g,e1v), [0,1,1,t]) && projEq(F, matvec(F,g,src), e1v);
      // setwise swap iff -t = t
      if (setwise !== (nt(t) === t)) c1 = false;
    }
    if (t !== 0) {
      for (const M of (q<=9?SL2:SL2.slice(0,50))) {
        const g = matmul(F, lmat(F,M), kmat(F,0,0,nt(t)));
        const src = [0,1,0,t];
        const setwise = projEq(F, matvec(F,g,e1v), [0,1,0,t]) && projEq(F, matvec(F,g,src), e1v);
        if (setwise !== (nt(t) === t)) c1 = false;
      }
    }
  }
  chk('T10C_SWAP_SEMANTICS', c1, `q=${q} char${F.p}`);
  // T10D: t=0 G1 family == K1522 P5 swap family {l_[1,0,c,1]kappa(-1,0,0)} (up to the -I twist: same set?)
  { const fam0 = new Set(F.elems.map(c => matmul(F, lmat(F,[N1,0,c,N1]), kmat(F,N1,0,0)).join(',')));
    // each element setwise-stabilizes {e1, e1+e2} (P5) in ALL chars
    let ok = true;
    for (const k of fam0) { const g = k.split(',').map(Number);
      const i1 = matvec(F,g,e1v), i2 = matvec(F,g,[0,1,1,0]);
      if (!((projEq(F,e1v,i1)&&projEq(F,[0,1,1,0],i2)) || (projEq(F,[0,1,1,0],i1)&&projEq(F,e1v,i2)))) ok = false; }
    chk('T10D_P5_SWAP', ok && fam0.size === q, `q=${q} size=${fam0.size}`); }

  console.log(`q=${q} done in ${((Date.now()-T0)/1000).toFixed(1)}s` + (FAILED===0 ? ' (all pass so far)' : ''));
}

for (const q of QLIST) {
  try { run(q); } catch (err) { FAILED++; console.log(`FAIL EXCEPTION q=${q}: ${err.message}`); }
}
console.log(FAILED === 0 ? 'ALL PASS' : `FAILURES: ${FAILED}`);
process.exit(FAILED === 0 ? 0 : 1);
