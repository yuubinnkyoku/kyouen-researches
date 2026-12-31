#!/usr/bin/env node
// K8267 next-task 1: full role-family enumeration for comp2 template spans.
// Structure theorem D (K2068) => every comp2 triple has:
//   rows (cr, r1, r2) = permutation of (0,1,2); pairs {x, s-x} per row (chord sum s, min=0);
//   C = 211: 2-point row rho, one point from each other pair.
// det4zero (concyclicity) is x-choice invariant; in q = x(s-x):
//   (−q_u + q_rho + y_u²−y_rho²)(y_v−y_rho) = (−q_v + q_rho + y_v²−y_rho²)(y_u−y_rho)
// i.e.  −(y_v−y_rho)·q_u + (y_u−y_rho)·q_v + ((y_v−y_rho)−(y_u−y_rho))·q_rho
//       + (y_u²−y_rho²)(y_v−y_rho) − (y_v²−y_rho²)(y_u−y_rho) = 0
function qset(s) { const m = new Map(); for (let x = 0; 2*x < s; x++) m.set(x*(s-x), x); return m; }
const SMAX = parseInt(process.argv[2] || "400");
const spans = new Map();
let checked = 0;
for (let s = 3; s <= SMAX; s++) {
  const qs = qset(s);
  const perms = [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
  for (const [ycr, y1, y2] of perms) {
    for (const rho of ["cr","r1","r2"]) {
      let y_rho, y_u, y_v;
      if (rho === "cr") { y_rho = ycr; y_u = y1; y_v = y2; }
      else if (rho === "r1") { y_rho = y1; y_u = ycr; y_v = y2; }
      else { y_rho = y2; y_u = ycr; y_v = y1; }
      const du = y_u - y_rho, dv = y_v - y_rho;
      // condition: −dv·q_u + du·q_v + (dv−du)·q_rho + K = 0
      const K = (y_u*y_u - y_rho*y_rho)*dv - (y_v*y_v - y_rho*y_rho)*du;
      const roles = ["cr","r1","r2"].filter(r => r !== rho);
      const slot = { [rho]: "rho", [roles[0]]: "u", [roles[1]]: "v" };
      const coefs = { u: -dv, v: du, rho: (dv - du) };
      for (const mincase of ["cr","r1","r2"]) {
        const freeRoles = ["cr","r1","r2"].filter(r => r !== mincase);
        for (const [q0, x0] of qs) {
          const s0 = slot[freeRoles[0]];
          const s1 = slot[freeRoles[1]];
          const rhs = -(K + coefs[s0] * q0);
          if (rhs % coefs[s1] !== 0) continue;
          const q1 = rhs / coefs[s1];
          if (!qs.has(q1)) continue;
          checked++;
          if (!spans.has(s)) spans.set(s, []);
          spans.get(s).push(`p${ycr}${y1}${y2}-r${rho}-m${mincase}-x${x0},${qs.get(q1)}`);
        }
      }
    }
  }
}
const all = [...spans.keys()].sort((a,b)=>a-b);
console.log("# family universality spans s<=" + SMAX + ": count=" + all.length);
console.log(JSON.stringify(all.filter(x=>x<=200)));
const canon = new Set();
for (let a2 = 1; a2 <= 2*SMAX+10; a2++) {
  const n = a2*a2+4;
  for (let u = 1; u <= a2; u++) {
    if (n % u !== 0 || (u - a2) % 2 !== 0) continue;
    const v = n/u; if ((v-u) % 2 !== 0) continue;
    const a1 = (a2-u)/2, s = a2 + (v-u)/2;
    if (s < 3 || 2*a2 >= s || 2*a1 >= s || s > SMAX) continue;
    canon.add(s);
  }
}
const canonArr = [...canon].sort((a,b)=>a-b);
console.log("# canonical count: " + canonArr.length);
console.log("# extra (family not canonical): " + JSON.stringify(all.filter(x=>!canon.has(x))));
console.log("# missing (canonical not family): " + JSON.stringify(canonArr.filter(x=>!spans.has(x))));
console.log("# configs: " + checked);
