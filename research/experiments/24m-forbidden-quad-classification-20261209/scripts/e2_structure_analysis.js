// e2 off-line structure analysis at span<=3000:
// 1) line-pair check: does the line through each pair of census points lie on D=0?
//    (D is cubic; along a line it's a cubic in t; 4 sample points prove identity)
// 2) disc-square census: for each census point compute y^2 = disc(d1,d2) and list (d1,d2,y)
// 3) vertical fibers: (d1,d2) with multiple d3 roots
const SPAN = 3000;
const pts = [];
for (let d1 = -SPAN; d1 <= SPAN; d1++) for (let d2 = -SPAN; d2 <= SPAN; d2++) {
  const A = d2 - 2 * d1, B = 2 * (d1 * d1 + 1) - (d2 * d2 + 4);
  const C = 3 * d1 * (d2 * d2 + 4) - 3 * d2 * (d1 * d1 + 1) + 9 * (d2 - 2 * d1);
  const roots = [];
  if (A === 0) { if (B !== 0 && C % B === 0) roots.push(-C / B); }
  else {
    const disc = B * B - 4 * A * C;
    if (disc >= 0) { const sq = Math.sqrt(disc); if (sq * sq === disc) {
      const n1 = -B + sq, n2 = -B - sq;
      if (n1 % (2 * A) === 0) roots.push(n1 / (2 * A));
      if (n2 % (2 * A) === 0) roots.push(n2 / (2 * A));
    } }
  }
  for (const d3 of roots) {
    if (Math.abs(d3) > SPAN) continue;
    const span = Math.max(0, d1, d2, d3) - Math.min(0, d1, d2, d3);
    if (span > SPAN) continue;
    if ((d1 === d2 && d3 === 0) || (d2 === 2 * d1 && d3 === 3 * d1)) continue;
    pts.push([d1, d2, d3, span]);
  }
}
console.log(`# census span<=${SPAN}: ${pts.length} off-line points`);

const Dc = (d1, d2, d3) => (d1 * d1 + 1) * (2 * d3 - 3 * d2) + (d2 * d2 + 4) * (3 * d1 - d3) + (d3 * d3 + 9) * (d2 - 2 * d1);

// 1) line-pair check
const lineFams = new Map();
let pairCnt = 0;
for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
  const P = pts[i], Q = pts[j];
  const d = [Q[0] - P[0], Q[1] - P[1], Q[2] - P[2]];
  let on = true;
  for (let t = 0; t < 4; t++) if (Dc(P[0] + t * d[0], P[1] + t * d[1], P[2] + t * d[2]) !== 0) { on = false; break; }
  if (!on) continue;
  pairCnt++;
  const g = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a || 1; };
  const g0 = g(g(d[0], d[1]), d[2]);
  const dir = [d[0] / g0, d[1] / g0, d[2] / g0].join(',');
  if (!lineFams.has(dir)) lineFams.set(dir, [P, Q]);
}
console.log(`# line-pairs on surface: ${pairCnt}`);
for (const [dir, [P, Q]] of lineFams) console.log(`  LINE dir=${dir} through (${P[0]},${P[1]},${P[2]}) & (${Q[0]},${Q[1]},${Q[2]})`);

// 3) vertical fibers: group by (d1,d2)
const fib = new Map();
for (const p of pts) { const k = p[0] + ',' + p[1]; if (!fib.has(k)) fib.set(k, []); fib.get(k).push(p[2]); }
const multi = [...fib.entries()].filter(([, v]) => v.length > 1);
console.log(`# fibers (d1,d2) with >1 d3 root: ${multi.length}`);
for (const [k, v] of multi) console.log(`  (${k}): d3 roots ${v.sort((a, b) => a - b).join(',')}`);
