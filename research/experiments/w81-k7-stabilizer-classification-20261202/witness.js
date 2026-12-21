// w81 LEVEL B witnesses: construct canonical sets of each predicted type at
// q in {37,41,43,47,49,64,81}, compute the FULL stabilizer by scanning every
// PGL(2,q) element, and assert order + element-order multiset + K-orbit partition.
const fs = require('fs');
const src = fs.readFileSync('census.js', 'utf8');
const cut = src.indexOf('function census(');
eval(src.slice(0, cut) + ';globalThis.MF=makeField;globalThis.BP=buildPGL;');

function elementData(G) {
  const { perm, gorder, N } = G;
  const eOrd = new Int32Array(gorder), eFp = new Int32Array(gorder);
  for (let i = 0; i < gorder; i++) {
    const seen = new Uint8Array(N);
    let ord = 1, fp = 0;
    for (let x = 0; x < N; x++) {
      if (seen[x]) continue;
      let len = 0, y = x;
      while (!seen[y]) { seen[y] = 1; y = perm[i * N + y]; len++; }
      ord = ord * len / gcd(ord, len);
    }
    for (let x = 0; x < N; x++) if (perm[i * N + x] === x) fp++;
    eOrd[i] = ord; eFp[i] = fp;
  }
  return { eOrd, eFp };
}
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }

function stabOf(G, S) {
  const { perm, gorder, N } = G;
  const inflag = new Uint8Array(N);
  for (const x of S) inflag[x] = 1;
  const idx = [];
  for (let i = 0; i < gorder; i++) {
    let ok = true;
    for (let j = 0; j < S.length; j++) if (!inflag[perm[i * N + S[j]]]) { ok = false; break; }
    if (ok) idx.push(i);
  }
  return idx;
}

function run(p, m, name, build, expOrder, expOrdMult, expPart) {
  const F = MF(p, m);
  const G = BP(F);
  const { eOrd, eFp } = elementData(G);
  const S = build(F, G, eOrd, eFp);
  const idx = stabOf(G, S);
  const ordMult = {};
  for (const i of idx) ordMult[eOrd[i]] = (ordMult[eOrd[i]] || 0) + 1;
  // partition of S into K-orbits
  const part = [];
  {
    const sSeen = new Set();
    for (const s of S) {
      if (sSeen.has(s)) continue;
      const orb = new Set([s]); sSeen.add(s);
      let grew = true;
      while (grew) {
        grew = false;
        for (const i of idx) for (const v of [...orb]) { const w = G.perm[i * G.N + v]; if (!orb.has(w)) { orb.add(w); grew = true; } }
      }
      for (const v of orb) sSeen.add(v);
      part.push(orb.size);
    }
    part.sort((a, b) => b - a);
  }
  const okOrder = idx.length === expOrder;
  const okMult = JSON.stringify(Object.keys(expOrdMult).sort()) === JSON.stringify(Object.keys(ordMult).sort()) &&
    Object.keys(expOrdMult).every(k => expOrdMult[k] === ordMult[k]);
  const okPart = part.join('+') === expPart;
  const line = `q=${F.size} ${name}: stab=${idx.length} (exp ${expOrder}) orders=${JSON.stringify(ordMult)} part=${part.join('+')} (exp ${expPart}) ${okOrder && okMult && okPart ? 'PASS' : 'FAIL'}`;
  fs.writeSync(1, line + '\n');
  return okOrder && okMult && okPart;
}

// --- builders ---
function findElem(eOrd, eFp, ord, fp, k) { // k-th such element
  let c = 0;
  for (let i = 0; i < eOrd.length; i++) if (eOrd[i] === ord && eFp[i] === fp) { if (c === k) return i; c++; }
  return -1;
}
function cyclesOf(G, i, minLen) {
  const seen = new Uint8Array(G.N); const res = [];
  for (let x = 0; x < G.N; x++) {
    if (seen[x]) continue;
    let len = 0, y = x; const cyc = [];
    while (!seen[y]) { seen[y] = 1; cyc.push(y); y = G.perm[i * G.N + y]; len++; }
    if (len >= minLen) res.push(cyc); else for (const z of cyc) if (len === 1) res.push(cyc);
  }
  return res;
}

let fails = 0; let total = 0;
function T(p, m, name, build, eo, em, ep) { total++; if (!run(p, m, name, build, eo, em, ep)) fails++; }

// q=37 (3|36, 6|36, 37=1 mod 4)
T(37, 1, 'C6', (F, G, eO, eF) => { const i = findElem(eO, eF, 6, 2, 0); const cyc = cyclesOf(G, i, 6).filter(c => c.length === 6); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], fixed[0]]; }, 6, { 1: 1, 2: 1, 3: 2, 6: 2 }, '6+1');
T(37, 1, 'C3', (F, G, eO, eF) => { const i = findElem(eO, eF, 3, 2, 0); const cyc = cyclesOf(G, i, 3).filter(c => c.length === 3); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], ...cyc[1], fixed[0]]; }, 3, { 1: 1, 3: 2 }, '3+3+1');
T(37, 1, 'C2', (F, G, eO, eF) => { const i = findElem(eO, eF, 2, 2, 0); const cyc = cyclesOf(G, i, 2).filter(c => c.length === 2); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fixed[0]]; }, 2, { 1: 1, 2: 1 }, '2+2+2+1');
// q=41 (7|40, 5|40)
T(41, 1, 'D14-nonsplit', (F, G, eO, eF) => { const i = findElem(eO, eF, 7, 0, 0); const cyc = cyclesOf(G, i, 7).filter(c => c.length === 7); return cyc[0]; }, 14, { 1: 1, 2: 7, 7: 6 }, '7');
T(41, 1, 'D5', (F, G, eO, eF) => { const i = findElem(eO, eF, 5, 2, 0); const cyc = cyclesOf(G, i, 5).filter(c => c.length === 5); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], fixed[0], fixed[1]]; }, 10, { 1: 1, 2: 5, 5: 4 }, '5+2');
T(41, 1, 'C2', (F, G, eO, eF) => { const i = findElem(eO, eF, 2, 2, 0); const cyc = cyclesOf(G, i, 2).filter(c => c.length === 2); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fixed[0]]; }, 2, { 1: 1, 2: 1 }, '2+2+2+1');
// q=43 (7|42, 3|42, 6|42)
T(43, 1, 'D14', (F, G, eO, eF) => { const i = findElem(eO, eF, 7, 2, 0); const cyc = cyclesOf(G, i, 7).filter(c => c.length === 7); return cyc[0]; }, 14, { 1: 1, 2: 7, 7: 6 }, '7');
T(43, 1, 'C6', (F, G, eO, eF) => { const i = findElem(eO, eF, 6, 2, 0); const cyc = cyclesOf(G, i, 6).filter(c => c.length === 6); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], fixed[0]]; }, 6, { 1: 1, 2: 1, 3: 2, 6: 2 }, '6+1');
T(43, 1, 'C3', (F, G, eO, eF) => { const i = findElem(eO, eF, 3, 2, 0); const cyc = cyclesOf(G, i, 3).filter(c => c.length === 3); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], ...cyc[1], fixed[0]]; }, 3, { 1: 1, 3: 2 }, '3+3+1');
// q=47 (47=3 mod 4: involutions fp=2)
T(47, 1, 'C2', (F, G, eO, eF) => { const i = findElem(eO, eF, 2, 2, 0); const cyc = cyclesOf(G, i, 2).filter(c => c.length === 2); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fixed[0]]; }, 2, { 1: 1, 2: 1 }, '2+2+2+1');
// q=49 (char 7): F42 prime-subfield set; C3; C6-absorption; C2
T(7, 2, 'F42(F7 subfield)', (F, G) => [0, 1, 2, 3, 4, 5, 6], 42, { 1: 1, 2: 7, 3: 14, 6: 14, 7: 6 }, '7');
T(7, 2, 'C3-generic', (F, G, eO, eF) => {
  // first split order-3 element whose candidate set is NOT the F7 subfield
  for (let k = 0; k < 40; k++) {
    const i = findElem(eO, eF, 3, 2, k); if (i < 0) break;
    const cyc = cyclesOf(G, i, 3).filter(c => c.length === 3);
    const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x);
    for (let a = 0; a < 2; a++) for (let u = 0; u < cyc.length; u++) for (let v = u + 1; v < cyc.length; v++) {
      const S = [...cyc[u], ...cyc[v], fixed[a]];
      const isF7 = S.every(x => x < 7);
      if (!isF7) return S;
    }
  }
  throw new Error('no generic C3 witness');
}, 3, { 1: 1, 3: 2 }, '3+3+1');
T(7, 2, 'C6-absorbed', (F, G, eO, eF) => {
  const i = findElem(eO, eF, 6, 2, 0);
  const cyc = cyclesOf(G, i, 6).filter(c => c.length === 6);
  const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x);
  return [...cyc[0], fixed[0]];
}, 42, { 1: 1, 2: 7, 3: 14, 6: 14, 7: 6 }, '7');
T(7, 2, 'C2-generic', (F, G, eO, eF) => {
  for (let k = 0; k < 6; k++) {
    const i = findElem(eO, eF, 2, 2, k); if (i < 0) break;
    const cyc = cyclesOf(G, i, 2).filter(c => c.length === 2);
    const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x);
    for (let a = 0; a < 2; a++) for (let u = 0; u + 2 < cyc.length; u += 3) {
      const S = [...cyc[u], ...cyc[u + 1], ...cyc[u + 2], fixed[a]];
      if (stabOf(G, S).length === 2) return S;
    }
  }
  throw new Error('no generic C2 witness');
}, 2, { 1: 1, 2: 1 }, '2+2+2+1');
// q=64 (char 2): D14 (7|63), D5 (5|63), C3 (3|63), C2 unipotent
T(2, 6, 'D14', (F, G, eO, eF) => { const i = findElem(eO, eF, 7, 2, 0); const cyc = cyclesOf(G, i, 7).filter(c => c.length === 7); return cyc[0]; }, 14, { 1: 1, 2: 7, 7: 6 }, '7');
T(2, 6, 'C3', (F, G, eO, eF) => { const i = findElem(eO, eF, 3, 2, 0); const cyc = cyclesOf(G, i, 3).filter(c => c.length === 3); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], ...cyc[1], fixed[0]]; }, 3, { 1: 1, 3: 2 }, '3+3+1');
T(2, 6, 'C2', (F, G, eO, eF) => { const i = findElem(eO, eF, 2, 1, 0); const cyc = cyclesOf(G, i, 2).filter(c => c.length === 2); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fixed[0]]; }, 2, { 1: 1, 2: 1 }, '2+2+2+1');
// q=81 (char 3): S3 unipotent family, D5 (5|80), C2
T(3, 4, 'S3-unipotent', (F, G) => { const S = [G.N - 1 /* infinity */]; const cos = (a) => [a, F.add(a, 1), F.add(a, 2)]; return [...S, ...cos(4), ...cos(10)]; }, 6, { 1: 1, 2: 3, 3: 2 }, '6+1');
T(3, 4, 'D5', (F, G, eO, eF) => { const i = findElem(eO, eF, 5, 2, 0); const cyc = cyclesOf(G, i, 5).filter(c => c.length === 5); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], fixed[0], fixed[1]]; }, 10, { 1: 1, 2: 5, 5: 4 }, '5+2');
T(3, 4, 'C2', (F, G, eO, eF) => { const i = findElem(eO, eF, 2, 2, 0); const cyc = cyclesOf(G, i, 2).filter(c => c.length === 2); const fixed = []; for (let x = 0; x < G.N; x++) if (G.perm[i * G.N + x] === x) fixed.push(x); return [...cyc[0], ...cyc[1], ...cyc[2], fixed[0]]; }, 2, { 1: 1, 2: 1 }, '2+2+2+1');

fs.writeSync(1, `witness total=${total} fails=${fails}\n`);

