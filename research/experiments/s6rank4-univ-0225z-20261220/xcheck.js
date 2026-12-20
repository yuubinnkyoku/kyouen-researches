const fs = require('fs');
const src = fs.readFileSync('r4cert.js', 'utf8');
const cut = src.indexOf('// ---------------- interval phase');
eval(src.slice(0, cut) + `
let viol = 0, checked = 0;
const lo = Math.PI / 12, hi = Math.PI / 11;
for (let t = 0; t < 5000; t++) {
  const phi = lo + (hi - lo) * (t === 0 ? 1e-12 : t / 5000);
  const f = [], g = [];
  for (const a of [2, 4, 6, 8]) {
    const s = Math.sin(a * phi), c = Math.cos(a * phi);
    f[a] = s - c; g[a] = s + c;
  }
  const D = g[4] - g[8], minV = f[8] - g[8], F4 = f[6] - f[2], boxq0 = f[8] + g[8];
  if (!(D < minV && minV < F4 && F4 < boxq0)) { viol += 1000000; console.log('ORDER violation at', phi); break; }
  for (const S of SETS) {
    const us = [], vs = [];
    for (const i of S.idx) {
      const [ut, vt] = pointVT(i);
      const val = (t2) => {
        const atom = Math.floor(t2 / 2), sgn = t2 % 2 === 0 ? -1 : 1;
        if (atom === 8) return sgn;
        return sgn * (atom % 2 === 0 ? f[ATOM_A[atom]] : g[ATOM_A[atom]]);
      };
      us.push(val(ut)); vs.push(val(vt));
    }
    const uspan = Math.max(...us) - Math.min(...us);
    const vspan = Math.max(...vs) - Math.min(...vs);
    const box = Math.max(uspan, vspan);
    const okA = box >= boxq0 || box <= F4;
    const okB = box <= minV || box >= F4;
    const okC = box <= D || box >= minV;
    checked++;
    if (!(okA && okB && okC)) {
      viol++;
      if (viol < 5) console.log('GAP violation', { phi, labs: S.idx, box, D, minV, F4, boxq0 });
    }
  }
}
console.log('checked:', checked, 'violations:', viol, viol === 0 ? 'CONSISTENT' : 'INCONSISTENT');
`);
