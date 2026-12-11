// comp0_pg_identity.js — 予想 P-G 支援恒等式の全称機械検証
// 補題 P-G1（紙証明・多項式恒等式）: すべての a,b ∈ Z に対し
//   4·G(a,b) + (p² − 2d²)² = p²(p+4)(p+12),  s = a+b, p = ab, d = a−b
// 系（G 平方の必要条件・和二平方定理）: G(a,b) = v² とすると
//   (2v)² + (p²−2d²)² = p²(p+4)(p+12)
// なので p²(p+4)(p+12) は二平方和 → 素数 q ≡ 3 (mod 4) は p+4 と p+12 の
// それぞれに偶数冪でしか現れない（gcd(p+4,p+12) | 8・q 奇素数は一方のみ）。
// G(1,1)=16: 4·16+(1−0)² = 65 = 1·5·13 ✓（5,13 とも 1 (mod 4)）
const B = parseInt(process.argv[2] || '60', 10);
let n = 0;
for (let a = -B; a <= B; a++) for (let b = -B; b <= B; b++) {
  const s = BigInt(a + b), p = BigInt(a * b), d = BigInt(a - b);
  const G = s*s*p*p + 8n*s*s*p - 4n*p*p - s*s*s*s;
  const lhs = 4n*G + (p*p - 2n*d*d)**2n;
  const rhs = p*p*(p+4n)*(p+12n);
  if (lhs !== rhs) { console.log("FAIL", a, b); process.exit(1); }
  n++;
}
console.log(`identity 4G+(p^2-2d^2)^2=p^2(p+4)(p+12): ALL PASS, ${n} points (|a|,|b|<=${B})`);
