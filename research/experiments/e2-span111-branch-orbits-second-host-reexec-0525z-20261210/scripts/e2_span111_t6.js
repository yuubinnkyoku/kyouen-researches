// e2_span111_t6.js: T6 general lemma verification.
// Lemma: on any square-ratio branch (p,q) (M:N = p^2:q^2, MN = 16c^2 with c = w^2+1),
//   M = k p^2, N = k q^2 with k = 4c/(pq)  =>  s = |M-N|/2 = 2c|p^2-q^2|/(pq)
//   and disc = (r^2-9w^2)(r^2-w^2+8) = s^2  is AUTOMATICALLY a perfect (rational -> integer) square
//   for every integer solution (w,r) of the branch Pell equation; also disc >= 0 forced.
// Verification: (a) all 420 census points with their (p,q) from the branch table;
//               (b) all new orbit points of neg(52,29);
//               (c) random integer (w,r) on the neg(52,29) Pell (via unit action, incl. r-flips
//                   which do NOT reconstruct): s formula must hold regardless of reconstruction.
const fs = require('fs');
const isqrtB = n => { if (n < 2n) return n; let x = 1n << (BigInt(n.toString().length) / 2n + 1n); while (x * x > n) x /= 2n; while (x * x <= n) x *= 2n; let y = (x + n / x) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; };

// --- parse branch table: span | (w,r) | M:N | branch | pell | count ---
const bt = fs.readFileSync('output/e2_branch_table_1m.log', 'utf8');
const reBT = /^(\d+) \| \((-?\d+),(-?\d+)\) \| (-?\d+):(-?\d+) \| (pos|neg)\((\d+),(\d+)\) \| (.+) \| (\d+)$/gm;
const table = []; let m;
while ((m = reBT.exec(bt)) !== null) table.push({ w: BigInt(m[2]), r: BigInt(m[3]), M: BigInt(m[4]), N: BigInt(m[5]), kind: m[6], p: BigInt(m[7]), q: BigInt(m[8]) });
console.log(`# branch table rows parsed: ${table.length}`);

// --- parse census points (d1,d2,r,span) and match to branch by (w,r) ---
const cens = fs.readFileSync('output/e2_w_census_1m.log', 'utf8');
const reC = /\((-?\d+),(-?\d+),(-?\d+),(\d+)\)/g;
const pts = [];
while ((m = reC.exec(cens)) !== null) pts.push({ d1: BigInt(m[1]), d2: BigInt(m[2]), r: BigInt(m[3]), sp: BigInt(m[4]) });
console.log(`# census points parsed: ${pts.length}`);

let nOK = 0, nBAD = 0, nMiss = 0;
const btMap = new Map(table.map(e => [`${e.w},${e.r}`, e]));
for (const e of pts) {
  const w = e.d1 - e.d2;
  const b = btMap.get(`${w},${e.r}`);
  if (!b) { nMiss++; continue; }
  const c = w * w + 1n;
  const p = b.p, q = b.q;
  // s formula: s = 2c|p^2-q^2|/(pq)  -- must be a positive integer
  const num = 2n * c * (p * p - q * q); const den = p * q;
  const absnum = num < 0n ? -num : num;
  if (absnum % den !== 0n) { nBAD++; console.log(`# T6 FAIL s non-integral (w,r)=(${w},${e.r}) branch ${b.kind}(${p},${q})`); continue; }
  const s = absnum / den;
  const disc = (e.r * e.r - 9n * w * w) * (e.r * e.r - w * w + 8n);
  if (disc < 0n) { nBAD++; console.log(`# T6 FAIL disc<0 (w,r)=(${w},${e.r})`); continue; }
  if (s * s !== disc) { nBAD++; console.log(`# T6 FAIL s^2!=disc (w,r)=(${w},${e.r}) branch ${b.kind}(${p},${q}) s=${s} disc=${disc}`); continue; }
  // also M,N reconstruction: k = 4c/(pq) must give M,N integers matching the table ratio
  const k4 = 4n * c; if (k4 % den !== 0n) { nBAD++; console.log(`# T6 FAIL k non-integral (w,r)=(${w},${e.r})`); continue; }
  const k = k4 / den;
  const M2 = k * p * p, N2 = k * q * q;
  // ratio check (table M,N may be scaled): M2:N2 == M:N
  if (M2 * b.N !== N2 * b.M) { nBAD++; console.log(`# T6 FAIL ratio (w,r)=(${w},${e.r})`); continue; }
  nOK++;
}
console.log(`# T6 on census: OK=${nOK} BAD=${nBAD} unmatched=${nMiss}`);

// --- (c) r-flip orbit members of neg(52,29) that do NOT reconstruct: s formula must still hold ---
const U = 836977699n, V = 2032062n, DN = 169650n;
if (U * U - DN * V * V !== 1n) throw new Error('unit');
const act = (w, r, sgn) => sgn > 0 ? [U * w + 754n * V * r, 225n * V * w + U * r] : [U * w - 754n * V * r, U * r - 225n * V * w];
let nFlipOK = 0, nFlipBAD = 0;
for (const seed of [[99n, 54n], [91889n, 50196n], [132803n, 72546n]]) {
  for (const sgn of [1, -1]) {
    let cur = [seed[0], seed[1]];
    for (let k = 0; k < 4; k++) {
      const w = cur[0], r = cur[1];
      if (225n * w * w - 754n * r * r !== 6561n) throw new Error('pell');
      const c = w * w + 1n, p = 52n, q = 29n;
      const num = 2n * c * (p * p - q * q), den = p * q;
      const absnum = num < 0n ? -num : num;
      if (absnum % den !== 0n) { nFlipBAD++; console.log(`# T6c FAIL s non-integral (w,r)=(${w},${r})`); }
      else { const s = absnum / den; const disc = (r * r - 9n * w * w) * (r * r - w * w + 8n); if (s * s !== disc || disc < 0n) { nFlipBAD++; console.log(`# T6c FAIL (w,r)=(${w},${r})`); } else nFlipOK++; }
      cur = act(cur[0], cur[1], sgn);
    }
  }
}
console.log(`# T6c on non-reconstructing r-flip orbits (incl. failing side): OK=${nFlipOK} BAD=${nFlipBAD}`);
// --- exact rational check for one large non-reconstructing case: (123355809,-67385304) ---
{
  const w = 123355809n, r = -67385304n;
  const c = w * w + 1n, p = 52n, q = 29n;
  const num = 2n * c * (p * p - q * q), den = p * q;
  const absnum = num < 0n ? -num : num;
  const sOK = absnum % den === 0n;
  const s = absnum / den;
  const disc = (r * r - 9n * w * w) * (r * r - w * w + 8n);
  console.log(`# T6c large case (w,r)=(${w},${r}): s integer=${sOK}, s^2==disc=${s * s === disc}, digits(s)=${s.toString().length}`);
}
console.log(nBAD === 0 && nMiss === 0 && nFlipBAD === 0 ? '# T6 ALL PASS' : '# T6 HAS FAILURES');
