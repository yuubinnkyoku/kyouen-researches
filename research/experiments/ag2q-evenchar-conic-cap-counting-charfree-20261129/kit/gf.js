// K1429 kit: GF(2^h) arithmetic (log/exp tables). moduli: h2:0x7 h3:0xB h4:0x13 h5:0x25 h6:0x43
'use strict';
function GF(h) {
  const q = 1 << h, mod = {2:0x7,3:0xB,4:0x13,5:0x25,6:0x43,7:0x83}[h];
  const exp = new Array(2*q).fill(0), log = new Array(q).fill(0);
  let x = 1;
  for (let i = 0; i < q-1; i++) { exp[i] = x; log[x] = i; x <<= 1; if (x & q) x ^= mod; }
  for (let i = q-1; i < 2*q-1; i++) exp[i] = exp[i-(q-1)];
  const mul = (a,b) => (a===0||b===0) ? 0 : exp[log[a]+log[b]];
  const inv = a => a === 0 ? 0 : exp[(q-1-log[a]) % (q-1)]; // g^(q-1-log a): true inverse
  return {q, mul, inv, add:(a,b)=>a^b, exp, log};
}
module.exports = { GF };
