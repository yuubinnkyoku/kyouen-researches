// Per-family span sets: which of the 54 role families contribute which spans (s<=400)
function qset(s) { const m = new Map(); for (let x = 0; 2*x < s; x++) m.set(x*(s-x), x); return m; }
const SMAX = 400;
const famSpans = new Map(); // family key -> Set of spans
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
      const K = (y_u*y_u - y_rho*y_rho)*dv - (y_v*y_v - y_rho*y_rho)*du;
      const roles = ["cr","r1","r2"].filter(r => r !== rho);
      const slot = { [rho]: "rho", [roles[0]]: "u", [roles[1]]: "v" };
      const coefs = { u: -dv, v: du, rho: (dv - du) };
      for (const mincase of ["cr","r1","r2"]) {
        const key = `p${ycr}${y1}${y2} rho=${rho} min=${mincase}`;
        const freeRoles = ["cr","r1","r2"].filter(r => r !== mincase);
        for (const [q0, x0] of qs) {
          const s0 = slot[freeRoles[0]], s1 = slot[freeRoles[1]];
          const rhs = -(K + coefs[s0] * q0);
          if (rhs % coefs[s1] !== 0) continue;
          const q1 = rhs / coefs[s1];
          if (!qs.has(q1)) continue;
          if (!famSpans.has(key)) famSpans.set(key, new Set());
          famSpans.get(key).add(s);
        }
      }
    }
  }
}
const canon = new Set([3,9,15,19,21,24,33,35,37,48,51,53,55,57,63,73,80,81,87,89,96,99,109,111,117,120,123,125,129,135,136,141,143,144,147,153,163,165,168,177,189,195,201,204,209,210,215,216,219,221,225,226,228,231,233,234,236,240,243,244,247,249,251,255,256,258,261,264,265,267,270,273,276,279,280,281,284,285,286,288,289,291,292,294,295,297,299,300,301,304,306,307,309,312,313,315,316,318,321,324,325,326,327,329,330,331,333,336,337,339,340,342,343,344,345,348,350,351,352,353,354,355,357,358,360,361,363,364,366,368,369,370,371,372,373,375,376,378,379,380,381,382,384,385,386,387,388,389,390,391,392,393,395,396,397,398,400].slice(0, 82));
// recompute canon properly
canon.clear();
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
const rows = [];
for (const [key, set] of famSpans) {
  const arr = [...set].sort((a,b)=>a-b);
  const extra = arr.filter(x => !canon.has(x));
  rows.push({ key, n: arr.length, extra: extra.length, first: arr.slice(0, 8) });
}
rows.sort((a,b) => b.n - a.n);
console.log("families with solutions:", rows.length, "/ 54");
for (const r of rows) console.log(`${r.key}  n=${r.n} extra=${r.extra} first=[${r.first.join(",")}]`);
