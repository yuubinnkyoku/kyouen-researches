// w81: census of PGL(2,q) orbits on 7-subsets of P^1(F_q).
// GF(p^m) -> PGL(2,q) full element list -> orbit BFS over C(q+1,7) subsets
// -> stabilizer order histogram (|G|/orbit size) -> Burnside cross-check.
const fs = require('fs');

function makeField(p, m) {
  if (m === 1) {
    return {
      p, m, size: p,
      add: (a, b) => (a + b) % p,
      sub: (a, b) => (a - b + 2 * p) % p,
      mul: (a, b) => (a * b) % p,
      inv: (a) => { a %= p; for (let x = 1; x < p; x++) if ((a * x) % p === 1) return x; throw new Error('inv0'); },
    };
  }
  const q = Math.pow(p, m);
  // find monic irreducible poly c[0..m-1], x^m + c[m-1]x^{m-1}+...+c[0]
  function isIrred(c) {
    const mod = c.slice(); mod.push(1); // monic degree m
    function polymod(a) { // reduce array of coeffs mod (mod), monic
      let A = a.slice();
      for (let i = A.length - 1; i >= m; i--) {
        const t = A[i] % p; A[i] = 0;
        if (t) for (let j = 0; j < m; j++) A[i - m + j] = (A[i - m + j] + t * mod[j]) % p;
      }
      while (A.length > m) A.pop();
      return A;
    }
    function polymul(a, b) {
      const r = new Array(a.length + b.length - 1).fill(0);
      for (let i = 0; i < a.length; i++) if (a[i]) for (let j = 0; j < b.length; j++) if (b[j]) r[i + j] = (r[i + j] + a[i] * b[j]) % p;
      return polymod(r);
    }
    function divides(d) { // d monic of degree dd-1 (d[dd-1]=1); test if mod poly divisible by d
      const dd = d.length;
      const rem = mod.slice(0, m + 1);
      for (let i = m; i >= dd - 1; i--) {
        const t = rem[i] % p; if (!t) continue;
        rem[i] = 0;
        for (let j = 0; j < dd - 1; j++) rem[i - (dd - 1) + j] = (rem[i - (dd - 1) + j] - t * d[j] + 2 * p * p) % p;
      }
      for (let i = 0; i < dd - 1; i++) if (rem[i] % p) return false;
      return true;
    }
    for (let deg = 1; deg <= Math.floor(m / 2); deg++) {
      const total = Math.pow(p, deg);
      for (let v = 0; v < total; v++) {
        const d = []; let x = v;
        for (let i = 0; i < deg; i++) { d.push(x % p); x = Math.floor(x / p); }
        d.push(1);
        if (divides(d)) return false;
      }
    }
    return true;
  }
  let poly = null;
  for (let v = 0; v < Math.pow(p, m); v++) {
    const c = []; let x = v;
    for (let i = 0; i < m; i++) { c.push(x % p); x = Math.floor(x / p); }
    if (isIrred(c)) { poly = c; break; }
  }
  if (!poly) throw new Error('no irred poly');
  const mod = poly.slice(); mod.push(1);
  function toPoly(v) { const a = new Array(m).fill(0); let x = v; for (let i = 0; i < m; i++) { a[i] = x % p; x = Math.floor(x / p); } return a; }
  function toInt(a) { let v = 0; for (let i = m - 1; i >= 0; i--) v = v * p + a[i]; return v; }
  function polymulRaw(a, b) {
    const r = new Array(a.length + b.length - 1).fill(0);
    for (let i = 0; i < a.length; i++) if (a[i]) for (let j = 0; j < b.length; j++) if (b[j]) r[i + j] = (r[i + j] + a[i] * b[j]) % p;
    for (let i = r.length - 1; i >= m; i--) {
      const t = r[i] % p; r[i] = 0;
      if (t) for (let j = 0; j < m; j++) r[i - m + j] = (r[i - m + j] - t * mod[j] + p * p) % p;
    }
    while (r.length > m) r.pop();
    return r;
  }
  const q1 = q;
  const addT = new Int32Array(q1 * q1), mulT = new Int32Array(q1 * q1);
  for (let a = 0; a < q1; a++) for (let b = 0; b < q1; b++) {
    const pa = toPoly(a), pb = toPoly(b);
    addT[a * q1 + b] = toInt(pa.map((x, i) => (x + pb[i]) % p));
    mulT[a * q1 + b] = toInt(polymulRaw(pa, pb));
  }
  let prim = -1;
  for (let c = 1; c < q1; c++) {
    let o = 1, x = c;
    while (x !== 1) { x = mulT[x * q1 + c]; o++; if (o > q1) break; }
    if (o === q1 - 1) { prim = c; break; }
  }
  if (prim < 0) throw new Error('no primitive');
  return {
    p, m, size: q1, poly, prim,
    add: (a, b) => addT[a * q1 + b],
    sub: (a, b) => { const pa = toPoly(a), pb = toPoly(b); return toInt(pa.map((x, i) => (x - pb[i] + p) % p)); },
    mul: (a, b) => mulT[a * q1 + b],
    inv: (a) => { for (let x = 1; x < q1; x++) if (mulT[a * q1 + x] === 1) return x; throw new Error('inv0'); },
  };
}

  function primOf(F) {
    const q = F.size;
    for (let c = 1; c < q; c++) {
      let o = 1, x = c;
      while (x !== 1) { x = F.mul(x, c); o++; if (o > q) break; }
      if (o === q - 1) return c;
    }
    throw new Error('no primitive');
  }

function buildPGL(F) {
  const q = F.size, N = q + 1;
  const els = [];
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    if (a !== 0) { if (a !== 1) continue; }
    else if (b !== 0) { if (b !== 1) continue; }
    else if (c !== 0) { if (c !== 1) continue; }
    else { if (d !== 1) continue; if (a === 0 && b === 0 && c === 0) continue; }
    if (F.sub(F.mul(a, d), F.mul(b, c)) === 0) continue;
    els.push([a, b, c, d]);
  }
  const gorder = els.length;
  const expect = q * (q * q - 1);
  if (gorder !== expect) throw new Error('wrong |G| ' + gorder + ' expect ' + expect);
  const perm = new Int32Array(gorder * N);
  const fp = new Int32Array(gorder);
  for (let i = 0; i < gorder; i++) {
    const [a, b, c, d] = els[i];
    for (let x = 0; x < q; x++) {
      const num = F.add(F.mul(a, x), b);
      const den = F.add(F.mul(c, x), d);
      perm[i * N + x] = (den === 0) ? q : F.mul(num, F.inv(den));
    }
    perm[i * N + q] = (c === 0) ? q : F.mul(a, F.inv(c));
    let f = 0; for (let x = 0; x < N; x++) if (perm[i * N + x] === x) f++;
    fp[i] = f;
    if (!(a === 1 && b === 0 && c === 0 && d === 1) && f > 2) { if (process.env.DBG) { console.error('fp>2 at', i, els[i], 'fp', f, 'imgs', Array.from({length:N},(_,x)=>perm[i*N+x]).join(',')); } else throw new Error('fp>2 for nonidentity'); }
  }
  return { els, perm, gorder, N, q, fp };
}

function census(p, m) {
  const F = makeField(p, m);
  const G = buildPGL(F);
  const { perm, gorder, N, q, fp } = G;
  const K = 7;
  const C = [];
  for (let n = 0; n <= N; n++) { C.push(new Float64Array(K + 2)); for (let k = 0; k <= K + 1; k++) { if (k === 0 || k === n) C[n][k] = 1; else if (k > n) C[n][k] = 0; else C[n][k] = C[n - 1][k - 1] + C[n - 1][k]; } }
  const total = C[N][K];
  function findPerm(a, b, c, d) {
    for (let i = 0; i < gorder; i++) { const [A, B, Cc, D] = G.els[i]; if (A === a && B === b && Cc === c && D === d) return i; }
    throw new Error('gen not found');
  }
  const prim = primOf(F);
  const gens = [findPerm(1, 1, 0, 1), findPerm(1, 0, 0, F.inv(prim)), findPerm(0, 1, 1, 0)];
  // generator sufficiency: orbit of ordered 7-tuple must be gorder
  {
    const t = [0, 1, 2, 3, 4, 5, 6];
    const seen = new Set([t.join(',')]);
    const st = [t];
    while (st.length) {
      const cur = st.pop();
      for (const gi of gens) {
        const nx = cur.map(x => perm[gi * N + x]);
        const key = nx.join(',');
        if (!seen.has(key)) { seen.add(key); st.push(nx); }
      }
    }
    if (seen.size !== gorder) throw new Error('gens insufficient ' + seen.size + '/' + gorder);
  }
  const visited = new Uint8Array(total);
  const sbuf = new Int32Array(K);
  let orbits = 0, ptr = 0, maxSize = 0;
  const stabHist = new Map();
  const nontrivial = [];
  while (true) {
    while (ptr < total && visited[ptr]) ptr++;
    if (ptr >= total) break;
    const stack = [ptr]; visited[ptr] = 1;
    let size = 0;
    while (stack.length) {
      const r = stack.pop(); size++;
      let rem = r, prev = N;
      for (let i = K - 1; i >= 0; i--) {
        let lo = i, hi = prev - 1;
        while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (C[mid][i + 1] <= rem) lo = mid; else hi = mid - 1; }
        sbuf[i] = lo; rem -= C[lo][i + 1]; prev = lo;
      }
      for (const gi of gens) {
        const o0 = perm[gi * N + sbuf[0]], o1 = perm[gi * N + sbuf[1]], o2 = perm[gi * N + sbuf[2]], o3 = perm[gi * N + sbuf[3]], o4 = perm[gi * N + sbuf[4]], o5 = perm[gi * N + sbuf[5]], o6 = perm[gi * N + sbuf[6]];
        const out = [o0, o1, o2, o3, o4, o5, o6].sort((x, y) => x - y);
        let r2 = 0; for (let i = 0; i < K; i++) r2 += C[out[i]][i + 1];
        if (!visited[r2]) { visited[r2] = 1; stack.push(r2); }
      }
    }
    orbits++;
    if (size > maxSize) maxSize = size;
    if (gorder % size !== 0) throw new Error('stab not integer');
    const stab = gorder / size;
    stabHist.set(stab, (stabHist.get(stab) || 0) + 1);
    if (stab > 1) nontrivial.push({ rep: ptr, orbitSize: size, stab });
  }
  let bsum = 0;
  {
    // fixed 7-subsets of element i = #unions of whole cycles of total length 7 (DP over cycle lengths)
    const dp = new Float64Array(K + 1);
    const seen = new Uint8Array(N), stack = [];
    for (let i = 0; i < gorder; i++) {
      dp.fill(0); dp[0] = 1;
      seen.fill(0);
      for (let x = 0; x < N; x++) {
        if (seen[x]) continue;
        let len = 0, y = x;
        while (!seen[y]) { seen[y] = 1; y = perm[i * N + y]; len++; }
        // knapsack update
        for (let s = K - len; s >= 0; s--) if (dp[s]) dp[s + len] += dp[s];
      }
      bsum += dp[K];
    }
  }
  const burnside = bsum / gorder;
  if (Math.abs(burnside - orbits) > 1e-6) throw new Error('burnside mismatch ' + burnside + ' vs ' + orbits);
  return { p, m, q, gorder, N, total, orbits, burnside, maxSize, stabHist: [...stabHist.entries()].sort((a, b) => b[0] - a[0]), nontrivial };
}

const [p, m] = [parseInt(process.argv[2]), parseInt(process.argv[3])];
const res = census(p, m);
fs.writeFileSync(process.argv[4], JSON.stringify(res));
console.log('q=' + res.q, 'orbits=' + res.orbits, 'burnsideOK', 'stabHist=' + JSON.stringify(res.stabHist));

