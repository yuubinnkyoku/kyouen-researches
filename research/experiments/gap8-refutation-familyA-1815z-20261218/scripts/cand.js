'use strict';
// Candidate analysis: exact W/D for family A N_beyond=1 classes + cross-check small classes
const fs = require('fs');
const OUT = __dirname + '/';
// reuse core
const { pointsOf, rungsOf, WDfast, WDbrute } = require('./core.js');

const mode = process.argv[2];

if (mode === 'cands') {
  const results = JSON.parse(fs.readFileSync(OUT + 'famA_results.json', 'utf8'));
  const cands = results.filter(r => r.nb === 1);
  for (const cd of cands) {
    const pts = pointsOf(cd.m);
    const wd = WDfast(pts);
    const [W, D] = wd;
    const rungs = rungsOf(cd.m);
    // threat config check: {(c,±H),(p,±h_p),(sx,-b)}
    const p = cd.beyond[0][0], hp = cd.beyond[0][1];
    const cfg = [[cd.c, cd.H], [cd.c, -cd.H], [p, hp], [p, -hp], [cd.sx, -cd.b]];
    let xmin = Infinity, xmax = -Infinity, ymin = Infinity, ymax = -Infinity, umin = Infinity, umax = -Infinity, vmin = Infinity, vmax = -Infinity;
    for (const [x, y] of cfg) { if (x < xmin) xmin = x; if (x > xmax) xmax = x; if (y < ymin) ymin = y; if (y > ymax) ymax = y; const u = x - y, v = x + y; if (u < umin) umin = u; if (u > umax) umax = u; if (v < vmin) vmin = v; if (v > vmax) vmax = v; }
    const spanCfg = Math.max(xmax - xmin, ymax - ymin);
    const srotCfg = Math.max(umax - umin, vmax - vmin);
    console.log(JSON.stringify({
      m: cd.m, k: cd.k, w: cd.w, nrungs: rungs.size, npts: pts.length,
      W, D, gap: D - W, Wmod4: ((W % 4) + 4) % 4, w2: (W % 4 + 4) % 4 === 2,
      pred2w: 2 * cd.w, W_eq_2w: W === 2 * cd.w,
      spanCfg, srotCfg, threat: D <= W + 6,
      contained: 4 * ((p - cd.c) / 4) + hp <= cd.H,
      rungs: [...rungs.entries()].sort((a, b) => a[0] - b[0]).map(r => r[0] + ':' + r[1]).join(',')
    }));
  }
}

if (mode === 'crosscheck') {
  // all family A classes with m <= 4e6: exact W/D, verify w2 => gap >= 8, and kill lemma W <= 2w-8k when nb>=2
  const results = JSON.parse(fs.readFileSync(OUT + 'famA_results.json', 'utf8'));
  const small = results.filter(r => r.m <= 4000000);
  let ok = 0, bad = 0;
  for (const cd of small) {
    const pts = pointsOf(cd.m);
    const [W, D] = WDbrute(pts);
    const w2 = ((W % 4) + 4) % 4 === 2;
    const rec = { m: cd.m, k: cd.k, w: cd.w, nb: cd.nb, W, D, gap: D - W, w2 };
    if (w2 && D - W < 8) { rec.VIOLATION = true; bad++; }
    if (cd.nb >= 2 && W > 2 * cd.w - 8 * cd.k) { rec.KILL_LEMMA_FAIL = true; bad++; }
    if (!rec.VIOLATION && !rec.KILL_LEMMA_FAIL) ok++;
    console.log(JSON.stringify(rec));
  }
  console.log('ok=' + ok + ' bad=' + bad);
}
