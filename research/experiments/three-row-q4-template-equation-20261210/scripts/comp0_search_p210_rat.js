// パターン {0,0,1} の有理解探索（S0=0 正規化、matching 1）
// (i): dz*S2 = 2*dy*S1  → S2 = 2*dy*S1/dz
// u = z0^2 - 2*y0^2 + 2 = -x0^2  → x0^2 = 2*y0^2 - z0^2 - 2
// E1: x_c^2 + z_d^2 - S1*x_c - S1*z_d + 2*v + 2 = 0, v = (S1^2-dy^2)/4
// 有理数は [num, den] で
const gcd = (a,b) => { a=Math.abs(a); b=Math.abs(b); while(b){[a,b]=[b,a%b];} return a||1; };
const Q = (n, d=1) => { if (d<0){n=-n;d=-d;} const g=gcd(n,d); return [n/g, d/g]; };
const qadd = (a,b) => Q(a[0]*b[1]+b[0]*a[1], a[1]*b[1]);
const qsub = (a,b) => Q(a[0]*b[1]-b[0]*a[1], a[1]*b[1]);
const qmul = (a,b) => Q(a[0]*b[0], a[1]*b[1]);
const qeq = (a,b) => a[0]===b[0] && a[1]===b[1];
const qis0 = a => a[0]===0;
function qsqrt(a) { // 有理平方根なら [r] を返す
  if (a[0] < 0) return null;
  // a = n/d → sqrt = sqrt(n*d)/d
  let n = a[0]*a[1], d = a[1];
  const r = Math.round(Math.sqrt(n));
  if (r*r !== n) return null;
  return Q(r, d);
}
function main() {
  let found = 0, checked = 0;
  for (let dy = 1; dy <= 10; dy++)
  for (let dz = 1; dz <= 10; dz++)
  for (let pn = -120; pn <= 120; pn++)
  for (let pd = 1; pd <= 10; pd++) {
    const S1 = Q(pn, pd);
    if (qis0(S1)) continue;
    const S2 = qmul(Q(2*dy), qdiv(S1, Q(dz)));
    if (qis0(S2)) continue;
    if (qeq(S1,S2)) continue;
    const y0 = qdiv(qadd(S1, Q(dy)), Q(2)), y1 = qsub(S1, y0);
    const z0 = qdiv(qadd(S2, Q(dz)), Q(2)), z1 = qsub(S2, z0);
    const v = qmul(y0, y1);
    const x0sq = qsub(qmul(Q(2), qmul(y0,y0)), qadd(qmul(z0,z0), Q(2)));
    const x0 = qsqrt(x0sq);
    if (!x0) continue;
    checked++;
    for (const sx of [1,-1]) {
      const xc = qmul(Q(sx), x0);
      for (const zd of [z0, z1]) {
        // E1: xc^2 + zd^2 - S1*xc - S1*zd + 2v + 2 = 0
        const e = qadd(qadd(qmul(xc,xc), qmul(zd,zd)),
                  qsub(qmul(qneg(S1), qadd(xc, zd)), qneg(qadd(qmul(Q(2),v), Q(2)))));
        if (qis0(e)) {
          console.log(`dy=${dy} dz=${dz} S1=${S1} S2=${S2} y0=${y0} z0=${z0} x0=${x0} xc=${xc} zd=${zd}`);
          found++;
          if (found > 10) { console.log(`checked(sq ok)=${checked}`); return; }
        }
      }
    }
  }
  console.log(`rational solutions found: ${found}, square-ok checked: ${checked}`);
}
function qdiv(a,b){ return qmul(a, Q(b[1], b[0])); }
function qneg(a){ return Q(-a[0], a[1]); }
main();
