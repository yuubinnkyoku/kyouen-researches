// Verification of the group-theoretic ingredients of the W(3,5) minimum
// blocking set classification (K1489 group_gen.js logic + closure checks).
//  1. G0 = BFS closure of symplectic transvections tau_u with u ⟂ point 0.
//  2. Pair orbits of G0 on unordered pairs of nonzero points; the 9 published
//     representative pairs must hit all 9 orbits.
//  3. The pencil family sets containing 0 must be invariant under every
//     generator (hence under all of G0).
// usage: node group_verify.js <q> <family_json>   (family_json: list of point-index lists)
const q = parseInt(process.argv[2]);
const fs = require('fs');
const reps = [];
for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
  const v = [a, b, c, d];
  let k = 0; while (v[k] === 0) k++;
  if (v[k] === 1) reps.push(v);
}
const NP = reps.length;
const idx = new Map(); reps.forEach((v, i) => idx.set(v.join(','), i));
const B = (u, w) => ((u[0] * w[2] + u[1] * w[3] - u[2] * w[0] - u[3] * w[1]) % q + q) % q;
function canon(v) {
  let k = 0; while (v[k] === 0) k++;
  if (v[k] !== 1) {
    let iv = 1;
    for (let t = 1; t < q; t++) if ((v[k] * t) % q === 1) { iv = t; break; }
    for (let i = 0; i < 4; i++) v[i] = (v[i] * iv) % q;
  }
  return idx.get(v.join(','));
}
function transvectionPerm(u) {
  const perm = new Int32Array(NP);
  for (let i = 0; i < NP; i++) {
    const p = reps[i], b = B(p, u);
    perm[i] = (b === 0) ? i : canon([(p[0] + b * u[0]) % q, (p[1] + b * u[1]) % q, (p[2] + b * u[2]) % q, (p[3] + b * u[3]) % q]);
  }
  return perm;
}
const p0 = reps[0];
const gens = [];
for (const u of reps) if (B(p0, u) === 0) gens.push(transvectionPerm(u));
console.log('generators (u ⟂ 0):', gens.length);
// 3. family invariance under generators
const famList = JSON.parse(fs.readFileSync(process.argv[3], "utf8"));
const fam0Set = new Set(famList.filter(s => s.includes(0)).map(s => s.join(',')));
console.log('family size', famList.length, 'with0', fam0Set.size);
let bad = 0;
for (const g of gens) {
  for (const key of fam0Set) {
    const pts = key.split(',').map(Number);
    const img = pts.map(p => g[p]).sort((a, b) => a - b).join(',');
    if (!fam0Set.has(img)) { bad++; if (bad <= 3) console.log('NOT INVARIANT', key, '->', img); }
  }
}
console.log('family0 invariance under all generators: ' + (bad === 0 ? 'OK' : 'FAIL ' + bad));
// 1. BFS closure
const seen = new Map();
const idPerm = new Int32Array(NP); for (let i = 0; i < NP; i++) idPerm[i] = i;
const queue = [idPerm]; seen.set(idPerm.join(','), idPerm);
let head = 0;
while (head < queue.length) {
  const g = queue[head++];
  for (const gen of gens) {
    const h = new Int32Array(NP);
    for (let i = 0; i < NP; i++) h[i] = gen[g[i]];
    const k = h.join(',');
    if (!seen.has(k)) { seen.set(k, h); queue.push(h); }
  }
}
const G = queue;
console.log('G0 size', G.length);
// 2. pair orbits
const pairOrbit = new Map();
const orbits = [];
for (let a = 1; a < NP; a++) for (let b = a + 1; b < NP; b++) {
  const k = a + ',' + b;
  if (pairOrbit.has(k)) continue;
  const oid = orbits.length;
  for (const g of G) {
    const x = g[a], y = g[b];
    const kk = x < y ? x + ',' + y : y + ',' + x;
    if (!pairOrbit.has(kk)) pairOrbit.set(kk, oid);
  }
  orbits.push([a, b]);
}
const sizes = {};
for (const v of pairOrbit.values()) sizes[v] = (sizes[v] || 0) + 1;
console.log('pair orbits:', orbits.length, 'sizes:', Object.values(sizes).sort((x, y) => x - y).join(','), 'sum', pairOrbit.size);
const repsPub = [[1,2],[1,6],[1,31],[1,56],[6,7],[6,8],[6,11],[6,12],[6,13]];
const oids = repsPub.map(([a, b]) => pairOrbit.get(a + ',' + b));
console.log('rep orbit ids:', oids.join(','), 'all distinct:', new Set(oids).size === 9);
// transitivity of full transvection group on points
const allGens = reps.map(u => transvectionPerm(u));
const orb = new Set([0]); const st = [0];
while (st.length) { const x = st.pop(); for (const g of allGens) { const y = g[x]; if (!orb.has(y)) { orb.add(y); st.push(y); } } }
console.log('orbit of 0 under all transvections:', orb.size, 'transitive iff', NP);
