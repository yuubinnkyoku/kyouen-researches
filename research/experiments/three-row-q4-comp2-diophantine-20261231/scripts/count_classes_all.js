// Verify: family-based construction yields exactly 72*mult distinct unordered
// translation classes for EVERY canonical span s <= SMAX. Independent of the
// direct counter (which verified observed spans <= 99).
function qset(s) { const m = new Map(); for (let x = 0; 2*x < s; x++) m.set(x*(s-x), x); return m; }
function canonicalSolutions(s) {
  const sols = [];
  for (let a1 = 0; 2*a1 < s; a1++) for (let a2 = 0; 2*a2 < s; a2++)
    if (a1 !== a2 && a2*(s-a2) - 2*a1*(s-a1) === 2) sols.push([a1, a2]);
  return sols;
}
const SMAX = parseInt(process.argv[2] || "200");
// canonical spans
const spans = [];
for (let s = 3; s <= SMAX; s++) if (canonicalSolutions(s).length > 0) spans.push(s);
let pass = 0, fail = 0;
for (const s of spans) {
  const sols = canonicalSolutions(s);
  const triples = new Set();
  const perms = [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
  for (const [ycr, y1, y2] of perms) for (const rho of ["cr","r1","r2"]) {
    let y_rho, uRole, vRole, y_u, y_v;
    if (rho === "cr") { y_rho = ycr; uRole="r1"; vRole="r2"; y_u=y1; y_v=y2; }
    else if (rho === "r1") { y_rho = y1; uRole="cr"; vRole="r2"; y_u=ycr; y_v=y2; }
    else { y_rho = y2; uRole="cr"; vRole="r1"; y_u=ycr; y_v=y1; }
    const du = y_u - y_rho, dv = y_v - y_rho;
    const K = (y_u*y_u - y_rho*y_rho)*dv - (y_v*y_v - y_rho*y_rho)*du;
    const coefs = { [uRole]: -dv, [vRole]: du, [rho]: (dv - du) };
    for (const mincase of ["cr","r1","r2"]) {
      const freeRoles = ["cr","r1","r2"].filter(r => r !== mincase);
      for (const [q0, x0] of qset(s)) {
        const rhs = -(K + coefs[freeRoles[0]] * q0);
        if (rhs % coefs[freeRoles[1]] !== 0) continue;
        const q1 = rhs / coefs[freeRoles[1]];
        if (!qset(s).has(q1)) continue;
        const xs = { [mincase]: 0, [freeRoles[0]]: x0, [freeRoles[1]]: qset(s).get(q1) };
        const pair = (x, y) => [[x, y], [s - x, y]];
        const P = { cr: pair(xs.cr, ycr), r1: pair(xs.r1, y1), r2: pair(xs.r2, y2) };
        const A = [...P.cr, ...P.r1], B = [...P.cr, ...P.r2];
        const others = ["cr","r1","r2"].filter(r => r !== rho);
        for (const c0 of P[others[0]]) for (const c1 of P[others[1]]) {
          const C = [...P[rho], c0, c1];
          const key = JSON.stringify([A, B, C].map(at => at.slice().sort((p,q)=>p[0]-q[0]||p[1]-q[1])).map(at => JSON.stringify(at)).sort());
          triples.add(key);
        }
      }
    }
  }
  const expected = 72 * sols.length;
  const ok = triples.size === expected;
  if (ok) pass++; else { fail++; console.log("FAIL span " + s + ": " + triples.size + " != " + expected); }
}
console.log("# class-count construction check, canonical spans s<=" + SMAX + ": " + spans.length + " spans, " + pass + " PASS, " + fail + " FAIL");
console.log("# every canonical span yields exactly 72*mult distinct unordered translation classes: " + (fail === 0));
