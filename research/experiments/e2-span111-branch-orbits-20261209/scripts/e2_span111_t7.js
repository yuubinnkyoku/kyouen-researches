// e2_span111_t7.js: T7 integrality criterion verification.
// Derivation: d2 = [(r-w)(r-3w) +- s]/(2(r-3w)), A = r-3w:
//   d2 = w + (A^2 +- s)/(2A)  =>  d2 integral (both signs together)
//        <=> A | s  and  (A + s/A) even.
// Verify: (a) all 420 census points (must satisfy the criterion);
//         (b) neg(52,29) orbit members: reconstructing side satisfies, r-flip side fails.
const fs = require('fs');
const isqrtB = n => { if (n < 2n) return n; let x = 1n << (BigInt(n.toString().length) / 2n + 1n); while (x*x > n) x /= 2n; while (x*x <= n) x *= 2n; let y = (x + n/x)/2n; while (y < x) { x = y; y = (x + n/x)/2n; } return x; };
function criterion(w, r, p, q) {
  const c = w*w + 1n;
  const num = 2n*c*(p*p - q*q), den = p*q;
  const absnum = num < 0n ? -num : num;
  if (absnum % den !== 0n) return { ok: false, why: 's non-integral' };
  const s = absnum / den;
  const A = r - 3n*w;
  if (A === 0n) return { ok: null, why: 'A=0 linear case' };
  if (s % A !== 0n) return { ok: false, why: `A does not divide s` };
  const t = s / A;
  if (((A + t) % 2n) !== 0n) return { ok: false, why: 'parity' };
  return { ok: true, s };
}
// (a) census points with their branch (p,q)
const bt = fs.readFileSync('output/e2_branch_table_1m.log', 'utf8');
const reBT = /^(\d+) \| \((-?\d+),(-?\d+)\) \| (-?\d+):(-?\d+) \| (pos|neg)\((\d+),(\d+)\) \| (.+) \| (\d+)$/gm;
const btMap = new Map(); let m;
while ((m = reBT.exec(bt)) !== null) btMap.set(`${m[2]},${m[3]}`, { p: BigInt(m[7]), q: BigInt(m[8]) });
const cens = fs.readFileSync('output/e2_w_census_1m.log', 'utf8');
const reC = /\((-?\d+),(-?\d+),(-?\d+),(\d+)\)/g;
let aOK = 0, aBAD = 0, aNull = 0;
while ((m = reC.exec(cens)) !== null) {
  const d1 = BigInt(m[1]), d2 = BigInt(m[2]), r = BigInt(m[3]);
  const w = d1 - d2;
  const b = btMap.get(`${w},${r}`);
  if (!b) { aBAD++; console.log(`# T7a no branch for (w,r)=(${w},${r})`); continue; }
  const cr = criterion(w, r, b.p, b.q);
  if (cr.ok === true) aOK++; else if (cr.ok === null) aNull++; else { aBAD++; console.log(`# T7a FAIL (w,r)=(${w},${r}) branch(${b.p},${b.q}): ${cr.why}`); }
}
console.log(`# T7a census: OK=${aOK} null(A=0)=${aNull} FAIL=${aBAD}`);
// (b) neg(52,29) orbits: reconstructing side passes, r-flip side fails
const U = 836977699n, V = 2032062n;
const act = (w, r, sgn) => sgn > 0 ? [U*w + 754n*V*r, 225n*V*w + U*r] : [U*w - 754n*V*r, U*r - 225n*V*w];
let bPass = 0, bFail = 0, bErr = 0;
const Dfun = (a,b,c) => (a*a+1n)*(2n*c-3n*b)+(b*b+4n)*(3n*a-c)+(c*c+9n)*(b-2n*a);
for (const seed of [[99n,-54n],[91889n,50196n]]) { // one reconstructing seed per orbit
  for (const sgn of [1,-1]) {
    let cur = [seed[0], seed[1]];
    for (let k = 0; k < 4; k++) {
      const [w, r] = cur;
      // reconstructing side: criterion must PASS
      const cr = criterion(w, r, 52n, 29n);
      if (cr.ok !== true) { bErr++; console.log(`# T7b ERROR reconstructing (w,r)=(${w},${r}) criterion=${JSON.stringify(cr)}`); }
      else bPass++;
      // r-flip side: criterion must FAIL (these do not reconstruct)
      const crf = criterion(w, -r, 52n, 29n);
      if (crf.ok === false) bFail++; else { bErr++; console.log(`# T7b ERROR r-flip (w,r)=(${w},${-r}) criterion=${JSON.stringify(crf)} (expected FAIL)`); }
      cur = act(cur[0], cur[1], sgn);
    }
  }
}
console.log(`# T7b neg(52,29) orbits: reconstructing-side PASS=${bPass}, r-flip-side FAIL(as expected)=${bErr === 0 ? bFail : 'ERR'}`);
console.log(aBAD === 0 && bErr === 0 ? '# T7 ALL PASS' : '# T7 HAS FAILURES');
