// c3cond_meaning.js -- machine-verify the interpretation of the published
// gap2_analysis c3 "cond" column (K2085 thread).
//
// Interpretation to verify: gap2_analysis.js uses twoOk = (n % 4 !== 2),
// which INCLUDES the t=3 class n === 4 (mod 8) (where odd(n^2+8) === 3
// (mod 8)), not only the t=1 class (n odd or 8|n). Within each class the
// exponent parity of a single dropped q===3(8) prime is DETERMINISTIC
// given all other q3-exponents even (mod-8 identity):
//   t=1: 3^v3 * rest === 1 (mod 8), rest === 1  => v3 even  (parity lock)
//   t=3: 3^v3 * rest === 3 (mod 8), rest === 1  => v3 odd   (anti-lock)
// Hence cond(q) = elig / (elig + oddOnly(q)) reads the t=1 SHARE of the
// conditioned population, not any failure of the lock:
//   cond(3)  = #{t1 & allRestOk} / (#{t1 & allRestOk} + #{t3 & allRestOk})
//            ~= (5/8) / (5/8 + 1/8) = 5/6 = 0.8333  (published 0.825812)
//   oddOnly(q>=11) additionally forces v3 even, so within t=3 only the
//   (v3 even, v_q odd) parity combo survives: cond(11) = 0.956513.
// Checks (all must be EXACT):
//  A. elig(twoOk & badAll=0) === published elig (4575 @3e4) and equals
//     #{t1 & badAll=0} (t=3 contributes 0: n===4(8) is never eligible).
//  B. per-class determinism: #{t1 & restOk & v3 odd} = 0 and
//     #{t3 & restOk & v3 even} = 0, where restOk = all q>=11 q3-exponents
//     even AND cofactor ===1(8) or absent.
//  C. cond(3)  = elig/(elig + #{t3 & restOk}) reproduces the published
//     column EXACTLY (0.825812 @3e4, 0.825692 @1e5).
//  D. cond(11) = elig/(elig + #{twoOk & v11 odd & v3 even & restOk(>=19)})
//     reproduces the published column EXACTLY (0.956513 @3e4, 0.957049
//     @1e5). Also #{t1 & v11 odd & v3 even & restOk(>=19)} = 0 and
//     #{t3 & v11 even & v3 even & restOk(>=19)} = 0.
'use strict';
const X = parseInt(process.env.X || '30000', 10);
const PUB = {
  30000:  { elig: 4575,  cond3: 0.825812, cond11: 0.956513 },
  100000: { elig: 14372, cond3: 0.825692, cond11: 0.957049 },
}[X];
function sievePrimes(N) {
  const comp = new Uint8Array(N + 1); const ps = [];
  for (let i = 2; i <= N; i++) { if (!comp[i]) { ps.push(i); if (i <= N / i) for (let j = i * i; j <= N; j += i) comp[j] = 1; } }
  return ps;
}
const primes = sievePrimes(X);
let elig = 0, eligT1 = 0, eligT3 = 0;
let t1Pop = 0, t3Pop = 0, twoOkPop = 0;
let restOkT1 = 0, restOkT3 = 0;                 // restOk = q>=11 all even & cof ok
let detA = 0, detB = 0;                          // per-class determinism exceptions
let oddOnly3 = 0;                                 // = #{t3 & restOk} if interp holds
let oddOnly11 = 0, detC = 0, detD = 0;
let v3evenAll = 0;
for (let n = 1; n <= X; n++) {
  const t1 = (n % 2 === 1 || n % 8 === 0);
  const t3 = (n % 8 === 4);
  const twoOk = (n % 4 !== 2);
  if (t1) t1Pop++; if (t3) t3Pop++; if (twoOk) twoOkPop++;
  let v = n * n + 8; while (v % 2 === 0) v /= 2;
  // factor out all primes <= X (only 1,3 (mod 8) can divide; others skipped)
  let v3 = 0, v11 = 0, badRest = 0, badRestNo11 = 0, badAll = 0;
  for (const p of primes) {
    if (p > X) break;
    if (p % 8 !== 1 && p % 8 !== 3) continue;
    if (v % p !== 0) continue;
    let e = 0; while (v % p === 0) { v /= p; e++; }
    if (p === 3) { v3 = e; if (e % 2 === 1) badAll++; continue; }
    if (p % 8 === 3) {
      if (p === 11) v11 = e;
      if (e % 2 === 1) { badRest++; badAll++; if (p !== 11) badRestNo11++; }
    }
  }
  const cof = v; // 1 or a single prime > X
  const cofQ3 = (cof > 1 && cof % 8 === 3) ? 1 : 0;
  badRest += cofQ3; badAll += cofQ3;
  const restOk = (badRest === 0);              // all q>=11 even & cof 1(8)/absent
  const restOkNo11 = (badRestNo11 + cofQ3 === 0);
  if (v3 % 2 === 0) v3evenAll++;
  if (twoOk && badAll === 0) { elig++; if (t1) eligT1++; if (t3) eligT3++; }
  if (t1 && restOk && v3 % 2 === 1) detA++;
  if (t3 && restOk && v3 % 2 === 0) detB++;
  if (t1 && restOk) restOkT1++;
  if (t3 && restOk) restOkT3++;
  if (twoOk && v3 % 2 === 1 && badAll === 1) oddOnly3++;
  if (twoOk && v11 % 2 === 1 && badAll === 1) oddOnly11++;
  if (t1 && v11 % 2 === 1 && v3 % 2 === 0 && restOkNo11) detC++;
  if (t3 && v11 % 2 === 0 && v3 % 2 === 0 && restOkNo11) detD++;
}
const cond3 = elig / (elig + oddOnly3);
const cond11 = elig / (elig + oddOnly11);
console.log('X=' + X);
console.log('pop: t1=' + t1Pop + ' (' + (t1Pop / X).toFixed(6) + ')  t3=' + t3Pop + ' (' + (t3Pop / X).toFixed(6) + ')  twoOk=' + twoOkPop);
console.log('elig=' + elig + ' (t1 ' + eligT1 + ' / t3 ' + eligT3 + ')  pub=' + (PUB ? PUB.elig : 'n/a') + '  P(v3 even|all)=' + (v3evenAll / X).toFixed(6));
console.log('restOk: t1=' + restOkT1 + '  t3=' + restOkT3 + '  (t3&restOk must equal oddOnly3)');
console.log('per-class determinism: detA(t1&restOk&v3odd)=' + detA + '  detB(t3&restOk&v3even)=' + detB + '  [both must be 0]');
console.log('oddOnly3=' + oddOnly3 + '  cond(3)=' + cond3.toFixed(6) + '  pub=' + (PUB ? PUB.cond3 : 'n/a'));
console.log('oddOnly11=' + oddOnly11 + '  cond(11)=' + cond11.toFixed(6) + '  pub=' + (PUB ? PUB.cond11 : 'n/a'));
console.log('q=11 determinism: detC(t1&v11odd&v3even&restOkNo11)=' + detC + '  detD(t3&v11even&v3even&restOkNo11)=' + detD + '  [both must be 0]');
console.log('t1-share reading: cond(3) = restOkT1/(restOkT1+restOkT3) = ' + (restOkT1 / (restOkT1 + restOkT3)).toFixed(6) + '  [must equal cond(3)]');
const ok = (!PUB || (elig === PUB.elig && Math.abs(cond3 - PUB.cond3) < 5e-7 && Math.abs(cond11 - PUB.cond11) < 5e-7))
  && detA === 0 && detB === 0 && detC === 0 && detD === 0 && eligT3 === 0
  && oddOnly3 === restOkT3 && Math.abs(cond3 - restOkT1 / (restOkT1 + restOkT3)) < 1e-12;
console.log(ok ? 'ALL CHECKS PASS' : 'CHECK FAILED');
