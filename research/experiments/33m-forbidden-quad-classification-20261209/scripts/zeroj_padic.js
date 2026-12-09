#!/usr/bin/env node
'use strict';
// zeroj_padic.js — zeroJ軌道 (cols (0,0),(0,2),(1,1),(2,1), h3 = a+2c−k, b=2k) の
// 非存在証明: P4(k,c) の 2^j-mod 零点の推移を調べる。
//
// P4(k,c) = 64k⁴ −120k³c +100k²c² −44kc³ +8c⁴ −56kc +56k² +20c² +12
// （symbolic_cond_33m.js で導出・グリッドで述語と整合確認済み）
//
// もしある j で P4 ≢ 0 (mod 2^j) が全 (k,c) で成り立てば整数解不存在が証明される。
// 逆に零点が消えずに続くなら ℤ₂ 解が存在し、この手法は不成立。
//
// 実行: node zeroj_padic.js

function P4(k, c) {
  return 64n*k**4n - 120n*k**3n*c + 100n*k*k*c*c - 44n*k*c**3n + 8n*c**4n
       - 56n*k*c + 56n*k*k + 20n*c*c + 12n;
}

const out = [];
for (let j = 1; j <= 26; j++) {
  const M = 2n ** BigInt(j);
  let zeros = 0, sample = null;
  for (let k = 0n; k < M; k++) for (let c = 0n; c < M; c++) {
    if (P4(k, c) % M === 0n) { zeros++; if (!sample) sample = [k, c]; }
  }
  out.push(`mod 2^${j}: zeros=${zeros}${sample ? `  e.g. ${JSON.stringify(sample.map(Number))}` : ''}`);
  if (zeros === 0) { out.push(`→ 2^${j} で零点なし: 整数解不存在の完全証明!`); break; }
  if (j >= 12 && zeros > 40000) { out.push('  (打ち切り: 零点が増え続ける → ℤ₂解が存在する可能性大)'); break; }
}
console.log(out.join('\n'));

// 2進体解が存在する場合のために、ℤ₂解の構造を表示: j を上げたときの零点の
// 「持ち上がり」を追跡（各 j の零点 (k,c) mod 2^j をリスト、小さい j のみ）
console.log('\n--- 零点の持ち上がり構造 (j=1..8) ---');
for (let j = 1; j <= 8; j++) {
  const M = 2n ** BigInt(j);
  const zs = [];
  for (let k = 0n; k < M; k++) for (let c = 0n; c < M; c++) {
    if (P4(k, c) % M === 0n) zs.push([k, c]);
  }
  console.log(`j=${j}: ${zs.length} zeros: ${JSON.stringify(zs.map(z => z.map(Number)))}`);
}
