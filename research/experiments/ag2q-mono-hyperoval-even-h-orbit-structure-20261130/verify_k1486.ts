// K1486 verify — probe と独立な実装による検証
// 差異化: (1) 再帰拡張ユークリッド逆元 (probe は反復)・(2) orbit 集合構成
// ではなく六変換の直接適用・(3) 追加構造確認: 各軌道の 2 べき要素は
// ちょうど {2^a, 2^{h−a}} であること (他の 4 変換値は非 2 べき)。
function gcd(a: number, b: number) { while (b) { const t = a % b; a = b; b = t; } return a; }
function invm2(n: number, m: number): number {
  const egcd = (a: number, b: number): [number, number, number] => {
    if (b === 0) return [a, 1, 0];
    const [g, x1, y1] = egcd(b, a % b);
    return [g, y1, x1 - Math.floor(a / b) * y1];
  };
  const [g, x] = egcd(((n % m) + m) % m, m);
  if (g !== 1) return -1;
  return ((x % m) + m) % m;
}
const sixOf = (n: number, m: number): number[] => {
  const inv_n = invm2(n, m);
  const inv_1mn = invm2(((1 - n) % m + m) % m, m);
  const inv_n1 = invm2(((n - 1) % m + m) % m, m);
  const cands = [n, inv_n, ((1 - n) % m + m) % m];
  if (inv_1mn >= 0) cands.push(inv_1mn);
  if (inv_n1 >= 0 && inv_n >= 0) { cands.push((n * inv_n1) % m); cands.push(((n - 1) * inv_n) % m); }
  return [...new Set<number>(cands.map(c => ((c % m) + m) % m))];
};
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
    let ok = true;
    const orbs: Record<number, number[]> = {};
    for (const [a, b] of classes) {
      const oa = sixOf(Math.pow(2, a), m).sort((x, y) => x - y);
      const ob = sixOf(Math.pow(2, b), m).sort((x, y) => x - y);
      if (JSON.stringify(oa) !== JSON.stringify(ob)) { ok = false; fails++; out.push(`FAIL h=${h} merge {${a},${b}}`); }
      orbs[a] = oa;
      const pows = [...new Set<number>(oa.filter(e => { let t = 1; for (let k = 0; k < h; k++) { if (t === e) return true; t = (t * 2) % m; } return false; }))].sort((x, y) => x - y);
      const expect = [...new Set<number>([Math.pow(2, a) % m, Math.pow(2, h - a) % m])].sort((x, y) => x - y);
      if (JSON.stringify(pows) !== JSON.stringify(expect)) { ok = false; fails++; out.push(`FAIL h=${h} powers of orbit(2^${a}): ${pows} != ${expect}`); }
      if (a === 1 && oa.length !== 3) { ok = false; fails++; out.push(`FAIL h=${h} orbit(2) size ${oa.length}`); }
      if (a !== 1 && oa.length !== 6) { ok = false; fails++; out.push(`FAIL h=${h} orbit(2^${a}) size ${oa.length}`); }
      checks++;
    }
    const keys = Object.keys(orbs).map(Number);
    for (let x = 0; x < keys.length; x++) for (let y = x + 1; y < keys.length; y++) {
      const inter = orbs[keys[x]].filter(e => orbs[keys[y]].includes(e));
      if (inter.length) { ok = false; fails++; out.push(`FAIL h=${h} intersect ${keys[x]}/${keys[y]} ${inter}`); }
      checks++;
    }
    if (ok) out.push(`h=${h}: merge OK / powers-exact OK / sizes OK / disjoint OK (classes=${classes.length}, member=${3 + 6 * (classes.length - 1)})`);
  }
  out.push(fails === 0 ? `VERIFY K1486 ALL_OK checks=${checks} errors=0` : `VERIFY K1486 FAILED errors=${fails}`);
  return out.join("\n") + "\n";
}
console.log(main());
