// w82 witness: per-type PSL-splitting witnesses at larger q.
// For each (q, type): build a canonical set S of the given type, compute the
// full PGL stabilizer K by streaming every normalized matrix (lazy per-point
// images), check |K|, check K <= PSL membership (det square), and compare with
// the closed-form Delta conditions:
//   T1: split always; C3: always; C2/D5/D14: q=1 mod 4; C6: 12|q-1;
//   S3 (char3): q=1 mod 4; F42 (char7): 12|q-1; char 2: never splits (PSL=PGL).
// For small q also BFS the PSL orbit of S and check its size = |G|/(2|K|) or |G|/|K|.
const fs = require('fs');
const src = fs.readFileSync('w82.js', 'utf8');
const cut = src.indexOf('// ---- closed forms');
eval(src.slice(0, cut) + ';globalThis.MF=makeField;globalThis.PO=primOf;globalThis.SQ=squaresOf;');

function streamElems(F, visit) {
  const q = F.size, N = q + 1;
  const invT = new Int32Array(q); for (let a = 1; a < q; a++) invT[a] = F.inv(a);
  const mkImgAt = (a, b, c, d) => (x) => {
    if (x === q) return (c === 0) ? q : F.mul(a, invT[c]);
    const den = F.add(F.mul(c, x), d);
    return (den === 0) ? q : F.mul(F.add(F.mul(a, x), b), invT[den]);
  };
  for (let a = 1; a < q; a++) for (let b = 0; b < q; b++) visit(a, b, 0, 1, a, mkImgAt(a, b, 0, 1));
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let d = 0; d < q; d++) {
    const D = F.sub(F.mul(a, d), b);
    if (D === 0) continue;
    visit(a, b, 1, d, D, mkImgAt(a, b, 1, d));
  }
}
function fullPerm(imgAt, N) { const img = new Int32Array(N); for (let x = 0; x < N; x++) img[x] = imgAt(x); return img; }
function ordFp(img, N) {
  const seen = new Uint8Array(N); let ord = 1, fp = 0;
  for (let x = 0; x < N; x++) {
    if (seen[x]) continue;
    let len = 0, y = x;
    while (!seen[y]) { seen[y] = 1; y = img[y]; len++; }
    ord = ord * len / gcd(ord, len);
    if (len === 1) fp++;
  }
  return [ord, fp];
}
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }
function findElem(F, ord, fp) {
  let res = null;
  streamElems(F, (a, b, c, d, D, imgAt) => {
    if (res) return;
    const [o, f] = ordFp(fullPerm(imgAt, F.size + 1), F.size + 1);
    if (o === ord && f === fp) res = fullPerm(imgAt, F.size + 1);
  });
  if (!res) throw new Error('no elem ord=' + ord + ' fp=' + fp + ' q=' + F.size);
  return res;
}
function cyclesOf(img, N, len) {
  const seen = new Uint8Array(N); const res = [];
  for (let x = 0; x < N; x++) {
    if (seen[x]) continue;
    let y = x, l = 0; const cyc = [];
    while (!seen[y]) { seen[y] = 1; cyc.push(y); y = img[y]; l++; }
    if (l === len) res.push(cyc);
  }
  return res;
}
function stabScan(F, S) {
  const q = F.size, N = q + 1; const sq = SQ(F);
  const inS = new Uint8Array(N); for (const x of S) inS[x] = 1;
  const stab = [];
  streamElems(F, (a, b, c, d, D, imgAt) => {
    let ok = true;
    for (const x of S) if (!inS[imgAt(x)]) { ok = false; break; }
    if (ok) stab.push({ a, b, c, d, D, psl: !!sq[D], img: fullPerm(imgAt, N) });
  });
  return stab;
}
function run(p, m, name, buildS, expOrder, predSplit) {
  const F = MF(p, m);
  const q = F.size;
  const S = buildS(F);
  const stab = stabScan(F, S);
  const kInPSL = stab.every(s => s.psl);
  const ordMult = {};
  for (const s of stab) { const [o] = ordFp(s.img, q + 1); ordMult[o] = (ordMult[o] || 0) + 1; }
  const char2 = p === 2;
  const okOrder = stab.length === expOrder;
  const okMem = char2 ? (predSplit === false) : (kInPSL === predSplit);
  let okOrbit = true, orbitInfo = 'orbit-skipped';
  if (stab.length > 1 && !char2 && q <= 83) {
    const find = (a, b, c, d) => { let r = null; streamElems(F, (a2, b2, c2, d2, D, imgAt) => { if (r) return; if (a2 === a && b2 === b && c2 === c && d2 === d) r = fullPerm(imgAt, q + 1); }); if (!r) throw new Error('gen'); return r; };
    const prim = PO(F); const g2 = F.mul(prim, prim);
    const gens = [find(1, 1, 0, 1), find(0, F.sub(0, 1), 1, 0), find(g2, 0, 0, 1)];
    const key = (arr) => arr.join(',');
    const start = S.slice().sort((x, y) => x - y);
    const seen = new Set([key(start)]); const st = [start];
    while (st.length) {
      const cur = st.pop();
      for (const g of gens) {
        const nx = cur.map(x => g[x]).sort((x, y) => x - y);
        const k = key(nx);
        if (!seen.has(k)) { seen.add(k); st.push(nx); }
      }
    }
    const G = q * (q * q - 1);
    const expSize = kInPSL ? G / (2 * stab.length) : G / stab.length;
    okOrbit = seen.size === expSize;
    orbitInfo = 'orbit=' + seen.size + ' exp=' + expSize;
  }
  const ok = okOrder && okMem && okOrbit;
  fs.writeSync(1, 'q=' + q + ' ' + name + ': |K|=' + stab.length + ' (exp ' + expOrder + ') orders=' + JSON.stringify(ordMult) + ' K<=PSL=' + kInPSL + ' predSplit=' + predSplit + ' ' + orbitInfo + ' ' + (ok ? 'PASS' : 'FAIL') + '\n');
  return ok;
}
let fails = 0, total = 0;
function T(p, m, name, buildS, eo, ps) { total++; if (!run(p, m, name, buildS, eo, ps)) fails++; }

// --- q=37 (1 mod 4; 12 | 36) ---
T(37, 1, 'C6-split', (F) => { const e = findElem(F, 6, 2); const cyc = cyclesOf(e, F.size + 1, 6); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], fx[0]]; }, 6, true);
T(37, 1, 'C3-split', (F) => { const e = findElem(F, 3, 2); const cyc = cyclesOf(e, F.size + 1, 3); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], ...cyc[1], fx[0]]; }, 3, true);
T(37, 1, 'C2-split', (F) => { const e = findElem(F, 2, 2); const cyc = cyclesOf(e, F.size + 1, 2); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fx[0]]; }, 2, true);
// --- q=41 (1 mod 4; 7|42 nonsplit D14) ---
T(41, 1, 'D14ns-split', (F) => { const e = findElem(F, 7, 0); const cyc = cyclesOf(e, F.size + 1, 7); return cyc[0]; }, 14, true);
T(41, 1, 'D5-split', (F) => { const e = findElem(F, 5, 2); const cyc = cyclesOf(e, F.size + 1, 5); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], fx[0], fx[1]]; }, 10, true);
T(41, 1, 'C2-split', (F) => { const e = findElem(F, 2, 2); const cyc = cyclesOf(e, F.size + 1, 2); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fx[0]]; }, 2, true);
// --- q=43 (3 mod 4; 7|42 split D14) ---
T(43, 1, 'D14sp-nosplit', (F) => { const e = findElem(F, 7, 2); const cyc = cyclesOf(e, F.size + 1, 7); return cyc[0]; }, 14, false);
T(43, 1, 'C3-split', (F) => { const e = findElem(F, 3, 2); const cyc = cyclesOf(e, F.size + 1, 3); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], ...cyc[1], fx[0]]; }, 3, true);
T(43, 1, 'C2-nosplit', (F) => { const e = findElem(F, 2, 2); const cyc = cyclesOf(e, F.size + 1, 2); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fx[0]]; }, 2, false);
// --- q=47 (3 mod 4) ---
T(47, 1, 'C2-nosplit', (F) => { const e = findElem(F, 2, 2); const cyc = cyclesOf(e, F.size + 1, 2); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fx[0]]; }, 2, false);
// --- q=49 (char 7, f even, 1 mod 4) ---
T(7, 2, 'F42-split', (F) => [0, 1, 2, 3, 4, 5, 6], 42, true);
T(7, 2, 'C3-split', (F) => {
  for (let k = 0; k < 60; k++) {
    let got = null; let cnt = 0;
    streamElems(F, (a, b, c, d, D, imgAt) => { if (got || cnt > k) return; const [o, f] = ordFp(fullPerm(imgAt, F.size + 1), F.size + 1); if (o === 3 && f === 2) { if (cnt === k) got = fullPerm(imgAt, F.size + 1); cnt++; } });
    if (!got) break;
    const cyc = cyclesOf(got, F.size + 1, 3); const fx = []; for (let x = 0; x <= F.size; x++) if (got[x] === x) fx.push(x);
    for (let a2 = 0; a2 < 2; a2++) for (let u = 0; u < cyc.length; u++) for (let v = u + 1; v < cyc.length; v++) {
      const S = [...cyc[u], ...cyc[v], fx[a2]];
      if (!S.every(x => x < 7)) return S;
    }
  }
  throw new Error('no generic C3');
}, 3, true);
// --- q=64 (char 2): no split ever ---
T(2, 6, 'D14-char2-nosplit', (F) => { const e = findElem(F, 7, 2); const cyc = cyclesOf(e, F.size + 1, 7); return cyc[0]; }, 14, false);
T(2, 6, 'C2-char2-nosplit', (F) => { const e = findElem(F, 2, 1); const cyc = cyclesOf(e, F.size + 1, 2); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fx[0]]; }, 2, false);
// --- q=81 (char 3, 1 mod 4) ---
T(3, 4, 'S3-split', (F) => { const cos = (a) => [a, F.add(a, 1), F.add(a, 2)]; return [F.size, ...cos(4), ...cos(10)]; }, 6, true);
T(3, 4, 'D5-split', (F) => { const e = findElem(F, 5, 2); const cyc = cyclesOf(e, F.size + 1, 5); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], fx[0], fx[1]]; }, 10, true);
T(3, 4, 'C2-split', (F) => { const e = findElem(F, 2, 2); const cyc = cyclesOf(e, F.size + 1, 2); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fx[0]]; }, 2, true);
// --- q=83 (3 mod 4; 7|84 nonsplit D14) ---
T(83, 1, 'D14ns-nosplit', (F) => { const e = findElem(F, 7, 0); const cyc = cyclesOf(e, F.size + 1, 7); return cyc[0]; }, 14, false);
T(83, 1, 'C2-nosplit', (F) => { const e = findElem(F, 2, 2); const cyc = cyclesOf(e, F.size + 1, 2); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fx[0]]; }, 2, false);
// --- q=97 (1 mod 4; 12|96 C6 split) ---
T(97, 1, 'C6-split', (F) => { const e = findElem(F, 6, 2); const cyc = cyclesOf(e, F.size + 1, 6); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], fx[0]]; }, 6, true);
// --- q=113 (1 mod 4; 7|112 split D14) ---
T(113, 1, 'D14sp-split', (F) => { const e = findElem(F, 7, 2); const cyc = cyclesOf(e, F.size + 1, 7); return cyc[0]; }, 14, true);
// --- q=121 (1 mod 4) ---
T(11, 2, 'C2-split', (F) => { const e = findElem(F, 2, 2); const cyc = cyclesOf(e, F.size + 1, 2); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fx[0]]; }, 2, true);
// --- q=125 (char 5, 1 mod 4) ---
T(5, 3, 'C2-split', (F) => { const e = findElem(F, 2, 2); const cyc = cyclesOf(e, F.size + 1, 2); const fx = []; for (let x = 0; x <= F.size; x++) if (e[x] === x) fx.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fx[0]]; }, 2, true);
// --- q=243 (char 3, 3 mod 4): S3-nosplit ---
T(3, 5, 'S3-nosplit', (F) => { const cos = (a) => [a, F.add(a, 1), F.add(a, 2)]; return [F.size, ...cos(4), ...cos(10)]; }, 6, false);
// --- q=343 (char 7, f odd, 3 mod 4): F42-nosplit ---
T(7, 3, 'F42-nosplit', (F) => [0, 1, 2, 3, 4, 5, 6], 42, false);

fs.writeSync(1, 'witness total=' + total + ' fails=' + fails + '\n');