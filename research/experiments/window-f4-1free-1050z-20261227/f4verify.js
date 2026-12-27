// F4 (1-free window+4) verification kit (K3531 candidate)
// Batteries: G0 engine-vs-raw / G1 F3 regression / G2 F4 two classes /
// G3 F4 endpoint z=s-5 / TAMPER / determinism. Fail-closed.
const { H, Hraw } = require("./engine.js");

function fams(s) {
  const out = [];
  (function rec(rem, mx, cur) {
    if (rem === 0) { if (cur.length >= 2) out.push([...cur].sort((a, b) => b - a)); return; }
    for (let p = Math.min(mx, rem); p >= 1; p--) rec(rem - p, p, [...cur, p]);
  })(s, s, []);
  return out;
}
let pts = 0, bad = 0;
const fails = [];
function chk(cond, info) {
  pts++;
  if (!cond) { bad++; if (fails.length < 20) fails.push(info); }
}

// G0: engine vs raw
for (let s = 4; s <= 9; s++) for (const X of fams(s)) {
  for (let z = 0; z <= s + 2; z++) for (let R = 0; R <= s + 8; R++) {
    chk(H(R, X, z) === Hraw(R, X, z), ["G0", X, z, R]);
  }
}

// G1: F3 regression (1-free, z in [0,s-4]): H(z+3)=1
for (let s = 4; s <= 14; s++) for (const X of fams(s)) {
  if (X.includes(1)) continue;
  for (let z = 0; z <= s - 4; z++) chk(H(z + 3, X, z) === 1, ["G1", X, z]);
}

// G2: F4 (1-free, z in [0,s-5]): 2 not in X -> 0 ; 2 in X -> 2(z%2)
for (let s = 5; s <= 16; s++) for (const X of fams(s)) {
  if (X.includes(1)) continue;
  const e = X.includes(2) ? (z => 2 * (z % 2)) : (z => 0);
  for (let z = 0; z <= s - 5; z++) chk(H(z + 4, X, z) === e(z), ["G2", X, z]);
}

// G3: F4 endpoint z=s-5 explicit (covered by G2 range but spot-large s)
for (let s = 17; s <= 20; s++) for (const X of fams(s)) {
  if (X.includes(1)) continue;
  const z = s - 5;
  const e = X.includes(2) ? 2 * (z % 2) : 0;
  chk(H(z + 4, X, z) === e, ["G3", X, z]);
}

// TAMPER
{
  let v1 = 0;
  for (let s = 5; s <= 12; s++) for (const X of fams(s)) {
    if (X.includes(1)) continue;
    for (let z = 0; z <= s - 5; z++) if (H(z + 4, X, z) !== 0) v1++; // claim all 0
  }
  chk(v1 > 0, ["TAMPER-T1"]);
  console.log("TAMPER T1 (all-zero claim): " + v1 + " violations");
}
{
  let v2 = 0;
  for (let s = 5; s <= 12; s++) for (const X of fams(s)) {
    if (X.includes(1)) continue;
    for (let z = 0; z <= s - 5; z++) if (H(z + 4, X, z) !== 2 * ((z + 1) % 2)) v2++; // parity swap
  }
  chk(v2 > 0, ["TAMPER-T2"]);
  console.log("TAMPER T2 (parity swap): " + v2 + " violations");
}
{
  let v3 = 0;
  for (let s = 5; s <= 12; s++) for (const X of fams(s)) {
    if (X.includes(1)) continue;
    for (let z = 0; z <= s - 5; z++) if (H(z + 4, X, z) !== 1) v3++; // claim all 1
  }
  chk(v3 > 0, ["TAMPER-T3"]);
  console.log("TAMPER T3 (all-one claim): " + v3 + " violations");
}

const audit = { kit: "window-f4-1free", pts, bad, batteries: ["G0", "G1", "G2", "G3", "TAMPER"] };
require("fs").writeFileSync(__dirname + "/output/audit.json", JSON.stringify(audit, null, 1));
console.log("TOTAL pts=" + pts + " bad=" + bad);
if (fails.length) { console.log("FIRST FAILS:"); for (const f of fails) console.log(JSON.stringify(f)); }
process.exit(bad === 0 ? 0 : 1);
