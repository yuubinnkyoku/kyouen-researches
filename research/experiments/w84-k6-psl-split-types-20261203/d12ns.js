function isPrime(n) { if (n < 2) return false; if (n % 2 === 0) return n === 2;
  for (let d = 3; d * d <= n; d += 2) if (n % d === 0) return false; return true; }
function factorize(n) { const f = []; let m = n;
  for (let d = 2; d * d <= m; d++) while (m % d === 0) { f.push(d); m /= d; }
  if (m > 1) f.push(m); return f; }
function eulerPhi(n) { let r = n; for (const p of new Set(factorize(n))) r = r / p * (p - 1); return r; }
function divisorsOf(n) { const out = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { out.push(d); if (d * d !== n) out.push(n / d); }
  return out.sort((a, b) => a - b); }
function primePowersUpTo(Q) { const out = [];
  for (let p = 2; p <= Q; p++) if (isPrime(p)) for (let v = p; v <= Q; v *= p) out.push(v);
  return out.sort((a, b) => a - b); }

function makeGF(q) {
  let p = q, n = 1;
  outer: for (let pp = 2; pp * pp <= q; pp++) {
    if (!isPrime(pp) || q % pp !== 0) continue;
    let t = q, e = 0;
    while (t % pp === 0) { t /= pp; e++; }
    if (t === 1) { p = pp; n = e; break outer; } }
  const INF = q;
  let add, mul, neg, ALOG, LOG, SQ;
  const modPowInt = (b, e, m) => { let r = 1; b %= m; while (e) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; };
  if (n === 1) {
    add = (a, b) => (a + b) % p; mul = (a, b) => (a * b) % p; neg = a => (p - a) % p;
    let g = 1;
    if (p > 2) { const fac = [...new Set(factorize(p - 1))];
      for (let c = 2; c < p; c++) if (fac.every(d => modPowInt(c, (p - 1) / d, p) !== 1)) { g = c; break; } }
    ALOG = new Int32Array(p - 1); ALOG[0] = 1;
    for (let i = 1; i < p - 1; i++) ALOG[i] = ALOG[i - 1] * g % p;
    LOG = new Int32Array(p).fill(-1);
    for (let i = 0; i < p - 1; i++) LOG[ALOG[i]] = i;
    SQ = new Uint8Array(p); SQ[0] = 1;
    for (let i = 0; i < p - 1; i += 2) SQ[ALOG[i]] = 1;
  } else {
    const toDigits = v => { const r = new Array(n).fill(0); let t = v; for (let i = 0; i < n; i++) { r[i] = t % p; t = Math.floor(t / p); } return r; };
    const toInt = d => { let v = 0; for (let i = n - 1; i >= 0; i--) v = v * p + d[i]; return v; };
    let irr = null;
    const evalPoly = (c, x) => { let v = 1; for (let i = 0; i < n; i++) v = v * x % p;
      let px = 1; for (let i = 0; i < n; i++) { v += c[i] * px % p; px = px * x % p; } return v % p; };
    const dividesQuad = (c, q2) => {
      let a0 = 1, a1 = 0; const seq = [[1, 0]];
      for (let k = 1; k <= n; k++) { const u = a0, v = a1;
        a0 = ((-v * q2[0]) % p + p) % p; a1 = ((u - v * q2[1]) % p + p) % p; seq.push([a0, a1]); }
      let r0 = seq[n][0] % p, r1 = seq[n][1] % p;
      for (let i = 0; i < n; i++) { r0 = (r0 + c[i] * seq[i][0]) % p; r1 = (r1 + c[i] * seq[i][1]) % p; }
      return r0 === 0 && r1 === 0; };
    search: for (let v = 0; v < Math.pow(p, n); v++) {
      const c = toDigits(v);
      let bad = false;
      for (let x = 0; x < p; x++) if (evalPoly(c, x) === 0) { bad = true; break; }
      if (bad) continue;
      if (n >= 4) {
        for (let q0 = 0; q0 < p && !bad; q0++) for (let q1 = 0; q1 < p; q1++) {
          let red = false;
          for (let x = 0; x < p; x++) if ((x * x + q1 * x + q0) % p === 0) { red = true; break; }
          if (red) continue;
          if (dividesQuad(c, [q0, q1, 1])) { bad = true; break; } }
        if (bad) continue; }
      if (n >= 6) {
        const dividesCubic = (c, q3) => {
          // x^k mod (x^3+q3[2]x^2+q3[1]x+q3[0]) via 3-dim linear recurrence
          let a0 = 1, a1 = 0, a2 = 0; const seq = [[1, 0, 0]];
          for (let k = 1; k <= n; k++) { const u = a0, v = a1, w = a2;
            a0 = ((-w * q3[0]) % p + p) % p; a1 = ((u - w * q3[1]) % p + p) % p; a2 = ((v - w * q3[2]) % p + p) % p;
            seq.push([a0, a1, a2]); }
          let r0 = seq[n][0] % p, r1 = seq[n][1] % p, r2 = seq[n][2] % p;
          for (let i = 0; i < n; i++) { r0 = (r0 + c[i] * seq[i][0]) % p; r1 = (r1 + c[i] * seq[i][1]) % p; r2 = (r2 + c[i] * seq[i][2]) % p; }
          return r0 === 0 && r1 === 0 && r2 === 0; };
        for (let q0 = 0; q0 < p && !bad; q0++) for (let q1 = 0; q1 < p && !bad; q1++) for (let q2 = 0; q2 < p; q2++) {
          // monic cubic reducible iff it has a linear factor
          let red = false;
          for (let x = 0; x < p; x++) if ((x * x * x + q2 * x * x + q1 * x + q0) % p === 0) { red = true; break; }
          if (red) continue;
          if (dividesCubic(c, [q0, q1, q2])) { bad = true; break; } }
        if (bad) continue; }
      irr = c; break search; }
    if (!irr) throw new Error('no irreducible poly q=' + q);
    const pmulmod = (a, b) => {
      const r = new Array(2 * n - 1).fill(0);
      for (let i = 0; i < n; i++) { if (!a[i]) continue; for (let j = 0; j < n; j++) r[i + j] = (r[i + j] + a[i] * b[j]) % p; }
      for (let d = 2 * n - 2; d >= n; d--) { const cc = r[d]; if (!cc) continue; r[d] = 0;
        for (let i = 0; i < n; i++) r[d - n + i] = (r[d - n + i] - cc * irr[i] % p + p) % p; }
      return r; };
    add = (a, b) => { const A = toDigits(a), B = toDigits(b); const R = new Array(n);
      for (let i = 0; i < n; i++) R[i] = (A[i] + B[i]) % p; return toInt(R); };
    mul = (a, b) => toInt(pmulmod(toDigits(a), toDigits(b)));
    neg = a => { const A = toDigits(a); const R = new Array(n);
      for (let i = 0; i < n; i++) R[i] = (p - A[i]) % p; return toInt(R); };
    const order = q - 1, fac = [...new Set(factorize(order))];
    let g = -1;
    for (let c = 2; c < q; c++) { let ok = true;
      for (const d of fac) { let r = 1, b = c, e = order / d;
        while (e) { if (e & 1) r = mul(r, b); b = mul(b, b); e >>= 1; } if (r === 1) { ok = false; break; } }
      if (ok) { g = c; break; } }
    if (g < 0) throw new Error('no primitive q=' + q);
    ALOG = new Int32Array(order); ALOG[0] = 1;
    for (let i = 1; i < order; i++) ALOG[i] = mul(ALOG[i - 1], g);
    LOG = new Int32Array(q).fill(-1);
    for (let i = 0; i < order; i++) LOG[ALOG[i]] = i;
    SQ = new Uint8Array(q); SQ[0] = 1;
    for (let k = 0; k < order; k++) SQ[ALOG[(2 * k) % order]] = 1;
    for (let a = 1; a < q; a++) for (let b = 1; b < q; b++)
      if (mul(a, b) === 0) throw new Error('zero divisors q=' + q); }
  const inv = v => { if (v === 0) throw new Error('inv0'); return ALOG[(q - 1 - LOG[v]) % (q - 1)]; };
  const div = (u, v) => u === 0 ? 0 : ALOG[(LOG[u] + q - 1 - LOG[v]) % (q - 1)];
  return { q, p, n, INF, add, mul, neg, inv, div, ALOG, LOG, SQ }; }


// ============================================================================
// d12ns.js: D12ns 鏡映定数 s = 3+3[12|q+1] の独立マイクロ検証器（w84 第2成果）
//
// F_{q^2} = F_q(beta), beta^2 = d（非平方）のモデルで非分裂 C6 とその
// 正規化群の鏡映を明示構成し、次を検証する:
//   A. N(zeta)（zeta は非分裂 C6 の生成元の代表）が平方 ⟺ 12 | q+1
//   B. 鏡映 rho_k = r^k sigma_{c0}（c0 = x^{1-q}, N(c0) = 1）に対し
//      lambda_k = -det(rho_k) = N(zeta)^k であり、
//      rho_k split ⟺ lambda_k 平方（split 判定の検証も兼ねる）
//   C. s(D12ns) = 3+3[12|q+1]、n = 1+3[12∤q+1]（r^3 は常に nonsplit）
//   D. V4 ペア {rho_k, rho_{k+3}}: 12|q+1 なら両方 split（V4M×3）、
//      否なら 1 つずつ（V4B×3）
//   E. sigma_c(S)=S ⟺ [c] ∈ {[zeta^j c0]}（鏡映類はちょうど 6 個。
//      q<=200 は全類、以降はサンプル検査）
//   F. {r^k, rho_k}（12 元）は PGL で互いに非比例・r は PGL 位数 6
//      （r^6 はスカラー、r^k (k<6) は非スカラー）・rho_k r rho_k ~ r^{-1}
// 不動点は P^1(F_q) 上の Möbius 作用の直接計算（w84 の census/witness
// とは独立のコード経路）。
// ============================================================================
const fs = require('fs');
const path = require('path');
const OUTDIR = path.join(__dirname, 'outputs');

function makeExt(GF) {
  const q = GF.q;
  let d = 0;
  for (let v = 2; v < q; v++) if (!GF.SQ[v]) { d = v; break; }
  if (!d) throw new Error('no nonsquare q=' + q);
  const add = (x, y) => [GF.add(x[0], y[0]), GF.add(x[1], y[1])];
  const neg = x => [GF.neg(x[0]), GF.neg(x[1])];
  const mul = (x, y) => [GF.add(GF.mul(x[0], y[0]), GF.mul(d, GF.mul(x[1], y[1]))),
                         GF.add(GF.mul(x[0], y[1]), GF.mul(x[1], y[0]))];
  const one = [1, 0];
  const eq = (x, y) => x[0] === y[0] && x[1] === y[1];
  const pow = (x, e) => { let r = one, b = x; while (e) { if (e & 1) r = mul(r, b); b = mul(b, b); e >>= 1; } return r; };
  const conj = x => [x[0], GF.neg(x[1])];
  const norm = x => GF.add(GF.mul(x[0], x[0]), GF.neg(GF.mul(d, GF.mul(x[1], x[1]))));
  const inFq = x => x[1] === 0;
  const inv = x => { const n = norm(x); if (n === 0) throw new Error('inv0');
    return [GF.div(x[0], n), GF.neg(GF.div(x[1], n))]; };
  const gen = () => { const order = q * q - 1, fac = [...new Set(factorize(order))];
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
      if (!a && !b) continue;
      const c = [a, b]; let ok = true;
      for (const pp of fac) if (eq(pow(c, Math.floor(order / pp)), one)) { ok = false; break; }
      if (ok) return c; }
    throw new Error('no generator q=' + q); };
  return { q, d, add, neg, mul, one, eq, pow, conj, norm, inFq, inv, gen };
}

// ---- 2x2 行列（F_q 上、整数表現）----
function matMul(M, N, GF) { const [[a, b], [c, d]] = M, [[e, f], [g, h]] = N;
  return [[GF.add(GF.mul(a, e), GF.mul(b, g)), GF.add(GF.mul(a, f), GF.mul(b, h))],
          [GF.add(GF.mul(c, e), GF.mul(d, g)), GF.add(GF.mul(c, f), GF.mul(d, h))]]; }
function matPow(M, k, GF) { let r = [[1, 0], [0, 1]]; let b = M;
  while (k) { if (k & 1) r = matMul(r, b, GF); b = matMul(b, b, GF); k >>= 1; } return r; }
function matDet(M, GF) { return GF.sub ? GF.sub(GF.mul(M[0][0], M[1][1]), GF.mul(M[0][1], M[1][0]))
  : GF.add(GF.mul(M[0][0], M[1][1]), GF.neg(GF.mul(M[0][1], M[1][0]))); }
function isScalar(M) { return M[0][1] === 0 && M[1][0] === 0 && M[0][0] === M[1][1]; }
function propEq(M, N, GF) { // PGL で同じ元 ⟺ 非零スカラー比
  const d1 = matDet(M, GF), d2 = matDet(N, GF);
  if (d1 === 0 || d2 === 0) return false;
  // M = u N ⟺ M * adj(N) = u I
  const adjN = [[N[1][1], GF.neg(N[0][1])], [GF.neg(N[1][0]), N[0][0]]];
  const P = matMul(M, adjN, GF);
  return isScalar(P) && P[0][0] !== 0; }
// Möbius x ↦ (Ax+B)/(Cx+D) の P^1(F_q) 上の不動点数（0 または 2 を期待）
function fpCount(M, GF) { const [[A, B], [C, D]] = M;
  if (C === 0) { let cnt = 1; // ∞ 固定
    const t = GF.add(D, GF.neg(A));
    if (t === 0) { if (B === 0) return -1; return cnt; } // -1 = 恒等
    return cnt + 1; }
  const t = GF.add(D, GF.neg(A));
  const disc = GF.add(GF.mul(t, t), GF.mul(4, GF.mul(C, B)));
  if (disc === 0) return 1;
  return GF.SQ[disc] ? 2 : 0; }

function checkD12ns(q) {
  const GF = makeGF(q); const E = makeExt(GF);
  const errs = [];
  const chk = (name, ok, info) => { if (!ok) errs.push(name + (info ? ' ' + JSON.stringify(info) : '')); };
  const g = E.gen();
  const zeta = E.pow(g, (q + 1) / 6);
  // [zeta] は商 F_{q^2}*/F_q* で位数 6
  for (let k = 1; k <= 5; k++) chk('zeta-notFq-k' + k, !E.inFq(E.pow(zeta, k)));
  chk('zeta6-inFq', E.inFq(E.pow(zeta, 6)));
  // A: N(zeta) の平方類
  const Nz = E.norm(zeta);
  const e12p = (q + 1) % 12 === 0;
  chk('claimA', (GF.SQ[Nz] === 1) === e12p, { Nz, e12p, sq: GF.SQ[Nz] });
  // x, c0 = x^{1-q}
  const x = g;
  const c0 = E.mul(x, E.inv(E.conj(x)));
  chk('Nc0-is-1', E.norm(c0) === 1, { Nc0: E.norm(c0) });
  // S = C6 軌道（x の）
  const S = []; for (let j = 0; j < 6; j++) S.push(E.pow(zeta, j) === null ? null : E.mul(E.pow(zeta, j), x));
  // 射影的に 6 点（比が F_q* でない）
  for (let i = 0; i < 6; i++) for (let j = i + 1; j < 6; j++) {
    const r = E.mul(S[i], E.inv(S[j]));
    chk('S-distinct', !E.inFq(r) || r[0] === 0, { i, j }); }
  // 行列
  const Mz = [[zeta[0], GF.mul(E.d, zeta[1])], [zeta[1], zeta[0]]]; // mult by zeta
  const Sc0 = [[c0[0], GF.mul(GF.neg(c0[1]), E.d)], [c0[1], GF.neg(c0[0])]]; // sigma_{c0}: x ↦ c0 * conj(x)
  // F: r は PGL 位数 6
  chk('R6-scalar', isScalar(matPow(Mz, 6, GF)));
  for (let k = 1; k < 5; k++) chk('Rk-notscalar-k' + k, !isScalar(matPow(Mz, k, GF)));
  // E: sigma_{c0} は S を保つ（射影的）: sigma(zeta^j x) = c0 * conj(zeta^j) * conj(x)
  const conjZeta = E.conj(zeta);
  for (let j = 0; j < 6; j++) {
    const img = E.mul(E.mul(c0, E.pow(conjZeta, j)), E.conj(x));
    let hit = false;
    for (const s of S) { const r = E.mul(img, E.inv(s)); if (E.inFq(r) && r[0] !== 0) { hit = true; break; } }
    chk('sigmaC0-stabilizes-S-j' + j, hit, { j }); }
  // E': sigma_c(S)=S ⟺ [c] ∈ {[zeta^j c0]}（鏡映類はちょうど 6 個）。
  // 小さい q は商 F_{q^2}*/F_q*（q+1 類、[gamma^m] が全類を走る）で全数、
  // 大きい q は代表サンプルで検査。
  const inReflClass = cp => { for (let j = 0; j < 6; j++) {
      const r = E.mul(cp, E.inv(E.mul(E.pow(zeta, j), c0)));
      if (E.inFq(r) && r[0] !== 0) return true; } return false; };
  const stabilizes = cp => { const img = E.mul(cp, E.conj(x));
    for (const s of S) { const r = E.mul(img, E.inv(s)); if (E.inFq(r) && r[0] !== 0) return true; } return false; };
  if (q <= 200) {
    for (let m = 0; m <= q; m++) { const cp = E.pow(g, m);
      chk('refl-class-iff-m' + m, stabilizes(cp) === inReflClass(cp), { m }); } }
  else { let tested = 0;
    for (let m = 0; m < 40 && tested < 8; m++) { const cp = E.pow(g, m);
      if (inReflClass(cp)) continue;
      chk('nonrefl-not-stabilize-m' + m, !stabilizes(cp), { m }); tested++; }
    chk('nonrefl-sampled', tested > 0); }
  // 鏡映 rho_k = R^k Sc0
  const Rk = []; for (let k = 0; k < 6; k++) Rk.push(matPow(Mz, k, GF));
  const rhos = []; const lams = []; const splits = [];
  for (let k = 0; k < 6; k++) {
    const rho = matMul(Rk[k], Sc0, GF);
    rhos.push(rho);
    const sq = matMul(rho, rho, GF);
    const lam = GF.neg(matDet(rho, GF));
    chk('rho-scalar-square-k' + k, isScalar(sq) && sq[0][0] === lam, { k });
    // B: lam = N(zeta)^k * N(c0) = N(zeta)^k
    const want = (() => { let r = 1, b = Nz, e = k; while (e) { if (e & 1) r = GF.mul(r, b); b = GF.mul(b, b); e >>= 1; } return r; })();
    chk('lam-formula-k' + k, lam === want, { k, lam, want });
    const fps = fpCount(rho, GF);
    chk('rho-involution-fp-k' + k, fps === 0 || fps === 2, { k, fps });
    const split = fps === 2;
    splits.push(split);
    chk('split-criterion-k' + k, split === (GF.SQ[lam] === 1), { k });
    const pred = e12p ? true : (k % 2 === 0);
    chk('split-predicted-k' + k, split === pred, { k, split, pred }); }
  const s = splits.filter(Boolean).length;
  const n = 7 - s - 1; // r^3 を除く鏡映の nonsplit 数 → n_total = 1 + (6 - s)
  chk('s-constant', s === 3 + (e12p ? 3 : 0), { s });
  // r^3 は nonsplit
  const R3 = Rk[3];
  const lam3 = GF.neg(matDet(R3, GF));
  chk('r3-nonsplit', fpCount(R3, GF) === 0 && GF.SQ[lam3] !== 1, { lam3 });
  // D: V4 ペア {rho_k, rho_{k+3}}
  let v4m = 0, v4b = 0;
  for (let k = 0; k < 3; k++) {
    const a = splits[k], b = splits[k + 3];
    if (a && b) v4m++; else if (a !== b) v4b++; }
  chk('v4-constant', v4m === (e12p ? 3 : 0) && v4b === (e12p ? 0 : 3), { v4m, v4b });
  // F: 12 元は PGL で互いに非比例、rho r rho ~ r^{-1}
  const tw = Rk.concat(rhos);
  for (let i = 0; i < 12; i++) for (let j = i + 1; j < 12; j++)
    chk('distinct-' + i + '-' + j, !propEq(tw[i], tw[j], GF));
  for (let k = 0; k < 6; k++) {
    const P = matMul(matMul(rhos[k], Mz, GF), rhos[k], GF);
    chk('rho-inverts-R-k' + k, propEq(P, Rk[5], GF), { k }); }
  return { q, s, n: 1 + (6 - s), e12p, Nz_square: GF.SQ[Nz] === 1, v4m, v4b, errs };
}

function main() {
  const QMAX = Number(process.argv[2]) || 100000;
  const bodies = primePowersUpTo(QMAX).filter(q => q % 2 === 1 && (q + 1) % 6 === 0);
  const out = []; const t0 = Date.now();
  let done = 0;
  for (const q of bodies) {
    const r = checkD12ns(q);
    out.push(r);
    if (r.errs.length) { console.log('FAIL q=' + q + ': ' + r.errs.join(' | ')); process.exit(1); }
    done++;
    if (done % 200 === 0) console.log('  ... ' + done + '/' + bodies.length + ' (q=' + q + ')'); }
  const ms = Date.now() - t0;
  const n12 = out.filter(r => r.e12p).length;
  const line = 'd12ns check OK: ' + out.length + ' prime powers q<= ' + QMAX + ' with 6|q+1 (12|q+1: ' + n12 + ' bodies) in ' + ms + 'ms. Verified: N(zeta) square <=> 12|q+1, lam(rho_k) = N(zeta)^k with N(c0)=1, split <=> lam square, s = 3+3[12|q+1], r^3 nonsplit, v4M/v4B = 3[12|q+1]/3[12∤q+1], sigma_{c0} stabilizes the C6-orbit, 12 distinct elements, rho inverts r.';
  fs.writeFileSync(path.join(OUTDIR, 'd12ns_check.txt'), line + '\n');
  fs.writeFileSync(path.join(OUTDIR, 'd12ns_check.json'), JSON.stringify(out.map(r => ({ q: r.q, s: r.s, n: r.n, e12p: r.e12p, v4m: r.v4m, v4b: r.v4b }))));
  console.log(line);
  // 小さい q の表
  for (const r of out.filter(r => r.q <= 200)) console.log('  q=' + r.q + ' 12|q+1=' + (r.e12p ? 1 : 0) + ' s=' + r.s + ' n=' + r.n + ' v4M=' + r.v4m + ' v4B=' + r.v4b);
}
main();
