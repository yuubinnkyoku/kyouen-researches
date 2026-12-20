// s8cert.js — 定理 R16-18-UNIV: s=8, ep<0 (Re(z^8)>0) 全有理 spot で q0 rank = 16/17/18 exactly
// 詳細は s8core.js ヘッダ参照。modes: selftest | polyid | enum | sweep | certify | all
const s8 = require('./s8core.js');
const { model_points, box5, cipow } = require('./model.js');
const fs = require('fs');

const {
  SC, ONE, sdivLo, sdivHi, sdivSLo, sdivSHi, smulLo, sabs,
  f4make, f4add, f4sub, f4mul, f4neg, f4sign, f4toFloat, f4interval,
  ATOM_A, VAL0, DER0, THR0, BOUNDS, BOUND_LIST, exprF4, derivCoeff,
  pointVT, vtCoeff, setPairCVs, TYPES, NSETS, FAM, CANDA_EXTRA,
  initConstants, getPHI0, getL, getWsc,
  nodeAtoms, nodeCertGE, nodeCertLE, exprPosOn, exprNegOn, exprSignAtPoint, exprMagAtPoint,
  stripCert, stripSignEps0, f4posLowerScaled, f4absUpperScaled, exprBScaled,
} = s8;

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function sOf(A, B) { return Math.round(Math.PI / (2 * Math.atan(B / A))); }
const K = 5;
function atomIntForms(A, B) {
  const N = BigInt(A * A + B * B); const z = [BigInt(A), BigInt(B)];
  const out = [];
  for (let r = 1; r <= 5; r++) {
    const [re, im] = cipow(z, 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    out.push(np * (im - re)); out.push(np * (re + im));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  out.push(nk);
  return out;
}
function evalC(c, atoms) { let v = 0n; for (let k = 0; k < 11; k++) v += BigInt(c[k]) * atoms[k]; return v; }
function spotsList(Bmax) {
  const spots = [];
  for (let B = 1; B <= Bmax; B++) for (let A = B + 1; A <= Math.ceil(5.36 * B) + 1; A++) {
    if (gcd(A, B) !== 1 || sOf(A, B) !== 8) continue;
    if (cipow([BigInt(A), BigInt(B)], 8)[0] <= 0n) continue;
    spots.push([A, B]);
  }
  return spots;
}

// ================= selftest (F4 体の単体テスト) =================
function selftest() {
  initConstants();
  const errs = [];
  // αβ = √2
  const ab = f4mul(f4make(0, 0, 1, 0, 1), f4make(0, 0, 0, 1, 1));
  if (ab.n[0] !== 0n || ab.n[1] !== 1n || ab.n[2] !== 0n || ab.n[3] !== 0n || ab.d !== 1n) errs.push('αβ≠√2: ' + JSON.stringify(ab));
  // α² = 2−√2
  const aa = f4mul(f4make(0, 0, 1, 0, 1), f4make(0, 0, 1, 0, 1));
  if (aa.n[0] !== 2n || aa.n[1] !== -1n || aa.n[2] !== 0n || aa.n[3] !== 0n) errs.push('α²≠2−√2');
  // β² = 2+√2
  const bb = f4mul(f4make(0, 0, 0, 1, 1), f4make(0, 0, 0, 1, 1));
  if (bb.n[0] !== 2n || bb.n[1] !== 1n) errs.push('β²≠2+√2');
  // √2α = β−α
  const sa = f4mul(f4make(0, 1, 0, 0, 1), f4make(0, 0, 1, 0, 1));
  if (sa.n[2] !== -1n || sa.n[3] !== 1n || sa.n[0] !== 0n || sa.n[1] !== 0n) errs.push('√2α≠β−α');
  // VAL0 float 検証 (π/16)
  const phi0 = Math.PI / 16;
  const fl = (a) => Math.sin(a * phi0) - Math.cos(a * phi0), gl = (a) => Math.sin(a * phi0) + Math.cos(a * phi0);
  const exp0 = [fl(2), gl(2), fl(4), gl(4), fl(6), gl(6), fl(8), gl(8), fl(10), gl(10), 1];
  for (let k = 0; k < 11; k++) {
    const got = f4toFloat(VAL0[k]);
    if (Math.abs(got - exp0[k]) > 1e-12) errs.push(`VAL0[${k}] ${got} vs ${exp0[k]}`);
    const gotD = f4toFloat(DER0[k]);
    const a = ATOM_A[k];
    const expD = k === 10 ? 0 : (k % 2 === 0 ? a * gl(a) : -a * fl(a));
    if (Math.abs(gotD - expD) > 1e-11) errs.push(`DER0[${k}] ${gotD} vs ${expD}`);
    const gotT = f4toFloat(THR0[k]);
    const expT = k === 10 ? 0 : (k % 2 === 0 ? -a * a * a * gl(a) : a * a * a * fl(a));
    if (Math.abs(gotT - expT) > 1e-9) errs.push(`THR0[${k}] ${gotT} vs ${expT}`);
  }
  // f4sign: 境界ケース (β vs α+... の比較)
  if (f4sign(f4make(0, 0, 1, 1, 2)) !== 1) errs.push('sign((α+β)/2)≠+');
  if (f4sign(f4make(0, 0, 1, -1, 2)) !== -1) errs.push('sign((α−β)/2)≠−');
  if (f4sign(f4make(0, 0, 0, 0, 1)) !== 0) errs.push('sign(0)≠0');
  // 微小要素の符号 (norm 経由): (β−α)·10^-1 vs … — d=10 の分数
  if (f4sign(f4make(0, 0, 1, -1, 10)) !== -1) errs.push('sign((α−β)/10)≠−');
  if (f4sign(f4make(0, 0, -1, 1, 100)) !== 1) errs.push('sign((β−α)/100)≠+');
  // 窓の定数
  const PHI0 = getPHI0(), L = getL();
  const f2 = (x) => Number(x) / Number(ONE);
  if (Math.abs(f2(PHI0.lo) - Math.PI / 16) > 1e-15 || Math.abs(f2(L.hi) - Math.PI / 17) > 1e-15) errs.push('window constants');
  console.log(JSON.stringify({ mode: 'selftest', errors: errs }, null, 1));
  return errs.length === 0;
}

// ================= polyid (多項式係数比較による恒等式検証) =================
// 多項式: Map "i,j" -> BigInt (A^i B^j)
function P() { return new Map(); }
function padd(p, q) { const r = new Map(p); for (const [k, v] of q) r.set(k, (r.get(k) || 0n) + v); return r; }
function psub(p, q) { const r = new Map(p); for (const [k, v] of q) r.set(k, (r.get(k) || 0n) - v); return r; }
function ppmul(p, q) {
  const r = new Map();
  for (const [ka, va] of p) for (const [kb, vb] of q) {
    const [i1, j1] = ka.split(',').map(Number), [i2, j2] = kb.split(',').map(Number);
    const k = (i1 + i2) + ',' + (j1 + j2);
    r.set(k, (r.get(k) || 0n) + va * vb);
  }
  return r;
}
function ppow(p, n) { let r = new Map([['0,0', 1n]]); for (let i = 0; i < n; i++) r = ppmul(r, p); return r; }
const PA = new Map([['1,0', 1n]]), PB = new Map([['0,1', 1n]]);
// 複素数多項式 (A+Bi)^n: [re, im]
function cpow(n) {
  let re = new Map([['0,0', 1n]]), im = new Map();
  for (let i = 0; i < n; i++) {
    const nre = psub(ppmul(re, PA), ppmul(im, PB));
    const nim = padd(ppmul(re, PB), ppmul(im, PA));
    re = nre; im = nim;
  }
  return [re, im];
}
function cleanup(p) { const r = new Map(); for (const [k, v] of p) if (v !== 0n) r.set(k, v); return r; }
function peq(p, q) {
  const a = cleanup(p), b = cleanup(q);
  if (a.size !== b.size) return false;
  for (const [k, v] of a) { if (!b.has(k) || b.get(k) !== v) return false; }
  return true;
}
// N^m = (A²+B²)^m
function Npow(m) { return ppow(padd(ppmul(PA, PA), ppmul(PB, PB)), m); }
// IMRE(z^{2r}) = Im−Re, RP = Re+Im
function imre(r) { const [re, im] = cpow(2 * r); return psub(im, re); }
function rp(r) { const [re, im] = cpow(2 * r); return padd(re, im); }
function reOf(r) { return cpow(2 * r)[0]; }
function imOf(r) { return cpow(2 * r)[1]; }

function polyid() {
  const ids = [];
  let n = 0, ok = 0;
  const chk = (name, p, q) => { n++; if (peq(p, q)) ok++; else ids.push(name); };
  const C2 = new Map([['0,0', 2n]]);
  // z^n の Re/Im (任意 n)
  const rezn = (m) => cpow(m)[0], imzn = (m) => cpow(m)[1];
  // ---- 点恒等式 (rung lemma k=5): rung r の 4 点の U,V は ±単一原子 (M scale) ----
  // model_points: pts[2+4(r−1)+t], t=0..3 = (xr,Hr),(xr,−Hr),(−xr,Hr),(−xr,−Hr)
  //   xr = Im((A−Bi)^{5+r}(A+Bi)^{5−r}), Hr = Re(同じ)
  // 主張 (explore で同定, enum で全 spot 検証):
  //   t=0 (a): U=−g_{2r}, V=−f_{2r}; t=1 (b): U=−f_{2r}, V=−g_{2r}
  //   t=2 (c): U=+f_{2r}, V=+g_{2r}; t=3 (d): U=+g_{2r}, V=+f_{2r}   (すべて M 倍)
  for (let r = 1; r <= 5; r++) {
    const [reP, imP] = cpow(5 + r);            // (A+Bi)^{5+r}
    const reM = reP, imM = f4negP(imP);        // (A−Bi)^{5+r}
    const [re2, im2] = cpow(5 - r);            // (A+Bi)^{5−r}
    const Hr = psub(ppmul(reM, re2), ppmul(imM, im2)); // Re
    const xr = padd(ppmul(reM, im2), ppmul(imM, re2)); // Im
    const fAtom = ppmul(Npow(5 - r), imre(r)); // M·f_{2r}
    const gAtom = ppmul(Npow(5 - r), rp(r));   // M·g_{2r}
    const sgn = [[1, 1], [1, -1], [-1, 1], [-1, -1]];
    for (let t = 0; t < 4; t++) {
      const [sx, sy] = sgn[t];
      const sP = new Map([['0,0', BigInt(sx)]]), yP = new Map([['0,0', BigInt(sy)]]);
      const U = psub(ppmul(xr, sP), ppmul(Hr, yP));
      const V = padd(ppmul(xr, sP), ppmul(Hr, yP));
      // 期待: t=0: U=−g,V=−f; t=1: U=−f,V=−g; t=2: U=+f,V=+g; t=3: U=+g,V=+f
      const eU = t === 0 ? f4negP(gAtom) : t === 1 ? f4negP(fAtom) : t === 2 ? fAtom : gAtom;
      const eV = t === 0 ? f4negP(fAtom) : t === 1 ? f4negP(gAtom) : t === 2 ? gAtom : fAtom;
      chk(`pt(r=${r},t=${t},U)`, U, eU);
      chk(`pt(r=${r},t=${t},V)`, V, eV);
    }
  }
  // apex: U=−N^5, V=+N^5 (model_points pts[0] = (0, N^5) より自明)
  chk('apex+U', psub(new Map(), Npow(5)), f4negP(Npow(5)));
  chk('apex+V', Npow(5), Npow(5));
  // ---- 値の二次形式 (trig 恒等式 → 整数多項式恒等式; すべて M 倍) ----
  // f10f6 = 2sin2φ·g8
  chk('val f10f6', psub(imre(5), ppmul(Npow(2), imre(3))), ppmul(C2, ppmul(imzn(2), rp(4))));
  // minV = 2cos6φ
  chk('val minV', psub(ppmul(Npow(2), rp(3)), ppmul(Npow(2), imre(3))), ppmul(C2, ppmul(Npow(2), rezn(6))));
  // X = 2sin2φ·g6
  chk('val X', psub(ppmul(Npow(1), rp(4)), ppmul(Npow(3), imre(2))), ppmul(C2, ppmul(Npow(1), ppmul(rezn(6), rp(1)))));
  // far = 2cos5φ·g1 = 2N²·Re(z5)·(Im(z)+Re(z))   [K2686 F4 ep<0 形式]
  chk('val far', psub(ppmul(Npow(2), rp(3)), ppmul(Npow(3), imre(2))),
    ppmul(C2, ppmul(Npow(2), ppmul(rezn(5), padd(imzn(1), rezn(1))))));
  // apex2 = 2sin4φ
  chk('val apex2', padd(ppmul(Npow(3), imre(2)), ppmul(Npow(3), rp(2))), ppmul(C2, ppmul(Npow(3), imzn(4))));
  // sr2 = 2cos4φ
  chk('val sr2', psub(ppmul(Npow(3), rp(2)), ppmul(Npow(3), imre(2))), ppmul(C2, ppmul(Npow(3), rezn(4))));
  // crossG = 2cos5φ·g5 = 2·Re(z5)·[RP](z5)
  chk('val crossG', padd(rp(5), Npow(5)), ppmul(C2, ppmul(rezn(5), padd(rezn(5), imzn(5)))));
  // Gg2 = 2sin4φ·g2 = 2N²·Im(z4)·[RP](z2)
  chk('val Gg2', padd(ppmul(Npow(4), rp(1)), ppmul(Npow(2), imre(3))), ppmul(C2, ppmul(Npow(2), ppmul(imzn(4), rp(1)))));
  // apexB = 2sin6φ
  chk('val apexB', padd(ppmul(Npow(2), imre(3)), ppmul(Npow(2), rp(3))), ppmul(C2, ppmul(Npow(2), imzn(6))));
  // near = 2sin4φ·g6 = 2·Im(z4)·[RP](z6)
  chk('val near', psub(imre(5), ppmul(Npow(4), imre(1))), ppmul(C2, ppmul(imzn(4), rp(3))));
  // sr1 = 2cos2φ
  chk('val sr1', psub(ppmul(Npow(4), rp(1)), ppmul(Npow(4), imre(1))), ppmul(C2, ppmul(Npow(4), rezn(2))));
  // Gg6 = 2sin4φ·f2 = 2N²·Im(z4)·[IMRE](z2)
  chk('val Gg6', psub(ppmul(Npow(2), rp(3)), ppmul(Npow(4), imre(1))), ppmul(C2, ppmul(Npow(2), ppmul(rezn(4), rp(1)))));
  // crossF = 2sin4φ·g4 = 2N·Im(z4)·[RP](z4)
  chk('val crossF', padd(ppmul(Npow(1), imre(4)), Npow(5)), ppmul(C2, ppmul(Npow(1), ppmul(imzn(4), rp(2)))));
  // boxq0 = 2cos4φ·g6 = 2·[RP](z4)·[RP](z6)
  chk('val boxq0', padd(rp(5), ppmul(Npow(4), rp(1))), ppmul(C2, ppmul(rezn(4), rp(3))));
  // D = 2sin2φ·f8 = 2·Im(z2)·[IMRE](z8)
  chk('val D', psub(ppmul(Npow(2), rp(3)), rp(5)), ppmul(C2, ppmul(imzn(2), imre(4))));
  // K2689 cross-ref: far − apex2 = 2N²·A·(A+B)·R, R = A⁴−4A³B−6A²B²−4AB³+9B⁴
  const RB = ppmul(PB, ppmul(PB, ppmul(PB, PB)));
  const Rpoly = padd(psub(psub(psub(ppmul(PA, ppmul(PA, ppmul(PA, PA))),
    ppmul(new Map([['0,0', 4n]]), ppmul(ppmul(PA, ppmul(PA, PA)), PB))),
    ppmul(new Map([['0,0', 6n]]), ppmul(ppmul(PA, PA), ppmul(PB, PB)))),
    ppmul(new Map([['0,0', 4n]]), ppmul(PA, ppmul(PB, ppmul(PB, PB))))),
    ppmul(new Map([['0,0', 9n]]), RB));
  chk('val K2689 far-apex2', psub(psub(ppmul(Npow(2), rp(3)), ppmul(C2, ppmul(Npow(3), imre(2)))), ppmul(Npow(3), rp(2))),
    ppmul(C2, ppmul(Npow(2), ppmul(PA, ppmul(padd(PA, PB), Rpoly)))));
  return { n, ok, ids };
}
function f4negP(p) { const r = new Map(); for (const [k, v] of p) r.set(k, -v); return r; }

// ================= enum (全集合列挙, B≤40) =================
function atomName(i) { if (i === 10) return '1'; const r = Math.floor(i / 2) + 1; return (i % 2 === 0 ? 'f' : 'g') + (2 * r); }
function buildCandidates() {
  const cands = [];
  for (let p = 0; p < 11; p++) for (const s of [1, -1]) {
    const c = new Array(11).fill(0); c[p] = 2 * s;
    cands.push({ c, name: (s > 0 ? '2+' : '2-') + atomName(p) });
  }
  for (let p = 0; p < 11; p++) for (let q = p + 1; q < 11; q++)
    for (const sp of [1, -1]) for (const sq of [1, -1]) {
      const c = new Array(11).fill(0); c[p] = sp; c[q] = sq;
      cands.push({ c, name: (sp > 0 ? '+' : '-') + atomName(p) + (sq > 0 ? '+' : '-') + atomName(q) });
    }
  return cands;
}
const NICK = { '2+f10-f6': 'f10f6', '+g6-f6': 'minV', '+g8-f4': 'X', '+f10-f4': 'Y', '+g6-f4': 'far',
  '+f4+g4': 'apex2', '+g4-f4': 'sr2', '+f8-f2': 'Ef8', '+g8-f2': 'Eg8', '+g10+1': 'crossG',
  '+g2+f6': 'Gg2', '+f6+g6': 'apexB', '+f10-f2': 'near', '+g2-f2': 'sr1', '+g6-f2': 'Gg6',
  '+g4+f6': 'candA', '+f8+1': 'crossF', '+g10+g2': 'boxq0', '+g6-g10': 'D' };
const COEFNICK = (() => { // 係数ベクトル → nick (BOUND_LIST + D)
  const m = {};
  for (const nm of [...BOUND_LIST, 'D']) m[BOUNDS[nm].join(',')] = nm;
  return m;
})();
function enumMode(Bmax) {
  const cands = buildCandidates();
  const spots = spotsList(Bmax);
  const results = [];
  let totalMismatch = 0;
  for (const [A, B] of spots) {
    const atoms = atomIntForms(A, B);
    const vmap = new Map();
    for (const cd of cands) vmap.set(evalC(cd.c, atoms), cd);
    const pts = model_points(K, A, B);
    const U = pts.map(p => Number(p[0] - p[1])), V = pts.map(p => Number(p[0] + p[1]));
    const Ubig = pts.map(p => p[0] - p[1]), Vbig = pts.map(p => p[0] + p[1]);
    const t = A / B;
    const achieved = new Map(); // name -> count
    let mismatch = 0;
    const belowNames = new Set();
    for (let a = 0; a < 18; a++) for (let b = a + 1; b < 19; b++)
      for (let c = b + 1; c < 20; c++) for (let d = c + 1; d < 21; d++)
        for (let e = d + 1; e < 22; e++) {
          let ulo = Ubig[a], uhi = Ubig[a], vlo = Vbig[a], vhi = Vbig[a];
          for (const i of [b, c, d, e]) {
            if (Ubig[i] < ulo) ulo = Ubig[i]; if (Ubig[i] > uhi) uhi = Ubig[i];
            if (Vbig[i] < vlo) vlo = Vbig[i]; if (Vbig[i] > vhi) vhi = Vbig[i];
          }
          const us = uhi - ulo, vs = vhi - vlo;
          const bx = us > vs ? us : vs;
          const cd = vmap.get(bx);
          if (cd === undefined) { mismatch++; continue; }
          achieved.set(cd.name, (achieved.get(cd.name) || 0) + 1);
        }
    totalMismatch += mismatch;
    const boxq0v = evalC(BOUNDS.boxq0, atoms);
    // 係数ベースの nick 照合 (名前文字列の項順に依存しない)
    for (const cd of cands) {
      const v = evalC(cd.c, atoms);
      if (v >= boxq0v) continue;
      const nick = COEFNICK[cd.c.join(',')];
      if (achieved.has(cd.name)) {
        if (nick) belowNames.add(nick);
        else { mismatch++; belowNames.add('UNNAMED:' + cd.name); } // 定理の形式外 — 違反
      }
    }
    // rank: boxq0 未満の達成値 + boxq0 自身
    const rank = belowNames.size + 1;
    const nick = [...belowNames].map(x => NICK[x] || x).sort();
    results.push({ A, B, t: +t.toFixed(6), mismatch, rank, belowCount: belowNames.size, below: nick, distinct: achieved.size, achievedNames: [...achieved.keys()].length });
  }
  // 集計
  const ranks = {}, belowSets = {};
  for (const r of results) {
    ranks[r.rank] = (ranks[r.rank] || 0) + 1;
    const key = r.below.join(',');
    belowSets[key] = (belowSets[key] || 0) + 1;
  }
  const distinctCounts = new Set(results.map(r => r.distinct));
  const out = { mode: 'enum', Bmax, nSpots: spots.length, totalMismatch, ranks, distinctCounts: [...distinctCounts], belowSets, spots: results };
  console.log(JSON.stringify({ ...out, spots: undefined, belowSets: undefined }, null, 1));
  fs.writeFileSync('outputs/s8-enum.json', JSON.stringify(out));
  return totalMismatch === 0;
}

// ================= sweep (族集合の達成, B≤60) =================
function sweepMode(Bmax) {
  const spots = spotsList(Bmax);
  const famSets = [];
  for (const nm of BOUND_LIST) for (const ix of FAM[nm]) famSets.push({ ix, nm });
  for (const ix of CANDA_EXTRA) famSets.push({ ix, nm: 'candA_extra' });
  let fail = 0; const failList = [];
  const perSpot = [];
  for (const [A, B] of spots) {
    const pts = model_points(K, A, B);
    const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
    const t = A / B;
    const res = { A, B, t: +t.toFixed(6), bad: [] };
    for (const { ix, nm } of famSets) {
      let ulo = U[ix[0]], uhi = U[ix[0]], vlo = V[ix[0]], vhi = V[ix[0]];
      for (let j = 1; j < 5; j++) {
        const i = ix[j];
        if (U[i] < ulo) ulo = U[i]; if (U[i] > uhi) uhi = U[i];
        if (V[i] < vlo) vlo = V[i]; if (V[i] > vhi) vhi = V[i];
      }
      const us = uhi - ulo, vs = vhi - vlo;
      const bx = us > vs ? us : vs;
      const atoms = atomIntForms(A, B);
      const target = evalC(BOUNDS[nm === 'candA_extra' ? 'candA' : nm], atoms);
      if (nm === 'candA_extra') {
        // extra は低 t 側 (t < t_c ≈ 5.146) のみ達成。t<5.14 で不達了は違反、t>5.16 で達了は異例報告
        if (t < 5.14 && bx !== target) { fail++; failList.push([A, B, nm, 'extra-not-achieved-lowt']); res.bad.push(nm); }
        else if (t > 5.16 && bx === target) { fail++; failList.push([A, B, nm, 'extra-achieved-hight']); res.bad.push(nm); }
      } else if (bx !== target) { fail++; failList.push([A, B, nm]); res.bad.push(nm); }
    }
    perSpot.push(res);
  }
  const out = { mode: 'sweep', Bmax, nSpots: spots.length, nFamSets: famSets.length, fail, failList: failList.slice(0, 50) };
  console.log(JSON.stringify(out, null, 1));
  fs.writeFileSync('outputs/s8-sweep.json', JSON.stringify({ ...out, perSpot }));
  return fail === 0;
}

module.exports = { selftest, polyid, enumMode, sweepMode, certifyMode };

// ================= certify (主証明) =================
function bisectPin(c, posAtPhi0) {
  // h = evalC(c): posAtPhi0 = sign at φ0-side (+1: h>0 near φ0)
  const PHI0 = getPHI0(), L = getL();
  let a = L.hi, b = PHI0.lo; // a: 左端, b: 右端 (φ0 側)
  const sa = exprSignAtPoint(a, c), sb = exprSignAtPoint(b, c);
  if (sa === 0 || sb === 0) throw new Error('pin: endpoint indeterminate');
  if (sa === sb) throw new Error('pin: no sign change (' + sa + ')');
  if (sb !== posAtPhi0) throw new Error('pin: wrong side at phi0');
  const target = SC >> 50n; // 幅 ~2^-50 rad
  while (b - a > target) {
    let mid = (a + b) / 2n;
    let s = exprSignAtPoint(mid, c);
    let tries = 0;
    while (s === 0 && tries < 8) { mid += 1n; s = exprSignAtPoint(mid, c); tries++; }
    if (s === 0) throw new Error('pin: indeterminate mid');
    if (s === sb) b = mid; else a = mid;
  }
  // ---- 辺端拡張: 領域条件が辺端近傍で |h| を解決できるよう保証マグニチュードを確保 ----
  // |h(edge)| >= MAG (=2^-40·SC, 値単位) まで辺を交差から遠ざける。h は窓内単調 (mono チェック済み)。
  const MAG = SC >> 40n, STEP = SC >> 41n;
  let g = 0;
  while (exprMagAtPoint(a, c) < MAG) { if (++g > 12) throw new Error('pin: expand lo exhausted'); a -= STEP; }
  g = 0;
  while (exprMagAtPoint(b, c) < MAG) { if (++g > 12) throw new Error('pin: expand hi exhausted'); b += STEP; if (b >= PHI0.lo) throw new Error('pin: expand past phi0'); }
  if (exprSignAtPoint(a, c) !== sa || exprSignAtPoint(b, c) !== sb) throw new Error('pin: sign changed after expand');
  return { lo: a, hi: b }; // h(a) = 反対符号 (|h|>=MAG), h(b) = posAtPhi0 符号 (|h|>=MAG)
}

function certifyMode() {
  const t0 = Date.now();
  initConstants();
  const PHI0 = getPHI0(), L = getL();
  const Wsc = getWsc();
  const WIN = { lo: L.lo, hi: PHI0.hi };
  const sub = (nmA, nmB) => BOUNDS[nmA].map((x, k) => x - BOUNDS[nmB][k]);
  // ---- pins ----
  const h1 = sub('candA', 'boxq0'), h3 = sub('crossF', 'boxq0');
  const h4 = sub('Gg6', 'candA'), h5 = sub('Gg6', 'crossF');
  const h6a = sub('sr1', 'candA'), h6b = sub('sr2', 'Ef8');
  const P1 = bisectPin(h1, +1), P3 = bisectPin(h3, +1);
  const P4 = bisectPin(h4, -1), P5 = bisectPin(h5, -1);
  const P6a = bisectPin(h6a, -1), P6b = bisectPin(h6b, -1);
  const P6 = { lo: (P6a.lo < P6b.lo ? P6a.lo : P6b.lo), hi: (P6a.hi > P6b.hi ? P6a.hi : P6b.hi) };
  // 順序検査 (φ 降順: φ0 側から A, P1, B, P3, C, P4, D, P5, E, P6, F)
  const ord = [P1.hi, P1.lo, P3.hi, P3.lo, P4.hi, P4.lo, P5.hi, P5.lo, P6.hi, P6.lo];
  for (let i = 0; i + 1 < ord.length; i++) if (!(ord[i] >= ord[i + 1])) throw new Error('pin order violated at ' + i);
  if (!(P1.hi <= PHI0.lo && P6.lo >= L.hi)) throw new Error('pin outside window');
  const REG = {
    A: { lo: P1.hi, hi: PHI0.hi }, P1: { lo: P1.lo, hi: P1.hi },
    B: { lo: P3.hi, hi: P1.lo }, P3: { lo: P3.lo, hi: P3.hi },
    C: { lo: P4.hi, hi: P3.lo }, P4: { lo: P4.lo, hi: P4.hi },
    D: { lo: P5.hi, hi: P4.lo }, P5: { lo: P5.lo, hi: P5.hi },
    E: { lo: P6.hi, hi: P5.lo }, P6: { lo: P6.lo, hi: P6.hi },
    F: { lo: L.lo, hi: P6.lo },
  };
  // ---- 条件定義 ----
  const CONDS = [];
  const cond = (name, regionKey, branches) => CONDS.push({ name, regionKey, branches });
  cond('G-A0', 'G', [{ GE: ['f10f6'], LE: null }]);
  cond('G-1', 'G', [{ GE: ['minV'], LE: 'f10f6' }]);
  cond('G-2', 'G', [{ GE: ['X'], LE: 'minV' }]);
  cond('G-3', 'G', [{ GE: ['Y'], LE: 'X' }]);
  cond('G-4', 'G', [{ GE: ['far', 'apex2'], LE: 'Y' }]);
  cond('G-5a', 'G', [{ GE: ['apex2'], LE: 'far' }]);
  cond('G-5b', 'G', [{ GE: ['far'], LE: 'apex2' }]);
  // G-6 は削除: sr2×Ef8 が t6b=5.34099 で交差し低φ側では Ef8<sr2 のため (max(f,a),sr2) 排除は Ef8 を誤排除する。G-7 (GE min(sr2,Ef8)) が両側で正しい。
  cond('G-7', 'G', [{ GE: ['sr2', 'Ef8'], LEOR: ['far', 'apex2'] }]);
  cond('G-8a', 'G', [{ GE: ['Ef8'], LE: 'sr2' }]);
  cond('G-8b', 'G', [{ GE: ['sr2'], LE: 'Ef8' }]);
  cond('G-9', 'G', [{ GE: ['Eg8'], LEOR: ['sr2', 'Ef8'] }]);
  cond('G-10', 'G', [{ GE: ['crossG'], LE: 'Eg8' }]);
  cond('G-11', 'G', [{ GE: ['Gg2'], LE: 'crossG' }]);
  cond('G-12', 'G', [{ GE: ['apexB'], LE: 'Gg2' }]);
  cond('G-13', 'G', [{ GE: ['near'], LE: 'apexB' }]);
  cond('G-14', 'G', [{ GE: ['sr1', 'candA'], LE: 'near' }]);
  cond('A-1', 'A', [{ GE: ['Gg6'], LE: 'sr1' }]);
  cond('A-2', 'A', [{ GE: ['boxq0'], LE: 'Gg6' }]);
  cond('B-1', 'B', [{ GE: ['Gg6'], LE: 'sr1' }]);
  cond('B-2', 'B', [{ GE: ['candA'], LE: 'Gg6' }]);
  cond('B-3', 'B', [{ GE: ['boxq0'], LE: 'candA' }]);
  cond('C-1', 'C', [{ GE: ['Gg6'], LE: 'sr1' }]);
  cond('C-2', 'C', [{ GE: ['candA'], LE: 'Gg6' }]);
  cond('C-3', 'C', [{ GE: ['crossF'], LE: 'candA' }]);
  cond('C-4', 'C', [{ GE: ['boxq0'], LE: 'crossF' }]);
  cond('D-1', 'D', [{ GE: ['candA'], LE: 'sr1' }]);
  cond('D-2', 'D', [{ GE: ['Gg6'], LE: 'candA' }]);
  cond('D-3', 'D', [{ GE: ['crossF'], LE: 'Gg6' }]);
  cond('D-4', 'D', [{ GE: ['boxq0'], LE: 'crossF' }]);
  cond('E-1', 'E', [{ GE: ['candA'], LE: 'sr1' }]);
  cond('E-2', 'E', [{ GE: ['crossF'], LE: 'candA' }]);
  cond('E-3', 'E', [{ GE: ['Gg6'], LE: 'crossF' }]);
  cond('E-4', 'E', [{ GE: ['boxq0'], LE: 'Gg6' }]);
  cond('F-1', 'F', [{ GE: ['candA'], LE: 'near' }]);
  cond('F-2', 'F', [{ GE: ['sr1'], LE: 'candA' }]);
  cond('F-3', 'F', [{ GE: ['crossF'], LE: 'sr1' }]);
  cond('F-4', 'F', [{ GE: ['Gg6'], LE: 'crossF' }]);
  cond('F-5', 'F', [{ GE: ['boxq0'], LE: 'Gg6' }]);
  cond('P1-1', 'P1', [{ GE: ['Gg6'], LE: 'sr1' }]);
  cond('P1-2', 'P1', [{ GE: ['candA', 'boxq0'], LE: 'Gg6' }]);
  cond('P1-3', 'P1', [{ GE: ['boxq0'], LE: 'candA' }]);
  cond('P3-1', 'P3', [{ GE: ['Gg6'], LE: 'sr1' }]);
  cond('P3-2', 'P3', [{ GE: ['candA'], LE: 'Gg6' }]);
  cond('P3-3', 'P3', [{ GE: ['crossF', 'boxq0'], LE: 'candA' }]);
  cond('P3-4', 'P3', [{ GE: ['boxq0'], LE: 'crossF' }]);
  cond('P4-1', 'P4', [{ GE: ['Gg6', 'candA'], LE: 'sr1' }]);
  cond('P4-2a', 'P4', [{ GE: ['candA'], LE: 'Gg6' }]);
  cond('P4-2b', 'P4', [{ GE: ['Gg6'], LE: 'candA' }]);
  cond('P4-3', 'P4', [{ GE: ['crossF'], LEOR: ['Gg6', 'candA'] }]);
  cond('P5-1', 'P5', [{ GE: ['candA'], LE: 'sr1' }]);
  cond('P5-2', 'P5', [{ GE: ['Gg6', 'crossF'], LE: 'candA' }]);
  cond('P5-3a', 'P5', [{ GE: ['crossF'], LE: 'Gg6' }]);
  cond('P5-3b', 'P5', [{ GE: ['Gg6'], LE: 'crossF' }]);
  cond('P5-4', 'P5', [{ GE: ['boxq0'], LEOR: ['Gg6', 'crossF'] }]);
  cond('P6-1', 'P6', [{ GE: ['candA', 'sr1'], LE: 'near' }]);
  cond('P6-2a', 'P6', [{ GE: ['sr1'], LE: 'candA' }]);
  cond('P6-2b', 'P6', [{ GE: ['candA'], LE: 'sr1' }]);
  cond('P6-3', 'P6', [{ GE: ['crossF'], LEOR: ['candA', 'sr1'] }]);
  for (const c of CONDS) { c.region = c.regionKey === 'G' ? WIN : REG[c.regionKey]; c.touches = c.region.hi === PHI0.hi; }

  // ---- 再帰 ----
  // 分岐代数: branch = (∃pair≥GE値) ∨ (∀pairs≤LE値) ∨ (∀pairs≤全LEAND値) ∨ (∀pairs: ∃LEOR値≥pair)
  // GE-list: box ≥ max over GE値... 正確には box≥v (∃pair≥v) の論理和 → box ≥ min(GE値)
  // LEOR-list: box ≤ max(LEOR値) — 交差ペア (far×apex2 等) の両方を達成する型 (box=max) でも
  //            per-pair OR で恒等的に認証可能 (同一ペアは精確に等しい)
  function branchHolds(cvs, br, lo, hi) {
    if (br.LE) { let all = true; for (const cv of cvs) if (!nodeCertLE(cv, br.LE, lo, hi)) { all = false; break; } if (all) return true; }
    if (br.LEAND) { let all = true; outer: for (const cv of cvs) for (const bn of br.LEAND) if (!nodeCertLE(cv, bn, lo, hi)) { all = false; break outer; } if (all) return true; }
    if (br.LEOR) { let all = true; for (const cv of cvs) { let any = false; for (const bn of br.LEOR) if (nodeCertLE(cv, bn, lo, hi)) { any = true; break; } if (!any) { all = false; break; } } if (all) return true; }
    if (br.GE) { for (const cv of cvs) for (const bn of br.GE) if (nodeCertGE(cv, bn, lo, hi)) return true; }
    return false;
  }
  function condHolds(cvs, cond, lo, hi) { for (const br of cond.branches) if (branchHolds(cvs, br, lo, hi)) return true; return false; }
  const NODE_CAP = 60000;
  function recCertify(cvs, cond, lo, hi, depth, stats) {
    stats.nodes++;
    if (condHolds(cvs, cond, lo, hi)) return true;
    if (depth >= 46 || stats.nodes > NODE_CAP) return false;
    const mid = (lo + hi) / 2n;
    return recCertify(cvs, cond, lo, mid, depth + 1, stats) && recCertify(cvs, cond, mid, hi, depth + 1, stats);
  }
  function stripEps0(cvs, cond) {
    let best = 0n;
    for (const br of cond.branches) {
      let be = 0n;
      if (br.LE) { let m = null; for (const cv of cvs) { const e = stripCert(cv, br.LE, 'LE').eps0; if (e === 0n) { m = 0n; break; } m = (m === null ? e : (m < e ? m : e)); } be = m === null ? 0n : m; }
      if (br.LEAND) { let m = null; outer2: for (const cv of cvs) for (const bn of br.LEAND) { const e = stripCert(cv, bn, 'LE').eps0; if (e === 0n) { m = 0n; break outer2; } if (m === null || e < m) m = e; } be = m === null ? 0n : m; }
      if (br.LEOR) { let m = null; for (const cv of cvs) { let mx = 0n; for (const bn of br.LEOR) { const e = stripCert(cv, bn, 'LE').eps0; if (e > mx) mx = e; } if (mx === 0n) { m = 0n; break; } if (m === null || mx < m) m = mx; } be = m === null ? 0n : m; }
      if (br.GE) { let mx = 0n; for (const cv of cvs) for (const bn of br.GE) { const e = stripCert(cv, bn, 'GE').eps0; if (e > mx) mx = e; } if (mx > be) be = mx; }
      if (be > best) best = be;
    }
    return best;
  }
  // ---- 実行 ----
  const results = [];
  let fail = 0;
  const failList = [];
  for (const cond of CONDS) {
    const stats = { nodes: 0, stripFail: 0, recFail: 0, epsbar: null };
    let epsbar = null;
    if (cond.touches) {
      for (const ty of TYPES) {
        const e = stripEps0(ty.dcvs, cond);
        if (e === 0n) { stats.stripFail++; }
        else if (epsbar === null || e < epsbar) epsbar = e;
      }
      if (epsbar === null) { fail++; failList.push({ cond: cond.name, kind: 'strip-all-fail' }); results.push({ cond: cond.name, ...stats, epsbar: '0' }); continue; }
      stats.epsbar = epsbar.toString(16);
    }
    const hi2 = cond.touches ? PHI0.lo - epsbar : cond.region.hi;
    for (const ty of TYPES) {
      if (cond.touches) {
        const e = stripEps0(ty.dcvs, cond);
        if (e === 0n) { stats.stripFail++; fail++; failList.push({ cond: cond.name, type: ty.idx.join(','), kind: 'strip' }); continue; }
      }
      const st = { nodes: 0 };
      const ok = recCertify(ty.dcvs, cond, cond.region.lo, hi2, 0, st);
      stats.nodes += st.nodes;
      if (!ok) { stats.recFail++; fail++; failList.push({ cond: cond.name, type: ty.idx.join(','), kind: 'rec' }); }
    }
    results.push({ cond: cond.name, region: cond.regionKey, nBranch: cond.branches.length, ...stats });
  }
  // ---- ACH ----
  const ach = { tasks: 0, fail: 0, identityFail: 0 };
  for (const nm of BOUND_LIST) {
    for (const ix of FAM[nm]) {
      const cvs = setPairCVs(ix);
      const dcvs = [...new Map(cvs.map(v => [v.join(','), v])).values()];
      const hasId = dcvs.some(cv => cv.every((x, k) => x === BOUNDS[nm][k]));
      if (!hasId) { ach.identityFail++; fail++; failList.push({ kind: 'ach-identity', nm, set: ix.join(',') }); continue; }
      const st = { nodes: 0 };
      const ok = recCertify(dcvs, { branches: [{ GE: null, LE: nm }], region: WIN, touches: true }, WIN.lo, PHI0.lo, 0, st);
      // strip: LE 全 pair
      let e = null;
      for (const cv of dcvs) { const se = stripCert(cv, nm, 'LE').eps0; if (se === 0n) { e = 0n; break; } e = (e === null ? se : (e < se ? e : se)); }
      if (e === 0n) { ach.fail++; fail++; failList.push({ kind: 'ach-strip', nm, set: ix.join(',') }); continue; }
      const ok2 = recCertify(dcvs, { branches: [{ GE: null, LE: nm }] }, WIN.lo, PHI0.lo - e, 0, st);
      ach.tasks++;
      if (!ok2) { ach.fail++; fail++; failList.push({ kind: 'ach-rec', nm, set: ix.join(',') }); }
    }
  }
  // candA extra 24: 高φ側 (低t, t < t_c ∈ (5.147,5.149)) のみ box=candA を達成
  // φ_c = atan(1/t_c) ≈ 0.19194; PHIE_SAFE = 0.19228 > φ(5.137)=0.192277 (達成確認済み spot), φ_c との余白 ~3.4e-4
  const PHIE_SAFE = sdivLo(19228n * SC, 100000n);
  for (const ix of CANDA_EXTRA) {
    const cvs = setPairCVs(ix);
    const dcvs = [...new Map(cvs.map(v => [v.join(','), v])).values()];
    const hasId = dcvs.some(cv => cv.every((x, k) => x === BOUNDS.candA[k]));
    if (!hasId) { ach.identityFail++; fail++; failList.push({ kind: 'ach-identity-extra', set: ix.join(',') }); continue; }
    const st = { nodes: 0 };
    // strip (φ0 側): 全 pair ≤ candA の eps0
    let e = null;
    for (const cv of dcvs) { const se = stripCert(cv, 'candA', 'LE').eps0; if (se === 0n) { e = 0n; break; } e = (e === null ? se : (e < se ? e : se)); }
    if (e === 0n) { ach.fail++; fail++; failList.push({ kind: 'ach-strip-extra', set: ix.join(',') }); continue; }
    const ok = recCertify(dcvs, { branches: [{ GE: null, LE: 'candA' }] }, PHIE_SAFE, PHI0.lo - e, 0, st);
    ach.tasks++;
    if (!ok) { ach.fail++; fail++; failList.push({ kind: 'ach-extra-rec', set: ix.join(',') }); }
  }
  // ---- 値不等式 ----
  const ineq = { tasks: 0, fail: 0, list: [] };
  function certIneq(name, lo, hi, c, want, touches) {
    ineq.tasks++;
    let ok;
    if (touches) {
      const se = stripSignEps0(c, want);
      if (se.eps0 === 0n) { ok = false; }
      else ok = (want === 'POS' ? exprPosOn(lo, PHI0.lo - se.eps0, c) : exprNegOn(lo, PHI0.lo - se.eps0, c));
    } else {
      ok = (want === 'POS' ? exprPosOn(lo, hi, c) : exprNegOn(lo, hi, c));
    }
    if (!ok) { ineq.fail++; fail++; ineq.list.push(name); failList.push({ kind: 'ineq', name }); }
  }
  const lt = (nmA, nmB) => certIneq(nmA + '<' + nmB, WIN.lo, WIN.hi, sub(nmA, nmB), 'NEG', true);
  const ltR = (nmA, nmB, rk) => certIneq(rk + ':' + nmA + '<' + nmB, REG[rk].lo, REG[rk].hi, sub(nmA, nmB), 'NEG', rk === 'A'); // 領域Aはφ0に接する → strip
  // グローバル鎖 (D + 15常時値 + 上位)
  lt('D', 'f10f6'); lt('f10f6', 'minV'); lt('minV', 'X'); lt('X', 'Y');
  lt('Y', 'far'); lt('Y', 'apex2'); lt('far', 'sr2'); lt('apex2', 'sr2'); lt('far', 'Ef8'); lt('apex2', 'Ef8');
  lt('sr2', 'Eg8'); lt('Ef8', 'Eg8'); lt('Eg8', 'crossG'); lt('crossG', 'Gg2'); lt('Gg2', 'apexB');
  lt('apexB', 'near'); lt('near', 'sr1'); lt('near', 'candA'); lt('sr1', 'crossF'); lt('candA', 'crossF');
  // 領域鎖
  ltR('sr1', 'Gg6', 'A'); ltR('Gg6', 'boxq0', 'A'); ltR('boxq0', 'candA', 'A'); ltR('boxq0', 'crossF', 'A');
  ltR('sr1', 'Gg6', 'B'); ltR('Gg6', 'candA', 'B'); ltR('candA', 'boxq0', 'B'); ltR('boxq0', 'crossF', 'B');
  ltR('sr1', 'Gg6', 'C'); ltR('Gg6', 'candA', 'C'); ltR('candA', 'crossF', 'C'); ltR('crossF', 'boxq0', 'C');
  ltR('sr1', 'candA', 'D'); ltR('candA', 'Gg6', 'D'); ltR('Gg6', 'crossF', 'D'); ltR('crossF', 'boxq0', 'D');
  ltR('sr1', 'candA', 'E'); ltR('candA', 'crossF', 'E'); ltR('crossF', 'Gg6', 'E'); ltR('Gg6', 'boxq0', 'E');
  ltR('near', 'candA', 'F'); ltR('candA', 'sr1', 'F'); ltR('sr1', 'crossF', 'F'); ltR('crossF', 'Gg6', 'F'); ltR('Gg6', 'boxq0', 'F');
  // pin 内不等式
  const ltP = (nmA, nmB, pk) => certIneq(pk + ':' + nmA + '<' + nmB, REG[pk].lo, REG[pk].hi, sub(nmA, nmB), 'NEG', false);
  ltP('sr1', 'Gg6', 'P1'); ltP('Gg6', 'candA', 'P1'); ltP('Gg6', 'boxq0', 'P1'); ltP('boxq0', 'crossF', 'P1');
  ltP('sr1', 'Gg6', 'P3'); ltP('Gg6', 'candA', 'P3'); ltP('candA', 'crossF', 'P3'); ltP('candA', 'boxq0', 'P3');
  ltP('sr1', 'Gg6', 'P4'); ltP('sr1', 'candA', 'P4'); ltP('Gg6', 'crossF', 'P4'); ltP('candA', 'crossF', 'P4'); ltP('crossF', 'boxq0', 'P4');
  ltP('sr1', 'candA', 'P5'); ltP('candA', 'crossF', 'P5'); ltP('Gg6', 'boxq0', 'P5'); ltP('crossF', 'boxq0', 'P5');
  ltP('near', 'candA', 'P6'); ltP('near', 'sr1', 'P6'); ltP('candA', 'crossF', 'P6'); ltP('sr1', 'crossF', 'P6'); ltP('crossF', 'Gg6', 'P6'); ltP('Gg6', 'boxq0', 'P6');
  // 単調性 (交差の一意性)
  const mono = (name, c, want) => certIneq('mono:' + name, WIN.lo, WIN.hi, derivCoeff(c), want, true);
  mono('h1', h1, 'POS'); mono('h3', h3, 'POS');
  mono('h4', h4, 'NEG'); mono('h5', h5, 'NEG'); mono('h6a', h6a, 'NEG'); mono('h6b', h6b, 'NEG');
  mono('far-apex2', sub('far', 'apex2'), 'NEG');
  // 端点符号 (交差の存在)
  const ep = {};
  for (const [nm, c, s] of [['h1', h1, +1], ['h3', h3, +1], ['h4', h4, -1], ['h5', h5, -1], ['h6a', h6a, -1], ['h6b', h6b, -1]]) {
    const sL = exprSignAtPoint(L.hi, c), sR = exprSignAtPoint(PHI0.lo, c);
    ep[nm] = { left: sL, right: sR };
    if (sL !== -s || sR !== s) { fail++; failList.push({ kind: 'endpoint', nm }); }
  }
  const out = {
    mode: 'certify', window: { lo: 'pi/17', hi: 'pi/16' },
    pins: { P1: { lo: P1.lo.toString(16), hi: P1.hi.toString(16) }, P3: { lo: P3.lo.toString(16), hi: P3.hi.toString(16) },
      P4: { lo: P4.lo.toString(16), hi: P4.hi.toString(16) }, P5: { lo: P5.lo.toString(16), hi: P5.hi.toString(16) },
      P6: { lo: P6.lo.toString(16), hi: P6.hi.toString(16) } },
    regions: Object.fromEntries(Object.entries(REG).map(([k, v]) => [k, { lo: v.lo.toString(16), hi: v.hi.toString(16) }])),
    nTypes: TYPES.length, nConditions: CONDS.length,
    condResults: results, ach, ineq: { tasks: ineq.tasks, fail: ineq.fail, list: ineq.list },
    endpoints: ep, fail, failList: failList.slice(0, 100),
    elapsedMs: Date.now() - t0,
  };
  fs.writeFileSync('outputs/s8-certify.json', JSON.stringify(out, null, 1));
  console.log(JSON.stringify({ ...out, condResults: undefined, failList: undefined }, null, 1));
  return fail === 0;
}

if (require.main === module) {
  const mode = process.argv[2] || 'selftest';
  fs.mkdirSync('outputs', { recursive: true });
  if (mode === 'selftest') process.exit(selftest() ? 0 : 1);
  else if (mode === 'polyid') { initConstants(); console.log(JSON.stringify(polyid(), null, 1)); }
  else if (mode === 'enum') enumMode(parseInt(process.argv[3] || '40'));
  else if (mode === 'sweep') sweepMode(parseInt(process.argv[3] || '60'));
  else if (mode === 'certify') process.exit(certifyMode() ? 0 : 1);
  else console.log('unknown mode');
}
