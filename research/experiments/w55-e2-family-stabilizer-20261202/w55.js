#!/usr/bin/env node
// w55.js — K1528 verifier: e2-family master classification of ordered-pair stabilizers
//   Stab_ord(e2, v) for ALL v ≁ e2, derived uniformly inside N = Stab(e2) = N_G0(U^-)
// Setup identical to w52/w54 (K1516/K1521/K1522/K1525/K1527):
//   V=F_q^4, B(u,w)=u0w2+u1w3-u2w0-u3w1, p0=e3, g = l_M . kappa (kappa applied first), G0 = L.K
//   l_M (M=[[a,b],[c,d]] in SL(2,q)): e0->a e0+c e2, e2->b e0+d e2, fixes e1,p0
//   kappa(c0,c2,x3): e0->e0+c0 p0, e1->e1-c2 e0+c0 e2+x3 p0, e2->e2+c2 p0, p0->p0
// Master equation: g(v) ~ v for g = l_[a,0,c,a^-1] kappa(c0,0,x3), v=(al,be,ga,de):
//   g(v) = (al*a, be, al*c + (ga+be*c0)*a^-1, de + al*c0 + be*x3)
//   exists lambda: al*a = lam*al ; be = lam*be ; al*c+(ga+be*c0)a^-1 = lam*ga ; de+al*c0+be*x3 = lam*de
// Cases (v ≁ e2 means NOT(al=0,be=0,de=0); v != 0):
//   A al!=0,be!=0: a=1, c=-be*c0/al, x3=-al*c0/be            |S|=q
//   B al=0, be!=0: c0=ga(a-1)/be, x3=0, a,c free             |S|=q(q-1)
//   C be=0, al!=0: c=ga(a-a^-1)/al, c0=de(a-1)/al, a,x3 free |S|=q(q-1)
//   D al=be=0, ga!=0, de!=0: a=1, c,c0,x3 free (U^- K')      |S|=q^3
//   E al=be=ga=0, de!=0 (v ~ p0): whole N                    |S|=q^3(q-1)
// Checks:
//   T0  sanity: symp preservation, SL2 size, master action formula vs matvec (all q)
//   T1  SOUND-ALL: every family element fixes (e2,v) ordered — ALL v ≁ e2 (q<=13 full, else sampled v)
//   T2  COMPLETE: full G0 enumeration set-equality Stab_ord(e2,v) == family (q<=9: many reps, 11/13: 1 rep/case)
//   T3  LAWS: closure + explicit parametrization laws per case (all q)
//   T4  ORBIT: |orbit(e2,v)| == |G0|/|S| by full G0 orbit enumeration (q<=5, all case reps)
//   T5  KEY-CONSIST: P1..P4 representatives give exactly the K1525 families (set equality, q<=13)
//   T6  E-case: v=p0 -> S == N (full G0 enum, q<=9)
//   T7  conjugation lemma l_[1,0,s,1] kappa(c0,c2,x3) l_[1,0,s,1]^-1 = kappa(c0-s*c2, c2, x3) (exhaustive, all q)
//       + corollary: kappa(c0,0,x3) commutes elementwise with every l_[1,0,s,1]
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
function lmat(F, M) { const [a,b,c,d] = M; return [a,0,c,0, 0,1,0,0, b,0,d,0, 0,0,0,1]; }
function kmat(F, c0, c2, x3) { const nc2 = F.neg(c2); return [1,0,0,c0, nc2,1,c0,x3, 0,0,1,c2, 0,0,0,1]; }
function projEq(F, u, v) {
  let i = 0; while (i < 4 && u[i] === 0) i++; if (i === 4) return false;
  let j = 0; while (j < 4 && v[j] === 0) j++; if (j === 4) return false;
  const lam = F.mul(v[i], F.inv(u[i]));
  for (let k = 0; k < 4; k++) if (F.mul(lam, u[k]) !== v[k]) return false; return true; }
function nElem(F, a, c, c0, x3) { return matmul(F, lmat(F, [a,0,c,F.inv(a)]), kmat(F,c0,0,x3)); }
function canon(F, u) { let i = 0; while (i < 4 && u[i] === 0) i++;
  const iv = F.inv(u[i]); return u.map(x => F.mul(x, iv)).join(','); }

let FAILED = 0;
function chk(name, ok, detail) { if (!ok) { FAILED++; console.log('FAIL ' + name + (detail ? ' :: ' + detail : '')); } else if (process.env.W55_VERBOSE) console.log('PASS ' + name + (detail ? ' :: ' + detail : '')); return ok; }

// case of v = (al,be,ga,de); returns 'A'..'E' or null (v=0 or v ~ e2)
function caseOf(F, al, be, ga, de) {
  if (al===0 && be===0 && de===0) return null;       // v=0 or v ~ e2
  if (al===0 && be===0 && ga===0) return 'E';        // v ~ p0
  if (al===0 && be===0) return 'D';                  // ga,de != 0
  if (be !== 0 && al !== 0) return 'A';
  if (be !== 0) return 'B';
  return 'C';
}

// family of Stab_ord(e2,v) per case: list of (a,c,c0,x3) params
function family(F, cs, al, be, ga, de) {
  const out = [];
  if (cs === 'A') { for (const c0 of F.elems) out.push([1, F.sub(0, F.mul(be, F.mul(c0, F.inv(al)))), c0, F.sub(0, F.mul(al, F.mul(c0, F.inv(be))))]); }
  else if (cs === 'B') { const ibe = F.inv(be);
    for (const a of F.elems) if (a !== 0) for (const c of F.elems)
      out.push([a, c, F.mul(ga, F.mul(F.sub(a,1), ibe)), 0]); }
  else if (cs === 'C') { const ial = F.inv(al);
    for (const a of F.elems) if (a !== 0) for (const x3 of F.elems)
      out.push([a, F.mul(ga, F.mul(F.sub(a, F.inv(a)), ial)), F.mul(de, F.mul(F.sub(a,1), ial)), x3]); }
  else if (cs === 'D') { for (const c of F.elems) for (const c0 of F.elems) for (const x3 of F.elems) out.push([1,c,c0,x3]); }
  else { // E: whole N
    for (const a of F.elems) if (a !== 0) for (const c of F.elems) for (const c0 of F.elems) for (const x3 of F.elems) out.push([a,c,c0,x3]); }
  return out;
}
function famSize(q, cs) { return cs==='A'?q: cs==='B'?q*(q-1): cs==='C'?q*(q-1): cs==='D'?q*q*q: q*q*q*(q-1); }

function run(q) {
  const T0 = Date.now();
  const F = makeGF(q);
  const e2v=[0,0,1,0], p0v=[0,0,0,1];
  const Jform = (u,w) => F.sub(F.add(F.mul(u[0],w[2]), F.mul(u[1],w[3])), F.add(F.mul(u[2],w[0]), F.mul(u[3],w[1])));
  const basis4 = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]];

  // T0 sanity: symp preservation on N generators + master action formula
  { let syn = true;
    for (const a of (q<=9?F.elems:[1,2])) if (a!==0) for (const c of F.elems) {
      const A = nElem(F,a,c,0,0);
      for (const u of basis4) for (const w of basis4) if (Jform(matvec(F,A,u), matvec(F,A,w)) !== Jform(u,w)) syn = false; }
    for (const c0 of (q<=9?F.elems:[0,1])) for (const x3 of (q<=9?F.elems:[0,1])) {
      const A = kmat(F,c0,0,x3);
      for (const u of basis4) for (const w of basis4) if (Jform(matvec(F,A,u), matvec(F,A,w)) !== Jform(u,w)) syn = false; }
    chk('T0_SYMP_N', syn, `q=${q}`);
    // master action formula: g(v) = (al*a, be, al*c+(ga+be*c0)*a^-1, de+al*c0+be*x3)
    let act = true;
    const asamp = F.elems.filter(a=>a!==0).slice(0, q<=9?q-1:4);
    for (const a of asamp) for (const c of (q<=9?F.elems:[0,1,2])) for (const c0 of (q<=9?F.elems:[0,1,2])) for (const x3 of (q<=9?F.elems:[0,1,2])) {
      const g = nElem(F,a,c,c0,x3);
      for (const v of [[1,2,3,4],[0,1,0,1],[1,0,1,0],[0,0,1,1],[2,1,0,3]].map(x=>x.map(y=>y%q))) {
        const got = matvec(F,g,v);
        const exp = [F.mul(v[0],a), v[1], F.add(F.mul(v[0],c), F.mul(F.add(v[2], F.mul(v[1],c0)), F.inv(a))), F.add(F.add(v[3], F.mul(v[0],c0)), F.mul(v[1],x3))];
        if (got.join() !== exp.join()) act = false; } }
    chk('T0_MASTER_ACTION', act, `q=${q}`);
  }

  // T1 SOUND-ALL: every family element fixes (e2, v); all v for q<=13, sampled v above
  { const fullV = q <= 13;
    const vlist = [];
    if (fullV) { for (const al of F.elems) for (const be of F.elems) for (const ga of F.elems) for (const de of F.elems) vlist.push([al,be,ga,de]); }
    else { const S = [...new Set([0,1,2,3,F.p,F.basis[1]||1,F.neg(1)].filter(x=>x<q))];
      for (const al of S) for (const be of S) for (const ga of S) for (const de of S) vlist.push([al,be,ga,de]); }
    let ok = true, nchk = 0;
    for (const v of vlist) {
      const cs = caseOf(F, v[0], v[1], v[2], v[3]); if (cs === null) continue;
      const fam = family(F, cs, v[0], v[1], v[2], v[3]);
      for (const [a,c,c0,x3] of fam) {
        const g = nElem(F,a,c,c0,x3);
        if (!projEq(F, e2v, matvec(F,g,e2v))) { ok = false; break; }
        if (!projEq(F, v, matvec(F,g,v))) { ok = false; break; }
        nchk++; } }
    chk('T1_SOUND_ALL', ok, `q=${q} checks=${nchk} vMode=${fullV?'full':'sample'}`); }

  // T2 COMPLETE: full G0 enumeration set-equality
  { const reps = [];
    // representatives: one per distinct ratio signature + K1525 reps
    const R = [...new Set([0,1,2,F.neg(1),F.p].filter(x=>x<q))];
    for (const al of R) for (const be of R) for (const ga of R) for (const de of R) {
      const cs = caseOf(F, al,be,ga,de); if (!cs) continue;
      if (!reps.some(r=>r[4]===cs)) reps.push([al,be,ga,de,cs]);
      else if (reps.filter(r=>r[4]===cs).length < 3 && (al===0||al===1)&&(be===0||be===1)&&(ga===0||ga===1)&&(de===0||de===1)) reps.push([al,be,ga,de,cs]); }
    // ensure at least: e1 (B), e0 (C), e2+p0 (D), e0+e1 (A), p0 (E)
    for (const extra of [[0,1,0,0],[1,0,0,0],[0,0,1,1],[1,1,0,0],[0,0,0,1]]) {
      const cs = caseOf(F, extra[0],extra[1],extra[2],extra[3]); if (cs && !reps.some(r=>r[4]===cs)) reps.push([...extra, cs]); }
    const maxQ = q <= 9 ? reps.length : (q <= 13 ? reps.length : 0);
    let ok = true;
    if (q <= 13) {
      for (let ri = 0; ri < reps.length && ri < maxQ; ri++) {
        const [al,be,ga,de,cs] = reps[ri];
        const v = [al,be,ga,de];
        const stab = new Set();
        for (const a of F.elems) if (a!==0) for (const c of F.elems) for (const c0 of F.elems) for (const x3 of F.elems) {
          const g = nElem(F,a,c,c0,x3);
          if (projEq(F, e2v, matvec(F,g,e2v)) && projEq(F, v, matvec(F,g,v))) stab.add(g.join(',')); }
        // full G0 brute also with b!=0 etc (elements outside N cannot fix e2, but verify)
        if (q <= 7) {
          const stabAll = new Set();
          for (const M of sl2list(F)) { const Lm = lmat(F,M);
            for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems) {
              const g = matmul(F, Lm, kmat(F,c0,c2,x3));
              if (projEq(F, e2v, matvec(F,g,e2v)) && projEq(F, v, matvec(F,g,v))) stabAll.add(g.join(',')); } }
          if (stabAll.size !== stab.size) ok = false;
        }
        const famSet = new Set();
        for (const [a,c,c0,x3] of family(F, cs, al,be,ga,de)) famSet.add(nElem(F,a,c,c0,x3).join(','));
        if (stab.size !== famSet.size) ok = false;
        if (stab.size !== famSize(q, cs)) ok = false;
        for (const k of famSet) if (!stab.has(k)) { ok = false; break; }
        for (const k of stab) if (!famSet.has(k)) { ok = false; break; } }
    }
    chk('T2_COMPLETE_ENUM', ok, `q=${q} repsChecked=${Math.min(reps.length, q<=13?reps.length:0)}`); }

  // T3 LAWS: closure + explicit laws
  { let ok = true; let lawA = 'additive';
    // Case A: check h(c0)h(c1) == h(c0+c1) for all (al,be) with al,be != 0 (sampled ratios)
    const rats = [];
    for (const al of F.elems) for (const be of F.elems) if (al!==0&&be!==0) rats.push([al,be]);
    const ratS = rats.length > 12 ? rats.filter(([al,be])=> (al===1||al===2||al===F.neg(1)) && (be===1||be===2||be===F.neg(1))) : rats;
    for (const [al,be] of ratS) {
      for (const c0 of F.elems) for (const c1 of F.elems) {
        const g = nElem(F, ...family(F,'A',al,be,0,0)[F.elems.indexOf(c0)]);
        const h = nElem(F, ...family(F,'A',al,be,0,0)[F.elems.indexOf(c1)]);
        const gh = matmul(F,g,h);
        const exp = nElem(F, ...family(F,'A',al,be,0,0)[F.elems.indexOf(F.add(c0,c1))]);
        if (gh.join(',') !== exp.join(',')) { lawA = 'NOT-additive'; ok = false; } } }
    chk('T3_LAW_A', ok && lawA === 'additive', `q=${q} law=${lawA}`);
    // Case B: B^- law with c0 = ga(a-1)/be: product (a,c)->(aa', ca'+a^-1 c')
    let okB = true;
    for (const ga of [0,1,2].filter(x=>x<q)) for (const be of [1].filter(x=>x<q&&x!==0)) {
      for (const a of F.elems) if (a!==0) for (const a2 of F.elems) if (a2!==0)
        for (const c of (q<=9?F.elems:[0,1,2])) for (const c2 of (q<=9?F.elems:[0,1,2])) {
          const fam = family(F,'B',0,be,ga,0);
          const idx = fam.findIndex(p=>p[0]===a&&p[1]===c);
          const idx2 = fam.findIndex(p=>p[0]===a2&&p[1]===c2);
          if (idx<0||idx2<0) continue;
          const g = nElem(F,...fam[idx]), h = nElem(F,...fam[idx2]);
          const gh = matmul(F,g,h);
          const a12 = F.mul(a,a2), c12 = F.add(F.mul(c,a2), F.mul(F.inv(a),c2));
          const idx3 = fam.findIndex(p=>p[0]===a12&&p[1]===c12);
          if (idx3 < 0 || nElem(F,...fam[idx3]).join(',') !== gh.join(',')) okB = false; } }
    chk('T3_LAW_B', okB, `q=${q}`);
    // Case C: (a,x3) law: product of (a,·,·,x3)*(a2,·,·,x32) = (aa', x3+x3')
    let okC = true;
    for (const [al,ga,de] of [[1,0,0],[1,1,0],[1,0,1],[2,1,1]].map(x=>x.map(y=>y%q))) {
      if (al===0) continue;
      for (const a of F.elems) if (a!==0) for (const a2 of F.elems) if (a2!==0)
        for (const x3 of (q<=9?F.elems:[0,1,2])) for (const x32 of (q<=9?F.elems:[0,1,2])) {
          const fam = family(F,'C',al,0,ga,de);
          const g = nElem(F,a, F.mul(ga,F.mul(F.sub(a,F.inv(a)),F.inv(al))), F.mul(de,F.mul(F.sub(a,1),F.inv(al))), x3);
          const h = nElem(F,a2, F.mul(ga,F.mul(F.sub(a2,F.inv(a2)),F.inv(al))), F.mul(de,F.mul(F.sub(a2,1),F.inv(al))), x32);
          const gh = matmul(F,g,h);
          const exp = nElem(F,F.mul(a,a2), F.mul(ga,F.mul(F.sub(F.mul(a,a2),F.inv(F.mul(a,a2))),F.inv(al))), F.mul(de,F.mul(F.sub(F.mul(a,a2),1),F.inv(al))), F.add(x3,x32));
          if (gh.join(',') !== exp.join(',')) okC = false; } }
    chk('T3_LAW_C', okC, `q=${q}`);
    // Case D: U^- x K' additive law (independent of ga,de)
    let okD = true;
    const NS = q<=7?q:4;
    for (const c of F.elems.slice(0,NS)) for (const c0 of F.elems.slice(0,NS)) for (const x3 of F.elems.slice(0,NS))
      for (const c2 of F.elems.slice(0,NS)) for (const c02 of F.elems.slice(0,NS)) for (const x32 of F.elems.slice(0,NS)) {
        const g = nElem(F,1,c,c0,x3), h = nElem(F,1,c2,c02,x32);
        const exp = nElem(F,1,F.add(c,c2),F.add(c0,c02),F.add(x3,x32));
        if (matmul(F,g,h).join(',') !== exp.join(',')) okD = false; }
    chk('T3_LAW_D', okD, `q=${q}`); }

  // T4 ORBIT: |orbit(e2,v)| == |G0|/|S| via full G0 sweep (q<=5)
  if (q <= 5) { let ok = true;
    const reps = [[1,1,0,0],[0,1,0,0],[1,0,0,0],[0,0,1,1],[0,0,0,1],[2,1,1,1].map(x=>x%q),[1,2,0,1].map(x=>x%q)];
    for (const v of reps) {
      const cs = caseOf(F, v[0],v[1],v[2],v[3]); if (!cs) continue;
      const orb = new Set();
      for (const M of sl2list(F)) { const Lm = lmat(F,M);
        for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems) {
          const g = matmul(F, Lm, kmat(F,c0,c2,x3));
          const u = matvec(F,g,e2v), w = matvec(F,g,v);
          orb.add(canon(F,u)+'|'+canon(F,w)); } }
      const expOrb = q*q*q*q*(q*q-1) / famSize(q, cs);
      if (orb.size !== expOrb) ok = false; }
    chk('T4_ORBIT_SIZE', ok, `q=${q}`); }

  // T5 KEY-CONSIST: K1525 families at representatives (set equality via full N enum, q<=13)
  { let ok = true;
    // P1: v=e1 -> {l_[a,0,c,a^-1]} (no kappa)
    // P2: v=e0 -> {l_[a,0,0,a^-1] kappa(0,0,x3)}
    // P3: v=e2+p0 -> U^- K'
    // P4: v=e0+e1 -> {l_[1,0,-c,1] kappa(c,0,-c)}
    const f1 = new Set(), f2 = new Set(), f3 = new Set(), f4 = new Set();
    for (const a of F.elems) if (a!==0) { for (const c of F.elems) f1.add(nElem(F,a,c,0,0).join(','));
      for (const x3 of F.elems) f2.add(nElem(F,a,0,0,x3).join(',')); }
    for (const c of F.elems) for (const c0 of F.elems) for (const x3 of F.elems) f3.add(nElem(F,1,c,c0,x3).join(','));
    for (const c of F.elems) f4.add(nElem(F,1,F.neg(c),c,F.neg(c)).join(','));
    const P = [[0,1,0,0,'B',f1],[1,0,0,0,'C',f2],[0,0,1,1,'D',f3],[1,1,0,0,'A',f4]];
    for (const [al,be,ga,de,cs,fk] of P) {
      const famSet = new Set();
      for (const p of family(F, cs, al,be,ga,de)) famSet.add(nElem(F,...p).join(','));
      if (famSet.size !== fk.size) ok = false;
      for (const k of famSet) if (!fk.has(k)) { ok = false; break; }
      for (const k of fk) if (!famSet.has(k)) { ok = false; break; } }
    chk('T5_KEY_CONSIST', ok, `q=${q}`); }

  // T6: v = p0 -> S == N (full G0 enum, q<=9)
  if (q <= 9) { let ok = true;
    const stab = new Set();
    for (const M of sl2list(F)) { const Lm = lmat(F,M);
      for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems) {
        const g = matmul(F, Lm, kmat(F,c0,c2,x3));
        if (projEq(F, e2v, matvec(F,g,e2v)) && projEq(F, p0v, matvec(F,g,p0v))) stab.add(g.join(',')); } }
    const nSet = new Set();
    for (const a of F.elems) if (a!==0) for (const c of F.elems) for (const c0 of F.elems) for (const x3 of F.elems) nSet.add(nElem(F,a,c,c0,x3).join(','));
    if (stab.size !== nSet.size || stab.size !== q*q*q*(q-1)) ok = false;
    for (const k of nSet) if (!stab.has(k)) { ok = false; break; }
    chk('T6_E_PO', ok, `q=${q} |S|=${stab.size}`); }

  // T7: conjugation lemma (exhaustive over s,c0,c2,x3) + c2=0 elementwise commutation
  { let ok = true, n = 0;
    for (const s of F.elems) for (const c0 of F.elems) for (const c2 of F.elems) for (const x3 of F.elems) {
      const g = matmul(F, matmul(F, lmat(F,[1,0,s,1]), kmat(F,c0,c2,x3)), lmat(F,[1,0,F.neg(s),1]));
      if (g.join(',') !== kmat(F, F.sub(c0, F.mul(s,c2)), c2, x3).join(',')) ok = false;
      n++;
      if (c2 === 0) { const k = kmat(F,c0,0,x3), L = lmat(F,[1,0,s,1]);
        if (matmul(F,L,k).join(',') !== matmul(F,k,L).join(',')) ok = false; } }
    chk('T7_CONJ_LEMMA', ok, `q=${q} n=${n}`); }

  console.log(`q=${q} done in ${((Date.now()-T0)/1000).toFixed(1)}s` + (FAILED===0 ? ' (all pass so far)' : ''));
}

function sl2list(F) {
  const out = [];
  for (const a of F.elems) for (const b of F.elems) {
    if (a !== 0) { const iv = F.inv(a);
      for (const c of F.elems) { const d = F.mul(F.add(1, F.mul(b,c)), iv); out.push([a,b,c,d]); } }
    else if (b !== 0) { const c = F.neg(F.inv(b)); for (const d of F.elems) out.push([0,b,c,d]); }
  }
  return out;
}

for (const q of QLIST) {
  try { run(q); } catch (err) { FAILED++; console.log(`FAIL EXCEPTION q=${q}: ${err.message}`); }
}
console.log(FAILED === 0 ? 'ALL PASS' : `FAILURES: ${FAILED}`);
process.exit(FAILED === 0 ? 0 : 1);
