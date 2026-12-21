// gaprooted.js — systematic continuous-vs-grid classification gap analysis
// over the published prescan corpus.
//
// Background (K2742): predictk.js classifies a form as "conditional" when its
// value function crosses box_q0 INSIDE the window (a root in the open
// window) — a CONTINUOUS notion. The published prescans and the atlas
// classify forms per SPOT on the B<=20 reduced-rational grid — a DISCRETE
// notion. A form whose only root lies in a spot-free sliver of the window is
// grid-always (belowAt 0 or full) but continuously conditional: "gap-rooted".
//
// This script recomputes the continuous classification for every published k,
// then partitions the continuous-conditional forms that are NOT published
// conditionalCandidates into:
//   PATTERN    the known sometimes-below-unachieved pattern
//              (ep-: +21, +2f_{2k-2}, +f_{2k-2}+g_{2k-2}; ep+: +2g_{2k-2})
//   GAP-ROOTED root in-window but belowAt 0 or full on the spot grid
//   OTHER      anything else (would contradict the published classification)
// and records each gap-rooted form's published status (achieved? never-below?
// always-below? unachieved?). It also computes the famF (-f6+g8) ep- root
// series k=7..30 with normalized window positions (entry/exit drift).
//
// Usage: node gaprooted.js            (expects prescan*.json in cwd)
'use strict';
const fs = require('fs');

const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
const cot = x => 1 / Math.tan(x);
const thOf = t => Math.atan(1 / t);

function atomVal(name, w) {
  if (name === '1') return 1;
  const idx = Number(name.slice(1));
  const x = (idx / 2) * w;
  return name[0] === 'g' ? g(x) : f(x);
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
function formVal(atoms, w) {
  let s = 0;
  for (const a of atoms) s += a.sign * a.mult * atomVal(a.name, w);
  return s;
}
function formName(atoms) {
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
function spotsInWindow(tLo, tHi) {
  const spots = [];
  for (let B = 1; B <= 20; B++) {
    for (let A = Math.floor(tLo * B) + 1; A <= Math.ceil(tHi * B); A++) {
      let a = A, b = B;
      while (b) { const t = a % b; a = b; b = t; }
      if (a !== 1) continue;
      const t = A / B;
      if (t > tLo && t < tHi) spots.push(t);
    }
  }
  spots.sort((x, y) => x - y);
  return spots;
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

const FILES = ['prescan12','prescan14','prescan16','prescan18','prescan20','prescan22',
  'prescan24','prescan26','prescan28','prescan30','prescan32','prescan34','prescan36',
  'prescan38','prescan40','prescan42','prescan48','prescan50'];

function main() {
  const report = { script: 'gaprooted.js', files: [], famFSeries: [], otherCount: 0, allOK: true };

  for (const fname of FILES) {
    const d = JSON.parse(fs.readFileSync(fname + '.json', 'utf8'));
    const k = d.k;
    const atomNames = ['1'];
    for (let idx = 2; idx <= 2 * k; idx += 2) { atomNames.push('g' + idx); atomNames.push('f' + idx); }
    const forms = [];
    for (const nm of atomNames) for (const sg of [1, -1]) {
      forms.push([{ name: nm, sign: sg, mult: 1 }]);
      forms.push([{ name: nm, sign: sg, mult: 2 }]);
    }
    for (let i = 0; i < atomNames.length; i++)
      for (let j = i + 1; j < atomNames.length; j++)
        for (const s1 of [1, -1]) for (const s2 of [1, -1])
          forms.push([{ name: atomNames[i], sign: s1, mult: 1 }, { name: atomNames[j], sign: s2, mult: 1 }]);

    const patterns = {
      epminus: ['+21', '+2f' + (2 * k - 2), '+f' + (2 * k - 2) + '+g' + (2 * k - 2)],
      epplus: ['+2g' + (2 * k - 2)]
    };
    const winReport = { source: fname + '.json', k, windows: {} };
    for (const win of ['epminus', 'epplus']) {
      const wd = d.windows[win];
      const tLo = wd.tRange[0], tHi = wd.tRange[1];
      const thLo = thOf(tHi), thHi = thOf(tLo);
      const boxq0 = w => win === 'epminus' ? g(w) + g(k * w) : f(k * w) + g(k * w);
      const spots = spotsInWindow(tLo, tHi);
      const pubCond = new Set(wd.conditionalCandidates.map(c => c.form));
      const pubNever = new Set(wd.neverBelowAchieved);
      const pubAlwaysArr = wd.alwaysBelow;
      const pubAlways = new Set(Array.isArray(pubAlwaysArr) ? pubAlwaysArr.map(c => c.form) : []);

      const extras = [];
      for (const form of forms) {
        const h = th => formVal(form, 2 * th) - boxq0(2 * th);
        const roots = windowRoots(h, thLo, thHi);
        if (roots.length === 0) continue;
        const name = formName(form);
        if (pubCond.has(name)) continue; // published conditional: already covered
        // classification of this continuous-conditional form
        let belowAt = 0;
        for (const t of spots) if (h(thOf(t)) < 0) belowAt++;
        const gapRooted = belowAt === 0 || belowAt === spots.length;
        const cls = patterns[win].includes(name) ? 'PATTERN' : (gapRooted ? 'GAP-ROOTED' : 'OTHER');
        const rootTs = roots.map(r => 1 / Math.tan(r));
        const interior = rootTs.some(rt => rt > tLo * (1 + 1e-12) && rt < tHi * (1 - 1e-12));
        if (!interior) continue; // boundary-degenerate: not continuously conditional
        const entry = {
          form: name, class: cls, roots: rootTs,
          belowAt, spots: spots.length,
          published: {
            achievedNeverBelow: pubNever.has(name),
            achievedAlwaysBelow: pubAlways.has(name),
            inConditionalCandidates: false
          }
        };
        extras.push(entry);
      }
      extras.sort((a, b) => a.roots[0] - b.roots[0]);
      const nOther = extras.filter(e => e.class === 'OTHER').length;
      if (nOther > 0) report.allOK = false;
      report.otherCount += nOther;
      winReport.windows[win] = {
        publishedConditional: wd.conditionalCandidates.length,
        continuousExtras: extras.length,
        pattern: extras.filter(e => e.class === 'PATTERN').map(e => e.form),
        gapRooted: extras.filter(e => e.class === 'GAP-ROOTED'),
        other: extras.filter(e => e.class === 'OTHER').map(e => e.form)
      };
    }
    report.files.push(winReport);
  }

  // famF (-f6+g8) ep- root series, k=7..30, with normalized window position
  for (let k = 7; k <= 30; k++) {
    const tLo = cot(Math.PI / (4 * k - 4)), tHi = cot(Math.PI / (4 * k - 3));
    const h = t => { const w = 2 * thOf(t); return -f(3 * w) + g(4 * w) - (g(w) + g(k * w)); };
    const lo = tLo - 1.5, hi = tHi + 1.5, N = 200000;
    let prev = null, root = null;
    for (let i = 0; i <= N; i++) {
      const t = lo + (hi - lo) * i / N;
      const hv = h(t);
      if (prev !== null && prev.h * hv < 0) { root = t; break; }
      prev = { h: hv };
    }
    const np = root === null ? null : (root - tLo) / (tHi - tLo);
    report.famFSeries.push({ k, root: root, normPos: np, window: [tLo, tHi], inside: np !== null && np > 0 && np < 1 });
  }

  fs.writeFileSync('outputs/gaprooted-battery.json', JSON.stringify(report, null, 1));
  const gap = [];
  for (const f of report.files) for (const w of ['epminus', 'epplus'])
    for (const e of f.windows[w].gapRooted) gap.push('k=' + f.k + ' ' + w + ' ' + e.form + ' root=' + e.roots[0].toFixed(9) + ' belowAt=' + e.belowAt + '/' + e.spots + ' pubNever=' + e.published.achievedNeverBelow + ' pubAlways=' + e.published.achievedAlwaysBelow);
  console.log('GAP-ROOTED instances:\n' + gap.join('\n'));
  console.log('OTHER count (must be 0):', report.otherCount, 'allOK:', report.allOK);
  const famF = report.famFSeries.filter(s => s.inside).map(s => s.k);
  console.log('famF ep- inside-window k range:', famF.length ? famF[0] + '..' + famF[famF.length - 1] : 'none');
}
main();
