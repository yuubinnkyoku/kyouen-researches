// Cross-check: published sig19 members (K2069 64 + K2072 147) vs my complete class scan.
// For each slope: walk each class orbit mod 9 to find the first k with 9|M (case 3) / 9|L (case 2),
// compute that element's maxchord digit count, take the min over classes;
// must equal the published member_digits.
const { fundUnit } = require('./fm.js');
const fs = require('fs');
const pub = JSON.parse(fs.readFileSync('published_members.json', 'utf8'));
const all = pub.members64.concat(pub.ext147);
const scan = new Map();
for (const l of fs.readFileSync('scan211.ndjson', 'utf8').trim().split('\n')) {
  const r = JSON.parse(l); scan.set(r.A + '/' + r.B + '/' + r.case, r);
}
let ok = 0, bad = [];
const t0 = Date.now();
for (const [A, B, cs, pubDigits] of all) {
  const rec = scan.get(A + '/' + B + '/' + cs);
  if (!rec) { bad.push(A + '/' + B + ' missing from scan'); continue; }
  const P = A * A - B * B, Q = cs === 3 ? A * A - 9 * B * B : (A * A - 9 * B * B) / 9;
  const eps = fundUnit(P * Q);
  const U9 = Number(eps.U % 9n), V9 = Number(eps.V % 9n);
  const P9 = P % 9, Q9 = Q % 9;
  let best = null; // {digits, k, cls}
  for (let ci = 0; ci < rec.classes.length; ci++) {
    const c = rec.classes[ci];
    const M0 = BigInt(c.M), L0 = BigInt(c.L);
    // mod-9 walk to find first k with divisibility
    let m9 = Number(M0 % 9n), l9 = Number(L0 % 9n), k = -1;
    const start = [m9, l9];
    for (let t = 0; t < 20000; t++) {
      const div = cs === 3 ? (m9 % 9 === 0) : (l9 % 9 === 0);
      if (div) { k = t; break; }
      const m2 = (m9 * U9 + P9 * l9 * V9) % 9, l2 = (l9 * U9 + Q9 * m9 * V9) % 9;
      m9 = ((m2 % 9) + 9) % 9; l9 = ((l2 % 9) + 9) % 9;
    }
    if (k < 0) continue; // this orbit never divisible
    if (k === 0) { if (!best || c.maxchord.length < best.digits) best = { digits: c.maxchord.length, k: 0, cls: ci }; continue; }
    // compute element at k: apply eps k times (k small; but verify)
    let M = M0, L = L0;
    for (let s = 0; s < k; s++) {
      const M2 = M * eps.U + BigInt(P) * L * eps.V;
      const L2 = L * eps.U + BigInt(Q) * M * eps.V;
      M = M2; L = L2;
    }
    // maxchord digits of this element
    const Abi = BigInt(A), Bbi = BigInt(B), A3 = cs === 2 ? BigInt(A / 3) : null;
    const a = cs === 3 ? Abi * L - 3n * Bbi * M : Abi * L - Bbi * M;
    const b = cs === 3 ? Abi * M - Bbi * L : A3 * M - Bbi * L;
    const cc = cs === 3 ? Abi * M + Bbi * L : A3 * M + Bbi * L;
    const d = cs === 3 ? Abi * L + 3n * Bbi * M : Abi * L + Bbi * M;
    const mx = a > b ? (a > cc ? (a > d ? a : d) : (cc > d ? cc : d)) : (b > cc ? (b > d ? b : d) : (cc > d ? cc : d));
    const dd = mx.toString().length;
    if (!best || dd < best.digits) best = { digits: dd, k, cls: ci };
  }
  if (!best) { bad.push(A + '/' + B + ' no divisible orbit element found (contradiction with published sig19)'); continue; }
  if (best.digits === pubDigits) ok++;
  else bad.push(A + '/' + B + '/c' + cs + ' pub=' + pubDigits + ' mine=' + best.digits + ' (k=' + best.k + ' cls=' + best.cls + ')');
}
const summary = { checked: all.length, ok, fails: bad.length, failDetails: bad.slice(0, 15), sec: +((Date.now() - t0) / 1000).toFixed(1) };
fs.writeFileSync('xcheck_published_summary.json', JSON.stringify(summary, null, 2));
console.log(JSON.stringify(summary, null, 2));
