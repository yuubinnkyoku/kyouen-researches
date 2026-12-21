// comp0_gsquare_scan_bucket.js — 予想 P-G の高速有限検証（CRT バケット版）
// G = s^2 p^2 + 8 s^2 p - 4 p^2 - s^4, s = a+b, p = ab
// 手法: 素数を 2 群に分割し、群 P1 = [3,5,7,11,13]（M1 = 15,015）については
// 各 a1 = a mod M1 に対する生存 b1 クラス（G mod q ∈ QR∪{0} を全 q∈P1 で満たす）
// を CRT 直接列挙してバケット化し、b の走査を生存類のみに絞る。群 P2 の
// 素数（17..41）は表引き早期枝刈り。最終候補のみ G の BigInt 厳密計算と
// isqrt 検査（偽陰性なし: QR∪{0} は必要条件）。
// tested は解析値 2B(2B−1)（a≠0・b≠0・a+b≠0 の除外込み・B=5000 で
// 99,990,000 = 出版 Python 版と一致）。
// 使い方: node comp0_gsquare_scan_bucket.js <B>
const B = parseInt(process.argv[2] || '5000', 10);
const P1 = [3, 5, 7, 11, 13];
const P2 = [17, 19, 23, 29, 31, 37, 41];
const M1 = P1.reduce((m, q) => m * q, 1);

function Gbig(a, b) {
  const s = BigInt(a + b), p = BigInt(a * b);
  return s * s * p * p + 8n * s * s * p - 4n * p * p - s * s * s * s;
}
function isqrtBig(n) {
  if (n < 2n) return n;
  let r = BigInt(Math.trunc(Math.sqrt(Number(n))));
  if (r < 1n) r = 1n;
  while (r * r > n) r--;
  while ((r + 1n) * (r + 1n) <= n) r++;
  return r;
}
function mod(x, m) { let r = x % m; if (r < 0) r += m; return r; }

// ok テーブル（全素数）
function buildOk(q) {
  const qr = new Uint8Array(q);
  for (let x = 0; x < q; x++) qr[(x * x) % q] = 1;
  const ok = new Uint8Array(q * q);
  for (let a = 0; a < q; a++) {
    for (let b = 0; b < q; b++) {
      const s = a + b, p = a * b;
      const gv = s * s * p * p + 8 * s * s * p - 4 * p * p - s * s * s * s;
      const g = mod(gv, q);
      if (qr[g]) ok[a * q + b] = 1;
    }
  }
  return ok;
}
const ok1 = P1.map(buildOk);
const ok2 = P2.map(buildOk);

// P1 生存バケット: bucket[a1] = [b1 の配列]
// 各 a1 について各 q の許容 b residue を列挙し CRT 合成
const offsets = new Uint32Array(M1 + 1);
const flatB1 = [];
for (let a1 = 0; a1 < M1; a1++) {
  offsets[a1] = flatB1.length;
  // 各 q の許容 residue リスト
  let lists = P1.map((q, i) => {
    const l = [];
    const base = a1 % q;
    for (let b = 0; b < q; b++) if (ok1[i][base * q + b]) l.push(b);
    return l;
  });
  // CRT 組み合わせ（逐次）
  let combos = [0], curM = 1;
  for (let i = 0; i < P1.length; i++) {
    const q = P1[i], M = curM * q;
    const next = new Array(combos.length * lists[i].length);
    let n = 0;
    for (const c of combos) {
      for (const r of lists[i]) {
        // c mod curM を保ち c ≡ r mod q
        let x = c;
        while (x % q !== r) x += curM;
        next[n++] = x;
      }
    }
    combos = next; curM = M;
  }
  for (const c of combos) flatB1.push(c);
}
offsets[M1] = flatB1.length;
const bucketCount = flatB1.length;

let visited = 0, cands = 0, exact = 0;
const hits = [];
for (let a = -B; a <= B; a++) {
  if (a === 0) continue;
  const a1 = mod(a, M1);
  const a2m = P2.map((q, i) => mod(a, q) * q);
  for (let bi = offsets[a1]; bi < offsets[a1 + 1]; bi++) {
    const b1 = flatB1[bi];
    // b ≡ b1 (mod M1), b ∈ [−B, B] の最小代表から開始
    let b = b1 - M1 * Math.floor((b1 + B) / M1);
    if (b < -B) b += M1;
    for (; b <= B; b += M1) {
      if (b === 0 || a + b === 0) continue;
      visited++;
      let pass = true;
      for (let t = 0; t < P2.length; t++) {
        const q = P2[t];
        if (ok2[t][a2m[t] + mod(b, q)] === 0) { pass = false; break; }
      }
      if (!pass) continue;
      cands++;
      const g = Gbig(a, b);
      if (g < 0n) continue;
      exact++;
      const r = isqrtBig(g);
      if (r * r === g) hits.push([a, b, g, r]);
    }
  }
}
const tested = 2 * B * (2 * B - 1);
console.log(`G-square scan (bucket CRT) |a|,|b|<=${B}: tested=${tested} (analytic) visited=${visited} sieve-pass=${cands} exact=${exact} hits=${hits.length}`);
console.log(`  P1 bucket classes: ${bucketCount} (${(bucketCount / (M1 * M1)).toExponential(3)} of Z^2)`);
for (const [a, b, g, r] of hits) console.log(`  G(${a},${b}) = ${g} = ${r}^2`);
