// famb.js — famB transit-type root atlas (float experiment, session 2105z).
// famB = { -f4 + g_m }  (m even, 6 <= m <= 2k),  s = 2k-2.
// gap h_m(theta) = -f(4 theta) + g(m theta) - box_q0(theta):
//   ep- window theta in (pi/(2s+1), pi/(2s)):  box = g(2t)+g((s+2)t)
//   ep+ window theta in (pi/(2s), pi/(2s-1)):  box = 2 sin((s+2)t)
// f(x)=sin x - cos x, g(x)=cos x + sin x  (famdrift.js conventions).
// For each k=7..40, both windows, all members: endpoint signs (E0 shared,
// Em ep- far edge, Ep ep+ far edge), interior roots (4000-grid + bisection),
// and d/deps sign sampling (64 pts) to check monotonicity in eps.
'use strict';
const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);

function bisect(h, lo, hi, hlo, hhi) {
  for (let i = 0; i < 200; i++) {
    const mid = (lo + hi) / 2;
    const hm = h(mid);
    if (hm === 0) return mid;
    if (hlo * hm < 0) { hi = mid; } else { lo = mid; hlo = hm; }
  }
  return (lo + hi) / 2;
}
function windowRoots(h, thLo, thHi) {
  const roots = [];
  const N = 4000;
  let prevX = thLo, prevH = h(thLo);
  for (let i = 1; i <= N; i++) {
    const x = thLo + (thHi - thLo) * i / N;
    const hx = h(x);
    if (isFinite(prevH) && isFinite(hx) && prevH !== 0 && hx * prevH < 0)
      roots.push(bisect(h, prevX, x, prevH, hx));
    prevX = x; prevH = hx;
  }
  return roots;
}

function main() {
  const atlas = { kRange: [7, 40], epminus: {}, epplus: {}, endpoints: {}, monot: {} };
  const condM = [], condP = [];
  for (let k = 7; k <= 40; k++) {
    const s = 2 * k - 2;
    for (const win of ['epminus', 'epplus']) {
      const thLo = win === 'epminus' ? Math.PI / (2 * s + 1) : Math.PI / (2 * s);
      const thHi = win === 'epminus' ? Math.PI / (2 * s) : Math.PI / (2 * s - 1);
      const epsMax = win === 'epminus' ? Math.PI / (2 * (2 * s + 1)) : Math.PI / (2 * (2 * s - 1));
      const box = th => win === 'epminus'
        ? g(2 * th) + g((s + 2) * th)
        : 2 * Math.sin((s + 2) * th);
      for (let m = 6; m <= 2 * k; m += 2) {
        const h = th => Math.cos(4 * th) - Math.sin(4 * th) + g(m * th) - box(th);
        const roots = windowRoots(h, thLo, thHi);
        // interior roots
        const inRoots = roots.filter(r => r > thLo * (1 + 1e-12) && r < thHi * (1 - 1e-12));
        // endpoints
        const E0 = h(Math.PI / (2 * s));
        const Efar = h(win === 'epminus' ? thLo : thHi);
        // monotonicity in eps: sample derivative sign
        let dsigns = new Set();
        for (let i = 0; i <= 64; i++) {
          const eps = epsMax * i / 64;
          const th = win === 'epminus' ? (Math.PI / 2 - eps) / s : (Math.PI / 2 + eps) / s;
          // numeric d/deps with central difference
          const d = 1e-9;
          const thp = win === 'epminus' ? (Math.PI / 2 - (eps + d)) / s : (Math.PI / 2 + eps + d) / s;
          const thm = win === 'epminus' ? (Math.PI / 2 - Math.max(0, eps - d)) / s : (Math.PI / 2 + Math.max(0, eps - d)) / s;
          const num = (h(thp) - h(thm)) / ((eps + d) - Math.max(0, eps - d));
          dsigns.add(num > 1e-12 ? '+' : (num < -1e-12 ? '-' : '0'));
        }
        const rec = { k, s, m, roots: inRoots.length, E0, Efar, dsign: [...dsigns].sort().join('') };
        if (inRoots.length > 0) {
          const np = (inRoots[0] - thLo) / (thHi - thLo);
          (win === 'epminus' ? condM : condP).push({ k, s, m, np, root: inRoots[0] });
        }
        atlas[win][k + ':' + m] = rec;
      }
    }
  }
  atlas.condEpminus = condM;
  atlas.condEpplus = condP;
  require('fs').writeFileSync('outputs/famb-atlas.json', JSON.stringify(atlas));
  console.log('ep- conditional (s,m):', condM.map(c => `(${c.s},${c.m})k${c.k}`).join(' '));
  console.log('ep+ conditional (s,m):', condP.map(c => `(${c.s},${c.m})k${c.k}`).join(' '));
  // monotonicity summary: which (win, s, m) have mixed derivative signs
  const mixed = [];
  for (const win of ['epminus', 'epplus'])
    for (const key of Object.keys(atlas[win])) {
      const r = atlas[win][key];
      if (r.dsign.length > 1) mixed.push([win, key, r.dsign]);
    }
  console.log('mixed-derivative entries:', mixed.length);
  for (const x of mixed.slice(0, 60)) console.log('  ', x.join(' '));
}
main();
