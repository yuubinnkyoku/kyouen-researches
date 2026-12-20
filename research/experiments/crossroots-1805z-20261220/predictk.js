// predictk.js — predict the FULL conditional (below-varying) form set of a
// given k from root computation alone, before any prescan run:
//   for every form in the standard universe (atoms f2..f_{2k}, g2..g_{2k},
//   '1'; pair forms with 4 sign combos + single forms ±a, ±2a), solve
//   val(F, theta) = box_q0(theta) in both windows; forms with a root inside
//   a window are conditional there. Also predict belowAt counts on the
//   B<=20 reduced-rational spot grid.
//
// Validation: run with k=25 and compare against published prescan50.json
// conditionalCandidates (must reproduce the 9/5 form set exactly).
//
// Usage: node predictk.js <k>
'use strict';

const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);

// atom value (normalized by N^k) at w = 2*theta.
// atom index: 'g2'..'g2k' -> g(r*w) with r = idx/2; 'f...' likewise; '1' -> 1.
function atomVal(name, w) {
  if (name === '1') return 1;
  const kind = name[0];
  const idx = Number(name.slice(1));
  const x = (idx / 2) * w;
  return kind === 'g' ? g(x) : f(x);
}

function formVal(atoms, w) { // atoms: [{name, sign, mult}]
  let s = 0;
  for (const a of atoms) s += a.sign * a.mult * atomVal(a.name, w);
  return s;
}

function parseForm(form) {
  const atoms = [];
  const re = /([+-])((?:[0-9]+)?(?:g|f)[0-9]+|[0-9]+)/g;
  let m;
  while ((m = re.exec(form)) !== null) {
    const sign = m[1] === '+' ? 1 : -1;
    const body = m[2];
    const gm = body.match(/^(?:([0-9]+))?([gf])([0-9]+)$/);
    if (gm) atoms.push({ name: gm[2] + gm[3], sign, mult: Number(gm[1] || '1') });
    else if (body === '1') atoms.push({ name: '1', sign, mult: 1 });
    else if (body === '21') atoms.push({ name: '1', sign, mult: 2 });
    else return null;
  }
  return atoms;
}

function formName(atoms) {
  // repo naming convention: sort by atom index (f before g on tie), '1' last
  const sorted = [...atoms].sort((a, b) => {
    const ia = a.name === '1' ? Infinity : Number(a.name.slice(1));
    const ib = b.name === '1' ? Infinity : Number(b.name.slice(1));
    if (ia !== ib) return ia - ib;
    if (a.name === b.name) return 0;
    return a.name[0] === b.name[0] ? 0 : (a.name[0] === 'f' ? -1 : 1);
  });
  return sorted.map(a => (a.sign < 0 ? '-' : '+') + (a.mult > 1 ? a.mult : '') + a.name).join('');
}

function bisect(hfn, lo, hi, hlo, hhi) {
  for (let i = 0; i < 200; i++) {
    const mid = (lo + hi) / 2;
    const hm = hfn(mid);
    if (hm === 0) return mid;
    if (hlo * hm < 0) hi = mid; else { lo = mid; hlo = hm; }
  }
  return (lo + hi) / 2;
}

// B<=20 reduced rational spots with t = A/B inside (tLo, tHi)
function spotsInWindow(tLo, tHi) {
  const spots = [];
  for (let B = 1; B <= 20; B++) {
    for (let A = Math.floor(tLo * B) + 1; A <= Math.ceil(tHi * B); A++) {
      // reduced?
      let a = A, b = B;
      while (b) { const t = a % b; a = b; b = t; }
      if (a !== 1) continue;
      const t = A / B;
      if (t > tLo && t < tHi) spots.push({ A, B, t });
    }
  }
  spots.sort((x, y) => x.t - y.t);
  return spots;
}

function main() {
  const k = parseInt(process.argv[2], 10);
  const atomNames = ['1'];
  for (let idx = 2; idx <= 2 * k; idx += 2) { atomNames.push('g' + idx); atomNames.push('f' + idx); }
  // universe forms
  const forms = [];
  for (let i = 0; i < atomNames.length; i++) {
    for (const sign of [1, -1]) {
      forms.push([{ name: atomNames[i], sign, mult: 1 }]);
      forms.push([{ name: atomNames[i], sign, mult: 2 }]);
    }
  }
  for (let i = 0; i < atomNames.length; i++)
    for (let j = i + 1; j < atomNames.length; j++)
      for (const s1 of [1, -1])
        for (const s2 of [1, -1])
          forms.push([{ name: atomNames[i], sign: s1, mult: 1 }, { name: atomNames[j], sign: s2, mult: 1 }]);
  const expectedUniverse = 2 * k + 1; // atoms: '1' + k g + k f... wait: g2..g2k = k atoms, f2..f2k = k atoms, '1' -> 2k+1
  // Note: atom count = 2k+1 (k g-atoms + k f-atoms + '1'); universe = C(2k+1,2)*4 + (2k+1)*4

  const out = { script: 'predictk.js', k, windows: {} };
  for (const win of ['epminus', 'epplus']) {
    // window in t = cot(theta)
    const tLo = win === 'epminus' ? 1 / Math.tan(Math.PI / (4 * k - 4)) : 1 / Math.tan(Math.PI / (4 * k - 5));
    const tHi = win === 'epminus' ? 1 / Math.tan(Math.PI / (4 * k - 3)) : 1 / Math.tan(Math.PI / (4 * k - 4));
    const thLo = Math.atan(1 / tHi), thHi = Math.atan(1 / tLo);
    const boxq0 = th => { const w = 2 * th; return win === 'epminus' ? g(w) + g(k * w) : f(k * w) + g(k * w); };
    const spots = spotsInWindow(tLo, tHi);

    const conditional = [];
    const N = 4000; // scan resolution (window is tiny; roots are simple)
    for (const form of forms) {
      const h = th => formVal(form, 2 * th) - boxq0(th);
      let prevX = thLo, prevH = h(thLo);
      let roots = [];
      for (let i = 1; i <= N; i++) {
        const x = thLo + (thHi - thLo) * i / N;
        const hx = h(x);
        if (isFinite(prevH) && isFinite(hx) && prevH !== 0 && hx * prevH < 0) {
          roots.push(bisect(h, prevX, x, prevH, hx));
        }
        prevX = x; prevH = hx;
      }
      if (roots.length === 0) continue;
      const name = formName(form);
      // exclude boundary-degenerate roots (root at a window edge: the form is
      // then always-below or never-below inside the open window, not conditional)
      const rootTs = roots.map(r => 1 / Math.tan(r));
      const interior = rootTs.filter(rt => rt > tLo * (1 + 1e-12) && rt < tHi * (1 - 1e-12));
      if (interior.length === 0) continue;
      // predicted belowAt: count spots with h < 0
      let belowAt = 0;
      for (const s of spots) if (h(Math.atan(1 / s.t)) < 0) belowAt++;
      conditional.push({
        form: name, roots: rootTs,
        belowAt, aboveAt: spots.length - belowAt, spots: spots.length
      });
    }
    conditional.sort((a, b) => a.roots[0] - b.roots[0]);
    out.windows[win] = { tRange: [tLo, tHi], spots: spots.length, conditionalCount: conditional.length, conditional };
  }
  out.universe = { atoms: 2 * k + 1, forms: forms.length };
  console.log(JSON.stringify(out));
}
main();
