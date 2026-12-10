// Verify reformulation: (k,a,b) nondegenerate solution of
//   b^2-kb+2a(k-a)+2=0  <=>  x=(k+w)/2, y=(k-w)/2=b with x^2+y^2+4=u^2,
//   k=x+y, a=(x+y-u)/2, x>y>=1.
// Cross-check counts both ways to X=5000 and spot-check known solutions.
'use strict';
function solsDirect(K) {
  const out = [];
  for (let k = 3; k <= K; k++) {
    const umin0 = Math.ceil(Math.sqrt((k * k + 8) / 2));
    const umin = (umin0 + k) % 2 !== 0 ? umin0 + 1 : umin0;
    for (let u = umin; u <= k; u += 2) {
      const D = 2 * u * u - k * k - 8;
      if (D < 0) continue;
      const w = Math.round(Math.sqrt(D));
      if (w * w !== D || (k - w) % 2 !== 0 || w === 0) continue;
      const b = (k - w) / 2;
      if (b < 1 || 2 * b > k) continue;
      out.push({ k, a: (k - u) / 2, b });
    }
  }
  return out;
}
function solsReform(K) {
  const out = [];
  for (let x = 2; x <= K; x++) {
    for (let y = 1; y < x; y++) {
      if (x + y > K) break;
      const N = x * x + y * y + 4;
      const u = Math.round(Math.sqrt(N));
      if (u * u !== N) continue;
      const k = x + y, a = (k - u) / 2;
      if (a < 0 || (k - u) % 2 !== 0) continue;
      out.push({ k, a, b: y, x, y, u });
    }
  }
  return out;
}
for (const X of [500, 2000, 5000]) {
  const A = solsDirect(X), B = solsReform(X);
  const key = s => s.k + '/' + s.a + '/' + s.b;
  const sa = new Set(A.map(key)), sb = new Set(B.map(key));
  const same = A.length === B.length && A.every(s => sb.has(key(s)));
  console.log(`X=${X}: direct=${A.length} reform=${B.length} ${same ? 'MATCH (bijective)' : 'MISMATCH'}`);
  if (!same) {
    for (const s of A) if (!sb.has(key(s))) { console.log('  only direct: ' + key(s)); break; }
    for (const s of B) if (!sa.has(key(s))) { console.log('  only reform: ' + key(s)); break; }
  }
}
const B = solsReform(60);
console.log('reform solutions k<=60: ' + B.map(s => `k=${s.k}(x=${s.x},y=${s.y},u=${s.u})`).join(' '));
