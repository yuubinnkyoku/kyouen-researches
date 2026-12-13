// Errata verification: published modpigeon_b1.mjs momentCandidates Number precision
import { readFileSync } from 'fs';
const src = readFileSync(new URL('./modpigeon_b1_pin.mjs', import.meta.url), 'utf8');
const m = src.match(/function momentCandidates[\s\S]*?\n}/);
if (!m) { console.log('EXTRACT FAIL'); process.exit(1); }
const f = new Function('k', 'n', m[0] + '\n return momentCandidates(k, n);');

const C3 = k => BigInt(k)*BigInt(k-1)*BigInt(k-2)/6n;
const nbTrue = k => (k % 4 === 1) ? (C3(k)+BigInt(k-1))/2n : (C3(k)+BigInt(k-2))/2n;

function momentExact(k, n) {
  n = BigInt(n);
  const D = BigInt(k*k - 5*k + 8);
  const A = BigInt(k)*BigInt(k)*BigInt(k-3)*BigInt(k-3)/4n - BigInt(k-2);
  const N = 2n*n*(n+1n)*(2n*n+1n)/3n;
  const Smax = Number(6n*n/(BigInt(k)*BigInt(k-3)));
  const out = [];
  for (let S = 0; S <= Smax; S++) {
    const num = N + 2n*A*BigInt(S)*BigInt(S);
    if (num % D === 0n) {
      const sq = num / D;
      if (((sq % 2n) + 2n) % 2n === BigInt(S % 2)) out.push({S, sq: sq.toString()});
    }
  }
  return out;
}

let firstBad = null, cnt = 0;
for (let k = 4; k <= 40000; k++) {
  const Atrue = BigInt(k)*BigInt(k)*BigInt(k-3)*BigInt(k-3)/4n - BigInt(k-2);
  const Apub = (k * k * (k - 3) * (k - 3)) / 4 - (k - 2);
  if (BigInt(Apub) !== Atrue) { cnt++; if (!firstBad) { firstBad = k; console.log('first k with published A != true A:', k, '(Atrue=' + Atrue.toString() + ', Apub=' + Apub + ')'); } }
}
console.log('k in [4,40000] with corrupted A:', cnt);

const k = 22576, n = nbTrue(k);
console.log('k=22576 n =', n.toString());
const pub = f(k, Number(n));
const exact = momentExact(k, n);
console.log('published momentCandidates:', JSON.stringify(pub));
console.log('exact (BigInt) candidates   :', JSON.stringify(exact));
console.log('VERDICT: published reports', pub.length === 0 ? 'NO candidates => FALSE integrality kill' : pub.length + ' candidate(s)', '| exact has', exact.length, exact.length > 0 ? '(true SURVIVOR)' : '');
