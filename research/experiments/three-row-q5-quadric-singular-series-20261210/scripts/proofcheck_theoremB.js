'use strict';
// 証明の正規化ステップの独立検証:
// (1) (u,v)対応が4対1: A_k(h) = N/4, N = #{(u,v) mod 2^{k+1}: u≡v mod 2 coordwise, u1v1+u2v2 ≡ h mod 2^k}
// (2) M'_j(t) = 2^{3j} (shifted form Q' = A^2+A+B^2-C^2-C-D^2)
function Acount(k, h) {
  const M = 1 << k;
  let c = 0;
  for (let a = 0; a < M; a++) for (let b = 0; b < M; b++) for (let cc = 0; cc < M; cc++) for (let d = 0; d < M; d++) {
    if ((a*a + b*b - cc*cc - d*d - h) % M === 0) c++;
  }
  return c;
}
function Ncount(k, h) {
  const M = 1 << (k + 1), Mk = 1 << k;
  let c = 0;
  for (let u1 = 0; u1 < M; u1++) for (let u2 = 0; u2 < M; u2++) for (let v1 = 0; v1 < M; v1++) for (let v2 = 0; v2 < M; v2++) {
    if (((u1 - v1) & 1) !== 0 || ((u2 - v2) & 1) !== 0) continue;
    if ((u1*v1 + u2*v2 - h) % Mk === 0) c++;
  }
  return c;
}
function Mprime(j, t) {
  const M = 1 << j;
  let c = 0;
  for (let A = 0; A < M; A++) for (let B = 0; B < M; B++) for (let C = 0; C < M; C++) for (let D = 0; D < M; D++) {
    const q = A*A + A + B*B - C*C - C - D*D;
    if ((q - t) % M === 0) c++;
  }
  return c;
}
console.log("(1) 4-to-1 check: A_k(h) vs N/4");
for (const k of [3, 4]) {
  for (const h of [1, 3, 5]) {
    const A = Acount(k, h), N = Ncount(k, h);
    console.log(`k=${k} h=${h}: A=${A} (2^{3k}=${1<<3*k}) N=${N} N/4=${N/4} match=${A === N/4}`);
  }
}
console.log("(2) M'_j(t) = 2^{3j} check:");
for (const j of [3, 4]) {
  for (const t of [1, 2, 3, 4, 6, 8]) {
    const M = Mprime(j, t);
    console.log(`j=${j} t=${t}: M'=${M} (2^{3j}=${1<<3*j}) match=${M === (1<<3*j)}`);
  }
}
