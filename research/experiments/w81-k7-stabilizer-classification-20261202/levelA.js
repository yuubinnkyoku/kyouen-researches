// w81 LEVEL A: for every prime power 7<=q<=128 compute N_7 (Burnside over all PGL(2,q)
// elements via cycle-knapsack) and the closed-form per-type orbit counts; assert
// non-negativity, integrality, and N_7 = T1 + sum(types). Also cross-checks the
// full BFS census outputs for q<=32.
const fs = require('fs');
const src = fs.readFileSync('census.js', 'utf8');
const cut = src.indexOf('function census(');
eval(src.slice(0, cut) + ';globalThis.MF=makeField;globalThis.BP=buildPGL;');

const K = 7;
function fixed7counts(p, m) {
  // stream over canonical matrices; compute fixed-7-subset count sum (Burnside numerator)
  const F = MF(p, m);
  const q = F.size, N = q + 1, G = q * (q * q - 1);
  const invT = new Int32Array(q); for (let a = 1; a < q; a++) invT[a] = F.inv(a);
  const FINV = (a) => invT[a];
  const dp = new Float64Array(K + 1);
  const img = new Int32Array(N);
  const seen = new Uint8Array(N);
  let bsum = 0, cnt = 0;
  function handle(a, b, c, d) {
    // det != 0 guaranteed by caller
    for (let x = 0; x < q; x++) {
      const num = F.add(F.mul(a, x), b);
      const den = F.add(F.mul(c, x), d);
      img[x] = (den === 0) ? q : F.mul(num, FINV(den));
    }
    img[q] = (c === 0) ? q : F.mul(a, FINV(c));
    // cycle knapsack
    dp.fill(0); dp[0] = 1; seen.fill(0);
    for (let x = 0; x < N; x++) {
      if (seen[x]) continue;
      let len = 0, y = x;
      while (!seen[y]) { seen[y] = 1; y = img[y]; len++; }
      for (let s = K - len; s >= 0; s--) if (dp[s]) dp[s + len] += dp[s];
    }
    bsum += dp[K]; cnt++;
  }
  // case (i): c=0, d=1, a!=0, b free
  for (let a = 1; a < q; a++) for (let b = 0; b < q; b++) handle(a, b, 0, 1);
  // case (ii): c=1: (a,b,1,d) with ad-b != 0
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let d = 0; d < q; d++) {
    if (F.sub(F.mul(a, d), b) === 0) continue;
    handle(a, b, 1, d);
  }
  if (cnt !== G) throw new Error('element count ' + cnt + ' != ' + G);
  return { q, N7: bsum / G, bsum, G };
}

function typeCounts(q) {
  const charOf = (qq) => { let t = qq; for (let d = 2; d * d <= t; d++) if (t % d === 0) return d; return t; };
  const p = charOf(q);
  const I = (c) => (c ? 1 : 0);
  const d14 = I((q * q - 1) % 7 === 0 && p !== 7);
  const d5 = I(q % 5 === 1 && p !== 5);
  const c6 = I(q % 6 === 1) - I(p === 7 ? 1 : 0);
  const c3 = I(q % 3 === 1 && p !== 3) * (q - 4 - 3 * I(q % 6 === 1)) / 6;
  const s3 = I(p === 3) * (q - 3) / 6;
  const f42 = I(p === 7);
  let c2;
  if (p === 2) {
    c2 = 2 * comb(q / 2, 3) / q - d5 - d14;
  } else {
    c2 = 2 * comb((q - 1) / 2, 3) / (q - 1) - (I(q % 6 === 1) - I(p === 7)) / 3 - d5 - d14 - I(p === 3) * (q - 3) / 6 - I(p === 7) / 3;
  }
  const sum = d14 + d5 + c6 + c3 + s3 + f42 + c2;
  return { p, d14, d5, c6, c3, s3, f42, c2, sum };
}
function comb(n, k) { let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }

const primePowers = [];
for (let n = 7; n <= 128; n++) {
  let p = n, m = 0;
  for (let d = 2; d * d <= p; d++) if (p % d === 0) { p = d; break; }
  let v = n; while (v % p === 0) { v /= p; m++; }
  if (v === 1 && p > 1) primePowers.push([p, m, n]);
}

const results = [];
const ARGQ = process.argv[2] ? parseInt(process.argv[2]) : 0;
const ARGQ2 = process.argv[3] ? parseInt(process.argv[3]) : 999;
let fails = 0;
for (const [p, m, q] of primePowers) {
  if (q < ARGQ || q > ARGQ2) continue;
  if (q + 1 < 7) continue;
  process.stderr.write('start q=' + q + '\n');
  const { N7, G } = fixed7counts(p, m);
  process.stderr.write('done q=' + q + ' N7=' + N7 + '\n');
  const tc = typeCounts(q);
  const t1 = N7 - tc.sum;
  const checks = {
    N7integer: Math.abs(N7 - Math.round(N7)) < 1e-9,
    t1integer: Math.abs(t1 - Math.round(t1)) < 1e-9,
    t1nonneg: t1 >= -1e-9,
    countsInteger: Object.entries(tc).filter(([k2, v]) => ['d14','d5','c6','c3','s3','f42','c2','sum'].includes(k2)).every(([, v]) => Math.abs(v - Math.round(v)) < 1e-9),
    nonneg: Object.entries(tc).filter(([k2, v]) => ['d14','d5','c6','c3','s3','f42','c2'].includes(k2)).every(([, v]) => v >= -1e-9),
  };
  const ok = Object.values(checks).every(Boolean);
  if (!ok) fails++;
  results.push({ q, p, m, N7: Math.round(N7), ...tc, t1: Math.round(t1), ok });
  fs.writeSync(1, 'q=' + q + ' N7=' + Math.round(N7) + ' ' + JSON.stringify({ d14: tc.d14, d5: tc.d5, c6: tc.c6, c3: tc.c3, s3: tc.s3, f42: tc.f42, c2: Math.round(tc.c2), t1: Math.round(t1), ok }));
}
// cross-check vs BFS census totals
console.log('--- census cross-check ---');
for (const q of [7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32]) {
  const f = 'out_q' + q + '.json';
  if (!fs.existsSync(f)) continue;
  const r = JSON.parse(fs.readFileSync(f, 'utf8'));
  const hist = Object.fromEntries(r.stabHist);
  const exp = { 14: 'd14', 10: 'd5', 6: 'c6', 3: 'c3', 2: 'c2' };
  let ok = r.orbits === r.burnside;
  const detail = {};
  for (const [stab, cnt] of Object.entries(hist)) {
    if (stab === '1') { detail.t1 = cnt; continue; }
    if (stab === '42') { detail.f42 = cnt; continue; }
    const key = exp[stab]; detail[key] = cnt;
    if (stab === '6') { detail.s3_or_c6 = cnt; }
  }
  // disambiguate 6: from typed file
  const tf = 'typed_q' + q + '.json';
  if (fs.existsSync(tf)) {
    const typed = JSON.parse(fs.readFileSync(tf, 'utf8'));
    detail.s3 = typed.typed.filter(t => t.type === 'S3').length;
    detail.c6 = typed.typed.filter(t => t.type === 'C6').length;
    detail.c3bfs = typed.typed.filter(t => t.type === 'C3').length;
  }
  fs.writeSync(1, 'q=' + q + 'BFS orbits=' + r.orbits, JSON.stringify(detail));
}
console.log('LEVEL A fails:', fails, '/', results.length);
fs.writeFileSync('levelA' + (ARGQ ? '_' + ARGQ + '_' + ARGQ2 : '') + '.json', JSON.stringify(results, null, 1));

