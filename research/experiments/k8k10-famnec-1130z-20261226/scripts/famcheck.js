// famcheck.js: GAP-FAM family fit for all (-h,h,0) candidates, h in {2..24}
// Family form: M = (t^2+h^2)(b^2+h^2) for integers t,b >= 1.
// Usage: node famcheck.js <hLo> <hHi>  (runs dmineq.js class per band)
const { execFileSync } = require('child_process');
const path = require('path');

const DMI = path.join(__dirname, '..', '..', 'kit4', 'scripts', 'dmineq.js');

// ---- BigInt sqrt
function isqrt(n) {
  if (n < 2n) return n;
  let x = BigInt(Math.floor(Math.sqrt(Number(n)))) + 1n;
  while (x * x > n) x = (x + n / x) / 2n;
  return x;
}
function isSq(n) { if (n < 0n) return false; const r = isqrt(n); return r * r === n; }

// ---- Pollard rho factorization (BigInt)
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }
function pollard(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  let c = 1n;
  while (true) {
    let x = 2n, y = 2n, d = 1n;
    const f = (v) => (v * v + c) % n;
    while (d === 1n) {
      x = f(x); y = f(f(y));
      if (x === y) { d = n; break; }
      d = gcd(x > y ? x - y : y - x, n);
    }
    if (d !== n && d > 1n) return d;
    c += 1n;
  }
}
function factorize(n) {
  const out = [];
  const stack = [n];
  while (stack.length) {
    let v = stack.pop();
    if (v === 1n) continue;
    if (isSq(v)) { const r = isqrt(v); stack.push(r); stack.push(r); continue; }
    let isP = true;
    for (let p = 2n; p < 1000n; p++) { if (v % p === 0n) { if (v === p) out.push(v); else { stack.push(p); stack.push(v / p); } isP = false; break; } }
    if (!isP) continue;
    // Miller-Rabin
    const bases = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n];
    let d2 = v - 1n, r = 0n;
    while (d2 % 2n === 0n) { d2 /= 2n; r++; }
    let prime = true;
    for (const a of bases) {
      if (a % v === 0n) continue;
      let x = 1n, ee = d2, base = a % v;
      while (ee > 0n) { if (ee & 1n) x = x * base % v; base = base * base % v; ee >>= 1n; }
      if (x === 1n || x === v - 1n) continue;
      let ok = false;
      for (let i = 1n; i < r; i++) { x = x * x % v; if (x === v - 1n) { ok = true; break; } }
      if (!ok) { prime = false; break; }
    }
    if (prime) { out.push(v); continue; }
    const d = pollard(v);
    stack.push(d); stack.push(v / d);
  }
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}

function divisorsOf(n) {
  const pf = factorize(n);
  const divs = [1n];
  const cnt = new Map();
  for (const p of pf) cnt.set(p, (cnt.get(p) || 0) + 1);
  for (const [p, e] of cnt) {
    const nd = [];
    let pe = 1n;
    for (let i = 0; i <= e; i++) { for (const d of divs) nd.push(d * pe); pe *= p; }
    // dedupe not needed (distinct primes)
    return nd; // placeholder, replaced below
  }
  // unreachable
}

// proper divisor enumeration from prime-factor map
function allDivisors(n) {
  const pf = factorize(n);
  const cnt = new Map();
  for (const p of pf) cnt.set(p, (cnt.get(p) || 0) + 1);
  let divs = [1n];
  for (const [p, e] of cnt) {
    const nd = [];
    let pe = 1n;
    for (let i = 0; i <= e; i++) { for (const d of divs) nd.push(d * pe); pe *= p; }
    divs = nd;
  }
  return divs;
}

// family fit: exists f | M with f-h^2 and M/f-h^2 both perfect squares
function familyFit(M, h) {
  const h2 = BigInt(h * h);
  const divs = allDivisors(M);
  const fits = [];
  for (const f of divs) {
    if (f < h2 + 1n) continue;
    const t2 = f - h2;
    if (!isSq(t2)) continue;
    const g2 = M / f - h2;
    if (g2 < 1n) continue;
    if (!isSq(g2)) continue;
    fits.push([isqrt(t2), isqrt(g2)]);
  }
  return fits;
}

function main() {
  const hLo = parseInt(process.argv[2] || '2'), hHi = parseInt(process.argv[3] || '24');
  const rows = [];
  for (let h = hLo; h <= hHi; h++) {
    const raw = execFileSync('node', [DMI, 'class', String(h)], { maxBuffer: 64 * 1024 * 1024 }).toString();
    const j = JSON.parse(raw);
    let nCand = 0, nFam = 0, nK3 = 0, nK3Fam = 0;
    const k3FamDetail = [];
    const nonFam = [];
    for (const c of j.candidates) {
      if (c.circleFail || c.xintFail || c.M === undefined) continue;
      nCand++;
      const M = BigInt(c.M);
      const fits = familyFit(M, h);
      if (fits.length > 0) nFam++;
      if (c.classSize === 3) {
        nK3++;
        if (fits.length > 0) { nK3Fam++; k3FamDetail.push({ M: c.M, tb: fits.map(x => x[0] + ',' + x[1]) }); }
        else k3FamDetail.push({ M: c.M, tb: [] });
      } else if (fits.length === 0) {
        nonFam.push({ M: c.M, classSize: c.classSize, src: c.src, m: c.m, g: c.g });
      }
    }
    rows.push({ h, q0: 2 * h, nCand, nFam, nNonFam: nCand - nFam, nK3, nK3Fam, k3FamDetail, nonFam });
    console.error('h=' + h + ' cand=' + nCand + ' fam=' + nFam + ' k3=' + nK3 + ' k3fam=' + nK3Fam);
  }
  console.log(JSON.stringify({ mode: 'famcheck', hRange: [hLo, hHi], rows }, null, 1));
}
main();
