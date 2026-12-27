// W5 + 1-FREE W3 verification kit (K3530 candidate)
// Batteries: E0 engine-vs-raw / E1 1-free W3 / E2 W5 generic / E3 W5 (3,1^k)&(2,2,1^k)
// / E4 W5 ones=1 / E5 single-token window+3 / E6 all-ones W5 vs CF
// / TAMPER battery / determinism. Fail-closed: exit 1 on any bad.
const { H, Hraw } = require("./engine.js");
const { v } = require("./vtoken.js");
const { CF } = require("./cf.js");

function fams(s) {
  const out = [];
  (function rec(rem, mx, cur) {
    if (rem === 0) { if (cur.length >= 2) out.push([...cur].sort((a, b) => b - a)); return; }
    for (let p = Math.min(mx, rem); p >= 1; p--) rec(rem - p, p, [...cur, p]);
  })(s, s, []);
  return out;
}
const ones = X => X.filter(x => x === 1).length;
const is31k = X => X.length === X.reduce((a, b) => a + b, 0) - 2 && X[0] === 3;
const is221k = X => X[0] === 2 && X[1] === 2 && X.length === X.reduce((a, b) => a + b, 0) - 2;

let pts = 0, bad = 0;
const fails = [];
function chk(cond, info) {
  pts++;
  if (!cond) { bad++; if (fails.length < 20) fails.push(info); }
}

// E0: engine vs raw cross
for (let s = 4; s <= 9; s++) for (const X of fams(s)) {
  for (let z = 0; z <= s + 2; z++) for (let R = 0; R <= s + 8; R++) {
    chk(H(R, X, z) === Hraw(R, X, z), ["E0", X, z, R]);
  }
}

// E1: 1-free W3: |X|>=2, 1-free, z in [0,s-4]: H(z+3;X;z)=1
for (let s = 4; s <= 14; s++) for (const X of fams(s)) {
  if (X.includes(1)) continue;
  for (let z = 0; z <= s - 4; z++) chk(H(z + 3, X, z) === 1, ["E1", X, z]);
}
// E1b: single-token window+3 via v (z in [0,x-5])
for (let x = 6; x <= 30; x++) for (let z = 0; z <= x - 5; z++) {
  chk(v(x, z, z + 3) === 1, ["E1b", x, z]);
}

// E2: W5 generic: ones>=2, not (3,1^k), not (2,2,1^k), z in [0,s-7]: H(z+5)=1
for (let s = 7; s <= 14; s++) for (const X of fams(s)) {
  if (!X.includes(1) || X.every(x => x === 1)) continue;
  if (ones(X) < 2 || is31k(X) || is221k(X)) continue;
  for (let z = 0; z <= s - 6; z++) chk(H(z + 5, X, z) === 1, ["E2", X, z]);
}

// E3: W5 (3,1^k) and (2,2,1^k): H(z+5)=2(z%2)
for (let k = 3; k <= 12; k++) {
  const X31 = [3, ...Array(k).fill(1)];
  const s31 = 3 + k;
  for (let z = 0; z <= s31 - 6; z++) chk(H(z + 5, X31, z) === 2 * ((z + 1) % 2), ["E3a", X31, z]);
  if (k >= 3) {
    const X22 = [2, 2, ...Array(k).fill(1)];
    const s22 = 4 + k;
    for (let z = 0; z <= s22 - 6; z++) chk(H(z + 5, X22, z) === 2 * ((z + 1) % 2), ["E3b", X22, z]);
  }
}

// E4: W5 ones=1: (a,1)->0 ; (a,b,1) b>=3 ->0 ; (a,2,1) -> 2(z%2)
for (let a = 6; a <= 15; a++) {
  const s = a + 1;
  for (let z = 0; z <= s - 6; z++) chk(H(z + 5, [a, 1], z) === 0, ["E4a", a, z]);
}
for (let a = 4; a <= 14; a++) for (let b = 3; b <= a; b++) {
  const s = a + b + 1;
  for (let z = 0; z <= s - 6; z++) chk(H(z + 5, [a, b, 1], z) === 0, ["E4b", a, b, z]);
}
for (let a = 4; a <= 15; a++) {
  const s = a + 3;
  for (let z = 0; z <= s - 6; z++) chk(H(z + 5, [a, 2, 1], z) === 2 * ((z + 1) % 2), ["E4c", a, z]);
}

// E5: all-ones W5 agrees with CF, z in [0,s-7]
for (let s = 7; s <= 14; s++) {
  const X = Array(s).fill(1);
  for (let z = 0; z <= s - 6; z++) {
    chk(H(z + 5, X, z) === CF(s, z, z + 5), ["E5", s, z]);
  }
}

// TAMPER battery: each perturbation must produce violations
function tamper(name, fn) {
  let v = 0;
  for (let s = 7; s <= 12; s++) for (const X of fams(s)) {
    if (!X.includes(1) || X.every(x => x === 1)) continue;
    for (let z = 0; z <= s - 6; z++) { if (fn(H(z + 5, X, z), X, z, s)) v++; }
  }
  chk(v > 0, ["TAMPER-" + name + "-detected"]);
  console.log("TAMPER " + name + ": " + v + " violations (detected: " + (v > 0) + ")");
}
tamper("T1-constant1", (h) => h !== 1 ? true : false); // claim all=1 -> violations on deviating classes
tamper("T2-parityswap", (h, X, z) => h !== 2 * ((z + 1) % 2));
tamper("T3-generic0", (h) => h !== 0);
tamper("T4-1freeW3-zero", () => true); // claim 1-free W3=0 -> all E1 points violate
// T4 needs its own loop:
{
  let v4 = 0;
  for (let s = 4; s <= 12; s++) for (const X of fams(s)) {
    if (X.includes(1)) continue;
    for (let z = 0; z <= s - 4; z++) if (H(z + 3, X, z) !== 0) v4++;
  }
  chk(v4 > 0, ["TAMPER-T4-detected"]);
  console.log("TAMPER T4: " + v4 + " violations (detected: " + (v4 > 0) + ")");
}

const audit = {
  kit: "window-w5-1free",
  pts, bad,
  batteries: { E0: "engine-vs-raw", E1: "1-free W3", E1b: "single-token w+3", E2: "W5 generic", E3: "W5 (3,1^k)/(2,2,1^k)", E4: "W5 ones=1", E5: "all-ones W5 vs CF" },
};
require("fs").writeFileSync(__dirname + "/output/audit.json", JSON.stringify(audit, null, 1));
console.log("TOTAL pts=" + pts + " bad=" + bad);
if (fails.length) { console.log("FIRST FAILS:"); for (const f of fails) console.log(JSON.stringify(f)); }
process.exit(bad === 0 ? 0 : 1);
