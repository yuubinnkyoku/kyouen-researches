// crossroots.js — compute ALL below-cross roots of conditional forms in a
// published prescan file, and verify them against the published per-spot
// below-status.
//
// A conditional form F (below-status varies across the window) flips its
// below-status at roots of h(theta) = val(F, theta) - box_q0(theta) = 0.
// This script scans the whole window on a fine grid, bisects every sign
// change to float64 precision, then checks that the published per-spot
// below-status (form in belowForms) is exactly reproduced by the root set:
//   below(t) <=> h(t) < 0  (sign convention fixed by the data itself).
//
// Finding (K2741 session next-task): forms flipping "simultaneously" in the
// same spot-bracket have DISTINCT roots — the simultaneity is a grid-density
// artifact, not a shared-root mechanism.
//
// Usage: node crossroots.js <prescan.json>
'use strict';
const fs = require('fs');

function makeVals(k) {
  const g = x => Math.cos(x) + Math.sin(x);
  const f = x => Math.sin(x) - Math.cos(x);
  return {
    formVal(form, w) {
      let s = 0;
      const re = /([+-])((?:[0-9]+)?(?:g|f)[0-9]+|[0-9]+)/g;
      let m;
      while ((m = re.exec(form)) !== null) {
        const sign = m[1] === '+' ? 1 : -1;
        const body = m[2];
        const gm = body.match(/^(?:([0-9]+))?([gf])([0-9]+)$/);
        if (gm) {
          const num = Number(gm[1] || '1');
          const idx = Number(gm[3]);
          const x = (idx / 2) * w;
          s += sign * num * (gm[2] === 'g' ? g(x) : f(x));
        } else if (body === '1') { s += sign * 1; }
        else if (body === '21') { s += sign * 2; }
        else { return NaN; }
      }
      return s;
    },
    boxq0(win, w) {
      return win === 'epminus' ? g(w) + g(k * w) : f(k * w) + g(k * w);
    }
  };
}

function bisect(h, lo, hi, hlo, hhi) {
  for (let i = 0; i < 200; i++) {
    const mid = (lo + hi) / 2;
    const hm = h(mid);
    if (hm === 0) return mid;
    if (hlo * hm < 0) { hi = mid; } else { lo = mid; hlo = hm; }
  }
  return (lo + hi) / 2;
}

function main() {
  const [path] = process.argv.slice(2);
  const data = JSON.parse(fs.readFileSync(path, 'utf8'));
  const k = data.k;
  const V = makeVals(k);
  const report = { script: 'crossroots.js', source: path.split('/').pop(), k, windows: {} };
  let allOK = true;

  for (const win of ['epminus', 'epplus']) {
    const w = data.windows[win];
    const cands = w.conditionalCandidates;
    if (!Array.isArray(cands) || cands.length === 0) { report.windows[win] = { conditional: 0 }; continue; }
    // window in theta: from tRange (t = cot(theta))
    const thHi = Math.atan(1 / w.tRange[0]); // smaller t -> larger theta
    const thLo = Math.atan(1 / w.tRange[1]);
    const hOf = form => th => {
      const wv = 2 * th;
      return V.formVal(form, wv) - V.boxq0(win, wv);
    };

    const forms = [];
    for (const c of cands) {
      const h = hOf(c.form);
      // scan for all sign changes on a fine grid
      const N = 20000;
      const roots = [];
      let prevX = thLo, prevH = h(thLo);
      for (let i = 1; i <= N; i++) {
        const x = thLo + (thHi - thLo) * i / N;
        const hx = h(x);
        if (isFinite(prevH) && isFinite(hx) && prevH !== 0 && hx * prevH < 0) {
          roots.push(bisect(h, prevX, x, prevH, hx));
        }
        if (hx === 0) roots.push(x);
        prevX = x; prevH = hx;
      }
      const rootTs = roots.map(r => 1 / Math.tan(r));

      // verify against published per-spot below-status
      let mismatches = 0, spotsChecked = 0;
      for (const s of w.perSpot) {
        const published = s.belowForms.includes(c.form);
        const hv = h(Math.atan(1 / s.t)); // h takes theta (halves internally)
        spotsChecked++;
        s.__h = hv; s.__pub = published;
      }
      // choose the convention with fewer mismatches
      let m1 = 0, m2 = 0;
      for (const s of w.perSpot) {
        if ((s.__h < 0) !== s.__pub) m1++;
        if ((s.__h > 0) !== s.__pub) m2++;
      }
      const conv = m1 <= m2 ? 'below-h<0' : 'below-h>0';
      mismatches = Math.min(m1, m2);
      const ok = mismatches === 0;
      if (!ok) allOK = false;
      forms.push({
        form: c.form,
        publishedBracket: c.bracket,
        monotoneBelowPublished: c.monotoneBelow !== undefined ? c.monotoneBelow : null,
        roots: rootTs,
        rootCount: rootTs.length,
        spotVerify: { spots: spotsChecked, mismatches, convention: conv, ok }
      });
    }
    report.windows[win] = { conditional: cands.length, forms };
  }
  report.allOK = allOK;
  console.log(JSON.stringify(report));
  process.exit(allOK ? 0 : 1);
}
main();
