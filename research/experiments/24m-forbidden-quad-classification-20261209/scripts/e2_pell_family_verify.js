// PROOF VERIFICATION: the Pell-10 infinite family on the e2 cubic surface D=0.
// All arithmetic in BigInt (coordinates reach ~1e11 at n=7; D-values ~1e33).
//
// D(d1,d2,d3) = (d1^2+1)(2d3-3d2) + (d2^2+4)(3d1-d3) + (d3^2+9)(d2-2d1)
//
// Lucas-38 sequences x_{k+1} = 38 x_k - x_{k-1}; char. roots 19+-6sqrt(10),
// eps = 19+6sqrt10 the fundamental unit of x^2-10y^2=1 (19^2-10*6^2=1).
//   p:(-1,5)  q:(-1,11)  P:(2,68)   Q:(2,62)
//   a:(1,19)  b9:(0,54)   [a_n + (b9_n/9) sqrt10 = eps^n]
//   A':(-8,-302)  C':(-14,-530)  B':(43,1633)  D':(49,1861)
// 16 families:
//   F+: (x,y) in {p,P}x{q,Q}, z in {a, b9}          [root pair (a_n, 9b_n)]
//   F-: (x,y) in {A',B'}x{C',D'}, z in {-a, b9}     [root pair (-a_n, 9b_n)]
// PROOF: Lucas x_n = alpha eps^n + alpha' eps^-n; D(x_n,y_n,z_n) is a sum of
// c_m eps^{mn}, m in {-3..3}. Vanishing at n=1..7 + distinct nodes eps^m
// (Vandermonde) => all c_m = 0 => vanishes for ALL n>=1.

const Dc = (d1, d2, d3) => (d1 * d1 + 1n) * (2n * d3 - 3n * d2) + (d2 * d2 + 4n) * (3n * d1 - d3) + (d3 * d3 + 9n) * (d2 - 2n * d1);

function lucas(s0, s1, N) {
  const x = [BigInt(s0), BigInt(s1)];
  for (let k = 1; k < N; k++) x.push(38n * x[k] - x[k - 1]);
  return x;
}
const N = 8;
const p = lucas(-1, 5, N), q = lucas(-1, 11, N), P = lucas(2, 68, N), Q = lucas(2, 62, N);
const a = lucas(1, 19, N), b9 = lucas(0, 54, N);
const Ap = lucas(-2, -8, N), Cp = lucas(-2, -14, N), Bp = lucas(1, 43, N), Dp = lucas(1, 49, N);

console.log('# sanity: a_n^2 - 10*b_n^2 = 1 with b_n = b9_n/9 (Pell), n=1..7:');
for (let n = 1; n <= 7; n++) {
  const bn = b9[n] / 9n;
  console.log(`  n=${n}: a=${a[n]} b=${bn} a^2-10b^2=${a[n] * a[n] - 10n * bn * bn}`);
}

const fams = [];
for (const [xn, X] of [['p', p], ['P', P]]) for (const [yn, Y] of [['q', q], ['Q', Q]])
  for (const zn of ['a', '9b']) fams.push([`F+(${xn},${yn},${zn})`, X, Y, zn === 'a' ? a : b9, false]);
for (const [xn, X] of [["A'", Ap], ["B'", Bp]]) for (const [yn, Y] of [["C'", Cp], ["D'", Dp]])
  for (const zn of ['-a', '9b']) fams.push([`F-(${xn},${yn},${zn})`, X, Y, b9, zn === '-a']);
// for F- with z=-a: z_n = -a_n; else z_n = b9_n

let allOK = true;
console.log('# family verification D(x_n,y_n,z_n), n=1..7 (exact BigInt):');
for (const [name, X, Y, Z, negA] of fams) {
  const vals = [];
  for (let n = 1; n <= 7; n++) {
    const z = negA ? -a[n] : Z[n];
    vals.push(Dc(X[n], Y[n], z));
  }
  const ok = vals.every(v => v === 0n);
  if (!ok) allOK = false;
  console.log(`  ${name}: ${ok ? 'ALL ZERO n=1..7' : 'NONZERO: ' + vals.join(',')}`);
}
console.log(`# ${allOK ? 'ALL 16 FAMILIES VERIFIED => off-line set is INFINITE (Vandermonde argument)' : 'VERIFICATION FAILED'}`);

console.log('# off-line + span check (n=1..5):');
let excluded = 0;
for (let n = 1; n <= 5; n++) {
  for (const [name, X, Y, Z, negA] of fams) {
    const z = negA ? -a[n] : Z[n];
    const d1 = X[n], d2 = Y[n], d3 = z;
    if ((d1 === d2 && d3 === 0n) || (2n * d1 === d2 && 3n * d1 === d3)) { console.log(`  EXCLUDED: ${name} n=${n}`); excluded++; }
  }
}
console.log(`# excluded-line hits: ${excluded} (0 = all off-line)`);
console.log('# span sequences (n=1..5), strictly increasing check:');
for (const [name, X, Y, Z, negA] of fams) {
  const spans = [];
  for (let n = 1; n <= 5; n++) {
    const z = negA ? -a[n] : Z[n];
    const d1 = X[n], d2 = Y[n], d3 = z;
    const mx = d1 > d2 ? d1 : d2; const mn = d1 < d2 ? d1 : d2;
    spans.push((mx > d3 ? mx : d3) - (mn < 0n ? (mn < 0n ? mn : 0n) : 0n) < 0n ? 0n : ((mx > d3 ? mx : d3) - (mn < 0n ? mn : 0n)));
  }
  const inc = spans.every((v, i) => i === 0 || v > spans[i - 1]);
  console.log(`  ${name}: ${spans.map(String).join(', ')} ${inc ? 'INC' : 'NOT-INC'}`);
}
// Also print the 32 points per n=1,2,3 with spans for cross-check vs census
console.log('# points at n=1,2,3 (for census cross-check):');
for (let n = 1; n <= 3; n++) {
  const pts = [];
  for (const [name, X, Y, Z, negA] of fams) {
    const z = negA ? -a[n] : Z[n];
    const d1 = X[n], d2 = Y[n], d3 = z;
    const all = [0n, d1, d2, d3];
    const span = all.reduce((m, v) => v > m ? v : m, all[0]) - all.reduce((m, v) => v < m ? v : m, all[0]);
    pts.push(`(${d1},${d2},${d3},span ${span})`);
  }
  console.log(`  n=${n}: ${pts.join(' ')}`);
}
