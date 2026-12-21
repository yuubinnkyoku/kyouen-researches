// K=28 core re-verification (fast): matrix-power state jumps + tight scalar window scans.
// Third implementation variant: JS matrix exponentiation (indep of certificate.mjs forward loops
// and of Python indep_certificate.py).
const K = 28, M = 2 ** K, P = 2 ** (K - 2);
const norm = (x, m) => ((x % m) + m) % m;
// matrix powers in BigInt: at K=28 the products reach 2^56 > 2^53, so Number is inexact here.
function matmulB(A, B, m) {
  const n = (x) => { const r = x % m; return r < 0n ? r + m : r; };
  return [[n(A[0][0]*B[0][0]+A[0][1]*B[1][0]), n(A[0][0]*B[0][1]+A[0][1]*B[1][1])],
          [n(A[1][0]*B[0][0]+A[1][1]*B[1][0]), n(A[1][0]*B[0][1]+A[1][1]*B[1][1])]];
}
function matpowB(A, n, m) {
  let R = [[1n,0n],[0n,1n]];
  while (n) { if (n & 1n) R = matmulB(R, A, m); A = matmulB(A, A, m); n >>= 1n; }
  return R;
}
function stateAt(fam, m, d) {  // returns Number pair (exact: values < m)
  const mb = BigInt(m);
  const v0 = fam === 'q' ? [2n % mb, 5n % mb] : [2n % mb, ((-3n) % mb + mb) % mb];
  const A = matpowB([[0n,1n],[((-2n) % mb + mb) % mb,1n]], BigInt(d), mb);
  return [Number((A[0][0]*v0[0]+A[0][1]*v0[1]) % mb), Number((A[1][0]*v0[0]+A[1][1]*v0[1]) % mb)];
}
let fails = 0;
const check = (name, cond, detail) => { console.log((cond?'PASS ':'FAIL ')+name+(detail?' | '+detail:'')); if(!cond) fails++; };
for (const fam of ['q','t']) {
  const sK = stateAt(fam, M, K), sKp = stateAt(fam, M, K + P);
  check(fam+': state('+K+') == state('+K+'+2^'+(K-2)+') mod 2^'+K, sK[0]===sKp[0]&&sK[1]===sKp[1], JSON.stringify(sK));
  // preperiod passes
  let a = 2 % M, b = fam === 'q' ? 5 % M : norm(-3, M);
  const pre = [];
  for (let d = 0; d < K; d++) { if (a === 1 || a === M-1) pre.push(d); const nb = norm(b - 2*a, M); a = b; b = nb; }
  check(fam+': pass mod 2^'+K+' in [0,'+K+') == '+(fam==='q'?'{2}':'{3}'), JSON.stringify(pre) === (fam==='q'?'[2]':'[3]'), JSON.stringify(pre));
  // tight window scan [K, K+P)
  a = sK[0]; b = sK[1];
  const win = [];
  for (let j = 0; j < P; j++) {
    if (a === 1 || a === M-1) win.push(K + j);
    const nb = norm(b - 2*a, M); a = b; b = nb;
  }
  check(fam+': exactly one pass in ['+K+','+K+'+2^'+(K-2)+')', win.length === 1, JSON.stringify(win));
  const d0 = win[0];
  if (fam === 'q') check('q: delta odd', d0 % 2 === 1, 'delta='+d0);
  else check('t: eta = 1 mod 4', d0 % 4 === 1, 'eta='+d0);
  // consistency with K=26 values: delta_28 ≡ delta_26 mod 2^24, eta_28 ≡ eta_26 mod 2^24
  const ref = fam === 'q' ? 530211 : 12664569;
  check(fam+': two-adic consistency with K=26 value', d0 % 2**24 === ref % 2**24, d0+' ≡ '+ref+' mod 2^24');
}
// mod 11 / 29 pass sets
for (const [fam, m, expect] of [['q',11,'[2,8]'],['t',29,'[3]']]) {
  const st = stateAt(fam, m, 0);
  let a = st[0], b = st[1];
  const seen = new Map(); const passes = [];
  let d = 0;
  while (!seen.has(a+','+b)) { seen.set(a+','+b, d); if (a === 1 || a === m-1) passes.push(d); const nb = norm(b-2*a, m); a = b; b = nb; d++; }
  check(fam+' mod '+m+': pass set '+expect+' (pure period '+seen.get(a+','+b)+'..)', JSON.stringify(passes) === expect, 'period='+(d - seen.get(a+','+b))+' pre='+seen.get(a+','+b));
}
console.log(fails === 0 ? 'K=28 CORE CHECKS ALL PASSED' : 'FAILURES: '+fails);
process.exitCode = fails ? 1 : 0;
