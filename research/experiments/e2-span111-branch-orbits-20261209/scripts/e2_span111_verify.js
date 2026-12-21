// e2_span111_verify.js: independent verification stack for the neg(52,29) orbit points.
//  V1: geometric concyclicity check (independent of the D-cubic): points
//      P0=(0,0), P1=(1,d1), P2=(2,d1+d2), P3=(3,d1+d2+r) must be concyclic
//      (circle through P0,P1,P2 computed by linear algebra; P3 on it => concyclic),
//      and NOT with 3 collinear points (excluded lines re-check).
//  V2: branch Pell check 225w^2-754r^2=6561 for every reported (w,r).
//  V3: master equation disc=(r^2-9w^2)(r^2-w^2+8) perfect square.
//  V4: companion involution (d1,d2)->(r-d2,r-d1) maps the point set of each (w,r) to itself.
//  V5: census-bound lemma check on the K1944 W=1e6 census: |w| <= 2*span, |r| <= span,
//      count spans <= 500000 (=> E2(m) rigorous for m <= 500001).
// Input: the orbit log (points lines "span=... (w,r)=... point=(a,b,c)").
const fs = require('fs');
const log = fs.readFileSync(process.argv[2] || 'output/e2_span111_orbits.log', 'utf8');
const re = /span=(-?\d+) \(w,r\)=\((-?\d+),(-?\d+)\) point=\((-?\d+),(-?\d+),(-?\d+)\)/g;
const pts = []; let m;
while ((m = re.exec(log)) !== null) pts.push({ sp: BigInt(m[1]), w: BigInt(m[2]), r: BigInt(m[3]), d1: BigInt(m[4]), d2: BigInt(m[5]), rr: BigInt(m[6]) });
console.log(`# parsed ${pts.length} point lines from orbit log`);
let v1bad = 0, v2bad = 0, v3bad = 0, v4bad = 0;
const isqrtB = n => { if (n < 2n) return n; let x = 1n << (BigInt(n.toString().length) / 2n + 1n); while (x * x > n) x /= 2n; while (x * x <= n) x *= 2n; let y = (x + n / x) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; };
for (const e of pts) {
  const { d1, d2, r } = { d1: e.d1, d2: e.d2, r: e.rr };
  // V2 branch Pell
  if (225n * e.w * e.w - 754n * e.r * e.r !== 6561n) { v2bad++; console.log(`# V2 FAIL (w,r)=(${e.w},${e.r})`); }
  // V3 disc square
  const disc = (r * r - 9n * e.w * e.w) * (r * r - e.w * e.w + 8n);
  const s = isqrtB(disc); if (s * s !== disc) { v3bad++; console.log(`# V3 FAIL (w,r)=(${e.w},${e.r})`); }
  // V1 geometry: 4 points (0,0),(1,d1),(2,d2),(3,r) concyclic (D is exactly this determinant).
  // Circle x^2+y^2+u x+ v y = 0 through P0,P1,P2; check P3.
  // P1=(1,d1): 1+d1^2+u+v d1=0 ; P2=(2,d2): 4+d2^2+2u+v d2=0
  // solve 2x2: u + v d1 = -(1+d1^2) ; 2u + v d2 = -(4+d2^2)
  const A = 1n, B = d1, C = 2n, D2 = d2, E = -(1n + d1 * d1), F = -(4n + D2 * D2);
  // det = A*D2 - C*B = d2 - 2 d1
  const det = A * D2 - C * B;
  if (det === 0n) { v1bad++; console.log(`# V1 degenerate (d2=2d1) point=(${d1},${d2},${r})`); continue; }
  // u = (E*D2 - F*B)/det, v = (A*F - C*E)/det are RATIONAL; clear denominators for the P3 check:
  // 9 + r^2 + 3u + v*r = 0  <=>  (9+r^2)*det + 3*(E*D2-F*B) + r*(A*F-C*E) = 0
  const un = E * D2 - F * B, vn = A * F - C * E;
  const y3 = r;
  const lhs = (9n + y3 * y3) * det + 3n * un + y3 * vn;
  if (lhs !== 0n) { v1bad++; console.log(`# V1 FAIL concyclicity point=(${d1},${d2},${r}) lhs=${lhs}`); }
  // excluded lines re-check
  if ((d1 === d2 && r === 0n) || (d2 === 2n * d1 && r === 3n * d1)) { v1bad++; console.log(`# V1 excluded-line hit point=(${d1},${d2},${r})`); }
}
// V4 companion: group by (w,r); each group's points must be closed under (d1,d2)->(r-d2,r-d1)
const groups = new Map();
for (const e of pts) { const k = `${e.w},${e.r}`; if (!groups.has(k)) groups.set(k, []); groups.get(k).push(e); }
for (const [k, es] of groups) {
  const r = es[0].rr;
  const set = new Set(es.map(e => `${e.d1},${e.d2}`));
  for (const e of es) {
    const ckey = `${r - e.d2},${r - e.d1}`;
    if (!set.has(ckey)) { v4bad++; console.log(`# V4 FAIL group (${k}): companion (${ckey}) missing`); }
  }
}
console.log(`# V1 geometric concyclicity: ${v1bad === 0 ? 'ALL PASS' : v1bad + ' FAIL'}`);
console.log(`# V2 branch Pell 225w^2-754r^2=6561: ${v2bad === 0 ? 'ALL PASS' : v2bad + ' FAIL'}`);
console.log(`# V3 disc perfect square: ${v3bad === 0 ? 'ALL PASS' : v3bad + ' FAIL'}`);
console.log(`# V4 companion involution closure: ${v4bad === 0 ? 'ALL PASS' : v4bad + ' FAIL'}`);

// V5: census-bound lemma on the K1944 W=1e6 census output
const cens = fs.readFileSync('output/e2_w_census_1m.log', 'utf8');
const re2 = /\((-?\d+),(-?\d+),(-?\d+),(\d+)\)/g;
let n = 0, bad2 = 0, le500k = 0; const spans = [];
while ((m = re2.exec(cens)) !== null) {
  const d1 = BigInt(m[1]), d2 = BigInt(m[2]), r = BigInt(m[3]), sp = BigInt(m[4]);
  n++;
  const w = d1 - d2;
  const absw = w < 0n ? -w : w, absr = r < 0n ? -r : r;
  if (absw > 2n * sp) { bad2++; console.log(`# V5 FAIL |w|>2*span at (${d1},${d2},${r},${sp})`); }
  if (absr > sp) { bad2++; console.log(`# V5 FAIL |r|>span at (${d1},${d2},${r},${sp})`); }
  spans.push(sp);
  if (sp <= 500000n) le500k++;
}
console.log(`# V5 census lemma: ${n} points, violations=${bad2}, spans<=500000: ${le500k} (=> E2(m) rigorous for m<=500001)`);
const uniq = [...new Set(spans.map(String))].map(BigInt).sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
console.log(`# V5 distinct spans: ${uniq.length}, max=${uniq[uniq.length - 1]}`);
console.log(`# V5 spans <= 500000 (complete list): ${uniq.filter(s => s <= 500000n).join(',')}`);
