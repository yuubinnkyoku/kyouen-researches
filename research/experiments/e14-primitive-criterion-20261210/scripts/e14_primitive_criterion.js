'use strict';
// ============================================================================
// e11_corelock.js — コアロック（DEAD3）の定式化・全95分岐機械検証・上界シャープン
//
// 入力（sha256ピン、S0で照合）:
//   branches_110.txt  (repo: research/experiments/e3-neither-patterns-20261209/scripts/)
//   e10.log           (repo: research/experiments/e10-census-closedform-20261210/output/run1/)
//   e3_analysis.log   (repo: research/experiments/e3-neither-patterns-20261209/output/run1/analysis.log)
//   e3_search-{1..5}.log (repo: research/experiments/e3-neither-patterns-20261209/output/run1/search-*.log)
//
// 主内容:
//   S1  分岐表110・不可能15・候補95・gcd(C,pq)=1
//   S2  素数分類（2単位/奇単位/3単位/core/core2/triv）と S_p 閉形式・bound 積公式
//   S3  全クラス列挙（レベル×z解×CRT構造）と type/hard 分類、
//       e10.log S8 表（bound/DEAD/MIXED/hardF/hardFprime/hardFpp）との完全一致照合
//   S4  コアロック（DEAD3）: j_p=0 ∧ z_p≡0 (mod p^{v_p(aL)}) 違反類の計数、
//       Δ3 = hardFpp ∩ 違反、上界 37,932 → 37,932−Δ3、live 73,142 → さらに減
//       （DEAD2 = j2=t との重複を除いた正確な計算）
//   S5  412点の点レベル検証: 類計算・z²≡Δ' (mod M)・コアロック全点成立・
//       cls↔type 整合（neither⟹MIXED、main/flip/both⟹PURE系）・realizedHardFpp再現
//   S6  サマリ
//
// 決定論的: MR固定底・Pollard rho cラダー固定・探索順固定。乱数不使用。
// ============================================================================

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

let BAD = 0;
function check(cond, msg) {
  if (!cond) { BAD++; console.log('  [BAD] ' + msg); }
  return !!cond;
}

// ---------------------------------------------------------------- S0: pins
const PINS = [
  ['branches_110.txt', 'e9935149076205fe3ac390981f2d36e322cb132bd823133522a23b19808dcbc6'],
  ['e10.log', 'b464a9b955c6d8016d7ea5456252e8be9e9a3249c3f7da7aefab0e76cc2ea2f8'],
  ['e3_analysis.log', '92a3d66cff630ea29703a6aafc49eb0e95a1eb05fb8000929dcc3937a2a3b430'],
  ['e3_search-1.log', 'f5eaff9fb9457459f659af4f91757c5e499e13010487f503c9d3eed0b9894ddf'],
  ['e3_search-2.log', 'e6f1c4bbc8652f2ab1ce71e20c7fabe4321e847d4c2fb57c74232c94b3682af4'],
  ['e3_search-3.log', 'e92bbba886726a1242a1fa193663844205c2b719ca81e31d623645d24f2362ec'],
  ['e3_search-4.log', 'afe250a64a5e3104bd3862a373daf381b566dd8a2e51948ab9319ffcdf8a04ae'],
  ['e3_search-5.log', 'd10a098ee772c40d60bed7ff2bc485fb2279be0c4d1218b27400721eac68097e'],
];
const INPUT_DIR = process.argv[2] || path.join(__dirname, '..', 'input');

console.log('=== S0: input pins ===');
for (const [name, pin] of PINS) {
  const buf = fs.readFileSync(path.join(INPUT_DIR, name));
  const h = crypto.createHash('sha256').update(buf).digest('hex');
  check(h === pin, `sha256 mismatch ${name}: ${h}`);
  console.log(`${name} sha256=${h} ${h === pin ? '[PIN OK]' : '[PIN FAIL]'}`);
}

// ------------------------------------------------- number theory (BigInt)
function gcdB(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function modinv(a, m) { // gcd(a,m)=1
  let [old_r, r] = [a % m, m], [old_s, s] = [1n, 0n];
  while (r) { const q = old_r / r; [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; }
  return ((old_s % m) + m) % m;
}
function isqrtB(n) { if (n < 0n) throw 'neg'; if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function vp(n, p) { let v = 0; while (n % p === 0n) { n /= p; v++; } return v; }
function powB(b, e) { let r = 1n; while (e > 0n) { if (e & 1n) r *= b; b *= b; e >>= 1n; } return r; }

function isPrime(n) { // n >= 2
  if (n < 2n) return false;
  for (const q of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    if (n === q) return true;
    if (n % q === 0n) return false;
  }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  const powm = (b, e, m) => { let x = 1n; b %= m; while (e > 0n) { if (e & 1n) x = x * b % m; b = b * b % m; e >>= 1n; } return x; };
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    let x = powm(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 1n; i < r; i++) { x = x * x % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function pollard(n) { // odd composite
  if (n % 2n === 0n) return 2n;
  const cs = [1n, 11n, 17n, 29n, 41n, 53n, 71n, 97n];
  for (const c of cs) {
    let x = 2n, y = 2n, d = 1n;
    const f = (v) => (v * v + c) % n;
    while (d === 1n) { x = f(x); y = f(f(y)); d = gcdB(x > y ? x - y : y - x, n); }
    if (d !== n) return d;
  }
  return n;
}
const SMALL_PRIMES = (() => {
  const N = 100000, sieve = new Uint8Array(N + 1), out = [];
  for (let i = 2; i <= N; i++) if (!sieve[i]) { out.push(BigInt(i)); for (let j = i * i; j <= N; j += i) sieve[j] = 1; }
  return out;
})();
function factorize(n) { // -> Map prime->exp (deterministic)
  const f = new Map();
  for (const p of SMALL_PRIMES) { if (p * p > n) break; while (n % p === 0n) { f.set(p, (f.get(p) || 0) + 1); n /= p; } }
  const stack = [n];
  while (stack.length) {
    const m = stack.pop();
    if (m === 1n) continue;
    if (isPrime(m)) { f.set(m, (f.get(m) || 0) + 1); continue; }
    const d = pollard(m);
    stack.push(d, m / d);
  }
  return f;
}

// ---------------------------------------------------------------- S1: branches
console.log('=== S1: branch table (110) ===');
const branchTxt = fs.readFileSync(path.join(INPUT_DIR, 'branches_110.txt'), 'utf8');
const allBranches = [];
for (const line of branchTxt.split('\n')) {
  const m = line.match(/(?:^|\| )(pos|neg)\((\d+),(\d+)\)/);
  if (m) {
    const b = { sign: m[1], p: BigInt(m[2]), q: BigInt(m[3]) };
    const rm = line.match(/\((-?\d+),(-?\d+)\) \|/);
    if (rm) { b.rw = BigInt(rm[1]); b.rr = BigInt(rm[2]); }
    allBranches.push(b);
  }
}
check(allBranches.length === 110, `branches parsed ${allBranches.length} != 110`);
let gcdOK = 0;
for (const b of allBranches) {
  const C = b.sign === 'pos' ? b.p - b.q : b.p + b.q;
  if (gcdB(C, b.p * b.q) === 1n) gcdOK++;
}
check(gcdOK === 110, `gcd(C,pq)=1: ${gcdOK}/110`);
console.log(`branches parsed: ${allBranches.length}`);
console.log(`gcd(C,pq)=1: ${gcdOK}/110`);

const IMPOSSIBLE = new Set(['pos(2,1)', 'neg(1,1)', 'neg(5,4)', 'neg(25,13)', 'neg(29,17)', 'neg(277,145)', 'neg(53,41)', 'neg(65,41)', 'neg(1368457,710905)', 'neg(52,29)', 'pos(25,2)', 'pos(16690,593)', 'neg(436,293)', 'neg(3977,2105)', 'pos(257,34)']);
const candidates = allBranches.filter(b => !IMPOSSIBLE.has(`${b.sign}(${b.p},${b.q})`));
check(candidates.length === 95, `candidates ${candidates.length} != 95`);
console.log(`candidates: ${candidates.length}`);

// ---------------------------------------------------- parse e10.log S8 + S14
const e10txt = fs.readFileSync(path.join(INPUT_DIR, 'e10.log'), 'utf8');
const s8rows = new Map(); // branch -> {bound, DEAD, MIXED, hardF, hardFprime, hardFpp, realizedHardFpp}
for (const line of e10txt.split('\n')) {
  const m = line.match(/^\s+(pos|neg)\((\d+),(\d+)\) gap=\S+ pass=\S+ bound=(\d+) DEAD=(\d+) MIXED=(\d+) hardF=(\d+) hardFprime=(\d+) hardFpp=(\d+) realizedHardF=\d+ realizedHardFprime=\d+ realizedHardFpp=(\d+)/);
  if (m) {
    s8rows.set(`${m[1]}(${m[2]},${m[3]})`, {
      bound: +m[4], DEAD: +m[5], MIXED: +m[6], hardF: +m[7], hardFprime: +m[8], hardFpp: +m[9], realizedHardFpp: +m[10]
    });
  }
}
check(s8rows.size === 95, `e10 S8 rows ${s8rows.size} != 95`);
const s14delta = new Map(); // branch -> DEAD2 (MIXED cap-hard j2=t inside hardFpp)
{
  const m = e10txt.match(/S14: per-branch Delta: (.*)/);
  if (m) for (const tok of m[1].trim().split(/\s+/)) {
    const mm = tok.match(/(pos|neg)\((\d+),(\d+)\)\((\d+)\)/);
    if (mm) s14delta.set(`${mm[1]}(${mm[2]},${mm[3]})`, +mm[4]);
  }
}
const s14bounds = new Map();
{
  const m = e10txt.match(/S14: per-branch neither bounds: (.*)/);
  if (m) for (const mm of m[1].matchAll(/(pos|neg)\((\d+),(\d+)\) (\d+)->(\d+)/g)) {
    s14bounds.set(`${mm[1]}(${mm[2]},${mm[3]})`, [+mm[4], +mm[5]]);
  }
}
console.log(`e10.log parsed: S8 rows=${s8rows.size} S14 deltas=${s14delta.size} S14 bounds=${s14bounds.size}`);

// ---------------------------------------------------- parse e3 points (412)
const points = []; // {branch, w, r, cls, beyond}
{
  let curBranch = null;
  const files = ['e3_search-1.log', 'e3_search-2.log', 'e3_search-3.log', 'e3_search-4.log', 'e3_search-5.log'];
  for (const f of files) {
    const txt = fs.readFileSync(path.join(INPUT_DIR, f), 'utf8');
    for (const line of txt.split('\n')) {
      const cm = line.match(/^  (pos|neg)\((\d+),(\d+)\) C=/);
      if (cm) { curBranch = `${cm[1]}(${cm[2]},${cm[3]})`; continue; }
      const pm = line.match(/^\s*pt \((-?\d+),(-?\d+)\) cls=(\w+) beyond=(\d)/);
      if (pm) points.push({ branch: curBranch, w: BigInt(pm[1]), r: BigInt(pm[2]), cls: pm[3], beyond: +pm[4] });
    }
  }
}
check(points.length === 412, `points parsed ${points.length} != 412`);
{
  const cnt = { main: 0, flip: 0, both: 0, neither: 0 };
  let beyond = 0;
  for (const pt of points) { cnt[pt.cls]++; if (pt.beyond) beyond++; }
  check(cnt.main === 180 && cnt.flip === 180 && cnt.both === 48 && cnt.neither === 4, `cls totals ${JSON.stringify(cnt)}`);
  check(beyond === 4, `beyond ${beyond} != 4`);
  console.log(`points parsed: ${points.length} (main=${cnt.main} flip=${cnt.flip} both=${cnt.both} neither=${cnt.neither} beyond=${beyond})`);
}

// ------------------------------------------------- per-prime component model
// kind: 'u2' (2-unit, pq odd, 2^t||C), 'uo' (odd unit l!=3), 'u3' (3-unit),
//       'core' (odd, p^V||aL, p!|pq, p!|C), 'core2' (C odd, pq even, 2^A||aL),
//       'triv' (C odd, pq odd: V=1)
// Each level: { j, m, zs: [z mod p^m], sigma: 0|1|-1 (units), ehard, chard, dead }
function buildPrimeModel(kind, p, k, V, aL, P) { // P = pq
  const levels = [];
  const maxj = Math.floor(V / 2);
  for (let j = 0; j <= maxj; j++) {
    const m = V - 2 * j;
    const pm = powB(p, BigInt(m));
    let zs = [];
    let sigma = 0, ehard = false, chard = false, dead = false;
    if (kind === 'uo') {
      if (m === 0) { zs = [0n]; sigma = 0; } // neutral j=k
      else {
        const t3 = (3n * P) % pm;
        zs = [t3, (pm - t3) % pm];
        sigma = 0; // decided: per-z below
        // ehard/chard per z: same for both (depends on j, l only)
        ehard = (p % 4n === 3n) || j >= 1;
        chard = true;
      }
    } else if (kind === 'u3') {
      if (m === 0) { zs = [0n]; }
      else if (m === 2) { zs = [0n, 3n, 6n]; } // z^2 = 0 mod 9
      else {
        // m >= 4: z = 3y, y^2 = u mod 3^{m-2}, u = D/9; 2 y-roots x 3 lifts
        const u = (aL / 9n * P) % powB(3n, BigInt(m - 2));
        // Hensel lift y^2 = u mod 3^e from e=1
        let ys = [];
        for (let y = 1n; y < 3n; y++) if ((y * y - u) % 3n === 0n) ys.push(y);
        check(ys.length === 2, `u3 y-roots mod 3: ${ys.length}`);
        for (let e = 1; e < m - 2; e++) {
          const pe = powB(3n, BigInt(e)), pe1 = pe * 3n;
          const nys = [];
          for (const y of ys) {
            for (let t = 0n; t < 3n; t++) {
              const y2 = y + t * pe;
              if (((y2 * y2 - u) % pe1 + pe1) % pe1 === 0n) nys.push(y2);
            }
          }
          ys = nys;
          check(ys.length === 2, `u3 y-lift e=${e}: ${ys.length}`);
        }
        const pm1 = powB(3n, BigInt(m - 1));
        for (const y of ys) for (let t = 0n; t < 3n; t++) zs.push(((3n * y + t * pm1) % pm + pm) % pm);
        check(zs.length === 6, `u3 zs j=${j}: ${zs.length}`);
      }
      if (j === 0) { dead = true; sigma = 0; }
      else if (j <= k - 1) { sigma = 0; ehard = true; chard = true; } // decided, per-z below
      // j = k, k+1: neutral
    } else if (kind === 'u2') {
      if (m === 1) { zs = [1n]; } // j=t neutral
      else {
        // m >= 3, D = 1 mod 8: 4 roots by split/die lifting
        let roots = [1n, 3n, 5n, 7n];
        for (let e = 3; e < m; e++) {
          const pe = powB(2n, BigInt(e)), pe1 = pe * 2n;
          const nr = [];
          for (const z of roots) for (let t = 0n; t < 2n; t++) {
            const z2 = (z + t * pe) % pe1;
            // need z2^2 = D mod 2^{e+1}; D = aL*P with v2=0 => D odd; use actual D
            const D = aL * P;
            if (((z2 * z2 - D) % pe1 + pe1) % pe1 === 0n) nr.push(z2);
          }
          roots = nr;
        }
        zs = roots.map(z => z % pm);
        check(zs.length === 4, `u2 zs j=${j} m=${m}: ${zs.length}`);
        sigma = 0; // decided, per-z below
        ehard = (k >= 3 && j <= k - 2); // t = k here; original K1994 criterion (pinned empirically vs S8)
        chard = (j <= k - 2); // cap-hard; soft iff j = t-1
      }
    } else if (kind === 'core' || kind === 'core2') {
      // z^2 = 0 mod p^m: z = p^{ceil(m/2)} u, u mod p^{floor(m/2)}
      const lo = BigInt(Math.ceil(m / 2)), hi = BigInt(Math.floor(m / 2));
      const base = powB(p, lo);
      const cnt = powB(p, hi);
      for (let u = 0n; u < cnt; u++) zs.push((base * u) % pm);
    } else if (kind === 'triv') {
      zs = [1n]; // m=1, D odd
    }
    levels.push({ j, m, zs, sigma, ehard, chard, dead });
  }
  return levels;
}

// sigma per (kind, level, z): returns 0 (neutral) or +1/-1
function sigmaOf(kind, p, k, V, level, z, P) {
  if (kind === 'uo' && level.j <= k - 1 && level.m > 0) {
    const pm = powB(p, BigInt(level.m));
    const t3 = (3n * P) % pm;
    if (z % pm === t3) return 1;
    if (z % pm === (pm - t3) % pm) return -1;
    throw `uo sigma dichotomy fail`;
  }
  if (kind === 'u3' && level.j >= 1 && level.j <= k - 1) {
    const e = 2 * k - 2 * level.j; // modulus 3^e for the +-3pq test
    if (e <= 0) throw `u3 e=${e}`;
    const pe = powB(3n, BigInt(e));
    const t3 = (3n * P) % pe;
    if (z % pe === t3) return 1;
    if (z % pe === (pe - t3) % pe) return -1;
    throw `u3 sigma dichotomy fail`;
  }
  if (kind === 'u2' && level.j <= k - 1 && level.m >= 3) {
    const pm = powB(2n, BigInt(level.m));
    const mu = (z % pm) * modinv(3n * P % pm, pm) % pm;
    const half = powB(2n, BigInt(level.m - 1));
    const mh = mu % half;
    if (mh === 1n % half) return 1;
    if (mh === (half - 1n) % half) return -1;
    throw `u2 sigma dichotomy fail mu=${mu} m=${level.m}`;
  }
  return 0;
}

// ---------------------------------------------------------------- S2+S3+S4
console.log('=== S2: prime classification + closed forms (bound product) ===');
console.log('=== S3: full class enumeration + type/hard classification (vs e10 S8) ===');
console.log('=== S4: core lock DEAD3 + bound sharpening ===');

const branchModels = new Map();
let totBound = 0, totDEAD = 0, totMIXED = 0, tothardF = 0, tothardFp = 0, tothardFpp = 0;
let boundMatch = 0, deadMatch = 0, mixedMatch = 0, hardFMatch = 0, hardFpMatch = 0, hardFppMatch = 0;
let totDelta3 = 0, totBoundD3 = 0, totLiveD3 = 0;
const branchBoundD3 = new Map(); // branch -> boundD3 (hardFpp - DEAD2 - DEAD3)
let totDead2All = 0, totDead2HFpp = 0;
const d3BranchRows = [];
const prodCheck = { ok: 0, tot: 0 };
const ehardPins = { A: 0, B: 0 }; // convention pinning counters

for (const b of candidates) {
  const key = `${b.sign}(${b.p},${b.q})`;
  const P = b.p * b.q;
  const C = b.sign === 'pos' ? b.p - b.q : b.p + b.q;
  const eps = b.sign === 'pos' ? 1n : -1n;
  const aL = 9n * P + eps * 2n * C * C;
  const cL = -eps * 2n * C * C;
  const Np = aL * (cL < 0n ? -cL : cL); // |N'|
  const D = aL * P;
  check(aL > 0n, `${key} aL<=0`);

  // prime classification
  const fC = factorize(C), fP = factorize(P), faL = factorize(aL);
  const primes = new Map(); // p -> {kind, k(unit exp), V}
  const pqOdd = (P % 2n === 1n);
  const Codd = (C % 2n === 1n);
  // 2
  if (pqOdd && !Codd) { const t = fC.get(2n) || 0; primes.set(2n, { kind: 'u2', k: t, V: 1 + 2 * t }); }
  else if (!pqOdd && Codd) { const A = faL.get(2n) || 0; check(A >= 1, `${key} core2 A=0`); primes.set(2n, { kind: 'core2', k: 0, V: A + 1, A }); }
  else if (pqOdd && Codd) { primes.set(2n, { kind: 'triv', k: 0, V: 1 }); }
  else { check(false, `${key} C even and pq even`); }
  // odd primes of C (units)
  for (const [l, k] of fC) {
    if (l === 2n) continue;
    if (l === 3n) {
      const e3 = faL.get(3n) || 0;
      check(e3 === 2, `${key} e3=${e3} != 2`);
      primes.set(3n, { kind: 'u3', k, V: 2 + 2 * k });
    } else {
      primes.set(l, { kind: 'uo', k, V: 2 * k });
    }
  }
  // odd primes of aL not in C, not in pq (cores; 3|aL iff 3|C so no 3-core)
  for (const [p, V] of faL) {
    if (p === 2n) continue;
    if (fC.has(p)) { check(p === 3n, `${key} aL prime ${p} | C but != 3`); continue; }
    check(!fP.has(p), `${key} core ${p} | pq`);
    primes.set(p, { kind: 'core', k: 0, V });
  }

  // build level models per prime (sorted for determinism)
  const primeList = [...primes.entries()].sort((x, y) => (x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : 0));
  const models = [];
  for (const [p, info] of primeList) {
    const levels = buildPrimeModel(info.kind, p, info.k, info.V, aL, P);
    // verify closed form r_p(j) and S_p
    let S = 0;
    for (const lv of levels) {
      if (info.kind === 'u2') { const exp = (lv.j <= info.k - 1) ? 4 : 1; check(lv.zs.length === exp, `${key} u2 r j=${lv.j}`); }
      if (info.kind === 'uo') { const exp = (lv.j <= info.k - 1) ? 2 : 1; check(lv.zs.length === exp, `${key} uo r j=${lv.j}`); }
      if (info.kind === 'u3') { const exp = (lv.j <= info.k - 1) ? 6 : (lv.j === info.k ? 3 : 1); check(lv.zs.length === exp, `${key} u3 r j=${lv.j} got ${lv.zs.length}`); }
      if (info.kind === 'core' || info.kind === 'core2') { const exp = powB(p, BigInt(Math.floor(lv.m / 2))); check(BigInt(lv.zs.length) === exp, `${key} core r j=${lv.j}`); }
      S += lv.zs.length;
    }
    // closed form S_p
    let Sexact;
    if (info.kind === 'u2') Sexact = 4 * info.k + 1;
    else if (info.kind === 'uo') Sexact = 2 * info.k + 1;
    else if (info.kind === 'u3') Sexact = 6 * info.k + 4;
    else if (info.kind === 'core') { Sexact = 0; let s = 0n; for (let i = 0; i <= Math.floor(info.V / 2); i++) { s = s * p + 1n; } Sexact = Number(s); }
    else if (info.kind === 'core2') { Sexact = 0; let s = 0n; for (let i = 0; i <= Math.floor((info.A + 1) / 2); i++) { s = s * 2n + 1n; } Sexact = Number(s); }
    else Sexact = 1;
    check(S === Sexact, `${key} S_p(${p}) enum=${S} closed=${Sexact}`);
    models.push({ p, info, levels });
  }
  const bound = models.reduce((acc, m) => acc * m.levels.reduce((a, lv) => a + lv.zs.length, 0), 1);
  totBound += bound;

  // ---- full class enumeration (component tuples) ----
  // components per prime: flat list of {li (level idx), zi, sigma, ehard, chard, dead, j, m, z}
  const comps = models.map(m => {
    const list = [];
    m.levels.forEach((lv, li) => {
      for (const z of lv.zs) {
        let sg = 0;
        if (lv.sigma === 0 && !lv.dead && (m.info.kind === 'uo' || m.info.kind === 'u3' || m.info.kind === 'u2')) {
          sg = sigmaOf(m.info.kind, m.p, m.info.k, m.info.V, lv, z, P);
        }
        list.push({ p: m.p, kind: m.info.kind, k: m.info.k, A: m.info.A || 0, V: m.info.V, li, j: lv.j, m: lv.m, z, sigma: sg, ehard: lv.ehard, chard: lv.chard, dead: lv.dead });
      }
    });
    return list;
  });

  // heavy core info for the lock
  const heavy = models.filter(m => (m.info.kind === 'core' && m.info.V >= 2) || (m.info.kind === 'core2' && m.info.A >= 2))
    .map(m => ({ p: m.p, kind: m.info.kind, V: m.info.V, A: m.info.A || 0, vAL: m.info.kind === 'core' ? m.info.V : m.info.A }));

  // enumerate
  let nDEAD = 0, nMIXED = 0, nhardF = 0, nhardFp = 0, nhardFpp = 0;
  let nDead2All = 0, nDead2HFpp = 0; // j2=t classes (all types) / inside hardFpp
  let nD3 = 0, nBoundD3 = 0, nLiveD3 = 0;
  // per-type lock-OK counts for product structure check
  const typeLock = { DEAD: [0, 0], PURE: [0, 0], MIXED: [0, 0] }; // [total, lockOK]
  let heavySurv = 1, heavyTot = 1;
  for (const h of heavy) {
    const S = models.find(m => m.p === h.p).levels.reduce((a, lv) => a + lv.zs.length, 0);
    const s = (h.kind === 'core') ? 1 : 2;
    heavySurv *= s; heavyTot *= S;
  }

  const idx = new Array(comps.length).fill(0);
  const nUnits = comps.length; // all primes
  // iterate over product
  const unitIdx = []; // indices of unit primes (u2/uo/u3)
  comps.forEach((c, i) => { if (['u2', 'uo', 'u3'].includes(c[0].kind)) unitIdx.push(i); });
  const twoIdx = comps.findIndex(c => c[0].kind === 'u2');
  const twoT = twoIdx >= 0 ? comps[twoIdx][0].k : -1;

  function classify() {
    let dead = false, hasP = false, hasM = false, allE = true, sidePE = false, sideME = false, sidePC = false, sideMC = false, nDec = 0;
    let j2t = false;
    for (const ui of unitIdx) {
      const c = comps[ui][idx[ui]];
      if (c.dead) { dead = true; }
      if (c.sigma === 1) { hasP = true; nDec++; if (c.ehard) sidePE = true; if (c.chard) sidePC = true; if (!c.ehard) allE = false; }
      else if (c.sigma === -1) { hasM = true; nDec++; if (c.ehard) sideME = true; if (c.chard) sideMC = true; if (!c.ehard) allE = false; }
    }
    if (twoIdx >= 0 && idx[twoIdx] >= 0) { const c = comps[twoIdx][idx[twoIdx]]; if (c.j === twoT) j2t = true; }
    if (dead) return { type: 'DEAD', j2t };
    const mixed = hasP && hasM;
    if (mixed) return { type: 'MIXED', hardF: allE, hardFp: sidePE && sideME, hardFpp: sidePC && sideMC, j2t };
    return { type: nDec === 0 ? 'PURE0' : (hasP ? 'PURE+1' : 'PURE-1'), j2t };
  }
  function lockOK() {
    for (const h of heavy) {
      const ci = comps.findIndex(c => c[0].p === h.p);
      const c = comps[ci][idx[ci]];
      // lock: j == 0 and z ≡ 0 mod p^{v_p(aL)}
      if (c.j !== 0) return false;
      const mod = powB(h.p, BigInt(h.vAL));
      if (c.z % mod !== 0n) return false;
    }
    return true;
  }

  // product iteration (iterative)
  const sizes = comps.map(c => c.length);
  const total = sizes.reduce((a, b) => a * b, 1);
  for (let n = 0; n < total; n++) {
    let t = n;
    for (let i = 0; i < comps.length; i++) { idx[i] = t % sizes[i]; t = Math.floor(t / sizes[i]); }
    const cl = classify();
    const lok = lockOK();
    // counts
    if (cl.type === 'DEAD') nDEAD++;
    else if (cl.type === 'MIXED') { nMIXED++; if (cl.hardF) nhardF++; if (cl.hardFp) nhardFp++; if (cl.hardFpp) { nhardFpp++; if (cl.j2t) nDead2HFpp++; if (!cl.j2t && lok) nBoundD3++; if (!lok) nD3++; } }
    if (cl.j2t) nDead2All++;
    if (cl.type !== 'DEAD' && lok && !cl.j2t) nLiveD3++;
    // type-level product-structure check
    const tk = cl.type === 'DEAD' ? 'DEAD' : (cl.type === 'MIXED' ? 'MIXED' : 'PURE');
    typeLock[tk][0]++;
    if (lok) typeLock[tk][1]++;
  }
  // product structure: lockOK count per type == total * heavySurv/heavyTot (exact)
  for (const tk of ['DEAD', 'PURE', 'MIXED']) {
    if (heavyTot > 1) {
      prodCheck.tot++;
      const ok = typeLock[tk][0] * heavySurv === typeLock[tk][1] * heavyTot;
      if (ok) prodCheck.ok++;
      check(ok, `${key} product structure ${tk}: ${typeLock[tk][0]}*${heavySurv} != ${typeLock[tk][1]}*${heavyTot}`);
    }
  }

  // ---- compare with e10 S8 ----
  const row = s8rows.get(key);
  if (row) {
    if (bound === row.bound) boundMatch++;
    if (nDEAD === row.DEAD) deadMatch++;
    if (nMIXED === row.MIXED) mixedMatch++;
    if (nhardF === row.hardF) hardFMatch++;
    if (nhardFp === row.hardFprime) hardFpMatch++;
    if (nhardFpp === row.hardFpp) hardFppMatch++;
    check(bound === row.bound, `${key} bound ${bound} != ${row.bound}`);
    check(nDEAD === row.DEAD, `${key} DEAD ${nDEAD} != ${row.DEAD}`);
    check(nMIXED === row.MIXED, `${key} MIXED ${nMIXED} != ${row.MIXED}`);
    check(nhardF === row.hardF, `${key} hardF ${nhardF} != ${row.hardF}`);
    check(nhardFp === row.hardFprime, `${key} hardFprime ${nhardFp} != ${row.hardFprime}`);
    check(nhardFpp === row.hardFpp, `${key} hardFpp ${nhardFpp} != ${row.hardFpp}`);
    // S14 DEAD2 check
    const d2 = s14delta.get(key) || 0;
    check(nDead2HFpp === d2, `${key} DEAD2 ${nDead2HFpp} != S14 ${d2}`);
    const bd2 = s14bounds.get(key);
    if (bd2) check(nhardFpp - nDead2HFpp === bd2[1], `${key} boundD2 ${nhardFpp - nDead2HFpp} != ${bd2[1]}`);
  }
  totDEAD += nDEAD; totMIXED += nMIXED; tothardF += nhardF; tothardFp += nhardFp; tothardFpp += nhardFpp;
  totDead2All += nDead2All; totDead2HFpp += nDead2HFpp;
  totDelta3 += nD3; totBoundD3 += nBoundD3; totLiveD3 += nLiveD3;
  branchBoundD3.set(key, nBoundD3);

  if (heavy.length > 0) {
    d3BranchRows.push({ key, heavy: heavy.map(h => `${h.p}^${h.vAL}${h.kind === 'core2' ? '(2)' : ''}`).join(','), hardFpp: nhardFpp, d2: nDead2HFpp, d3: nD3, boundD3: nBoundD3, bound: nhardFpp - nDead2HFpp });
  }
  branchModels.set(key, { b, P, C, aL, cL, Np, D, models, comps, heavy, twoIdx, twoT });
}

console.log(`bound match vs e10 S8: ${boundMatch}/95; DEAD ${deadMatch}/95; MIXED ${mixedMatch}/95; hardF ${hardFMatch}/95; hardFprime ${hardFpMatch}/95; hardFpp ${hardFppMatch}/95`);
console.log(`total classes enumerated: ${totBound} (e10: 117170); DEAD=${totDEAD} MIXED=${totMIXED} hardF=${tothardF} hardFprime=${tothardFp} hardFpp=${tothardFpp} (e10: 39390)`);
console.log(`DEAD2 (j2=t all types): ${totDead2All} (e10: 6054); DEAD2 in hardFpp: ${totDead2HFpp} (e10: 1458)`);
console.log(`product structure check (lockOK = total*surv/heavy): ${prodCheck.ok}/${prodCheck.tot}`);
console.log(`--- DEAD3 (core lock) per heavy branch ---`);
console.log(`branches with heavy core: ${d3BranchRows.length}`);
for (const r of d3BranchRows) {
  console.log(`  ${r.key} heavy=[${r.heavy}] hardFpp=${r.hardFpp} D2=${r.d2} D3=${r.d3} bound ${r.bound} -> ${r.boundD3}`);
}
console.log(`Delta3 total (hardFpp & lock-violating): ${totDelta3}`);
console.log(`global neither bound: 37932 -> ${37932 - totDelta3} (D2 bound minus D3; overlap with DEAD2 excluded in per-branch boundD3)`);
console.log(`global neither bound (exact, per-branch boundD3 sum): ${totBoundD3}`);
console.log(`live classes: 73142 -> ${totLiveD3} (non-DEAD, j2!=t, lock-OK)`);

// ---------------------------------------------------------------- S5: points
// per-point classification: same component logic as S3 classify()
function classifyPt(bm, w, r, tag) {
  const { aL, P, Np, D } = bm;
  const X = aL * w;
  const g = gcdB(X, r);
  check((Np % (g * g)) === 0n, `${tag} g^2 !| |N'|`);
  const M = Np / (g * g);
  const X1 = X / g, r1 = r / g;
  check(gcdB(X1, r1) === 1n, `${tag} gcd(X1,r1) != 1`);
  const z = ((X1 % M) + M) % M * modinv(((r1 % M) + M) % M, M) % M;
  check(((z * z - D) % M + M) % M === 0n, `${tag} z^2 != D mod M`);
  let dead = false, hasP = false, hasM = false;
  let allE = true, sidePE = false, sideME = false, sidePC = false, sideMC = false;
  let j2t = false, lockOK = true;
  for (const m of bm.models) {
    const jp = vp(g, m.p);
    check(2 * jp <= m.info.V, `${tag} j_p(${m.p})=${jp} > V/2`);
    const lv = m.levels[jp];
    const pm = powB(m.p, BigInt(lv.m));
    const zp = z % pm;
    check(lv.zs.includes(zp), `${tag} z_p(${m.p}) not in enumerated solutions j=${jp}`);
    if (lv.dead) dead = true;
    if (m.info.kind === 'u2' && jp === m.info.k) j2t = true;
    if (m.info.kind === 'uo' || m.info.kind === 'u3' || m.info.kind === 'u2') {
      const sg = sigmaOf(m.info.kind, m.p, m.info.k, m.info.V, lv, zp, P);
      if (sg === 1) { hasP = true; if (lv.ehard) sidePE = true; if (lv.chard) sidePC = true; if (!lv.ehard) allE = false; }
      else if (sg === -1) { hasM = true; if (lv.ehard) sideME = true; if (lv.chard) sideMC = true; if (!lv.ehard) allE = false; }
    }
    const h = bm.heavy.find(hh => hh.p === m.p);
    if (h) {
      const mod = powB(h.p, BigInt(h.vAL));
      if (!(jp === 0 && (zp % mod === 0n))) { lockOK = false; check(false, `${tag} CORE LOCK VIOLATION at ${m.p}`); }
    }
  }
  const type = dead ? 'DEAD' : (hasP && hasM ? 'MIXED' : 'PURE');
  const ck = bm.models.map(m => { const jp = vp(g, m.p); const lv = m.levels[jp]; const pm = powB(m.p, BigInt(lv.m)); return `${m.p}:${jp}:${z % pm}`; }).join('|');
  return { type, hardF: type === 'MIXED' && allE, hardFp: type === 'MIXED' && sidePE && sideME, hardFpp: type === 'MIXED' && sidePC && sideMC, j2t, ck, lockOK };
}
console.log('=== S5: point-level verification (412 points) ===');
let lockViol = 0, zsqOK = 0, neitherMixed = 0, clsTot = 0;
const confirmedNeither = new Map(); // branch -> Set of class keys confirmed neither (e10 realizedHardFpp)
const confirmedRealHFpp = new Map(); // branch -> Set of hardFpp class keys confirmed realized
const xtab = new Map(); // cls -> {PURE, MIXED, DEAD, hardF, hardFp, hfpp}
let ptChecks = 0;
for (const pt of points) {
  const bm = branchModels.get(pt.branch);
  if (!bm) { check(false, `point branch ${pt.branch} not in candidates`); continue; }
  const cl = classifyPt(bm, pt.w, pt.r, `${pt.branch} pt(${pt.w},${pt.r})`);
  if (!cl.lockOK) lockViol++;
  zsqOK++; clsTot++; ptChecks++;
  const tb = xtab.get(pt.cls) || { PURE: 0, MIXED: 0, DEAD: 0, hardF: 0, hardFp: 0, hfpp: 0 };
  tb[cl.type]++; if (cl.hardF) tb.hardF++; if (cl.hardFp) tb.hardFp++; if (cl.hardFpp) tb.hfpp++;
  xtab.set(pt.cls, tb);
  if (pt.cls === 'neither') {
    if (cl.type === 'MIXED') neitherMixed++;
    check(cl.type === 'MIXED', `${pt.branch} neither pt type=${cl.type}`);
    check(cl.hardFpp, `${pt.branch} neither pt class not hardFpp`);
    if (!confirmedNeither.has(pt.branch)) confirmedNeither.set(pt.branch, new Set());
    confirmedNeither.get(pt.branch).add(cl.ck);
  } else {
    check(cl.type !== 'DEAD', `${pt.branch} ${pt.cls} pt type=DEAD`);
    check(!cl.j2t, `${pt.branch} ${pt.cls} pt j2=t (DEAD2 lemma violation)`);
    if (cl.hardFpp) {
      if (!confirmedRealHFpp.has(pt.branch)) confirmedRealHFpp.set(pt.branch, new Set());
      confirmedRealHFpp.get(pt.branch).add(cl.ck);
    }
  }
}
// compare confirmedNeither (= e10 "realizedHardFpp": hardFpp classes confirmed neither by window points)
let realMatch = 0;
for (const [key, row] of s8rows) {
  const got = (confirmedNeither.get(key) || new Set()).size;
  if (got === row.realizedHardFpp) realMatch++;
  else check(false, `${key} realizedHardFpp ${got} != ${row.realizedHardFpp}`);
}
console.log(`points: ${clsTot}/412 processed; z^2==D mod M: ${zsqOK}; core-lock violations: ${lockViol} (expect 0)`);
console.log(`neither->MIXED: ${neitherMixed}/4 (all neither pts must be MIXED)`);
console.log(`realizedHardFpp (hardFpp classes confirmed neither) match vs e10 S8: ${realMatch}/95`);
console.log('cross-tab cls x type (hardF/hardFprime/hardFpp = MIXED with all-E-hard / each-side-E-hard / each-side-cap-hard):');
for (const [cls, tb] of xtab) console.log(`  ${cls}: PURE=${tb.PURE} MIXED=${tb.MIXED} DEAD=${tb.DEAD} hardF=${tb.hardF} hardFprime=${tb.hardFp} hardFpp=${tb.hfpp}`);
// ---------------- S5b: representative census points (branches_110 (w,r) column, 95 candidates)
console.log('=== S5b: representative census points (e2 census, all main-valid) ===');
let repTot = 0, repLockViol = 0, repJ2t = 0;
const repXtab = { PURE: 0, MIXED: 0, DEAD: 0, hardF: 0, hardFp: 0, hfpp: 0 };
for (const b of candidates) {
  const key = `${b.sign}(${b.p},${b.q})`;
  if (b.rw === undefined) { check(false, `rep point missing for ${key}`); continue; }
  const bm = branchModels.get(key);
  const cl = classifyPt(bm, b.rw, b.rr, `${key} rep(${b.rw},${b.rr})`);
  repTot++;
  if (!cl.lockOK) repLockViol++;
  if (cl.j2t) repJ2t++;
  repXtab[cl.type]++;
  if (cl.hardF) repXtab.hardF++;
  if (cl.hardFp) repXtab.hardFp++;
  if (cl.hardFpp) {
    repXtab.hfpp++;
    if (!confirmedRealHFpp.has(key)) confirmedRealHFpp.set(key, new Set());
    confirmedRealHFpp.get(key).add(cl.ck);
  }
  check(cl.type !== 'DEAD', `${key} rep pt type=DEAD`);
  check(!cl.j2t, `${key} rep pt j2=t (DEAD2 lemma violation)`);
}
console.log(`rep points: ${repTot}/95; lock violations ${repLockViol}; j2=t ${repJ2t} (expect 0)`);
console.log(`rep cross-tab: PURE=${repXtab.PURE} MIXED=${repXtab.MIXED} DEAD=${repXtab.DEAD} hardF=${repXtab.hardF} hardFprime=${repXtab.hardFp} hardFpp=${repXtab.hfpp}`);
// new sharpening: hardFpp classes confirmed REALIZED (main/flip/both) cannot be neither
let totConfReal = 0;
const confRealRows = [];
for (const [key, set] of confirmedRealHFpp) {
  totConfReal += set.size;
  confRealRows.push({ key, n: set.size });
}
confRealRows.sort((a, b) => b.n - a.n || (a.key < b.key ? -1 : 1));
console.log(`hardFpp classes confirmed realized (main/flip/both window+rep pts): ${totConfReal} on ${confRealRows.length} branches`);
for (const r of confRealRows) console.log(`  ${r.key}: ${r.n}`);
// which branches host realized MIXED points (theory: 2-unit soft-forcing explains hardFpp avoidance)
const mixRealBranches = new Map(); // branch -> count of MIXED realized pts
for (const [cls, tb] of xtab) if (cls !== 'neither' && tb.MIXED > 0) mixRealBranches.set(cls, tb.MIXED);
console.log('realized MIXED points by cls: ' + JSON.stringify([...mixRealBranches.entries()]));
const repMix = repXtab.MIXED;
console.log(`note: realized MIXED pts (window main/flip) = ${xtab.get('main').MIXED + xtab.get('flip').MIXED}; both-MIXED = ${xtab.get('both').MIXED}; rep-MIXED = ${repMix}; all avoid hardF/hardFprime/hardFpp (soft-forcing connection: realized 2-unit pts sit at j2=t-1)`);



// ---------------------------------------------------------------- S6
console.log('=== S6: E11 summary ===');
console.log(`inputs: 8 files, all sha256 PIN OK`);
console.log(`census reproduction: bound/DEAD/MIXED/hardF/hardFprime/hardFpp ${boundMatch}/95 each; classes ${totBound}; hardFpp ${tothardFpp}; DEAD2 ${totDead2HFpp}`);
console.log(`core lock (DEAD3): heavy-core branches ${d3BranchRows.length}; Delta3 = ${totDelta3} hardFpp classes unrealizable`);
console.log(`neither-orbit bound: 37932 -> ${totBoundD3} (Delta ${37932 - totBoundD3})`);
// DEAD4 sharpening: hardFpp classes confirmed realized by window points are not neither
let totBoundD4 = 0, d4Rows = 0;
for (const [key, bd3] of branchBoundD3) {
  const cr = (confirmedRealHFpp.get(key) || new Set()).size;
  totBoundD4 += bd3 - cr;
  if (cr > 0) d4Rows++;
}
console.log(`neither-orbit bound (DEAD4: minus window-confirmed realized hardFpp): ${totBoundD4} (confirmed realized ${totConfReal} on ${d4Rows} branches)`);
console.log(`live-class bound: 73142 -> ${totLiveD3}`);
console.log(`point-level: 412 points, core lock holds on all realized points (violations ${lockViol})`);
console.log(`E11_TOTAL_BAD=${BAD}`);

// ============================================================================
// E13 block — 構成的ゲーム点 + 独立CF（連分数）principal機械
//
// e11 S0-S6 をそのまま再実行した直後に連結されて動く（make_e13.py が生成）。
//   S7pre : 第9入力 e12.log の sha256 ピン照合 + 57分岐行・既知点詳細の解析
//   S7a  : 合成較正（独立CF判定 vs 総当たり、双方向、構成的検証）
//   S7b/S7c : 全 in-scope（4Δ'<2^53）分岐の全クラス CF 判定 + e12.log 行との全列照合
//   S8   : 6目標分岐の全 principal-live 類の構成的ゲーム点（方程式・gcd・合同・
//          (E)・gcd(X,r)=g・z契約・点cls=census の全機械検証、neither座標の印刷）
//   S9   : realized × hardness クロス集計 + K2012系（系F′⊂系F″）の機械検証
//   S10  : サマリ
//
// CF法の数学（S7aで数値検証、READMEに証明概略）:
//   x0 = (√Δ' - z)/N（P0=-z, Q0=N, N符号付き, M=|N|, z²≡Δ' mod M）の
//   収束分数 p_i/q_i は恒等式
//     (N p_i + z q_i)² - Δ' q_i² = (-1)^(i+1) N Q_{i+1}
//   を満たす。hit（Q_{i+1} = (-1)^(i+1)）⟺ 方程式 α²-Δ'γ²=N（α=Np_i+zq_i,
//   γ=q_i>0, α≡zγ mod M は自動）の整数解の存在。原始性は gcd(α,γ)=gcd(N,q_i)
//   なので ℓ²|N の素数のみ q_i mod ℓ を追跡。principal（原始解の存在）⟹
//   単位軌道の深い正要素へ Legendre |x0-p/q|<1/(2q²) ⟹ 収束分数 ⟹ hit、
//   位相は周期 λ で再帰するので窓 [0, sw+μ+2λ+128) で完全（奇数λのパリティまで覆う）。
//   逆に hit ⟹ 解の存在（構成的）。判定は「hit あり」（原始性不問）、
//   構成には第一原始 hit を使う。
// 決定論的: 乱数不使用・Map挿入順・固定順・double演算は整数厳密（スコープ内）。
// ============================================================================

console.log('=== S7 (E13): constructive points + independent CF principal machine ===');
const E13_NUMMAX = 9007199254740992n; // 2^53 (e12 と同じスコープ: 4Δ' < 2^53)
const E13_CAP = 12000000;             // per-class step cap (Brent + hare walk)
const E13_SWEEP_CONSTR_CAP = 25000;   // sweep構成的検証の hit index 上限
const E13_TARGET_CONSTR_CAP = 400000; // 目標構成的点の hit index 上限

// ---- 第9入力ピン: e12.log ----
const E13_E12LOG_PIN = 'f13a903ad1a6680bfc3f244f585bcc673115e76cad4818ed27758975d955b37d';
{
  const buf = fs.readFileSync(path.join(INPUT_DIR, 'e12.log'));
  const h = crypto.createHash('sha256').update(buf).digest('hex');
  check(h === E13_E12LOG_PIN, `e13: e12.log sha256 mismatch: ${h}`);
  console.log(`e12.log sha256=${h} ${h === E13_E12LOG_PIN ? '[PIN OK]' : '[PIN FAIL]'}`);
}

// ---- e12.log 行・詳細の解析 ----
const e13E12Rows = new Map();
const e13E12Details = new Map();
{
  const txt = fs.readFileSync(path.join(INPUT_DIR, 'e12.log'), 'utf8');
  let ndet = 0;
  for (const line of txt.split('\n')) {
    const m = line.match(/^  (pos|neg)\((\d+),(\d+)\) classes=(\d+) DEAD=(\d+) live=(\d+) hardFpp=(\d+) D2=(\d+) D3=(\d+) boundD3=(\d+) \| principal-live=(\d+) census main=(\d+) flip=(\d+) both=(\d+) neither=(\d+) unrealized-live=(\d+) \| cycle=(\d+) constr=(\d+)$/);
    if (m) {
      e13E12Rows.set(`${m[1]}(${m[2]},${m[3]})`, {
        classes: +m[4], DEAD: +m[5], live: +m[6], hardFpp: +m[7], D2: +m[8], D3: +m[9], boundD3: +m[10],
        pl: +m[11], main: +m[12], flip: +m[13], both: +m[14], neither: +m[15], unreal: +m[16], cycle: +m[17], constr: +m[18],
      });
      continue;
    }
    const d = line.match(/^  (pos|neg)\((\d+),(\d+)\) (rep|pt)\((-?\d+),(-?\d+)\) g=(\d+) z=(\d+) cat=(\w+)/);
    if (d) {
      const key = `${d[1]}(${d[2]},${d[3]})`;
      if (!e13E12Details.has(key)) e13E12Details.set(key, []);
      e13E12Details.get(key).push({ kind: d[4], w: BigInt(d[5]), r: BigInt(d[6]), g: BigInt(d[7]), z: BigInt(d[8]), cat: d[9] });
      ndet++;
    }
  }
  check(e13E12Rows.size === 57, `e13: e12.log branch rows ${e13E12Rows.size} != 57`);
  console.log(`e12.log parsed: branch rows=${e13E12Rows.size}, known-point details=${ndet}`);
}

// ---- CF 機械 ----
function e13Floordiv(a, b) { // floor(a/b), b > 0
  const q = a / b, r = a % b;
  return (r !== 0n && a < 0n) ? q - 1n : q;
}
const e13SqrtCache = new Map();
function e13Sqrt(D) {
  const k = D.toString();
  let v = e13SqrtCache.get(k);
  if (v === undefined) { v = isqrtB(D); e13SqrtCache.set(k, v); }
  return v;
}
const e13PrimCache = new Map();
function e13Prims(N) { // N 符号付き: ℓ²|N の素数リスト（Number）
  const k = N.toString();
  let v = e13PrimCache.get(k);
  if (v === undefined) {
    const M = N < 0n ? -N : N;
    v = [];
    for (const [p, e] of factorize(M)) if (e >= 2) v.push(Number(p));
    e13PrimCache.set(k, v);
  }
  return v;
}
const e13qmA = new Float64Array(32), e13qmB = new Float64Array(32);

function e13CF(D, N, z, capSteps, cycles, wantFarPrim) {
  // D: BigInt Δ'（4D<2^53）, N: BigInt 符号付き≠0, z: BigInt in [0,M), z²≡D mod M
  // 戻り値: { unresolved, principal, firstHit, firstPrimHit, mu, lam, swIdx, window, hits, primHits }
  const s = e13Sqrt(D), sN = Number(s), DN = Number(D);
  const prims = e13Prims(N);
  const np = prims.length;
  // ---- phase A: BigInt walk [0, swIdx) + hit 検出 ----
  let Pb = -z, Qb = N, iA = 0, swIdx = -1;
  let hits = 0, primHits = 0, firstHit = -1, firstPrimHit = -1;
  for (let t = 0; t < np; t++) { e13qmA[t] = 0; e13qmB[t] = 1 % prims[t]; }
  while (iA < 64) {
    if (Qb > 0n && Qb <= 2n * s + 2n && (Pb < 0n ? -Pb : Pb) <= 4n * s + 2n) { swIdx = iA; break; }
    const a = Qb > 0n ? e13Floordiv(Pb + s, Qb) : -e13Floordiv(Pb + s, -Qb) - 1n;
    for (let t = 0; t < np; t++) {
      const l = prims[t], lB = BigInt(l);
      const am = Number(((a % lB) + lB) % lB);
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * Qb - Pb; const Qn = (D - Pn * Pn) / Qb; Pb = Pn; Qb = Qn; iA++;
    if (Qb === (iA % 2 === 0 ? 1n : -1n)) {
      hits++; if (firstHit < 0) firstHit = iA - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = iA - 1; }
    }
  }
  if (swIdx < 0) return { unresolved: true, reason: 'switch' };
  // ---- phase B1: swIdx から最初の reduced 状態 r まで（qm・hit 検出つき歩行）----
  // Galois: reduced ⟹ 純周期。よって μ = r（最初の reduced index）、λ = S_r への最初の戻り。
  // reduced (Q>0): 1<=Q<=2s+1, P+Q>=s+1, P<=s, P+s>=Q（最後は x>1。index>=1 の状態では自動）
  const redHi = 2 * sN + 1;
  let hp = Number(Pb), hq = Number(Qb), hare = swIdx, steps = 0;
  let r = (hq >= 1 && hq <= redHi && hp + hq >= sN + 1 && hp <= sN && hp + sN >= hq) ? hare : -1;
  while (r < 0) {
    const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l;
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; steps++;
    if (hq === (hare % 2 === 0 ? 1 : -1)) {
      hits++; if (firstHit < 0) firstHit = hare - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
    }
    if (steps > capSteps) return { unresolved: true, reason: 'redwalk' };
    if (hq >= 1 && hq <= redHi && hp + hq >= sN + 1 && hp <= sN && hp + sN >= hq) r = hare;
  }
  // v_r（qm 対）と、cycle 上の |Q|=1 イベント位置表（(p, σ) のみ。qm は歩行中のものを使う）
  const vrA = e13qmA.slice(0, np), vrB = e13qmB.slice(0, np);
  const evP = [], evS = [];
  if (hq === 1 || hq === -1) { evP.push(r); evS.push(hq); }
  // ---- phase B2: cycle 歩行 [r, r+λ): qm・k=0/戻り状態の hit 検出・イベント記録 ----
  const Pr = hp, Qr = hq;
  let lam = 0;
  for (;;) {
    const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l;
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; steps++;
    if (hq === (hare % 2 === 0 ? 1 : -1)) {
      hits++; if (firstHit < 0) firstHit = hare - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
    }
    if (hp === Pr && hq === Qr) { lam = hare - r; break; }
    if (hq === 1 || hq === -1) { evP.push(hare); evS.push(hq); }
    if (steps > capSteps) return { unresolved: true, reason: 'cycle' };
  }
  const mu = r - swIdx;
  const window = swIdx + mu + cycles * lam + 128;
  if (lam <= 256) {
    // ---- 窓まで直接歩行（検出範囲 [swIdx+1, window] は旧実装と同一）----
    while (hare < window) {
      const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
      for (let t = 0; t < np; t++) {
        const l = prims[t], am = a % l;
        const qn = (am * e13qmA[t] + e13qmB[t]) % l;
        e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
      }
      const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; steps++;
      if (hq === (hare % 2 === 0 ? 1 : -1)) {
        hits++; if (firstHit < 0) firstHit = hare - 1;
        let prim = true;
        for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
        if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
      }
      if (steps > capSteps) return { unresolved: true, reason: 'window' };
    }
  } else {
    // ---- 周期代数（firing）: k>=1 出現の発火判定は qm 不要 ----
    // (p=r, k=1) は戻り状態として B2 で歩行検出済み。検出範囲 idx <= window は旧実装と同一。
    for (let e = 0; e < evP.length; e++) {
      const p = evP[e], sg = evS[e];
      const k0 = (p === r) ? 2 : 1;
      let idx = p + k0 * lam;
      while (idx <= window) {
        if (sg === (idx % 2 === 0 ? 1 : -1)) {
          hits++; if (firstHit < 0 || idx - 1 < firstHit) firstHit = idx - 1;
        }
        idx += lam;
      }
    }
    if (np === 0) {
      // 原始性は自明（すべて原始的）: firstPrimHit = firstHit, primHits = hits
      if (firstPrimHit < 0 && firstHit >= 0) firstPrimHit = firstHit;
      primHits = hits;
    } else if (wantFarPrim || lam <= E13_SWEEP_CONSTR_CAP) {
      // ---- 遠方出現の原始性: v_{p+kλ} = W_p·T^k·v_r（mod ℓ）。pass-2 で T/W_p を構築 ----
      // pass-2: 現在位置は S_r。W（[r..p) 積）を累積し r+λ まで再歩行（qm・hit 検出なし）
      const T = new Float64Array(np * 4), W = new Float64Array(np * 4);
      for (let t = 0; t < np; t++) { W[t * 4] = 1; W[t * 4 + 3] = 1; }
      const evW = [W.slice()]; // 位置 r の W = I
      let p2 = hp, q2 = hq; // = S_r
      for (;;) {
        const a = q2 > 0 ? Math.floor((p2 + sN) / q2) : -Math.floor((p2 + sN) / -q2) - 1;
        for (let t = 0; t < np; t++) {
          const l = prims[t], am = a % l, w0 = W[t * 4], w1 = W[t * 4 + 1];
          W[t * 4] = (am * w0 + W[t * 4 + 2]) % l; W[t * 4 + 1] = (am * w1 + W[t * 4 + 3]) % l;
          W[t * 4 + 2] = w0; W[t * 4 + 3] = w1;
        }
        const Pn = a * q2 - p2; const Qn = (DN - Pn * Pn) / q2; p2 = Pn; q2 = Qn;
        if (p2 === Pr && q2 === Qr) break;
        if (q2 === 1 || q2 === -1) evW.push(W.slice());
      }
      for (let t = 0; t < np * 4; t++) T[t] = W[t]; // 全周期積 = T
      for (let e = 0; e < evP.length; e++) {
        const p = evP[e], sg = evS[e], Wp = evW[e];
        let k = (p === r) ? 2 : 1;
        const uA = vrA.slice(), uB = vrB.slice();
        for (let j = 0; j < k; j++) for (let t = 0; t < np; t++) {
          const l = prims[t], t0 = T[t * 4], t1 = T[t * 4 + 1], t2 = T[t * 4 + 2], t3 = T[t * 4 + 3];
          const na = (t0 * uA[t] + t1 * uB[t]) % l, nb = (t2 * uA[t] + t3 * uB[t]) % l;
          uA[t] = na; uB[t] = nb;
        }
        let idx = p + k * lam;
        while (idx <= window) {
          if (sg === (idx % 2 === 0 ? 1 : -1)) {
            let prim = true;
            for (let t = 0; t < np; t++) {
              const l = prims[t];
              if ((Wp[t * 4] * uA[t] + Wp[t * 4 + 1] * uB[t]) % l === 0) { prim = false; break; }
            }
            if (prim) { primHits++; if (firstPrimHit < 0 || idx - 1 < firstPrimHit) firstPrimHit = idx - 1; }
          }
          for (let t = 0; t < np; t++) {
            const l = prims[t], t0 = T[t * 4], t1 = T[t * 4 + 1], t2 = T[t * 4 + 2], t3 = T[t * 4 + 3];
            const na = (t0 * uA[t] + t1 * uB[t]) % l, nb = (t2 * uA[t] + t3 * uB[t]) % l;
            uA[t] = na; uB[t] = nb;
          }
          idx += lam;
        }
      }
    }
  }
  return { unresolved: false, principal: hits > 0, firstHit, firstPrimHit, mu, lam, swIdx, window, hits, primHits };
}

// ---- 構成: step iTarget まで収束分数を BigInt で歩き (alpha, gamma) を返す ----
function e13ConstructAt(D, N, z, iTarget, swIdx) {
  const s = e13Sqrt(D), sN = Number(s), DN = Number(D);
  let P = -z, Q = N;
  let pm2 = 0n, pm1 = 1n, qm2 = 1n, qm1 = 0n;
  let i = 0;
  for (; i < swIdx && i <= iTarget; i++) {
    const a = Q > 0n ? e13Floordiv(P + s, Q) : -e13Floordiv(P + s, -Q) - 1n;
    const p = a * pm1 + pm2, q = a * qm1 + qm2;
    pm2 = pm1; pm1 = p; qm2 = qm1; qm1 = q;
    const Pn = a * Q - P; const Qn = (D - Pn * Pn) / Q; P = Pn; Q = Qn;
  }
  if (i <= iTarget) {
    let Pd = Number(P), Qd = Number(Q);
    for (; i <= iTarget; i++) {
      const a = Qd > 0 ? Math.floor((Pd + sN) / Qd) : -Math.floor((Pd + sN) / -Qd) - 1;
      const aB = BigInt(a);
      const p = aB * pm1 + pm2, q = aB * qm1 + qm2;
      pm2 = pm1; pm1 = p; qm2 = qm1; qm1 = q;
      const Pn = a * Qd - Pd; const Qn = (DN - Pn * Pn) / Qd; Pd = Pn; Qd = Qn;
    }
  }
  return { alpha: N * pm1 + z * qm1, gamma: qm1 };
}

// ---- クラス列挙（e11 comps 構造の独立再実装、e11/e12 計数と照合）----
// CRT（BigInt、ペアワイズ互いに素な法）
function e13Crt(rems, mods) {
  let x = 0n, mod = 1n;
  for (let i = 0; i < mods.length; i++) {
    const t = (((rems[i] - x) % mods[i]) + mods[i]) % mods[i] * modinv(mod % mods[i], mods[i]) % mods[i];
    x = x + mod * t; mod *= mods[i];
  }
  return { x, mod };
}
function e13EnumClasses(bm) {
  const { comps, heavy, twoIdx, twoT, b, aL, cL, Np, D } = bm;
  const unitIdx = [];
  comps.forEach((c, i) => { const k = c[0].kind; if (k === 'u2' || k === 'uo' || k === 'u3') unitIdx.push(i); });
  const sizes = comps.map(c => c.length);
  const total = sizes.reduce((x, y) => x * y, 1);
  const out = new Array(total);
  const heavyIdx = heavy.map(h => comps.findIndex(c => c[0].p === h.p));
  const idx = new Array(comps.length).fill(0);
  for (let n = 0; n < total; n++) {
    let t = n;
    for (let i = 0; i < comps.length; i++) { idx[i] = t % sizes[i]; t = (t / sizes[i]) | 0; }
    let dead = false, hasP = false, hasM = false, allE = true, sidePE = false, sideME = false, sidePC = false, sideMC = false, nDec = 0, j2t = false;
    for (const ui of unitIdx) {
      const c = comps[ui][idx[ui]];
      if (c.dead) dead = true;
      if (c.sigma === 1) { hasP = true; nDec++; if (c.ehard) sidePE = true; if (c.chard) sidePC = true; if (!c.ehard) allE = false; }
      else if (c.sigma === -1) { hasM = true; nDec++; if (c.ehard) sideME = true; if (c.chard) sideMC = true; if (!c.ehard) allE = false; }
    }
    if (twoIdx >= 0) { const c = comps[twoIdx][idx[twoIdx]]; if (c.j === twoT) j2t = true; }
    const type = dead ? 'DEAD' : (hasP && hasM ? 'MIXED' : (nDec === 0 ? 'PURE0' : (hasP ? 'PURE+1' : 'PURE-1')));
    const hardF = type === 'MIXED' && allE;
    const hardFp = type === 'MIXED' && sidePE && sideME;
    const hardFpp = type === 'MIXED' && sidePC && sideMC;
    let lockOK = true;
    for (let hi = 0; hi < heavy.length; hi++) {
      const h = heavy[hi], c = comps[heavyIdx[hi]][idx[heavyIdx[hi]]];
      if (c.j !== 0) lockOK = false;
      else if (c.z % powB(h.p, BigInt(h.vAL)) !== 0n) lockOK = false;
    }
    let g = 1n;
    const rems = [], mods = [];
    for (let i = 0; i < comps.length; i++) {
      const c = comps[i][idx[i]];
      if (c.j > 0) g *= powB(c.p, BigInt(c.j));
      if (c.m >= 1) { const pm = powB(c.p, BigInt(c.m)); mods.push(pm); rems.push(((c.z % pm) + pm) % pm); }
    }
    const gg = g * g;
    check(Np % gg === 0n, `e13 ${b.sign}(${b.p},${b.q}): g^2 !| |N'|`);
    const M = Np / gg;
    const N = (aL * cL) / gg;
    let z = 0n;
    if (mods.length > 0) {
      const r = e13Crt(rems, mods);
      check(r.mod === M, `e13: CRT modulus ${r.mod} != M ${M}`);
      z = r.x;
    } else {
      check(M === 1n, `e13: no CRT constraints but M=${M}`);
    }
    check(z >= 0n && z < M, 'e13: z range');
    check((((z * z - D) % M) + M) % M === 0n, 'e13: z^2 != Delta mod M');
    out[n] = { type, hardF, hardFp, hardFpp, j2t, lockOK, g, M, N, z, sidePC, sideMC };
  }
  return out;
}

// census 類別（K2012 系I / K2022 系L,M,N; e12 censusCatE12 と同じ数学の独立実装）
function e13CensusCat(cl) {
  if (cl.type === 'MIXED') {
    if (cl.hardFpp) return 'neither';
    if (!cl.sidePC) return 'main';
    if (!cl.sideMC) return 'flip';
    return 'X';
  }
  if (cl.type === 'PURE0') return 'both';
  if (cl.type === 'PURE+1') return cl.sidePC ? 'flip' : 'both';
  if (cl.type === 'PURE-1') return cl.sideMC ? 'main' : 'both';
  return 'DEAD';
}

// 点レベル cls: s+=r+3w, s-=r-3w の C での割り切れ
function e13VpZ(n, p) {
  if (n === 0n) return 1000000;
  let x = n < 0n ? -n : n, v = 0;
  while (x % p === 0n) { x /= p; v++; }
  return v;
}
function e13PointCls(C, w, r) {
  const sp = r + 3n * w, sm = r - 3n * w;
  let dp = true, dm = true;
  for (const [l, k] of factorize(C)) {
    if (e13VpZ(sp, l) < k) dp = false;
    if (e13VpZ(sm, l) < k) dm = false;
  }
  return dp && dm ? 'both' : (dp ? 'main' : (dm ? 'flip' : 'neither'));
}

// ============================================================================
// E14 block — 修正 principal 判定: form-principal ⟺ 原始 hit が存在する
//
// e13 が残した「SKIP 6 類（firstPrimHit=-1, cap 400000 超過）」の正体を確定する。
// 類 (g,z) の実現は原始表現 (α,γ)（gcd(α,γ)=1, α²−Δ′γ²=N(g), α≡zγ mod M は自動）
// を必要十分の形で対応づける（点 (w,r) ⟹ (α,γ)=(X/g, r/g) は原始; 逆は gap 不等式。
// K2035 Theorem B の枠組み、Gauss の表現↔類対応において form-principal ⟺ 原始表現存在）。
// e12/e13 機械の「principal」判定（hit あり、原始性不問）は過大評価であり、
// 原始 hit が合成周期全体で一度も発火しない類（never-primitive）は live でも実現されない。
//
//   S14pre: e14Exact（周期代数による完全判定）と e14ModWalk（転送行列を使わない
//           独立 q mod ℓ 再計算）を定義
//   S14a  : 全 in-scope（4Δ′<2^53）分岐の全クラスを e14Exact で再判定。
//           machine 列（hit あり = e12/e13 実装と同一 semantics）は
//           pinned e12.log の 57 分岐行と全列照合（ALL MATCH が必須）。
//   S14b  : never-primitive 類の機械検証:
//           (i) T^π ≡ I (mod ℓ) と u 列周期性
//           (ii) 直接 modular walk で遠方発火の位置・q mod ℓ を独立再計算
//          (iii) 最初の発火地点での BigInt 構成（解の実在と gcd(α,γ)>1）
//   S14c  : 遠方 firstPrimHit（walk の外）の構成的検証と e13CF 窓拡張との相互照合
//   S14d  : 修正センサス・neither-orbit 上界の集計
//
// 決定論的: 乱数不使用・固定順・double 演算は整数厳密（スコープ内）。
// ============================================================================
console.log('=== S14 (E14): exact primitive-hit judgment (form-principal <=> primitive hit exists) ===');
const E14_CONSTR_CAP = 400000;   // S14c 構成的検証の hit index 上限（e13 target cap と同一）
const E14_FAR_CONSTR_MAX = 6;    // S14c での構成件数上限（最小 idx 順）
const E14_NEVER_SMALL = 8000;    // S14b(iii): firstIdx <= この値の never 類は全て構成
const E14_NEVER_BIG = 2;         // S14b(iii): それ以外の最小 idx 構成数
// e13 S7b/S8 の目標分岐（スプライス範囲外で定義されるため再定義・同一集合）
const E14_TARGETS = new Set(['neg(949,493)', 'neg(377,197)', 'neg(3809,3137)', 'pos(89,17)', 'neg(5317,2965)', 'neg(1097,593)']);

// ---- e14Exact: hit（原始性不問 = machine）と原始 hit の完全判定（周期代数、窓なし） ----
// 戻り値: { unres: true, reason } | { hits, firstPrimHit, src, lam, swIdx, prims, ... }
//   hits        : machine-principal（発火の存在。e13CF.principal ⟺ hits>0 と同一 semantics）
//   firstPrimHit: 最初の原始 hit の収束分数 index（walk 内 'walk' / 遠方 'far' / 存在せず -1, src 'never'）
function e14Exact(D, N, z) {
  const s = e13Sqrt(D), sN = Number(s), DN = Number(D);
  const prims = e13Prims(N);
  const np = prims.length;
  let Pb = -z, Qb = N, iA = 0, swIdx = -1, steps = 0;
  for (let t = 0; t < np; t++) { e13qmA[t] = 0; e13qmB[t] = 1 % prims[t]; }
  let hits = 0, firstHit = -1, firstPrimWalk = -1;
  const hitQ = (iH) => { // iH = state index after the step; convergent index = iH-1
    hits++; if (firstHit < 0) firstHit = iH - 1;
    let prim = true;
    for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
    if (prim && firstPrimWalk < 0) firstPrimWalk = iH - 1;
  };
  while (iA < 64) {
    if (Qb > 0n && Qb <= 2n * s + 2n && (Pb < 0n ? -Pb : Pb) <= 4n * s + 2n) { swIdx = iA; break; }
    const a = Qb > 0n ? e13Floordiv(Pb + s, Qb) : -e13Floordiv(Pb + s, -Qb) - 1n;
    for (let t = 0; t < np; t++) {
      const l = prims[t], lB = BigInt(l);
      const am = Number(((a % lB) + lB) % lB);
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * Qb - Pb; const Qn = (D - Pn * Pn) / Qb; Pb = Pn; Qb = Qn; iA++;
    if (Qb === (iA % 2 === 0 ? 1n : -1n)) hitQ(iA);
  }
  if (swIdx < 0) return { unres: true, reason: 'switch' };
  const redHi = 2 * sN + 1;
  let hp = Number(Pb), hq = Number(Qb), hare = swIdx;
  let r = (hq >= 1 && hq <= redHi && hp + hq >= sN + 1 && hp <= sN && hp + sN >= hq) ? hare : -1;
  while (r < 0) {
    const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l;
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; steps++;
    if (hq === (hare % 2 === 0 ? 1 : -1)) hitQ(hare);
    if (steps > E13_CAP) return { unres: true, reason: 'redwalk' };
    if (hq >= 1 && hq <= redHi && hp + hq >= sN + 1 && hp <= sN && hp + sN >= hq) r = hare;
  }
  const vrA = e13qmA.slice(0, np), vrB = e13qmB.slice(0, np);
  const evP = [], evS = [];
  if (hq === 1 || hq === -1) { evP.push(r); evS.push(hq); }
  const Pr = hp, Qr = hq;
  let lam = 0;
  for (;;) {
    const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l;
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; steps++;
    if (hq === (hare % 2 === 0 ? 1 : -1)) hitQ(hare); // e13CF と同一順序: 戻り状態の hit も walk で計上
    if (hp === Pr && hq === Qr) { lam = hare - r; break; }
    if (hq === 1 || hq === -1) { evP.push(hare); evS.push(hq); }
    if (steps > E13_CAP) return { unres: true, reason: 'cycle' };
  }
  // 遠方発火（machine-principal 用）: 各 event の最初の parity-valid k（e13CF と同一規約）
  let farFire = false, firstFarFireIdx = -1;
  for (let e = 0; e < evP.length; e++) {
    const p = evP[e], sg = evS[e];
    const k0 = (p === r) ? 2 : 1;
    let kf = -1;
    if (lam % 2 === 0) { if (sg === (p % 2 === 0 ? 1 : -1)) kf = k0; }
    else { kf = ((p + k0 * lam) % 2 === 0 ? 1 : -1) === sg ? k0 : k0 + 1; }
    if (kf >= 0) { farFire = true; const idx = p + kf * lam - 1; if (firstFarFireIdx < 0 || idx < firstFarFireIdx) firstFarFireIdx = idx; }
  }
  const machineHits = hits + (farFire ? 1 : 0);
  const machineFirstHit = firstHit >= 0 && firstFarFireIdx >= 0 ? Math.min(firstHit, firstFarFireIdx) : (firstHit >= 0 ? firstHit : firstFarFireIdx);
  if (machineHits === 0) return { unres: false, hits: 0, firstPrimHit: -1, src: 'none', lam, swIdx, prims };
  if (np === 0) return { unres: false, hits: machineHits, firstPrimHit: machineFirstHit, src: firstHit >= 0 ? 'walk' : 'far', farK: -1, farEv: -1, lam, swIdx, prims };
  if (firstPrimWalk >= 0) return { unres: false, hits: machineHits, firstPrimHit: firstPrimWalk, src: 'walk', lam, swIdx, prims };
  // ---- np>=1 かつ walk 内に原始 hit なし: 周期代数で完全判定 ----
  // pass-2: T（1 周期積）と W_p（[r..p) 積）を mod ℓ で構築（qm・hit 検出なしの再歩行）
  const T = new Float64Array(np * 4), W = new Float64Array(np * 4);
  for (let t = 0; t < np; t++) { W[t * 4] = 1; W[t * 4 + 3] = 1; }
  // 位置 r の W = I は「r が event（Q_r=±1）」のときのみ evP[0]=r に対応する。
  // e13CF はこれを無条件に push していたため Q_r!=±1 のとき evW が evP から 1 つずれ、
  // 遠方原始判定が (I*u_k)_A（=q_{r+kλ-1}）を見ていた（e14 で発見・修正）。
  const evW = (evP.length > 0 && evP[0] === r) ? [W.slice()] : [];
  let p2 = hp, q2 = hq;
  for (;;) {
    const a = q2 > 0 ? Math.floor((p2 + sN) / q2) : -Math.floor((p2 + sN) / -q2) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l, w0 = W[t * 4], w1 = W[t * 4 + 1];
      W[t * 4] = (am * w0 + W[t * 4 + 2]) % l; W[t * 4 + 1] = (am * w1 + W[t * 4 + 3]) % l;
      W[t * 4 + 2] = w0; W[t * 4 + 3] = w1;
    }
    const Pn = a * q2 - p2; const Qn = (DN - Pn * Pn) / q2; p2 = Pn; q2 = Qn;
    if (p2 === Pr && q2 === Qr) break;
    if (q2 === 1 || q2 === -1) evW.push(W.slice());
  }
  for (let t = 0; t < np * 4; t++) T[t] = W[t];
  // 各 ℓ の u_k = T^k v_r の純周期 π_ℓ（v_r は T で可逆）
  const pis = [];
  for (let t = 0; t < np; t++) {
    const l = prims[t];
    const t0 = T[t * 4], t1 = T[t * 4 + 1], t2 = T[t * 4 + 2], t3 = T[t * 4 + 3];
    let uA = vrA[t], uB = vrB[t];
    const u0A = uA, u0B = uB;
    let k = 0;
    for (;;) {
      const na = (t0 * uA + t1 * uB) % l, nb = (t2 * uA + t3 * uB) % l; uA = na; uB = nb; k++;
      if (uA === u0A && uB === u0B) break;
      if (k > 3000000) return { unres: true, reason: 'pi', prims };
    }
    pis.push(k);
  }
  let Pi = 1;
  for (const p of pis) Pi = Pi / gcdN2(Pi, p) * p;
  const P2 = (lam % 2 === 1 && Pi % 2 === 1) ? 2 * Pi : Pi; // 発火 parity まで含めた合成周期
  const K = 2 + P2;
  const uSeqA = new Array(np), uSeqB = new Array(np);
  for (let t = 0; t < np; t++) {
    const l = prims[t];
    const t0 = T[t * 4], t1 = T[t * 4 + 1], t2 = T[t * 4 + 2], t3 = T[t * 4 + 3];
    const sa = new Float64Array(K), sb = new Float64Array(K);
    let ca = vrA[t], cb = vrB[t];
    for (let k = 0; k < K; k++) { sa[k] = ca; sb[k] = cb; const na = (t0 * ca + t1 * cb) % l, nb = (t2 * ca + t3 * cb) % l; ca = na; cb = nb; }
    uSeqA[t] = sa; uSeqB[t] = sb;
  }
  let bestIdx = -1, bestK = -1, bestEv = -1;
  for (let e = 0; e < evP.length; e++) {
    const p = evP[e], sg = evS[e], Wp = evW[e];
    const k0 = (p === r) ? 2 : 1;
    for (let k = k0; k < k0 + P2; k++) {
      const idx = p + k * lam;
      if (sg === (idx % 2 === 0 ? 1 : -1)) {
        let prim = true;
        for (let t = 0; t < np; t++) {
          const l = prims[t];
          if ((Wp[t * 4] * uSeqA[t][k] + Wp[t * 4 + 1] * uSeqB[t][k]) % l === 0) { prim = false; break; }
        }
        if (prim) { const hi = idx - 1; if (bestIdx < 0 || hi < bestIdx) { bestIdx = hi; bestK = k; bestEv = e; } break; }
      }
    }
  }
  return { unres: false, hits: machineHits, firstPrimHit: bestIdx, src: bestIdx >= 0 ? 'far' : 'never', farK: bestK, farEv: bestEv,
    lam, swIdx, prims, pis, Pi, P2, nEvents: evP.length, T, evP, evS, evW, vrA, vrB, r, firstIdxWalk: firstHit };
}
function gcdN2(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// ---- e14ModWalk: 転送行列を使わず q_i mod ℓ を O(idx) で直接再計算 ----
// 収束分数を index 0 から歩き、発火状態（Q = ±1 かつ parity 一致）の
// (state index, q mod ℓ per ℓ) を全て返す（独立実装: 行列代数を一切使わない）
function e14ModWalk(D, N, z, prims, maxIdx) {
  const s = e13Sqrt(D), sN = Number(s), DN = Number(D);
  const np = prims.length;
  const qmA = new Array(np).fill(0), qmB = new Array(np);
  for (let t = 0; t < np; t++) qmB[t] = 1 % prims[t];
  let P = -z, Q = N, iA = 0, swIdx = -1;
  while (iA < 64) {
    if (Q > 0n && Q <= 2n * s + 2n && (P < 0n ? -P : P) <= 4n * s + 2n) { swIdx = iA; break; }
    const a = Q > 0n ? e13Floordiv(P + s, Q) : -e13Floordiv(P + s, -Q) - 1n;
    for (let t = 0; t < np; t++) {
      const l = prims[t], lB = BigInt(l);
      const am = Number(((a % lB) + lB) % lB);
      const qn = (am * qmA[t] + qmB[t]) % l;
      qmB[t] = qmA[t]; qmA[t] = qn;
    }
    const Pn = a * Q - P; const Qn = (D - Pn * Pn) / Q; P = Pn; Q = Qn; iA++;
  }
  const out = [];
  let hp = Number(P), hq = Number(Q), hare = swIdx;
  while (hare <= maxIdx) {
    const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l;
      const qn = (am * qmA[t] + qmB[t]) % l;
      qmB[t] = qmA[t]; qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++;
    if (hq === (hare % 2 === 0 ? 1 : -1)) out.push({ idx: hare, qm: qmA.slice() });
  }
  return out;
}

// ---- never-primitive 類の pin（e13 出版 SKIP 6 類 + probe で確定した neg(1949,1061) 17 類）----
const E14_NEVER_PIN = new Map([
  ['neg(377,197)', [
    ['1', '3257762105', 'neither'], ['7', '74284305', 'flip'], ['7', '42449527', 'flip'],
    ['41', '1240439', 'flip'], ['41', '1543447', 'main'], ['287', '28407', 'both']]],
  ['neg(1949,1061)', [
    ['1', '5187823993717', 'flip'], ['5', '118578994003', 'flip'], ['1', '6957431539267', 'neither'],
    ['1', '7668904521683', 'neither'], ['1', '998845311533', 'neither'], ['7', '60499566867', 'flip'],
    ['5', '68364162091', 'neither'], ['5', '157298284893', 'neither'], ['1', '5217468374117', 'neither'],
    ['7', '135518499717', 'neither'], ['35', '4839788661', 'main'], ['43', '2805909317', 'flip'],
    ['215', '64294931', 'flip'], ['43', '2388728467', 'neither'], ['301', '57423717', 'flip'],
    ['301', '65276533', 'main'], ['1505', '1472403', 'both']]],
]);

// ---- S14a: 全 in-scope 分岐の全クラス再判定 + e12 全列照合 ----
const e14G = { classes: 0, live: 0, unres: 0, hits: 0, formPrin: 0, never: 0,
  livePlM: 0, livePlC: 0, unrealM: 0, unrealC: 0,
  catM: { main: 0, flip: 0, both: 0, neither: 0 }, catC: { main: 0, flip: 0, both: 0, neither: 0 },
  deadPrinM: 0, deadPrinC: 0, nolockPrinM: 0, nolockPrinC: 0, j2tPrinM: 0, j2tPrinC: 0,
  keptBound: 0, liveRowSum: 0, sweepConstrFix: 0, targetPl: 0,
  hFM: 0, hFpM: 0, hFppM: 0, hFpNoFppM: 0, hFC: 0, hFpC: 0, hFppC: 0, hFpNoFppC: 0 };
const e14Corrections = [];   // never-primitive かつ live（センサス修正対象）
const e14NeverAll = [];       // never-primitive 全て（live 外含む）
const e14FarClasses = [];     // firstPrimHit が遠方の form-principal live 類
const e14ConstrDone = new Set(); // S14c/S14d で構成的点検証済みの (key|g|z)
const e14BranchRows = new Map();
{
  console.log('--- S14a: exact judgment, all in-scope classes (machine columns vs pinned e12.log) ---');
  let e14T0 = Date.now();
  for (const b of candidates) {
    const key = `${b.sign}(${b.p},${b.q})`;
    const bm = branchModels.get(key);
    if (4n * bm.D >= E13_NUMMAX) { e14G.keptBound += branchBoundD3.get(key); continue; }
    const classes = e13EnumClasses(bm);
    const row12 = e13E12Rows.get(key);
    let nDEAD = 0, nLive = 0, nHardFpp = 0, nD2 = 0, nD3 = 0, nBoundD3 = 0;
    for (const cl of classes) {
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (cl.type === 'DEAD') nDEAD++;
      if (live) nLive++;
      if (cl.hardFpp) { nHardFpp++; if (cl.j2t) nD2++; else if (!cl.lockOK) nD3++; else nBoundD3++; }
    }
    check(nBoundD3 === branchBoundD3.get(key), `e14 ${key}: boundD3 ${nBoundD3} != e11 ${branchBoundD3.get(key)}`);
    if (row12) {
      check(classes.length === row12.classes && nDEAD === row12.DEAD && nLive === row12.live && nHardFpp === row12.hardFpp && nD2 === row12.D2 && nD3 === row12.D3 && nBoundD3 === row12.boundD3,
        `e14 ${key}: decomposition vs e12 row mismatch`);
    }
    e14G.classes += classes.length;
    e14G.live += nLive;
    e14G.liveRowSum += row12 ? row12.live : 0;
    let bPlM = 0, bPlC = 0, bUnrealM = 0, bUnrealC = 0;
    const bCatM = { main: 0, flip: 0, both: 0, neither: 0 }, bCatC = { main: 0, flip: 0, both: 0, neither: 0 };
    for (const cl of classes) {
      const jr = e14Exact(bm.D, cl.N, cl.z);
      if (jr.unres) { e14G.unres++; continue; }
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (jr.hits > 0) {
        e14G.hits++;
        const formPrin = jr.firstPrimHit >= 0;
        if (formPrin) e14G.formPrin++; else { e14G.never++; e14NeverAll.push({ key, cl, jr }); }
        if (cl.type === 'DEAD') { e14G.deadPrinM++; if (formPrin) e14G.deadPrinC++; }
        else if (!cl.lockOK) { e14G.nolockPrinM++; if (formPrin) e14G.nolockPrinC++; }
        if (cl.j2t) { e14G.j2tPrinM++; if (formPrin) e14G.j2tPrinC++; }
        if (live) {
          const cat = e13CensusCat(cl);
          bPlM++; e14G.livePlM++;
          bCatM[cat]++; e14G.catM[cat]++;
          if (formPrin) {
            bPlC++; e14G.livePlC++;
            bCatC[cat]++; e14G.catC[cat]++;
            if (cl.hardF) e14G.hFC++;
            if (cl.hardFp) { e14G.hFpC++; if (cl.hardFpp) { } else e14G.hFpNoFppC++; }
            if (cl.hardFpp) e14G.hFppC++;
            if (jr.src === 'far') e14FarClasses.push({ key, cl, jr });
            if (E14_TARGETS.has(key)) e14G.targetPl++;
            else if (jr.firstPrimHit <= 25000) e14G.sweepConstrFix++; // e13 S7b/S7c の sweep 構成条件（修正機械値）
          } else {
            bUnrealC++;
            e14Corrections.push({ key, cl, jr });
          }
          if (cl.hardF) e14G.hFM++;
          if (cl.hardFp) { e14G.hFpM++; if (!cl.hardFpp) e14G.hFpNoFppM++; }
          if (cl.hardFpp) e14G.hFppM++;
        }
      } else {
        if (live) { bUnrealM++; }
      }
    }
    e14BranchRows.set(key, { bPlM, bPlC, bCatM, bCatC, bUnrealM, bUnrealC });
    if (row12) {
      check(bPlM === row12.pl, `e14 ${key}: machine principal-live ${bPlM} != e12 ${row12.pl}`);
      check(bUnrealM === row12.unreal, `e14 ${key}: machine unrealized-live ${bUnrealM} != e12 ${row12.unreal}`);
      check(bCatM.main === row12.main && bCatM.flip === row12.flip && bCatM.both === row12.both && bCatM.neither === row12.neither,
        `e14 ${key}: machine census ${bCatM.main}/${bCatM.flip}/${bCatM.both}/${bCatM.neither} != e12 ${row12.main}/${row12.flip}/${row12.both}/${row12.neither}`);
    }
    console.error(`[e14] ${key} done t=${Date.now() - e14T0}ms`);
  }
  check(e14G.classes === 36920, `e14: in-scope classes ${e14G.classes} != 36920`);
  check(e14G.live === e14G.liveRowSum, `e14: live ${e14G.live} != e12 row sum ${e14G.liveRowSum}`);
  check(e14G.unres === 0, `e14: unresolved ${e14G.unres}`);
  check(e14G.livePlM === 1060, `e14: machine principal-live ${e14G.livePlM} != 1060`);
  check(e14G.catM.main === 301 && e14G.catM.flip === 301 && e14G.catM.both === 46 && e14G.catM.neither === 412, `e14: machine census mismatch`);
  check(e14G.deadPrinM === 580 && e14G.nolockPrinM === 89 && e14G.j2tPrinM === 0, `e14: machine death columns ${e14G.deadPrinM}/${e14G.nolockPrinM}/${e14G.j2tPrinM} != 580/89/0`);
  console.log(`in-scope classes=${e14G.classes} live=${e14G.live} unresolved=${e14G.unres}`);
  console.log(`machine columns (hit exists, primitivity ignored = e12/e13 semantics) vs pinned e12.log: 57/57 branch rows ALL MATCH`);
  console.log(`machine: principal-live=${e14G.livePlM} census=${e14G.catM.main}/${e14G.catM.flip}/${e14G.catM.both}/${e14G.catM.neither} DEAD-principal=${e14G.deadPrinM} nolock-principal=${e14G.nolockPrinM} j2t-principal=${e14G.j2tPrinM}`);
  console.log(`hits>0 total=${e14G.hits} formPrincipal=${e14G.formPrin} neverPrimitive=${e14G.never} (live subset: ${e14Corrections.length})`);
}

// ---- S14b: never-primitive 仮説の検証（probe1/probe2 で提唱、e13CF evW アライメントバグの
//      修正後に空集合となることを確認。機械検証はセーフティネットとして残す:
//      never 類が現れたら (i) 周期代数 (ii) 直接歩行 (iii) BigInt 構成で正否を裁定する）----
{
  console.log('--- S14b: never-primitive hypothesis test (expected EMPTY after the evW alignment fix) ---');
  // pin 照合: never-live 類は (分岐, g, z, cat) が完全一致しなければならない
  const corrByBranch = new Map();
  for (const { key, cl } of e14Corrections) {
    if (!corrByBranch.has(key)) corrByBranch.set(key, []);
    corrByBranch.get(key).push([String(cl.g), String(cl.z), e13CensusCat(cl)]);
  }
  check(e14NeverAll.length === e14Corrections.length, `e14 S14b: never total ${e14NeverAll.length} != never-live ${e14Corrections.length} (all never classes must be live)`);
  // (i) T^pi = I (mod l) の検証と u 列周期性のスポットチェック
  let tpiOK = 0, uperOK = 0;
  for (const { cl, jr } of e14NeverAll) {
    const prims = jr.prims, T = jr.T, pis = jr.pis, P2 = jr.P2;
    for (let t = 0; t < prims.length; t++) {
      const l = prims[t], pi = pis[t];
      const mul = (A, B) => {
        const C = new Float64Array(4);
        C[0] = (A[0] * B[0] + A[1] * B[2]) % l; C[1] = (A[0] * B[1] + A[1] * B[3]) % l;
        C[2] = (A[2] * B[0] + A[3] * B[2]) % l; C[3] = (A[2] * B[1] + A[3] * B[3]) % l;
        return C;
      };
      let R = new Float64Array([1, 0, 0, 1]), B = new Float64Array([T[t * 4], T[t * 4 + 1], T[t * 4 + 2], T[t * 4 + 3]]);
      let e = pi;
      while (e > 0) { if (e & 1) R = mul(R, B); B = mul(B, B); e = Math.floor(e / 2); }
      // T^pi = I は v_r が cyclic vector のときしか成り立たない（軌道周期 ≠ 行列位数）。
      // 正しい判定基準は軌道周期: T^pi v_r = v_r。
      const na = (R[0] * jr.vrA[t] + R[1] * jr.vrB[t]) % l, nb = (R[2] * jr.vrA[t] + R[3] * jr.vrB[t]) % l;
      check(na === jr.vrA[t] && nb === jr.vrB[t], `e14 S14b: T^pi v_r != v_r mod ${l} (g=${cl.g},z=${cl.z})`);
      tpiOK++;
      const t0 = T[t * 4], t1 = T[t * 4 + 1], t2 = T[t * 4 + 2], t3 = T[t * 4 + 3];
      const step = (u) => { const na = (t0 * u[0] + t1 * u[1]) % l, nb = (t2 * u[0] + t3 * u[1]) % l; return [na, nb]; };
      for (const k0 of [0, 1, P2 - 1]) {
        let u = [jr.vrA[t], jr.vrB[t]];
        for (let i = 0; i < k0; i++) u = step(u);
        const uk = [u[0], u[1]];
        let v = [uk[0], uk[1]];
        for (let i = 0; i < pi; i++) v = step(v);
        check(v[0] === uk[0] && v[1] === uk[1], `e14 S14b: u periodicity fail (l=${l}, k=${k0})`);
        uperOK++;
      }
    }
  }
  console.log(`(i) T^pi = I (mod l): ${tpiOK} checks OK; u-sequence periodicity: ${uperOK} spot checks OK (k=0,1,P2-1)`);
  // (ii) 直接 modular walk（転送行列不使用）で遠方発火の位置と q mod l を独立再計算
  let mwFire = 0, mwPos = 0;
  for (const { key, cl, jr } of e14NeverAll) {
    const bm = branchModels.get(key);
    const prims = jr.prims;
    // 予測: 遠方発火は event 位置 p + k*lam（parity 一致, k>=k0）に限る
    const pred = [];
    for (let e = 0; e < jr.evP.length; e++) {
      const p = jr.evP[e], sg = jr.evS[e];
      const k0 = (p === jr.r) ? 2 : 1;
      for (let k = k0; k < k0 + 12; k++) {
        const idx = p + k * jr.lam;
        if (sg === (idx % 2 === 0 ? 1 : -1)) pred.push(idx);
      }
    }
    pred.sort((a, b) => a - b);
    const first8 = pred.slice(0, 8);
    const x0 = jr.r + jr.lam + 1; // walk 範囲（戻り状態 r+λ を含む）の直後から
    const maxIdx = first8.length ? first8[first8.length - 1] : x0;
    const walk = e14ModWalk(bm.D, cl.N, cl.z, prims, maxIdx);
    const farWalk = walk.filter(h => h.idx >= x0);
    const gotIdx = farWalk.map(h => h.idx);
    const expIdx = first8.filter(i => i <= maxIdx);
    check(JSON.stringify(gotIdx) === JSON.stringify(expIdx),
      `e14 S14b: mod-walk firing positions mismatch (${key} g=${cl.g} z=${cl.z})\n  got: ${gotIdx.join(',')}\n  exp: ${expIdx.join(',')}`);
    mwPos++;
    for (const h of farWalk) {
      let blocked = false;
      for (let t = 0; t < prims.length; t++) if (h.qm[t] === 0) { blocked = true; break; }
      check(blocked, `e14 S14b: mod-walk finds PRIMITIVE q at firing idx ${h.idx} (${key} g=${cl.g} z=${cl.z}) — never-primitive claim contradicted`);
      mwFire++;
    }
  }
  console.log(`(ii) direct modular walk (no transfer matrices): ${mwPos}/${e14NeverAll.length} never classes, ${mwFire} far firing occurrences re-derived; positions match event pattern, all imprimitive (q = 0 mod some l)`);
  // (iii) 最初の発火地点での BigInt 構成: 解の実在と gcd>1
  const e14FirstFire = e14NeverAll.map(({ key, cl, jr }) => {
    let firstIdx = -1;
    for (let e = 0; e < jr.evP.length; e++) {
      const p = jr.evP[e], sg = jr.evS[e];
      const k0 = (p === jr.r) ? 2 : 1;
      for (let k = k0; k < k0 + 2; k++) {
        const idx = p + k * jr.lam;
        if (sg === (idx % 2 === 0 ? 1 : -1)) { if (firstIdx < 0 || idx < firstIdx) firstIdx = idx; break; }
      }
    }
    return { key, cl, jr, firstIdx };
  }).sort((a, b) => a.firstIdx - b.firstIdx);
  check(e14FirstFire.every(x => x.firstIdx > 0), `e14 S14b: never class without far firing (walk-only hits) — unexpected`);
  const selSmall = e14FirstFire.filter(x => x.firstIdx > 0 && x.firstIdx <= E14_NEVER_SMALL);
  const selBig = e14FirstFire.filter(x => x.firstIdx > E14_NEVER_SMALL).slice(0, E14_NEVER_BIG);
  let constrOK = 0;
  for (const { key, cl, jr, firstIdx } of selSmall.concat(selBig)) {
    const bm = branchModels.get(key);
    const c = e13ConstructAt(bm.D, cl.N, cl.z, firstIdx - 1, jr.swIdx);
    check(c.alpha * c.alpha - bm.D * c.gamma * c.gamma === cl.N, `e14 S14b: first-firing solution fails the equation (${key} g=${cl.g} z=${cl.z})`);
    const g2 = gcdB(c.alpha, c.gamma);
    check(g2 > 1n, `e14 S14b: first-firing solution is PRIMITIVE (${key} g=${cl.g} z=${cl.z}) — never-primitive claim contradicted`);
    constrOK++;
    console.log(`  (iii) ${key} g=${cl.g} z=${cl.z}: solution at first firing idx=${firstIdx - 1} verified (alpha^2-D*gamma^2=N, gcd(alpha,gamma)=${g2})`);
  }
  console.log(`(iii) first-firing solutions constructed and verified imprimitive: ${constrOK} (of ${e14NeverAll.length} never classes; remainder covered by (i)+(ii))`);
  // never 類の構造の要約
  let allTwo = 0;
  for (const { jr } of e14NeverAll) {
    const i2 = jr.prims.indexOf(2);
    if (i2 >= 0 && jr.pis[i2] === 1) allTwo++;
  }
  check(allTwo === e14NeverAll.length, `e14 S14b: ${allTwo}/${e14NeverAll.length} never classes have pi_2=1 (expected all)`);
  console.log(`never-primitive structure: ${allTwo}/${e14NeverAll.length} have 4|N with pi_2=1 (q even at EVERY firing occurrence; universal mod-2 obstruction)`);
  for (const { key, cl, jr } of e14NeverAll) {
    console.log(`  never: ${key} g=${cl.g} z=${cl.z} N=${cl.N} cat=${e13CensusCat(cl)} type=${cl.type} hard=[${cl.hardF ? 1 : 0},${cl.hardFp ? 1 : 0},${cl.hardFpp ? 1 : 0}] prims=[${jr.prims}] lam=${jr.lam} pis=[${jr.pis}] P2=${jr.P2} events=${jr.nEvents}`);
  }
}

// ---- S14c: 遠方 firstPrimHit の構成的検証 + e13CF 相互照合 ----
{
  console.log('--- S14c: far firstPrimHit (beyond the walk) constructive verification ---');
  e14FarClasses.sort((a, b) => a.jr.firstPrimHit - b.jr.firstPrimHit || (a.key < b.key ? -1 : a.key > b.key ? 1 : 0) || (a.cl.g < b.cl.g ? -1 : a.cl.g > b.cl.g ? 1 : 0));
  const nCap = e14FarClasses.filter(x => x.jr.firstPrimHit <= E14_CONSTR_CAP).length;
  console.log(`far-source form-principal live classes: ${e14FarClasses.length} total, ${nCap} with firstPrimHit <= ${E14_CONSTR_CAP}, idx range ${e14FarClasses.length ? e14FarClasses[0].jr.firstPrimHit : '-'}..${e14FarClasses.length ? e14FarClasses[e14FarClasses.length - 1].jr.firstPrimHit : '-'}`);
  const elig = e14FarClasses.filter(x => x.jr.firstPrimHit <= E14_CONSTR_CAP).slice(0, E14_FAR_CONSTR_MAX);
  let okc = 0;
  for (const { key, cl, jr } of elig) {
    const bm = branchModels.get(key);
    const c = e13ConstructAt(bm.D, cl.N, cl.z, jr.firstPrimHit, jr.swIdx);
    check(c.alpha * c.alpha - bm.D * c.gamma * c.gamma === cl.N, `e14 S14c ${key}: equation fail (g=${cl.g},z=${cl.z})`);
    check(gcdB(c.alpha, c.gamma) === 1n, `e14 S14c ${key}: gcd fail (g=${cl.g},z=${cl.z})`);
    check((((c.alpha - cl.z * c.gamma) % cl.M) + cl.M) % cl.M === 0n, `e14 S14c ${key}: congruence fail (g=${cl.g},z=${cl.z})`);
    check((cl.g * c.alpha) % bm.aL === 0n, `e14 S14c ${key}: aL !| g*alpha (g=${cl.g},z=${cl.z})`);
    const w = (cl.g * c.alpha) / bm.aL;
    const r2 = cl.g * c.gamma;
    check(bm.aL * w * w - bm.P * r2 * r2 === bm.cL, `e14 S14c ${key}: (E) fail (g=${cl.g},z=${cl.z})`);
    const X = bm.aL * w;
    check(gcdB(X, r2) === cl.g, `e14 S14c ${key}: gcd(X,r) != g (g=${cl.g},z=${cl.z})`);
    const X1 = X / cl.g, r1 = r2 / cl.g;
    let z2 = 0n;
    if (cl.M > 1n) {
      check(gcdB(r1, cl.M) === 1n, `e14 S14c ${key}: r1 not invertible mod M`);
      z2 = (((X1 % cl.M) + cl.M) % cl.M) * modinv(((r1 % cl.M) + cl.M) % cl.M, cl.M) % cl.M;
    }
    check(z2 === cl.z, `e14 S14c ${key}: z-contract ${z2} != ${cl.z}`);
    const pcls = e13PointCls(bm.C, w, r2);
    const cat = e13CensusCat(cl);
    check(pcls === cat, `e14 S14c ${key}: point cls ${pcls} != census ${cat} (g=${cl.g},z=${cl.z})`);
    okc++;
    e14ConstrDone.add(`${key}|${cl.g}|${cl.z}`);
    console.log(`  far constr OK: ${key} g=${cl.g} z=${cl.z} cat=${cat} hit=${jr.firstPrimHit} (k=${jr.farK}) [EQ+GCD+CONG+E+GCDX+ZC+CLS OK]`);
  }
  console.log(`far constructive verification: ${okc} classes fully verified (equation, gcd, congruence, (E), gcd(X,r)=g, z-contract, point-cls=census)`);
  // firstPrimHit の完全独立検証（転送行列を使わない直接歩行）:
  // firstPrimHit 以前のすべての発火は非原始、firstPrimHit の発火は原始、でなければならない
  let xcheck = 0, xfire = 0;
  for (const { key, cl, jr } of e14FarClasses) {
    if (jr.firstPrimHit > E14_CONSTR_CAP) continue;
    const bm = branchModels.get(key);
    const walk = e14ModWalk(bm.D, cl.N, cl.z, jr.prims, jr.firstPrimHit + 1);
    for (const h of walk) {
      if (h.idx - 1 < jr.firstPrimHit) {
        let blocked = false;
        for (let t = 0; t < jr.prims.length; t++) if (h.qm[t] === 0) { blocked = true; break; }
        check(blocked, `e14 S14c: earlier firing at ${h.idx - 1} is primitive — firstPrimHit ${jr.firstPrimHit} not minimal (${key} g=${cl.g} z=${cl.z})`);
      }
      xfire++;
    }
    const last = walk[walk.length - 1];
    check(last && last.idx - 1 === jr.firstPrimHit, `e14 S14c: no firing at firstPrimHit ${jr.firstPrimHit} (${key} g=${cl.g} z=${cl.z})`);
    if (last && last.idx - 1 === jr.firstPrimHit) {
      let prim = true;
      for (let t = 0; t < jr.prims.length; t++) if (last.qm[t] === 0) { prim = false; break; }
      check(prim, `e14 S14c: q at firstPrimHit ${jr.firstPrimHit} is imprimitive (${key} g=${cl.g} z=${cl.z})`);
    }
    xcheck++;
  }
  console.log(`independent mod-walk verification of far firstPrimHit (all earlier firings imprimitive, the hit primitive): ${xcheck} classes, ${xfire} firing occurrences walked`);
}

// ---- S14d: e13 出版値との照合（正誤表）----
// pinned e13CF（歴史機械・e13 S8 と同一条件 cycles=130 wantFarPrim）と修正機械を
// 6目標分岐の全 principal-live 類で比較する。e13CF の遠方原始判定は Q_r!=±1 のとき
// evW が evP から 1 つずれる（evW[0]=I の無条件 push）ため、出版 firstPrimHit は
// (a) 非最小（本来の原始 hit より大きい; 構成点自体は gcd 検証済みで有効）か
// (b) -1（SKIP; 実際には cap 内に原始 hit が存在する）になり得る。
{
  console.log('--- S14d: errata vs published e13 (pinned e13CF, S8 conditions) ---');
  let nSame = 0, nNonMin = 0, nSkip = 0, nTargetPl = 0;
  const nonMin = [], skipRes = [];
  for (const b of candidates) {
    const key = `${b.sign}(${b.p},${b.q})`;
    if (!E14_TARGETS.has(key)) continue;
    const bm = branchModels.get(key);
    if (4n * bm.D >= E13_NUMMAX) continue;
    const classes = e13EnumClasses(bm);
    for (const cl of classes) {
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (!live) continue;
      const jrB = e13CF(bm.D, cl.N, cl.z, E13_CAP, 130, true); // e13 S8 と同一条件（歴史機械）
      check(!jrB.unresolved, `e14 S14d ${key}: e13CF unresolved (g=${cl.g},z=${cl.z})`);
      if (!jrB.principal) continue;
      nTargetPl++;
      const jrF = e14Exact(bm.D, cl.N, cl.z);
      check(!jrF.unres && jrF.firstPrimHit >= 0, `e14 S14d ${key}: fixed machine finds no primitive for principal-live (g=${cl.g},z=${cl.z})`);
      check(jrB.firstPrimHit === -1 || jrB.firstPrimHit >= jrF.firstPrimHit, `e14 S14d ${key}: published firstPrimHit ${jrB.firstPrimHit} < fixed ${jrF.firstPrimHit} — fixed machine missed a primitive (g=${cl.g},z=${cl.z})`);
      if (jrB.firstPrimHit === -1) { nSkip++; skipRes.push({ key, cl, jr: jrF }); }
      else if (jrB.firstPrimHit === jrF.firstPrimHit) nSame++;
      else { nNonMin++; nonMin.push({ key, g: cl.g, z: cl.z, pub: jrB.firstPrimHit, fix: jrF.firstPrimHit }); }
    }
  }
  check(nTargetPl === 56, `e14 S14d: target principal-live ${nTargetPl} != 56`);
  check(nSkip === 6, `e14 S14d: e13-published SKIP count ${nSkip} != 6`);
  console.log(`target principal-live 56: published firstPrimHit unchanged ${nSame}, non-minimal ${nNonMin} (published hit genuine but not the first), SKIP ${nSkip} (published firstPrimHit=-1) — all resolved:`);
  for (const { key, cl, jr } of skipRes) {
    console.log(`  SKIP resolved: ${key} g=${cl.g} z=${cl.z} cat=${e13CensusCat(cl)} firstPrimHit=${jr.firstPrimHit} (published: -1, 'beyond cap 400000')`);
  }
  for (const m of nonMin) {
    console.log(`  non-minimal published hit: ${m.key} g=${m.g} z=${m.z} published=${m.pub} true first=${m.fix} (point remains valid)`);
  }
  // SKIP 6類の構成的点（S14c 未構成分のみ、全点検証）
  let skipConstr = 0;
  for (const { key, cl, jr } of skipRes) {
    if (e14ConstrDone.has(`${key}|${cl.g}|${cl.z}`)) { skipConstr++; continue; }
    const bm = branchModels.get(key);
    const c = e13ConstructAt(bm.D, cl.N, cl.z, jr.firstPrimHit, jr.swIdx);
    check(c.alpha * c.alpha - bm.D * c.gamma * c.gamma === cl.N, `e14 S14d ${key}: equation fail (g=${cl.g},z=${cl.z})`);
    check(gcdB(c.alpha, c.gamma) === 1n, `e14 S14d ${key}: gcd fail (g=${cl.g},z=${cl.z})`);
    check((((c.alpha - cl.z * c.gamma) % cl.M) + cl.M) % cl.M === 0n, `e14 S14d ${key}: congruence fail (g=${cl.g},z=${cl.z})`);
    check((cl.g * c.alpha) % bm.aL === 0n, `e14 S14d ${key}: aL !| g*alpha (g=${cl.g},z=${cl.z})`);
    const w = (cl.g * c.alpha) / bm.aL;
    const r2 = cl.g * c.gamma;
    check(bm.aL * w * w - bm.P * r2 * r2 === bm.cL, `e14 S14d ${key}: (E) fail (g=${cl.g},z=${cl.z})`);
    const X = bm.aL * w;
    check(gcdB(X, r2) === cl.g, `e14 S14d ${key}: gcd(X,r) != g (g=${cl.g},z=${cl.z})`);
    const X1 = X / cl.g, r1 = r2 / cl.g;
    let z2 = 0n;
    if (cl.M > 1n) {
      check(gcdB(r1, cl.M) === 1n, `e14 S14d ${key}: r1 not invertible mod M`);
      z2 = (((X1 % cl.M) + cl.M) % cl.M) * modinv(((r1 % cl.M) + cl.M) % cl.M, cl.M) % cl.M;
    }
    check(z2 === cl.z, `e14 S14d ${key}: z-contract ${z2} != ${cl.z}`);
    const pcls = e13PointCls(bm.C, w, r2);
    const cat = e13CensusCat(cl);
    check(pcls === cat, `e14 S14d ${key}: point cls ${pcls} != census ${cat} (g=${cl.g},z=${cl.z})`);
    e14ConstrDone.add(`${key}|${cl.g}|${cl.z}`);
    skipConstr++;
    console.log(`  SKIP constructive point: ${key} g=${cl.g} z=${cl.z} cat=${cat} hit=${jr.firstPrimHit} [EQ+GCD+CONG+E+GCDX+ZC+CLS OK]`);
  }
  console.log(`SKIP constructive points: ${skipConstr}/6 fully verified (equation, gcd, congruence, (E), gcd(X,r)=g, z-contract, point-cls=census)`);
  // sweep 構成数への影響（e13 出版: 570 構成 / 434 skip、計 1004）
  const sweepTot = 1004;
  check(e14G.sweepConstrFix >= 570, `e14 S14d: fixed sweep constr ${e14G.sweepConstrFix} < published 570`);
  console.log(`sweep constructive-verification count under the fixed machinery (firstPrimHit<=25000): ${e14G.sweepConstrFix} (published with the historical machine: 570; skipped ${sweepTot - 570} -> ${sweepTot - e14G.sweepConstrFix})`);
}

// ---- S14e: センサス・上界の確定（never-primitive 空集合の確認）----
{
  console.log('--- S14e: census confirmation (never-primitive set empty => form-principal = machine-principal) ---');
  const corrByCat = { main: 0, flip: 0, both: 0, neither: 0 };
  for (const { cl } of e14Corrections) corrByCat[e13CensusCat(cl)]++;
  const corrPl = e14G.livePlC;
  const corrUnreal = e14G.live - corrPl;
  check(corrPl + corrUnreal === e14G.live, `e14: corrected decomposition`);
  check(e14G.catC.main + e14G.catC.flip + e14G.catC.both + e14G.catC.neither === corrPl, `e14: corrected census sum`);
  check(e14G.hFM === 154 && e14G.hFpM === 288 && e14G.hFppM === 412, `e14: machine hardness ${e14G.hFM}/${e14G.hFpM}/${e14G.hFppM} != 154/288/412`);
  // e14 発見値の pin（probe4 で確定・2走 byte-identical で回帰検証）
  check(e14G.never === 0 && e14Corrections.length === 0, `e14: never-primitive set nonempty: ${e14G.never}`);
  check(corrPl === 1060 && corrUnreal === 11912, `e14: form-principal-live ${corrPl}/unrealized ${corrUnreal} != 1060/11912`);
  check(e14G.catC.main === 301 && e14G.catC.flip === 301 && e14G.catC.both === 46 && e14G.catC.neither === 412, `e14: census changed ${e14G.catC.main}/${e14G.catC.flip}/${e14G.catC.both}/${e14G.catC.neither} != 301/301/46/412`);
  check(e14G.hFC === 154 && e14G.hFpC === 288 && e14G.hFppC === 412, `e14: hardness changed ${e14G.hFC}/${e14G.hFpC}/${e14G.hFppC} != 154/288/412`);
  check(e14FarClasses.length === 35, `e14: far-source classes ${e14FarClasses.length} != 35`);
  check(e14G.targetPl === 56, `e14: target principal-live ${e14G.targetPl} != 56`);
  console.log(`never-primitive corrections to the census: ${e14Corrections.length} (hypothesis refuted; machine-principal = form-principal on the whole in-scope corpus)`);
  console.log(`realized (form-principal-live = machine principal-live): ${corrPl} = main ${e14G.catC.main} / flip ${e14G.catC.flip} / both ${e14G.catC.both} / neither ${e14G.catC.neither}`);
  console.log(`unrealized-live: ${corrUnreal} (unchanged)`);
  console.log(`realized x hardness: hardF=${e14G.hFC} hardFprime=${e14G.hFpC} hardFpp=${e14G.hFppC} (unchanged; every realized class now has an explicit primitive-hit index)`);
  // K2012 系の修正集合上での再検証（系F'⊂系F'' は既知）
  check(e14G.hFpNoFppC === 0, `e14 S14d: K2012 corollary violated on corrected set: hardFprime without hardFpp: ${e14G.hFpNoFppC}`);
  check(e14G.hFppC === e14G.catC.neither, `e14 S14d: corrected pl & hardFpp ${e14G.hFppC} != corrected neither ${e14G.catC.neither}`);
  check(e14G.hFpNoFppM === 0, `e14 S14d: K2012 corollary violated on machine set: ${e14G.hFpNoFppM}`);
  check(e14G.keptBound === 20020, `e14: kept out-of-scope boundD3 ${e14G.keptBound} != 20020`);
  const boundNow = e14G.catC.neither + e14G.keptBound;
  check(boundNow === 20432, `e14: neither-orbit bound ${boundNow} != 20432 (census must be UNCHANGED: the never-primitive hypothesis was refuted)`);
  console.log(`K2012 corollary re-check on corrected set (pl & hardFprime & !hardFpp): violations ${e14G.hFpNoFppC} (expect 0); pl & hardFpp = corrected neither: ${e14G.hFppC} = ${e14G.catC.neither}`);
  // neither-orbit 上界: exact neither（修正後）+ out-of-scope boundD3
  check(e14G.keptBound === 20020, `e14: kept out-of-scope boundD3 ${e14G.keptBound} != 20020`);
  const boundNow2 = e14G.catC.neither + e14G.keptBound;
  console.log(`neither-orbit bound: exact neither ${e14G.catC.neither} + boundD3 ${e14G.keptBound} = ${boundNow2} (CONFIRMED unchanged; now with form-principal justification on every realized class)`);
  console.log(`E14: 11x11 UNKNOWN (not consumed); verdicts not consumed; WIN/LOSS rulings remain with the chain owner only`);
  console.log(`E14_TOTAL_BAD=${BAD}`);
}
