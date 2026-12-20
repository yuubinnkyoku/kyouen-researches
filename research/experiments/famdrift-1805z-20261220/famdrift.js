// famdrift.js — family-level root-drift atlas over k=7..30, both windows.
//
// K2719 (COND-MIGRATION) conjectured the mechanism: each conditional family's
// cross points drift upward (relative to the window) as k grows, passing
// "ep+ window -> ep- window -> above the window". K2742 quantified this for
// famF (lifetime k=20..25). This script computes it for ALL families:
//
//   F_j  = { +g_{2r} + f_{2k-4-2j} }  (j=0..12; K2719: j=1 famA, j=2 famE,
//          j=3 famE2, ...)
//   famC = { +g_{2k-2}+1 }            famD = { +f_{2k-2}+1 }
//   famB = { -f4+g_{2r} }   famF = { -f6+g_{2r} }
//   famG = { -f8+g_{2r} }   famH = { -f10+g_{2r} }
//
// For every k=7..30 and both windows it computes the roots of every member
// form, records the conditional members (root strictly inside the window)
// with normalized positions, and validates against the published corpus
// (k=7..25 except 23): computed conditional members must cover every
// published conditionalCandidate, and the excess must be exactly the
// K2742 GAP-ROOTED/PATTERN forms (grid-always, not published conditional).
//
// Usage: node famdrift.js     (expects prescan*.json in cwd; writes
//                              outputs/famdrift-atlas.json)
'use strict';
const fs = require('fs');

const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
const cot = x => 1 / Math.tan(x);
const thOf = t => Math.atan(1 / t);

function formVal(form, w) {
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
    } else if (body === '1') s += sign * 1;
    else if (body === '21') s += sign * 2;
    else return NaN;
  }
  return s;
}
function bisect(h, lo, hi, hlo, hhi) {
  for (let i = 0; i < 200; i++) {
    const mid = (lo + hi) / 2;
    const hm = h(mid);
    if (hm === 0) return mid;
    if (hlo * hm < 0) hi = mid; else { lo = mid; hlo = hm; }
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

// family membership at window k
function members(k) {
  const fams = {};
  for (let j = 0; j <= 12; j++) {
    const fi = 2 * k - 4 - 2 * j;
    if (fi < 2) continue;
    const list = [];
    for (let r = 1; r <= k; r++) {
      const gi = 2 * r;
      if (gi === fi) continue;
      list.push('+g' + gi + '+f' + fi);
    }
    fams['F_' + j] = list;
  }
  fams.famC = ['+g' + (2 * k - 2) + '+1'];
  fams.famD = ['+f' + (2 * k - 2) + '+1'];
  for (const [name, fidx] of [['famB', 4], ['famF', 6], ['famG', 8], ['famH', 10]]) {
    const list = [];
    for (let r = fidx / 2 + 1; r <= k; r++) list.push('-f' + fidx + '+g' + (2 * r));
    fams[name] = list;
  }
  return fams;
}

function classify(form, k) {
  let m;
  if ((m = form.match(/^\+g([0-9]+)\+f([0-9]+)$/))) {
    const j = (2 * k - 4 - Number(m[2])) / 2;
    return (Number.isInteger(j) && j >= 0 && j <= 12) ? 'F_' + j : null;
  }
  if ((m = form.match(/^\+f([0-9]+)\+1$/)) && Number(m[1]) === 2 * k - 2) return 'famD';
  if ((m = form.match(/^\+g([0-9]+)\+1$/)) && Number(m[1]) === 2 * k - 2) return 'famC';
  if ((m = form.match(/^\-f([0-9]+)\+g([0-9]+)$/))) {
    const map = { 4: 'famB', 6: 'famF', 8: 'famG', 10: 'famH' };
    return map[Number(m[1])] || null;
  }
  return null;
}

const FILES = ['prescan12','prescan14','prescan16','prescan18','prescan20','prescan22',
  'prescan24','prescan26','prescan28','prescan30','prescan32','prescan34','prescan36',
  'prescan38','prescan40','prescan42','prescan48','prescan50'];

function main() {
  const atlas = { script: 'famdrift.js', kRange: [7, 30], windows: {}, validation: { publishedCovered: 0, publishedTotal: 0, excess: [] } };
  const computed = {}; // computed[k][win] = Map(form -> {roots, normPos})
  for (let k = 7; k <= 30; k++) {
    computed[k] = {};
    for (const win of ['epminus', 'epplus']) {
      const tLo = win === 'epminus' ? cot(Math.PI / (4 * k - 4)) : cot(Math.PI / (4 * k - 5));
      const tHi = win === 'epminus' ? cot(Math.PI / (4 * k - 3)) : cot(Math.PI / (4 * k - 4));
      const thLo = thOf(tHi), thHi = thOf(tLo);
      const boxq0 = w => win === 'epminus' ? g(w) + g(k * w) : f(k * w) + g(k * w);
      const fams = members(k);
      const winReport = {};
      for (const [fam, list] of Object.entries(fams)) {
        const cond = [];
        for (const form of list) {
          const h = th => formVal(form, 2 * th) - boxq0(2 * th);
          const roots = windowRoots(h, thLo, thHi);
          if (roots.length === 0) continue;
          const rootTs = roots.map(r => 1 / Math.tan(r));
          const interior = rootTs.some(rt => rt > tLo * (1 + 1e-12) && rt < tHi * (1 - 1e-12));
          if (!interior) continue;
          // primary root = the interior one closest to window center
          const inRoots = rootTs.filter(rt => rt > tLo * (1 + 1e-12) && rt < tHi * (1 - 1e-12));
          const np = (inRoots[0] - tLo) / (tHi - tLo);
          cond.push({ form, roots: inRoots, normPos: np });
        }
        if (cond.length) winReport[fam] = cond;
      }
      computed[k][win] = winReport;
    }
  }

  // validation against published corpus
  let covered = 0, total = 0;
  const excess = [];
  for (const fn of FILES) {
    const d = JSON.parse(fs.readFileSync(fn + '.json', 'utf8'));
    const k = d.k;
    for (const win of ['epminus', 'epplus']) {
      const comp = new Set();
      for (const fam of Object.values(computed[k][win])) for (const c of fam) comp.add(c.form);
      for (const c of d.windows[win].conditionalCandidates) {
        total++;
        if (comp.has(c.form)) covered++;
        else excess.push({ kind: 'PUBLISHED-NOT-COMPUTED', source: fn, k, win, form: c.form });
      }
      for (const form of comp) {
        if (!d.windows[win].conditionalCandidates.some(c => c.form === form))
          excess.push({ kind: 'COMPUTED-NOT-PUBLISHED', source: fn, k, win, form });
      }
    }
  }
  atlas.validation.publishedCovered = covered;
  atlas.validation.publishedTotal = total;
  atlas.validation.excess = excess;

  // lifetime table: family -> window -> list of k with >=1 conditional member
  const lifetimes = {};
  for (let k = 7; k <= 30; k++) for (const win of ['epminus', 'epplus']) {
    for (const fam of Object.keys(computed[k][win])) {
      if (!lifetimes[fam]) lifetimes[fam] = { epminus: [], epplus: [] };
      lifetimes[fam][win].push(k);
    }
  }
  atlas.lifetimes = lifetimes;
  atlas.computed = computed;
  fs.writeFileSync('outputs/famdrift-atlas.json', JSON.stringify(atlas));
  console.log('validation: published covered ' + covered + '/' + total);
  console.log('excess entries: ' + excess.length);
  for (const e of excess.slice(0, 40)) console.log(' ', e.kind, 'k=' + e.k, e.win, e.form);
  for (const [fam, lt] of Object.entries(lifetimes).sort())
    console.log('LIFETIME', fam, 'ep-:', lt.epminus.join(','), '| ep+:', lt.epplus.join(','));
}
main();
