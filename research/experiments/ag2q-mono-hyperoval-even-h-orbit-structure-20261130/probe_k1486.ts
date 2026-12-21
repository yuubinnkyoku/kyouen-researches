// K1486 probe — 偶数 h における translation 2^i の Theorem 2.13 六変換軌道構造
// 主張 (h = 4, 6, ..., 30 の全偶数 h で検証):
//   (i)   orbit(2^i) = orbit(2^{h−i}) (単位 i は逆元類 {i, h−i} に merge)
//   (ii)  逆元類の異なる軌道は互いに disjoint
//   (iii) size: orbit(2^1) = 3 ({2, 2^{h−1}, q−2})、他の類は 6
//   系: 偶数 h の translation 軌道 member 総数 = 3 + 6(φ(h)/2 − 1)
//       (h=12 → 9・h=14 → 15・h=16 → 21・h=22 → 27・h=26 → 33)
// 注意: h ≤ 30 は 2^h < 2^53 で double 整数演算が正確な範囲。
// census との精確一致が確認済みなのは h ≤ 10 (K1481–K1485)。
// h ≥ 12 の「census = translation 軌道の和」は予想として区別する。

function gcd(a: number, b: number) { while (b) { const t = a % b; a = b; b = t; } return a; }
function invm(n: number, m: number): number {
  let or_ = n % m, r = m, os_ = 1, s = 0;
  while (r !== 0) { const q = Math.floor(or_ / r); let t = or_ - q * r; or_ = r; r = t; t = os_ - q * s; os_ = s; s = t; }
  if (or_ !== 1) return -1;
  return ((os_ % m) + m) % m;
}
function orbit6(n: number, m: number): number[] {
  const i = invm(n, m);
  const om = invm(((1 - n) % m + m) % m, m);
  const dm = invm(((n - 1) % m + m) % m, m);
  const s = new Set<number>();
  const add = (x: number) => s.add(((x % m) + m) % m);
  add(n); add(i); add(1 - n);
  if (om >= 0) add(om);
  if (dm >= 0 && i >= 0) { add((n * dm) % m); add(((n - 1) * i) % m); }
  return [...s];
}
function main() {
  const out: string[] = [];
  let checks = 0, fails = 0;
  for (let h = 4; h <= 30; h += 2) {
    const m = Math.pow(2, h) - 1;
    const units: number[] = [];
    for (let i = 1; i < h; i++) if (gcd(i, h) === 1) units.push(i);
    const classes: number[][] = [];
    const seen = new Set<number>();
    for (const i of units) { if (seen.has(i)) continue; classes.push([i, h - i].sort((a, b) => a - b)); seen.add(i); seen.add(h - i); }
    const orbs: Record<number, number[]> = {};
    let ok = true;
    for (const [a, b] of classes) {
      const oa = orbit6(Math.pow(2, a), m).sort((x, y) => x - y);
      const ob = orbit6(Math.pow(2, b), m).sort((x, y) => x - y);
      if (JSON.stringify(oa) !== JSON.stringify(ob)) { ok = false; out.push(`  h=${h}: orbit merge FAIL class {${a},${b}}`); fails++; }
      orbs[a] = oa;
    }
    const all = Object.keys(orbs).map(k => [+k, orbs[+k]] as [number, number[]]);
    for (let x = 0; x < all.length; x++) for (let y = x + 1; y < all.length; y++) {
      const inter = all[x][1].filter(e => all[y][1].includes(e));
      if (inter.length) { ok = false; out.push(`  h=${h}: orbits of 2^${all[x][0]} and 2^${all[y][0]} intersect at ${inter}`); fails++; }
    }
    for (const [a] of classes) {
      const sz = orbs[a].length;
      const exp = a === 1 ? 3 : 6;
      if (sz !== exp) { ok = false; out.push(`  h=${h}: orbit(2^${a}) size ${sz} != ${exp}`); fails++; }
    }
    const memberCount = 3 + 6 * (classes.length - 1);
    const sumActual = Object.keys(orbs).reduce((s, k) => s + orbs[+k].length, 0);
    if (sumActual !== memberCount) { ok = false; out.push(`  h=${h}: sum ${sumActual} != predicted ${memberCount}`); fails++; }
    checks += 5;
    if (ok) out.push(`h=${h}: units classes=${JSON.stringify(classes)} -> orbit sizes OK, disjoint OK, member count = ${memberCount} = 3+6(${classes.length - 1})`);
  }
  out.push(fails === 0 ? `ORBIT-STRUCTURE EVEN-H ALL_OK (h=4..30, ${checks} group checks, 0 fails)` : `ORBIT-STRUCTURE FAILS=${fails}`);
  return out.join("\n") + "\n";
}
console.log(main());
