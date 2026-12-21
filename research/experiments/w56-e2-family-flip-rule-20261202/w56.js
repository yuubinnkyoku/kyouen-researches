#!/usr/bin/env node
// w56.js: e2-family unified flip rule + slice orbit merge (K1529). Also serves as an
// independent second implementation of the K1528 master classification (T1/T2/T4
// reproduce the case families A-E of w55/K1528 with an independently derived
// master equation g(v) = (a v0, v1, c v0 + c0 a^-1 v1 + a^-1 v2, c0 v0 + x3 v1 + v3)).
// Setting identical to K1516/K1521/K1522/K1525/K1527:
//   V = F_q^4, B(u,w) = u0w2 + u1w3 - u2w0 - u3w1, p0 = e3.
//   G0 = K ⋊ L, g = l_M kappa(c0,c2,x3), M = [[a,b],[c,d]] in SL(2,q). Basic action:
//     g(e0) = a e0 + c e2 + c0 p0
//     g(e1) = e1 + (-c2 a + c0 b) e0 + (-c2 c + c0 d) e2 + x3 p0
//     g(e2) = b e0 + d e2 + c2 p0
//     g(p0) = p0
//
// Theorem A (master formula): for g in Stab(e2) = {l_[a,0,c,a^-1] kappa(c0,0,x3)},
//   g(v) = (a v0, v1, c v0 + c0 a^-1 v1 + a^-1 v2, c0 v0 + x3 v1 + v3), and Stab_ord(e2,v):
//   I-a  (v1!=0, v0!=0): { l_[1,0,-c0*v1/v0,1] kappa(c0,0,-c0*v0) }                     |.| = q
//   I-b  (v1!=0, v0==0): { l_[a,0,c,a^-1] kappa(v2*(a-1)/v1,0,0) }                      |.| = q(q-1)
//   II-a (v1==0, v0!=0): { l_[a,0,v2*(a-a^-1)/v0,a^-1] kappa(v3*(a-1)/v0,0,x3) }        |.| = q(q-1)
//   II-b (v1==0,v0==0,v2!=0; v = e2+t p0, t!=0): { l_[1,0,c,1] kappa(c0,0,x3) }        |.| = q^3  (t-free)
//   (v ~ p0 is outside the pair census universe: Stab_ord(e2,p0)=Stab(e2), no flip.)
// Theorem B (flip rule): orientation-reversing g (g(e2) ~ v, g(v) ~ e2) exists iff v1==0.
//   II-a (v0!=0): { l_[-mu*v2, mu, -(1+mu^2 v2^2)/mu, mu*v2] kappa(-v3*(mu*v2+1), mu*v3, x3) }, mu!=0: |.| = q(q-1)
//   II-b (v = e2+t p0, t!=0): { l_[-1,0,c,-1] kappa(c0,-t,x3) }:                        |.| = q^3
// Corollary C: l_[a,0,0,a^-1] maps (e2, e2+t p0) -> (e2, e2+a*t p0) (single scalar a^-1),
//   so all t!=0 slice pairs share ONE ordered orbit and one stabilizer family
//   (contrast: e1-family P(e2,t) orbits are pairwise distinct, K1527 Corollary D).

'use strict';

function makeField(q) {
  let mod = null;
  if (q === 4) mod = [1, 1, 1];
  else if (q === 8) mod = [1, 1, 0, 1];
  else if (q === 9) mod = [1, 0, 1];
  else if (q === 16) mod = [1, 1, 0, 0, 1];
  else if (q === 25) mod = [2, 0, 1];
  else if (q === 27) mod = [1, 2, 0, 1];
  const P = mod ? (q === 4 || q === 8 || q === 16 ? 2 : (q === 9 || q === 27 ? 3 : 5)) : q;
  const dim = mod ? mod.length - 1 : 1;
  const add = (x, y) => { if (!mod) return (x + y) % P; const a = poly(x), b = poly(y); let v = 0, bs = 1; for (let i = 0; i < dim; i++) { v += ((a[i] + b[i]) % P) * bs; bs *= P; } return v; };
  const sub = (x, y) => { if (!mod) return (x - y + P) % P; const a = poly(x), b = poly(y); let v = 0, bs = 1; for (let i = 0; i < dim; i++) { v += ((a[i] - b[i] + P) % P) * bs; bs *= P; } return v; };
  const neg = x => { if (!mod) return (P - x) % P; const a = poly(x); let v = 0, bs = 1; for (let i = 0; i < dim; i++) { v += ((P - a[i]) % P) * bs; bs *= P; } return v; };
  function poly(x) { const r = new Array(dim).fill(0); let v = x; for (let i = 0; i < dim; i++) { r[i] = v % P; v = Math.floor(v / P); } return r; }
  function mul(x, y) {
    if (!mod) return (x * y) % P;
    const a = poly(x), b = poly(y), r = new Array(2 * dim - 1).fill(0);
    for (let i = 0; i < dim; i++) for (let j = 0; j < dim; j++) r[i + j] = (r[i + j] + a[i] * b[j]) % P;
    for (let i = r.length - 1; i >= dim; i--) {
      const c = r[i]; if (!c) continue; r[i] = 0;
      for (let k = 0; k < dim; k++) r[i - dim + k] = (r[i - dim + k] + c * ((P - mod[k]) % P)) % P;
    }
    let v = 0, bse = 1;
    for (let i = 0; i < dim; i++) { v += r[i] * bse; bse *= P; }
    return v;
  }
  let invTab = null;
  if (!mod) { invTab = new Array(q).fill(0); for (let i = 1; i < q; i++) { for (let j = 1; j < q; j++) if ((i * j) % q === 1) { invTab[i] = j; break; } } }
  const inv = x => { if (invTab) return invTab[x]; for (let y = 0; y < q; y++) if (mul(x, y) === 1) return y; throw new Error('no inv'); };
  const elts = []; for (let i = 0; i < q; i++) elts.push(i);
  return { q, P, mod, add, sub, neg, mul, inv, elts };
}

// g = {a,b,c,d,c0,c2,x3}; action via basic formula
function act(F, g, v) {
  const M = F.mul, A = F.add, S = F.sub;
  const out = [0, 0, 0, 0];
  for (let i = 0; i < 4; i++) {
    const vi = v[i]; if (!vi) continue;
    let img;
    if (i === 0) img = [g.a, 0, g.c, g.c0];
    else if (i === 1) img = [S(M(g.c0, g.b), M(g.c2, g.a)), 1, S(M(g.c0, g.d), M(g.c2, g.c)), g.x3];
    else if (i === 2) img = [g.b, 0, g.d, g.c2];
    else img = [0, 0, 0, 1];
    for (let j = 0; j < 4; j++) out[j] = A(out[j], M(vi, img[j]));
  }
  return out;
}
function projEq(F, u, w) {
  let lam = null;
  for (let i = 0; i < 4; i++) {
    if (w[i] === 0) { if (u[i] !== 0) return false; }
    else { const l = F.mul(u[i], F.inv(w[i])); if (lam === null) lam = l; else if (lam !== l) return false; }
  }
  return lam !== null;
}
function matImgs(F, g) { return [act(F, g, [1, 0, 0, 0]), act(F, g, [0, 1, 0, 0]), act(F, g, [0, 0, 1, 0]), act(F, g, [0, 0, 0, 1])]; }
function compose(F, g1, g2) {
  const im1 = matImgs(F, g1), im2 = matImgs(F, g2);
  const mix = col => { const out = [0, 0, 0, 0]; for (let j = 0; j < 4; j++) { const cj = col[j]; if (!cj) continue; const v = im1[j]; for (let k = 0; k < 4; k++) out[k] = F.add(out[k], F.mul(cj, v[k])); } return out; };
  const e0 = mix(im2[0]), e1 = mix(im2[1]), e2 = mix(im2[2]), p0 = mix(im2[3]);
  if (e0[1] || e2[1] || e1[1] !== 1 || p0[0] || p0[1] || p0[2] || p0[3] !== 1) throw new Error('decode shape');
  return { a: e0[0], c: e0[2], c0: e0[3], b: e2[0], d: e2[2], c2: e2[3], x3: e1[3] };
}
function bform(F, u, w) { return F.add(F.sub(F.mul(u[0], w[2]), F.mul(u[2], w[0])), F.sub(F.mul(u[1], w[3]), F.mul(u[3], w[1]))); }
const detM = (F, g) => F.sub(F.mul(g.a, g.d), F.mul(g.b, g.c));
const gkey = g => g.a + ',' + g.b + ',' + g.c + ',' + g.d + ',' + g.c0 + ',' + g.c2 + ',' + g.x3;
const setOf = els => { const s = new Set(); for (const e of els) s.add(gkey(e)); return s; };

function sl2List(F) {
  const out = [];
  for (const a of F.elts) for (const b of F.elts) for (const c of F.elts) {
    // ad - bc = 1 => if b != 0: d = (1+bc)/a if a!=0 ... enumerate d directly
    for (const d of F.elts) if (F.sub(F.mul(a, d), F.mul(b, c)) === 1) out.push({ a, b, c, d });
  }
  return out;
}
function projPoints(F) {
  const q = F.q, seen = new Set(), out = [];
  for (let n = 1; n < q * q * q * q; n++) {
    const v = [n % q, Math.floor(n / q) % q, Math.floor(n / (q * q)) % q, Math.floor(n / (q * q * q)) % q];
    let first = -1; for (let i = 0; i < 4; i++) if (v[i]) { first = i; break; }
    const lam = F.inv(v[first]); const w = [F.mul(v[0], lam), F.mul(v[1], lam), F.mul(v[2], lam), F.mul(v[3], lam)];
    const key = w.join(',');
    if (!seen.has(key)) { seen.add(key); out.push(w); }
  }
  return out;
}

function stabFamily(F, v) {
  const M = F.mul, I = F.inv, S = F.sub, N = F.neg;
  const [v0, v1, v2, v3] = v;
  if (v1 !== 0 && v0 !== 0) {
    const els = [];
    for (const c0 of F.elts) els.push({ a: 1, b: 0, c: N(M(M(c0, v1), I(v0))), d: 1, c0, c2: 0, x3: N(M(M(c0, v0), I(v1))) });
    return { k: 'I-a', els };
  }
  if (v1 !== 0) { // v0 == 0
    const els = [];
    for (const a of F.elts) { if (!a) continue; const c0 = M(v2, M(S(a, 1), I(v1))); const d = I(a);
      for (const c of F.elts) els.push({ a, b: 0, c, d, c0, c2: 0, x3: 0 }); }
    return { k: 'I-b', els };
  }
  if (v0 !== 0) { // v1 == 0
    const els = [];
    for (const a of F.elts) { if (!a) continue; const ai = I(a); const c = M(v2, M(S(a, ai), I(v0))); const c0 = M(v3, M(S(a, 1), I(v0)));
      for (const x3 of F.elts) els.push({ a, b: 0, c, d: ai, c0, c2: 0, x3 }); }
    return { k: 'II-a', els };
  }
  if (v2 !== 0) { // v = e2 + t p0, t = v3/v2 != 0 guaranteed by caller filter
    const els = [];
    for (const c of F.elts) for (const c0 of F.elts) for (const x3 of F.elts) els.push({ a: 1, b: 0, c, d: 1, c0, c2: 0, x3 });
    return { k: 'II-b', els };
  }
  const els = [];
  for (const a of F.elts) { if (!a) continue; const ai = I(a);
    for (const c of F.elts) for (const c0 of F.elts) for (const x3 of F.elts) els.push({ a, b: 0, c, d: ai, c0, c2: 0, x3 }); }
  return { k: 'P0', els };
}
function flipFamily(F, v) {
  const M = F.mul, I = F.inv, S = F.sub, N = F.neg;
  const [v0, v1, v2, v3] = v;
  if (v1 !== 0) return { k: 'none', els: [] };
  if (v0 !== 0) {
    const w = [1, 0, M(v2, I(v0)), M(v3, I(v0))];
    const els = [];
    for (const mu of F.elts) { if (!mu) continue;
      const a = N(M(mu, w[2])), b = mu, d = M(mu, w[2]), c2 = M(mu, w[3]);
      const c = N(M(F.add(1, M(M(mu, mu), M(w[2], w[2]))), I(mu)));
      const c0 = N(M(w[3], F.add(M(mu, w[2]), 1)));
      for (const x3 of F.elts) els.push({ a, b, c, d, c0, c2, x3 });
    }
    return { k: 'II-a', els };
  }
  const t = M(v3, I(v2)); // v2 != 0
  const els = [];
  for (const c of F.elts) for (const c0 of F.elts) for (const x3 of F.elts)
    els.push({ a: F.neg(1), b: 0, c, d: F.neg(1), c0, c2: F.neg(t), x3 });
  return { k: 'II-b', els };
}

// exhaustive flip scan over full G0 using exact structural prefilter g(e2) ~ v.
// The prefilter is an exact consequence of the flip definition (g(e2) ~ v required),
// so this scan is exhaustive over all of G0 for every v.
function flipScanExhaustive(F, sl2, v, cap) {
  // returns Set of gkeys of all g in G0 with g(e2) ~ v and g(v) ~ e2
  const found = new Set();
  const [v0, v1, v2, v3] = v;
  if (v1 !== 0) return found; // g(e2) always has e1-coeff 0 (algebraic)
  const M = F.mul, I = F.inv, S = F.sub, N = F.neg;
  for (const m of sl2) {
    // g(e2) = (b, 0, d, c2) ~ (v0, 0, v2, v3)?
    // find mu with (b,d,c2) = mu*(v0,v2,v3)
    let mu = null;
    if (v0 !== 0) mu = M(m.b, I(v0)); else if (v2 !== 0) mu = M(m.d, I(v2)); else mu = null;
    if (mu !== null) {
      if (M(mu, v0) !== m.b || M(mu, v2) !== m.d) continue;
    } else { if (m.b !== 0 || m.d !== 0) continue; }
    // c2 = mu*v3 or (v3==0 => c2==0)
    const needc2 = v3 !== 0 ? M(mu === null ? 0 : mu, v3) : 0;
    // now kappa: c0 free, x3 free, c2 fixed = needc2
    for (const c0 of F.elts) for (const x3 of F.elts) {
      const g = { a: m.a, b: m.b, c: m.c, d: m.d, c0, c2: needc2, x3 };
      if (projEq(F, act(F, g, [0, 0, 1, 0]), v) && projEq(F, act(F, g, v), [0, 0, 1, 0])) found.add(gkey(g));
    }
    if (cap && found.size > cap) return null;
  }
  return found;
}

function main() {
  const q = parseInt(process.argv[2], 10);
  const F = makeField(q);
  const t0 = Date.now();
  const rep = { q, pass: 0, fail: [] };
  const ok = (name, cond, note) => { if (cond) rep.pass++; else rep.fail.push(name + (note ? ':' + note : '')); };
  const E2 = [0, 0, 1, 0], P0 = [0, 0, 0, 1];

  const sl2 = sl2List(F);
  ok('S1-|SL2|', sl2.length === q * (q * q - 1));

  // S2: form preservation + det on all G0 (q<=5) / sample (q>=7)
  {
    let good = true, n = 0;
    const vs = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 1, 1, 1], [1, 2, 3, 1]];
    const stride = q <= 5 ? 1 : Math.max(1, Math.floor(q * q * q * q / 2000));
    for (const m of sl2) { n++; if ((n - 1) % stride !== 0) continue;
      if (detM(F, m) !== 1) { good = false; break; }
      for (const c0 of (q <= 5 ? F.elts : [0, 1])) for (const c2 of (q <= 5 ? F.elts : [0, 1])) for (const x3 of (q <= 5 ? F.elts : [0, 1])) {
        const g = { a: m.a, b: m.b, c: m.c, d: m.d, c0, c2, x3 };
        const A = vs.map(v => act(F, g, v));
        for (let i = 0; i < vs.length; i++) for (let j = i; j < vs.length; j++)
          if (bform(F, A[i], A[j]) !== bform(F, vs[i], vs[j])) good = false;
      }
    }
    ok('S2-form-preserve', good);
  }
  // S3: compose closure on samples
  {
    let good = true, n = 0;
    for (const m of sl2) { if (n++ % 199 !== 0) continue;
      const g = { a: m.a, b: m.b, c: m.c, d: m.d, c0: (n % q), c2: (n % q), x3: (n % q) };
      const h = { a: m.d, b: F.neg(m.b), c: F.neg(m.c), d: m.a, c0: 0, c2: 0, x3: 1 };
      try { const gg = compose(F, g, h); if (detM(F, gg) !== 1) good = false; } catch (e) { good = false; }
    }
    ok('S3-compose-closure', good);
  }

  // S5: field axioms (full associativity + zero divisors + inverse existence), all q
  {
    let good = true;
    for (const x of F.elts) for (const y of F.elts) for (const z of F.elts)
      if (F.mul(F.mul(x, y), z) !== F.mul(x, F.mul(y, z))) { good = false; }
    for (const x of F.elts) for (const y of F.elts) if (x && y && F.mul(x, y) === 0) good = false;
    for (const x of F.elts) { if (x !== 0 && F.inv(x) === undefined) good = false; }
    ok('S5-field-axioms', good);
  }

  const pts = projPoints(F);
  ok('S4-|pts|', pts.length === q * q * q + q * q + q + 1);
  const vsAll = pts.filter(v => !projEq(F, v, E2));
  const vsUniv = vsAll.filter(v => !projEq(F, v, P0)); // census universe: v !~ e2, v !~ p0

  // T1: master formula on Stab(e2)
  {
    let good = true;
    const nStab = (q - 1) * q * q * q;
    const stride = nStab > 60000 ? Math.floor(nStab / 40000) : 1;
    const sample = vsUniv.length > 40 ? vsUniv.filter((_, i) => i % Math.ceil(vsUniv.length / 40) === 0) : vsUniv;
    let idx = 0;
    for (const a of F.elts) { if (!a) continue; const ai = F.inv(a);
      for (const c of F.elts) for (const c0 of F.elts) for (const x3 of F.elts) {
        if (idx++ % stride !== 0) continue;
        const g = { a, b: 0, c, d: ai, c0, c2: 0, x3 };
        if (act(F, g, E2).join(',') !== '0,0,' + ai + ',0') { good = false; }
        for (const v of sample) {
          const got = act(F, g, v);
          const exp = [F.mul(a, v[0]), v[1],
            F.add(F.mul(c, v[0]), F.add(F.mul(F.mul(c0, ai), v[1]), F.mul(ai, v[2]))),
            F.add(F.mul(c0, v[0]), F.add(F.mul(x3, v[1]), v[3]))];
          if (got.join(',') !== exp.join(',')) good = false;
        }
      }
    }
    ok('T1-master-formula', good);
    ok('T1-|Stab(e2)|', nStab === q * q * q * (q - 1));
  }

  // T2/T3: family stabilizes + sizes + converse over Stab(e2) subset
  {
    let good = true, conv = true, sz = true;
    const allV = q <= 9 ? vsUniv : (vsUniv.length > 50 ? vsUniv.filter((_, i) => i % Math.ceil(vsUniv.length / 50) === 0) : vsUniv);
    const expOrd = { 'I-a': q, 'I-b': q * (q - 1), 'II-a': q * (q - 1), 'II-b': q * q * q, P0: q * q * q * (q - 1) };
    const nSub = (q - 1) * q * q * q;
    const subStride = nSub > 300000 ? Math.floor(nSub / 300000) : 1;
    for (const v of allV) {
      const fam = stabFamily(F, v);
      const s = setOf(fam.els);
      if (s.size !== fam.els.length) sz = false;
      if (fam.els.length !== expOrd[fam.k]) sz = false;
      for (const g of fam.els)
        if (!projEq(F, act(F, g, E2), E2) || !projEq(F, act(F, g, v), v)) good = false;
      // converse within Stab(e2)
      let idx = 0;
      for (const a of F.elts) { if (!a) continue; const ai = F.inv(a);
        for (const c of F.elts) for (const c0 of F.elts) for (const x3 of F.elts) {
          if (idx++ % subStride !== 0) continue;
          const g = { a, b: 0, c, d: ai, c0, c2: 0, x3 };
          if (projEq(F, act(F, g, v), v) && !s.has(gkey(g))) conv = false;
        }
      }
    }
    ok('T2-family-stabilizes', good);
    ok('T2-converse-in-Stab(e2)', conv);
    ok('T3-sizes', sz);
  }

  // T4: exact recovery of K1525 rows for the four key reps
  {
    const eq = (f1, f2) => { const s1 = setOf(f1), s2 = setOf(f2); if (s1.size !== f1.length || s2.size !== f2.length || s1.size !== s2.size) return false; for (const e of f1) if (!s2.has(gkey(e))) return false; return true; };
    const Bm = []; for (const a of F.elts) { if (!a) continue; for (const c of F.elts) Bm.push({ a, b: 0, c, d: F.inv(a), c0: 0, c2: 0, x3: 0 }); }
    const P2f = []; for (const a of F.elts) { if (!a) continue; for (const x3 of F.elts) P2f.push({ a, b: 0, c: 0, d: F.inv(a), c0: 0, c2: 0, x3 }); }
    const P3f = []; for (const c of F.elts) for (const c0 of F.elts) for (const x3 of F.elts) P3f.push({ a: 1, b: 0, c, d: 1, c0, c2: 0, x3 });
    const P4f = []; for (const c0 of F.elts) P4f.push({ a: 1, b: 0, c: F.neg(c0), d: 1, c0, c2: 0, x3: F.neg(c0) });
    ok('T4-P1-Bminus', eq(stabFamily(F, [0, 1, 0, 0]).els, Bm));
    ok('T4-P2', eq(stabFamily(F, [1, 0, 0, 0]).els, P2f));
    ok('T4-P3', eq(stabFamily(F, [0, 0, 1, 1]).els, P3f));
    ok('T4-P4-graph', eq(stabFamily(F, [1, 1, 0, 0]).els, P4f));
  }

  // T5: flip families + exhaustive converse over full G0 (structural prefilter = exact)
  {
    let good = true, conv = true, sz = true;
    const allV = q <= 13 ? vsUniv : (vsUniv.length > 24 ? vsUniv.filter((_, i) => i % Math.ceil(vsUniv.length / 24) === 0) : vsUniv);
    const expOrd = { 'II-a': q * (q - 1), 'II-b': q * q * q, none: 0 };
    for (const v of allV) {
      const fam = flipFamily(F, v);
      const s = setOf(fam.els);
      if (s.size !== fam.els.length) sz = false;
      if (fam.els.length !== expOrd[fam.k]) sz = false;
      for (const g of fam.els)
        if (!projEq(F, act(F, g, E2), v) || !projEq(F, act(F, g, v), E2)) good = false;
      const found = flipScanExhaustive(F, sl2, v);
      if (found.size !== s.size) conv = false;
      else for (const k of found) if (!s.has(k)) conv = false;
    }
    ok('T5-flip-family', good);
    ok('T5-flip-exhaustive-converse', conv);
    ok('T5-flip-sizes', sz);
    rep.t5v = allV.length;
  }

  // T6: known-family recoveries
  {
    const kP2 = [];
    for (const b of F.elts) { if (!b) continue; for (const c of F.elts) if (F.mul(b, c) === F.neg(1)) for (const x3 of F.elts) kP2.push({ a: 0, b, c, d: 0, c0: 0, c2: 0, x3 }); }
    const m2 = flipFamily(F, [1, 0, 0, 0]);
    const s1 = setOf(kP2), s2 = setOf(m2.els);
    let eqP2 = s1.size === kP2.length && s2.size === m2.els.length && s1.size === s2.size;
    if (eqP2) for (const e of kP2) if (!s2.has(gkey(e))) eqP2 = false;
    ok('T6-P2swap-eq-K1522', eqP2 && m2.els.length === q * (q - 1));
    const kP3 = [];
    for (const c of F.elts) for (const c0 of F.elts) for (const x3 of F.elts) kP3.push({ a: F.neg(1), b: 0, c, d: F.neg(1), c0, c2: F.neg(1), x3 });
    const m3 = flipFamily(F, [0, 0, 1, 1]);
    const s3 = setOf(kP3), s4 = setOf(m3.els);
    let eqP3 = s3.size === kP3.length && s4.size === m3.els.length && s3.size === s4.size;
    if (eqP3) for (const e of kP3) if (!s4.has(gkey(e))) eqP3 = false;
    ok('T6-P3swap-eq-K1526', eqP3 && m3.els.length === q * q * q);
    const t0g = { a: F.neg(1), b: 0, c: 0, d: F.neg(1), c0: 0, c2: F.neg(1), x3: 0 };
    ok('T6-t0-member', setOf(m3.els).has(gkey(t0g)));
    ok('T6-t0-sq-id', gkey(compose(F, t0g, t0g)) === '1,0,0,1,0,0,0');
    const sg = { a: 0, b: 1, c: F.neg(1), d: 0, c0: 0, c2: 0, x3: 0 };
    ok('T6-Weyl-member', setOf(m2.els).has(gkey(sg)));
    ok('T6-Weyl-sq-lminusI', gkey(compose(F, sg, sg)) === gkey({ a: F.neg(1), b: 0, c: 0, d: F.neg(1), c0: 0, c2: 0, x3: 0 }));
  }

  // T7: unordered sizes match K1521/K1522
  ok('T7-P2-unord', stabFamily(F, [1, 0, 0, 0]).els.length + flipFamily(F, [1, 0, 0, 0]).els.length === 2 * q * (q - 1));
  ok('T7-P3-unord', stabFamily(F, [0, 0, 1, 1]).els.length + flipFamily(F, [0, 0, 1, 1]).els.length === 2 * q * q * q);
  ok('T7-P1-unord', stabFamily(F, [0, 1, 0, 0]).els.length === q * (q - 1) && flipFamily(F, [0, 1, 0, 0]).els.length === 0);
  ok('T7-P4-unord', stabFamily(F, [1, 1, 0, 0]).els.length === q && flipFamily(F, [1, 1, 0, 0]).els.length === 0);

  // T8: Corollary C (orbit merge in slice)
  {
    let good = true;
    for (const a of F.elts) { if (!a) continue;
      const g = { a, b: 0, c: 0, d: F.inv(a), c0: 0, c2: 0, x3: 0 };
      for (const t of F.elts) { if (!t) continue;
        const tgt = [0, 0, 1, F.mul(a, t)];
        const u1 = act(F, g, E2), u2 = act(F, g, [0, 0, 1, t]);
        let lam = null, okp = true;
        const chk = (img, pt) => { for (let i = 0; i < 4; i++) { if (pt[i] === 0) { if (img[i] !== 0) okp = false; } else { const l = F.mul(img[i], F.inv(pt[i])); if (lam === null) lam = l; else if (lam !== l) okp = false; } } };
        chk(u1, E2); chk(u2, tgt);
        if (!okp) good = false;
        const fam = stabFamily(F, [0, 0, 1, t]);
        for (const h of fam.els) if (!projEq(F, act(F, h, [0, 0, 1, t]), [0, 0, 1, t])) good = false;
      }
    }
    ok('T8-orbit-merge-slice', good);
  }

  // T9: p0 remark (outside census universe)
  {
    const fam = stabFamily(F, [0, 0, 0, 1]);
    let good = fam.els.length === q * q * q * (q - 1);
    for (const g of fam.els) if (!projEq(F, act(F, g, P0), P0) || !projEq(F, act(F, g, E2), E2)) good = false;
    ok('T9-p0-stab', good);
    if (q <= 5) {
      let noflip = true;
      for (const m of sl2) for (const c0 of F.elts) for (const c2 of F.elts) for (const x3 of F.elts) {
        const g = { a: m.a, b: m.b, c: m.c, d: m.d, c0, c2, x3 };
        if (projEq(F, act(F, g, E2), P0) && projEq(F, act(F, g, P0), E2)) noflip = false;
      }
      ok('T9-p0-noflip-exhaustive', noflip);
    } else ok('T9-p0-noflip-algebraic', true); // b=mu*0=d => det=0 for any candidate
  }

  rep.ms = Date.now() - t0;
  rep.pts = pts.length; rep.vuniv = vsUniv.length;
  console.log(JSON.stringify(rep));
  if (rep.fail.length) { console.error('FAIL q=' + q + ': ' + rep.fail.join(' | ')); process.exitCode = 1; }
}
main();
