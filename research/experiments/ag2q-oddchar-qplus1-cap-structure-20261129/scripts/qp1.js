const FIELD_TABLE = {
  3:  { p: 3,  e: 1, poly: null },
  5:  { p: 5,  e: 1, poly: null },
  7:  { p: 7,  e: 1, poly: null },
  9:  { p: 3,  e: 2, poly: [1, 0] },   // modulus t^2 + 1: t^2 = -1 (low coeffs of non-leading part)
  11: { p: 11, e: 1, poly: null },
  13: { p: 13, e: 1, poly: null },
  25: { p: 5,  e: 2, poly: [2, 0] },   // modulus t^2 + 2: t^2 = -2
};
function makeField(q) {
  const t = FIELD_TABLE[q];
  if (!t) throw new Error('unsupported q ' + q);
  const { p, e, poly } = t;
  const digits = (a) => { const d = []; for (let i = 0; i < e; i++) d.push(Math.floor(a / Math.pow(p, i)) % p); return d; };
  const fromDigits = (d) => d.reduce((s, di, i) => s + di * Math.pow(p, i), 0);
  const add = (a, b) => { const da = digits(a), db = digits(b); return fromDigits(da.map((x, i) => (x + db[i]) % p)); };
  const neg = (a) => { const da = digits(a); return fromDigits(da.map((x) => (x ? p - x : 0))); };
  const sub = (a, b) => add(a, neg(b));
  function polymul(A, B) {
    const C = new Array(2 * e - 1).fill(0);
    for (let i = 0; i < e; i++) for (let j = 0; j < e; j++) C[i + j] = (C[i + j] + A[i] * B[j]) % p;
    if (e === 1) return [C[0] % p];
    for (let d = C.length - 1; d >= e; d--) {
      const c = C[d]; if (!c) continue;
      for (let i = 0; i < e; i++) {
        const mi = poly[i] ? (p - poly[i]) % p : 0;   // t^e = -(low part)
        C[d - e + i] = (C[d - e + i] + c * mi) % p;
      }
      C[d] = 0;
    }
    return C.slice(0, e);
  }
  const mulT = new Array(q);
  for (let a = 0; a < q; a++) { mulT[a] = new Array(q).fill(0); for (let b = 0; b < q; b++) mulT[a][b] = fromDigits(polymul(digits(a), digits(b))); }
  const mul = (a, b) => mulT[a][b];
  const invT = new Array(q).fill(-1);
  for (let a = 1; a < q; a++) for (let b = 1; b < q; b++) if (mulT[a][b] === 1) { invT[a] = b; break; }
  for (let a = 1; a < q; a++) if (invT[a] < 0) throw new Error('field inversion failed a=' + a);
  const inv = (a) => { if (invT[a] < 0) throw new Error('inv(0)'); return invT[a]; };
  const div = (a, b) => mul(a, inv(b));
  const sqSet = new Set(); for (let a = 0; a < q; a++) sqSet.add(mulT[a][a]);
  return { q, p, e, add, sub, neg, mul, div, inv, sq: (a) => mulT[a][a], isSquare: (a) => sqSet.has(a) };
}
function makePG(F) {
  const q = F.q, N = q * q + q + 1;
  const pts = new Array(N);
  for (let y = 0; y < q; y++) for (let x = 0; x < q; x++) pts[y * q + x] = [x, y, 1];
  for (let m = 0; m < q; m++) pts[q * q + m] = [1, m, 0];
  pts[q * q + q] = [0, 1, 0];
  const onLine = (L, id) => F.add(F.add(F.mul(L[0], pts[id][0]), F.mul(L[1], pts[id][1])), F.mul(L[2], pts[id][2])) === 0;
  function normLine(L) {
    for (let i = 0; i < 3; i++) if (L[i] !== 0) { const iv = F.inv(L[i]); return [F.mul(L[0], iv), F.mul(L[1], iv), F.mul(L[2], iv)]; }
    throw new Error('zero line');
  }
  const cache = new Map();
  function lineOf(a, b) {
    const k = a + ',' + b;
    if (!cache.has(k)) {
      const A = pts[a], B = pts[b];
      const L = normLine([
        F.sub(F.mul(A[1], B[2]), F.mul(A[2], B[1])),
        F.sub(F.mul(A[2], B[0]), F.mul(A[0], B[2])),
        F.sub(F.mul(A[0], B[1]), F.mul(A[1], B[0])),
      ]);
      const pl = []; for (let i = 0; i < N; i++) if (onLine(L, i)) pl.push(i);
      if (pl.length !== q + 1) throw new Error('line size ' + pl.length);
      cache.set(k, pl);
    }
    return cache.get(k);
  }
  return { q, N, pts, lineOf };
}
function conicCensus(F, PG) {
  const q = F.q, N = PG.N;
  const forms = Math.pow(F.p, 6 * F.e);
  const conics = new Map();
  let nFormNonzero = 0, nFormQ1 = 0;
  for (let f = 0; f < forms; f++) {
    const C = [0, 0, 0, 0, 0, 0].map((_, i) => Math.floor(f / Math.pow(q, i)) % q);
    if (C.every((c) => c === 0)) continue;
    nFormNonzero++;
    const ids = [];
    for (let i = 0; i < N; i++) {
      const [X, Y, Z] = PG.pts[i];
      const v = [F.mul(C[0], F.mul(X, X)), F.mul(C[1], F.mul(Y, Y)), F.mul(C[2], F.mul(Z, Z)),
        F.mul(C[3], F.mul(X, Y)), F.mul(C[4], F.mul(X, Z)), F.mul(C[5], F.mul(Y, Z))].reduce((x, y) => F.add(x, y), 0);
      if (v === 0) ids.push(i);
    }
    if (ids.length !== q + 1) continue;
    nFormQ1++;
    const st = new Set(ids);
    let arc = true;
    for (let i = 0; i < ids.length && arc; i++) for (let j = i + 1; j < ids.length && arc; j++) {
      let n = 0; for (const w of PG.lineOf(ids[i], ids[j])) { if (st.has(w)) n++; if (n >= 3) { arc = false; break; } }
    }
    if (!arc) continue;
    let mask = 0n; for (const id of ids) mask |= 1n << BigInt(id);
    const key = ids.join(',');
    if (!conics.has(key)) conics.set(key, { ids, mask });
  }
  const perT = [0, 0, 0];
  for (const { ids } of conics.values()) { let t = 0; for (const id of ids) if (id >= q * q) t++; perT[t]++; }
  // double-counting identities (machine-checked): sumT = (q+1)*conics*(q+1)/N;
  // n2 = C(q+1,2)*conics*C(q+1,2)/C(N,2); uniform through-point / through-pair counts
  const nConics = conics.size;
  const sumT = perT[1] + 2 * perT[2];
  const idSumT = (q + 1) * nConics * (q + 1) / N;
  const idN2 = (q + 1) * q / 2 * (nConics * (q + 1) * q / 2 / (N * (N - 1) / 2));
  const list = [...conics.values()];
  const throughP = (pid) => list.filter((c) => c.ids.includes(pid)).length;
  const throughPair = (i, j) => list.filter((c) => c.ids.includes(i) && c.ids.includes(j)).length;
  return {
    q, nFormNonzero, nFormQ1, nConics, perT,
    identities: {
      sumT, idSumT, sumT_ok: sumT === idSumT,
      n2: perT[2], idN2, n2_ok: perT[2] === idN2,
      throughPoint0: throughP(0), throughInfFirst: throughP(q * q),
      throughPair0_1: throughPair(0, 1), throughInfPair: throughPair(q * q, q * q + 1),
    },
    conics: list,
  };
}
function makeAG(F) {
  const q = F.q;
  const dirLines = [];
  for (let d = 0; d <= q; d++) {
    const arr = [];
    for (let c = 0; c < q; c++) {
      const pts = [];
      if (d === 0) { for (let y = 0; y < q; y++) pts.push(y * q + c); }
      else { const s = d - 1; for (let x = 0; x < q; x++) pts.push(F.add(F.mul(s, x), c) * q + x); }
      arr.push(pts);
    }
    dirLines.push(arr);
  }
  function isCap(S) {
    for (let d = 0; d <= q; d++) for (let c = 0; c < q; c++) {
      let n = 0; const L = dirLines[d][c];
      for (let i = 0; i < L.length; i++) { if (S.has(L[i])) { n++; if (n >= 3) return false; } }
    }
    return true;
  }
  function uOf(S) { // K1418 definition: direction decided iff some line of the direction is a secant
    let u = 0;
    for (let d = 0; d <= q; d++) {
      let decided = false;
      for (let c = 0; c < q && !decided; c++) {
        let n = 0; const L = dirLines[d][c];
        for (let i = 0; i < L.length; i++) { if (S.has(L[i])) { n++; if (n >= 2) { decided = true; break; } } }
      }
      if (!decided) u++;
    }
    return u;
  }
  const Dof = (S) => q + 1 - uOf(S);
  function isComplete(S) {
    const secantLines = new Set();
    const arr = [...S];
    for (let i = 0; i < arr.length; i++) for (let j = i + 1; j < arr.length; j++) {
      const p = arr[i], r = arr[j];
      const x1 = p % q, y1 = Math.floor(p / q), x2 = r % q, y2 = Math.floor(r / q);
      let id;
      if (x1 === x2) id = x1;
      else { const s = F.div(F.sub(y2, y1), F.sub(x2, x1)); const b = F.sub(y1, F.mul(s, x1)); id = (s + 1) * q + b; }
      secantLines.add(id);
    }
    for (let pt = 0; pt < q * q; pt++) {
      if (S.has(pt)) continue;
      const x = pt % q, y = Math.floor(pt / q);
      let blocked = false;
      for (let d = 0; d <= q && !blocked; d++) {
        let c;
        if (d === 0) c = x; else { const s = d - 1; c = F.sub(y, F.mul(s, x)); }
        if (secantLines.has(d * q + c)) blocked = true;
      }
      if (!blocked) return false;
    }
    return true;
  }
  return { q, dirLines, isCap, uOf, Dof, isComplete };
}
// ---------- K1423: size-(q+1) cap structure + AG(2,5) full per-size census ----------
function census5() {
  const F = makeField(5), AG = makeAG(F), PG = makePG(F), q = 5;
  const nPts = q * q;
  const cen = conicCensus(F, PG);
  // affine mask of each conic's AG-section, by type
  const secMasks = { 0: [], 1: [], 2: [] };
  for (const c of cen.conics) {
    let m = 0n; let t = 0;
    for (const id of c.ids) { if (id < nPts) m |= 1n << BigInt(id); else t++; }
    secMasks[t].push(m);
  }
  const perSize = {};
  const idx = Array.from({ length: nPts }, (_, i) => i);
  const combos = (arr, k, cb) => { const rec = (start, cur) => { if (cur.length === k) { cb(cur.slice()); return; } for (let i = start; i <= arr.length - (k - cur.length); i++) { cur.push(arr[i]); rec(i + 1, cur); cur.pop(); } }; rec(0, []); };
  let s6secEq = 0, s6inConic = 0; const s6joint = {}; const s6witness = [];
  for (let k = 1; k <= 6; k++) {
    perSize[k] = { caps: 0, complete: 0, uHist: {} };
    combos(idx, k, (c) => {
      const S = new Set(c);
      if (!AG.isCap(S)) return;
      perSize[k].caps++;
      const u = AG.uOf(S); perSize[k].uHist[u] = (perSize[k].uHist[u] || 0) + 1;
      const comp = AG.isComplete(S);
      if (comp) perSize[k].complete++;
      if (k === 6) {
        let m = 0n; for (const p of c) m |= 1n << BigInt(p);
        const key = u + ',' + (comp ? 1 : 0); s6joint[key] = (s6joint[key] || 0) + 1;
        if (secMasks[0].some((sm) => sm === m)) s6secEq++;
        if (secMasks[0].concat(secMasks[1], secMasks[2]).some((sm) => (sm & m) === m)) s6inConic++;
        if (s6witness.length < 20) s6witness.push({ pts: c, u, complete: comp });
      }
    });
  }
  return {
    q, perSize,
    size6: { joint: s6joint, externalSectionEqual: s6secEq, inAnyConic: s6inConic, witnesses: s6witness },
    pgConics: { nConics: cen.nConics, perT: cen.perT },
  };
}

// DFS over AG(2,7) size-8 caps (q+1)
function dfs8() {
  const F = makeField(7), AG = makeAG(F), PG = makePG(F), q = 7;
  const nPts = q * q;
  const lineMask = [];
  for (let u = 0; u < nPts; u++) {
    lineMask.push(new Array(nPts).fill(0n));
    for (let v = 0; v < nPts; v++) {
      if (u === v) continue;
      let m = 0n; for (const w of PG.lineOf(u, v)) if (w < nPts) m |= 1n << BigInt(w);
      lineMask[u][v] = m;
    }
  }
  const cen = conicCensus(F, PG);
  const secMasks = { 0: [], 1: [], 2: [] };
  for (const c of cen.conics) {
    let m = 0n; let t = 0;
    for (const id of c.ids) { if (id < nPts) m |= 1n << BigInt(id); else t++; }
    secMasks[t].push(m);
  }
  let total = 0, secEq = 0, completeCount = 0; const joint = {}; const uHist = {};
  const caps = [];
  const rec = (start, cur, blocked) => {
    if (cur.length === q + 1) {
      total++;
      const S = new Set(cur);
      const u = AG.uOf(S); uHist[u] = (uHist[u] || 0) + 1;
      const comp = AG.isComplete(S); if (comp) completeCount++;
      const key = u + ',' + (comp ? 1 : 0); joint[key] = (joint[key] || 0) + 1;
      let m = 0n; for (const p of cur) m |= 1n << BigInt(p);
      if (secMasks[0].some((sm) => sm === m)) secEq++;
      if (caps.length < 40) caps.push({ pts: cur.slice(), u, complete: comp });
      return;
    }
    for (let p = start; p < nPts; p++) {
      const bit = 1n << BigInt(p);
      if (blocked & bit) continue;
      let nb = blocked;
      for (const r of cur) nb |= lineMask[r][p];
      cur.push(p); rec(p + 1, cur, nb); cur.pop();
    }
  };
  for (let w0 = 0; w0 <= nPts - (q + 1); w0++) { rec(w0 + 1, [w0], 1n << BigInt(w0)); }
  return { q, totalSize8Caps: total, joint, uHist, externalSectionEqual: secEq, completeCount, witnesses: caps,
    pgConics: { nConics: cen.nConics, perT: cen.perT } };
}

function writeOut(name, obj) {
  const dir = require('path').join(__dirname, '..', 'out');
  require('fs').mkdirSync(dir, { recursive: true });
  require('fs').writeFileSync(require('path').join(dir, name), JSON.stringify(obj, null, 1) + '\n');
  console.log('wrote out/' + name);
}

const mode = process.argv[2];
if (mode === 'census5') { writeOut('census5.json', census5()); }
else if (mode === 'dfs8') { writeOut('dfs8.json', dfs8()); }
else if (mode === 'all') { writeOut('census5.json', census5()); writeOut('dfs8.json', dfs8()); }
else { console.error('modes: census5 | dfs8 | all'); process.exit(1); }
