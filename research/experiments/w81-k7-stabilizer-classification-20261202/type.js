// w81 typing: for each nontrivial orbit rep from census outputs, compute the full
// stabilizer subgroup: element orders, fixed-point profile of members, and the
// partition of the 7 points into K-orbits. Emits typed JSON.
const fs = require('fs');
const src = fs.readFileSync('census.js', 'utf8');
// reuse makeField/buildPGL/primOf by eval'ing everything except the main driver
const cut = src.indexOf('function census(');
eval(src.slice(0, cut) + ';globalThis.MF=makeField;globalThis.BP=buildPGL;globalThis.PO=primOf;');

function typeOf(order, ordMult, pattern) {
  const om = JSON.stringify(ordMult);
  const m = (n) => (ordMult[n] || 0);
  if (order === 2) return 'C2';
  if (order === 3) return 'C3';
  if (order === 4) return m(2) === 1 ? 'C4' : 'V4';
  if (order === 5) return 'C5';
  if (order === 6) return m(2) === 3 && m(3) === 2 ? 'S3' : (m(6) === 2 ? 'C6' : 'S6?');
  if (order === 7) return 'C7';
  if (order === 8) return 'D8/C8/Q8';
  if (order === 10) return m(2) === 5 && m(5) === 4 ? 'D5' : (m(10) === 4 ? 'C10' : 'D10?');
  if (order === 12) return m(2) === 3 && m(3) === 8 ? 'A4' : (m(4) === 2 && m(6) === 2 ? 'D12(dih6)' : (m(12) ? 'C12' : 'C2xC6?'));
  if (order === 14) return m(2) === 7 && m(7) === 6 ? 'D14' : (m(14) === 6 ? 'C14' : 'D14?');
  if (order === 16) return 'C16/D16/etc';
  if (order === 20) return m(2) === 5 && m(4) === 10 && m(5) === 4 ? 'F20' : 'C20/D10xC2?';
  if (order === 21) return m(3) === 14 && m(7) === 6 ? 'F21' : 'C21?';
  if (order === 24) return m(2) === 9 && m(3) === 8 && m(4) === 6 ? 'S4' : 'C24/SL23?';
  if (order === 42) return m(2) === 7 && m(3) === 14 && m(6) === 14 && m(7) === 6 ? 'F42(AGL17)' : 'PGL27pt?';
  if (order === 168) return m(2) === 21 && m(3) === 56 && m(4) === 42 && m(7) === 48 ? 'PSL27' : 'PGL27';
  if (order === 336) return 'PGL(2,7)';
  return 'OTHER';
}

function unrank(r, C, N, K) {
  const s = new Int32Array(K);
  let rem = r, prev = N;
  for (let i = K - 1; i >= 0; i--) {
    let lo = i, hi = prev - 1;
    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (C[mid][i + 1] <= rem) lo = mid; else hi = mid - 1; }
    s[i] = lo; rem -= C[lo][i + 1]; prev = lo;
  }
  return s;
}

const [p, m, file] = [parseInt(process.argv[2]), parseInt(process.argv[3]), process.argv[4]];
const res = JSON.parse(fs.readFileSync(file, 'utf8'));
const F = MF(p, m);
const G = BP(F);
const { perm, gorder, N, q } = G;
const K = 7;
const C = [];
for (let n = 0; n <= N; n++) { C.push(new Float64Array(K + 2)); for (let k = 0; k <= K + 1; k++) { if (k === 0 || k === n) C[n][k] = 1; else if (k > n) C[n][k] = 0; else C[n][k] = C[n - 1][k - 1] + C[n - 1][k]; } }

// element orders (via perm cycles) and fp
const eOrd = new Int32Array(gorder), eFp = new Int32Array(gorder);
for (let i = 0; i < gorder; i++) {
  const seen = new Uint8Array(N);
  let ord = 1;
  for (let x = 0; x < N; x++) {
    if (seen[x]) continue;
    let len = 0, y = x;
    while (!seen[y]) { seen[y] = 1; y = perm[i * N + y]; len++; }
    ord = ord * len / gcd(ord, len);
    if (perm[i * N + x] === x) eFp[i]++;
  }
  eOrd[i] = ord;
}
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }

const out = [];
for (const nt of res.nontrivial) {
  const S = unrank(nt.rep, C, N, K);
  const inflag = new Uint8Array(N);
  for (let i = 0; i < K; i++) inflag[S[i]] = 1;
  const stabIdx = [];
  for (let i = 0; i < gorder; i++) {
    let ok = true;
    for (let j = 0; j < K; j++) { if (!inflag[perm[i * N + S[j]]]) { ok = false; break; } }
    if (ok) stabIdx.push(i);
  }
  const stabOrder = stabIdx.length;
  if (stabOrder !== nt.stab) throw new Error('stab mismatch ' + stabOrder + ' vs ' + nt.stab);
  // orders multiset, fp profile multiset, flavor of each member
  const ordMult = {}, fpMult = {};
  const flavors = [];
  for (const i of stabIdx) { ordMult[eOrd[i]] = (ordMult[eOrd[i]] || 0) + 1; fpMult[eFp[i]] = (fpMult[eFp[i]] || 0) + 1; }
  // K-orbit partition on S
  const part = [];
  {
    const sSeen = new Uint8Array(K);
    for (let j = 0; j < K; j++) {
      if (sSeen[j]) continue;
      const orb = new Set([S[j]]);
      sSeen[j] = 1;
      let grew = true;
      while (grew) {
        grew = false;
        for (const i of stabIdx) for (const v of [...orb]) {
          const w = perm[i * N + v];
          if (!orb.has(w)) { orb.add(w); grew = true; if (v === v) {} }
        }
      }
      for (const v of orb) { for (let t = 0; t < K; t++) if (S[t] === v) sSeen[t] = 1; }
      part.push(orb.size);
    }
    part.sort((a, b) => b - a);
  }
  // split/nonsplit/unipotent flavor of max-order elements
  const maxOrd = Math.max(...stabIdx.map(i => eOrd[i]));
  const flavor = {};
  for (const i of stabIdx) if (eOrd[i] === maxOrd) { const f = eFp[i] === 2 ? 'split' : (eFp[i] === 0 ? 'nonsplit' : (eFp[i] === 1 ? 'unipotent' : 'fp' + eFp[i])); flavor[f] = (flavor[f] || 0) + 1; }
  out.push({ rep: nt.rep, orbitSize: nt.orbitSize, stab: stabOrder, type: typeOf(stabOrder, ordMult, part), ordMult, fpMult, flavor, partition: part.join('+') });
}
fs.writeFileSync(file.replace('out_', 'typed_'), JSON.stringify({ q, gorder, orbits: res.orbits, burnside: res.burnside, stabHist: res.stabHist, typed: out }, null, 1));
console.log('q=' + q, 'typed', out.length, out.map(o => o.type + '(' + o.partition + ')').join(' '));

