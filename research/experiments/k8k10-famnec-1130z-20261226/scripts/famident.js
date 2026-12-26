// famident.js: machine verification of the FAM-IDENTITY theorem.
// For every (-h,h,0) candidate from the K3422 classification (h in 2..24,
// main + sub cases): check
//   (I1) A_q = h^2 - u*v            (with u = y_q - y_1, v = y_q + y_1)
//   (I2) M = A_q^2 + 4h^2 y_q^2 = (u^2+h^2)(v^2+h^2)   (Brahmagupta-Fibonacci)
//   (I3) the GAP-FAM family fit (t,b) from integer factorization of M
//        equals (u,v) up to order and signs.
// Also verifies the uv product identities: main uv = tau*(2h^2-m),
// sub uv = h*tau*(h*g-delta)/g.
const { execFileSync } = require('child_process');
const DMI = '/home/user/work/k8k10/kit4/scripts/dmineq.js';

function isqrt(n) { if (n < 2n) return n; let x = BigInt(Math.floor(Math.sqrt(Number(n)))) + 1n; while (x * x > n) x = (x + n / x) / 2n; return x; }
function isSq(n) { if (n < 0n) return false; const r = isqrt(n); return r * r === n; }
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }
function pollard(n) {
  if (n % 2n === 0n) return 2n;
  let c = 1n;
  while (true) {
    let x = 2n, y = 2n, d = 1n;
    const f = (v) => (v * v + c) % n;
    while (d === 1n) { x = f(x); y = f(f(y)); if (x === y) { d = n; break; } d = gcd(x > y ? x - y : y - x, n); }
    if (d !== n && d > 1n) return d;
    c += 1n;
  }
}
function factorize(n) {
  const out = [], stack = [n];
  while (stack.length) {
    let v = stack.pop();
    if (v === 1n) continue;
    if (isSq(v)) { const r = isqrt(v); stack.push(r); stack.push(r); continue; }
    let handled = false;
    for (let p = 2n; p < 1000n; p++) { if (v % p === 0n) { if (v === p) out.push(v); else { stack.push(p); stack.push(v / p); } handled = true; break; } }
    if (handled) continue;
    let d2 = v - 1n, r = 0n;
    while (d2 % 2n === 0n) { d2 /= 2n; r++; }
    let prime = true;
    for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
      if (a % v === 0n) continue;
      let x = 1n, ee = d2, base = a % v;
      while (ee > 0n) { if (ee & 1n) x = x * base % v; base = base * base % v; ee >>= 1n; }
      if (x === 1n || x === v - 1n) continue;
      let ok = false;
      for (let i = 1n; i < r; i++) { x = x * x % v; if (x === v - 1n) { ok = true; break; } }
      if (!ok) { prime = false; break; }
    }
    if (prime) { out.push(v); continue; }
    const d = pollard(v); stack.push(d); stack.push(v / d);
  }
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}
function allDivisors(n) {
  const pf = factorize(n), cnt = new Map();
  for (const p of pf) cnt.set(p, (cnt.get(p) || 0) + 1);
  let divs = [1n];
  for (const [p, e] of cnt) {
    const nd = []; let pe = 1n;
    for (let i = 0; i <= e; i++) { for (const d of divs) nd.push(d * pe); pe *= p; }
    divs = nd;
  }
  return divs;
}
function familyFit(M, h) {
  const h2 = BigInt(h * h), fits = [];
  for (const f of allDivisors(M)) {
    if (f < h2 + 1n) continue;
    const t2 = f - h2;
    if (!isSq(t2)) continue;
    const g2 = M / f - h2;
    if (g2 < 1n || !isSq(g2)) continue;
    fits.push([isqrt(t2), isqrt(g2)]);
  }
  return fits;
}

function main() {
  const hLo = parseInt(process.argv[2] || '2'), hHi = parseInt(process.argv[3] || '24');
  const rows = [];
  let allOK = true;
  for (let h = hLo; h <= hHi; h++) {
    const j = JSON.parse(execFileSync('node', [DMI, 'class', String(h)], { maxBuffer: 64 * 1024 * 1024 }).toString());
    let n = 0, i1ok = 0, i2ok = 0, i3ok = 0, uvMain = 0, uvSub = 0;
    const bad = [];
    for (const c of j.candidates) {
      if (c.circleFail || c.xintFail || c.M === undefined) continue;
      n++;
      const h2 = h * h;
      const A1 = c.A[0], Aq = c.A[1], Ap = c.A[2];
      const y1 = c.y[0], yq = c.y[1], yp = c.y[2];
      const u = yq - y1, v = yq + y1;
      // I1: A_q = h^2 - uv
      const i1 = (Aq === h2 - u * v);
      // uv product identity
      const uvId = c.src === 'main' ? (u * v === c.tau * (2 * h2 - c.m)) : (u * v === (h * c.tau * (h * c.g - c.delta)) / c.g);
      if (c.src === 'main') uvMain += uvId ? 1 : 0; else uvSub += uvId ? 1 : 0;
      // I2: M = (u^2+h^2)(v^2+h^2)  (BigInt)
      const M = BigInt(c.M);
      const fam = (BigInt(u) * BigInt(u) + BigInt(h2)) * (BigInt(v) * BigInt(v) + BigInt(h2));
      const i2 = (fam === M);
      // I3: factorization family fit contains (u,v) up to order/sign
      const fits = familyFit(M, h);
      const i3 = fits.some(([a, b]) => (a === BigInt(u) && b === BigInt(v)) || (a === BigInt(v) && b === BigInt(u)));
      if (i1) i1ok++; else bad.push({ M: c.M, id: 'I1', u, v, Aq, h2muv: h2 - u * v });
      if (i2) i2ok++; else bad.push({ M: c.M, id: 'I2' });
      if (i3) i3ok++; else bad.push({ M: c.M, id: 'I3', fits: fits.map(x => x.join(',')) });
      // extra: A_p - A_q = 2h^2 g, A_q - A_1 = 2h^2 (shape identities)
      if (Ap - Aq !== 2 * h2 * c.g || Aq - A1 !== 2 * h2) bad.push({ M: c.M, id: 'SHAPE' });
    }
    if (i1ok !== n || i2ok !== n || i3ok !== n || bad.length) allOK = false;
    rows.push({ h, q0: 2 * h, nCand: n, i1ok, i2ok, i3ok, uvMain, uvSub, bad });
    console.error('h=' + h + ' n=' + n + ' I1=' + i1ok + ' I2=' + i2ok + ' I3=' + i3ok + ' bad=' + bad.length);
  }
  console.log(JSON.stringify({ mode: 'famident', hRange: [hLo, hHi], allOK, rows }, null, 1));
}
main();
