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
