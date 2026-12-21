'use strict';
// determinism52.js — run-1 vs run-2 comparison for the s52 prescan kit.
// Normalization: every "elapsedMs":<n> normalized to "elapsedMs":0 (the only
// nondeterministic field), same convention as the K2740 s50 kit determinism.txt.
const fs = require('fs');
const crypto = require('crypto');
function norm(s) { return s.replace(/"elapsedMs":\d+/g, '"elapsedMs":0'); }
function sha(s) { return crypto.createHash('sha256').update(s).digest('hex'); }
const pairs = [
  ['run1-epminus.jsonl', 'run2-epminus.jsonl'],
  ['run1-epplus.jsonl', 'run2-epplus.jsonl'],
];
const out = { script: 'determinism52.js', checks: [], allOK: true };
for (const [f1, f2] of pairs) {
  const a = fs.readFileSync(f1, 'utf8'), b = fs.readFileSync(f2, 'utf8');
  const na = norm(a), nb = norm(b);
  const ok = na === nb;
  out.checks.push({
    files: [f1, f2], lines1: a.trim().split('\n').length, lines2: b.trim().split('\n').length,
    normalizedIdentical: ok,
    sha256_1: sha(na), sha256_2: sha(nb),
  });
  if (!ok) out.allOK = false;
}
const m1 = fs.readFileSync('outputs/prescan52-run1.json', 'utf8');
const m2 = fs.readFileSync('outputs/prescan52-run2.json', 'utf8');
const pub = fs.readFileSync('outputs/prescan52.json', 'utf8');
const nm1 = norm(m1), nm2 = norm(m2), npub = norm(pub);
const mergeOK = nm1 === nm2 && nm1 === npub;
out.checks.push({
  files: ['outputs/prescan52-run1.json', 'outputs/prescan52-run2.json', 'outputs/prescan52.json'],
  rawBytes: [m1.length, m2.length, pub.length],
  normalizedIdentical: mergeOK,
  sha256_published_normalized: sha(npub),
});
if (!mergeOK) out.allOK = false;
out.rawSha256 = {
  'outputs/prescan52.json': sha(pub),
  'outputs/prescan52-run1.json': sha(m1),
  'outputs/prescan52-run2.json': sha(m2),
};
function altNorm(p) {
  const o = JSON.parse(fs.readFileSync(p, 'utf8'));
  function strip(x) {
    if (Array.isArray(x)) return x.map(strip);
    if (x && typeof x === 'object') {
      const r = {}; for (const k of Object.keys(x).sort()) { if (k === 'elapsedMs') continue; r[k] = strip(x[k]); } return r;
    }
    return x;
  }
  return JSON.stringify(strip(o));
}
const alt1 = altNorm('outputs/prescan52-run1.json'), alt2 = altNorm('outputs/prescan52-run2.json');
out.altNormalizationIdentical = alt1 === alt2;
out.altSha256 = sha(alt1);
if (!out.altNormalizationIdentical) out.allOK = false;
console.log(JSON.stringify(out, null, 1));
