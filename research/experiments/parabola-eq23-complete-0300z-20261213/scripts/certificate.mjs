// COMPLETE CERTIFICATE for the full solution of x^2+7 = 23*2^c.
// (A) Paper: UFD in Q(sqrt(-7)) reduces all solutions with c>=3 (x odd) to
//     q_d = +-1 (F1: rho*omega^d) or t_d = +-1 (F2: rho*ombar^d), d = c-2.
// (B) Machine (finite, rigorous by forward determinism), for fixed K:
//     q_d = +-1 => d = 2 or d = delta (mod 2^(K-2)) [delta odd];  killed mod 11 (all-even pass).
//     t_d = +-1 => d = 3 or d = eta (mod 2^(K-2)) [eta = 1 mod 4]; killed mod 29 (pass all 3 mod 4).
// (C) c<=2 direct => complete solution set {(+-4,0),(+-19,4),(+-27,5)}.
const K = Number(process.argv[2] || 26);
if (K < 8 || K > 40) throw new Error('K out of safe range');
const MOD2K = 2 ** K;
const results = [];
function check(name, cond, detail) {
  results.push({ name, ok: !!cond, detail: detail || '' });
  console.log((cond ? 'PASS ' : 'FAIL ') + name + (detail ? ' | ' + detail : ''));
  if (!cond) process.exitCode = 1;
}
const norm = (x, m) => ((x % m) + m) % m;
// scalar recurrence, normalized
function runScalar(fam, m, from, len) {
  let a = 2 % m, b = fam === 'q' ? 5 % m : norm(-3, m);
  for (let d = 0; d < from; d++) { const nb = norm(b - 2 * a, m); a = b; b = nb; }
  const pass = [];
  for (let d = from; d < from + len; d++) {
    if (a === 1 || a === m - 1) pass.push(d);
    const nb = norm(b - 2 * a, m); a = b; b = nb;
  }
  return { pass, state: [a, b] };
}
function scalarState(fam, m, d) { return runScalar(fam, m, d, 0).state; }
// element arithmetic in Z[omega], normalized: (p,q)~p+q*omega; *omega=(-2q,p+q); *ombar=(p+2q,-p)
function runElem(fam, m, from, len) {
  let p = 3 % m, q = 2 % m;
  const step = () => { if (fam === 'q') { const np = norm(-2 * q, m), nq = norm(p + q, m); p = np; q = nq; } else { const np = norm(p + 2 * q, m), nq = norm(-p, m); p = np; q = nq; } };
  for (let d = 0; d < from; d++) step();
  const pass = [];
  for (let d = from; d < from + len; d++) {
    if (q === 1 || q === m - 1) pass.push(d);
    step();
  }
  return { pass, state: [p, q] };
}
// ===== family q =====
console.log('=== family q (F1: rho*omega^d), K=' + K + ' =====');
{
  const P = 2 ** (K - 2);
  const pre = runScalar('q', MOD2K, 0, K);
  check('q: pass mod 2^K in [0,K) == {2}', JSON.stringify(pre.pass) === '[2]', JSON.stringify(pre.pass));
  const s1 = scalarState('q', MOD2K, K), s2 = scalarState('q', MOD2K, K + P);
  check('q: state(K) == state(K+2^(K-2)) mod 2^K', s1[0] === s2[0] && s1[1] === s2[1], 'state(' + K + ')=' + JSON.stringify(s1));
  const win = runScalar('q', MOD2K, K, P);
  check('q: exactly one pass position in cycle window [K,K+2^(K-2))', win.pass.length === 1, 'pass=' + JSON.stringify(win.pass));
  const delta = win.pass[0];
  check('q: cycle pass position odd', delta % 2 === 1, 'delta=' + delta + ' mod 2^' + (K - 2));
  const ePre = runElem('q', MOD2K, 0, K);
  check('q[elem]: pass mod 2^K in [0,K) == {2}', JSON.stringify(ePre.pass) === '[2]', JSON.stringify(ePre.pass));
  const eWin = runElem('q', MOD2K, K, P);
  check('q[elem]: cycle window pass identical to scalar', JSON.stringify(eWin.pass) === JSON.stringify(win.pass), JSON.stringify(eWin.pass));
  // mod 11 kill: period and all-even pass
  const st0 = scalarState('q', 11, 0);
  let rt = -1;
  for (let j = 1; j <= 10; j++) { const s = scalarState('q', 11, j); if (s[0] === st0[0] && s[1] === st0[1]) { rt = j; break; } }
  check('q: return time of state mod 11 is 10', rt === 10, 'rt=' + rt);
  const pass11 = runScalar('q', 11, 0, rt).pass;
  check('q: all pass residues mod 11 are even', pass11.length > 0 && pass11.every(r => r % 2 === 0), JSON.stringify(pass11));
  const pass11e = runElem('q', 11, 0, rt).pass;
  check('q[elem]: pass mod 11 identical', JSON.stringify(pass11e) === JSON.stringify(pass11), JSON.stringify(pass11e));
  console.log('q conclusion: q_d=+-1 => d=2 (x=+-19, c=4); class d=' + delta + ' (mod 2^' + (K - 2) + ') is all-odd, killed by m=11 all-even pass ' + JSON.stringify(pass11));
}
// ===== family t =====
console.log('=== family t (F2: rho*ombar^d), K=' + K + ' =====');
{
  const P = 2 ** (K - 2);
  const pre = runScalar('t', MOD2K, 0, K);
  check('t: pass mod 2^K in [0,K) == {3}', JSON.stringify(pre.pass) === '[3]', JSON.stringify(pre.pass));
  const s1 = scalarState('t', MOD2K, K), s2 = scalarState('t', MOD2K, K + P);
  check('t: state(K) == state(K+2^(K-2)) mod 2^K', s1[0] === s2[0] && s1[1] === s2[1], 'state(' + K + ')=' + JSON.stringify(s1));
  const win = runScalar('t', MOD2K, K, P);
  check('t: exactly one pass position in cycle window', win.pass.length === 1, 'pass=' + JSON.stringify(win.pass));
  const eta = win.pass[0];
  check('t: cycle pass position = 1 (mod 4)', eta % 4 === 1, 'eta=' + eta + ' mod 2^' + (K - 2));
  const ePre = runElem('t', MOD2K, 0, K);
  check('t[elem]: pass mod 2^K in [0,K) == {3}', JSON.stringify(ePre.pass) === '[3]', JSON.stringify(ePre.pass));
  const eWin = runElem('t', MOD2K, K, P);
  check('t[elem]: cycle window pass identical to scalar', JSON.stringify(eWin.pass) === JSON.stringify(win.pass), JSON.stringify(eWin.pass));
  const st0 = scalarState('t', 29, 0);
  let rt = -1;
  for (let j = 1; j <= 28; j++) { const s = scalarState('t', 29, j); if (s[0] === st0[0] && s[1] === st0[1]) { rt = j; break; } }
  check('t: return time of state mod 29 is 28', rt === 28, 'rt=' + rt);
  const pass29 = runScalar('t', 29, 0, rt).pass;
  check('t: all pass residues mod 29 are 3 (mod 4)', pass29.length > 0 && pass29.every(r => r % 4 === 3), JSON.stringify(pass29));
  const pass29e = runElem('t', 29, 0, rt).pass;
  check('t[elem]: pass mod 29 identical', JSON.stringify(pass29e) === JSON.stringify(pass29), JSON.stringify(pass29e));
  console.log('t conclusion: t_d=+-1 => d=3 (x=+-27, c=5); class d=' + eta + ' (mod 2^' + (K - 2) + ') is 1 mod 4, killed by m=29 pass ' + JSON.stringify(pass29) + ' (all 3 mod 4)');
}
// ===== direct scan c<=64 (BigInt) =====
{
  const sols = [];
  for (let c = 0; c <= 64; c++) {
    const rhs = 23n * 2n ** BigInt(c) - 7n;
    if (rhs < 0n) continue;
    let bit = 1n << BigInt(Math.ceil(rhs.toString(2).length / 2));
    let num = 0n;
    while (bit) { const cand = num + bit; if (cand * cand <= rhs) num = cand; bit >>= 1n; }
    if (num * num === rhs) sols.push([num.toString(), c]);
  }
  check('direct scan c<=64 == {(4,0),(19,4),(27,5)}',
    JSON.stringify(sols) === JSON.stringify([["4", 0], ["19", 4], ["27", 5]]), JSON.stringify(sols));
}
console.log(results.every(r => r.ok) ? 'ALL CERTIFICATE CHECKS PASSED (K=' + K + ')' : 'CERTIFICATE FAILURES PRESENT (K=' + K + ')');
