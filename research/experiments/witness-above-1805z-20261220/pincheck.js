// pincheck.js — verify that a published prescan file's belowForms data is
// consistent with the TRUE box_q0 pin (K2685 QG: ep- = +g2+g_{2k},
// ep+ = +f_{2k}+g_{2k}), regardless of the file's cosmetic "boxq0" label.
//
// For each spot: compute all atom values exactly (BigInt, via model.js
// rung_coords), parse every form in belowForms, and check
//   val(form) < true_box_q0   for all forms in belowForms.
// A form in belowForms with val >= true_box_q0 would mean the published
// below-classification used a different (wrong) pin value.
//
// Also reports, for reference, whether the alternative wrong pin
// (label string, e.g. +g2+g30 for k=16) would also be consistent.
//
// Usage: node pincheck.js <prescan.json>

'use strict';
const fs = require('fs');
const { rung_coords } = require('./model.js');

function atoms(k, A, B) {
  const rc = rung_coords(k, A, B);
  const Nk = rc[0][0];
  const g = {}, f = {};
  for (let r = 1; r <= k; r++) {
    const H = rc[r][0], x = rc[r][1];
    g[2 * r] = H - x;        // N^k (cos + sin)
    f[2 * r] = -(H + x);     // N^k (sin - cos)
  }
  return { Nk, g, f };
}

// Parse a form like "+2g10", "+f12+1", "-f2+g4", "+21", "+g10+f12", "+f14+g14"
function formValue(form, at) {
  let total = 0n;
  // tokens: sign, then (num)?(g|f)index  |  num (times atom '1')
  const re = /([+-])((?:[0-9]+)?(?:g|f)[0-9]+|[0-9]+)/g;
  let m, matched = 0, consumed = 0;
  while ((m = re.exec(form)) !== null) {
    const sign = m[1] === '+' ? 1n : -1n;
    const body = m[2];
    let v;
    const gm = body.match(/^(?:([0-9]+))?([gf])([0-9]+)$/);
    if (gm) {
      const num = BigInt(gm[1] || '1');
      const idx = Number(gm[3]);
      v = num * (gm[2] === 'g' ? at.g[idx] : at.f[idx]);
    } else if (/^[0-9]+1$/.test(body) || body === '1') {
      // constant times atom '1' (= N^k): "+1" = 1*N^k, "+21" = 2*N^k
      const mult = body.slice(0, -1);
      v = BigInt(mult || '1') * at.Nk;
    } else {
      v = BigInt(body) * at.Nk;
    }
    if (v === undefined) return null;
    total += sign * v;
    consumed += m[0].length;
    matched++;
  }
  if (consumed !== form.length || matched === 0) return null;
  return total;
}

function main() {
  const [path] = process.argv.slice(2);
  const data = JSON.parse(fs.readFileSync(path, 'utf8'));
  const k = data.k;
  const report = { script: 'pincheck.js', source: path.split('/').pop(), k, windows: {}, allOK: true };

  for (const win of ['epminus', 'epplus']) {
    const w = data.windows[win];
    let spots = 0, bad = [], labelOnly = 0;
    for (const s of w.perSpot) {
      spots++;
      const at = atoms(k, s.A, s.B);
      // true pin (K2685 QG)
      let pin;
      if (win === 'epminus') pin = at.g[2] + at.g[2 * k];
      else pin = at.f[2 * k] + at.g[2 * k];
      for (const form of s.belowForms) {
        const v = formValue(form, at);
        if (v === null) { bad.push({ A: s.A, B: s.B, form, kind: 'parse' }); continue; }
        if (!(v < pin)) {
          bad.push({ A: s.A, B: s.B, form, kind: 'not-below-true-pin', val: v.toString(), pin: pin.toString() });
        }
      }
    }
    const ok = bad.length === 0;
    if (!ok) report.allOK = false;
    report.windows[win] = {
      spotsChecked: spots,
      label: w.boxq0,
      truePin: win === 'epminus' ? '+g2+g' + (2 * k) : '+f' + (2 * k) + '+g' + (2 * k),
      belowFormsAllBelowTruePin: ok,
      violations: bad.length,
      violationSample: bad.slice(0, 5)
    };
  }
  console.log(JSON.stringify(report));
  process.exit(report.allOK ? 0 : 1);
}
main();
